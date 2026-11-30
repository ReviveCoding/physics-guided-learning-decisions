#!/usr/bin/env python3
"""Render report figures from frozen results, without fitting or resampling.

Fresh source extraction:
  python build_figures.py --study-dir /path/to/study \
    --cases-json /path/to/latest_saved_cases.json \
    --v10-archive /path/to/WorldMechanics_v10_Experiments_2026-11-24.zip \
    --v13-archive /path/to/WorldMechanics_v13_Experiments_2026-11-27.zip

Portable rendering from the reviewed numerical payload:
  python build_figures.py --from-metadata figure_metadata.json --output-dir rebuilt

Only Agg is used. """
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import sys
import textwrap
import zipfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.text import Text
from matplotlib.ticker import MaxNLocator, FuncFormatter
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
COMMIT = "f0eaa04089cb1f30ee281dfe84165861cd914af7"
GIT = f"https://github.com/ReviveCoding/physics-guided-learning-decisions/blob/{COMMIT}/"
BLUE = "#0072B2"
GREEN = "#00856A"
ORANGE = "#C54E23"
GRAY = "#697580"
LIGHT = "#D8E0E5"
DARK = "#263440"
PINNED = {
    "results/native/results.json": "8ef1e1f1f87e491d07e083a3e2cd61eba8ba013e7c861b378e06e12756203855",
    "results/output/results.json": "dfc7e9a153921d9cb8bc8bb30a6c82c88be6beefc3d44ba6319bf1339a456b77",
    "results/mapscale/results.json": "a92beb99b4901c9ba1ff5763eac34c59d1b9d3361b3253b62dcc59596db0b709",
    "results/map_guard/results.json": "3b4e8b830adb42c8ef5b75bf4c1c2aa55367755de277f610a90222ac5c5f19e3",
    "results/preplan/rep0.json": "4feb82b594cfc3d738781bbc0be51f8cf3df04195363cf2945272cbef3d5933b",
    "results/preplan/rep1.json": "193d12e463c9e3ae377a9a6f4a9d62de81b7ffd92fc076b6ffa6d8fc6d462478",
    "results/preplan/rep2.json": "8a4c103d766ae00ff2a21b45fe289155bd892e6bf7f2dd2f6f02cb5f7ed4095f",
    "results/twin/confirmation.json": "1596bd569c5c0502bf6b83752b06cf0135c998b1503371d90f23bd2463972a45",
    "results/diagnostics.json": "ded88e24edb9addc9bafbd677616f69599ff9fabee6957bfac771d1924fc632e",
    "results/preplan/confirmation_0.npz": "ab8444860d197a07ea8b1805c532fcfbda2f61db169fddfac1cccbd741fe74c3",
    "results/twin/confirmation_bank.npz": "15072dc72549591f06f74be9eba532a72e7c8920ad25d62e727188b2f04b6dc4",
}
ARCHIVES = {
    "WorldMechanics_v10_Experiments_2026-11-24.zip": "6423596ea49a2596891857a4e2b00e8b4dfc9b40403cd35db675f96b51e9a750",
    "WorldMechanics_v13_Experiments_2026-11-27.zip": "c40d2e93cf9ce4046a2c82ed5c25c4285518321f11c09b9f922fb9828cce7d9e",
}


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(8 * 1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def pointer(path: str, field: str, source_id: str | None = None) -> dict:
    result = {"source": path, "pointer": field}
    if source_id:
        result["citation_id"] = source_id
    return result


def close(a: float, b: float, tol: float = 1e-12) -> bool:
    return bool(math.isclose(float(a), float(b), rel_tol=0, abs_tol=tol))


def extract(args) -> dict:
    sources, checks = {}, []

    def register(path: Path, key: str, expected: str | None, url: str | None):
        digest = sha(path)
        if expected is not None:
            assert digest == expected, f"Frozen source mismatch: {key}"
        sources[key] = {
            "local_path": str(path.resolve()), "bytes": path.stat().st_size,
            "sha256": digest, "expected_sha256": expected,
            "expected_hash_matched": digest == expected if expected else None,
            "immutable_url": url,
        }

    def load(name):
        path = args.study_dir / name
        register(path, "study/" + name, PINNED.get(name), GIT + "study/" + name)
        return json.loads(path.read_text())

    native = load("results/native/results.json")
    output = load("results/output/results.json")
    maps = load("results/mapscale/results.json")
    guard = load("results/map_guard/results.json")
    pre = [load(f"results/preplan/rep{i}.json") for i in range(3)]
    diagnostic = load("results/diagnostics.json")
    twin = load("results/twin/confirmation.json")
    register(args.cases_json, "preparation/latest_saved_cases.json", None, None)
    cases = json.loads(args.cases_json.read_text())
    pc = next(c for c in cases["cases"] if c["branch"] == "preplan")
    tc = next(c for c in cases["cases"] if c["branch"] == "twin")

    # These comparisons only audit retained arrays and deterministic means.
    # They neither generate observations nor fit, simulate, or bootstrap.
    for name in ("results/preplan/confirmation_0.npz", "results/twin/confirmation_bank.npz"):
        register(args.study_dir / name, "study/" + name, PINNED[name], GIT + "study/" + name)
    with np.load(args.study_dir / "results/preplan/confirmation_0.npz") as bank:
        i = pc["row_index_zero_based"]
        assert np.allclose(bank["truth"][i], pc["evaluation_only_truth_margin_m_by_action"], atol=1e-12, rtol=0)
        assert int(bank["ordinary"][i]) == pc["saved_outputs"]["ordinary"]
        assert int(bank["learned"][i]) == pc["saved_outputs"]["learned"]
    with np.load(args.study_dir / "results/twin/confirmation_bank.npz") as bank:
        i = tc["row_index_zero_based"]
        means = bank["loss"][:, i].mean(axis=1)
        assert np.allclose(means, tc["evaluation_only_mean_costs_by_checkpoint_and_expert"], atol=1e-12, rtol=0)
        assert np.allclose(means[:, 0] - means[:, 2], tc["outcomes"]["primary_minus_on_cost_by_checkpoint"], atol=1e-12, rtol=0)
    checks.append({"id": "saved_cases_match_frozen_arrays", "pass": True, "new_experiment": False})

    def archive_member(path, member):
        expected = ARCHIVES[path.name]
        register(path, path.name, expected, GIT + "study/INPUT_SHA256.json")
        with zipfile.ZipFile(path) as archive:
            raw = archive.read(member)
        key = path.name + "::" + member
        sources[key] = {
            "archive_source": path.name, "archive_member": member,
            "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
            "immutable_url": None, "integrity_reference_url": GIT + "study/INPUT_SHA256.json",
        }
        return key, json.loads(raw)

    v10_key, cost = archive_member(args.v10_archive, "project_methods_v10/mapscale/cost_results.json")
    v13_key, bound = archive_member(args.v13_archive, "project_methods_v13/twinresolve/results/compute_only_results.json")

    figures = {}
    npth = "study/results/native/results.json"
    rows = []
    labels = {"hybrid": "Hybrid", "shrink": "Uniform shrink", "learned": "Learned guard", "simple": "Simple margin"}
    for key, label in labels.items():
        d = native["stages"]["confirmation"][key]
        assert close(d["effect_mae"] - native["stages"]["confirmation"]["output"]["effect_mae"], d["effect_diff_mean"])
        assert d["effect_diff_upper_99"] >= d["effect_diff_mean"]
        assert d["identity_upper_99"] >= d["identity_max_cell_command_mean"]
        rows.append({"policy": key, "label": label, "effect_delta_a": d["effect_diff_mean"],
                     "effect_upper99_a": d["effect_diff_upper_99"],
                     "null_max_cell_mean_a": d["identity_max_cell_command_mean"],
                     "null_max_upper99_a": d["identity_upper_99"], "pass": d["pass"]})
    n_native = next(r["n"] for r in native["roles"] if r["role"].endswith("confirmation"))
    assert n_native == 512 and all(not r["pass"] for r in rows)
    figures["F04"] = {
        "title": "Native intervention effects and null protection",
        "data": {"rows": rows, "roots": n_native, "effect_gate_a": -0.02, "null_gate_a": 0.1},
        "caption": "Native confirmation on 512 synthetic roots. Left: effect-MAE differences relative to the inherited output router. Right: maximum null-cell by command mean distortion. Circles are point estimates; lines terminate only at the saved one-sided 99% upper endpoint. The effect gate requires upper < -0.02 A, and the null gate requires upper <= 0.10 A. The null endpoint concerns the maximum of 16 cell-command means, not every individual root. No plotted policy passes both confirmation requirements.",
        "caption_instructions": "Keep the two gate definitions and the maximum-of-cell-means interpretation. Do not label the whiskers two-sided confidence intervals or per-root safety guarantees.",
        "sources": [pointer(npth, "/stages/confirmation/{hybrid,shrink,learned,simple}", "S-NATIVE-RESULT"), pointer(npth, "/roles/2/n", "S-NATIVE-RESULT")],
        "uncertainty": "Saved one-sided 99% bootstrap endpoints; no bootstrap performed for this figure.",
        "scope": "Fixed fitted models and the registered synthetic generator; confirmation only.",
    }

    opth = "study/results/output/results.json"
    co = output["stages"]["confirmation"]
    response = []
    for label, key in [("Raw model", "raw"), ("Frozen v0.15", "frozen15"), ("Frozen v0.12", "frozen12")]:
        d = co["inference"]["response_interval"] if key == "raw" else co["response_minus_control"][key]
        response.append({"comparator": key, "label": label, "delta_a": d["estimate"], "ci95_a": d["ci95"]})
        assert close(co["points"][output["primary"]]["response_mae_a"] - co["points"][key]["response_mae_a"], d["estimate"])
        assert d["ci95"][0] <= d["estimate"] <= d["ci95"][1]
    tail = []
    for stage, label in [("development", "Development"), ("calibration", "Calibration"), ("confirmation", "Confirmation")]:
        row = output["stages"][stage]
        d = row["points"][output["primary"]]
        assert d["candidate_events"] - d["baseline_events"] == d["root_harm"] - d["root_avoid"]
        assert close(d["tail_risk_delta"], (d["root_harm"] - d["root_avoid"]) / row["n"])
        tail.append({"stage": stage, "label": label, "roots": row["n"], "new_events": d["root_harm"], "avoided_events": d["root_avoid"], "baseline_events": d["baseline_events"], "candidate_events": d["candidate_events"]})
    figures["F05"] = {
        "title": "Output correction: response and tail transitions",
        "data": {"primary": output["primary"], "response": response, "response_roots": 3200, "response_source_metadata_array_roots": co["inference"]["response_interval"]["n_roots"], "tail": tail},
        "caption": "The selected natural-transition output policy improves confirmation response MAE relative to raw output but is worse than frozen v0.12. Left: primary-minus-comparator response differences with the saved two-sided 95% intervals, based on separate A/B resampling over 3,200 response roots. The source metadata n_roots=8,000 denotes the whole input array, not the response subset. Right: paired counts of newly created and avoided events whose scenario maximum absolute error exceeds 7 A, on all 800/2,000/8,000 stage roots. Counts are not rates. Calibration has two new events and one avoidance; confirmation has one new event and four avoidances. The confirmation raw-relative pass does not resolve the earlier calibration or strong-comparator failures.",
        "caption_instructions": "Retain different response and tail denominators. Call the response whiskers two-sided 95% intervals; the stored one_sided_upper is their 97.5th-percentile endpoint. Do not infer a zero-risk policy from the small event counts.",
        "sources": [pointer(opth, "/stages/confirmation/inference/response_interval", "S-OUTPUT-RESULT"), pointer(opth, "/stages/confirmation/response_minus_control", "S-OUTPUT-RESULT"), pointer(opth, "/stages/{development,calibration,confirmation}/points/natural_transition", "S-OUTPUT-RESULT")],
        "uncertainty": "Two-sided 95% response intervals are read unchanged; tail counts have no plotted interval.",
        "scope": "Response and tail are distinct endpoints on different subsets; no pooled axis.",
    }

    main = maps["confirmation"]["extra"]
    follow = guard["stages"]["confirmation"]
    id_rows = []
    protection = []
    for cohort, label, candidate, controls in [("main", "Main", main, maps["confirmation"]), ("followup", "Follow-up", follow, follow["controls"])]:
        delta, lower = candidate["contrasts"]["full19"]
        assert close(candidate["id8"] - controls["full19"]["id8"], delta)
        id_rows.append({"cohort": cohort, "label": label, "delta_pp": 100 * delta, "lower99_pp": 100 * lower, "roots": 80})
        means = candidate.get("conditions", candidate.get("means"))
        for condition, control, label2 in [("legacy_clean", "repair", "Legacy clean\nvs repair"), ("legacy_noise", "repair", "Legacy noise\nvs repair"), ("periodic_ood_clean_high", "raw", "OOD clean high\nvs raw"), ("periodic_ood_clean_low", "raw", "OOD clean low\nvs raw")]:
            diff = means[condition] - controls[control]["conditions"][condition]
            protection.append({"cohort": cohort, "condition": condition, "label": label2, "comparator": control, "candidate_mean_f1": means[condition], "control_mean_f1": controls[control]["conditions"][condition], "delta_pp": 100 * diff})
    assert main["legacy_ok"] and not main["ood_ok"]
    assert not follow["legacy_ok"] and follow["ood_ok"]
    figures["F06"] = {
        "title": "MAPSCALE: separate confirmation cohorts",
        "data": {"id": id_rows, "protection": protection, "protection_margin_pp": -0.1},
        "caption": "Main sparse selection and the later raw-fallback follow-up are evaluated on different confirmation cohorts of 80 roots each. Every contrast uses its own cohort's comparator. Left: mean ID8 F1 differences from the frozen 19-feature selector, in percentage points; whiskers extend only to the saved one-sided 99% lower endpoint. Right: point differences for legacy conditions versus repair and clean OOD conditions versus raw. The protection threshold is -0.1 percentage point. Main selection passes legacy protection but loses 24.666/30.692 points on the two clean OOD conditions. The follow-up restores raw OOD behavior but loses legacy performance and its ID8 lower bound against the 19-feature selector is negative. No absolute means are subtracted across cohorts.",
        "caption_instructions": "Keep main and follow-up explicitly separated. The right panel has point changes only, not confidence intervals. Preserve the condition-specific comparator labels and percentage-point units.",
        "sources": [pointer("study/results/mapscale/results.json", "/confirmation/extra", "S-MAP-RESULT"), pointer("study/results/mapscale/results.json", "/confirmation/{full19,repair,raw}", "S-MAP-RESULT"), pointer("study/results/map_guard/results.json", "/stages/confirmation", "S-GUARD-RESULT")],
        "uncertainty": "ID8 one-sided 99% lower endpoints, read from each saved cohort. Condition protection is a point guard.",
        "scope": "Synthetic F1, with ID8 conditions averaged within root; independent main and follow-up cohorts.",
    }

    prerows = []
    for i, d in enumerate(pre):
        learned = d["confirmation"]["learned"]
        simple = d["confirmation"]["simple"]
        row = {"replica": i, "roots": learned["roots"], "opportunities": learned["opportunities"],
               "adjacent_reachable": diagnostic["preplan"][str(i)]["learned"]["adjacent_reachable"],
               "captured": learned["captured"], "new_unsafe": learned["new_unsafe"], "changes": learned["changes"],
               "learned_gain_m": learned["gain"], "learned_ci95_m": learned["interval"],
               "simple_gain_m": simple["gain"], "simple_ci95_m": simple["interval"]}
        assert row["captured"] <= row["adjacent_reachable"] <= row["opportunities"]
        assert row["changes"] == row["captured"] + row["new_unsafe"]
        assert row["roots"] == 1536
        prerows.append(row)
    figures["F07"] = {
        "title": "PrePlan confirmation by replica",
        "data": {"rows": prerows},
        "caption": "Each replica has 1,536 independent synthetic confirmation roots and is reported separately. Left: roots with any safely faster action, roots whose adjacent faster action is safe, and safe opportunities captured by the learned one-step policy, all relative to the ordinary policy. The learned policy creates 1/0/1 new unsafe actions in replicas 0/1/2. Right: mean progress differences from ordinary for learned and matched simple-score policies, with saved two-sided 95% intervals. Progress includes distance gained by unsafe changes. Thus positive progress alone is not a safe-capture result. Replicas are not pooled into a single inferential sample.",
        "caption_instructions": "Keep new-unsafe counts visible and retain the simple-score comparison. Do not treat all available faster actions as reachable by the one-step architecture or add the three replica counts as one confidence sample.",
        "sources": [pointer(f"study/results/preplan/rep{i}.json", "/confirmation/{learned,simple}", "S-CLAIMS") for i in range(3)] + [pointer("study/results/diagnostics.json", "/preplan/{0,1,2}/learned/adjacent_reachable", "S-DIAGNOSTICS")],
        "uncertainty": "Two-sided 95% progress intervals from saved results; no interval for opportunity/event counts.",
        "scope": "Three separate replica cohorts; learned-policy opportunity/capture counts; same-replica simple policy comparator.",
    }

    twinrows = []
    for name, label in [("wide_20", "Wide20"), ("wide_36", "Wide36"), ("deep_20", "Deep20"), ("deep_36", "Deep36"), ("adaptive_20", "Adaptive20 · primary"), ("adaptive_36", "Adaptive36")]:
        d = twin["points"][name]
        c = d["contrasts"]["on_cost"]
        assert close(d["mean"] - twin["points"]["on_cost"]["mean"], c["delta"])
        assert c["upper"] >= c["delta"]
        twinrows.append({"policy": name, "label": label, "delta": c["delta"], "upper": c["upper"], "mean": d["mean"], "improved_checkpoints": c["improved_checkpoints"]})
    assert all(r["delta"] > 0 for r in twinrows)
    figures["F08"] = {
        "title": "TwinResolve: six confirmation routers",
        "data": {"rows": twinrows, "roots": 96, "fixed_checkpoints": [17, 43, 97], "futures_per_root": 32, "upper_quantile": 1 - 0.05 / 6, "practical_target": -0.001},
        "caption": "Confirmation objective differences from the fit-selected on_cost constant for all six routers, on 96 synthetic roots after averaging 32 common futures and three fixed checkpoints within root. Circles show candidate-minus-on_cost means; right caps show the saved adjusted one-sided upper endpoints at quantile 1-0.05/6. Adaptive20 is the development-selected primary. All point differences are unfavorable. The practical confirmation requirement is a primary mean below -0.001, together with the specified upper-bound and checkpoint-direction requirements against all constants and stages. Positive upper endpoints indicate failure to establish required superiority; they do not by themselves prove significant inferiority. The local adjustment does not establish a global simultaneous guarantee over the complete research history.",
        "caption_instructions": "Do not draw a left confidence endpoint or call the line a two-sided interval. Retain objective units, the primary identity and the three-checkpoint dependence; no dollar-saving claim is supported.",
        "sources": [pointer("study/results/twin/confirmation.json", "/points/{wide_20,wide_36,deep_20,deep_36,adaptive_20,adaptive_36}/contrasts/on_cost", "S-TWIN-CONF")],
        "uncertainty": "One-sided upper endpoint at q=0.9916666666666667, from saved 4,000-draw root bootstrap.",
        "scope": "Fixed checkpoints and p=5,c=0.01 ID simulator condition. Three checkpoints and 32 futures do not multiply independent N.",
    }

    figures["F12"] = {
        "title": "Two stored decisions with different outcomes",
        "data": {"preplan": {"case_id": pc["id"], "root_seed": pc["stored_root_identifier"]["root_source_seed"],
                               "ordinary_margin_m": pc["outcomes"]["ordinary_true_margin_m"], "learned_margin_m": pc["outcomes"]["learned_true_margin_m"],
                               "ordinary_progress_m": pc["outcomes"]["ordinary_progress_m"], "learned_progress_m": pc["outcomes"]["learned_progress_m"],
                               "score_m": pc["input_summary"]["learned_adjacent_margin_score_m"], "cut_m": pc["input_summary"]["learned_cut_m"]},
                 "twin": {"case_id": tc["id"], "seed_tuple": tc["stored_root_identifier"]["seed_entropy"], "checkpoints": tc["fixed_checkpoints"],
                          "deltas": tc["outcomes"]["primary_minus_on_cost_by_checkpoint"], "mean_delta": tc["outcomes"]["primary_minus_on_cost_root_mean"],
                          "primary_Q": tc["outcomes"]["selected_Q"], "on_cost_Q": tc["outcomes"]["on_cost_Q"]}},
        "caption": "Left: PrePlan replica-0 root 553 (source seed 2070776179), the sole newly unsafe learned-policy case in that replica. The ordinary action has true margin +3.2221 m and 12 m progress; the selected faster action has margin -0.3567 m and 24 m progress. The learned score -0.4344 exceeds the frozen cut -0.4773 despite both being negative. Right: Twin confirmation root 84, seed tuple [202611291605,3,84]. The primary selects no-query at every checkpoint, with cost differences +0.003795,-0.005988,-0.010483 versus on_cost and mean -0.004225. Twin root 84 was selected after outcomes as the median of 27 beneficial roots; it does not overturn aggregate no-adoption. These are individual saved cases with no inferential intervals. No raw trajectory or seven-day history reconstruction is implied.",
        "caption_instructions": "Keep independent panel units and case-selection rules. Do not render synthetic trajectories or invent scene details absent from the retained arrays. The Twin checkpoints are dependent versions of one root, not three independent successes.",
        "sources": [pointer("preparation/latest_saved_cases.json", "/cases/0", "S-CASES"), pointer("preparation/latest_saved_cases.json", "/cases/1", "S-CASES"), pointer("study/results/preplan/confirmation_0.npz", "truth[553,:]; ordinary[553]; learned[553]", "S-CASES"), pointer("study/results/twin/confirmation_bank.npz", "loss[:,84,:,:]", "S-CASES")],
        "uncertainty": "No intervals; deterministic saved-case extraction with means checked against retained arrays.",
        "scope": "One PrePlan failure and one post hoc Twin conditional success; no population estimate.",
    }

    costrows = []
    for key, label in [("original_fallback_eager", "Original eager"), ("original_fallback_lazy", "Original lazy"), ("repair_fallback_eager", "Repair eager"), ("repair_fallback_lazy", "Repair lazy")]:
        d = cost["summary"][key]
        assert d["n_timing_replays"] == 120
        costrows.append({"policy": key, "label": label, "case_median_ms": 1000 * d["median_seconds"], "mean_direct_calls": d["mean_direct_model_calls"], "timing_replays": d["n_timing_replays"]})
    assert bound["exact_policy_checks"] == 144 and bound["early_stops_with_tree_saving"] == 0
    assert bound["mean_tree_rows_saved"] == 0 and not bound["runtime_adoption"]
    figures["F13"] = {
        "title": "Execution measurements with separate scopes",
        "data": {"map": costrows, "map_scope": cost["scope"], "twin": [{"policy": key, "label": label, "median_ms": bound["methods"][key]["median_ms"], "runs": bound["methods"][key]["runs"]} for key, label in [("teacher", "Teacher"), ("bounded", "Leaf bound")]],
                 "twin_early_stops": bound["early_stops_with_tree_saving"], "twin_saved_tree_rows": bound["mean_tree_rows_saved"], "twin_certified_stops_after_evaluation": bound["certified_stops"]},
        "caption": "Left: MAPSCALE v0.10 medians across the saved 120 timing cases per implementation, using 10 test roots, four conditions, and three rotated-order repeats. These are case medians, not medians after averaging within root. Observed feature preparation, matching, required model execution and selection are included; data generation, file I/O and external reference acquisition are excluded. Original lazy is faster than repair lazy, so comparison with original eager alone would overstate the repair's efficiency. Right: a separate Twin v0.13 reachable-leaf-bound audit, with 144 comparisons on four roots. Median runtime rises from 18.158 to 55.946 ms with zero early stops that save tree evaluation and zero mean saved tree rows. Fourteen certified stop outcomes do not mean fourteen early computational exits. Both panels are descriptive shared-host CPU measurements, with different workloads and no plotted uncertainty interval or cross-project speedup.",
        "caption_instructions": "Never combine these panels into a pooled speedup. Keep case-median wording for MAP and zero tree-saving exits for Twin. Do not substitute the different median-of-root-means summary or the original microsecond controller-kernel timing.",
        "sources": [pointer(v10_key, "/summary/{original_fallback_eager,original_fallback_lazy,repair_fallback_eager,repair_fallback_lazy}", "S-V10-MAP"), pointer(v10_key, "/scope", "S-V10-MAP"), pointer(v13_key, "/methods; /early_stops_with_tree_saving; /mean_tree_rows_saved; /certified_stops", "S-V13-TWIN")],
        "uncertainty": "Descriptive saved medians only; no interval and no new timing.",
        "scope": "MAP v10 observed-input pipeline versus a separately scoped Twin v13 stopping audit.",
    }
    checks += [
        {"id": "native_contrast_and_endpoint_order", "pass": True},
        {"id": "output_response_contrast_and_paired_event_reconciliation", "pass": True},
        {"id": "map_within_cohort_pairing_and_gate_states", "pass": True},
        {"id": "preplan_opportunity_hierarchy_and_change_decomposition", "pass": True},
        {"id": "twin_six_differences_and_one_sided_endpoint_order", "pass": True},
        {"id": "runtime_scope_and_zero_computation_saving", "pass": True},
    ]
    return {"schema_version": "1.0", "evidence_commit": COMMIT, "sources": sources, "figures": figures,
            "source_numeric_checks": checks, "generation_boundary": "No fitting, simulation, bootstrap or new timing; source extraction and arithmetic only."}


def setup_style():
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 9.5,
        "axes.titlesize": 10.5, "axes.labelsize": 9.5, "axes.labelcolor": DARK,
        "text.color": DARK, "xtick.color": DARK, "ytick.color": DARK,
        "xtick.labelsize": 9, "ytick.labelsize": 9.5, "legend.fontsize": 9,
        "axes.edgecolor": "#9AA5AD", "axes.linewidth": 0.7,
        "figure.facecolor": "white", "axes.facecolor": "white",
        "pdf.fonttype": 42, "ps.fonttype": 42,
        "savefig.facecolor": "white", "savefig.dpi": 300,
    })


