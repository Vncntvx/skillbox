# Patterns and examples

Read this reference after the core workflow when the task needs pattern-level guidance or examples.

## Patterns to remove

### A. Defensive prose and imagined objections — strong signal

Watch for “not X but Y”, “to be clear”, “don't get me wrong”, and “this does not mean” when they answer an objection the reader has no reason to raise.

State the actual behavior and **delete the rejected alternative**. Retain an exclusion when it directly determines a required action, security guarantee, or status meaning.

- **English** “The app shows an estimated duration when a backup starts, so you won't think it froze.” → “The app shows an estimated duration when a backup starts.”
- **Chinese** “备份开始时，应用会显示预计用时，以免你误以为应用卡住了。” → “备份开始时，应用会显示预计用时。”

### B. Chains of negatives — strong signal when used to self-defend

**Watch for:** long lists of things a component “does not register, inject, upload, restore, start, or alter,” especially in feature overviews.

**Action:** name the operation's trigger and supported scope. Remove the list of actions the system does not take. A negative fallback clause is usually unnecessary when the actual failure result is already stated.

- **English** “Viewing the list, opening a record, and refreshing the page won't generate a report. The report is generated when you click **Export**.” → “Click **Export** to generate the report.”
- **Chinese** “浏览列表、打开详情和刷新页面都不会生成报表。点击「导出」时才会生成报表。” → “点击「导出」生成报表。”

**Contract exception:** If initialization network isolation is explicitly part of the security contract, document that requirement once in the security reference. Its presence in the implementation alone is not a reason to mention it in the README.

### C. RFC debates and implementation history — strong signal in current-state docs

Watch for work-package IDs, implementation baselines, commit hashes, debates about discarded approaches, and justifications for choices nobody is currently evaluating.

**Action:** describe the current design. Move meaningful historical material to a changelog, migration guide, ADR, or design-history document when that is its purpose. Do not delete version-specific migration instructions.

- **English** “The request handler used to send notifications directly. We switched to a background job, and this page reflects the current design.” → “A background job sends notifications.”
- **Chinese** “旧版由请求处理器直接发送通知，后来改为由后台任务发送。本文以当前方案为准。” → “后台任务发送通知。”

### D. Repeated lifecycle narration — strong signal across documents

**Watch for:** the same acknowledgement, retry, cache, or shutdown sequence explained at full length in README, features, product model, configuration, and architecture pages.

**Action:** keep the short user-facing behavior in overview pages. Put exact storage, reset, and transition rules only in a reference that needs them. Delete repeated detail rather than restating it in gentler language. Keep operational instructions necessary to complete the task.

| Location | English | Chinese |
| --- | --- | --- |
| Overview | The service reuses cached results. | 服务会复用缓存结果。 |
| Reference | Cached results expire after 10 minutes. The first request after expiry recomputes the result. | 缓存结果 10 分钟后过期。过期后的首次请求会重新计算结果。 |

### E. Staged explanation and empty conclusions — strong signal

Watch for “let's dive in”, “the key takeaway”, “at its core”, and closing sentences that repeat the preceding paragraph.

**Action:** start with the behavior. Delete a closing sentence if it adds no condition, consequence, or fact.

- **English** “It's worth noting that the service reads its configuration at startup. This means you need to restart the service after editing the file.” → “The service reads its configuration at startup. Restart the service to apply changes.”
- **Chinese** “需要注意的是，服务在启动时读取配置文件。这意味着修改文件后需要重启服务。” → “服务在启动时读取配置文件。修改配置后，重启服务使其生效。”

### F. Excessive qualification and promotional language — context-dependent

Watch for “robust”, “seamless”, “powerful”, “pivotal”, “enhance”, “showcase”, “plays a crucial role”, and passive voice that hides the actor.

**Action:** substitute exact behavior, measurable evidence, or a plain verb. Keep real uncertainty, version constraints, and experimental status.

- **English** “Our powerful and flexible uploader lets you upload multiple files at once.” → “You can upload multiple files at once.”
- **Chinese** “强大而灵活的上传功能支持一次上传多个文件。” → “可以一次上传多个文件。”

