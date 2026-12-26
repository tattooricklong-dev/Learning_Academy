"""
PackThePACK.py
==============
The Zero-Configuration Packager and Self-Extracting Distribution Engine.

Compresses the entire 8-folder recursive suite into a single, portable,
zero-external-dependency self-extracting runtime:
  - MarkDowns/
  - Jsons/
  - Pythons/
  - Bashs/
  - Loops/
  - Logs/
  - Audits/
  - Handoffs/
  - Nexus/

Key Architectural Properties:
  - Zero External Dependencies: Pure Python standard library (zipfile, base64, hashlib, os, sys, pathlib).
  - Standalone Quine Bundle: Emits 'SYSSTALKER2_RECURSIVE_SUITE.py' containing the embedded compressed ecosystem.
  - Portable Self-Verification: When the generated bundle is run, it:
      1. Self-extracts to an isolated target directory or scratch workspace.
      2. Validates the SHA-256 integrity of every single unpacked artifact.
      3. Invokes the Master Handoff Conductor (HandoffTheHANDOFF) in-situ.
      4. Reports Triad verification verdict and exits with code 0.
"""

from __future__ import annotations

import argparse
import base64
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import io
import json
import os
from pathlib import Path
import sys
import zipfile


# ============================================================================
# 1. STANDARDIZED EXIT CODES
# ============================================================================

EXIT_SUCCESS = 0
EXIT_VALIDATION_FAILURE = 1
EXIT_TRANSFORMATION_ERROR = 2
EXIT_RESOURCE_EXCEEDED = 3
EXIT_INTERRUPTED = 130


# ============================================================================
# 2. PACK ENGINE
# ============================================================================