def clean(ax, axis="x"):
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis=axis, color="#E5E9EC", linewidth=0.65)
    ax.set_axisbelow(True)
    ax.tick_params(length=3, width=0.6)


def title(fig, value, subtitle):
    fig.text(0.06, 0.96, value, fontsize=12, fontweight="semibold", va="top")
    fig.text(0.06, 0.895, subtitle, fontsize=9.5, va="top", color=GRAY)


def footer(fig, text, y=0.035):
    fig.text(0.06, y, text, fontsize=9, va="bottom", linespacing=1.35, color=GRAY)


def upper_marks(ax, ys, points, bounds, colors):
    for y, point, bound, color in zip(ys, points, bounds, colors):
        assert bound >= point
        ax.plot([point, bound], [y, y], color=color, lw=1.6, zorder=2)
        ax.plot(bound, y, marker="|", ms=10, mew=1.6, color=color, zorder=3)
        ax.plot(point, y, marker="o", ms=5.5, color=color, zorder=4)


def lower_marks(ax, ys, points, bounds, colors):
    for y, point, bound, color in zip(ys, points, bounds, colors):
        assert bound <= point
        ax.plot([bound, point], [y, y], color=color, lw=1.6, zorder=2)
        ax.plot(bound, y, marker="|", ms=10, mew=1.6, color=color, zorder=3)
        ax.plot(point, y, marker="o", ms=5.5, color=color, zorder=4)


