#!/usr/bin/env python3
"""Package release 28 from the checksum manifest; verify every archived byte."""
import argparse
import hashlib
import json
import shutil
import stat
import zipfile
from pathlib import Path, PurePosixPath

BASE = "c52546a327af953394bbcfe6c1382ce492dd0a59"
STAMP = "20261202"
TIMESTAMP = (2026, 12, 2, 0, 0, 0)
PREFIX = "current/EGA_v28/"
MANIFEST = "REPOSITORY_MANIFEST.json"
MAX_PART = 1 << 30
BUFFER = 1 << 20
PUBLICATION_METADATA = {
    ".github/workflows/import-20261124.yml",
    ".github/workflows/publish-archive-supplement-20261125.yml",
    "ARCHIVE_SUPPLEMENT_IMPORT.json",
    "IMPORT_RECEIPT.json",
}
for edition in range(18, 29):
    PUBLICATION_METADATA.add(f".github/workflows/publish-edition{edition}.yml")
    PUBLICATION_METADATA.add(f"EDITION_{edition}_IMPORT.json")

ORIGINALS = {
    "EGAIV.1.pdf": "03f02142aef3df09f13f416ac3f78bd898213df894ed3fd86b25f91697256bda",
    "EGA5_francais.pdf": "24cf8204184b58b18a46e5f63ecc36d6e791b3c8c96a09daac93de96ebd8e830",
    "EGAVaiello.pdf": "23a20ef32fd16a1bd623c0c08ac080d04fc94f248de12133b713a19d6b0330d9",
}


def safe_path(root, name):
    rel = PurePosixPath(name)
    if (not rel.parts or rel.as_posix() != name or rel.is_absolute()
            or ".." in rel.parts or any(p.lower() == ".git" for p in rel.parts)
            or "\\" in name or "\x00" in name):
        raise ValueError(f"Invalid path in repository manifest: {name!r}")
    path = root / name
    if not path.is_file() or path.is_symlink() or path.resolve() != path:
        raise ValueError(f"Expected a regular file: {name}")
    return path


