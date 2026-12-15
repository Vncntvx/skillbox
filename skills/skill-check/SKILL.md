---
name: skill-check
description: Validate a skill directory or SKILL.md against the Agent Skills specification. Use when adding, reviewing, or fixing a skill, checking frontmatter, naming, directory layout, or portability across agents.
---

# Skill Check

## When to use

Run this skill before adding a skill to the repository, after editing an existing `SKILL.md`, or when the user asks whether a skill follows the Agent Skills specification.

## Workflow

1. Locate the skill directory or `SKILL.md` to check. When the user names a new skill, look under `skills/`.
2. Run the validator from the repository root:

   ```sh
   python3 skills/skill-check/scripts/validate.py <path>
   ```

   Pass a single skill directory, a `SKILL.md` file, or a parent directory such as `skills/`. Add `--strict` to fail on warnings, or `--json` for machine-readable output.
3. Fix every `ERROR`. Review `WARN` items for portability or quality problems. `NOTE` items are suggestions.
4. Re-run until the validator exits 0.
5. Report the checked path, remaining warnings, and body-level issues that need your judgment.

## Checks

The validator covers the Agent Skills format:

- `SKILL.md` exists at the skill root and starts with YAML frontmatter.
- `name` is 1–64 characters of lowercase letters, digits, and single hyphens; it matches the directory name.
- `description` is non-empty and at most 1024 characters.
- `compatibility`, `license`, `metadata`, and `allowed-tools` use the types and limits from the specification.
- Unknown top-level fields are reported as portability notes.
- Duplicate skill IDs across the scanned directories are reported as warnings.

The script checks format. Review the body for instruction quality and description fit yourself.

## Fixing common findings

- Rename the directory and the `name` field together.
- Rewrite the description to state what the skill does and when to use it, including trigger keywords.
- Quote metadata values that YAML would parse as numbers or booleans.
- Replace an `allowed-tools` list with a space-separated string.
- Move long reference material into `references/` and link it from `SKILL.md`.
- Remove agent-specific fields when the skill should work across agents.

## Supporting files

- `scripts/validate.py` — Python 3 validator with no required third-party packages.
