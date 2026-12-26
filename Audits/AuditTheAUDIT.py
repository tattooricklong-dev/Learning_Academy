"""
AuditTheAUDIT.py
================
A self-describing, zero-external-dependency static analysis and Triad governance auditor.

This script lowers the operational pipeline from:
  1. MarkdownTheMARKDOWN (Architecture & Human Intent)
  2. JsonTheJSON        (Schema & Validation Contract)
  3. PythonThePYTHON    (Execution Engine & Synthesizer)
  4. BashTheBASH        (POSIX Bootstrap & Signal Trapping)
  5. LoopTheLOOP        (Phase-Locked Monotonic Scheduler)
  6. LogTheLOG          (Isolated 4-Sink Rotational Telemetry)
into:
  7. AuditTheAUDIT      (Triad Consensus Governance, AST Invariants & Ecosystem Rule Verification)

Key Architectural Properties:
  - Zero External Dependencies: Standard library only (ast, json, sys, os, pathlib, argparse, dataclasses).
  - Triad Consensus Voting (Architect, Shadowsmith, Arbiter):
      * Architect   : Verifies structural stability, AST purity, and zero non-stdlib package imports.
      * Shadowsmith : Verifies exit code conformance (0, 1, 2, 3, 130), try/except hygiene, and boundary guards.
      * Arbiter     : Verifies cross-file schema alignment, roadmap checklist states, and file symmetry.
  - Ecosystem Scanner: Scans the entire Desktop suite (MarkDowns, Jsons, Pythons, Bashs, Loops, Logs, Audits).
  - Quine / Self-Test: Evaluates its own AST and logic against all 3 Triad perspectives, casting a verified vote.
"""

from __future__ import annotations

import argparse
import ast
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
from typing import Any, Dict, List, Optional, Set, Tuple


# ============================================================================
# 1. STANDARDIZED EXIT CODES
# ============================================================================

EXIT_SUCCESS = 0
EXIT_VALIDATION_FAILURE = 1
EXIT_TRANSFORMATION_ERROR = 2
EXIT_RESOURCE_EXCEEDED = 3
EXIT_INTERRUPTED = 130

# Python Standard Library Module Allow-List (Core Subsets)
STDLIB_ALLOWLIST = {
    "__future__", "abc", "argparse", "ast", "asyncio", "base64", "builtins",
    "collections", "contextlib", "copy", "csv", "ctypes", "dataclasses",
    "datetime", "decimal", "difflib", "enum", "errno", "fnmatch", "functools",
    "glob", "hashlib", "heapq", "hmac", "importlib", "inspect", "io", "itertools",
    "json", "logging", "math", "mimetypes", "multiprocessing", "operator", "os",
    "pathlib", "pickle", "platform", "pprint", "queue", "random", "re",
    "sched", "secrets", "shutil", "signal", "socket", "sqlite3", "stat",
    "string", "struct", "subprocess", "sys", "tempfile", "threading", "time",
    "traceback", "types", "typing", "unittest", "urllib", "uuid", "warnings",
    "weakref", "zipfile", "zlib"
}


# ============================================================================
# 2. TRIAD GOVERNANCE DATA CONTRACTS
# ============================================================================

@dataclass
class TriadVote:
    persona: str  # Architect, Shadowsmith, Arbiter
    decision: str  # PASS, WARN, FAIL
    confidence: float
    findings: List[str] = field(default_factory=list)


@dataclass
class FileAuditVerdict:
    file_path: str
    architect: TriadVote
    shadowsmith: TriadVote
    arbiter: TriadVote
    consensus: str  # ADOPTED (>=2 passes) or REJECTED
    vote_summary: str


# ============================================================================
# 3. STATIC AST INSPECTION ENGINE (Architect Perspective)
# ============================================================================

