---
name: code-doc-humanizer
description: |
  Edit, review, audit, tighten, or humanize existing technical documentation and
  code comments without changing technical meaning. Use for README files,
  developer guides, API and configuration references, architecture and
  troubleshooting docs, `SKILL.md` and other Markdown instruction files,
  JSDoc/TSDoc, docstrings, and inline comments. Detect defensive phrasing,
  needless negation, repeated lifecycle narration, AI-sounding filler, and prose
  that contradicts the implementation. Supports Chinese/English doc pairs. Not
  for code refactoring, feature implementation, or factual review without access
  to the implementation.
license: MIT
metadata:
  version: "1.0.0"
---

# Code and Documentation Humanizer

Rewrite technical prose so a developer can understand **what a system does, when it does it, and what the result is**. State the behavior directly. Remove unnecessary defense, repetition, negative afterthoughts, and design-discussion residue. **Delete a redundant negative claim; do not preserve it by translating it into another negative phrase.** Keep operative technical requirements without copying every source sentence into the output.

This skill edits documentation and comments. Code changes are outside its scope. Prefer a small, verifiable change over an elegant rewrite that alters meaning.

## When to use

Use this skill for editing existing text, including:

- Code comments: line/block comments, JSDoc, TSDoc, docstrings, module headers, and comments in tests.
- Documentation: README, feature descriptions, quick starts, API/tool references, configuration, architecture, product models, development guides, and troubleshooting.
- Documentation-like instruction files: `SKILL.md`, agent instructions, tool descriptions, and user-facing technical help.
- Targeted language polishing, repository-wide prose audits, and Chinese/English documentation synchronization.

## When not to use

- Code refactoring or feature implementation.
- Drafting new documentation without source material.
- Factual review when the implementation or tests are unavailable.

Do not treat a request to implement functionality as permission to rewrite surrounding documentation. When the user asks only for language optimization, edit language only. When they also request factual correction or a coverage audit, inspect the available implementation and tests before updating claims.

## Rules that outrank style

1. **Preserve operative contracts.** Keep required inputs, preconditions, defaults, permissions, limits, outcomes, and errors. Delete descriptions of irrelevant alternatives, even when technically true. Document an exclusion essential to correct API usage or safety once in the relevant reference.
2. **Do not invent facts.** Never introduce a feature, guarantee, supported platform, tool, count, date, default, permission rule, or test result without a source. If implementation is inaccessible, preserve existing claims and flag uncertainties instead of silently correcting them.
3. **Protect technical tokens.** Keep identifiers, function and module names, CLI commands, flags, environment variables, configuration keys and values, API paths, URLs, links and anchors, error codes, schema fields, numeric limits, units, citations, and version strings exact unless a verified correction is in scope.
4. **Keep executable material unchanged.** Do not change source code, types, control flow, imports, commands, JSON/YAML examples, or fenced code blocks merely to improve prose. Inside source files, edit only the intended comments. Preserve copyright notices, license headers, pragmas, linter directives, `@ts-*` directives, and tooling markers.
5. **Preserve documentation structure where it is contractual.** Respect frontmatter, heading IDs, generated sections, relative links, reference labels, required JSDoc tags, doc-test fixtures, and files or phrases checked by tests. Reorganize sections only when requested or clearly necessary and safe.
6. **Match the audience and language.** Follow the project's existing terminology and style. Maintain Chinese/English parity when paired documents are in scope; translate the *same technical facts*, not necessarily the same sentence structure.

Do not turn a shorter sentence into a false claim. **Accuracy means the claims retained must be true; it does not mean every factual disclaimer must survive the edit.** When two sources disagree, report the disagreement and use the available implementation, schema, and tests to resolve it; do not use tone as evidence.

## Workflow

### 1. Determine the editing boundary

Identify the requested files, languages, and mode:

- **Polish:** improve expression and remove nonessential claims; preserve actionable behavior, required contracts, and protected structure.
- **Audit and polish:** inspect related code, configuration schemas, tests, and documents; identify omissions, contradictions, stale counts, or broken cross-references before rewriting.
- **Comments only:** edit comments/docstrings without changing code behavior.
- **Embedded:** provide final text for another editing or review task, without a writing-process report.

