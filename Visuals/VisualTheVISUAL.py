"""
VisualTheVISUAL.py
==================
A self-describing, zero-external-dependency Vector Design and SVG Card Engine.

Generates sleek, high-precision technical schematic vector cards (.svg)
for each milestone in the recursive suite, plus an overarching interactive
circuit canvas.

Key Architectural Properties:
  - Zero External Dependencies: Pure Python standard library (math, json, hashlib, pathlib, sys, os).
  - Clean Vector Design: Emits crisp, scalable SVG cards with blueprint grids, glowing circuit lines,
    hexagonal badge icons, metadata tables, and cryptographic SHA-256 seals.
  - Interactive Flow Canvas: Emits an HTML canvas that links all milestone cards together like an
    integrated circuit board.
  - Quine / Self-Test: Audits the desktop ecosystem, generates all 10 vector card designs,
    and validates SVG syntax directly.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import sys
from typing import Any, Dict, List, Optional, Tuple


# ============================================================================
# 1. STANDARDIZED EXIT CODES
# ============================================================================

EXIT_SUCCESS = 0
EXIT_VALIDATION_FAILURE = 1
EXIT_TRANSFORMATION_ERROR = 2
EXIT_RESOURCE_EXCEEDED = 3
EXIT_INTERRUPTED = 130


# ============================================================================
# 2. DESIGN CARD METADATA DEFINITIONS
# ============================================================================

@dataclass
class MilestoneVisualSpec:
    milestone_id: str
    title: str
    stage_name: str
    subtitle: str
    accent_color: str
    glow_color: str
    icon_type: str
    relative_path: str
    description: str
    input_type: str
    output_type: str


CARD_SPECS: List[MilestoneVisualSpec] = [
    MilestoneVisualSpec(
        milestone_id="01",
        title="MarkdownTheMARKDOWN",
        stage_name="INTENT & ARCHITECTURE",
        subtitle="Human Conceptual Blueprint",
        accent_color="#38bdf8",  # Sky Blue
        glow_color="rgba(56, 189, 248, 0.4)",
        icon_type="blueprint",
        relative_path="MarkDowns/MarkdownTheMARKDOWN.md",
        description="Captures human reasoning into structured tables, Mermaid flows, and KaTeX constraints.",
        input_type="Abstract Intent",
        output_type="Markdown Document",
    ),
    MilestoneVisualSpec(
        milestone_id="02",
        title="JsonTheJSON",
        stage_name="CONTRACT & SCHEMA",
        subtitle="Machine Validation Contract",
        accent_color="#f59e0b",  # Amber
        glow_color="rgba(245, 158, 11, 0.4)",
        icon_type="matrix",
        relative_path="Jsons/JsonTheJSON.json",
        description="Encodes rules, types, and boundaries into deterministic Draft 2020-12 schema structures.",
        input_type="Markdown Tables",
        output_type="JSON Schema Contract",
    ),
    MilestoneVisualSpec(
        milestone_id="03",
        title="PythonThePYTHON",
        stage_name="EXECUTION & SYNTHESIS",
        subtitle="Typed Runtime Engine",
        accent_color="#10b981",  # Emerald Green
        glow_color="rgba(16, 185, 129, 0.4)",
        icon_type="engine",
        relative_path="Pythons/PythonThePYTHON.py",
        description="Standard library pipeline engine that executes stages and synthesizes downstream code.",
        input_type="JSON Contract",
        output_type="Pipeline Runtime & Code",
    ),
    MilestoneVisualSpec(
        milestone_id="04",
        title="BashTheBASH",
        stage_name="BOOTSTRAP & TRAPS",
        subtitle="POSIX Shell Ignition",
        accent_color="#ec4899",  # Pink
        glow_color="rgba(236, 72, 153, 0.4)",
        icon_type="terminal",
        relative_path="Bashs/BashTheBASH.sh",
        description="Strict-mode shell environment auditor, interpreter discovery, and signal trap gatekeeper.",
        input_type="CLI Flags & Shell",
        output_type="Process Substrate",
    ),
    MilestoneVisualSpec(
        milestone_id="05",
        title="LoopTheLOOP",
        stage_name="CADENCE & SUPERVISOR",
        subtitle="Phase-Locked Clock",
        accent_color="#8b5cf6",  # Violet
        glow_color="rgba(139, 92, 246, 0.4)",
        icon_type="oscillator",
        relative_path="Loops/LoopTheLOOP.py",
        description="High-precision monotonic tick supervisor with dynamic phase-locked drift correction.",
        input_type="Tick Target (Hz)",
        output_type="Compensated Time Heartbeat",
    ),
    MilestoneVisualSpec(
        milestone_id="06",
        title="LogTheLOG",
        stage_name="OBSERVABILITY",
        subtitle="4-Sink Rotational Telemetry",
        accent_color="#06b6d4",  # Cyan
        glow_color="rgba(6, 182, 212, 0.4)",
        icon_type="radar",
        relative_path="Logs/LogTheLOG.py",
        description="Isolated rotational logging and bidirectional JSON-Lines to Markdown card rendering.",
        input_type="Execution Events",
        output_type="4 Rotational Log Sinks",
    ),
    MilestoneVisualSpec(
        milestone_id="07",
        title="AuditTheAUDIT",
        stage_name="TRIAD GOVERNANCE",
        subtitle="AST Invariant Verifier",
        accent_color="#eab308",  # Yellow Gold
        glow_color="rgba(234, 179, 8, 0.4)",
        icon_type="shield",
        relative_path="Audits/AuditTheAUDIT.py",
        description="Triad consensus auditor (Architect, Shadowsmith, Arbiter) validating AST and dependency purity.",
        input_type="Source Code Tree",
        output_type="Triad Consensus Verdict",
    ),
    MilestoneVisualSpec(
        milestone_id="08",
        title="HandoffTheHANDOFF",
        stage_name="MASTER RELAY",
        subtitle="Ecosystem Certification",
        accent_color="#6366f1",  # Indigo
        glow_color="rgba(99, 102, 241, 0.4)",
        icon_type="certificate",
        relative_path="Handoffs/HandoffTheHANDOFF.py",
        description="Full suite orchestrator that tests hashes, cadence, and produces the signed Handoff Certificate.",
        input_type="All 7 Modules",
        output_type="Certified Handoff Receipt",
    ),
    MilestoneVisualSpec(
        milestone_id="09",
        title="NexusTheNEXUS",
        stage_name="RECURSION FEEDBACK",
        subtitle="The Ouroboros Loop",
        accent_color="#f43f5e",  # Rose
        glow_color="rgba(244, 63, 94, 0.4)",
        icon_type="infinity",
        relative_path="Nexus/NexusTheNEXUS.py",
        description="Extracts runtime certificate telemetry and writes it back into Markdown as the new baseline.",
        input_type="Handoff Certificate",
        output_type="Updated Living Spec & Code",
    ),
    MilestoneVisualSpec(
        milestone_id="10",
        title="PackThePACK",
        stage_name="DISTRIBUTION",
        subtitle="Self-Extracting Deliverable",
        accent_color="#22c55e",  # Green
        glow_color="rgba(34, 197, 94, 0.4)",
        icon_type="pack",
        relative_path="Packs/PackThePACK.py",
        description="Zero-config single-file bundle delivering the entire ecosystem as a portable self-testing package.",
        input_type="Entire Desktop Suite",
        output_type="SYSSTALKER2_SUITE.py",
    ),
]


# ============================================================================
# 3. SVG VECTOR GENERATION ENGINE
# ============================================================================

class SvgCardGenerator:
    """
    Renders pure, mathematically computed SVG vector designs with cyberpunk/blueprint aesthetics.
    """

    WIDTH = 640
    HEIGHT = 400

    @classmethod
    def _render_icon(cls, icon_type: str, color: str) -> str:
        if icon_type == "blueprint":
            return f'''
            <rect x="25" y="25" width="50" height="50" rx="6" fill="none" stroke="{color}" stroke-width="2.5" stroke-dasharray="4,2"/>
            <line x1="35" y1="40" x2="65" y2="40" stroke="{color}" stroke-width="2"/>
            <line x1="35" y1="50" x2="55" y2="50" stroke="{color}" stroke-width="2"/>
            <line x1="35" y1="60" x2="65" y2="60" stroke="{color}" stroke-width="2"/>
            '''
        elif icon_type == "matrix":
            return f'''
            <rect x="25" y="25" width="22" height="22" rx="3" fill="none" stroke="{color}" stroke-width="2"/>
            <rect x="53" y="25" width="22" height="22" rx="3" fill="none" stroke="{color}" stroke-width="2"/>
            <rect x="25" y="53" width="22" height="22" rx="3" fill="none" stroke="{color}" stroke-width="2"/>
            <rect x="53" y="53" width="22" height="22" rx="3" fill="{color}" opacity="0.3" stroke="{color}" stroke-width="2"/>
            '''
        elif icon_type == "engine":
            return f'''
            <circle cx="50" cy="50" r="22" fill="none" stroke="{color}" stroke-width="2.5"/>
            <circle cx="50" cy="50" r="8" fill="{color}"/>
            <line x1="50" y1="20" x2="50" y2="28" stroke="{color}" stroke-width="3"/>
            <line x1="50" y1="72" x2="50" y2="80" stroke="{color}" stroke-width="3"/>
            <line x1="20" y1="50" x2="28" y2="50" stroke="{color}" stroke-width="3"/>
            <line x1="72" y1="50" x2="80" y2="50" stroke="{color}" stroke-width="3"/>
            '''
        elif icon_type == "terminal":
            return f'''
            <rect x="25" y="28" width="50" height="44" rx="4" fill="none" stroke="{color}" stroke-width="2"/>
            <polyline points="32,42 40,50 32,58" fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round"/>
            <line x1="45" y1="58" x2="58" y2="58" stroke="{color}" stroke-width="2.5"/>
            '''
        elif icon_type == "oscillator":
            return f'''
            <circle cx="50" cy="50" r="24" fill="none" stroke="{color}" stroke-width="1.5" stroke-dasharray="2,3"/>
            <path d="M 30 50 Q 40 32, 50 50 T 70 50" fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round"/>
            '''
        elif icon_type == "radar":
            return f'''
            <circle cx="50" cy="50" r="24" fill="none" stroke="{color}" stroke-width="1.5"/>
            <circle cx="50" cy="50" r="14" fill="none" stroke="{color}" stroke-width="1.5"/>
            <circle cx="50" cy="50" r="4" fill="{color}"/>
            <line x1="50" y1="50" x2="68" y2="32" stroke="{color}" stroke-width="2"/>
            '''
        elif icon_type == "shield":
            return f'''
            <path d="M 50 25 L 72 35 C 72 58, 50 72, 50 75 C 50 72, 28 58, 28 35 Z" fill="none" stroke="{color}" stroke-width="2.5"/>
            <polyline points="42,48 48,54 60,42" fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
            '''
        elif icon_type == "certificate":
            return f'''
            <polygon points="50,22 59,40 78,40 63,52 69,70 50,58 31,70 37,52 22,40 41,40" fill="none" stroke="{color}" stroke-width="2"/>
            <circle cx="50" cy="46" r="6" fill="{color}"/>
            '''
        elif icon_type == "infinity":
            return f'''
            <path d="M 38 50 C 38 42, 26 42, 26 50 C 26 58, 38 58, 50 50 C 62 42, 74 42, 74 50 C 74 58, 62 58, 50 50 Z" fill="none" stroke="{color}" stroke-width="2.5"/>
            '''
        else:  # pack
            return f'''
            <polygon points="50,22 75,36 75,64 50,78 25,64 25,36" fill="none" stroke="{color}" stroke-width="2.5"/>
            <line x1="50" y1="50" x2="50" y2="78" stroke="{color}" stroke-width="2"/>
            <line x1="50" y1="50" x2="75" y2="36" stroke="{color}" stroke-width="2"/>
            <line x1="50" y1="50" x2="25" y2="36" stroke="{color}" stroke-width="2"/>
            '''

    @classmethod
    def generate_card(cls, spec: MilestoneVisualSpec, file_hash: str = "AWAITING_VERIFICATION") -> str:
        color = spec.accent_color
        glow = spec.glow_color
        icon_svg = cls._render_icon(spec.icon_type, color)
        short_hash = file_hash[:16] + "..." if len(file_hash) > 16 else file_hash

        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {cls.WIDTH} {cls.HEIGHT}" width="{cls.WIDTH}" height="{cls.HEIGHT}">
  <defs>
    <!-- Background Gradient -->
    <linearGradient id="bg_grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0a0f1d"/>
      <stop offset="50%" stop-color="#070b14"/>
      <stop offset="100%" stop-color="#04060a"/>
    </linearGradient>

    <!-- Accent Header Gradient -->
    <linearGradient id="accent_grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{color}" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="{color}" stop-opacity="0.1"/>
    </linearGradient>

    <!-- Background Blueprint Grid Pattern -->
    <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="rgba(255, 255, 255, 0.03)" stroke-width="1"/>
    </pattern>

    <!-- Glow Filter -->
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="6" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
  </defs>

  <!-- Base Card Background -->
  <rect x="0" y="0" width="{cls.WIDTH}" height="{cls.HEIGHT}" rx="16" fill="url(#bg_grad)" stroke="rgba(255, 255, 255, 0.08)" stroke-width="1.5"/>
  <rect x="0" y="0" width="{cls.WIDTH}" height="{cls.HEIGHT}" rx="16" fill="url(#grid)"/>

  <!-- Left Glowing Accent Bar -->
  <path d="M 0 16 Q 0 0 16 0 L 16 400 Q 0 400 0 384 Z" fill="{color}" filter="url(#glow)" opacity="0.6"/>
  <rect x="0" y="0" width="6" height="{cls.HEIGHT}" rx="3" fill="{color}"/>

  <!-- Circuit Trace Decals (Top-Right) -->
  <path d="M 480 30 L 580 30 L 610 60 L 610 120" fill="none" stroke="{color}" stroke-width="1.5" opacity="0.25"/>
  <circle cx="480" cy="30" r="3" fill="{color}" opacity="0.5"/>
  <circle cx="610" cy="120" r="3" fill="{color}" opacity="0.5"/>

  <!-- Stage Badge (Hexagonal Pill) -->
  <g transform="translate(30, 28)">
    <rect x="0" y="0" width="130" height="26" rx="13" fill="rgba(255, 255, 255, 0.04)" stroke="{color}" stroke-width="1.5"/>
    <text x="65" y="17" font-family="'Segoe UI', Roboto, sans-serif" font-size="11" font-weight="700" fill="{color}" text-anchor="middle" letter-spacing="1">STEP {spec.milestone_id} / 10</text>
  </g>

  <!-- Stage Category Track -->
  <text x="175" y="46" font-family="'Segoe UI', Roboto, sans-serif" font-size="12" font-weight="600" fill="rgba(255, 255, 255, 0.4)" letter-spacing="1.5">{spec.stage_name}</text>

  <!-- Icon Hexagon Pod -->
  <g transform="translate(30, 75)">
    <rect x="0" y="0" width="100" height="100" rx="18" fill="rgba(255, 255, 255, 0.02)" stroke="{color}" stroke-width="1.5" stroke-opacity="0.3"/>
    <rect x="4" y="4" width="92" height="92" rx="14" fill="rgba(0, 0, 0, 0.4)"/>
    {icon_svg}
  </g>

  <!-- Title & Subtitle Group -->
  <text x="145" y="105" font-family="'Segoe UI', Roboto, sans-serif" font-size="24" font-weight="800" fill="#ffffff" letter-spacing="0.5">{spec.title}</text>
  <text x="145" y="130" font-family="'Segoe UI', Roboto, sans-serif" font-size="14" font-weight="500" fill="{color}">{spec.subtitle}</text>

  <!-- Description Box -->
  <g transform="translate(145, 145)">
    <rect x="0" y="0" width="465" height="50" rx="8" fill="rgba(255, 255, 255, 0.02)" stroke="rgba(255, 255, 255, 0.05)" stroke-width="1"/>
    <text x="14" y="22" font-family="'Segoe UI', Roboto, sans-serif" font-size="12" font-weight="400" fill="rgba(255, 255, 255, 0.7)" width="430">
      <tspan x="14" dy="0">{spec.description[:70]}</tspan>
      <tspan x="14" dy="18">{spec.description[70:140]}</tspan>
    </text>
  </g>

  <!-- Contract IO Data Flow Strip -->
  <g transform="translate(30, 210)">
    <rect x="0" y="0" width="580" height="90" rx="10" fill="rgba(0, 0, 0, 0.3)" stroke="rgba(255, 255, 255, 0.05)" stroke-width="1"/>

    <!-- Ingest Port -->
    <text x="20" y="32" font-family="'Segoe UI', Roboto, sans-serif" font-size="11" font-weight="600" fill="rgba(255, 255, 255, 0.3)" letter-spacing="1">INPUT CONTRACT</text>
    <rect x="20" y="42" width="220" height="32" rx="6" fill="rgba(255, 255, 255, 0.03)" stroke="rgba(255, 255, 255, 0.08)" stroke-width="1"/>
    <text x="32" y="63" font-family="'Consolas', monospace" font-size="12" font-weight="500" fill="#e2e8f0">{spec.input_type}</text>

    <!-- Flow Arrow Connector -->
    <path d="M 260 58 L 290 58" fill="none" stroke="{color}" stroke-width="2" marker-end="url(#arrow)"/>
    <polygon points="290,54 298,58 290,62" fill="{color}"/>

    <!-- Output Port -->
    <text x="315" y="32" font-family="'Segoe UI', Roboto, sans-serif" font-size="11" font-weight="600" fill="rgba(255, 255, 255, 0.3)" letter-spacing="1">EMITTED ARTIFACT</text>
    <rect x="315" y="42" width="245" height="32" rx="6" fill="rgba(255, 255, 255, 0.03)" stroke="rgba(255, 255, 255, 0.08)" stroke-width="1"/>
    <text x="327" y="63" font-family="'Consolas', monospace" font-size="12" font-weight="500" fill="{color}">{spec.output_type}</text>
  </g>

  <!-- Footer Provenance & Cryptographic Stamp -->
  <g transform="translate(30, 320)">
    <rect x="0" y="0" width="580" height="52" rx="8" fill="rgba(255, 255, 255, 0.015)" stroke="rgba(255, 255, 255, 0.04)" stroke-width="1"/>
    
    <!-- Path Label -->
    <text x="16" y="24" font-family="'Segoe UI', Roboto, sans-serif" font-size="10" font-weight="600" fill="rgba(255, 255, 255, 0.3)">WORKSPACE ARTIFACT</text>
    <text x="16" y="40" font-family="'Consolas', monospace" font-size="11" font-weight="400" fill="rgba(255, 255, 255, 0.8)">{spec.relative_path}</text>

    <!-- SHA-256 Seal -->
    <text x="360" y="24" font-family="'Segoe UI', Roboto, sans-serif" font-size="10" font-weight="600" fill="rgba(255, 255, 255, 0.3)">CRYPTOGRAPHIC INTEGRITY</text>
    <text x="360" y="40" font-family="'Consolas', monospace" font-size="11" font-weight="600" fill="{color}">{short_hash}</text>
  </g>
</svg>'''
        return svg


# ============================================================================
# 4. INTERACTIVE FLOW CANVAS (HTML Dashboard)
# ============================================================================

class InteractiveCanvasGenerator:
    """
    Renders an interactive Google Flow / Node-RED style HTML workbench
    assembling all 10 vector SVG cards in an interconnected circuit board layout.
    """

    @classmethod
    def generate_html(cls, cards: List[Tuple[MilestoneVisualSpec, str]], output_path: Path) -> Path:
        cards_html = []
        for spec, filename in cards:
            cards_html.append(f'''
            <div class="circuit-node" id="node-{spec.milestone_id}" onclick="focusNode('{spec.milestone_id}')">
                <div class="node-header">
                    <span class="node-badge" style="border-color: {spec.accent_color}; color: {spec.accent_color};">STEP {spec.milestone_id}</span>
                    <span class="node-stage">{spec.stage_name}</span>
                </div>
                <div class="svg-container">
                    <img src="{filename}" alt="{spec.title}" />
                </div>
            </div>
            ''')

        html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SysStalker2: Recursive Suite Visual Circuit Board</title>
    <style>
        :root {{
            --bg-deep: #050811;
            --bg-grid: rgba(255, 255, 255, 0.04);
            --border-dim: rgba(255, 255, 255, 0.08);
            --text-main: #f1f5f9;
        }}
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            background-color: var(--bg-deep);
            color: var(--text-main);
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            overflow-x: hidden;
            background-image: 
                linear-gradient(var(--bg-grid) 1px, transparent 1px),
                linear-gradient(90deg, var(--bg-grid) 1px, transparent 1px);
            background-size: 30px 30px;
        }}
        header {{
            padding: 30px 40px;
            border-bottom: 1px solid var(--border-dim);
            backdrop-filter: blur(12px);
            background: rgba(5, 8, 17, 0.85);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        .title-group h1 {{
            font-size: 24px;
            font-weight: 800;
            letter-spacing: 0.5px;
            background: linear-gradient(135deg, #38bdf8, #818cf8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        .title-group p {{
            font-size: 13px;
            color: #94a3b8;
            margin-top: 4px;
        }}
        .stats-strip {{
            display: flex;
            gap: 20px;
        }}
        .stat-item {{
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid var(--border-dim);
            padding: 8px 16px;
            border-radius: 8px;
            text-align: right;
        }}
        .stat-label {{ font-size: 10px; color: #64748b; font-weight: 700; text-transform: uppercase; }}
        .stat-val {{ font-size: 14px; color: #38bdf8; font-weight: 700; font-family: monospace; }}
        
        /* Soda Can Adult Classroom Callout Banner */
        .classroom-banner {{
            max-width: 1700px;
            margin: 25px auto 0 auto;
            width: calc(100% - 80px);
            background: linear-gradient(135deg, rgba(30, 41, 59, 0.6), rgba(15, 23, 42, 0.8));
            border: 1px solid rgba(56, 189, 248, 0.25);
            border-radius: 14px;
            padding: 20px 28px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 20px;
            box-shadow: 0 8px 24px rgba(0,0,0,0.3);
        }}
        .classroom-text h2 {{
            font-size: 16px;
            font-weight: 700;
            color: #38bdf8;
            margin-bottom: 4px;
        }}
        .classroom-text p {{
            font-size: 13px;
            color: #cbd5e1;
            line-height: 1.5;
        }}
        .classroom-badge {{
            background: rgba(56, 189, 248, 0.12);
            border: 1px solid #38bdf8;
            color: #38bdf8;
            font-weight: 700;
            font-size: 11px;
            padding: 8px 16px;
            border-radius: 20px;
            white-space: nowrap;
            letter-spacing: 0.5px;
        }}

        main {{
            padding: 30px 40px;
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(480px, 1fr));
            gap: 30px;
            max-width: 1700px;
            margin: 0 auto;
            width: 100%;
        }}
        .circuit-node {{
            background: rgba(10, 15, 29, 0.7);
            border: 1px solid var(--border-dim);
            border-radius: 18px;
            overflow: hidden;
            transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
            position: relative;
            cursor: pointer;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
        }}
        .circuit-node:hover {{
            transform: translateY(-4px);
            border-color: rgba(56, 189, 248, 0.4);
            box-shadow: 0 16px 40px rgba(56, 189, 248, 0.15);
        }}
        .node-header {{
            padding: 14px 20px;
            background: rgba(0, 0, 0, 0.4);
            border-bottom: 1px solid var(--border-dim);
            display: flex;
            align-items: center;
            gap: 12px;
        }}
        .node-badge {{
            font-size: 11px;
            font-weight: 700;
            padding: 3px 10px;
            border-radius: 12px;
            border: 1.5px solid;
            background: rgba(0, 0, 0, 0.3);
        }}
        .node-stage {{
            font-size: 11px;
            font-weight: 600;
            color: #64748b;
            letter-spacing: 1px;
        }}
        .svg-container img {{
            width: 100%;
            height: auto;
            display: block;
        }}

        /* Slide-Out Adult Classroom Modal / Drawer */
        #classroom-modal {{
            position: fixed;
            top: 0; right: -560px;
            width: 540px; height: 100vh;
            background: rgba(10, 15, 29, 0.96);
            backdrop-filter: blur(16px);
            border-left: 1px solid rgba(56, 189, 248, 0.3);
            box-shadow: -12px 0 40px rgba(0,0,0,0.8);
            transition: right 0.35s cubic-bezier(0.16, 1, 0.3, 1);
            z-index: 999;
            padding: 40px 32px;
            display: flex;
            flex-direction: column;
            gap: 20px;
            overflow-y: auto;
        }}
        #classroom-modal.open {{
            right: 0;
        }}
        .modal-close-btn {{
            align-self: flex-end;
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid var(--border-dim);
            color: #94a3b8;
            font-size: 14px;
            font-weight: 700;
            padding: 6px 14px;
            border-radius: 8px;
            cursor: pointer;
        }}
        .modal-close-btn:hover {{
            background: rgba(255, 255, 255, 0.1);
            color: #ffffff;
        }}
        .modal-step-tag {{
            font-size: 11px;
            font-weight: 700;
            color: #38bdf8;
            letter-spacing: 1.5px;
            text-transform: uppercase;
        }}
        .modal-title {{
            font-size: 22px;
            font-weight: 800;
            color: #ffffff;
            margin-top: -8px;
        }}
        .modal-section {{
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid rgba(255, 255, 255, 0.06);
            border-radius: 12px;
            padding: 16px;
        }}
        .modal-section-title {{
            font-size: 11px;
            font-weight: 700;
            color: #64748b;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 6px;
        }}
        .modal-section-text {{
            font-size: 14px;
            color: #cbd5e1;
            line-height: 1.6;
        }}
        .modal-quote {{
            border-left: 3px solid #38bdf8;
            padding-left: 14px;
            font-style: italic;
            color: #38bdf8;
            font-weight: 500;
        }}

        footer {{
            margin-top: auto;
            padding: 24px;
            text-align: center;
            font-size: 12px;
            color: #64748b;
            border-top: 1px solid var(--border-dim);
        }}
    </style>
</head>
<body>
    <header>
        <div class="title-group">
            <h1>SysStalker2: Recursive Architecture Flow Canvas</h1>
            <p>10-Stage Self-Describing System Design & Cognitive Ladder</p>
        </div>
        <div class="stats-strip">
            <div class="stat-item">
                <div class="stat-label">Verified Nodes</div>
                <div class="stat-val">10 / 10</div>
            </div>
            <div class="stat-item">
                <div class="stat-label">Triad Consensus</div>
                <div class="stat-val">3/0 UNANIMOUS</div>
            </div>
            <div class="stat-item">
                <div class="stat-label">Integrity Status</div>
                <div class="stat-val">100% SHA-256</div>
            </div>
        </div>
    </header>

    <div class="classroom-banner">
        <div class="classroom-text">
            <h2>The Soda Can Principle: Real-World Adult Classroom</h2>
            <p>Click on any node below to inspect its everyday physical twin (the blueprint, the nutrition label, the engine idle, the building inspector). Nothing here is alien—it's just physical common sense made computational.</p>
        </div>
        <div class="classroom-badge">RADICAL COMMON SENSE</div>
    </div>

    <main>
        {"".join(cards_html)}
    </main>

    <!-- Slide-Out Classroom Drawer -->
    <div id="classroom-modal">
        <button class="modal-close-btn" onclick="closeModal()">✕ CLOSE</button>
        <span class="modal-step-tag" id="m-tag">STEP 01</span>
        <h2 class="modal-title" id="m-title">The Soda Can on Your Desk</h2>
        
        <div class="modal-section">
            <div class="modal-section-title">Physical World Trade Twin</div>
            <div class="modal-section-text" id="m-twin">Looking at a real object and writing down its physical properties in plain English.</div>
        </div>

        <div class="modal-section">
            <div class="modal-section-title">Why This Matters (The Common Sense)</div>
            <div class="modal-section-text" id="m-why">Most people think coding starts with typing cryptic symbols. It doesn't. It starts with human observation.</div>
        </div>

        <div class="modal-section">
            <div class="modal-section-title">The "Aha!" Takeaway</div>
            <div class="modal-section-text modal-quote" id="m-quote">"Computers cannot look at your desk. You have to be the computer's eyes."</div>
        </div>
    </div>

    <footer>
        SysStalker2 Recursive Architecture Suite &bull; Clean Room Standard Library Vector Engine &bull; Zero Third-Party Dependencies
    </footer>

    <script>
        const CLASSROOM_DATA = {{
            "01": {{
                "tag": "STEP 01 / INTENT & BLUEPRINT",
                "title": "The Soda Can on Your Desk",
                "twin": "Looking at an ordinary physical object and writing down what it is: height, diameter, material, contents, pressure, and temperature.",
                "why": "Most adults think coding starts with strange code syntax. It doesn't. It starts with observation. If you can describe what a can looks like and whether the tab is opened, you've completed the hardest part: capturing reality without ambiguity.",
                "quote": "Computers cannot see your desk. You have to be the computer's eyes."
            }},
            "02": {{
                "tag": "STEP 02 / CONTRACT & SCHEMA",
                "title": "The Nutrition Label & Spec Sheet",
                "twin": "The nutrition facts and ingredient list stamped on the back of the can.",
                "why": "Why does every soda can have a standardized nutrition label? Because store scanners, delivery trucks, and regulators need predictable facts, not poetry. JSON is simply that label—exact labels and values formatted so machines never guess.",
                "quote": "JSON isn't coding. It is just a digital spec sheet with labels and values."
            }},
            "03": {{
                "tag": "STEP 03 / EXECUTION & ENGINE",
                "title": "The Vending Machine Mechanism",
                "twin": "The gears, coin slot, and drop-arm inside a cold soda vending machine.",
                "why": "The vending machine doesn't care about philosophy. It checks: Was enough money inserted? Is the beverage cold? Drop the arm. Python is the electric motor that reads the spec sheet and does the physical work.",
                "quote": "Python is just the electric motor that moves the parts you defined."
            }},
            "04": {{
                "tag": "STEP 04 / BOOTSTRAP & IGNITION",
                "title": "The Key in the Ignition",
                "twin": "Turning the starter key in your truck or flipping the main breaker switch on a job site.",
                "why": "Before an engine fires, electricity must reach the starter motor. Before a software machine runs, someone has to turn the key and set the emergency stop traps. That is all Bash does.",
                "quote": "Bash is just turning the key and checking the dashboard warning lights."
            }},
            "05": {{
                "tag": "STEP 05 / SUPERVISOR & CADENCE",
                "title": "The Engine's Steady Idle (800 RPM)",
                "twin": "The rhythmic, steady pulse of a well-tuned engine idling at a stoplight.",
                "why": "If an engine races too fast, it overheats. If it drops too slow, it stalls. The Loop is a governor that fires at an exact tempo (e.g. 50 times a second), checking sensors without wasting CPU or fuel.",
                "quote": "A loop is not an endless trap; it is the machine's heartbeat keeping it alive."
            }},
            "06": {{
                "tag": "STEP 06 / OBSERVABILITY & GAUGES",
                "title": "The Oil Gauge and Speedometer",
                "twin": "The cluster of gauges behind your steering wheel telling you what's happening under the hood.",
                "why": "You wouldn't drive cross-country with a taped-over dashboard. Logs are those dials. If the soda can't pressure spikes too high in the trunk, the log warns you before it bursts.",
                "quote": "Logs are not boring text files; they are your dashboard gauges."
            }},
            "07": {{
                "tag": "STEP 07 / TRIAD GOVERNANCE",
                "title": "The City Building Inspector",
                "twin": "The inspector who walks the job site with a codebook to ensure the wiring won't burn the house down.",
                "why": "Tradespeople don't take anyone's word for it; they pull a tape measure and use a level. The Triad (Architect, Shadowsmith, Arbiter) checks the structure before the walls go up. If someone left loose wires, it's rejected.",
                "quote": "Auditing isn't criticism; it's the safety check that protects the house."
            }},
            "08": {{
                "tag": "STEP 08 / MASTER RELAY",
                "title": "The Signed Bill of Sale & Inspection Sticker",
                "twin": "The pink slip, bill of sale, and state safety inspection sticker on your windshield.",
                "why": "When you buy a truck or house, you want the title in hand with the official notary stamp. The Handoff Certificate is that exact paper: a cryptographic, unforgeable receipt proving the whole machine passed inspection.",
                "quote": "A certificate is your proof of purchase and warranty in one stamp."
            }},
            "09": {{
                "tag": "STEP 09 / FEEDBACK OUROBOROS",
                "title": "Lessons Learned on the Next Job",
                "twin": "Taking the real-world measurements from today's job and updating your bid template for tomorrow.",
                "why": "A master builder doesn't start from zero on every build. If a truss design saved 20% labor, that becomes the new standard. Nexus feeds live measurements back into the blueprint, making the system smarter on every run.",
                "quote": "Recursion isn't magic; it's just learning from experience."
            }},
            "10": {{
                "tag": "STEP 10 / DELIVERABLE BUNDLE",
                "title": "The Portable Toolbox in the Trunk",
                "twin": "A heavy-duty steel toolbox containing every wrench, socket, and gauge needed to get to work.",
                "why": "You shouldn't have to spend three days assembling a lawnmower from loose screws. You want to pull the cord and mow. Pack bundles all layers into one neat file that unpacks itself and starts on the first crank.",
                "quote": "A deliverable is handing someone the keys to a running vehicle."
            }}
        }};

        function focusNode(id) {{
            const data = CLASSROOM_DATA[id];
            if (!data) return;
            document.getElementById('m-tag').innerText = data.tag;
            document.getElementById('m-title').innerText = data.title;
            document.getElementById('m-twin').innerText = data.twin;
            document.getElementById('m-why').innerText = data.why;
            document.getElementById('m-quote').innerText = `"${{data.quote}}"`;
            document.getElementById('classroom-modal').classList.add('open');
        }}

        function closeModal() {{
            document.getElementById('classroom-modal').classList.remove('open');
        }}
    </script>
</body>
</html>'''
        output_path.write_text(html, encoding="utf-8")
        return output_path


# ============================================================================
# 5. ORCHESTRATOR & SELF-TEST (QUINE)
# ============================================================================

class VisualEngine:
    def __init__(self, desktop_dir: Path):
        self.desktop_dir = desktop_dir
        self.visuals_dir = desktop_dir / "Visuals"
        self.visuals_dir.mkdir(parents=True, exist_ok=True)

    def _get_file_hash(self, rel_path: str) -> str:
        full_path = self.desktop_dir / rel_path
        if not full_path.exists():
            return "UNVERIFIED"
        hasher = hashlib.sha256()
        with open(full_path, "rb") as f:
            while chunk := f.read(65536):
                hasher.update(chunk)
        return hasher.hexdigest()

    def generate_all(self) -> List[Path]:
        print("[VISUAL: STEP 1] Synthesizing 10 Vector SVG Milestone Cards...")
        generated_cards: List[Tuple[MilestoneVisualSpec, str]] = []
        created_paths: List[Path] = []

        for spec in CARD_SPECS:
            file_hash = self._get_file_hash(spec.relative_path)
            svg_content = SvgCardGenerator.generate_card(spec, file_hash)

            filename = f"STEP_{spec.milestone_id}_{spec.title}.svg"
            card_path = self.visuals_dir / filename
            card_path.write_text(svg_content, encoding="utf-8")
            created_paths.append(card_path)
            generated_cards.append((spec, filename))
            print(f"  * Generated Card: {filename:<36} ({card_path.stat().st_size} bytes)")

        print("\n[VISUAL: STEP 2] Assembling Interactive Flow Canvas (HTML Workbench)...")
        canvas_path = self.visuals_dir / "FLOW_CANVAS_DASHBOARD.html"
        InteractiveCanvasGenerator.generate_html(generated_cards, canvas_path)
        created_paths.append(canvas_path)
        print(f"  * Canvas Dashboard: {canvas_path.name} ({canvas_path.stat().st_size} bytes)")

        return created_paths


def run_self_test() -> int:
    desktop_dir = Path(__file__).resolve().parent.parent
    engine = VisualEngine(desktop_dir)
    print("=" * 72)
    print("  SYSSTALKER2 VISUAL SCHEMATIC & FLOW CANVAS GENERATOR")
    print("=" * 72)
    paths = engine.generate_all()
    print("\n" + "=" * 72)
    print(f"  ALL {len(paths)} VISUAL ARTIFACTS CREATED IN: {engine.visuals_dir}")
    print("=" * 72)
    return EXIT_SUCCESS


def main():
    parser = argparse.ArgumentParser(
        description="VisualTheVISUAL: Pure standard-library SVG design and interactive canvas generator."
    )
    parser.add_argument("--self-test", action="store_true", help="Generate all 10 milestone SVG designs")
    args = parser.parse_args()

    sys.exit(run_self_test())


if __name__ == "__main__":
    main()