### G. Mechanical formatting and rhythm — weak alone

**Watch for:** every list item has a bold label; repeated three-part phrases; decorative emoji or headings; em dashes as default connectors; repeated sentence openings; filler transitions; redundant headings that immediately restate their titles.

**Action:** use the documentation's established style. Remove decoration and formulaic repetition where they impede scanning. Preserve meaningful lists, semantic bolding, standard Markdown, and exact table/schema structure. Do not rewrite a required technical enumeration merely because it has three items.

### H. Chat and drafting residue — strong signal

Watch for “here's the revised text”, “hope this helps”, reviewer self-praise, and notes about the editing process in finalized docs or code comments.

**Action:** remove the wrapper. Keep review history in the PR description or commit message, not the user-facing document.

## Rules by artifact type

### Inline comments and module headers

- Say what the adjacent code does only when that is not already clear from names and types.
- Prefer the reason, invariant, order dependency, side effect, or lifecycle that a maintainer could otherwise miss.
- Remove “we deliberately avoid doing X because someone might think Y” and similar negative tails. Prefer a single positive behavior or primary error outcome. Keep an exceptional boundary only if the maintainer needs it to avoid an implementation mistake.
- Keep comments close to the behavior they describe; remove stale comments rather than polishing false claims.
- Preserve comment syntax, `@module` paths, export descriptions, and meaningful lint/compiler directives.

**Before**

```ts
// We start measuring the retry delay when the failed attempt ends,
// just to make sure nobody assumes it starts when the attempt begins.
```

**After**

```ts
// Measure the retry delay from the end of the failed attempt.
```

### JSDoc, TSDoc, and docstrings

- Start with the function or module's responsibility; use active verbs and precise nouns.
- Preserve `@param`, `@returns`, `@throws`, `@example`, `@deprecated`, type references, and any tags required by tooling.
- Keep non-obvious preconditions, nullability, default behavior, exceptions, and side effects. Never describe thrown errors as returned values or vice versa.
- Edit prose within tags; keep tag names, parameter identifiers, types, and example code stable.

**Before**

```ts
/**
 * This function essentially takes a duration in seconds and converts it to
 * milliseconds. It is also worth noting that negative inputs cause an error.
 * @param {number} seconds - The duration to convert.
 * @returns {number} The converted duration in milliseconds.
 * @throws {RangeError} If seconds is negative.
 */
```

**After**

```ts
/**
 * Converts seconds to milliseconds.
 *
 * @param {number} seconds - The duration to convert.
 * @returns {number} The duration in milliseconds.
 * @throws {RangeError} If seconds is negative.
 */
```

### README and feature overviews

- Lead with capabilities users can perform and visible behavior.
- Mention key optional-component prerequisites, approvals, and notable defaults where they affect usage.
- Avoid detailed call graphs, security-defense narratives, storage keys, and implementation history in the overview.
- Audit the feature list against actual modules and tool categories when coverage auditing is requested. Do not repeat obsolete totals or invent a replacement count.

- **English** “Enable scheduled backups to create a backup at the configured time. You won't have to click **Back up** manually.” → “With scheduled backups enabled, the app creates a backup at the configured time.”
- **Chinese** “启用定时备份后，应用会在设定时间创建备份，无须手动点击「备份」。” → “启用定时备份后，应用会在设定时间创建备份。”

If remote transfer or approval is material to the user's decision, state it clearly in the quick start and configuration reference instead of silently removing it.

### API, tools, and configuration references

- Prioritize exactness where it affects use: parameter names, required/optional fields, default values, counts, accepted values, permissions, return shape, error codes, and primary failure results. Do not list every unavailable fallback just because implementation could be described that way.
- Use a predictable sequence: purpose, availability, inputs, outputs, errors, and an example if useful.
- When a heading announces N tools but only some appear in the section, add an explicit cross-reference to the others; do not conceal the discrepancy by removing the count.
- Explain distinct status codes and branches when callers actually choose actions based on them. Otherwise state the observed outcome and omit speculative alternatives or negative clarifications.

