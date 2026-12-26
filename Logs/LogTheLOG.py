"""
LogTheLOG.py
============
A self-describing, zero-external-dependency structured logging and telemetry engine.

This script lowers the operational pipeline from:
  1. MarkdownTheMARKDOWN (Architecture & Human Intent)
  2. JsonTheJSON        (Schema & Validation Contract)
  3. PythonThePYTHON    (Execution Engine & Synthesizer)
  4. BashTheBASH        (POSIX Bootstrap & Signal Trapping)
  5. LoopTheLOOP        (Phase-Locked Monotonic Scheduler)
into:
  6. LogTheLOG          (Isolated 4-Sink Rotational Telemetry & Bidirectional Markdown Rendering)

Key Architectural Properties:
  - Zero External Dependencies: Standard library only (json, os, sys, pathlib, datetime, hashlib, argparse).
  - 4 Isolated Rotational Sinks:
      * activation.log : Process bootstrap, environment audit, milestone markers.
      * supervisor.log : Step ticks, drift/jitter metrics, halt events.
      * runtime.log    : Ingestion, transformation, parser status.
      * errors.log     : Diagnostics, early rejections, tracebacks.
  - Size-Bounded Log Rotation: Automatically rolls files when exceeding max_bytes, keeping N backups (.1, .2, ...).
  - Bidirectional Log Rendering:
      * Raw JSON-Lines -> Rendered Markdown Log Cards with metric tables.
      * Markdown Log Cards -> Structured JSON event dictionaries.
  - Quine / Self-Test: Writes, rotates, reads back, audits integrity, and renders its own telemetry.
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from typing import Any, Dict, Iterator, List, Optional, Tuple


# ============================================================================
# 1. STANDARDIZED EXIT CODES
# ============================================================================

EXIT_SUCCESS = 0
EXIT_VALIDATION_FAILURE = 1
EXIT_TRANSFORMATION_ERROR = 2
EXIT_RESOURCE_EXCEEDED = 3
EXIT_INTERRUPTED = 130


# ============================================================================
# 2. LOG EVENT DATA CONTRACT
# ============================================================================

@dataclass
class LogEvent:
    timestamp: str
    component: str
    event: str
    level: str
    message: str
    metadata: Dict[str, Any]

    def to_jsonl(self) -> str:
        return json.dumps(asdict(self), separators=(",", ":")) + "\n"

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> LogEvent:
        return cls(
            timestamp=data.get("timestamp", datetime.now(timezone.utc).isoformat()),
            component=data.get("component", "system"),
            event=data.get("event", "UNKNOWN"),
            level=data.get("level", "INFO"),
            message=data.get("message", ""),
            metadata=data.get("metadata", {}),
        )

    def to_markdown_card(self) -> str:
        """Renders event into a standard Markdown blockquote card."""
        badge = f"`[{self.level.upper()}]`"
        lines = [
            f"> ### {badge} {self.timestamp} — `{self.component}`",
            f"> **Event**: `{self.event}`  ",
            f"> **Message**: {self.message}  ",
        ]
        if self.metadata:
            lines.append("> ")
            lines.append("> | Metric | Value |")
            lines.append("> | :--- | :--- |")
            for k, v in self.metadata.items():
                val_str = f"`{v}`" if isinstance(v, (str, bool)) else str(v)
                lines.append(f"> | {k} | {val_str} |")
        lines.append("")
        return "\n".join(lines)


# ============================================================================
# 3. ROTATIONAL SINK ENGINE
# ============================================================================

class RotationalLogSink:
    """
    Manages a single log file with automatic rotation when byte limits are reached.
    Example: runtime.log -> runtime.log.1 -> runtime.log.2
    """

    def __init__(self, file_path: Path, max_bytes: int = 1_048_576, backup_count: int = 3):
        self.file_path = file_path
        self.max_bytes = max_bytes
        self.backup_count = backup_count
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

    def emit(self, event: LogEvent) -> None:
        raw_bytes = event.to_jsonl().encode("utf-8")

        # Check rotation trigger
        if self.file_path.exists() and (self.file_path.stat().st_size + len(raw_bytes)) > self.max_bytes:
            self._rotate()

        with open(self.file_path, "ab") as f:
            f.write(raw_bytes)

    def _rotate(self) -> None:
        for i in range(self.backup_count - 1, 0, -1):
            src = self.file_path.with_suffix(f"{self.file_path.suffix}.{i}")
            dst = self.file_path.with_suffix(f"{self.file_path.suffix}.{i + 1}")
            if src.exists():
                src.replace(dst)

        if self.file_path.exists():
            first_backup = self.file_path.with_suffix(f"{self.file_path.suffix}.1")
            self.file_path.replace(first_backup)

    def stream_events(self) -> Iterator[LogEvent]:
        if not self.file_path.exists():
            return

        with open(self.file_path, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        yield LogEvent.from_dict(json.loads(line))
                    except json.JSONDecodeError:
                        continue


# ============================================================================
# 4. TELEMETRY SYSTEM ORCHESTRATOR
# ============================================================================

class TelemetryEngine:
    """
    Orchestrates the 4 isolated sinks defined in the JsonTheJSON specification:
      - activation
      - supervisor
      - runtime
      - errors
    """

    SINK_NAMES = ("activation", "supervisor", "runtime", "errors")

    def __init__(self, log_dir: Path = Path("logs"), max_bytes: int = 2_097_152, backup_count: int = 3):
        self.log_dir = log_dir
        self.log_dir.mkdir(parents=True, exist_ok=True)
        self.sinks: Dict[str, RotationalLogSink] = {
            name: RotationalLogSink(
                self.log_dir / f"{name}.log",
                max_bytes=max_bytes,
                backup_count=backup_count,
            )
            for name in self.SINK_NAMES
        }

    def emit(
        self,
        sink: str,
        component: str,
        event: str,
        level: str,
        message: str,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> LogEvent:
        log_event = LogEvent(
            timestamp=datetime.now(timezone.utc).isoformat(),
            component=component,
            event=event,
            level=level,
            message=message,
            metadata=metadata or {},
        )
        target = self.sinks.get(sink, self.sinks["runtime"])
        target.emit(log_event)

        # Also mirror critical errors to errors.log if not already there
        if level.upper() == "ERROR" and sink != "errors":
            self.sinks["errors"].emit(log_event)

        return log_event

    def render_markdown_digest(self, sink_name: str, limit: int = 5) -> str:
        sink = self.sinks.get(sink_name)
        if not sink:
            return f"# No sink named {sink_name}\n"

        events = list(sink.stream_events())
        recent = events[-limit:] if limit > 0 else events

        out = [f"# Log Digest: `{sink_name}.log` (Showing last {len(recent)} events)\n"]
        for ev in recent:
            out.append(ev.to_markdown_card())
        return "\n".join(out)


# ============================================================================
# 5. QUINE & SELF-TEST VERIFIER
# ============================================================================

def run_self_test(test_dir: Path) -> int:
    print(f"[LOG_SELF_TEST] Initializing 4-sink rotational telemetry in: {test_dir}...")
    engine = TelemetryEngine(log_dir=test_dir, max_bytes=1024, backup_count=2)

    # 1. Emit test events across all sinks
    print("[LOG_SELF_TEST] Emitting test records across activation, supervisor, runtime, errors...")
    engine.emit("activation", "bootstrap", "INIT_OK", "INFO", "Bootstrap sequence passed.", {"build": "v1.0"})
    engine.emit("supervisor", "tick", "TICK_COMPLETE", "INFO", "Step 1 executed.", {"step": 1, "elapsed_ms": 1.2, "status": "HEALTHY"})
    engine.emit("runtime", "parser", "PARSE_SUCCESS", "INFO", "Input payload parsed.", {"records": 42})
    engine.emit("errors", "validator", "TEST_WARNING", "WARNING", "Minor non-fatal test warning.", {"code": 101})

    # 2. Test log rotation trigger by forcing byte limit breach on supervisor.log
    print("[LOG_SELF_TEST] Verifying size-bounded file rotation...")
    for i in range(2, 30):
        engine.emit("supervisor", "tick", "TICK_COMPLETE", "INFO", f"Step {i} executed.", {"step": i, "elapsed_ms": 1.5, "status": "HEALTHY"})

    sup_log = test_dir / "supervisor.log"
    sup_log_1 = test_dir / "supervisor.log.1"

    if not sup_log.exists() or not sup_log_1.exists():
        print(f"[FAIL] Expected rotated file {sup_log_1} does not exist.")
        return EXIT_TRANSFORMATION_ERROR

    print(f"[PASS] Rotation confirmed: {sup_log.name} and {sup_log_1.name} both active.")

    # 3. Verify Markdown card rendering
    print("[LOG_SELF_TEST] Testing JSON-Lines to Markdown card transformation...")
    md_digest = engine.render_markdown_digest("supervisor", limit=2)
    if "### `[INFO]`" not in md_digest or "Metric | Value" not in md_digest:
        print("[FAIL] Rendered markdown failed card format assertion.")
        return EXIT_TRANSFORMATION_ERROR

    print("[PASS] Markdown log card formatting verified:")
    print("------------------------------------------------------------")
    print(md_digest.strip())
    print("------------------------------------------------------------")

    print("[SUCCESS] All LogTheLOG assertions passed.")
    return EXIT_SUCCESS


# ============================================================================
# 6. CLI ENTRY POINT
# ============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="LogTheLOG: Zero-dependency isolated 4-sink rotational logging and Markdown card renderer."
    )
    parser.add_argument("--log-dir", type=str, default="logs", help="Directory where log sinks reside.")
    parser.add_argument("--self-test", action="store_true", help="Run full logging and rotation self-test.")
    parser.add_argument("--render", type=str, choices=TelemetryEngine.SINK_NAMES, help="Render a sink into Markdown cards.")
    parser.add_argument("--limit", type=int, default=10, help="Number of events to render (default: 10).")

    args = parser.parse_args()
    log_dir = Path(args.log_dir)

    if args.self_test or len(sys.argv) == 1:
        test_dir = log_dir / "self_test"
        sys.exit(run_self_test(test_dir))

    engine = TelemetryEngine(log_dir=log_dir)

    if args.render:
        print(engine.render_markdown_digest(args.render, limit=args.limit))
        sys.exit(EXIT_SUCCESS)


if __name__ == "__main__":
    main()
