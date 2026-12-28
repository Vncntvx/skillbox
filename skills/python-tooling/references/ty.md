# ty

Look for `[tool.ty]` in `pyproject.toml`, a `ty.toml`, or a ty command in project
checks. Start with the reported rule and source location.

## Run in the target environment

Use the project entry point so ty resolves imports against the environment that
contains the target's dependencies. In a uv project with ty declared, use
`uv run --locked ty check path/to/file.py` when the lockfile must stay fixed.
An installed or isolated ty can use an explicit target environment, for
example `ty check --python .venv` or `uvx ty check --python .venv`.

```bash
ty check
ty check path/to/file.py
ty check src/
ty explain rule unresolved-reference
```

If the project uses `uv check`, follow its uv version and configured scope.
The wrapper runs ty in the uv-managed environment and can sync it. To select an
individual project file, pass it to `ty check` in the project environment.
Use `uv check --script script.py` for a standalone script with PEP 723 metadata
when the installed uv supports it.

## Diagnose and configure

For unresolved imports, check the interpreter, installed dependencies, and
project layout. Check the target Python version and platform when the diagnostic
depends on typing features or platform-specific imports.

```bash
ty check --python-version 3.12 --python-platform linux
ty check --error possibly-unresolved-reference
ty check --warn division-by-zero
ty check --ignore unresolved-reference
```

Use CLI rule overrides for one-off checks and the project configuration for
lasting settings. In a standalone `ty.toml`, omit the `tool.ty.` prefix.

```toml
[tool.ty.environment]
python-version = "3.12"

[tool.ty.rules]
possibly-unresolved-reference = "error"
division-by-zero = "warn"

[tool.ty.src]
include = ["src", "tests"]
exclude = ["**/migrations/**"]

[tool.ty.terminal]
output-format = "full"

[[tool.ty.overrides]]
include = ["tests/**"]

[tool.ty.overrides.rules]
possibly-unresolved-reference = "warn"
```

Fix the underlying type error by default. If a suppression is requested, use a
rule-specific comment such as `# ty: ignore[unresolved-reference]`.

## Migration and editor integration

When moving from mypy or Pyright, compare the old check with `ty check` against
the same files and environment. Translate the Python target, import settings,
file scope, and overrides before updating CI or editor configuration.

The upstream Astral Claude Code plugin configures the ty language server for
`.py` and `.pyi` files when installed as a plugin. Use the project's editor or
agent configuration to set up the language server independently.

See the [ty documentation](https://docs.astral.sh/ty/).