class SuitePacker:
    TARGET_FOLDERS = [
        "MarkDowns",
        "Jsons",
        "Pythons",
        "Bashs",
        "Loops",
        "Logs",
        "Audits",
        "Handoffs",
        "Nexus",
        "Visuals",
        "Classrooms",
    ]

    def __init__(self, desktop_dir: Path):
        self.desktop_dir = desktop_dir
        self.packs_dir = desktop_dir / "Packs"
        self.packs_dir.mkdir(parents=True, exist_ok=True)

    def pack(self) -> Path:
        print("[PACK: STEP 1] Scanning ecosystem folders to bundle...")
        buffer = io.BytesIO()

        manifest: Dict[str, str] = {}
        total_files = 0
        total_uncompressed_bytes = 0

        with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
            for folder in self.TARGET_FOLDERS:
                target_dir = self.desktop_dir / folder
                if not target_dir.exists():
                    continue

                for root, _, files in os.walk(target_dir):
                    for file in files:
                        full_path = Path(root) / file
                        # Skip large scratch or transient output caches
                        if full_path.suffix in (".pyc",) or "__pycache__" in str(full_path):
                            continue

                        rel_path = full_path.relative_to(self.desktop_dir)
                        arcname = str(rel_path).replace("\\", "/")

                        # Compute digest
                        data = full_path.read_bytes()
                        hasher = hashlib.sha256(data)
                        digest = hasher.hexdigest()
                        manifest[arcname] = digest

                        zf.writestr(arcname, data)
                        total_files += 1
                        total_uncompressed_bytes += len(data)
                        print(f"  * Packed: {arcname:<40} ({len(data)} bytes | {digest[:12]}...)")

        compressed_bytes = buffer.getvalue()
        b64_payload = base64.b64encode(compressed_bytes).decode("ascii")

        print(f"\n[PACK: STEP 2] Compressed {total_files} files: {total_uncompressed_bytes} bytes -> {len(compressed_bytes)} bytes.")
        print(f"  * Compression ratio: {(1.0 - (len(compressed_bytes) / max(1, total_uncompressed_bytes))) * 100:.1f}% reduction.")

        # Construct self-extracting single-file runner
        output_bundle = self.packs_dir / "SYSSTALKER2_RECURSIVE_SUITE.py"

        bundle_code = f'''#!/usr/bin/env python3
"""
SYSSTALKER2_RECURSIVE_SUITE.py
==============================
Standalone, Self-Extracting, Zero-Dependency Deliverable.
Generated at {datetime.now(timezone.utc).isoformat()} by PackThePACK.py.

Usage:
    python SYSSTALKER2_RECURSIVE_SUITE.py [--extract-to DIRECTORY] [--run-handoff]
"""

from __future__ import annotations

import base64
import hashlib
import io
from pathlib import Path
import subprocess
import sys
import zipfile

PAYLOAD_B64 = """{b64_payload}"""

MANIFEST = {json.dumps(manifest, indent=2)}


def extract_and_verify(target_dir: Path) -> bool:
    print(f"[EXTRACTOR] Unpacking payload into: {{target_dir.resolve()}}...")
    target_dir.mkdir(parents=True, exist_ok=True)

    raw_zip = base64.b64decode(PAYLOAD_B64.strip())
    with zipfile.ZipFile(io.BytesIO(raw_zip)) as zf:
        zf.extractall(target_dir)

    print("[VERIFIER] Checking cryptographic integrity of all unpacked artifacts...")
    all_valid = True
    for rel_path, expected_hash in MANIFEST.items():
        extracted_file = target_dir / rel_path
        if not extracted_file.exists():
            print(f"  * [FAIL] Missing file: {{rel_path}}")
            all_valid = False
            continue

        data = extracted_file.read_bytes()
        actual_hash = hashlib.sha256(data).hexdigest()
        if actual_hash != expected_hash:
            print(f"  * [FAIL] Corrupted hash for {{rel_path}}: expected {{expected_hash[:12]}}, got {{actual_hash[:12]}}")
            all_valid = False
        else:
            print(f"  * [VERIFIED] {{rel_path}}")

    return all_valid


def main():
    import argparse
    parser = argparse.ArgumentParser(description="SysStalker2 Self-Extracting Recursive Deliverable")
    parser.add_argument("--extract-to", type=str, default="SysStalker2_Unpacked", help="Target extraction directory")
    parser.add_argument("--run-handoff", action="store_true", default=True, help="Run master handoff verification after extraction")

    args = parser.parse_args()
    dest = Path(args.extract_to).resolve()

    if not extract_and_verify(dest):
        print("\\n[ERROR] Payload integrity check failed.")
        sys.exit(1)

    print("\\n[SUCCESS] All artifacts extracted and verified with 100% SHA-256 fidelity.")

    if args.run_handoff:
        handoff_script = dest / "Handoffs" / "HandoffTheHANDOFF.py"
        if handoff_script.exists():
            print("\\n[RUNNER] Launching Master Handoff Conductor in unpacked workspace...")
            proc = subprocess.run([sys.executable, str(handoff_script), "--desktop", str(dest)])
            sys.exit(proc.returncode)

    sys.exit(0)


if __name__ == "__main__":
    main()
'''
        output_bundle.write_text(bundle_code, encoding="utf-8")
        print(f"\n[PACK: STEP 3] Self-Extracting Deliverable successfully forged:")
        print(f"  * Location: {output_bundle}")
        print(f"  * Size:     {output_bundle.stat().st_size} bytes")
        return output_bundle


# ============================================================================
# 3. CLI ENTRY POINT
# ============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="PackThePACK: Zero-dependency ecosystem packager and self-extracting deliverable builder."
    )
    parser.add_argument("--desktop", type=str, help="Desktop path (auto-detected if omitted)")

    args = parser.parse_args()
    if args.desktop:
        desktop_dir = Path(args.desktop)
    else:
        desktop_dir = Path(__file__).resolve().parent.parent

    packer = SuitePacker(desktop_dir)
    packer.pack()


if __name__ == "__main__":
    main()
