"""Score the frozen v0.16 fits on encoded observations or verify the recorded decisions."""
import argparse
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile

import joblib
import numpy as np
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parents[1] / "study"
DATA = ROOT / "results"
FILES = ["mapscale/models.joblib", "native/model.joblib", "output/models.joblib",
         "twin/models.joblib"] + [f"preplan/model{i}.joblib" for i in range(3)]


def settings(name):
    return json.loads((DATA / name).read_bytes())


def models(archive):
    expected = json.loads((ROOT / "CONTENTS_SHA256.json").read_bytes())
    with ZipFile(archive) as z:
        if sorted(z.namelist()) != sorted(FILES):
            raise ValueError("Expected seven model bundles")
        content = {}
        for name in FILES:
            if z.getinfo(name).file_size > 2_000_000:
                raise ValueError(name)
            raw = z.read(name)
            if hashlib.sha256(raw).hexdigest() != expected["results/" + name]:
                raise ValueError("Unexpected digest for " + name)
            content[name] = raw
    return {k: joblib.load(io.BytesIO(v)) for k, v in content.items()}


def score(fits, branch, features):
    x = np.asarray(features, dtype=float)
    if not x.size or x.ndim != (3 if branch == "twin" else 2) or not np.isfinite(x).all():
        raise ValueError("Invalid input shape or values")
    if branch == "twin":
        if x.shape[0] != 3 or x.shape[2] != 36:
            raise ValueError("Expected three checkpoint blocks of N by 36")
        cfg = settings("twin/selection.json")
        base = ["no_query", "teacher", "on_cost"].index(cfg["constant"])
        counts = x.shape[1]
        ids = np.repeat(np.eye(3), counts, axis=0)
        result = {}
        for arm, fit in fits["twin/models.joblib"].items():
            d = fit["dimensions"]
            z = fit["scaler"].transform(x[:, :, :d].reshape(-1, d))
            interactions = (z[:, :, None] * ids[:, None, :]).reshape(len(z), -1)
            pooled = np.column_stack([np.ones(len(z)), z, .25 * ids, .25 * interactions])
            rel = np.column_stack([np.zeros(len(z)), fit["model"].predict(pooled)])
            change = rel[:, base] - rel.min(1) > cfg["margins"][arm]
            result[arm] = np.where(change, rel.argmin(1), base).reshape(3, counts)
        return result

    if branch == "mapscale":
        pair, candidates, ids = fits["mapscale/models.joblib"]
        raw = pair.predict(x) / 100
        gains = np.column_stack([m.predict(x) / 100 for m in candidates])
        cuts = settings("mapscale/results.json")["fixed_choices"]
        keep = raw > cuts["extra"][0]
        default = np.where(keep, 31, -1)
        use = gains.max(1) - np.where(keep, raw, 0.) > cuts["extra"][1]
        return {"pair": np.where(raw > cuts["pair"][0], 31, -1),
                "extra": np.where(use, np.array(ids)[gains.argmax(1)], default)}

    if branch == "native":
        values = fits["native/model.joblib"].predict(x)
        threshold = settings("native/results.json")["selected"]["learned"]["threshold"]
        return {"score": values, "switch": values >= threshold}

    if branch == "output":
        result = {}
        cfg = settings("output/selection.json")["arms"]
        for kind, fit in fits["output/models.joblib"].items():
            gain = fit["benefit"].predict(x)
            lower = fit["margin_q10"].predict(x)
            harm = fit["harm"].predict_proba(x)[:, 1]
            avoid = fit["avoid"].predict_proba(x)[:, 1]
            for rule in ("old", "transition"):
                key = kind + "_" + rule
                gate = cfg[key]
                take = (gain >= gate["g"]) & (lower >= gate["t"])
                if rule == "transition":
                    take &= (harm <= gate["r"]) & (harm - avoid <= gate["r"] / 2)
                result[key] = take
        return result

    rep = int(branch[-1])
    model = fits[f"preplan/model{rep}.joblib"]
    return {"score": model.predict(x)}


def replay(fits):
    for branch in ("mapscale", "map_guard"):
        chunks = sorted((DATA / branch / "rows").glob("confirmation_*.npz"))
        cols = {k: [] for k in ("x", "fi", "cf", "oi")}
        for path in chunks:
            with np.load(path, allow_pickle=False) as data:
                for name in cols:
                    cols[name].append(data[name])
        x, fi, cf, oi = (np.concatenate(items) for items in cols.values())
        outcomes = score(fits, "mapscale", x)
        with np.load(DATA / branch / "confirmation_decisions.npz") as expected:
            for arm, ids in outcomes.items():
                selected = cf[np.arange(len(ids)), np.where(ids < 0, fi, ids).astype(int)]
                np.testing.assert_array_equal(selected, expected[arm])
                if arm == "extra" and branch == "map_guard":
                    with np.load(DATA / branch / "confirmation_guard.npz") as guard:
                        np.testing.assert_array_equal(np.where(oi == 31, cf[:, 31], selected), guard["guard"])
        print(branch, len(x), "rows verified for pair and extra")

    with np.load(DATA / "twin/confirmation_bank.npz") as data:
        actions = score(fits, "twin", data["x"])
        with np.load(DATA / "twin/confirmation_decisions.npz") as expected:
            for arm, ids in actions.items():
                np.testing.assert_array_equal(ids, expected[arm])
        print("twin", sum(a.size for a in actions.values()), "actions verified")

    score(fits, "native", np.zeros((1, 78)))
    score(fits, "output", np.zeros((1, 16)))
    threshold = settings("native/results.json")["selected"]["learned"]["threshold"]
    with np.load(DATA / "native/confirmation.npz") as data:
        np.testing.assert_array_equal(data["learned_score"] >= threshold, data["learned_switched"])
        print("native", len(data["learned_score"]), "archived score decisions verified")
    for rep in range(3):
        score(fits, f"preplan{rep}", np.zeros((1, 339)))
        cut = float(settings(f"preplan/rep{rep}.json")["calibration"]["learned"]["cut"])
        with np.load(DATA / f"preplan/confirmation_{rep}.npz") as data:
            use = (data["ordinary"] > 0) & (data["learned_score"] >= cut)
            np.testing.assert_array_equal(np.where(use, data["adjacent"], data["ordinary"]), data["learned"])
            print("preplan", rep, len(use), "archived score decisions verified")
    print("All seven bundles loaded. The output gates ran on synthetic features.")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--weights", type=Path, default=Path("study-models.zip"))
    cli.add_argument("--branch", choices=["native", "output", "twin", "mapscale",
                                         "preplan0", "preplan1", "preplan2"])
    cli.add_argument("--input", type=Path)
    cli.add_argument("--output", type=Path)
    args = cli.parse_args()
    with threadpool_limits(limits=1):
        fits = models(args.weights)
        if not (args.branch or args.input or args.output):
            replay(fits)
        elif args.branch and args.input and args.output:
            with np.load(args.input, allow_pickle=False) as data:
                result = score(fits, args.branch, data["x"])
            with args.output.open("xb") as f:
                np.savez_compressed(f, **result)
        else:
            cli.error("Supply --branch, --input and --output together")


if __name__ == "__main__":
    main()