def two_sided(ax, y, estimate, interval, color, marker="o"):
    lo, hi = interval
    assert lo <= estimate <= hi
    ax.errorbar(estimate, y, xerr=[[estimate-lo], [hi-estimate]], fmt=marker,
                markersize=5.5, capsize=3.5, color=color, elinewidth=1.4, capthick=1.2, zorder=3)


def plot_F04(d):
    fig, axes = plt.subplots(1, 2, figsize=(7, 4.4))
    fig.subplots_adjust(left=0.19, right=0.96, top=0.75, bottom=0.23, wspace=0.40)
    title(fig, "Native effects and null protection", "Confirmation: 512 synthetic roots; fixed models")
    rows = d["rows"]; y = np.arange(len(rows)); colors = [BLUE if r["policy"] == "learned" else GRAY for r in rows]
    for ax in axes:
        clean(ax); ax.set_ylim(3.55, -0.55); ax.set_yticks(y)
    axes[0].set_yticklabels([r["label"] for r in rows]); axes[1].set_yticklabels([])
    upper_marks(axes[0], y, [r["effect_delta_a"] for r in rows], [r["effect_upper99_a"] for r in rows], colors)
    upper_marks(axes[1], y, [r["null_max_cell_mean_a"] for r in rows], [r["null_max_upper99_a"] for r in rows], colors)
    axes[0].axvline(0, color=GRAY, lw=0.8)
    axes[0].axvline(d["effect_gate_a"], color=ORANGE, ls="--", lw=1.2)
    axes[1].axvline(d["null_gate_a"], color=ORANGE, ls="--", lw=1.2)
    axes[0].set_xlim(-0.065, 0.09); axes[1].set_xlim(0.045, 0.15)
    axes[0].set_title("A  Effect MAE change", loc="left", pad=12)
    axes[1].set_title("B  Null-cell maximum", loc="left", pad=12)
    axes[0].set_xlabel("Candidate − output router (A)\nLower is better")
    axes[1].set_xlabel("Maximum cell mean (A)\nLower is better")
    axes[0].set_xticks([-0.04, 0, 0.04, 0.08]); axes[1].set_xticks([0.06, 0.09, 0.12, 0.15])
    footer(fig, "Dots: estimates. Right caps: one-sided 99% upper endpoints.\nDashed gates: effect upper < −0.02 A; null upper ≤ 0.10 A.")
    return fig


