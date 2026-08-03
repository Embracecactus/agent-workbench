# Repository instructions

This repository contains reusable AI-agent skills, prompts, and workflow assets rather than project-specific memory.

- Read the complete `SKILL.md` before modifying a skill.
- Keep each skill self-contained under `skills/<skill-name>/`.
- Use lowercase hyphenated skill names and keep triggering conditions in frontmatter descriptions.
- Prefer concise instructions and progressively loaded assets over large monolithic prompts.
- Preserve user-authored files and never add credentials, tokens, private keys, personal data, or production records.
- Run `python3 scripts/validate_repository.py` before committing changes.
- Do not commit generated project memory from unrelated repositories into this repository.