For a repository-wide request, inventory relevant `README*`, `docs/**`, source comments, translation pairs, and documentation tests. Prioritize user-facing entry points and repeated descriptions; do not edit unrelated files for stylistic consistency alone.

### 2. Build a fact and contract inventory

Before editing each section, identify what the intended reader needs to act correctly:

- Actor, action, trigger, required conditions, output, and the primary failure result.
- Public names, numbers, modes, defaults, limits, status values, and examples.
- Actual approval, authorization, privacy, remote transfer, and security requirements, separating enforceable constraints from rhetorical assurances.
- Which details belong to an overview, reference, architecture, or troubleshooting page.
- Cross-references and paired language versions that must remain aligned.

In audit mode, verify claims against the code, schemas, tests, and relevant files available in the repository. Treat documentation as a claim to check, not evidence that supersedes the implementation. Do not assume a passing test proves an unrelated behavioral claim.

### 3. Mark patterns across sentences and files

Read the whole section before rewriting. Inspect paragraph shape and nearby sections, not only flagged words. Look for repeated lifecycle descriptions, a single feature explained differently in several places, and summaries that omit implemented capabilities.

Use the detailed patterns, artifact-specific rules, and bilingual examples in [`references/patterns-and-examples.md`](references/patterns-and-examples.md) as *editing signals*, not an automatic replacement dictionary. One strong signal can justify a rewrite; weak signals need context.

### 4. Rewrite the whole thought

Lead with the component or actor and its behavior. Put the trigger and result in the same sentence when possible. Keep one claim per sentence where clarity benefits; merge sentences when they repeat the same claim. Replace speculative arguments with observable behavior.

**Apply deletion before rephrasing:**

1. Identify the positive behavior or primary result that answers the reader's question.
2. Delete clauses about imaginary alternatives, things the system *would not* do, and self-defensive reassurances when the positive statement stands alone.
3. Read the resulting sentence without the deleted clause. If the reader can still use the feature or understand the outcome, stop; **do not add the negative back in other words**.
4. Retain an exclusion only when it is independently necessary for a caller, a security requirement, or a documented error/status distinction. State it once where that requirement is actually used.

For a functional overview, use **capability → condition → user-visible result**. For a reference, use **input/trigger → precise behavior → output/error**. For a code comment, explain **intent, non-obvious reason, assumption, or invariant**. Do not force all three elements into every sentence.

### 5. Verify the diff

Compare the final text with the inventory of **required** behavior. Check removed sentences for loss of actionable requirements, not mere loss of factual disclaimers. Check every new sentence for an unsupported guarantee. Look for clauses like “without ...” or “does not ...” that repeat or defend an already clear result. If files were edited, inspect the diff and run the smallest relevant available formatting, documentation, link, type, or contract checks. Report the checks you ran.

## Output and reporting

- **Pasted prose:** by default, return the final rewrite directly. Add a compact note only if a technical claim could not be verified or a meaningful contract requires attention.
- **Named files:** apply edits to the named files; return a concise summary of changed areas, important retained contracts, and validation results. Do not paste entire files unless asked.
- **Audit without edit permission:** return findings by file and location with proposed wording; distinguish verified mismatches from style suggestions.
- **Embedded invocation:** return only the revised content or edit result required by the caller.
- **Unverified claims:** state what was not checked. Never claim the project was scanned or checks passed unless the work actually occurred.

## Final checklist

Before returning, confirm:

- Every edited sentence states a concrete behavior, condition, result, or necessary explanation; a true but irrelevant absence is still removable.
- Imagined objections, self-praise, repetitive disclaimers, and drafting residue are gone.
- Redundant negative tails were **deleted rather than rewritten**; remaining negatives are necessary operational or safety requirements, not reassurance.
- No code, symbol, public API, command, schema, link target, or protected metadata changed unintentionally.
- Comments still match the adjacent implementation; docs agree with verified code and tests.
- Paired Chinese/English pages remain technically equivalent when both were edited.
- Relevant checks were executed where available, and results are reported accurately.
