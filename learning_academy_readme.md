# Learning Academy

A consolidated, zero-dependency reference curriculum and deterministic pipeline kit anchored at `B:\Active_Workspace\Learning_Academy\`. Built to teach how human intent, schemas, execution engines, supervisors, telemetry, and governance fit together—without requiring heavy frameworks, paid cloud services, or sprawling setups.

## Why It Exists (The Soda-Can Analogy)

A blank aluminum cylinder is just an unverified payload: you can hold it, but you don't know what is inside, whether it is safe, or where it belongs. A modern beverage can carries its provenance right on the skin:

- **Blank cylinder** → Raw payload with no contract or context.
- **Ingredients & nutrition panel** → Schema, format rules, and dependency boundaries (such as stdlib-only contracts).
- **Bottler / plant stamp** → Authoring origin and build lineage.
- **Lot code, best-by date & deposit/recycling marks** → Version history, lifecycle state, routing, and safe disposal/quarantine rules.

In Learning Academy, **Markdown** is that label: it explains *what* an artifact is and *why* it exists before any parser or runtime ever touches the bytes.

## Repository Layout

Consolidated from earlier desktop lanes into `B:\Active_Workspace\Learning_Academy\`:

| Directory | Role |
| :--- | :--- |
| `Markdown/` | Intent, architecture notes, and provenance guides (`MarkdownTheMARKDOWN.md`) |
| `JSONs/` | Pipeline contracts and JSON Schemas (`JsonTheJSON.json`, `JsonTheJSON.schema.json`) |
| `Python/` | Zero-dependency Python engines and helpers (`PythonThePYTHON.py`, `synthesized_pipeline.py`) |
| `Bash/` | Shell bootstrap, traps, and orchestration (`BashTheBASH.sh`) |
| `Loops/` | Phase-locked monotonic tick scheduling (`LoopTheLOOP.py`) |
| `Logs/` | 4-sink telemetry engine (`LogTheLOG.py`) and archived session histories |
| `Audits/` | Governance checks, AST scanning, and TCIP artifacts (`AuditTheAUDIT.py`, `tcip/`) |
| `Handoffs/` | Master relay and certification manifests (`HandoffTheHANDOFF.py`, certificates) |
| `Nexus/` | Recursive reconciliation loop (`NexusTheNEXUS.py`) |
| `Packs/` | Self-extracting bundling and verification tooling (`PackThePACK.py`) |
| `Visuals/` | Diagrams, dashboards, and `STEP_01`–`STEP_10` SVG assets |
| `Cards/` | Bite-sized teaching/reference cards |
| `assets/` | Shared static media and supporting files |
| `certificates/` | Sanction and verification records |
| `extras/` | Secondary notes and experiments |

## Technical Standards

- **Python:** Standard library only (no third-party runtime requirements; quarantine non-stdlib strays).
- **Shell:** Strict PowerShell 7.7.1+ for Windows workspace operations; strict POSIX/Bash modes where applicable.
- **Systems / C:** C11-aligned discipline for low-level reference modules.
- **Fail-Fast Provenance:** Explicit exit codes (`0`, `1`, `2`, `3`, `130`), SHA-256 digests, and isolated quarantine lanes for suspect or drifted files.

## Teaching in Micro-Slices

You do not need a full course launch to get value out of the repository:

1. **One-Concept Lesson (10 minutes):** Pair a single card in `Cards/` with its matching contract in `JSONs/` and one sample record from `Logs/`.
2. **Audit-First Demo:** Show learners how AST/manifest checks catch third-party drift or stale path assumptions before execution.
3. **Static Sharing:** Keep lessons self-contained using Markdown, SVG/HTML visuals, and stdlib scripts.

## Preparing for GitHub

If you publish this workspace as a GitHub repository:

- **Sanitize machine paths:** Replace hardcoded `C:\Users\...\Desktop` assumptions and local `B:\` drive assumptions with relative paths or environment/CLI overrides.
- **Keep `Quarantine/` out of Git:** Never commit triaged binaries, stray shortcuts, or scratch caches; keep historical logs only if intentionally redacted and scoped.
- **Reconcile schema drift:** Align `meta` fields between `JsonTheJSON.json` and `JsonTheJSON.schema.json` so CI validation passes cleanly.
- **Add a root `.gitignore`:** Exclude `__pycache__/`, `*.pyc`, local scratch folders, and temporary extraction directories.
- **Pin a release/snapshot tag:** Record SHA-256 digests for the initial curriculum baseline so future edits remain traceable.