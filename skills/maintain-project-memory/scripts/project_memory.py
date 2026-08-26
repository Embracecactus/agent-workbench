#!/usr/bin/env python3
"""Initialize and validate an optional repository-native memory scaffold."""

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
## Optional project memory

- Project memory is opt-in. Do not read or update it, or checkpoint task events, unless the owner invokes `$maintain-project-memory`; follow separately stated repository instructions.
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
        print("Project memory initialization complete.")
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
