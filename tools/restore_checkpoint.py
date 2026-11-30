"""Recover Physics-Guided Learning and Decision Systems from an offline bundle."""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path, PurePosixPath
import platform
import re
import subprocess
import sys
import time
from datetime import datetime, timezone


PROJECT_TITLE = "Physics-Guided Learning and Decision Systems"
PROJECT_SUBTITLE = "Physical Modeling, Counterfactual Prediction, and Risk-Aware Decision-Making"
VERSION = "v0.16.3"
REPOSITORY = "ReviveCoding/physics-guided-learning-decisions"
ORIGIN = "https://github.com/ReviveCoding/physics-guided-learning-decisions.git"
BUNDLE_BASENAME = f"physics-guided-learning-decisions-{VERSION}.bundle"
CONTINUATION_BRANCH = "continue/" + VERSION
STUDY_TREE = "9f4728a0f119c4dfc6441a16831649a120d07cc8"
BASE_COMMIT = "f0eaa04089cb1f30ee281dfe84165861cd914af7"
BASE_PAYLOAD = "WorldMechanics-v0.16.0-portable-payload.tar"
BASE_BYTES = 3922722816
BASE_SHA256 = "f3419e0970feffd52f7691deba81e2a0a7702c0292687cc02603915005f6f0dd"
MANIFEST_NAME = "LATEST_CHECKPOINT.json"
CHECKSUM_NAME = "LATEST_SHA256SUMS.txt"
PACKAGES = {
    "numpy": "2.3.5", "scipy": "1.17.0", "scikit-learn": "1.8.0",
    "joblib": "1.5.3", "threadpoolctl": "3.6.0", "pandas": "2.2.3",
    "matplotlib": "3.10.8", "Pillow": "13.0.0",
}
BASE_FILES = {
    "restore_from_backup.sh": "b70fe5ec9aa5c45a3297a11fdab14271fa2fe9aec4e7efc4e19665cb9ef958f7",
    "PAYLOAD_SHA256SUMS.txt": "19798ef67c4fb1c26d0439b1bed0652a129d03daa33359ff80c3579ffcf7a9d1",
}
PAYLOAD_FILES = {
    "worldmechanics_portable.py": "6c34827a8474f7d7ae9dcadd9cf82344bda87e907abfb675d39cae933a68adf3",
    "run-python.sh": "7ef280fe4f7a8f73f92f8dfeeb6beb261c8689786a4817f3d0c62dc5f477bf41",
    "ORIGINALS_MANIFEST.json": "ed3996835446664194b5e9f1bbe9b4dd745bca2cfecaf756e5bd0c6cdfbdbb04",
    "SOURCE_MANIFEST.json": "30e0536836f9a3f9cc76226491142905e505113bf53bf60cb50034b37228fb6a",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def utc() -> str:
    return datetime.now(timezone.utc).isoformat()


def sha256(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def read_json(path: Path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f"Duplicate JSON key in {path.name}: {key}")
            result[key] = value
        return result

    def reject_constant(value):
        raise ValueError(f"Non-finite JSON value: {value}")

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique, parse_constant=reject_constant)


def safe_relative(name) -> bool:
    if not isinstance(name, str) or not name:
        return False
    relative = PurePosixPath(name)
    return bool(
        not relative.is_absolute() and relative.as_posix() == name
        and name != "." and ".." not in relative.parts
        and "\\" not in name and ":" not in name
        and all(32 <= ord(char) != 127 for char in name)
    )


def no_symlinks(path: Path) -> Path:
    absolute = path.absolute()
    for component in (absolute, *absolute.parents):
        require(not component.is_symlink(), f"Symbolic link is not permitted: {component}")
    return absolute.resolve()


def local_file(root: Path, name: str) -> Path:
    require(safe_relative(name), f"Unsafe relative path: {name}")
    path = no_symlinks(root / name)
    require(path.is_relative_to(root.resolve()) and path.is_file(), f"Missing or unsafe file: {name}")
    return path


def require_disjoint(backup: Path, workspace: Path) -> None:
    require(
        not workspace.is_relative_to(backup) and not backup.is_relative_to(workspace),
        "Backup and workspace must be separate, non-overlapping directories",
    )


def new_target(path: Path) -> Path:
    resolved = no_symlinks(path)
    require(not resolved.exists(), f"Recovery output already exists: {path}")
    return resolved


def validate_manifest(value: dict) -> dict:
    required = {"schema_version", "project_title", "project_subtitle", "repository", "version", "tag", "commit", "study_tree", "bundle"}
    require(isinstance(value, dict), "Checkpoint manifest must be an object")
    require(required <= value.keys() and not value.keys() - required - {"created_utc"}, "Unexpected checkpoint manifest fields")
    require(type(value["schema_version"]) is int and value["schema_version"] == 1, "Unsupported checkpoint schema")
    require(value["project_title"] == PROJECT_TITLE and value["project_subtitle"] == PROJECT_SUBTITLE, "Project title or subtitle mismatch")
    require(value["repository"] == REPOSITORY and value["version"] == VERSION and value["tag"] == VERSION, "Repository or release identity mismatch")
    require(isinstance(value["commit"], str) and re.fullmatch(r"[0-9a-f]{40}", value["commit"]), "Invalid commit SHA")
    require(value["study_tree"] == STUDY_TREE, "Historical study tree contract changed")
    if "created_utc" in value:
        require(isinstance(value["created_utc"], str), "created_utc must be a string")
    bundle = value["bundle"]
    require(isinstance(bundle, dict) and set(bundle) == {"path", "size_bytes", "sha256"}, "Invalid bundle manifest")
    require(safe_relative(bundle["path"]), "Unsafe bundle path")
    pattern = rf"overlays/{re.escape(VERSION)}-([0-9a-f]{{7,40}})/{re.escape(BUNDLE_BASENAME)}"
    match = re.fullmatch(pattern, bundle["path"])
    require(match is not None and value["commit"].startswith(match[1]), "Bundle path does not identify the pinned commit")
    require(type(bundle["size_bytes"]) is int and bundle["size_bytes"] > 0, "Invalid bundle byte size")
    require(isinstance(bundle["sha256"], str) and re.fullmatch(r"[0-9a-f]{64}", bundle["sha256"]), "Invalid bundle SHA-256")
    return value


def checksum_entries(path: Path) -> dict[str, str]:
    result = {}
    for line in path.read_text(encoding="ascii").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64}) [ *]([A-Za-z0-9._/-]+)", line)
        require(match is not None and safe_relative(match[2]), "Invalid or unsafe checksum entry")
        require(match[2] not in result, "Duplicate checksum path")
        result[match[2]] = match[1]
    return result


