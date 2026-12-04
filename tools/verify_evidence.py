"""Verify a WM16 release and recompute its audit without changing its files."""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import math
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import sys
import tempfile
import time


EXPECTED_AUDIT_CHECKS = 223
NUMERIC_TOLERANCE = 1e-10
REQUIRED_VERSIONS = {
    "numpy": "2.3.5",
    "scipy": "1.17.0",
    "threadpoolctl": "3.6.0",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def read_json(path: Path):
    def reject_constant(value):
        raise ValueError(f"Non-finite JSON value in {path.name}: {value}")

    def unique_keys(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f"Duplicate JSON key in {path.name}: {key}")
            result[key] = value
        return result

    return json.loads(
        path.read_text(encoding="utf-8"),
        parse_constant=reject_constant,
        object_pairs_hook=unique_keys,
    )


def verify_manifest(study: Path) -> dict:
    manifest_path = study / "CONTENTS_SHA256.json"
    manifest = read_json(manifest_path)
    require(isinstance(manifest, dict) and manifest, "Empty or invalid hash manifest")
    for name, expected in manifest.items():
        relative = PurePosixPath(name)
        require(
            not relative.is_absolute()
            and ".." not in relative.parts
            and "\\" not in name
            and relative.as_posix() == name
            and name != "CONTENTS_SHA256.json",
            f"Invalid manifest path: {name}",
        )
        require(
            isinstance(expected, str) and re.fullmatch(r"[0-9a-f]{64}", expected),
            f"Invalid SHA-256 entry: {name}",
        )

    paths = list(study.rglob("*"))
    require(not any(path.is_symlink() for path in paths), "Study contains a symbolic link")
    files = {
        path.relative_to(study).as_posix(): path
        for path in paths
        if path.is_file() and path != manifest_path
    }
    missing = sorted(set(manifest) - set(files))
    unlisted = sorted(set(files) - set(manifest))
    require(not missing, f"Missing manifest files: {missing}")
    require(not unlisted, f"Files absent from manifest: {unlisted}")
    mismatches = [name for name, path in files.items() if digest(path) != manifest[name]]
    require(not mismatches, f"SHA-256 mismatches: {sorted(mismatches)}")
    return {
        "files_verified": len(files),
        "manifest_sha256": digest(manifest_path),
        "complete_coverage": True,
    }


def verify_formats(study: Path) -> dict:
    import numpy as np

    json_files = sorted(study.rglob("*.json"))
    for path in json_files:
        read_json(path)

    array_files = sorted(study.rglob("*.npz"))
    arrays = 0
    result_files = 0
    result_arrays = 0
    for path in array_files:
        with np.load(path, allow_pickle=False) as bundle:
            require(len(bundle.files) == len(set(bundle.files)), f"Repeated NPZ key: {path.name}")
            for name in bundle.files:
                value = bundle[name]
                require(not value.dtype.hasobject, f"Object array: {path.name}:{name}")
                arrays += 1
            if path.is_relative_to(study / "results"):
                result_files += 1
                result_arrays += len(bundle.files)

    python_files = sorted((study / "code").glob("*.py"))
    require(python_files, "Study code directory has no Python sources")
    for path in [*python_files, Path(__file__).resolve()]:
        compile(path.read_bytes(), str(path), "exec", dont_inherit=True)

    return {
        "json_files": len(json_files),
        "npz_files": len(array_files),
        "npz_arrays": arrays,
        "result_npz_files": result_files,
        "result_npz_arrays": result_arrays,
        "study_python_files_compiled": len(python_files),
        "verification_script_compiled": True,
        "pickle_loading": False,
    }


def compare_values(expected, actual, path="diagnostics") -> None:
    require(type(expected) is type(actual), f"Type changed at {path}")
    if isinstance(expected, dict):
        require(expected.keys() == actual.keys(), f"Keys changed at {path}")
        for key in expected:
            compare_values(expected[key], actual[key], f"{path}.{key}")
    elif isinstance(expected, list):
        require(len(expected) == len(actual), f"Length changed at {path}")
        for index, (before, after) in enumerate(zip(expected, actual)):
            compare_values(before, after, f"{path}[{index}]")
    elif isinstance(expected, float):
        require(
            math.isclose(expected, actual, rel_tol=NUMERIC_TOLERANCE, abs_tol=NUMERIC_TOLERANCE),
            f"Numeric result changed at {path}: {expected} != {actual}",
        )
    else:
        require(expected == actual, f"Value changed at {path}: {expected} != {actual}")


def recompute_audit(study: Path) -> dict:
    saved_audit = read_json(study / "results/v16_audit.json")
    saved_diagnostics = read_json(study / "results/diagnostics.json")
    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="wm16-verification-") as temporary:
        root = Path(temporary)
        copied = root / "study"
        outputs = {"v16_audit.json", "diagnostics.json"}

        def omit_expected(directory, names):
            return outputs.intersection(names) if Path(directory) == study / "results" else set()

        shutil.copytree(study, copied, ignore=omit_expected)
        for name in outputs:
            require(not os.path.lexists(copied / "results" / name), f"Expected absent before audit: {name}")
        baseline = root / "baseline"
        baseline.mkdir()
        environment = os.environ.copy()
        environment.update(
            WM_RUN_ROOT=str(copied),
            WM_BASE=str(baseline),
            PYTHONDONTWRITEBYTECODE="1",
            OMP_NUM_THREADS="1",
            OPENBLAS_NUM_THREADS="1",
            MKL_NUM_THREADS="1",
            NUMEXPR_NUM_THREADS="1",
        )
        result = subprocess.run(
            [sys.executable, "-B", str(copied / "code/audit.py")],
            cwd=copied,
            env=environment,
            capture_output=True,
            text=True,
            timeout=600,
            check=False,
        )
        require(
            result.returncode == 0,
            f"Audit process failed ({result.returncode}): {result.stdout}\n{result.stderr}",
        )
        for name in outputs:
            path = copied / "results" / name
            require(path.is_file() and not path.is_symlink(), f"Audit failed to generate {name}")
        audit = read_json(copied / "results/v16_audit.json")
        diagnostics = read_json(copied / "results/diagnostics.json")
        checks = audit.get("checks", {})
        require(audit.get("passed") is True, "Recomputed audit did not pass")
        require(audit.get("n") == EXPECTED_AUDIT_CHECKS, "Unexpected audit check count")
        require(len(checks) == EXPECTED_AUDIT_CHECKS, "Unexpected number of named checks")
        require(all(value is True for value in checks.values()), "A recomputed audit check failed")
        require(audit.get("failures") == [], "Recomputed audit contains failures")
        require(audit == saved_audit, "Recomputed audit differs from saved audit")
        compare_values(saved_diagnostics, diagnostics)

    return {
        "checks_passed": EXPECTED_AUDIT_CHECKS,
        "audit_matches_saved": True,
        "diagnostics_match_saved": True,
        "diagnostics_identical": diagnostics == saved_diagnostics,
        "numeric_relative_tolerance": NUMERIC_TOLERANCE,
        "numeric_absolute_tolerance": NUMERIC_TOLERANCE,
        "elapsed_seconds": round(time.monotonic() - started, 3),
        "stdout": result.stdout.strip(),
        "historical_seed_source": "historical_registry.npz",
        "execution_directory": "temporary copy",
        "full_training_repeated": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--study-dir", type=Path, default=Path("study"))
    parser.add_argument("--report", type=Path, default=Path("build/verification.json"))
    arguments = parser.parse_args()
    study = arguments.study_dir.resolve()
    report_path = arguments.report.resolve()
    if report_path.is_relative_to(study):
        parser.error("Write the receipt outside the study directory")
    report = {
        "schema_version": 1,
        "status": "failed",
        "python": sys.version.split()[0],
        "git_commit": os.environ.get("GITHUB_SHA"),
    }
    try:
        require(sys.version_info[:2] == (3, 12), "Use Python 3.12 for this verification")
        require(study.is_dir(), "Study directory is missing")
        versions = {name: importlib.metadata.version(name) for name in REQUIRED_VERSIONS}
        require(versions == REQUIRED_VERSIONS, f"Dependency versions differ: {versions}")
        report["dependencies"] = versions
        report["manifest"] = verify_manifest(study)
        report["formats"] = verify_formats(study)
        report["audit"] = recompute_audit(study)
        require(verify_manifest(study) == report["manifest"], "Study changed during verification")
        report["source_unchanged"] = True
        report["status"] = "passed"
    except Exception as error:
        report["error"] = str(error)

    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, allow_nan=False))
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as handle:
            handle.write("## WM16 evidence verification\n\n")
            handle.write(f"Status: {report['status']}\n\n")
            if report["status"] == "passed":
                handle.write(f"Recomputed audit: {report['audit']['checks_passed']} / {EXPECTED_AUDIT_CHECKS}\n\n")
                handle.write(f"Files verified by SHA-256: {report['manifest']['files_verified']}\n\n")
                handle.write(
                    f"Result arrays read: {report['formats']['result_npz_arrays']} "
                    f"across {report['formats']['result_npz_files']} files\n\n"
                )
                handle.write("Saved diagnostics match; source files are unchanged.\n")
            else:
                handle.write("See the verification receipt and job log for the failed check.\n")
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
