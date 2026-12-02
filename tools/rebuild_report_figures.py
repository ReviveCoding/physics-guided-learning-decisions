"""Rebuild reviewed figures with all of the publication's original checks enabled."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import subprocess
import sys


def main(argv: list[str] | None = None) -> int:
    root = Path(__file__).resolve().parents[1]
    archive = root / "docs" / "reports"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-metadata", type=Path)
    parser.add_argument("--study-dir", type=Path)
    parser.add_argument("--cases-json", type=Path)
    parser.add_argument("--v10-archive", type=Path)
    parser.add_argument("--v13-archive", type=Path)
    parser.add_argument("--output-dir", type=Path, default=root / "build" / "figures")
    args = parser.parse_args(argv)
    output = args.output_dir.resolve()
    if output == archive or archive in output.parents:
        parser.error("Choose an output directory outside the frozen publication.")
    source_args = (args.study_dir, args.cases_json, args.v10_archive, args.v13_archive)
    if args.from_metadata and any(source_args):
        parser.error("Choose retained metadata or the complete set of frozen sources.")
    if any(source_args) and not all(source_args):
        parser.error("Source extraction needs the study, saved cases and both archives.")
    command = [sys.executable, str(archive / "figures" / "build_figures.py")]
    if all(source_args):
        for flag, value in zip(
            ("--study-dir", "--cases-json", "--v10-archive", "--v13-archive"), source_args
        ):
            command.extend([flag, str(value)])
    else:
        metadata = args.from_metadata or archive / "figures" / "figure_metadata.json"
        command.extend(["--from-metadata", str(metadata)])
    command.extend(["--output-dir", str(output)])
    # Keep the pinned builder byte-identical. Its guards are compiled in a fresh interpreter.
    env = os.environ.copy()
    env.pop("PYTHONOPTIMIZE", None)
    return subprocess.run(command, env=env, check=False).returncode


if __name__ == "__main__":
    raise SystemExit(main())