- **English** “The endpoint returns `400` when the CSV header is missing a required column. It doesn't guess field names from the column order.” → “The endpoint returns `400` when the CSV header is missing a required column.”
- **Chinese** “CSV 表头缺少必填列时，接口会返回 `400`，不会按列顺序猜测字段名。” → “CSV 表头缺少必填列时，接口会返回 `400`。”

### Architecture and developer guides

- Describe components, interfaces, dependencies, triggers, state transitions, and data flows in the present tense.
- Keep design rationale only when it explains an invariant, trade-off, or maintenance decision that remains relevant.
- Put intricate lifecycle and security boundaries in the most relevant reference section instead of repeating them on every page.
- Verify counts, paths, commands, and checked-in asset descriptions against the repository when audit mode is requested.

### Troubleshooting and quick starts

- Troubleshooting: symptom → likely condition → actionable check or fix. Keep error messages and exact settings.
- Quick starts: prerequisite → action → expected result. A component's enablement conditions must match code and configuration documentation.
- Never delete a warning or permission step simply to make the prose sound more positive.

### Skills and agent instruction files

- Treat operational instructions as contracts. Preserve required sequences, tool names, trigger conditions, permission checks, disallowed operations, output schemas, and file paths.
- Remove rhetorical safety declarations or duplicated explanations, but keep actual prohibited behavior and verification steps explicit.
- Do not reformat or rename YAML frontmatter keys casually; skill discovery may depend on them.

## Chinese/English consistency

When a project maintains parallel documentation (for example, `docs/features.md` and `docs/features.en.md`):

1. Identify corresponding sections by meaning and anchors, not just matching line numbers.
2. Preserve equivalent features, limits, parameters, enablement conditions, approvals, errors, and links on both sides.
3. Write each language naturally. Do not translate defensive phrasing word-for-word.
4. Compare lists, tables, tool counts, heading structure, references, and examples after editing.
5. If only one language was requested, do not silently edit the other; flag known divergence. If both are in scope, update them together.

- **English** “When `syncEnabled` is on, the app syncs every 15 minutes by default. Set `syncIntervalMinutes` to change the interval.”
- **Chinese** “启用 `syncEnabled` 后，应用默认每 15 分钟同步一次。可通过 `syncIntervalMinutes` 调整间隔。”

## Negative claims: delete by default

A true negative claim is not automatically useful documentation. **The first option is deletion, not neutralized wording.** The examples below show the expected output:

| Language | Original | Final wording |
| --- | --- | --- |
| English | “After import, the app shows the numbers of failed rows so you don't have to check them one by one.” | “After import, the app lists the row numbers of failed records.” |
| Chinese | “导入结束后，应用会显示失败记录的行号，无须逐行检查。” | “导入结束后，应用会列出失败记录的行号。” |
| English | “You can view job status on the **Jobs** page without checking server logs.” | “View job status on the **Jobs** page.” |
| Chinese | “你可以在「任务」页面查看任务状态，无须检查服务器日志。” | “在「任务」页面查看任务状态。” |

**Allow a negative only when deleting it would make the instructions incorrect or materially unsafe.** Examples include a required prohibition in a security policy, a strict incompatibility that a caller must know, or a formally specified distinction between status values. Write the necessary rule once in its dedicated reference. Avoid adding a negative rider to an otherwise complete sentence just to prove that an alternative does not occur.

Prefer affirmative wording when it conveys the full contract.

| Contract | English | Chinese |
| --- | --- | --- |
| Authorization | Editing a shared file requires write access. | 编辑共享文件需要写入权限。 |
| Failure | The API returns `409` if the name is already in use. | 名称已被占用时，接口返回 `409`。 |
| Status | `PENDING` means the job is queued. `RUNNING` means a worker has started it. | `PENDING` 表示任务正在排队。`RUNNING` 表示工作进程已开始执行任务。 |
