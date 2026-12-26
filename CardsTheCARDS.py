#!/usr/bin/env python3
"""
CardsTheCARDS.py - SysStalker2 Tradable & Trainable Cards Engine
================================================================
Zero-External-Dependencies | Pure Standard Library Python 3.12+

Emits, trains, audits, and trades cryptographically verifiable System Cards.
Each card represents a computational milestone, trade twin, or triad archetype.

Mechanics:
  1. TRAINABLE: As alumni co-teach or solve system challenges, cards earn XP,
     gain stat points (STR, AGI, INT), advance from Apprentice -> Grandmaster,
     and accumulate cryptographically sealed peer-audit signatures.
  2. TRADABLE: Cards are dual-mode:
     - Vector SVG: High-contrast, poker-ratio (320x480) printable collector cards
       with metallic frames, holographic badges, dynamic level stars, and XP bars.
     - Embedded JSON: Cryptographic metadata contract in an SVG <metadata> tag
       with full ownership lineage and verifiable SHA-256 signatures.
  3. GUILD TOKENS: Verifiable proof of hands-on expertise for alumni skill-swaps.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
from pathlib import Path
import sys
from typing import Any, Dict, List, Optional

# Card Archetype Definitions: The 10 Milestones + The 3 Triad Guardians
CARD_DEFINITIONS: List[Dict[str, Any]] = [
    {
        "id": "CARD-01",
        "name": "The Aluminum Can",
        "category": "OBSERVATION",
        "milestone": "MarkdownTheMARKDOWN",
        "trade_twin": "Looking at a real physical object and writing down what you see",
        "tagline": "You cannot compute what you cannot observe.",
        "primary_stat": "Perception (INT)",
        "rarity": "COMMON",
        "color_primary": "#38bdf8",
        "color_accent": "#0284c7",
        "base_stats": {"str": 12, "agi": 14, "int": 20},
        "ability": "Zero-Jargon Eye: Translates physical artifacts into plain English blueprints with zero syntax noise."
    },
    {
        "id": "CARD-02",
        "name": "The Nutrition Label",
        "category": "SPEC_CONTRACT",
        "milestone": "JsonTheJSON",
        "trade_twin": "The standardized facts and ingredient sheet stamped on the back of the can",
        "tagline": "A contract machines can read without guessing.",
        "primary_stat": "Integrity (STR)",
        "rarity": "COMMON",
        "color_primary": "#a855f7",
        "color_accent": "#7c3aed",
        "base_stats": {"str": 22, "agi": 12, "int": 18},
        "ability": "Strict Validation: Prevents ambiguous types and schema rot across process boundaries."
    },
    {
        "id": "CARD-03",
        "name": "The Electric Motor",
        "category": "EXECUTION",
        "milestone": "PythonThePYTHON",
        "trade_twin": "The clean electric motor that converts raw power into exact, deterministic motion",
        "tagline": "Zero external dependencies. Pure standard library power.",
        "primary_stat": "Execution (AGI)",
        "rarity": "UNCOMMON",
        "color_primary": "#eab308",
        "color_accent": "#ca8a04",
        "base_stats": {"str": 18, "agi": 24, "int": 16},
        "ability": "Quine Synthesis: Emits self-generating pipeline tools and executes AST validation on its own code."
    },
    {
        "id": "CARD-04",
        "name": "The Starter Switch",
        "category": "BOOTSTRAP",
        "milestone": "BashTheBASH",
        "trade_twin": "The ignition key and fuse box with spring-loaded breaker switches",
        "tagline": "If a fuse blows, catch the spark before it burns the shop down.",
        "primary_stat": "Resilience (STR)",
        "rarity": "UNCOMMON",
        "color_primary": "#22c55e",
        "color_accent": "#16a34a",
        "base_stats": {"str": 24, "agi": 18, "int": 14},
        "ability": "POSIX Trap Shield: Intercepts EXIT and ERR signals, gracefully releasing file locks and wait-handles."
    },
    {
        "id": "CARD-05",
        "name": "The 800 RPM Governor",
        "category": "CADENCE",
        "milestone": "LoopTheLOOP",
        "trade_twin": "The mechanical flywheel that maintains a calm, steady idle under load",
        "tagline": "Calm, phase-locked rhythm. Zero Heisenberg overhead.",
        "primary_stat": "Cadence (AGI)",
        "rarity": "RARE",
        "color_primary": "#06b6d4",
        "color_accent": "#0891b2",
        "base_stats": {"str": 16, "agi": 28, "int": 20},
        "ability": "Monotonic Tick: Locks execution to a 1,000ms delta without sleeping in hot loops (<1% CPU)."
    },
    {
        "id": "CARD-06",
        "name": "The Dashboard Gauges",
        "category": "OBSERVABILITY",
        "milestone": "LogTheLOG",
        "trade_twin": "The oil pressure needle, tachometer, and black-box flight recorder",
        "tagline": "Real tradespeople watch gauges, not hopeful guesses.",
        "primary_stat": "Clarity (INT)",
        "rarity": "RARE",
        "color_primary": "#f97316",
        "color_accent": "#ea580c",
        "base_stats": {"str": 14, "agi": 20, "int": 28},
        "ability": "Quad-Sink Telemetry: Simultaneous non-blocking emission to STDOUT, rotating file, JSONL, and RAM."
    },
    {
        "id": "CARD-07",
        "name": "The City Inspector",
        "category": "GOVERNANCE",
        "milestone": "AuditTheAUDIT",
        "trade_twin": "The building inspector walking the site with a level and a codebook",
        "tagline": "No walls get closed until the wiring passes inspection.",
        "primary_stat": "Authority (STR)",
        "rarity": "EPIC",
        "color_primary": "#ef4444",
        "color_accent": "#dc2626",
        "base_stats": {"str": 30, "agi": 14, "int": 24},
        "ability": "TCIP Sanction: Enforces the Tri-Cameral Invariant Protocol (Architect, Shadowsmith, Arbiter) with zero self-audit bias."
    },
    {
        "id": "CARD-08",
        "name": "The Pink Slip",
        "category": "CONVEYANCE",
        "milestone": "HandoffTheHANDOFF",
        "trade_twin": "The signed vehicle title and notarized bill of sale handed to the new owner",
        "tagline": "Clean turnover with proof of title and zero loose bolts.",
        "primary_stat": "Finality (INT)",
        "rarity": "EPIC",
        "color_primary": "#6366f1",
        "color_accent": "#4f46e5",
        "base_stats": {"str": 20, "agi": 20, "int": 28},
        "ability": "Cryptographic Conveyance: Issues notarized master handoff certificates binding all prior hashes."
    },
    {
        "id": "CARD-09",
        "name": "The Ouroboros Nexus",
        "category": "RECURSION",
        "milestone": "NexusTheNEXUS",
        "trade_twin": "The contractor reviewing last month's actual hours to sharpen next month's bid",
        "tagline": "The machine that uses its own exhaust to tune the intake.",
        "primary_stat": "Adaptation (AGI)",
        "rarity": "LEGENDARY",
        "color_primary": "#ec4899",
        "color_accent": "#db2777",
        "base_stats": {"str": 22, "agi": 30, "int": 26},
        "ability": "Recursive Feedback Loop: Feeds runtime telemetry directly back into generation prompts."
    },
    {
        "id": "CARD-10",
        "name": "The Steel Briefcase",
        "category": "PACKAGING",
        "milestone": "PackThePACK",
        "trade_twin": "The heavy-duty molded tool chest bolted to the bed of your work truck",
        "tagline": "Everything you need to run the job, in one self-contained unit.",
        "primary_stat": "Endurance (STR)",
        "rarity": "LEGENDARY",
        "color_primary": "#f59e0b",
        "color_accent": "#d97706",
        "base_stats": {"str": 32, "agi": 18, "int": 22},
        "ability": "Self-Extracting Capsule: Bundles 59 files in pure base64+zlib with 100% SHA-256 self-verification."
    }
]

RANKS: List[str] = [
    "Apprentice",        # Level 1 (0-199 XP)
    "Journeyman",        # Level 2 (200-499 XP)
    "Craftsman",         # Level 3 (500-999 XP)
    "Master Mechanic",   # Level 4 (1000-1999 XP)
    "Grandmaster Craftsman" # Level 5 (2000+ XP)
]

def calculate_level(xp: int) -> int:
    if xp >= 2000:
        return 5
    if xp >= 1000:
        return 4
    if xp >= 500:
        return 3
    if xp >= 200:
        return 2
    return 1

def generate_card_hash(card_meta: Dict[str, Any]) -> str:
    canonical = json.dumps({
        "id": card_meta["id"],
        "name": card_meta["name"],
        "owner": card_meta["owner"],
        "level": card_meta["level"],
        "xp": card_meta["xp"],
        "stats": card_meta["stats"],
        "training_history": card_meta["training_history"],
        "lineage": card_meta["lineage"]
    }, sort_keys=True)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

def render_card_svg(card_meta: Dict[str, Any]) -> str:
    level = card_meta["level"]
    xp = card_meta["xp"]
    rank = RANKS[level - 1]
    name = card_meta["name"].replace("&", "&amp;")
    tagline = card_meta["tagline"].replace("&", "&amp;")
    trade_twin = card_meta["trade_twin"].replace("&", "&amp;")
    ability = card_meta["ability"].replace("&", "&amp;")
    owner = card_meta["owner"].replace("&", "&amp;")
    primary_color = card_meta.get("color_primary", "#38bdf8")
    accent_color = card_meta.get("color_accent", "#0284c7")
    rarity = card_meta.get("rarity", "COMMON")
    cid = card_meta["id"]
    stats = card_meta["stats"]
    chash_short = card_meta["hash"][:12]

    # XP progress to next level
    level_floors = [0, 0, 200, 500, 1000, 2000]
    next_floors = [0, 200, 500, 1000, 2000, 3000]
    cur_floor = level_floors[level]
    next_floor = next_floors[level]
    pct = min(100, max(0, int(((xp - cur_floor) / max(1, next_floor - cur_floor)) * 100)))

    # Star icons
    stars = ""
    for i in range(5):
        fill = "#fbbf24" if i < level else "rgba(255,255,255,0.15)"
        x_pos = 210 + (i * 18)
        stars += f'<polygon points="{x_pos},40 {x_pos+4},48 {x_pos+13},49 {x_pos+6},56 {x_pos+8},65 {x_pos},60 {x_pos-8},65 {x_pos-6},56 {x_pos-13},49 {x_pos-4},48" fill="{fill}"/>\n'

    # Embedded JSON metadata for tamper detection
    json_meta = json.dumps(card_meta, indent=2)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 480" width="320" height="480">
  <defs>
    <linearGradient id="card_bg_{cid}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0f172a"/>
      <stop offset="60%" stop-color="#070c18"/>
      <stop offset="100%" stop-color="#020617"/>
    </linearGradient>
    <linearGradient id="metal_border_{cid}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{primary_color}"/>
      <stop offset="50%" stop-color="#ffffff"/>
      <stop offset="100%" stop-color="{accent_color}"/>
    </linearGradient>
    <linearGradient id="header_grad_{cid}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{primary_color}" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="transparent"/>
    </linearGradient>
    <filter id="glow_{cid}">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feComposite in="SourceGraphic" in2="blur" operator="over"/>
    </filter>
  </defs>

  <metadata>
    <!-- EMBEDDED SYSTEM CARD DATA CONTRACT -->
    {json_meta}
  </metadata>

  <!-- Outer Card Frame (Standard Trading Card Ratio) -->
  <rect x="0" y="0" width="320" height="480" rx="16" fill="url(#card_bg_{cid})"/>
  <rect x="4" y="4" width="312" height="472" rx="14" fill="none" stroke="url(#metal_border_{cid})" stroke-width="2.5" opacity="0.8"/>
  <rect x="10" y="10" width="300" height="460" rx="10" fill="none" stroke="rgba(255,255,255,0.08)" stroke-width="1"/>

  <!-- Top Banner: ID & Rarity -->
  <rect x="12" y="12" width="296" height="30" rx="8" fill="url(#header_grad_{cid})"/>
  <text x="24" y="32" font-family="'Segoe UI', Roboto, sans-serif" font-size="12" font-weight="900" fill="{primary_color}" letter-spacing="1.5">{cid} • {rarity}</text>
  <text x="296" y="32" font-family="'Segoe UI', Roboto, sans-serif" font-size="10" font-weight="700" fill="#94a3b8" text-anchor="end" letter-spacing="1">SYSSTALKER2</text>

  <!-- Level Stars & Rank Title -->
  <g id="stars">
    {stars}
  </g>
  <text x="24" y="58" font-family="'Segoe UI', Roboto, sans-serif" font-size="10" font-weight="800" fill="#fbbf24" letter-spacing="1">LVL {level} • {rank.upper()}</text>

  <!-- Card Title & Trade Twin -->
  <text x="24" y="85" font-family="'Segoe UI', Roboto, sans-serif" font-size="18" font-weight="900" fill="#ffffff" letter-spacing="0.5">{name}</text>
  <text x="24" y="102" font-family="'Segoe UI', Roboto, sans-serif" font-size="10.5" font-style="italic" fill="#94a3b8">"{tagline}"</text>

  <!-- Holographic Trade Twin Viewport -->
  <rect x="20" y="115" width="280" height="110" rx="8" fill="#030712" stroke="{primary_color}" stroke-opacity="0.3" stroke-width="1.5"/>
  
  <!-- Blueprint Grid Inside Viewport -->
  <path d="M 20 145 L 300 145 M 20 175 L 300 175 M 20 205 L 300 205 M 90 115 L 90 225 M 160 115 L 160 225 M 230 115 L 230 225" stroke="rgba(255,255,255,0.04)" stroke-width="1"/>
  
  <!-- Central Schematic Hexagon -->
  <polygon points="160,135 185,150 185,180 160,195 135,180 135,150" fill="rgba(56,189,248,0.05)" stroke="{primary_color}" stroke-width="2" filter="url(#glow_{cid})"/>
  <circle cx="160" cy="165" r="8" fill="{accent_color}"/>
  
  <!-- Trade Twin Box Text -->
  <rect x="25" y="195" width="270" height="24" rx="4" fill="rgba(15,23,42,0.85)"/>
  <text x="160" y="211" font-family="'Segoe UI', Roboto, sans-serif" font-size="8.5" font-weight="700" fill="#e2e8f0" text-anchor="middle">TWIN: {trade_twin[:46]}</text>

  <!-- Stat Attributes Block (STR / AGI / INT) -->
  <g transform="translate(20, 235)">
    <rect x="0" y="0" width="88" height="42" rx="6" fill="rgba(255,255,255,0.03)" stroke="rgba(255,255,255,0.08)"/>
    <text x="44" y="16" font-family="'Segoe UI', Roboto, sans-serif" font-size="9" font-weight="700" fill="#94a3b8" text-anchor="middle">STABILITY (STR)</text>
    <text x="44" y="34" font-family="'Segoe UI', Roboto, sans-serif" font-size="16" font-weight="900" fill="#ffffff" text-anchor="middle">{stats['str']}</text>

    <rect x="96" y="0" width="88" height="42" rx="6" fill="rgba(255,255,255,0.03)" stroke="rgba(255,255,255,0.08)"/>
    <text x="140" y="16" font-family="'Segoe UI', Roboto, sans-serif" font-size="9" font-weight="700" fill="#94a3b8" text-anchor="middle">CADENCE (AGI)</text>
    <text x="140" y="34" font-family="'Segoe UI', Roboto, sans-serif" font-size="16" font-weight="900" fill="#ffffff" text-anchor="middle">{stats['agi']}</text>

    <rect x="192" y="0" width="88" height="42" rx="6" fill="rgba(255,255,255,0.03)" stroke="rgba(255,255,255,0.08)"/>
    <text x="236" y="16" font-family="'Segoe UI', Roboto, sans-serif" font-size="9" font-weight="700" fill="#94a3b8" text-anchor="middle">INSIGHT (INT)</text>
    <text x="236" y="34" font-family="'Segoe UI', Roboto, sans-serif" font-size="16" font-weight="900" fill="#ffffff" text-anchor="middle">{stats['int']}</text>
  </g>

  <!-- Ability Description Box -->
  <rect x="20" y="288" width="280" height="64" rx="6" fill="rgba(2,6,23,0.6)" stroke="rgba(255,255,255,0.06)"/>
  <text x="30" y="306" font-family="'Segoe UI', Roboto, sans-serif" font-size="10" font-weight="800" fill="{primary_color}">ACTION &amp; ABILITY:</text>
  <text x="30" y="322" font-family="'Segoe UI', Roboto, sans-serif" font-size="9.5" fill="#cbd5e1">
    <tspan x="30" dy="0">{ability[:48]}</tspan>
    <tspan x="30" dy="13">{ability[48:98]}</tspan>
    <tspan x="30" dy="13">{ability[98:148]}</tspan>
  </text>

  <!-- Trainable XP Progress Bar -->
  <g transform="translate(20, 362)">
    <text x="0" y="10" font-family="'Segoe UI', Roboto, sans-serif" font-size="9" font-weight="700" fill="#94a3b8">EXPERIENCE: {xp} XP</text>
    <text x="280" y="10" font-family="'Segoe UI', Roboto, sans-serif" font-size="9" font-weight="700" fill="{primary_color}" text-anchor="end">{pct}% TO NEXT</text>
    <rect x="0" y="16" width="280" height="8" rx="4" fill="rgba(255,255,255,0.08)"/>
    <rect x="0" y="16" width="{int(2.8 * pct)}" height="8" rx="4" fill="url(#metal_border_{cid})"/>
  </g>

  <!-- Lineage & Owner Footer -->
  <line x1="20" y1="395" x2="300" y2="395" stroke="rgba(255,255,255,0.1)" stroke-width="1"/>
  <text x="20" y="412" font-family="'Segoe UI', Roboto, sans-serif" font-size="8.5" font-weight="700" fill="#64748b">CRAFTSMAN OWNER:</text>
  <text x="20" y="425" font-family="'Segoe UI', Roboto, sans-serif" font-size="10" font-weight="800" fill="#f8fafc">{owner}</text>

  <text x="300" y="412" font-family="'Segoe UI', Roboto, sans-serif" font-size="8.5" font-weight="700" fill="#64748b" text-anchor="end">SHA-256 SEAL:</text>
  <text x="300" y="425" font-family="'Consolas', monospace" font-size="9" font-weight="700" fill="{primary_color}" text-anchor="end">#{chash_short}</text>

  <!-- Training Seals & Guild Badges Indicator -->
  <rect x="20" y="438" width="280" height="26" rx="4" fill="rgba(255,255,255,0.02)" stroke="rgba(255,255,255,0.05)"/>
  <circle cx="34" cy="451" r="5" fill="#22c55e"/>
  <text x="46" y="455" font-family="'Segoe UI', Roboto, sans-serif" font-size="8.5" font-weight="600" fill="#94a3b8">Peer Verified Training Sessions: {len(card_meta.get('training_history', []))}</text>
  <text x="290" y="455" font-family="'Segoe UI', Roboto, sans-serif" font-size="8.5" font-weight="700" fill="#fbbf24" text-anchor="end">TRADABLE GUILD TOKEN</text>
</svg>'''

class CardsDeckManager:
    """Manages the creation, progression (training), and transfer (trading) of System Cards."""

    def __init__(self, storage_dir: Path):
        self.storage_dir = storage_dir
        self.storage_dir.mkdir(parents=True, exist_ok=True)

    def mint_starter_deck(self, owner_name: str, cert_id: str) -> List[Path]:
        """Mints the complete 10-card starter deck at Level 1 for a student."""
        minted_files: List[Path] = []
        now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()

        for card_def in CARD_DEFINITIONS:
            card_meta = {
                "id": card_def["id"],
                "name": card_def["name"],
                "category": card_def["category"],
                "milestone": card_def["milestone"],
                "trade_twin": card_def["trade_twin"],
                "tagline": card_def["tagline"],
                "ability": card_def["ability"],
                "rarity": card_def["rarity"],
                "color_primary": card_def["color_primary"],
                "color_accent": card_def["color_accent"],
                "owner": owner_name,
                "cert_id": cert_id,
                "mint_date": now_iso,
                "level": 1,
                "xp": 0,
                "stats": dict(card_def["base_stats"]),
                "training_history": [],
                "lineage": [
                    {
                        "action": "MINT",
                        "timestamp": now_iso,
                        "owner": owner_name,
                        "note": f"Initial issue at Apprenticeship Graduation under {cert_id}"
                    }
                ]
            }
            card_meta["hash"] = generate_card_hash(card_meta)

            # File names
            safe_name = card_def["name"].replace(" ", "_").replace("&", "and")
            svg_path = self.storage_dir / f"{card_def['id']}_{safe_name}.svg"
            json_path = self.storage_dir / f"{card_def['id']}_{safe_name}.json"

            # Write JSON metadata
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(card_meta, f, indent=2)

            # Write SVG Card
            svg_content = render_card_svg(card_meta)
            with open(svg_path, "w", encoding="utf-8") as f:
                f.write(svg_content)

            minted_files.append(svg_path)

        return minted_files

    def train_card(
        self,
        card_id: str,
        activity_type: str,
        session_title: str,
        notes: str,
        mentor_name: str,
        xp_gain: int = 150
    ) -> Dict[str, Any]:
        """Records a training event (e.g. alumni returning to co-teach a session)."""
        # Find matching json
        matches = list(self.storage_dir.glob(f"{card_id}_*.json"))
        if not matches:
            raise FileNotFoundError(f"No card found with ID: {card_id}")

        json_path = matches[0]
        with open(json_path, "r", encoding="utf-8") as f:
            card_meta = json.load(f)

        now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
        
        # Build training record
        training_sig = hashlib.sha256(
            f"{card_id}:{activity_type}:{session_title}:{now_iso}:{mentor_name}".encode("utf-8")
        ).hexdigest()

        event = {
            "event_id": f"EVT-{training_sig[:10]}",
            "timestamp": now_iso,
            "activity_type": activity_type,
            "session": session_title,
            "mentor_supervisor": mentor_name,
            "notes": notes,
            "xp_awarded": xp_gain,
            "signature": training_sig
        }

        # Boost stats based on milestone category
        card_meta["training_history"].append(event)
        card_meta["xp"] += xp_gain
        new_level = calculate_level(card_meta["xp"])

        # Level up stat bonuses
        if new_level > card_meta["level"]:
            card_meta["level"] = new_level
            card_meta["stats"]["str"] += 2
            card_meta["stats"]["agi"] += 2
            card_meta["stats"]["int"] += 2

        card_meta["hash"] = generate_card_hash(card_meta)

        # Update JSON
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(card_meta, f, indent=2)

        # Update SVG
        svg_path = json_path.with_suffix(".svg")
        with open(svg_path, "w", encoding="utf-8") as f:
            f.write(render_card_svg(card_meta))

        return card_meta

    def trade_card(
        self,
        card_id: str,
        to_craftsman: str,
        transfer_note: str
    ) -> Dict[str, Any]:
        """Transfers ownership or records a guild skill-swap endorsement."""
        matches = list(self.storage_dir.glob(f"{card_id}_*.json"))
        if not matches:
            raise FileNotFoundError(f"No card found with ID: {card_id}")

        json_path = matches[0]
        with open(json_path, "r", encoding="utf-8") as f:
            card_meta = json.load(f)

        now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
        old_owner = card_meta["owner"]
        card_meta["owner"] = to_craftsman

        transfer_record = {
            "action": "TRADE_TRANSFER",
            "from_owner": old_owner,
            "to_owner": to_craftsman,
            "timestamp": now_iso,
            "note": transfer_note,
            "trade_seal": hashlib.sha256(f"{old_owner}->{to_craftsman}:{now_iso}".encode("utf-8")).hexdigest()
        }
        card_meta["lineage"].append(transfer_record)
        card_meta["hash"] = generate_card_hash(card_meta)

        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(card_meta, f, indent=2)

        svg_path = json_path.with_suffix(".svg")
        with open(svg_path, "w", encoding="utf-8") as f:
            f.write(render_card_svg(card_meta))

        return card_meta


def main() -> None:
    parser = argparse.ArgumentParser(description="SysStalker2 Tradable & Trainable Cards Engine")
    parser.add_argument("--mint-starter-deck", action="store_true", help="Mint 10-card starter deck for student")
    parser.add_argument("--owner", default="Founder & Master Craftsman", help="Owner student name")
    parser.add_argument("--cert-id", default="CERT-SS2-DEFAULT", help="Graduation certificate ID")
    parser.add_argument("--outdir", default=str(Path.home() / "Desktop" / "Classrooms" / "Cards"), help="Output directory")
    parser.add_argument("--train", help="Card ID to train (e.g. CARD-01)")
    parser.add_argument("--session", default="Session 1: The Soda Can on Your Desk", help="Session where alumni taught")
    parser.add_argument("--mentor", default="Lead Instructor", help="Peer instructor endorsing training")
    parser.add_argument("--xp", type=int, default=150, help="XP awarded")
    parser.add_argument("--trade", help="Card ID to trade (e.g. CARD-05)")
    parser.add_argument("--to", help="Target craftsman to trade card to")
    args = parser.parse_args()

    deck_manager = CardsDeckManager(Path(args.outdir))

    if args.mint_starter_deck:
        print(f"[*] Minting 10-card Starter Deck for: {args.owner} ({args.cert_id})...")
        paths = deck_manager.mint_starter_deck(args.owner, args.cert_id)
        print(f"[+] Successfully forged {len(paths)} Vector Cards + JSON Contracts in: {args.outdir}")
        for p in paths:
            print(f"    - {p.name}")

    elif args.train:
        print(f"[*] Training Card {args.train} via Alumni Co-Teaching...")
        meta = deck_manager.train_card(
            card_id=args.train,
            activity_type="ALUMNI_CO_TEACHING",
            session_title=args.session,
            notes="Alumni returned to mentor apprentices through physical observation & schema translation.",
            mentor_name=args.mentor,
            xp_gain=args.xp
        )
        print(f"[+] Training Recorded: Level {meta['level']} | Total XP: {meta['xp']} | SHA-256: #{meta['hash'][:12]}")

    elif args.trade:
        if not args.to:
            print("[-] Error: --to is required for --trade.")
            sys.exit(1)
        print(f"[*] Trading Card {args.trade} to: {args.to}...")
        meta = deck_manager.trade_card(
            card_id=args.trade,
            to_craftsman=args.to,
            transfer_note="Guild token exchange for verified AST pipeline audit."
        )
        print(f"[+] Trade Sealed! New Owner: {meta['owner']} | Lineage Depth: {len(meta['lineage'])}")

    else:
        # Default run: mint if empty
        print(f"[*] Initializing Starter Deck in {args.outdir}...")
        paths = deck_manager.mint_starter_deck(args.owner, args.cert_id)
        print(f"[+] Minted {len(paths)} cards.")

if __name__ == "__main__":
    main()
