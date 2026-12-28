# Ruff

Look for `[tool.ruff]` in `pyproject.toml`, `ruff.toml`, `.ruff.toml`, or a Ruff
command in project checks. Use the project entry point when it pins Ruff. For
standalone work, use an installed `ruff` or an isolated `uvx ruff`.

## Lint and import sorting

```bash
ruff check --no-fix path/to/file.py
ruff check --diff path/to/file.py
ruff check --fix --no-unsafe-fixes path/to/file.py
ruff check --select I --diff path/to/file.py
ruff check --select I --fix --no-unsafe-fixes path/to/file.py
ruff rule I001
```

`--no-fix` keeps diagnostic checks read-only even when configuration enables
fixes. `--diff` previews available edits and implies fix-only mode. Rerun
`ruff check --no-fix` to find remaining violations. Use `--select` for a targeted
rule or group, such as `I` for import sorting. Use `--show-settings` with a file
to troubleshoot rule selection and configuration.

Preview unsafe fixes with `ruff check --unsafe-fixes --diff` on the target
paths. Read `ruff rule CODE`, review the behavior change, and apply only fixes
within the requested scope. Some diagnostics require manual edits.

## Formatting

```bash
ruff format --check path/to/file.py
ruff format --diff path/to/file.py
ruff format path/to/file.py
```

For a targeted code edit, a file-wide formatting diff is a reason to keep edits
within the requested scope. The formatter leaves import sorting to the linter.
When lint fixes and formatting are both requested, use the project order or
apply lint fixes first.

When the project uses `uv format`, pass a target after `--`, for example
`uv format --check -- path/to/file.py`. The wrapper selects its own Ruff version
by default. When the project pins Ruff as a dependency, use its entry point, such as
`uv run --locked ruff format`, to match that version.

## Configuration and migration

In `pyproject.toml`, use `[tool.ruff.lint]` for rules and
`[tool.ruff.lint.isort]` for import settings. A standalone Ruff config uses
`[lint]` and `[lint.isort]`. Use `extend-select` to add rules while retaining
the current selection.

```toml
[tool.ruff.lint]
extend-select = ["I", "UP"]

[tool.ruff.lint.isort]
known-first-party = ["myproject"]
```

| Migrating from | Ruff entry point |
| --- | --- |
| Black | `ruff format`, with `--check` or `--diff` for verification |
| Flake8 | `ruff check`, with shared rule families mapped into the configuration |
| isort | `ruff check --select I`, with `--fix` to apply import changes |

Compare rule coverage, exclusions, import grouping, and formatting diffs with
the previous setup before switching CI or hooks.

See the [Ruff documentation](https://docs.astral.sh/ruff/).
