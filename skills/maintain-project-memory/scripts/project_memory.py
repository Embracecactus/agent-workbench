#!/usr/bin/env python3
"""Initialize and validate a repository-native project memory scaffold."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parent.parent
SCAFFOLD_ROOT = SKILL_ROOT / "assets" / "scaffold"
REQUIRED_FILES = (
    "memory/INDEX.md",
    "memory/ARCHITECTURE.md",
    "memory/RULES.md",
    "memory/decisions/ADR-000-template.md",
    "progress/CURRENT.md",
    "progress/verification/VERIFICATION-template.md",
)
PROTOCOL_START = "<!-- PROJECT_MEMORY_START -->"
PROTOCOL_END = "<!-- PROJECT_MEMORY_END -->"
PROTOCOL = """<!-- PROJECT_MEMORY_START -->
## Project memory protocol

- Treat context compaction, a new session, an explicit continue/resume request, or conflicting visible state as a resume.
- Before the first code search, edit, build, deployment, or hardware action after resume: read repository instructions; inspect the active Git root, branch, HEAD, and dirty state; read `memory/INDEX.md`; read `progress/CURRENT.md`; then read only the active records linked there.
- Send the user a concise resume checksum with the objective, branch/HEAD, material work already complete, exact next action or blocker, and currently forbidden actions. If it conflicts with the latest request or repository/runtime evidence, reconcile it before acting.
- Do not browse milestones, old branches, sibling projects, archived verification, or unrelated trust domains to fill a context gap unless `CURRENT.md` links them for the active task or the user explicitly requests them.
- Verify important memory claims against Git, code, tests, configuration, or deployed state before acting on them.
- Keep each fact in one canonical location: durable rules and architecture in `memory/`, the current snapshot in `progress/CURRENT.md`, and phase-level evidence in `progress/verification/`.
- Keep `memory/INDEX.md` link-only and `progress/CURRENT.md` near 100 lines or fewer; link instead of copying status across documents.
- Treat the primary/coordinating agent as the single writer for `progress/CURRENT.md` unless ownership is explicitly delegated.
- At a material build, hardware result, merge, deployment, rollback, or newly confirmed blocker, replace the current snapshot in the same work turn before starting a different phase.
- Checkpoint only accepted durable decisions, meaningful phase or handoff points, materially changed verification conclusions, and major risks or blockers. Never append a chronological log to `CURRENT.md` or leave completed work stated as its next action.
- Do not checkpoint routine edits, builds, small tests, retries, or unchanged verification. Project memory must not create extra SOPs, campaigns, or test requirements.
- Use the project-memory checker only as a standalone structure check; never make product build or test success depend on documentation wording.
- Never store secrets, credentials, tokens, private keys, personal data, or raw production records in project memory.
- Do not commit, push, deploy, delete, or overwrite user work merely because the memory protocol exists; normal authorization rules still apply.
<!-- PROJECT_MEMORY_END -->
"""


def repository_root(raw: str) -> Path:
    candidate = Path(raw).expanduser().resolve()
    if not candidate.exists() or not candidate.is_dir():
        raise ValueError(f"Repository directory does not exist: {candidate}")
    result = subprocess.run(
        ["git", "-C", str(candidate), "rev-parse", "--show-toplevel"],
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise ValueError(f"Not inside a Git repository: {candidate}")
    return Path(result.stdout.strip()).resolve()


def scaffold_files() -> list[Path]:
    return sorted(path for path in SCAFFOLD_ROOT.rglob("*") if path.is_file())


def planned_actions(root: Path) -> list[tuple[str, Path, Path | None]]:
    actions: list[tuple[str, Path, Path | None]] = []
    for source in scaffold_files():
        relative = source.relative_to(SCAFFOLD_ROOT)
        target = root / relative
        actions.append(("skip" if target.exists() else "create", target, source))

    agents = root / "AGENTS.md"
    if not agents.exists():
        actions.append(("create-protocol", agents, None))
    else:
        content = agents.read_text(encoding="utf-8")
        start_count = content.count(PROTOCOL_START)
        end_count = content.count(PROTOCOL_END)
        if start_count != end_count or start_count > 1:
            actions.append(("invalid-protocol", agents, None))
        elif start_count == 1:
            start = content.index(PROTOCOL_START)
            end = content.index(PROTOCOL_END, start) + len(PROTOCOL_END)
            expected = PROTOCOL.rstrip("\n")
            action = "skip-protocol" if content[start:end] == expected else "update-protocol"
            actions.append((action, agents, None))
        else:
            actions.append(("append-protocol", agents, None))
    return actions


def initialize(root: Path, dry_run: bool) -> int:
    actions = planned_actions(root)
    if any(action == "invalid-protocol" for action, _, _ in actions):
        print("ERROR: AGENTS.md contains only one project-memory marker; refusing to edit.")
        return 2

    for action, target, source in actions:
        print(f"{action.upper():15} {target.relative_to(root)}")
        if dry_run or action.startswith("skip"):
            continue
        if action == "create":
            target.parent.mkdir(parents=True, exist_ok=True)
            assert source is not None
            shutil.copyfile(source, target)
        elif action == "create-protocol":
            target.write_text(PROTOCOL, encoding="utf-8")
        elif action == "append-protocol":
            existing = target.read_text(encoding="utf-8")
            separator = "" if not existing else ("\n" if existing.endswith("\n") else "\n\n")
            target.write_text(existing + separator + PROTOCOL, encoding="utf-8")
        elif action == "update-protocol":
            existing = target.read_text(encoding="utf-8")
            start = existing.index(PROTOCOL_START)
            end = existing.index(PROTOCOL_END, start) + len(PROTOCOL_END)
            updated = existing[:start] + PROTOCOL.rstrip("\n") + existing[end:]
            target.write_text(updated, encoding="utf-8")

    if dry_run:
        print("Dry run only; no files changed.")
    else:
        print("Initialization complete. Replace template prompts with verified facts.")
    return 0


def check(root: Path) -> int:
    problems: list[str] = []
    for relative in REQUIRED_FILES:
        path = root / relative
        if not path.is_file():
            problems.append(f"missing: {relative}")
        elif not path.read_text(encoding="utf-8").strip():
            problems.append(f"empty: {relative}")

    agents = root / "AGENTS.md"
    if not agents.is_file():
        problems.append("missing: AGENTS.md")
    else:
        content = agents.read_text(encoding="utf-8")
        if content.count(PROTOCOL_START) != 1 or content.count(PROTOCOL_END) != 1:
            problems.append("AGENTS.md must contain exactly one complete project-memory protocol block")
        else:
            start = content.index(PROTOCOL_START)
            end = content.index(PROTOCOL_END, start) + len(PROTOCOL_END)
            if content[start:end] != PROTOCOL.rstrip("\n"):
                problems.append("AGENTS.md project-memory protocol block is outdated")

    if problems:
        print("Project memory check failed:")
        for problem in problems:
            print(f"- {problem}")
        return 1

    print("Project memory structure check passed.")
    return 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    for command in ("init", "check"):
        subparser = subparsers.add_parser(command)
        subparser.add_argument("--repo", default=".", help="Path inside the target Git repository")
        if command == "init":
            subparser.add_argument("--dry-run", action="store_true", help="Print changes without writing files")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        root = repository_root(args.repo)
    except ValueError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    if args.command == "init":
        return initialize(root, args.dry_run)
    return check(root)


if __name__ == "__main__":
    raise SystemExit(main())
