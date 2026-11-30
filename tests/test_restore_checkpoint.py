"""Small safety and identity fixtures; these do not perform a payload restoration."""

import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile
import unittest


sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / "tools/restore_checkpoint.py"
SHELL = ROOT / "tools/restore_latest.sh"
SPEC = importlib.util.spec_from_file_location("restore_checkpoint", HELPER)
recovery = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(recovery)


def manifest():
    return {
        "schema_version": 1, "repository": recovery.REPOSITORY,
        "project_title": recovery.PROJECT_TITLE, "project_subtitle": recovery.PROJECT_SUBTITLE,
        "version": recovery.VERSION, "tag": recovery.VERSION,
        "commit": "1" * 40, "study_tree": recovery.STUDY_TREE,
        "bundle": {"path": "overlays/v0.16.3-111111111111/physics-guided-learning-decisions-v0.16.3.bundle",
                   "size_bytes": 123, "sha256": "a" * 64},
    }


class RecoverySafetyTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="wm-recovery-test-")
        self.root = Path(self.temporary.name)

    def tearDown(self):
        self.temporary.cleanup()

    def test_manifest_identity_and_types(self):
        self.assertEqual(recovery.validate_manifest(manifest())["commit"], "1" * 40)
        changes = [("commit", True), ("tag", "v0.16.0"), ("repository", "other/repo"),
                   ("study_tree", "0" * 40), ("schema_version", True)]
        for key, value in changes:
            with self.subTest(key=key):
                data = manifest()
                data[key] = value
                with self.assertRaises(ValueError):
                    recovery.validate_manifest(data)
        for key, value in [("size_bytes", True), ("path", "../escape.bundle"),
                           ("path", "overlays/v0.16.3-2222222/physics-guided-learning-decisions-v0.16.3.bundle"),
                           ("sha256", "not-a-hash")]:
            with self.subTest(bundle_key=key, value=value):
                data = manifest()
                data["bundle"][key] = value
                with self.assertRaises(ValueError):
                    recovery.validate_manifest(data)

    def test_renamed_project_identity_is_required(self):
        current = manifest()
        self.assertEqual(current["project_title"], "Physics-Guided Learning and Decision Systems")
        self.assertEqual(current["project_subtitle"], "Physical Modeling, Counterfactual Prediction, and Risk-Aware Decision-Making")
        self.assertEqual(current["repository"], "ReviveCoding/physics-guided-learning-decisions")
        self.assertEqual(recovery.ORIGIN, "https://github.com/ReviveCoding/physics-guided-learning-decisions.git")
        self.assertEqual(recovery.CONTINUATION_BRANCH, "continue/v0.16.3")
        changes = [("project_title", "WorldMechanics"), ("project_subtitle", "Physical modeling"),
                   ("repository", "ReviveCoding/WorldMechanics"), ("version", "v0.16.2"), ("tag", "v0.16.2")]
        for key, value in changes:
            with self.subTest(key=key):
                data = copy.deepcopy(current)
                data[key] = value
                with self.assertRaises(ValueError):
                    recovery.validate_manifest(data)
        for key in ["project_title", "project_subtitle"]:
            data = copy.deepcopy(current)
            del data[key]
            with self.assertRaises(ValueError):
                recovery.validate_manifest(data)

    @unittest.skipUnless(platform.system() == "Linux" and shutil.which("bash") and shutil.which("git"), "Linux tools are required")
    def test_renamed_bundle_paths_in_python_and_shell(self):
        current = manifest()
        recovery.validate_manifest(current)
        rejected = ["overlays/v0.16.2-111111111111/WorldMechanics-v0.16.2.bundle",
                    "overlays/v0.16.3-111111111111/WorldMechanics-v0.16.3.bundle"]
        for path in rejected:
            data = copy.deepcopy(current)
            data["bundle"]["path"] = path
            with self.assertRaises(ValueError):
                recovery.validate_manifest(data)
        for index, bundle_path in enumerate([current["bundle"]["path"], *rejected]):
            with self.subTest(bundle_path=bundle_path):
                backup = self.root / f"backup-{index}"
                backup.mkdir()
                shutil.copyfile(SHELL, backup / "restore_latest.sh")
                shutil.copyfile(HELPER, backup / "restore_checkpoint.py")
                data = copy.deepcopy(current)
                data["bundle"]["path"] = bundle_path
                (backup / "LATEST_CHECKPOINT.json").write_text(json.dumps(data))
                bundle = backup / bundle_path
                bundle.parent.mkdir(parents=True)
                bundle.write_bytes(b"path-validation fixture only")
                names = ["LATEST_CHECKPOINT.json", "restore_latest.sh", "restore_checkpoint.py", bundle_path]
                (backup / "LATEST_SHA256SUMS.txt").write_text("".join(
                    hashlib.sha256((backup / name).read_bytes()).hexdigest() + "  " + name + "\n" for name in names))
                workspace = self.root / f"workspace-{index}"
                result = subprocess.run(["bash", str(backup / "restore_latest.sh"), str(workspace)], capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0)
                if index == 0:
                    self.assertIn("Missing original backup file: restore_from_backup.sh", result.stderr)
                else:
                    self.assertIn("Unexpected latest checksum path", result.stderr)
                self.assertFalse((workspace / "payload").exists())
                self.assertFalse((workspace / "base").exists())

    def test_duplicate_json_and_nonfinite_rejected(self):
        path = self.root / "manifest.json"
        for text in ('{"commit":"first","commit":"second"}', '{"value":NaN}'):
            path.write_text(text)
            with self.assertRaises(ValueError):
                recovery.read_json(path)

    def test_checksum_paths_duplicates_and_format(self):
        path = self.root / "sums.txt"
        path.write_text("a" * 64 + "  safe/file.txt\n")
        self.assertEqual(recovery.checksum_entries(path), {"safe/file.txt": "a" * 64})
        for text in ("a" * 64 + "  ../outside\n", "a" * 64 + "  /absolute\n",
                     ("a" * 64 + "  repeated\n") * 2, "not-a-checksum\n"):
            path.write_text(text)
            with self.assertRaises(ValueError):
                recovery.checksum_entries(path)

    def test_symlink_and_overlap_rejected(self):
        target = self.root / "target"
        target.mkdir()
        link = self.root / "linked"
        link.symlink_to(target, target_is_directory=True)
        with self.assertRaises(ValueError):
            recovery.no_symlinks(link / "new")
        for left, right in [(target, target), (target, target / "child"), (target / "child", target)]:
            with self.assertRaises(ValueError):
                recovery.require_disjoint(left, right)
        recovery.require_disjoint(target, self.root / "separate")

    def test_dangling_receipt_and_directory_targets_rejected(self):
        for name in ["LATEST_EVIDENCE_VERIFICATION.json", "LATEST_PUBLICATION_VERIFICATION.json", "bundle-check.git"]:
            link = self.root / name
            link.symlink_to(self.root / ("outside-" + name))
            with self.assertRaises(ValueError):
                recovery.new_target(link)
            self.assertFalse((self.root / ("outside-" + name)).exists())

    def test_malformed_base_receipt_rejected(self):
        good = {"status": "passed", "git_commit": recovery.BASE_COMMIT,
                "dependencies_restored": 15, "restored_files_verified": 8103,
                "restored_bytes_verified": 3617522552, "restored_crc_mismatches": 0,
                "restored_sha256_mismatches": 0, "saved_data_checks_passed": 223,
                "packaged_study_files_verified": 506, "repository_unchanged": True,
                "full_training_repeated": False, "new_research_experiments_run": False,
                "payload_root": str(self.root / "payload"), "destination": str(self.root / "base"),
                "host": "fixture", "native_libraries_loaded": [f"version{i}/dispatch.so" for i in range(6)]}
        recovery.validate_base_report(good, self.root / "payload", self.root / "base")
        for value in [[], {}, {key: value for key, value in good.items() if key != "payload_root"},
                      dict(good, destination=None), dict(good, native_libraries_loaded=[None] * 6)]:
            with self.assertRaises(ValueError):
                recovery.validate_base_report(value, self.root / "payload", self.root / "base")

    def test_malformed_child_receipts_rejected(self):
        for value in [[], {}, {"status": "passed", "audit": [], "manifest": {}},
                      {"status": "passed", "audit": {}, "manifest": []}]:
            with self.assertRaises(ValueError):
                recovery.validate_evidence_receipt(value)
            with self.assertRaises(ValueError):
                recovery.validate_publication_receipt(value)

    def test_dependency_contract_and_changed_hash(self):
        items = [{"name": f"archive-{i}.zip", "sha256": f"{i:064x}",
                  "role": "required_dependency" if i < 15 else "scientific_source"} for i in range(16)]
        originals = {"commit": recovery.BASE_COMMIT, "items": items}
        expected = {item["name"]: item["sha256"] for item in items[:15]}
        self.assertEqual(recovery.dependency_contract(originals, expected, expected), expected)
        changed = dict(expected, **{"archive-0.zip": "f" * 64})
        with self.assertRaises(ValueError):
            recovery.dependency_contract(originals, expected, changed)
        duplicated = copy.deepcopy(originals)
        duplicated["items"][-1] = duplicated["items"][0]
        with self.assertRaises(ValueError):
            recovery.dependency_contract(duplicated, expected, expected)

    @unittest.skipUnless(shutil.which("git"), "Git is required")
    def test_real_full_bundle_and_incremental_rejection(self):
        source = self.root / "source"
        env = recovery.git_environment()
        def git(*args):
            return subprocess.check_output(["git", *args], cwd=self.root, env=env, text=True, stderr=subprocess.DEVNULL).strip()
        git("init", "--quiet", "--initial-branch=main", str(source))
        (source / "data.txt").write_text("one")
        git("-C", str(source), "add", "data.txt")
        git("-C", str(source), "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "--quiet", "-m", "first")
        first = git("-C", str(source), "rev-parse", "HEAD")
        (source / "data.txt").write_text("two")
        git("-C", str(source), "add", "data.txt")
        git("-C", str(source), "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "--quiet", "-m", "second")
        git("-C", str(source), "tag", recovery.VERSION)
        full, incremental = self.root / "full.bundle", self.root / "incremental.bundle"
        git("-C", str(source), "bundle", "create", str(full), "--all")
        header = recovery.bundle_header(full)
        self.assertEqual(header["prerequisite_count"], 0)
        self.assertIn("refs/tags/" + recovery.VERSION, header["refs"])
        empty = self.root / "empty.git"
        git("init", "--bare", "--quiet", str(empty))
        git("-C", str(empty), "bundle", "verify", str(full))
        git("-C", str(source), "bundle", "create", str(incremental), first + "..HEAD")
        with self.assertRaisesRegex(ValueError, "prerequisite"):
            recovery.bundle_header(incremental)

    def test_failure_receipt_and_existing_receipt_preserved(self):
        backup, workspace = self.root / "backup", self.root / "workspace"
        backup.mkdir()
        (workspace / "receipts").mkdir(parents=True)
        command = [sys.executable, str(HELPER), "--backup-dir", str(backup), "--workspace", str(workspace)]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        receipt = workspace / "receipts/LATEST_RESTORE_VERIFICATION.json"
        self.assertEqual(json.loads(receipt.read_text())["status"], "failed")
        before = receipt.read_bytes()
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(receipt.read_bytes(), before)
        self.assertFalse((workspace / "repository").exists())

    @unittest.skipUnless(shutil.which("bash"), "Bash is required")
    def test_shell_and_generated_launcher_syntax(self):
        subprocess.run(["bash", "-n", str(SHELL)], check=True)
        subprocess.run(["bash", "-n"], input=recovery.WORKSPACE_LAUNCHER, text=True, check=True)

    @unittest.skipUnless(shutil.which("bash"), "Bash is required")
    def test_launcher_resolves_after_workspace_move(self):
        workspace = self.root / "first"
        binary = workspace / "payload/runtime/python/fixture/bin/python3.12"
        binary.parent.mkdir(parents=True)
        binary.write_text('#!/bin/sh\nprintf "%s\\n" "$WM_BASE" "$PYTHONPATH" "$1"\n')
        binary.chmod(0o755)
        (workspace / "payload/runtime/python-relative-path.txt").write_text("runtime/python/fixture/bin/python3.12\n")
        (workspace / "run-python.sh").write_text(recovery.WORKSPACE_LAUNCHER)
        moved = self.root / "moved"
        workspace.rename(moved)
        output = subprocess.check_output(["bash", str(moved / "run-python.sh"), "argument"], text=True)
        self.assertEqual(output.splitlines(), [str(moved / "base/baseline"), str(moved / "payload/runtime/site-packages"), "argument"])

    @unittest.skipUnless(platform.system() == "Linux" and shutil.which("bash") and shutil.which("git"), "Linux tools are required")
    def test_shell_preserves_nonempty_and_symlink_destinations(self):
        backup = self.root / "backup"
        backup.mkdir()
        script = backup / "restore_latest.sh"
        shutil.copyfile(SHELL, script)
        workspace = self.root / "work"
        workspace.mkdir()
        (workspace / "keep.txt").write_text("preserve")
        linked = self.root / "link"
        linked.symlink_to(workspace, target_is_directory=True)
        for target in [workspace, linked, backup / "inside"]:
            result = subprocess.run(["bash", str(script), str(target)], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
        self.assertEqual((workspace / "keep.txt").read_text(), "preserve")
        self.assertEqual(list(workspace.iterdir()), [workspace / "keep.txt"])
        self.assertFalse((backup / "inside").exists())

    @unittest.skipUnless(platform.system() == "Linux" and shutil.which("bash") and shutil.which("git"), "Linux tools are required")
    def test_shell_rejects_unsafe_checksum_before_bootstrap(self):
        backup = self.root / "backup"
        backup.mkdir()
        script = backup / "restore_latest.sh"
        shutil.copyfile(SHELL, script)
        (backup / "LATEST_SHA256SUMS.txt").write_text("a" * 64 + "  ../outside\n")
        workspace = self.root / "workspace"
        result = subprocess.run(["bash", str(script), str(workspace)], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((workspace / "payload").exists())
        self.assertFalse((workspace / "base").exists())
        receipt = workspace / "receipts/BOOTSTRAP_STATUS.json"
        self.assertEqual(json.loads(receipt.read_text())["status"], "failed")


if __name__ == "__main__":
    unittest.main()