def plot_F05(d):
    fig, axes = plt.subplots(1, 2, figsize=(7, 4.6))
    fig.subplots_adjust(left=0.16, right=0.96, top=0.75, bottom=0.25, wspace=0.66)
    title(fig, "Output correction: accuracy and tail transitions", "Selected natural-transition policy; distinct endpoint populations")
    left, right = axes
    clean(left); left.axvline(0, color=GRAY, lw=1)
    for i, row in enumerate(d["response"]):
        two_sided(left, i, row["delta_a"], row["ci95_a"], ORANGE if row["delta_a"] > 0 else BLUE)
    left.set_yticks(range(3), [r["label"] for r in d["response"]]); left.set_ylim(2.6, -0.6)
    left.set_xlim(-0.06, 0.04); left.set_xticks([-0.04, 0, 0.04])
    left.set_title("A  Response error", loc="left", pad=12)
    left.set_xlabel("Primary − comparator (A)\nA/B response roots: 3,200")
    clean(right, "y")
    x = np.arange(3); width = 0.32
    for shift, key, label, color in [(-width/2, "new_events", "New", ORANGE), (width/2, "avoided_events", "Avoided", GREEN)]:
        vals = [r[key] for r in d["tail"]]
        bars = right.bar(x+shift, vals, width, label=label, color=color)
        for bar, val in zip(bars, vals):
            right.text(bar.get_x()+bar.get_width()/2, val+0.12, str(val), ha="center", va="bottom", fontsize=9)
    right.set_xticks(x, [f"{r['label'][:3]}\nn={r['roots']:,}" for r in d["tail"]])
    right.set_ylim(0, 5.25); right.set_yticks(range(6))
    right.set_ylabel("Paired event count")
    right.set_title("B  Tail events > 7 A", loc="left", pad=12)
    right.legend(frameon=False, ncol=2, loc="upper center", bbox_to_anchor=(0.5, 1.02), handlelength=1.1, columnspacing=1)
    footer(fig, "Left: saved two-sided 95% intervals. Right: counts on all stage roots.\nA positive response difference means the primary is worse than that comparator.")
    return fig


