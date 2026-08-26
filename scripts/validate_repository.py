#!/usr/bin/env python3
"""Validate skill metadata, Python syntax, and bundled smoke tests."""

from __future__ import annotations

import ast
import re
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(path: Path) -> dict[str, str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        raise ValueError("missing opening YAML delimiter")
    try:
        end = lines.index("---", 1)
    except ValueError as error:
        raise ValueError("missing closing YAML delimiter") from error

    metadata: dict[str, str] = {}
    for line in lines[1:end]:
        if not line.strip():
            continue
        key, separator, value = line.partition(":")
        if not separator or not key.strip() or not value.strip():
            raise ValueError(f"invalid frontmatter line: {line}")
        metadata[key.strip()] = value.strip().strip('"')
    return metadata


def run(command: list[str], cwd: Path) -> tuple[bool, str]:
    result = subprocess.run(command, cwd=cwd, capture_output=True, text=True, check=False)
    output = "\n".join(part.strip() for part in (result.stdout, result.stderr) if part.strip())
    return result.returncode == 0, output


def validate_skill(skill: Path) -> list[str]:
    problems: list[str] = []
    skill_md = skill / "SKILL.md"
    if not skill_md.is_file():
        return [f"{skill.name}: missing SKILL.md"]

    try:
        metadata = parse_frontmatter(skill_md)
    except ValueError as error:
        return [f"{skill.name}/SKILL.md: {error}"]

    name = metadata.get("name", "")
    description = metadata.get("description", "")
    if name != skill.name:
        problems.append(f"{skill.name}: frontmatter name does not match directory")
    if not NAME_PATTERN.fullmatch(name):
        problems.append(f"{skill.name}: name must use lowercase hyphen-case")
    if not description or "TODO" in description:
        problems.append(f"{skill.name}: description is missing or unfinished")
    if set(metadata) != {"name", "description"}:
        problems.append(f"{skill.name}: frontmatter must contain only name and description")

    agent_yaml = skill / "agents" / "openai.yaml"
    if not agent_yaml.is_file():
        problems.append(f"{skill.name}: missing agents/openai.yaml")
    else:
        interface = agent_yaml.read_text(encoding="utf-8")
        for field in ("display_name:", "short_description:", "default_prompt:"):
            if field not in interface:
                problems.append(f"{skill.name}: agents/openai.yaml missing {field[:-1]}")
        if f"${skill.name}" not in interface:
            problems.append(f"{skill.name}: default_prompt must mention ${skill.name}")

    for script in (skill / "scripts").glob("*.py") if (skill / "scripts").is_dir() else ():
        try:
            ast.parse(script.read_text(encoding="utf-8"), filename=str(script))
        except SyntaxError as error:
            problems.append(f"{script.relative_to(ROOT)}: {error}")
    return problems


def smoke_test_project_memory() -> list[str]:
    script = SKILLS / "maintain-project-memory" / "scripts" / "project_memory.py"
    if not script.is_file():
        return []

    with tempfile.TemporaryDirectory(prefix="agent-workbench-") as temporary:
        repository = Path(temporary)
        checks = [
            (["git", "init", "-q"], "temporary Git initialization"),
            ([sys.executable, str(script), "init", "--repo", str(repository), "--dry-run"], "dry run"),
            ([sys.executable, str(script), "init", "--repo", str(repository)], "initialization"),
            ([sys.executable, str(script), "init", "--repo", str(repository)], "idempotent initialization"),
            ([sys.executable, str(script), "check", "--repo", str(repository)], "structure check"),
        ]
        for command, label in checks:
            succeeded, output = run(command, repository)
            if not succeeded:
                return [f"maintain-project-memory {label} failed:\n{output}"]

        agents = repository / "AGENTS.md"
        current_protocol = agents.read_text(encoding="utf-8")
        forbidden_automatic_rules = (
            "Treat context compaction",
            "At a material build",
            "Before the first code search",
        )
        if any(rule in current_protocol for rule in forbidden_automatic_rules):
            return ["maintain-project-memory initialized an automatic memory protocol"]
        legacy_protocol = """<!-- PROJECT_MEMORY_START -->
## Project memory protocol

- Treat context compaction, a new session, or continue/resume as a resume.
- Before the first code search, read all project memory and verify its claims.
- At a material build, merge, deployment, or blocker, update the snapshot.
<!-- PROJECT_MEMORY_END -->
"""
        agents.write_text(
            "Owner preface\n" + legacy_protocol + "Owner suffix\n",
            encoding="utf-8",
        )
        succeeded, output = run(
            [sys.executable, str(script), "init", "--repo", str(repository)],
            repository,
        )
        if not succeeded:
            return [f"maintain-project-memory protocol refresh failed:\n{output}"]

        refreshed = agents.read_text(encoding="utf-8")
        if (
            not refreshed.startswith("Owner preface\n")
            or not refreshed.endswith("Owner suffix\n")
            or "Project memory is opt-in" not in refreshed
            or any(rule in refreshed for rule in forbidden_automatic_rules)
        ):
            return ["maintain-project-memory did not safely migrate the legacy protocol"]

        succeeded, output = run(
            [sys.executable, str(script), "check", "--repo", str(repository)],
            repository,
        )
        if not succeeded:
            return [f"maintain-project-memory refreshed protocol check failed:\n{output}"]

        agents.write_text(
            refreshed.replace(
                "Project memory is opt-in",
                "This owner wording remains opt-in",
                1,
            ),
            encoding="utf-8",
        )
        succeeded, output = run(
            [sys.executable, str(script), "check", "--repo", str(repository)],
            repository,
        )
        if not succeeded:
            return [f"maintain-project-memory structure check depends on protocol wording:\n{output}"]

        legacy_defaults = (
            "memory/PROJECT.md",
            "memory/OPERATIONS.md",
            "progress/ROADMAP.md",
            "progress/tasks/TASK-template.md",
            "progress/milestones/MILESTONE-template.md",
        )
        generated_legacy = [relative for relative in legacy_defaults if (repository / relative).exists()]
        if generated_legacy:
            return [f"maintain-project-memory generated non-minimal defaults: {', '.join(generated_legacy)}"]

        current = repository / "progress" / "CURRENT.md"
        current.write_text("# Current Progress\n\nA concise snapshot with a project-defined layout.\n", encoding="utf-8")
        succeeded, output = run(
            [sys.executable, str(script), "check", "--repo", str(repository)],
            repository,
        )
        if not succeeded:
            return [f"maintain-project-memory structure check depends on document wording:\n{output}"]
    return []


def main() -> int:
    if not SKILLS.is_dir():
        print("ERROR: skills directory is missing")
        return 1

    skill_directories = sorted(path for path in SKILLS.iterdir() if path.is_dir())
    if not skill_directories:
        print("ERROR: no skills found")
        return 1

    problems: list[str] = []
    for skill in skill_directories:
        problems.extend(validate_skill(skill))
    problems.extend(smoke_test_project_memory())

    if problems:
        print("Validation failed:")
        for problem in problems:
            print(f"- {problem}")
        return 1

    print(f"Validation passed for {len(skill_directories)} skill(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