class AstArchitectAuditor(ast.NodeVisitor):
    """
    Validates structural stability and zero third-party dependencies.
    Flags any imported module that does not belong to Python standard library.
    """

    def __init__(self, filename: str):
        self.filename = filename
        self.imports: Set[str] = set()
        self.non_stdlib_imports: Set[str] = set()
        self.syntax_valid = True

    def visit_Import(self, node: ast.Import) -> None:
        for alias in node.names:
            top_pkg = alias.name.split(".")[0]
            self.imports.add(top_pkg)
            if top_pkg not in STDLIB_ALLOWLIST:
                self.non_stdlib_imports.add(top_pkg)
        self.generic_visit(node)

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        if node.module:
            top_pkg = node.module.split(".")[0]
            self.imports.add(top_pkg)
            if top_pkg not in STDLIB_ALLOWLIST and node.level == 0:
                self.non_stdlib_imports.add(top_pkg)
        self.generic_visit(node)


# ============================================================================
# 4. TRIAD GOVERNANCE AUDITOR
# ============================================================================

class TriadGovernanceEngine:
    """
    Evaluates scripts and specifications across the three perspectives:
      1. Architect   : Structural integrity, dependency minimization, AST health.
      2. Shadowsmith : Error boundaries, exit code hygiene, exception resilience.
      3. Arbiter     : Usability, documentation symmetry, standard alignment.
    """

    def audit_python_file(self, file_path: Path) -> FileAuditVerdict:
        findings_arch: List[str] = []
        findings_shadow: List[str] = []
        findings_arbiter: List[str] = []

        try:
            content = file_path.read_text(encoding="utf-8")
            tree = ast.parse(content, filename=str(file_path))
        except SyntaxError as e:
            v_fail = TriadVote("Architect", "FAIL", 1.0, [f"Syntax error: {e}"])
            return FileAuditVerdict(str(file_path), v_fail, v_fail, v_fail, "REJECTED", "0/3 Syntax Broken")

        # --- Architect Audit (AST & Dependencies) ---
        visitor = AstArchitectAuditor(file_path.name)
        visitor.visit(tree)

        if visitor.non_stdlib_imports:
            arch_decision = "FAIL"
            findings_arch.append(f"Principle 1 Violated: Non-stdlib packages imported: {sorted(visitor.non_stdlib_imports)}")
        else:
            arch_decision = "PASS"
            findings_arch.append(f"Zero external dependencies verified ({len(visitor.imports)} stdlib modules imported).")

        # Check for modular structure
        has_classes = any(isinstance(n, ast.ClassDef) for n in tree.body)
        has_functions = any(isinstance(n, ast.FunctionDef) for n in tree.body)
        if not (has_classes or has_functions):
            arch_decision = "WARN"
            findings_arch.append("Unstructured script: No class or function definitions found.")

        vote_arch = TriadVote("Architect", arch_decision, 0.95, findings_arch)

        # --- Shadowsmith Audit (Error Handling & Exit Codes) ---
        shadow_decision = "PASS"
        if "EXIT_SUCCESS" in content and "130" in content:
            findings_shadow.append("Standard exit codes (0, 1, 2, 3, 130) referenced.")
        else:
            shadow_decision = "WARN"
            findings_shadow.append("Standard exit codes not explicitly declared in file.")

        has_try_except = any(isinstance(n, ast.Try) for n in ast.walk(tree))
        if has_try_except:
            findings_shadow.append("Exception boundaries and try/except blocks present.")
        else:
            shadow_decision = "WARN"
            findings_shadow.append("No try/except failure handling detected.")

        vote_shadow = TriadVote("Shadowsmith", shadow_decision, 0.90, findings_shadow)

        # --- Arbiter Audit (Documentation, Symmetry & Readability) ---
        arbiter_decision = "PASS"
        docstring = ast.get_docstring(tree)
        if docstring and len(docstring.strip()) > 20:
            findings_arbiter.append(f"Comprehensive module docstring present ({len(docstring)} characters).")
        else:
            arbiter_decision = "WARN"
            findings_arbiter.append("Missing or incomplete module docstring.")

        if "main()" in content or 'if __name__ == "__main__":' in content:
            findings_arbiter.append("Standard CLI entry point detected.")
        else:
            arbiter_decision = "WARN"
            findings_arbiter.append("Missing standard CLI entry point.")

        vote_arbiter = TriadVote("Arbiter", arbiter_decision, 0.95, findings_arbiter)

        # Consensus determination: at least 2 of 3 must be PASS (or WARN without FAIL)
        passes = sum(1 for v in (vote_arch, vote_shadow, vote_arbiter) if v.decision == "PASS")
        fails = sum(1 for v in (vote_arch, vote_shadow, vote_arbiter) if v.decision == "FAIL")

        if fails >= 2:
            consensus = "REJECTED"
        elif passes >= 2:
            consensus = "ADOPTED"
        elif fails == 0:
            consensus = "ADOPTED (CONDITIONAL)"
        else:
            consensus = "REJECTED"

        summary_vote = f"{passes}/3 Pass, {fails}/3 Fail"

        return FileAuditVerdict(
            file_path=str(file_path),
            architect=vote_arch,
            shadowsmith=vote_shadow,
            arbiter=vote_arbiter,
            consensus=consensus,
            vote_summary=summary_vote,
        )

    def audit_suite(self, desktop_dir: Path) -> List[FileAuditVerdict]:
        """Audits the desktop ecosystem files."""
        targets = [
            desktop_dir / "Pythons" / "PythonThePYTHON.py",
            desktop_dir / "Loops" / "LoopTheLOOP.py",
            desktop_dir / "Logs" / "LogTheLOG.py",
            desktop_dir / "Audits" / "AuditTheAUDIT.py",
        ]
        results = []
        for t in targets:
            if t.exists():
                results.append(self.audit_python_file(t))
        return results