def plot_F06(d):
    fig, axes = plt.subplots(1, 2, figsize=(7, 4.8), gridspec_kw={"width_ratios": [0.82, 1.18]})
    fig.subplots_adjust(left=0.14, right=0.96, top=0.75, bottom=0.25, wspace=0.82)
    title(fig, "MAPSCALE: separate confirmation cohorts", "Main and follow-up each use 80 roots and their own paired comparators")
    left, right = axes; clean(left); clean(right)
    y = [0, 1]
    lower_marks(left, y, [r["delta_pp"] for r in d["id"]], [r["lower99_pp"] for r in d["id"]], [BLUE, ORANGE])
    left.axvline(0, color=GRAY, lw=1)
    left.set_yticks(y, [r["label"] for r in d["id"]]); left.set_ylim(1.6, -0.6)
    left.set_xlim(-0.12, 0.28); left.set_xticks([-0.1, 0, 0.1, 0.2])
    left.set_title("A  ID8 vs 19-feature", loc="left", pad=12)
    left.set_xlabel("F1 difference (pp)\nHigher is better")
    labels = [r["label"] for r in d["protection"] if r["cohort"] == "main"]
    for group, shift, color in [("main", -0.14, BLUE), ("followup", 0.14, ORANGE)]:
        rows = [r for r in d["protection"] if r["cohort"] == group]
        for i, row in enumerate(rows):
            val = row["delta_pp"]
            right.plot([0, val], [i+shift, i+shift], color=color, lw=1.3, alpha=0.65)
            right.scatter(val, i+shift, color=color, s=26, zorder=3)
            if val < -10:
                right.text(val-0.7, i+shift, f"{val:.2f}", ha="right", va="center", fontsize=9)
            else:
                right.text(val+0.7, i+shift, f"{val:.2f}", ha="left", va="center", fontsize=9)
    right.axvline(0, color=GRAY, lw=0.8)
    right.axvline(d["protection_margin_pp"], color=GRAY, ls="--", lw=1)
    right.set_yticks(range(4), labels); right.set_ylim(3.6, -0.6); right.set_xlim(-37, 5)
    right.set_xticks([-30, -20, -10, 0]); right.set_title("B  Protection tradeoffs", loc="left", pad=12)
    right.set_xlabel("F1 difference (pp)\nHigher is better")
    fig.legend(handles=[Line2D([0], [0], color=BLUE, marker="o", label="Main"), Line2D([0], [0], color=ORANGE, marker="o", label="Follow-up")],
               loc="lower center", bbox_to_anchor=(0.56, 0.125), ncol=2, frameon=False)
    footer(fig, "Left caps: one-sided 99% lower endpoints. Right: point changes only.\nProtection threshold is −0.1 pp; no cross-cohort subtraction.")
    return fig