def fingerprint(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def describe(path):
    return {"file": path.name, "size": path.stat().st_size, "sha256": fingerprint(path)}


def pack(root, target, members, records):
    """members maps archive names to repository names. records holds verified sizes and digests."""
    with zipfile.ZipFile(target, "x", allowZip64=True) as archive:
        for member, name in sorted(members.items()):
            path = safe_path(root, name)
            info = zipfile.ZipInfo(member, TIMESTAMP)
            info.create_system = 3
            mode = 0o755 if path.stat().st_mode & 0o111 else 0o644
            info.external_attr = (stat.S_IFREG | mode) << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            with path.open("rb") as src, archive.open(info, "w", force_zip64=True) as dest:
                shutil.copyfileobj(src, dest, BUFFER)
    total = 0
    with zipfile.ZipFile(target) as archive:
        if sorted(archive.namelist()) != sorted(members):
            raise ValueError("ZIP inventory differs from the manifest: " + target.name)
        for member, name in sorted(members.items()):
            expected = records[name]
            info = archive.getinfo(member)
            with archive.open(info) as stream:
                digest = hashlib.file_digest(stream, "sha256").hexdigest()
            if info.file_size != expected["size"] or digest != expected["sha256"]:
                raise ValueError("ZIP member differs from source manifest: " + member)
            total += info.file_size
    return {**describe(target), "members": len(members), "uncompressed_bytes": total,
            "all_member_hashes_verified": True}


def split_verified(path, whole, part_size=MAX_PART):
    if not 0 < part_size <= MAX_PART:
        raise ValueError("Invalid archive part size")
    parts = []
    remaining = whole["size"]
    with path.open("rb") as source:
        while remaining:
            size = min(remaining, part_size)
            part = path.with_name(f"{path.name}.part{len(parts) + 1:03d}")
            todo = size
            with part.open("xb") as output:
                while todo:
                    data = source.read(min(BUFFER, todo))
                    if not data:
                        raise EOFError("Premature EOF while splitting " + path.name)
                    output.write(data)
                    todo -= len(data)
            parts.append({"file": part.name, "size": size})
            remaining -= size
        if source.read(1):
            raise ValueError("Full ZIP grew while splitting")
    combined = hashlib.sha256()
    for row in parts:
        part = path.parent / row["file"]
        separate = hashlib.sha256()
        if part.stat().st_size != row["size"]:
            raise ValueError("Part size mismatch: " + part.name)
        with part.open("rb") as stream:
            while chunk := stream.read(BUFFER):
                combined.update(chunk)
                separate.update(chunk)
        row["sha256"] = separate.hexdigest()
    if combined.hexdigest() != whole["sha256"]:
        raise ValueError("Concatenated parts do not reproduce the verified ZIP")
    return parts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    root, output = args.root.resolve(), args.output.resolve()
    if output.is_relative_to(root):
        raise ValueError("Output must be outside the frozen repository")
    output.mkdir(parents=True, exist_ok=True)
    if any(output.iterdir()):
        raise ValueError("Output directory must be empty")
    mp = safe_path(root, MANIFEST)
    manifest = json.loads(mp.read_text(encoding="utf-8"))
    if manifest.get("baseline_commit") != BASE or manifest.get("snapshot_date") != "2026-12-02":
        raise ValueError("Unexpected edition baseline or date")
    excluded = manifest["allowed_publication_metadata"]
    if set(excluded) != PUBLICATION_METADATA or len(excluded) != len(PUBLICATION_METADATA):
        raise ValueError("Unexpected publication metadata")
    records = {}
    for row in manifest["files"]:
        name = row["path"]
        path = safe_path(root, name)
        if name in records or name in PUBLICATION_METADATA or name == MANIFEST:
            raise ValueError("Duplicate or reserved filename: " + name)
        if path.stat().st_size != row["size"] or fingerprint(path) != row["sha256"]:
            raise ValueError("Repository manifest mismatch: " + name)
        records[name] = row
    project = {"EGA_v28/" + n.removeprefix(PREFIX): n for n in records if n.startswith(PREFIX)}
    for filename, expected in ORIGINALS.items():
        name = "archive_20261121/03_sources/" + filename
        if records[name]["sha256"] != expected:
            raise ValueError("Unexpected source edition: " + filename)
        member = "EGA_v28/sources/" + filename
        previous = project.get(member)
        if previous is not None and records[previous]["sha256"] != expected:
            raise ValueError("Project source collision: " + member)
        project[member] = name
    for required in ("main.pdf", "single.tex", "report.pdf", "report_single.tex", "PROGRESS.md",
                     "CONTINUE_HERE.md", "HANDOVER_STATE.json", "build.sh"):
        if PREFIX + required not in records:
            raise ValueError("Missing current project file: " + required)
    bundles = [pack(root, output / "EGA-v28-project.zip", project, records)]
    checked = len(records)
    if args.full:
        for name in sorted(PUBLICATION_METADATA | {MANIFEST}):
            records[name] = describe(safe_path(root, name))
        filename = f"EGA-all-projects-with-Dot-v28-{STAMP}.zip"
        archive = output / filename
        whole = pack(root, archive, {n: n for n in records}, records)
        parts = split_verified(archive, whole)
        whole.update(parts=parts, concatenated_sha256_verified=True)
        bundles.append(whole)
        instructions = (
            "下载清单列出的全部分片至同一目录；分片按下列次序逐字节拼接。\n"
            "在 Linux 或装有相应工具的终端中运行：\n\n"
            "sha256sum -c SHA256SUMS.txt --ignore-missing\n"
            f"cat {' '.join(r['file'] for r in parts)} > {filename}\n"
            "sha256sum -c FULL_ARCHIVE_SHA256.txt\n"
            f"unzip -t {filename}\n\n"
            "在 Windows 命令提示符下，可用以下命令拼接，再用 certutil 核对整包散列：\n"
            f"copy /b {'+'.join(r['file'] for r in parts)} {filename}\n"
            f"certutil -hashfile {filename} SHA256\n\n"
            f"整包共 {whole['size']} 字节，SHA-256 为 {whole['sha256']}。\n"
        )
        (output / "RESTORE_FULL_ZIP.txt").write_text(instructions, encoding="utf-8")
        (output / "FULL_ARCHIVE_SHA256.txt").write_text(f"{whole['sha256']}  {filename}\n", encoding="utf-8")
        archive.unlink()
    exported = []
    for source, suffix in (("main.pdf", "book.pdf"), ("single.tex", "book.tex"),
                           ("report.pdf", "audit.pdf"), ("report_single.tex", "audit.tex")):
        src = safe_path(root, PREFIX + source)
        dest = output / f"EGA-v28-{suffix}"
        shutil.copyfile(src, dest)
        row = describe(dest)
        if row["sha256"] != records[PREFIX + source]["sha256"]:
            raise ValueError("Copied export differs: " + dest.name)
        exported.append(row)
    result = {"edition": 28, "date": "2026-12-02", "baseline_commit": BASE,
              "repository_manifest_sha256": fingerprint(mp), "repository_files_checked": checked,
              "bundles": bundles, "exports": exported}
    (output / "PACKAGE_VERIFICATION.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sums = "".join(f"{fingerprint(p)}  {p.name}\n" for p in sorted(output.iterdir()))
    (output / "SHA256SUMS.txt").write_text(sums, encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