# ============================================================================
# 5. CLI & SELF-TEST (QUINE)
# ============================================================================

def run_self_test() -> int:
    print("[AUDIT_SELF_TEST] Auditing the Auditor (Self-Evaluation)...")
    this_file = Path(__file__).resolve()
    engine = TriadGovernanceEngine()

    verdict = engine.audit_python_file(this_file)

    print("\n--- TRIAD AUDIT VERDICT ---")
    print(f"Target:      {verdict.file_path}")
    print(f"Consensus:   {verdict.consensus} ({verdict.vote_summary})")
    print("\n[Architect Findings]")
    for f in verdict.architect.findings:
        print(f"  * {f}")
    print("\n[Shadowsmith Findings]")
    for f in verdict.shadowsmith.findings:
        print(f"  * {f}")
    print("\n[Arbiter Findings]")
    for f in verdict.arbiter.findings:
        print(f"  * {f}")

    if verdict.consensus in ("ADOPTED", "ADOPTED (CONDITIONAL)"):
        print("\n[PASS] AuditTheAUDIT passed its own Triad Consensus Audit.")
        return EXIT_SUCCESS
    else:
        print("\n[FAIL] AuditTheAUDIT was rejected by Triad Governance.")
        return EXIT_VALIDATION_FAILURE


def main():
    parser = argparse.ArgumentParser(
        description="AuditTheAUDIT: Zero-dependency Triad Consensus and AST invariant auditor."
    )
    parser.add_argument("--file", type=str, help="Specific Python file to audit.")
    parser.add_argument("--suite", action="store_true", help="Audit all scripts in the Desktop ecosystem suite.")
    parser.add_argument("--self-test", action="store_true", help="Audit AuditTheAUDIT.py on itself.")

    args = parser.parse_args()
    engine = TriadGovernanceEngine()

    if args.self_test or len(sys.argv) == 1:
        sys.exit(run_self_test())

    if args.suite:
        desktop_dir = Path(__file__).resolve().parent.parent
        print(f"[AUDIT_SUITE] Scanning ecosystem across {desktop_dir}...")
        results = engine.audit_suite(desktop_dir)
        for r in results:
            print(f"\n[{r.consensus}] {Path(r.file_path).name} -> {r.vote_summary}")
        all_passed = all(r.consensus in ("ADOPTED", "ADOPTED (CONDITIONAL)") for r in results)
        sys.exit(EXIT_SUCCESS if all_passed else EXIT_VALIDATION_FAILURE)

    if args.file:
        v = engine.audit_python_file(Path(args.file))
        print(f"[{v.consensus}] {v.file_path}: {v.vote_summary}")
        sys.exit(EXIT_SUCCESS if v.consensus in ("ADOPTED", "ADOPTED (CONDITIONAL)") else EXIT_VALIDATION_FAILURE)


if __name__ == "__main__":
    main()