def plot_F07(d):
    fig, axes = plt.subplots(1, 2, figsize=(7, 4.8), gridspec_kw={"width_ratios": [1, 1]})
    fig.subplots_adjust(left=0.10, right=0.96, top=0.75, bottom=0.27, wspace=0.80)
    title(fig, "PrePlan confirmation by replica", "1,536 roots per replica; comparisons use each replica's ordinary policy")
    left, right = axes; clean(left, "y"); clean(right)
    x = np.arange(3); w = 0.25
    for shift, key, label, color in [(-w, "opportunities", "Available", LIGHT), (0, "adjacent_reachable", "Adjacent", BLUE), (w, "captured", "Captured", GREEN)]:
        values = [r[key] for r in d["rows"]]
        bars = left.bar(x+shift, values, w*0.92, color=color, label=label)
        for bar, val in zip(bars, values):
            left.text(bar.get_x()+bar.get_width()/2, val+2, str(val), ha="center", va="bottom", fontsize=9)
    left.set_xticks(x, ["R0", "R1", "R2"]); left.set_ylim(0, 118); left.set_yticks([0, 25, 50, 75, 100])
    left.set_ylabel("Root count"); left.set_title("A  Safe opportunities", loc="left", pad=12)
    right.axvline(0, color=GRAY, lw=1)
    yt = []
    for i, row in enumerate(d["rows"]):
        for off, key, label, color in [(0, "learned", "learned", BLUE), (1, "simple", "simple", GRAY)]:
            j = 2*i+off
            two_sided(right, j, row[key+"_gain_m"], row[key+"_ci95_m"], color)
            yt.append(f"R{i} {label}")
    right.set_yticks(range(6), yt); right.set_ylim(5.6, -0.6); right.set_xlim(-0.012, 0.18)
    right.set_xticks([0, 0.05, 0.10, 0.15]); right.set_xlabel("Progress difference (m/root)")
    right.set_title("B  Progress and 95% intervals", loc="left", pad=12)
    fig.legend(handles=[Patch(facecolor=LIGHT, label="Available"), Patch(facecolor=BLUE, label="Adjacent"), Patch(facecolor=GREEN, label="Captured")],
               loc="lower left", bbox_to_anchor=(0.075, 0.115), ncol=3, frameon=False, handlelength=1, columnspacing=1.1)
    footer(fig, "Learned new unsafe: R0 = 1, R1 = 0, R2 = 1. Replicas are not pooled.\nProgress includes unsafe gains; opportunity counts do not equal deployable captures.")
    return fig


