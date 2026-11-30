# Portable backup and recovery

The separately supplied portable package preserves the WorldMechanics v0.16.0 research checkpoint at commit `f0eaa04089cb1f30ee281dfe84165861cd914af7`, its 15 inherited dependency archives, the original WM16 archive, and an offline Linux Python environment. The package was restored from the E-drive backup into a new Linux directory on 2026-11-30. This guide describes that verified package and its existing recovery tools.

The package is separate from the GitHub source checkout and release ZIP. Later repository documentation or tooling changes do not update the checkpoint inside this backup. Its exact version is recorded in `SOURCE_MANIFEST.json` and `READY.json`.

## Package layout and identity

The backup entry point is `E:\WorldMechanics\portable`, normally `/mnt/e/WorldMechanics/portable` in WSL. Copy the complete backup directory when moving it to another drive.

| Path beside the payload archive | Purpose |
|---|---|
| `WorldMechanics-v0.16.0-portable-payload.tar` | PAX tar containing the originals, source bundle, Python runtime, installed packages, offline wheels, and recovery tools. |
| `PAYLOAD_MANIFEST.json` | Payload filename, byte size, SHA-256, format, and recorded validation status. |
| `PAYLOAD_SHA256SUMS.txt` | Checksum consumed by the restore script before extraction. |
| `restore_from_backup.sh` | Extracts the payload to a new Linux directory and runs the recovery sequence. |
| `READY.json` | Completed verification scope and links to detailed receipts. |
| `PORTABLE_RESTORE_GUIDE_KO.md` | Korean recovery instructions supplied with the backup. |
| `receipts/` | Recorded archive, runtime, restored-file, and saved-data verification. |

The payload contains these paths at its root:

| Path inside the extracted payload | Purpose |
|---|---|
| `originals/` and `ORIGINALS_MANIFEST.json` | The 16 original ZIP files, with filenames, sizes, SHA-256 digests, roles, and original source identifiers. |
| `SOURCE_MANIFEST.json` | Exact source checkpoint and digests of the bundled Git repository and source ZIP. |
| `source/WorldMechanics-v0.16.0.bundle` | Git objects and references used to recover the pinned repository without network access. |
| `source/WorldMechanics-v0.16.0.zip` | Preserved v0.16.0 source snapshot. |
| `worldmechanics_portable.py` | Existing archive-verification and clean-restoration helper. |
| `run-python.sh` | Launcher for the included Python 3.12.14 interpreter and installed packages. |
| `runtime/python/` and `runtime/site-packages/` | Relocatable Linux x86_64 Python and the packaged dependency environment. |
| `runtime/wheelhouse/` and `runtime/requirements-linux-hashes.txt` | 17 offline wheels and the version-and-hash requirements for rebuilding the package directory. |
| `rebuild_packages.sh` | Builds a new package directory from the included wheels without using a package index. |

The recorded payload contains 3,922,722,816 bytes and has SHA-256:

```text
f3419e0970feffd52f7691deba81e2a0a7702c0292687cc02603915005f6f0dd
```

The 16 original ZIP files total 3,323,622,937 bytes. Fifteen are the dependencies identified by the pinned repository's `study/INPUT_SHA256.json`. The remaining file, `WorldMechanics_v016_Experiments_and_Evidence.zip`, is the preserved WM16 scientific source; it is not an additional baseline dependency. Its SHA-256 is `fa737831e43c116c06ceff6c97a59a988b44be6e932c029ccbdf2b1a1d7fa224`.

## 1. Restore the package offline

Use Linux x86_64 or x86_64 WSL2 with Bash, Git, GNU core utilities, and GNU tar with extended-attribute support. The recorded test used Ubuntu 22.04 under WSL2. Python 3.12.14 and the declared Python dependencies are included in the payload.

The E backup uses exFAT for storage. The tar preserves Linux file metadata, symbolic links, and original source-identification attributes. Extract the runtime and restore the repository onto a native Linux filesystem such as ext4. Choose two distinct new or empty directories outside the backup:

```bash
bash /mnt/e/WorldMechanics/portable/restore_from_backup.sh \
  "$HOME/worldmechanics-payload" \
  "$HOME/worldmechanics-restored"
```

Adjust the backup path if its drive or directory changes. The first output directory receives the extracted payload. The second receives `repository/`, `baseline/`, `receipts/`, and runtime cache files. The script rejects nonempty destinations and checks the payload destination's filesystem before extraction.

The script verifies the complete tar checksum, extracts it with user extended attributes, and invokes the payload's included interpreter and restoration helper. The helper checks Python 3.12 and all eight pinned primary package versions before starting the restore. It then:

1. Checks all 16 original ZIP sizes and SHA-256 digests, streams their members to verify CRCs and record member SHA-256 digests, and checks original source-identification attributes.
2. Checks the bundled source files against `SOURCE_MANIFEST.json`, clones the local Git bundle, and checks out the exact pinned commit in detached mode.
3. Confirms that the 15 dependency hashes agree with the recovered repository, then runs that checkpoint's existing `study/code/restore.py`.
4. Compares restored dependency files directly with their source ZIP members by size, CRC, and SHA-256.
5. Loads the inherited `dispatch.so` libraries and runs the repository's 223-check saved-data verifier.
6. Confirms that the recovered repository remains unchanged and writes the final receipt.

Inspect `worldmechanics-restored/receipts/RESTORE_VERIFICATION.json` after completion. A `status` of `passed` records completion of the sequence. `SAVED_DATA_AUDIT.json` records the narrower evidence-audit result. Retain failure receipts and use a new destination for a subsequent recovery attempt.

## 2. Verify an already extracted payload

For an archive check without restoring another repository, use the existing helper with a new report path outside the payload:

```bash
WM_PAYLOAD="$HOME/worldmechanics-payload"
WM_CHECKS="$HOME/worldmechanics-archive-check"
bash "$WM_PAYLOAD/run-python.sh" "$WM_PAYLOAD/worldmechanics_portable.py" \
  verify --root "$WM_PAYLOAD" \
  --report "$WM_CHECKS/ARCHIVE_VERIFICATION.json" --require-xattrs
```

The command checks the original archives, their member CRCs and SHA-256 digests, source files, and preserved source-identification metadata. It writes the requested receipt and an adjacent `ARCHIVE_VERIFICATION_MEMBER_SHA256.json` file. It does not clone a repository, restore the historical baseline, or run the saved-data audit.

To run the full restoration sequence from an already extracted payload, choose another new or empty Linux directory:

```bash
bash "$WM_PAYLOAD/run-python.sh" "$WM_PAYLOAD/worldmechanics_portable.py" \
  restore --root "$WM_PAYLOAD" \
  --output "$HOME/worldmechanics-restored-002" --require-xattrs
```

The launcher is `run-python.sh` at the payload root. `runtime/python-relative-path.txt` identifies its included interpreter. Neither command requires a Python installation from a package index.

## 3. Inspect or rebuild the included environment

Run the packaged interpreter directly through its launcher:

```bash
bash "$HOME/worldmechanics-payload/run-python.sh" --version
```

If a separate package directory is needed, use the included wheelhouse and hash requirements:

```bash
bash "$HOME/worldmechanics-payload/rebuild_packages.sh" \
  "$HOME/worldmechanics-packages-rebuilt"
```

The rebuild command requires a new or empty target and uses `--no-index --require-hashes`. It creates the requested package directory; it does not change the launcher's configured `runtime/site-packages` path. The existing installed packages are sufficient for the documented restoration and saved-data checks.

## Recorded verification and scope

The completed records identify the following results:

| Evidence record | Recorded result |
|---|---|
| `READY.json` and `PAYLOAD_MANIFEST.json` | The transferred payload passed validation on 2026-11-30; all 16 originals were verified. |
| `receipts/RESTORE_VERIFICATION.json` | 15 dependency archives restored; 8,103 files and 3,617,522,552 bytes compared with the source ZIP members; zero CRC or SHA-256 mismatches; six native libraries loaded; repository unchanged. |
| `receipts/RUNTIME_RELOCATION.json` | Included Python 3.12.14 and pinned primary package versions loaded after relocation to a new Linux path. |
| `receipts/SAVED_DATA_AUDIT.json` | All 223 saved-data checks passed; 506 packaged study files verified; regenerated audit and diagnostics matched their saved records. |

These receipts describe a clean recovery from the actual E-drive tar into a new ext4 path on the same physical computer. They do not record a test on a separate physical computer, new model training, or a new complete experiment regeneration. The existing repository on the backup drive was preserved.

The recovered repository is the v0.16.0 checkpoint, even if this guide is read from a later documentation release. Continue work in the recovered repository without unpacking the original WM16 ZIP over its `study/` directory. Use [REPRODUCIBILITY.md](REPRODUCIBILITY.md) for the separate full-regeneration workflow and [CI.md](CI.md) for repository saved-data verification. The GitHub workflow verifies the packaged study; portable archive and runtime restoration have their own receipts above.