def verify_package(backup: Path) -> tuple[dict, dict]:
    manifest_path = local_file(backup, MANIFEST_NAME)
    manifest = validate_manifest(read_json(manifest_path))
    entries = checksum_entries(local_file(backup, CHECKSUM_NAME))
    required = {MANIFEST_NAME, "restore_latest.sh", "restore_checkpoint.py", manifest["bundle"]["path"]}
    require(set(entries) == required, "Latest checksum list must cover exactly the manifest, two recovery tools and bundle")
    files = {}
    for name, expected in entries.items():
        path = local_file(backup, name)
        actual = sha256(path)
        require(actual == expected, f"Package SHA-256 mismatch: {name}")
        files[name] = {"size_bytes": path.stat().st_size, "sha256": actual}
    require(files[manifest["bundle"]["path"]] == {key: manifest["bundle"][key] for key in ("size_bytes", "sha256")}, "Bundle metadata and checksum list disagree")
    require(sha256(Path(__file__).resolve()) == entries["restore_checkpoint.py"], "Running helper differs from the delivered helper")
    for name, expected in BASE_FILES.items():
        require(sha256(local_file(backup, name)) == expected, f"Original bootstrap file changed: {name}")
    require(local_file(backup, BASE_PAYLOAD).stat().st_size == BASE_BYTES, "Original payload size changed")
    return manifest, files


def bundle_header(path: Path) -> dict:
    refs = {}
    with path.open("rb") as stream:
        magic = stream.readline(100)
        require(magic in (b"# v2 git bundle\n", b"# v3 git bundle\n"), "Invalid Git bundle header")
        total = len(magic)
        while True:
            line = stream.readline(65537)
            total += len(line)
            require(line and len(line) <= 65536 and total <= 1048576, "Invalid or excessive bundle header")
            if line == b"\n":
                break
            require(not line.startswith(b"-"), "Incremental bundle has prerequisite commits; a full bundle is required")
            if line.startswith(b"@"):
                require(line == b"@object-format=sha1\n", "Unsupported or filtered bundle capability")
                continue
            text = line.decode("ascii").rstrip("\n")
            match = re.fullmatch(r"([0-9a-f]{40}) (HEAD|refs/[A-Za-z0-9._/-]+)", text)
            require(match is not None and match[2] not in refs, "Invalid or duplicate bundle reference")
            refs[match[2]] = match[1]
    require(refs, "Bundle contains no references")
    return {"version": 2 if magic.startswith(b"# v2") else 3, "prerequisite_count": 0, "refs": refs}