def plot_F08(d):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    fig.subplots_adjust(left=0.29, right=0.95, top=0.77, bottom=0.24)
    title(fig, "TwinResolve: six confirmation routers", "96 roots; 32 common futures and three fixed checkpoints averaged within root")
    clean(ax)
    rows = d["rows"]; y = np.arange(6)
    colors = [BLUE if r["policy"] == "adaptive_20" else GRAY for r in rows]
    upper_marks(ax, y, [r["delta"] for r in rows], [r["upper"] for r in rows], colors)
    for i, row in enumerate(rows):
        ax.text(row["upper"]+0.00010, i, f"{row['upper']:.6f}", va="center", fontsize=9, color=colors[i])
    ax.axvline(0, color=GRAY, lw=1)
    ax.axvline(d["practical_target"], color=ORANGE, ls="--", lw=1.2)
    ax.set_yticks(y, [r["label"] for r in rows]); ax.set_ylim(5.6, -0.6)
    ax.set_xlim(-0.0014, 0.0057); ax.set_xticks([-0.001, 0, 0.001, 0.002, 0.003, 0.004, 0.005])
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:.3f}"))
    ax.set_xlabel("Candidate − on_cost loss (objective units); lower is better")
    footer(fig, "Dots: estimates. Right caps and labels: adjusted one-sided upper endpoints.\nDashed line: practical target −0.001. No left interval endpoint is implied.")
    return fig


def plot_F12(d):
    fig, axes = plt.subplots(1, 2, figsize=(7, 4.7))
    fig.subplots_adjust(left=0.10, right=0.96, top=0.75, bottom=0.26, wspace=0.60)
    title(fig, "Stored decisions: a failure and a conditional gain", "Individual synthetic cases; no inferential intervals")
    pre, twin = d["preplan"], d["twin"]
    left, right = axes; clean(left, "y"); clean(right)
    values = [pre["ordinary_margin_m"], pre["learned_margin_m"]]
    bars = left.bar([0, 1], values, 0.52, color=[BLUE, ORANGE])
    left.axhline(0, color=GRAY, lw=1)
    for bar, val in zip(bars, values):
        left.text(bar.get_x()+bar.get_width()/2, val+(0.13 if val>=0 else -0.13), f"{val:+.3f}", ha="center", va="bottom" if val>=0 else "top", fontsize=9.5)
    left.set_xticks([0, 1], ["Ordinary\n12 m progress", "Learned\n24 m progress"])
    left.set_ylabel("Actual future margin (m)"); left.set_ylim(-1.0, 4.1)
    left.set_title("A  PrePlan R0, root 553", loc="left", pad=12)
    right.axvline(0, color=GRAY, lw=1)
    for i, val in enumerate(twin["deltas"]):
        color = GREEN if val < 0 else ORANGE
        right.plot([0, val], [i, i], color=color, lw=1.7)
        right.plot(val, i, marker="o", color=color, ms=6)
        right.text(val, i-0.16, f"{val:+.6f}", ha="center", va="bottom", fontsize=9)
    right.set_yticks(range(3), [str(k) for k in twin["checkpoints"]]); right.set_ylim(2.6, -0.65)
    right.set_ylabel("Fixed checkpoint"); right.set_xlim(-0.015, 0.008)
    right.set_xticks([-0.01, 0, 0.005]); right.set_xlabel("Primary − on_cost\n(objective units)")
    right.set_title("B  Twin root 84", loc="left", pad=12)
    footer(fig, "PrePlan: sole new-unsafe case in replica 0. Twin: post hoc median beneficial root.\nTwin mean difference = −0.004225; selected no-query at all three checkpoints.")
    return fig


def plot_F13(d):
    fig, axes = plt.subplots(1, 2, figsize=(7, 4.5))
    fig.subplots_adjust(left=0.19, right=0.96, top=0.73, bottom=0.24, wspace=0.74)
    title(fig, "Execution measurements with separate scopes", "Saved descriptive medians; no new timing or pooled speedup")
    left, right = axes; clean(left); clean(right)
    rows = d["map"]; vals = [r["case_median_ms"] for r in rows]
    left.barh(range(4), vals, height=0.58, color=[GRAY, BLUE, GRAY, BLUE])
    for i, val in enumerate(vals): left.text(val+1.0, i, f"{val:.2f}", va="center", fontsize=9)
    left.set_yticks(range(4), [r["label"] for r in rows]); left.set_ylim(3.6, -0.6); left.set_xlim(0, 57)
    left.set_title("A  MAPSCALE v0.10\nCase median latency", loc="left", pad=12)
    left.set_xlabel("Milliseconds per timing case"); left.set_xticks([0, 20, 40])
    rows = d["twin"]; vals = [r["median_ms"] for r in rows]
    right.barh(range(2), vals, height=0.5, color=[GRAY, ORANGE])
    for i, val in enumerate(vals): right.text(val+1.0, i, f"{val:.2f}", va="center", fontsize=9)
    right.set_yticks(range(2), [r["label"] for r in rows]); right.set_ylim(1.6, -0.6); right.set_xlim(0, 73)
    right.set_title("B  Twin v0.13\nBound-checking audit", loc="left", pad=12)
    right.set_xlabel("Milliseconds per execution"); right.set_xticks([0, 20, 40, 60])
    footer(fig, "MAP: 120 cases per implementation. Twin: 144 comparisons; zero tree-saving exits.\nShared-host CPU diagnostics; workloads and versions differ between panels.")
    return fig


