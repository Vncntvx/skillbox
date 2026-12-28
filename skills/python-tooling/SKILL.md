---
name: python-tooling
description: >-
  Use when managing Python versions, virtual environments, dependencies, or
  lockfiles, running scripts or project tools, or setting up, migrating, or
  troubleshooting Python tooling. Covers uv and uvx for projects, workspaces,
  and standalone scripts, Ruff for linting, import sorting, and formatting, and
  ty for static type checking. Follow the project's existing tool configuration
  and pinned versions when fixing diagnostics or running local and CI checks.
license: MIT
metadata:
  version: "1.0.0"
---

# Python Tooling

## Identify the task and project context

1. Identify the requested outcome and target files or package. For a failure,
   start with the command, hook, editor integration, or CI job that emitted the
   diagnostic. When the source is unclear, reproduce the reported operation.
2. Check the project's documented commands, tool configuration, and lockfiles.
   In a monorepo, check both the workspace root and the target member. For a
   standalone script, look for PEP 723 inline metadata. A `pyproject.toml` alone
   does not identify the environment manager, formatter, or type checker.
3. Follow the project entry point, tool configuration, and pinned version. If
   the user names a tool for a one-off task, use it on the requested scope and
   preserve the project's configuration. For a new setup or an explicit
   migration, select tools for the requested jobs. When migrating, map existing
   rules, targets, and exclusions. Update the relevant CI, hook, or task entry
   points and check the result against the previous workflow.

## Choose the workflow

| Requested outcome | Action |
| --- | --- |
| Manage interpreters, dependencies, environments, or lockfiles. Run a script or project tool. | Use the project's environment manager. Read [uv](references/uv.md) when using uv for a project, workspace, or script. |
| Diagnose or fix lint. Sort imports. | Use the configured linter or import sorter. Read [Ruff](references/ruff.md) when Ruff handles the requested checks or fixes. |
| Check or apply formatting. | Use the configured formatter on the target paths. See [Ruff formatting](references/ruff.md#formatting) for a Ruff workflow. |
| Check types or fix a type diagnostic. | Use the configured type checker with the target's Python environment. Read [ty](references/ty.md) when ty handles type checking. |
| Fix a test or runtime failure. | Run the failing command in its intended environment and follow the test or runtime diagnostics. Consult the environment guide if needed. |
| Run the full project checks. | Use the documented task or CI commands to determine which checks to run and in what order. |

## Run and verify

- In a uv project, run project-declared tools through its task runner or
  `uv run` to use the project environment and its pinned versions.
- Use check or diff mode for inspection. Scope edits and checks to the
  requested paths unless the project requires broader verification. If lint
  fixes and formatting are both in scope, apply lint fixes first unless the
  project specifies a different order.
- Rerun the relevant check and report the command, outcome, and any remaining
  diagnostics.
