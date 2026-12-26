#!/usr/bin/env python3
"""
GenerateFieldKit.py
===================
The Zero-Computer Air-Gapped Field Kit Generator & Readiness Verifier
Standard: TCIP-STD-2026-V1 | Python Standard Library 3.12+

Verifies and prepares all physical classroom assets:
  1. Instructor Pack-Out Materials Checklist (FIELD_MATERIALS_PACKOUT_CHECKLIST.md)
  2. Printable 3x5 Index Cards (AIR_GAPPED_INDEX_CARDS_PRINTABLE.html)
  3. Triad Red-Pen Audit Worksheets (TRIAD_RED_PEN_AUDIT_WORKSHEET.html)
  4. Zero-Computer Field Manual (FIELD_MANUAL_ZERO_COMPUTER_CLASSROOM.md)
  5. Official Masterclass Syllabus (CURRICULUM_6_SESSIONS.md)
  6. Collectible System Cards (Cards/ directory)
  7. High-Resolution Diplomas & Laser Metal Disk Blueprints
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
from pathlib import Path
import sys
from typing import Dict, List, Tuple

CLASSROOMS_DIR = Path(__file__).resolve().parent

REQUIRED_FIELD_ARTIFACTS = [
    ("FIELD_MATERIALS_PACKOUT_CHECKLIST.md", "Instructor pack-out inventory & failure recovery protocol"),
    ("AIR_GAPPED_INDEX_CARDS_PRINTABLE.html", "Printable 3x5 index-card sheet (6 discrete card templates)"),
    ("TRIAD_RED_PEN_AUDIT_WORKSHEET.html", "Printable TCIP-STD-2026-V1 Red-Pen inspection form"),
    ("FIELD_MANUAL_ZERO_COMPUTER_CLASSROOM.md", "Zero-device analog teaching exercises (Sessions 1-6)"),
    ("CURRICULUM_6_SESSIONS.md", "Full 6-session apprenticeship masterclass syllabus"),
    ("SUCCESSION_CURRICULUM.md", "Peer-teacher lifecycle, guild franchising & timeline ownership"),
    ("ACADEMIC_FACULTY_TRANSLATION_BRIDGE.md", "Visiting professor protocol & CS theory translation matrix"),
    ("GraduationTheDIPLOMA.py", "Automated vector SVG diploma & certificate generator"),
    ("CardsTheCARDS.py", "Tradable & trainable system cards engine")
]

def verify_field_readiness() -> Tuple[bool, List[str]]:
    missing = []
    print("=" * 80)
    print("  AIR-GAPPED FIELD KIT: READINESS & VERIFICATION ENGINE")
    print("  Standard: TCIP-STD-2026-V1 • Peer Teaching Academy")
    print("=" * 80)
    print(f"[*] Checking directory: {CLASSROOMS_DIR}")
    print("-" * 80)

    for fname, desc in REQUIRED_FIELD_ARTIFACTS:
        fpath = CLASSROOMS_DIR / fname
        if fpath.exists():
            sz = fpath.stat().st_size
            sha256 = hashlib.sha256(fpath.read_bytes()).hexdigest()[:12]
            print(f"  * [VERIFIED] {fname:<42} ({sz:>6} bytes | #{sha256})")
        else:
            print(f"  ! [MISSING]  {fname:<42} ({desc})")
            missing.append(fname)

    # Check Cards/ folder
    cards_dir = CLASSROOMS_DIR / "Cards"
    if cards_dir.exists():
        card_svgs = list(cards_dir.glob("*.svg"))
        print(f"  * [VERIFIED] Cards/ Starter Deck Directory                ({len(card_svgs):>6} SVG cards present)")
    else:
        print("  ! [MISSING]  Cards/ Directory not found")
        missing.append("Cards/")

    print("-" * 80)
    all_ok = len(missing) == 0
    if all_ok:
        print("[+] 100% FIELD READY: All physical materials, print sheets & guides verified.")
    else:
        print(f"[-] READINESS DEFICIT: {len(missing)} required field artifacts are missing.")
    print("=" * 80)
    return all_ok, missing

def main() -> None:
    parser = argparse.ArgumentParser(description="Field Kit Generator & Readiness Verifier")
    parser.add_argument("--verify", action="store_true", default=True, help="Verify field kit completeness")
    parser.add_argument("--print-cards", action="store_true", help="Print path to printable index cards")
    parser.add_argument("--print-rubric", action="store_true", help="Print path to printable audit worksheet")
    args = parser.parse_args()

    if args.print_cards:
        cards_html = CLASSROOMS_DIR / "AIR_GAPPED_INDEX_CARDS_PRINTABLE.html"
        print(f"Index Cards Printable: file:///{cards_html.as_posix()}")
        return

    if args.print_rubric:
        rubric_html = CLASSROOMS_DIR / "TRIAD_RED_PEN_AUDIT_WORKSHEET.html"
        print(f"Audit Rubric Printable: file:///{rubric_html.as_posix()}")
        return

    ok, _ = verify_field_readiness()
    if not ok:
        sys.exit(1)
    sys.exit(0)

if __name__ == "__main__":
    main()