def git_environment() -> dict:
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_TERMINAL_PROMPT="0", GIT_NO_REPLACE_OBJECTS="1", PYTHONDONTWRITEBYTECODE="1")
    return env


def command(arguments: list[str], log: Path, cwd: Path | None = None, env: dict | None = None) -> str:
    result = subprocess.run(arguments, cwd=cwd, env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    with log.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(arguments) + "\n" + result.stdout + "\n")
    require(result.returncode == 0, f"Command failed ({result.returncode}); see {log.name}: {arguments[0]}")
    return result.stdout.strip()


def dependency_contract(originals: dict, expected: dict, restored: dict) -> dict:
    require(isinstance(originals, dict) and originals.get("commit") == BASE_COMMIT, "Original archive manifest identity changed")
    items = originals.get("items")
    require(isinstance(items, list) and len(items) == 16, "Expected sixteen original archives")
    names, dependencies = set(), {}
    for item in items:
        require(isinstance(item, dict) and safe_relative(item.get("name")), "Invalid original archive entry")
        require("/" not in item["name"] and item["name"].endswith(".zip") and item["name"] not in names, "Duplicate or unsafe original archive name")
        names.add(item["name"])
        require(isinstance(item.get("sha256"), str) and re.fullmatch(r"[0-9a-f]{64}", item["sha256"]), "Invalid original archive hash")
        if item.get("role") == "required_dependency":
            dependencies[item["name"]] = item["sha256"]
    require(len(dependencies) == 15, "Expected fifteen historical dependencies")
    require(dependencies == expected == restored, "Historical dependency hash contract changed")
    return dependencies


def validate_base_report(report: dict, payload: Path, base: Path) -> dict:
    require(isinstance(report, dict), "Original restoration receipt must be an object")
    expected = {"status": "passed", "git_commit": BASE_COMMIT, "dependencies_restored": 15,
                "restored_files_verified": 8103, "restored_bytes_verified": 3617522552,
                "restored_crc_mismatches": 0, "restored_sha256_mismatches": 0,
                "saved_data_checks_passed": 223, "packaged_study_files_verified": 506,
                "repository_unchanged": True, "full_training_repeated": False,
                "new_research_experiments_run": False}
    require(all(type(report.get(key)) is type(value) and report.get(key) == value for key, value in expected.items()), "Original restoration receipt did not pass the expected scope")
    require(all(isinstance(report.get(key), str) for key in ("payload_root", "destination", "host")), "Original restoration receipt lacks its execution paths or host")
    require(Path(report["payload_root"]).resolve() == payload and Path(report["destination"]).resolve() == base, "Base receipt belongs to another workspace")
    require(isinstance(report.get("native_libraries_loaded"), list) and len(report["native_libraries_loaded"]) == 6, "Expected six verified native libraries")
    require(all(isinstance(name, str) and safe_relative(name) for name in report["native_libraries_loaded"]), "Invalid native-library paths in original receipt")
    return report


def verify_base(workspace: Path) -> dict:
    payload, base = workspace / "payload", workspace / "base"
    for name, expected in PAYLOAD_FILES.items():
        require(sha256(local_file(payload, name)) == expected, f"Extracted base identity mismatch: {name}")
    marker = read_json(local_file(workspace, "receipts/BOOTSTRAP_BASE.json"))
    require(marker == {"schema_version": 1, "status": "passed", "payload_size_bytes": BASE_BYTES, "payload_sha256": BASE_SHA256}, "Base bootstrap confirmation is missing or invalid")
    return validate_base_report(read_json(local_file(base, "receipts/RESTORE_VERIFICATION.json")), payload, base)


def validate_evidence_receipt(value: dict) -> None:
    require(isinstance(value, dict) and isinstance(value.get("audit"), dict) and isinstance(value.get("manifest"), dict), "Invalid latest saved-data receipt")
    require(value.get("status") == "passed" and value["audit"].get("checks_passed") == 223
            and value.get("source_unchanged") is True and value["manifest"].get("complete_coverage") is True
            and value["manifest"].get("files_verified") == 506, "Latest saved-data verification failed")


def validate_publication_receipt(value: dict) -> None:
    require(isinstance(value, dict) and isinstance(value.get("manifest"), dict), "Invalid latest publication receipt")
    require(value.get("status") == "passed" and value["manifest"].get("complete_coverage") is True
            and type(value["manifest"].get("files_verified")) is int and value["manifest"]["files_verified"] >= 6,
            "Latest publication verification failed")