PLOTTERS = {key: globals()["plot_"+key] for key in ["F04", "F05", "F06", "F07", "F08", "F12", "F13"]}


def verify_layout(fig) -> dict:
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    width, height = fig.canvas.get_width_height()
    texts, clipped, sizes = [], [], []
    for obj in fig.findobj(match=Text):
        if not obj.get_visible() or not obj.get_text().strip():
            continue
        bb = obj.get_window_extent(renderer)
        sizes.append(float(obj.get_fontsize()))
        record = {"text": obj.get_text(), "bbox": [float(x) for x in bb.extents]}
        texts.append(record)
        if bb.x0 < -1 or bb.y0 < -1 or bb.x1 > width+1 or bb.y1 > height+1:
            clipped.append(record)
    assert min(sizes) >= 9, min(sizes)
    assert not clipped, clipped
    # Overlap check reports meaningful text intersections, excluding the same string.
    overlaps = []
    for i, a in enumerate(texts):
        for b in texts[i+1:]:
            if a["text"] == b["text"]:
                continue
            aa, bb = a["bbox"], b["bbox"]
            ix = max(0, min(aa[2], bb[2])-max(aa[0], bb[0]))
            iy = max(0, min(aa[3], bb[3])-max(aa[1], bb[1]))
            denom = min((aa[2]-aa[0])*(aa[3]-aa[1]), (bb[2]-bb[0])*(bb[3]-bb[1]))
            if denom > 0 and ix*iy/denom > 0.08:
                overlaps.append({"a": a["text"], "b": b["text"], "fraction": ix*iy/denom})
    assert not overlaps, overlaps
    return {"minimum_font_pt": min(sizes), "text_objects_checked": len(texts), "clipped_text": clipped, "text_overlap_warnings": overlaps,
            "method": "Agg renderer text geometry only; output images were not opened or visually previewed."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--study-dir", type=Path)
    parser.add_argument("--cases-json", type=Path)
    parser.add_argument("--v10-archive", type=Path)
    parser.add_argument("--v13-archive", type=Path)
    parser.add_argument("--from-metadata", type=Path)
    parser.add_argument("--output-dir", type=Path, default=HERE)
    args = parser.parse_args()
    if args.from_metadata:
        meta = json.loads(args.from_metadata.read_text())
        meta["render_input_mode"] = "Retained reviewed data from metadata; original sources not re-read in this invocation."
    else:
        for key in ("study_dir", "cases_json", "v10_archive", "v13_archive"):
            if getattr(args, key) is None:
                parser.error("Supply --from-metadata or all four source-path arguments.")
        meta = extract(args)
        meta["render_input_mode"] = "Frozen source files, pinned byte hashes, saved cases and exact archive members."
    args.output_dir.mkdir(parents=True, exist_ok=True)
    setup_style()
    checks = {}
    for key, build in PLOTTERS.items():
        record = meta["figures"][key]
        fig = build(record["data"])
        layout = verify_layout(fig)
        png, pdf = args.output_dir / (key+".png"), args.output_dir / (key+".pdf")
        fig.savefig(png, dpi=300, metadata={"Software": "Physics-Guided Learning and Decision Systems frozen-result figure builder"})
        fig.savefig(pdf, metadata={"Creator": "Physics-Guided Learning and Decision Systems frozen-result figure builder", "CreationDate": None, "ModDate": None})
        with Image.open(png) as im:
            pixel_size = list(im.size); dpi = list(im.info.get("dpi", ()))
            assert pixel_size == [int(round(v*300)) for v in fig.get_size_inches()]
            assert all(abs(x-300) < .1 for x in dpi)
        record["artifacts"] = [{"filename": p.name, "bytes": p.stat().st_size, "sha256": sha(p)} for p in (png, pdf)]
        record["rendering"] = {"size_inches": list(map(float, fig.get_size_inches())), "png_pixels": pixel_size, "png_dpi": dpi,
                               "pdf_vector": True, "layout_check": layout}
        checks[key] = {"source_numeric": "PASS", "layout": "PASS", "png_pixels": pixel_size, "min_font_pt": layout["minimum_font_pt"]}
        plt.close(fig)
    meta["runtime"] = {"python": sys.version.split()[0], "matplotlib": matplotlib.__version__, "numpy": np.__version__, "backend": matplotlib.get_backend()}
    meta["builder"] = {"filename": Path(__file__).name, "sha256": sha(Path(__file__))}
    meta["validation"] = {"status": "PASS", "figures": checks, "new_experiment": False,
                          "numeric_policy": "Retained source values, exact unit conversion, paired subtraction and saved-case means only."}
    target = args.output_dir / "figure_metadata.json"
    target.write_text(json.dumps(meta, ensure_ascii=False, indent=2)+"\n")
    parts = ["# Figure captions and assembly instructions", "", "All figures use the frozen evidence commit "+COMMIT+". PNGs are 300 dpi; PDFs are vector exports. No figure preview was opened.", ""]
    for key, record in meta["figures"].items():
        parts += ["## "+key+". "+record["title"], "", record["caption"], "", "Assembly instruction: "+record["caption_instructions"], "",
                  "Sources: "+"; ".join(sorted(set("["+s["citation_id"]+"]" for s in record["sources"] if s.get("citation_id"))))+".", ""]
    (args.output_dir/"figure_captions.md").write_text("\n".join(parts))
    print(json.dumps({"status": "PASS", "figures": checks, "metadata": str(target)}, indent=2))


if __name__ == "__main__":
    main()
