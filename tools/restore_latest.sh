#!/usr/bin/env bash
set -euo pipefail

base_name=WorldMechanics-v0.16.0-portable-payload.tar
base_size=3922722816
base_sha=f3419e0970feffd52f7691deba81e2a0a7702c0292687cc02603915005f6f0dd
stage=preflight
receipts=

finish() {
  local code=$1 status=failed
  trap - EXIT
  if [[ $code -eq 0 ]]; then status=passed; fi
  if [[ -n "$receipts" && -d "$receipts" && ! -L "$receipts" ]]; then
    if ! printf '{"schema_version":1,"status":"%s","stage":"%s","exit_code":%d}\n' "$status" "$stage" "$code" > "$receipts/BOOTSTRAP_STATUS.json"; then
      printf '%s\n' 'Could not write bootstrap status' >&2
      code=1
    fi
  fi
  exit "$code"
}
trap 'finish "$?"' EXIT

fail() { printf '%s\n' "$1" >&2; exit 1; }
no_symlink_components() {
  local candidate=$1
  [[ "$candidate" = /* ]] || candidate="$PWD/$candidate"
  while [[ "$candidate" != / ]]; do
    [[ ! -L "$candidate" ]] || fail "Symbolic-link path is not permitted: $candidate"
    candidate=$(dirname -- "$candidate")
  done
}

[[ $# -eq 1 ]] || { printf '%s\n' 'Usage: bash restore_latest.sh NEW_NATIVE_LINUX_WORKSPACE' >&2; exit 2; }
[[ -n "$1" && "$1" != *$'\n'* && "$1" != *$'\r'* ]] || fail 'Invalid workspace path'
[[ ${BASH_VERSINFO[0]} -ge 4 ]] || fail 'Bash 4 or later is required'
for executable in git tar sha256sum stat readlink dirname mkdir cat ls tee uname getconf; do
  command -v "$executable" >/dev/null 2>&1 || fail "Required command is missing: $executable"
done
[[ $(uname -s) == Linux && $(uname -m) == x86_64 ]] || fail 'Linux x86_64 is required'
glibc_version=$(getconf GNU_LIBC_VERSION)
[[ "$glibc_version" =~ ^glibc[[:space:]]([0-9]+)\.([0-9]+) ]] || fail 'A glibc-based Linux environment is required'
glibc_major=${BASH_REMATCH[1]}
glibc_minor=${BASH_REMATCH[2]}
((10#$glibc_major > 2 || (10#$glibc_major == 2 && 10#$glibc_minor >= 29))) || fail 'glibc 2.29 or later is required'
tar_version=$(tar --version)
tar_help=$(tar --help)
[[ "$tar_version" == *'GNU tar'* && "$tar_help" == *'--xattrs'* ]] || fail 'GNU tar with extended-attribute support is required'
for executable in sha256sum stat readlink; do
  version_text=$("$executable" --version)
  [[ "$version_text" == *'GNU coreutils'* ]] || fail "GNU coreutils $executable is required"
done

no_symlink_components "${BASH_SOURCE[0]}"
backup_dir=$(CDPATH= cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
no_symlink_components "$1"
workspace=$(readlink -m -- "$1")
case "$workspace/" in "$backup_dir/"*) fail 'Workspace must be outside the backup' ;; esac
case "$backup_dir/" in "$workspace/"*) fail 'Workspace must not contain the backup' ;; esac
if [[ -e "$workspace" ]]; then
  [[ -d "$workspace" ]] || fail 'Workspace is not a directory'
  shopt -s nullglob dotglob
  existing=("$workspace"/*)
  ((${#existing[@]} == 0)) || fail 'Choose a new or empty workspace; existing work is preserved'
  shopt -u nullglob dotglob
fi
probe=$workspace
while [[ ! -d "$probe" ]]; do probe=$(dirname -- "$probe"); done
filesystem=$(stat -f -c %T -- "$probe")
case "$filesystem" in ext2/ext3|ext4|xfs|btrfs|zfs|tmpfs|overlayfs|f2fs|jfs|reiserfs) ;; *) fail "Use a native Linux filesystem such as ext4; observed $filesystem" ;; esac

mkdir -p -- "$workspace"
mkdir -- "$workspace/receipts"
receipts="$workspace/receipts"

stage=package_checks
[[ -f "$backup_dir/LATEST_SHA256SUMS.txt" && ! -L "$backup_dir/LATEST_SHA256SUMS.txt" ]] || fail 'Missing latest checksum list'
declare -A listed=()
bundle_count=0
while IFS= read -r line || [[ -n "$line" ]]; do
  [[ "$line" =~ ^([0-9a-f]{64})[[:space:]][\ *]([A-Za-z0-9._/-]+)$ ]] || fail 'Invalid latest checksum entry'
  name=${BASH_REMATCH[2]}
  [[ "$name" != /* && "$name" != *//* ]] || fail 'Unsafe latest checksum path'
  case "/$name/" in */../*|*/./*) fail 'Unsafe latest checksum path' ;; esac
  [[ -z "${listed[$name]+present}" ]] || fail 'Duplicate latest checksum path'
  listed[$name]=1
  case "$name" in
    LATEST_CHECKPOINT.json|restore_latest.sh|restore_checkpoint.py) ;;
    overlays/v0.16.3-*/physics-guided-learning-decisions-v0.16.3.bundle)
      [[ "$name" =~ ^overlays/v0\.16\.3-[0-9a-f]{7,40}/physics-guided-learning-decisions-v0\.16\.3\.bundle$ ]] || fail 'Invalid latest bundle path'
      bundle_count=$((bundle_count + 1)) ;;
    *) fail "Unexpected latest checksum path: $name" ;;
  esac
  no_symlink_components "$backup_dir/$name"
  [[ -f "$backup_dir/$name" ]] || fail "Missing latest package file: $name"
done < "$backup_dir/LATEST_SHA256SUMS.txt"
[[ ${#listed[@]} -eq 4 && $bundle_count -eq 1 ]] || fail 'Latest checksum list must contain exactly four files'
for name in LATEST_CHECKPOINT.json restore_latest.sh restore_checkpoint.py; do
  [[ -n "${listed[$name]+present}" ]] || fail "Missing latest checksum entry: $name"
done
(cd -- "$backup_dir" && sha256sum --strict --check LATEST_SHA256SUMS.txt)
for name in restore_from_backup.sh PAYLOAD_SHA256SUMS.txt "$base_name"; do
  no_symlink_components "$backup_dir/$name"
  [[ -f "$backup_dir/$name" ]] || fail "Missing original backup file: $name"
done
[[ $(stat -c %s -- "$backup_dir/$base_name") -eq $base_size ]] || fail 'Original payload size mismatch'
(cd -- "$backup_dir" && printf '%s\n' \
  'b70fe5ec9aa5c45a3297a11fdab14271fa2fe9aec4e7efc4e19665cb9ef958f7  restore_from_backup.sh' \
  '19798ef67c4fb1c26d0439b1bed0652a129d03daa33359ff80c3579ffcf7a9d1  PAYLOAD_SHA256SUMS.txt' | sha256sum --strict --check -)
# The pinned original script checks the actual payload SHA-256 before extraction.
# It consumes the pinned checksum list above, avoiding a second large-file read here.
read -r free_blocks block_bytes < <(stat -f -c '%a %S' -- "$probe")
required_bytes=$((base_size + 3617522552 + 1073741824))
((free_blocks * block_bytes >= required_bytes)) || fail 'Insufficient free space for payload, baseline and recovery overhead'

stage=base_restore
bash "$backup_dir/restore_from_backup.sh" "$workspace/payload" "$workspace/base" 2>&1 | tee "$receipts/bootstrap.log"
printf '{"schema_version":1,"status":"passed","payload_size_bytes":%d,"payload_sha256":"%s"}\n' "$base_size" "$base_sha" > "$receipts/BOOTSTRAP_BASE.json"
stage=latest_restore
bash "$workspace/payload/run-python.sh" "$backup_dir/restore_checkpoint.py" --backup-dir "$backup_dir" --workspace "$workspace" 2>&1 | tee -a "$receipts/bootstrap.log"
stage=complete
printf '%s\n' "Recovery completed. Repository: $workspace/repository" "Verification receipt: $receipts/LATEST_RESTORE_VERIFICATION.json"