WORKSPACE_LAUNCHER = '''#!/usr/bin/env bash
set -euo pipefail
workspace_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
payload_dir="$workspace_dir/payload"
python_relative=$(cat "$payload_dir/runtime/python-relative-path.txt")
case "$python_relative" in runtime/python/*/bin/python3.12) ;; *) printf '%s\\n' 'Unexpected runtime locator' >&2; exit 1 ;; esac
case "/$python_relative/" in */../*|*/./*|*//* ) printf '%s\\n' 'Unsafe runtime locator' >&2; exit 1 ;; esac
unset PYTHONHOME
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$payload_dir/runtime/site-packages"
export WM_BASE="$workspace_dir/base/baseline"
export WM_RUN_ROOT="${WM_RUN_ROOT:-$workspace_dir/runs/manual}"
export MPLCONFIGDIR="$workspace_dir/runtime-cache/matplotlib"
export XDG_CACHE_HOME="$workspace_dir/runtime-cache"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
exec "$payload_dir/$python_relative" "$@"
'''


def restore(backup: Path, workspace: Path, receipt: dict) -> None:
    receipts = workspace / "receipts"
    log = receipts / "latest-restore.log"
    log.touch(exist_ok=False)
    manifest, files = verify_package(backup)
    base_report = verify_base(workspace)
    require(platform.system() == "Linux" and platform.machine() == "x86_64", "Linux x86_64 is required")
    require(platform.python_version() == "3.12.14", "Use the included Python 3.12.14 runtime")
    versions = {name: importlib.metadata.version(name) for name in PACKAGES}
    require(versions == PACKAGES, "Included runtime package versions do not match")
    bundle = local_file(backup, manifest["bundle"]["path"])
    header = bundle_header(bundle)
    require("refs/tags/" + VERSION in header["refs"], "Bundle omits the pinned release tag")
    require(manifest["commit"] in header["refs"].values(), "Bundle omits the pinned commit reference")
    receipt.update(manifest_sha256=sha256(backup / MANIFEST_NAME), package_files=files,
                   base_payload={"file": BASE_PAYLOAD, "size_bytes": BASE_BYTES, "sha256": BASE_SHA256,
                                 "verification": "Pinned original bootstrap executed sha256sum before extraction"},
                   runtime_versions=versions, bundle=manifest["bundle"], bundle_header=header)
    env = git_environment()
    checker = new_target(receipts / "bundle-check.git")
    command(["git", "init", "--bare", "--quiet", str(checker)], log, env=env)
    command(["git", "-C", str(checker), "bundle", "verify", str(bundle)], log, env=env)
    repository = new_target(workspace / "repository")
    launcher = new_target(workspace / "run-python.sh")
    command(["git", "clone", "--no-checkout", str(bundle), str(repository)], log, env=env)
    commit = manifest["commit"]
    tag_commit = command(["git", "-C", str(repository), "rev-parse", VERSION + "^{commit}"], log, env=env)
    require(tag_commit == commit, "Release tag does not resolve to the pinned commit")
    command(["git", "-C", str(repository), "checkout", "--quiet", "-b", CONTINUATION_BRANCH, commit], log, env=env)
    require(command(["git", "-C", str(repository), "rev-parse", "HEAD"], log, env=env) == commit, "Restored commit mismatch")
    require(command(["git", "-C", str(repository), "rev-parse", "HEAD:study"], log, env=env) == STUDY_TREE, "Restored historical study tree changed")
    command(["git", "-C", str(repository), "remote", "set-url", "origin", ORIGIN], log, env=env)
    expected = read_json(local_file(repository, "study/INPUT_SHA256.json"))
    dependencies = dependency_contract(
        read_json(local_file(workspace / "payload", "ORIGINALS_MANIFEST.json")),
        expected, read_json(local_file(workspace / "base/baseline", "sources.json")),
    )
    for name in ("study/code/restore.py", "study/requirements.txt", "requirements-ci.txt", "tools/verify_evidence.py"):
        require(sha256(local_file(repository, name)) == sha256(local_file(workspace / "base/repository", name)), f"Base runtime or restoration contract changed: {name}")
    with launcher.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(WORKSPACE_LAUNCHER)
    launcher.chmod(0o755)
    evidence_path = new_target(receipts / "LATEST_EVIDENCE_VERIFICATION.json")
    publication_path = new_target(receipts / "LATEST_PUBLICATION_VERIFICATION.json")
    command(["bash", str(launcher), str(repository / "tools/verify_evidence.py"), "--study-dir", str(repository / "study"), "--report", str(evidence_path)], log, cwd=repository, env=env)
    evidence = read_json(evidence_path)
    validate_evidence_receipt(evidence)
    command(["bash", str(launcher), str(repository / "tools/verify_publication.py"), "--repo-dir", str(repository), "--report", str(publication_path)], log, cwd=repository, env=env)
    publication = read_json(publication_path)
    validate_publication_receipt(publication)
    require(not command(["git", "--no-optional-locks", "-C", str(repository), "status", "--porcelain", "--untracked-files=all"], log, env=env), "Restored latest repository changed during verification")
    require(not command(["git", "--no-optional-locks", "-C", str(workspace / "base/repository"), "status", "--porcelain", "--untracked-files=all"], log, env=env), "Base repository changed during verification")
    receipt.update(status="passed", version=VERSION, git_commit=commit, release_tag=VERSION,
                   continuation_branch=CONTINUATION_BRANCH, origin=ORIGIN, study_tree=STUDY_TREE,
                   dependency_hashes=dependencies, original_archives_verified=16,
                   dependencies_restored=15, restored_files_verified=8103,
                   restored_bytes_verified=3617522552, restored_sha256_mismatches=0,
                   restored_crc_mismatches=0, native_libraries_loaded=base_report["native_libraries_loaded"],
                   base_receipt_sha256=sha256(workspace / "base/receipts/RESTORE_VERIFICATION.json"),
                   saved_data_checks_passed=223, packaged_study_files_verified=evidence["manifest"]["files_verified"],
                   publication_files_verified=publication["manifest"]["files_verified"],
                   latest_evidence_receipt_sha256=sha256(evidence_path),
                   latest_publication_receipt_sha256=sha256(publication_path),
                   launcher_sha256=sha256(launcher), repository_unchanged=True,
                   base_repository_unchanged=True, bootstrap_host=base_report["host"],
                   same_host_as_this_bootstrap=base_report["host"] == platform.node())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backup-dir", required=True, type=Path)
    parser.add_argument("--workspace", required=True, type=Path)
    args = parser.parse_args()
    started = time.monotonic()
    receipt = {"schema_version": 1, "status": "failed", "operation": "latest_offline_restore",
               "project_title": PROJECT_TITLE, "project_subtitle": PROJECT_SUBTITLE,
               "repository": REPOSITORY,
               "started_utc": utc(), "host": platform.node(), "platform": platform.platform(),
               "python": platform.python_version(), "full_training_repeated": False,
               "new_research_experiments_run": False, "network_commands_invoked": False,
               "physical_computer_scope": "This receipt identifies the execution host; it does not establish a separate physical-machine test."}
    report = None
    try:
        backup, workspace = no_symlinks(args.backup_dir), no_symlinks(args.workspace)
        require(backup.is_dir() and workspace.is_dir(), "Backup and bootstrapped workspace must exist")
        require_disjoint(backup, workspace)
        receipts = no_symlinks(workspace / "receipts")
        require(receipts.is_dir(), "Run restore_latest.sh first to create the workspace receipts")
        candidate = receipts / "LATEST_RESTORE_VERIFICATION.json"
        require(not candidate.exists() and not candidate.is_symlink(), "Latest restore receipt already exists; use a new workspace")
        report = candidate
        receipt.update(backup_directory=str(backup), workspace=str(workspace))
        restore(backup, workspace, receipt)
    except (OSError, ValueError, TypeError, KeyError, RuntimeError, subprocess.SubprocessError, importlib.metadata.PackageNotFoundError) as error:
        receipt.update(error_type=type(error).__name__, error=str(error))
    receipt.update(finished_utc=utc(), elapsed_seconds=round(time.monotonic() - started, 3))
    if report is not None:
        try:
            with report.open("x", encoding="utf-8") as stream:
                json.dump(receipt, stream, ensure_ascii=False, indent=2)
                stream.write("\n")
        except OSError as error:
            print(f"Could not write restore receipt: {error}", file=sys.stderr)
            return 1
    if receipt["status"] != "passed":
        print(f"Latest recovery failed: {receipt.get('error', 'unknown error')}", file=sys.stderr)
        return 1
    print(f"Latest recovery passed: {receipt['git_commit']} on {CONTINUATION_BRANCH}")
    print(f"Receipt: {report}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
