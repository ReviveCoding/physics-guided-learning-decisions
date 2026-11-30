"""Verify published reports and local documentation links using the standard library.

PUBLICATION_SHA256.json is a flat map of report-relative POSIX paths to SHA-256
digests. Its own filename is excluded. Relative --report paths are resolved from
--repo-dir, and the receipt must remain outside docs/reports. Markdown checks
cover inline links, images, and reference definitions, excluding code spans and
fenced code. URL fragments are not checked as document headings.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import sys
import time
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET
import zipfile


MANIFEST_NAME = "PUBLICATION_SHA256.json"
REQUIRED_FILES = {
    f"{name}.{extension}"
    for name in (
        "Physics_Guided_Learning_and_Decision_Systems_Comprehensive_Technical_Report_EN",
        "Physics_Guided_Learning_and_Decision_Systems_Resume_Brief_EN",
    )
    for extension in ("md", "docx", "pdf")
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
    def unique_keys(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f"Duplicate JSON key in {path.name}: {key}")
            result[key] = value
        return result

    def reject_constant(value):
        raise ValueError(f"Non-finite JSON value in {path.name}: {value}")

    return json.loads(
        path.read_text(encoding="utf-8"),
        object_pairs_hook=unique_keys,
        parse_constant=reject_constant,
    )


def safe_relative_name(name: str) -> bool:
    path = PurePosixPath(name)
    return bool(
        name
        and not path.is_absolute()
        and ".." not in path.parts
        and "\\" not in name
        and ":" not in name
        and all(ord(char) >= 32 and ord(char) != 127 for char in name)
        and path.as_posix() == name
        and name != "."
    )


def regular_files(root: Path) -> list[Path]:
    require(root.is_dir() and not root.is_symlink(), f"Invalid directory: {root}")

    def raise_walk_error(error):
        raise error

    result = []
    for directory, dirs, files in os.walk(root, followlinks=False, onerror=raise_walk_error):
        for name in sorted(dirs + files):
            path = Path(directory) / name
            mode = path.lstat().st_mode
            require(not stat.S_ISLNK(mode), f"Symbolic link is not permitted: {path}")
            require(
                stat.S_ISREG(mode) or stat.S_ISDIR(mode),
                f"Non-regular filesystem entry: {path}",
            )
            if stat.S_ISREG(mode):
                result.append(path)
    return sorted(result)


def verify_manifest(reports: Path) -> tuple[dict, list[Path]]:
    paths = regular_files(reports)
    manifest_path = reports / MANIFEST_NAME
    require(manifest_path in paths, f"Missing publication manifest: {MANIFEST_NAME}")
    manifest = read_json(manifest_path)
    require(isinstance(manifest, dict) and manifest, "Empty or invalid publication manifest")
    for name, expected in manifest.items():
        require(
            safe_relative_name(name) and name != MANIFEST_NAME,
            f"Unsafe or noncanonical manifest path: {name}",
        )
        require(
            isinstance(expected, str) and re.fullmatch(r"[0-9a-f]{64}", expected),
            f"Invalid SHA-256 entry: {name}",
        )
    files = {
        path.relative_to(reports).as_posix(): path
        for path in paths
        if path != manifest_path
    }
    require(not REQUIRED_FILES - files.keys(), f"Missing required reports: {sorted(REQUIRED_FILES - files.keys())}")
    require(not manifest.keys() - files.keys(), f"Missing manifest files: {sorted(manifest.keys() - files.keys())}")
    require(not files.keys() - manifest.keys(), f"Files absent from manifest: {sorted(files.keys() - manifest.keys())}")
    mismatches = [name for name, path in files.items() if digest(path) != manifest[name]]
    require(not mismatches, f"SHA-256 mismatches: {mismatches}")
    return {
        "files_verified": len(files),
        "manifest_sha256": digest(manifest_path),
        "complete_coverage": True,
        "required_reports": sorted(REQUIRED_FILES),
    }, list(files.values())


def verify_docx(path: Path) -> None:
    with zipfile.ZipFile(path) as archive:
        members = archive.infolist()
        names = [member.filename for member in members]
        require(len(names) == len(set(names)), f"Duplicate DOCX ZIP member: {path.name}")
        for member in members:
            name = member.filename.rstrip("/") if member.is_dir() else member.filename
            require(safe_relative_name(name), f"Unsafe DOCX ZIP member: {path.name}:{name}")
            require(not stat.S_ISLNK(member.external_attr >> 16), f"DOCX ZIP symlink: {path.name}:{name}")
        expected = {"[Content_Types].xml", "_rels/.rels", "word/document.xml"}
        require(expected <= set(names), f"Missing DOCX content: {path.name}")
        require(archive.testzip() is None, f"DOCX ZIP CRC mismatch: {path.name}")
        types = ET.fromstring(archive.read("[Content_Types].xml"))
        main_type = "application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"
        require(
            any(node.get("PartName") == "/word/document.xml" and node.get("ContentType") == main_type for node in types),
            f"Missing DOCX main-document content type: {path.name}",
        )
        ET.fromstring(archive.read("_rels/.rels"))
        document = ET.fromstring(archive.read("word/document.xml"))
        namespaces = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "http://purl.oclc.org/ooxml/wordprocessingml/main",
        )
        require(
            any(document.tag == f"{{{namespace}}}document" and document.find(f"{{{namespace}}}body") is not None for namespace in namespaces),
            f"Missing DOCX document body: {path.name}",
        )


def verify_formats(files: list[Path]) -> dict:
    counts = {"pdf_magic_checks": 0, "docx_crc_and_content_checks": 0, "json_files_parsed": 0}
    for path in files:
        extension = path.suffix.lower()
        if extension == ".pdf":
            with path.open("rb") as handle:
                require(handle.read(5) == b"%PDF-", f"Invalid PDF magic: {path.name}")
            counts["pdf_magic_checks"] += 1
        elif extension == ".docx":
            verify_docx(path)
            counts["docx_crc_and_content_checks"] += 1
        elif extension == ".json":
            read_json(path)
            counts["json_files_parsed"] += 1
    return counts


def without_code(text: str) -> str:
    lines = []
    fence = None
    for line in text.splitlines(keepends=True):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence is not None:
            if re.match(rf"^ {{0,3}}{re.escape(fence[0])}{{{fence[1]},}}\s*$", line):
                fence = None
            lines.append("\n")
        elif marker:
            fence = (marker[1][0], len(marker[1]))
            lines.append("\n")
        else:
            lines.append(line)
    text = "".join(lines)
    return re.sub(r"(?<!`)(`+)(?!`)[\s\S]*?(?<!`)\1(?!`)", "", text)


def destination(text: str, start: int) -> tuple[str, int]:
    while start < len(text) and text[start].isspace():
        start += 1
    if start >= len(text):
        return "", start
    angle = text[start] == "<"
    if angle:
        start += 1
    index, depth = start, 0
    while index < len(text):
        char = text[index]
        if char == "\\" and index + 1 < len(text):
            index += 2
            continue
        if angle and char == ">":
            return text[start:index], index + 1
        if not angle:
            if char.isspace() or (char == ")" and depth == 0):
                break
            if char == "(":
                depth += 1
            elif char == ")":
                depth -= 1
        index += 1
    return ("", index) if angle else (text[start:index], index)


def markdown_targets(text: str):
    text = without_code(text)
    for match in re.finditer(r"(?<!\\)\]\(", text):
        value, end = destination(text, match.end())
        # A destination may be followed by an optional quoted title.
        tail = text[end:]
        if re.match(r"\s*(?:\"[^\"\n]*\"|'[^'\n]*'|\([^\n]*\))?\s*\)", tail):
            yield value
    for match in re.finditer(r"^ {0,3}\[(?!\^)[^\]\n]+\]:[ \t]*(.*)$", text, re.MULTILINE):
        value, _ = destination(match[1], 0)
        yield value


def verify_links(repo: Path) -> dict:
    docs = regular_files(repo / "docs")
    markdown = [path for path in docs if path.suffix.lower() == ".md"]
    for name in ("README.md", "RELEASE_NOTES.md"):
        path = repo / name
        require(path.is_file() and not path.is_symlink(), f"Missing or symlinked documentation: {name}")
        markdown.append(path)
    checked, ignored = 0, 0
    for source in sorted(markdown):
        for raw in markdown_targets(source.read_text(encoding="utf-8")):
            value = html.unescape(re.sub(r"\\([!\"#$%&'()*+,\-./:;<=>?@\[\\\]^_`{|}~])", r"\1", raw))
            split = urlsplit(value)
            if split.scheme or split.netloc or not split.path:
                ignored += 1
                continue
            name = unquote(split.path, errors="strict")
            require("\\" not in name and all(ord(char) >= 32 and ord(char) != 127 for char in name), f"Unsafe link in {source.relative_to(repo)}: {raw}")
            target = repo / name.lstrip("/") if name.startswith("/") else source.parent / name
            resolved = target.resolve()
            require(resolved.is_relative_to(repo), f"Link leaves repository in {source.relative_to(repo)}: {raw}")
            for component in (target, *target.parents):
                require(not component.is_symlink(), f"Symlinked link target in {source.relative_to(repo)}: {raw}")
                if component == repo:
                    break
            require(resolved.exists(), f"Missing link target in {source.relative_to(repo)}: {raw}")
            require(resolved.is_file() or resolved.is_dir(), f"Non-regular link target in {source.relative_to(repo)}: {raw}")
            checked += 1
    return {
        "markdown_files_checked": len(markdown),
        "local_links_checked": checked,
        "external_or_fragment_links_ignored": ignored,
        "scope": "README.md, RELEASE_NOTES.md and docs/**/*.md; study/ excluded",
        "heading_fragments_validated": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-dir", type=Path, default=Path("."))
    parser.add_argument("--report", type=Path, default=Path("build/publication.json"))
    args = parser.parse_args()
    repo = args.repo_dir.resolve()
    reports = repo / "docs" / "reports"
    report = args.report if args.report.is_absolute() else repo / args.report
    report = report.resolve()
    if report.is_relative_to(reports.resolve()):
        print("Publication receipt must be outside docs/reports", file=sys.stderr)
        return 1
    receipt = {"schema_version": 1, "status": "failed"}
    started = time.monotonic()
    try:
        require(repo.is_dir(), f"Repository directory does not exist: {repo}")
        require(not (repo / "docs").is_symlink(), "docs must not be a symbolic link")
        receipt["manifest"], files = verify_manifest(reports)
        receipt["formats"] = verify_formats(files)
        receipt["links"] = verify_links(repo)
        receipt["status"] = "passed"
    except (OSError, ValueError, RuntimeError, zipfile.BadZipFile, ET.ParseError) as error:
        receipt["error"] = str(error)
    receipt["elapsed_seconds"] = round(time.monotonic() - started, 3)
    try:
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except OSError as error:
        print(f"Could not write publication receipt: {error}", file=sys.stderr)
        return 1
    if receipt["status"] != "passed":
        print(f"Publication verification failed: {receipt['error']}", file=sys.stderr)
        return 1
    print(f"Publication verification passed: {receipt['manifest']['files_verified']} files; {receipt['links']['local_links_checked']} local links")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
