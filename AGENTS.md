# Repository instructions

This repository is a personal library of Agent Skills. Each skill lives in `skills/<skill-name>/` and follows the [Agent Skills specification](https://agentskills.io/specification). `README.md` is the human-facing overview.

## Adding or editing a skill

1. Create or edit `skills/<skill-name>/SKILL.md`. The directory name is the skill ID and must match the `name` field.
2. Keep one skill per directory. Put scripts in `scripts/`, on-demand references in `references/`, and templates or other assets in `assets/`.
3. For a third-party skill, record its upstream repository, path, license, collected revision, and local modifications in `SOURCES.md`. Keep provenance out of `SKILL.md`.
4. Validate the changed skill:

   ```sh
   python3 skills/skill-check/scripts/validate.py skills/<skill-name>
   ```

5. Fix every error. Review warnings and notes; they cover portability and description quality.
6. Re-run the validator until it exits 0.
7. Update `README.md` when the change affects setup, usage, or the repository structure.

After changing the validator itself, run it against `skills/`.

## Validation reference

See `skills/skill-check/SKILL.md` for the full rule list and fix guidance, or load the `skill-check` skill when it is registered. The validator enforces the Agent Skills frontmatter rules:

- `name` is required and matches the directory name.
- `description` is required and at most 1024 characters.
- `compatibility` is at most 500 characters.
- `metadata` maps string keys to string values.
- `allowed-tools` is a space-separated string.

Keep agent-specific frontmatter only when the skill is intentionally non-portable.

## Commits

Use a semantic commit format derived from [Conventional Commits](https://www.conventionalcommits.org/):

```text
<type>(<scope>): <emoji> <summary>

- <change>
- <change>
- <test or regression check>
- <decision or issue reference>
```

- `type`: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, or `revert`.
- `scope`: optional; use the affected skill or area, such as `skill-check`, `find-docs`, `readme`, or `sources`.
- `emoji`: the type icon from the table below, placed after the colon.
- `summary`: English, imperative mood, lowercase, no trailing period.
- Keep the header at most 72 characters.
- Body: use `-` bullets for implementation details, test or regression checks, and decisions or issue references. Omit a category only when it does not apply.
- `feat` adds a skill or user-facing capability. `docs` covers `README.md`, `AGENTS.md`, and `SOURCES.md` updates. `chore` covers repository setup and maintenance.
- Mark a breaking change with `!` after the type or scope, add the type icon, and add a `BREAKING CHANGE:` footer.

| Type | Icon | Use for |
| --- | --- | --- |
| `feat` | ✨ | New skill or user-facing capability |
| `fix` | 🐛 | Bug or incorrect behavior |
| `docs` | 📝 | Documentation |
| `style` | 🎨 | Formatting or style |
| `refactor` | ♻️ | Code restructuring |
| `perf` | ⚡ | Performance |
| `test` | ✅ | Tests |
| `build` | 📦 | Build system or dependencies |
| `ci` | 👷 | CI configuration |
| `chore` | 🔧 | Repository maintenance |
| `revert` | ⏪ | Revert a previous commit |

Use `🎉` for the initial commit.

Example:

```text
feat(skill-check): ✨ add duplicate id detection

- Check duplicate skill IDs across scanned directories.
- Add a regression case with two skills sharing one name.
- Report duplicates as warnings so existing skills remain valid.
```

## Icons

Commit headers use the type icons above. In documentation, icons and emoji are optional:

- Use icons for navigation or status, not decoration.
- Use one icon set consistently and give each icon a fixed meaning.
- Pair every icon with a text label; an icon never replaces the label.
- Store image icons under `assets/`, link them by relative path, and provide alt text.
- Keep icons out of `SKILL.md`, YAML frontmatter, commands, code, paths, and file names.

## Repository scope

`examples/` holds reusable AGENTS.md content for other repositories; keep this repository's agent instructions in the root `AGENTS.md`.

Do not commit generated caches, virtual environments, or `node_modules`.
