#!/usr/bin/env python3
r"""Generate manifest.json freezing SHA-256 digests across B:\Active_Workspace\Learning_Academy."""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_ROOT = Path(r"B:\Active_Workspace\Learning_Academy")
EXCLUDE_DIRS = {"__pycache__", ".git", ".venv", "Quarantine", "Temp_Isolated"}
EXCLUDE_FILES = {"manifest.json", ".DS_Store", "Thumbs.db"}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def build_manifest(root: Path) -> dict:
    entries = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        if any(part in EXCLUDE_DIRS for part in rel.parts):
            continue
        if path.name in EXCLUDE_FILES or path.suffix == ".pyc":
            continue
        entries.append({
            "path": rel.as_posix(),
            "size_bytes": path.stat().st_size,
            "sha256": sha256_file(path),
        })

    return {
        "schema_version": "1.0.0",
        "workspace_root": str(root),
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "stdlib_only": True,
        "file_count": len(entries),
        "files": entries,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Freeze SHA-256 manifest for Learning Academy.")
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT, help="Workspace root directory")
    parser.add_argument("--out", type=Path, default=None, help="Output JSON path (defaults to <root>/manifest.json)")
    args = parser.parse_args()

    root = args.root.resolve()
    out_path = args.out.resolve() if args.out else (root / "manifest.json")
    manifest = build_manifest(root)
    out_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {manifest['file_count']} entries to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

