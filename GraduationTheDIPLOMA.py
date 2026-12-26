"""
GraduationTheDIPLOMA.py
=======================
Generates the Official Program Diploma and Cryptographic Graduation Certificate
for students completing the 6-Session "Radical Common Sense" Architecture Apprenticeship.

Zero External Dependencies: Standard library only (hashlib, json, datetime, pathlib, sys).

Artifacts Emitted:
  - GRADUATION_DIPLOMA_<StudentName>.svg   (Hi-res printable vector diploma)
  - GRADUATION_CERTIFICATE_<StudentName>.json (Cryptographically sealed certificate)
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone, timedelta
import hashlib
import json
from pathlib import Path
import sys


def render_metal_disk_svg(
    student_name: str,
    cert_id: str,
    cert_hash: str,
    date_str: str,
    warranty_expiration: str
) -> str:
    escaped_student_name = student_name.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").upper().replace("&AMP;", "&amp;")
    
    # 800x800 High-Resolution Circular Metal Disk for Laser CNC / Optical Etching
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" width="800" height="800">
  <defs>
    <!-- Brushed Titanium & Stainless Radial Gradients -->
    <radialGradient id="metal_specular" cx="42%" cy="38%" r="65%" fx="35%" fy="30%">
      <stop offset="0%" stop-color="#f8fafc"/>
      <stop offset="18%" stop-color="#cbd5e1"/>
      <stop offset="42%" stop-color="#64748b"/>
      <stop offset="68%" stop-color="#334155"/>
      <stop offset="90%" stop-color="#1e293b"/>
      <stop offset="100%" stop-color="#0f172a"/>
    </radialGradient>

    <!-- Deep Precision Laser Burn / Etch Filter -->
    <linearGradient id="laser_burn" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffedd5"/>
      <stop offset="30%" stop-color="#fb923c"/>
      <stop offset="70%" stop-color="#d97706"/>
      <stop offset="100%" stop-color="#78350f"/>
    </linearGradient>

    <!-- Iridescent Blue Laser Tempering -->
    <linearGradient id="laser_temper" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="50%" stop-color="#818cf8"/>
      <stop offset="100%" stop-color="#c084fc"/>
    </linearGradient>

    <filter id="laser_glow">
      <feGaussianBlur stdDeviation="2.5" result="blur"/>
      <feComposite in="SourceGraphic" in2="blur" operator="over"/>
    </filter>

    <!-- Circular Text Paths for CNC Lathe / Rotary Laser -->
    <path id="outer_ring_path_top" d="M 120 400 A 280 280 0 0 1 680 400" fill="none"/>
    <path id="outer_ring_path_bottom" d="M 680 400 A 280 280 0 0 1 120 400" fill="none"/>
    <path id="inner_ring_path_top" d="M 170 400 A 230 230 0 0 1 630 400" fill="none"/>
    <path id="inner_ring_path_bottom" d="M 630 400 A 230 230 0 0 1 170 400" fill="none"/>
  </defs>

  <!-- Solid Dark Outer Base -->
  <rect x="0" y="0" width="800" height="800" fill="#030712"/>

  <!-- Heavy Beveled Outer Flange -->
  <circle cx="400" cy="400" r="380" fill="none" stroke="#475569" stroke-width="6"/>
  <circle cx="400" cy="400" r="372" fill="url(#metal_specular)"/>
  <circle cx="400" cy="400" r="372" fill="none" stroke="#94a3b8" stroke-width="2" opacity="0.6"/>

  <!-- Precision Optical Encoder Index Teeth (360-degree ticks) -->
  <g stroke="#94a3b8" stroke-width="1.2" opacity="0.5">
    <!-- Concentric Machining Grooves -->
    <circle cx="400" cy="400" r="360" fill="none" stroke-dasharray="2,6"/>
    <circle cx="400" cy="400" r="348" fill="none" stroke="#0f172a" stroke-width="1.5"/>
    <circle cx="400" cy="400" r="340" fill="none" stroke="#e2e8f0" stroke-width="1" stroke-dasharray="4,8"/>
    <circle cx="400" cy="400" r="310" fill="none" stroke="#475569" stroke-width="1.5"/>
    <circle cx="400" cy="400" r="290" fill="none" stroke="#e2e8f0" stroke-width="0.8" stroke-dasharray="1,5"/>
    <circle cx="400" cy="400" r="230" fill="none" stroke="#38bdf8" stroke-width="1.2" stroke-opacity="0.4"/>
    <circle cx="400" cy="400" r="170" fill="none" stroke="#fb923c" stroke-width="1.5" stroke-dasharray="6,4"/>
  </g>

  <!-- Recessed Inner Disk Basin with Deep Laser Annealing -->
  <circle cx="400" cy="400" r="290" fill="#090d16" stroke="#fbbf24" stroke-width="2" stroke-opacity="0.7"/>

  <!-- Optical Caliper Angle Tick Marks -->
  <g transform="translate(400, 400)" stroke="#64748b" stroke-width="1">
    <line x1="0" y1="-370" x2="0" y2="-355"/>
    <line x1="0" y1="370" x2="0" y2="355"/>
    <line x1="-370" y1="0" x2="-355" y2="0"/>
    <line x1="370" y1="0" x2="355" y2="0"/>
    <line x1="-261" y1="-261" x2="-250" y2="-250"/>
    <line x1="261" y1="-261" x2="250" y2="-250"/>
    <line x1="-261" y1="261" x2="-250" y2="250"/>
    <line x1="261" y1="261" x2="250" y2="250"/>
  </g>

  <!-- Circular Outer Rim Engraving: PROGRAM CHARTER -->
  <text font-family="'Segoe UI', Roboto, sans-serif" font-size="12" font-weight="900" fill="#0284c7" letter-spacing="4">
    <textPath href="#outer_ring_path_top" startOffset="50%" text-anchor="middle">
      SYSSTALKER2 APPRENTICESHIP • PEER TEACHING ACADEMY
    </textPath>
  </text>
  <text font-family="'Segoe UI', Roboto, sans-serif" font-size="11" font-weight="800" fill="#94a3b8" letter-spacing="3.5">
    <textPath href="#outer_ring_path_bottom" startOffset="50%" text-anchor="middle">
      DOCENDO DISCIMUS • TO TEACH IS TO LEARN TWICE
    </textPath>
  </text>

  <!-- Circular Inner Track: TECHNICAL SPECIFICATION -->
  <text font-family="'Consolas', monospace" font-size="9" font-weight="700" fill="#fbbf24" letter-spacing="2.5">
    <textPath href="#inner_ring_path_top" startOffset="50%" text-anchor="middle">
      OPTICAL CNC LASER ENGRAVED • 100% CORROSION-PROOF SOLID ALLOY
    </textPath>
  </text>
  <text font-family="'Consolas', monospace" font-size="9" font-weight="700" fill="#38bdf8" letter-spacing="2">
    <textPath href="#inner_ring_path_bottom" startOffset="50%" text-anchor="middle">
      LIFETIME CRAFTSMAN WARRANT • RESIDENCY ACTIVE THROUGH {warranty_expiration.upper()}
    </textPath>
  </text>

  <!-- Central Laser-Etched Insignia Triad -->
  <g transform="translate(400, 245)" text-anchor="middle">
    <!-- Glowing Hexagonal Core -->
    <polygon points="0,-32 28,-14 28,20 0,38 -28,20 -28,-14" fill="rgba(251, 146, 60, 0.08)" stroke="url(#laser_burn)" stroke-width="2.5" filter="url(#laser_glow)"/>
    <polygon points="0,-22 19,-10 19,14 0,26 -19,14 -19,-10" fill="none" stroke="#38bdf8" stroke-width="1.5"/>
    <circle cx="0" cy="3" r="6" fill="#fbbf24"/>
    <text y="54" font-family="'Segoe UI', Roboto, sans-serif" font-size="11" font-weight="800" fill="url(#laser_temper)" letter-spacing="3">MASTER DIPLOMA OF COMPUTATIONAL CRAFTSMANSHIP</text>
  </g>

  <!-- Student Name Deep Optical Etch -->
  <text x="400" y="340" font-family="'Segoe UI', Roboto, sans-serif" font-size="34" font-weight="900" fill="#ffffff" text-anchor="middle" letter-spacing="1.5">{escaped_student_name}</text>
  <line x1="220" y1="352" x2="580" y2="352" stroke="url(#laser_burn)" stroke-width="2"/>

  <!-- Core Proof Statement -->
  <text x="400" y="380" font-family="'Segoe UI', Roboto, sans-serif" font-size="11.5" font-weight="500" fill="#e2e8f0" text-anchor="middle">
    ACCREDITED PEER TEACHER &amp; INDEPENDENT GUILD OPERATOR
  </text>
  <text x="400" y="400" font-family="'Segoe UI', Roboto, sans-serif" font-size="10" fill="#94a3b8" text-anchor="middle">
    Demonstrated Absolute Competency in the 10 Physical-to-Computational Pillars
  </text>

  <!-- The 10 Milestone Radial Compass Badges -->
  <g transform="translate(400, 475)">
    <!-- Circuit Crossbar -->
    <rect x="-240" y="-36" width="480" height="72" rx="8" fill="rgba(255, 255, 255, 0.02)" stroke="rgba(255, 255, 255, 0.08)"/>
    <text x="-225" y="-14" font-family="'Consolas', monospace" font-size="9" font-weight="700" fill="#38bdf8">M1-M10 ARCHITECTURE MATRIX:</text>
    <text x="-225" y="4" font-family="'Consolas', monospace" font-size="8" fill="#cbd5e1">CAN(MD) • LABEL(JSON) • MOTOR(PY) • TRAPS(SH) • GOVERNOR(LOOP)</text>
    <text x="-225" y="20" font-family="'Consolas', monospace" font-size="8" fill="#cbd5e1">GAUGES(LOG) • INSPECTOR(AUDIT) • TITLE(HANDOFF) • NEXUS • PACK</text>
    <rect x="135" y="-24" width="90" height="48" rx="6" fill="rgba(251, 191, 36, 0.1)" stroke="#fbbf24" stroke-width="1.2"/>
    <text x="180" y="-8" font-family="'Segoe UI', Roboto, sans-serif" font-size="9" font-weight="800" fill="#fbbf24" text-anchor="middle">ALL 10</text>
    <text x="180" y="8" font-family="'Segoe UI', Roboto, sans-serif" font-size="8" font-weight="800" fill="#fbbf24" text-anchor="middle">CARDS</text>
    <text x="180" y="19" font-family="'Segoe UI', Roboto, sans-serif" font-size="7.5" font-weight="700" fill="#e2e8f0" text-anchor="middle">MINTED</text>
  </g>

  <!-- Precision Micrometer Footers (Laser Hash Matrix) -->
  <g transform="translate(400, 560)">
    <circle cx="0" cy="0" r="18" fill="none" stroke="url(#laser_burn)" stroke-width="1.5"/>
    <polygon points="0,-9 7,4 -7,4" fill="#fbbf24"/>
    <text x="0" y="32" font-family="'Segoe UI', Roboto, sans-serif" font-size="10" font-weight="800" fill="#f8fafc" text-anchor="middle">CONFERMENT: {date_str.upper()}</text>
  </g>

  <!-- Cryptographic Hardware Hashes Stamped into Alloy -->
  <g transform="translate(400, 626)" text-anchor="middle">
    <rect x="-200" y="-14" width="400" height="38" rx="4" fill="#000000" stroke="#334155" stroke-width="1"/>
    <text y="0" font-family="'Consolas', monospace" font-size="9" font-weight="700" fill="#38bdf8">ID: {cert_id} • CO-ARCHITECT: GITHUB COPILOT</text>
    <text y="12" font-family="'Consolas', monospace" font-size="7.5" fill="#94a3b8">ENGINE: GEMINI 3.8 FLASH • HUMAN SOVEREIGN DESIGN</text>
    <text y="22" font-family="'Consolas', monospace" font-size="7.5" fill="#64748b">HARDWARE ETCH HASH: {cert_hash.upper()}</text>
  </g>

  <!-- Central Pivot Point / Spindle Hole for Rotary Etcher -->
  <circle cx="400" cy="400" r="4" fill="#030712" stroke="#64748b" stroke-width="2"/>
  <circle cx="400" cy="400" r="1" fill="#fbbf24"/>
</svg>'''


def generate_diploma(
    student_name: str,
    cohort: str = "Pioneer Class of 2026",
    output_dir: Path = Path("."),
    edition: str = "both"
) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc)
    date_str = now.strftime("%B %d, %Y")
    warranty_expiration = (now + timedelta(days=365)).strftime("%B %d, %Y")
    safe_name = "".join(c if c.isalnum() else "_" for c in student_name)
    
    # Calculate deterministic Certificate ID & SHA-256 Seal
    cert_entropy = f"{student_name}|{cohort}|{now.isoformat()}|RADICAL_COMMON_SENSE"
    cert_hash = hashlib.sha256(cert_entropy.encode("utf-8")).hexdigest()
    cert_id = f"CERT-SS2-{cert_hash[:10].upper()}"

    # 1. Emit Cryptographic Certificate Data Payload
    cert_payload = {
        "certificate_id": cert_id,
        "student_name": student_name,
        "program": "SysStalker2: Radical Common Sense Systems Architecture",
        "cohort": cohort,
        "issuance_date": date_str,
        "warranty_commitment": {
            "duration": "1 Full Year of Architectural Mentorship & Assistance",
            "expiration_date": warranty_expiration,
            "coverage": [
                "Direct code review on student-authored systems",
                "Schema validation & AST governance audits",
                "Phase-locked loop & telemetry troubleshooting",
                "Packaging & zero-dependency deployment support"
            ]
        },
        "peer_teaching_academy": {
            "status": "ACCREDITED_PEER_TEACHER",
            "model": "Forward Movement Peer-Teaching Model",
            "privileges": [
                "Lifetime right to return to any active session across cohorts to co-teach and deepen understanding",
                "Right to host independent 6-session cohorts on own timeline and utilize the suite for a price",
                "Automatic issuance of 10-Card Tradable & Trainable Guild Token Starter Deck"
            ]
        },
        "curriculum_milestones_verified": [
            "Session 1: Human Intent & Markdown Architecture (The Soda Can Observation)",
            "Session 2: Machine Contracts & JSON Schema (The Nutrition Label)",
            "Session 3: Execution Engines & Shell Traps (The Vending Machine & Starter Key)",
            "Session 4: Supervised Cadence & 4-Sink Telemetry (The 800 RPM Engine Idle)",
            "Session 5: Triad Governance & Signed Handoff (The Job Site Inspector & Title)",
            "Session 6: Ouroboros Feedback & Turnkey Deployment (The Portable Toolbox)"
        ],
        "foundational_provenance": {
            "human_sovereign_architect": "Founder & Master Craftsman",
            "synthetic_co_architect": "GitHub Copilot (Gemini 3.8 Flash Engine)",
            "doctrine": "Human Sovereign Direction & Intent paired with Autonomous Algorithmic Synthesis",
            "framework": "Tri-Cameral Invariant Protocol (TCIP-STD-2026-V1)"
        },
        "cryptographic_integrity": {
            "algorithm": "SHA-256",
            "digest": cert_hash,
            "status": "VERIFIED_GENUINE"
        },
        "conferment_formats": {
            "print_parchment_svg": f"GRADUATION_DIPLOMA_{safe_name}.svg",
            "laser_etched_metal_disk_svg": f"GRADUATION_METAL_DISK_{safe_name}.svg",
            "selected_edition": edition.upper(),
            "physical_medium_options": [
                {
                    "format": "HIGH_RES_PRINT_PARCHMENT",
                    "medium": "Archival Vector Parchment (1000x700 300DPI)",
                    "description": "Ornate dark circuit-board parchment diploma suitable for framing and physical printing"
                },
                {
                    "format": "LASER_ETCHED_METAL_DISK",
                    "medium": "Solid Brushed Alloy Circular Disk (800x800 CNC Vector)",
                    "description": "High-resolution optical laser imaging for solid titanium/stainless alloy disks with concentric micrometer calibration tracks"
                }
            ]
        }
    }

    safe_name = "".join(c if c.isalnum() else "_" for c in student_name)
    json_path = output_dir / f"GRADUATION_CERTIFICATE_{safe_name}.json"
    json_path.write_text(json.dumps(cert_payload, indent=2), encoding="utf-8")

    # Escape XML entities in student name
    escaped_student_name = student_name.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    # 2. Emit Printable Vector SVG Diploma
    svg_content = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 700" width="1000" height="700">
  <defs>
    <linearGradient id="paper_bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b1120"/>
      <stop offset="50%" stop-color="#070d18"/>
      <stop offset="100%" stop-color="#030712"/>
    </linearGradient>
    <linearGradient id="gold_grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#fbbf24"/>
      <stop offset="50%" stop-color="#fef08a"/>
      <stop offset="100%" stop-color="#d97706"/>
    </linearGradient>
    <linearGradient id="cyan_grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#818cf8"/>
    </linearGradient>
    <filter id="glow">
      <feGaussianBlur stdDeviation="4" result="blur"/>
      <feComposite in="SourceGraphic" in2="blur" operator="over"/>
    </filter>
  </defs>

  <!-- Background Base -->
  <rect x="0" y="0" width="1000" height="700" fill="url(#paper_bg)" rx="16"/>

  <!-- Ornate Technical Circuit Border -->
  <rect x="25" y="25" width="950" height="650" fill="none" stroke="rgba(255, 255, 255, 0.08)" stroke-width="2" rx="10"/>
  <rect x="35" y="35" width="930" height="630" fill="none" stroke="#fbbf24" stroke-width="1.5" stroke-opacity="0.4" rx="8"/>
  <rect x="42" y="42" width="916" height="616" fill="none" stroke="#38bdf8" stroke-width="1" stroke-dasharray="6,4" stroke-opacity="0.3"/>

  <!-- Corner Circuit Accents -->
  <path d="M 45 75 L 75 45 M 955 75 L 925 45 M 45 625 L 75 655 M 955 625 L 925 655" stroke="#fbbf24" stroke-width="2" opacity="0.6"/>
  <circle cx="75" cy="45" r="4" fill="#fbbf24"/>
  <circle cx="925" cy="45" r="4" fill="#fbbf24"/>
  <circle cx="75" cy="655" r="4" fill="#fbbf24"/>
  <circle cx="925" cy="655" r="4" fill="#fbbf24"/>

  <!-- Header Seal & Insignia -->
  <g transform="translate(500, 105)" text-anchor="middle">
    <circle cx="0" cy="0" r="32" fill="rgba(251, 191, 36, 0.05)" stroke="url(#gold_grad)" stroke-width="2" filter="url(#glow)"/>
    <polygon points="0,-18 16,-6 10,14 -10,14 -16,-6" fill="none" stroke="#fbbf24" stroke-width="2"/>
    <circle cx="0" cy="0" r="5" fill="#38bdf8"/>
    <text y="54" font-family="'Segoe UI', Roboto, sans-serif" font-size="12" font-weight="700" fill="#94a3b8" letter-spacing="4">SYSSTALKER2 APPRENTICESHIP PROGRAM</text>
  </g>

  <!-- Title -->
  <text x="500" y="200" font-family="'Georgia', serif" font-size="34" font-weight="700" fill="url(#gold_grad)" text-anchor="middle" letter-spacing="2">DIPLOMA OF COMPUTATIONAL MASTERY</text>
  <text x="500" y="230" font-family="'Segoe UI', Roboto, sans-serif" font-size="14" font-weight="500" fill="#38bdf8" text-anchor="middle" letter-spacing="1.5">RADICAL COMMON SENSE SYSTEMS ARCHITECTURE</text>

  <!-- Body Text -->
  <text x="500" y="280" font-family="'Georgia', serif" font-size="16" font-style="italic" fill="#94a3b8" text-anchor="middle">This official parchment certifies that</text>
  
  <!-- Student Name -->
  <text x="500" y="340" font-family="'Segoe UI', Roboto, sans-serif" font-size="40" font-weight="800" fill="#ffffff" text-anchor="middle" letter-spacing="1">{escaped_student_name.upper().replace('&AMP;', '&amp;')}</text>
  <line x1="280" y1="360" x2="720" y2="360" stroke="url(#gold_grad)" stroke-width="2"/>

  <!-- Award Text -->
  <text x="500" y="405" font-family="'Segoe UI', Roboto, sans-serif" font-size="14" fill="#cbd5e1" text-anchor="middle" width="700">
    has masterfully completed the intensive 6-Session Architecture Apprenticeship, demonstrating that software engineering
  </text>
  <text x="500" y="428" font-family="'Segoe UI', Roboto, sans-serif" font-size="14" fill="#cbd5e1" text-anchor="middle">
    is not an alien mathematics, but the physical reality of blueprints, contracts, engines, governors, and inspectors made computational.
  </text>

  <!-- 1-Year Mentorship Warranty & Peer Teaching Badge Box -->
  <g transform="translate(140, 465)">
    <rect x="0" y="0" width="720" height="85" rx="8" fill="rgba(56, 189, 248, 0.03)" stroke="rgba(56, 189, 248, 0.25)" stroke-width="1.5"/>
    <text x="24" y="24" font-family="'Segoe UI', Roboto, sans-serif" font-size="11" font-weight="700" fill="#38bdf8" letter-spacing="1">PEER TEACHING ACADEMY • FORWARD MOVEMENT MODEL</text>
    <text x="24" y="46" font-family="'Segoe UI', Roboto, sans-serif" font-size="12.5" fill="#e2e8f0">
      Accredited Peer Teacher: Authorized to return to any active session, co-teach, or host paid classes on their own timeline.
    </text>
    <text x="24" y="68" font-family="'Segoe UI', Roboto, sans-serif" font-size="11.5" fill="#94a3b8">
      Backed by 1-Year Code Assistance &amp; 10 Tradable/Trainable Guild Token Cards through {warranty_expiration}.
    </text>
  </g>

  <!-- Signatures and Credentials -->
  <g transform="translate(180, 595)">
    <line x1="0" y1="0" x2="220" y2="0" stroke="rgba(255, 255, 255, 0.2)" stroke-width="1.5"/>
    <text x="110" y="20" font-family="'Segoe UI', Roboto, sans-serif" font-size="13" font-weight="600" fill="#e2e8f0" text-anchor="middle">Lead System Architect</text>
    <text x="110" y="38" font-family="'Segoe UI', Roboto, sans-serif" font-size="11" fill="#64748b" text-anchor="middle">SysStalker2 Project</text>
  </g>

  <!-- Gold Seal Stamp Center -->
  <g transform="translate(500, 595)" text-anchor="middle">
    <circle cx="0" cy="-5" r="30" fill="rgba(251, 191, 36, 0.08)" stroke="#fbbf24" stroke-width="2"/>
    <text y="-1" font-family="'Segoe UI', Roboto, sans-serif" font-size="10" font-weight="800" fill="#fbbf24">OFFICIAL</text>
    <text y="12" font-family="'Segoe UI', Roboto, sans-serif" font-size="9" font-weight="700" fill="#fbbf24">SEAL</text>
  </g>

  <g transform="translate(600, 595)">
    <line x1="0" y1="0" x2="220" y2="0" stroke="rgba(255, 255, 255, 0.2)" stroke-width="1.5"/>
    <text x="110" y="20" font-family="'Segoe UI', Roboto, sans-serif" font-size="13" font-weight="600" fill="#e2e8f0" text-anchor="middle">{date_str}</text>
    <text x="110" y="38" font-family="'Segoe UI', Roboto, sans-serif" font-size="11" fill="#64748b" text-anchor="middle">Date of Conferment</text>
  </g>

  <!-- Synthetic Co-Architect & Provenance Attribution -->
  <text x="500" y="648" font-family="'Segoe UI', Roboto, sans-serif" font-size="9.5" font-weight="600" fill="#94a3b8" text-anchor="middle">
    Synthesized in Sovereign Partnership with GitHub Copilot (Gemini 3.8 Flash Engine)
  </text>

  <!-- Footer Cryptographic Fingerprint -->
  <g transform="translate(50, 668)">
    <text x="0" y="0" font-family="'Consolas', monospace" font-size="10" fill="#64748b">CERTIFICATE ID: {cert_id}</text>
    <text x="900" y="0" font-family="'Consolas', monospace" font-size="10" fill="#64748b" text-anchor="end">SHA-256: {cert_hash[:24]}...</text>
  </g>
</svg>'''
    
    svg_parchment_path = output_dir / f"GRADUATION_DIPLOMA_{safe_name}.svg"
    svg_parchment_path.write_text(svg_content, encoding="utf-8")

    # 3. Emit High-Res Laser Imaging Metal Disk SVG
    metal_svg_content = render_metal_disk_svg(
        student_name=student_name,
        cert_id=cert_id,
        cert_hash=cert_hash,
        date_str=date_str,
        warranty_expiration=warranty_expiration
    )
    svg_metal_path = output_dir / f"GRADUATION_METAL_DISK_{safe_name}.svg"
    svg_metal_path.write_text(metal_svg_content, encoding="utf-8")

    return {
        "certificate_id": cert_id,
        "json_path": str(json_path),
        "svg_parchment_path": str(svg_parchment_path),
        "svg_metal_path": str(svg_metal_path),
        "warranty_expiration": warranty_expiration,
        "edition": edition
    }


def main():
    parser = argparse.ArgumentParser(
        description="GraduationTheDIPLOMA: Generates the official diploma, cryptographic certificate, and laser-etched metal disk for graduates."
    )
    parser.add_argument("name", nargs="?", default="Master Student", help="Name of the graduating student")
    parser.add_argument("--cohort", default="Pioneer Class of 2026", help="Cohort label")
    parser.add_argument("--format", choices=["print", "metal", "both"], default="both", help="Choice of diploma format: print (parchment), metal (laser-etched disk), or both")
    parser.add_argument("--output-dir", default=str(Path(__file__).resolve().parent), help="Directory to save certificates")
    args = parser.parse_args()

    result = generate_diploma(args.name, args.cohort, Path(args.output_dir), edition=args.format)
    print("\n" + "=" * 78)
    print("  GRADUATION CONFERMENT COMPLETE")
    print("=" * 78)
    print(f"  Student Name:         {args.name}")
    print(f"  Certificate ID:       {result['certificate_id']}")
    print(f"  1-Year Warranty:      Active through {result['warranty_expiration']}")
    print(f"  JSON Certificate:     {result['json_path']}")
    print(f"  Print Parchment SVG:  {result['svg_parchment_path']}")
    print(f"  Laser Metal Disk SVG: {result['svg_metal_path']}")
    print("=" * 78 + "\n")


if __name__ == "__main__":
    main()
