# Patterns and examples

Read this reference after the core workflow when the task needs pattern-level guidance or examples.

## Reader and task

Before editing, identify the reader and what they need to do. A README reader needs the capability and first step; a reference reader needs exact inputs, outputs, and errors; a comment reader needs the reason or invariant. Cut what that reader does not need.

## Semantic fidelity

Style edits must not change the contract. Keep these dimensions:

| Dimension | Keep | Do not |
| --- | --- | --- |
| Modality | “Admins must approve the request.” | “Admins should approve the request.” |
| Scope | “The endpoint returns up to 100 records per page.” | “The endpoint returns 100 records per page.” |
| Chronology | “The service reads configuration at startup. Restart it after editing the file.” | “The service reads configuration when the file changes.” |
| Error semantics | “Returns `400` if the header is missing; throws `RangeError` if `seconds` is negative.” | “Returns an error for invalid input.” |
| Security | “The token is never written to logs.” | “The token is handled securely.” |
| Compatibility | “Deprecated in v2; removed in v3.” | “Deprecated.” |

The same rules apply to Chinese: keep 必须/应/可, 仅/最多/至少, 全部/部分, and the distinction between 返回 and 抛出. Use the implementation, schema, or tests to resolve a disagreement. When none is available, preserve the original claim and mark it unverified.

For each section, list the behavior, scope, modality, errors, security, and compatibility claims before editing. After editing, compare the final text with that list, not only with the diff.

## Make it concrete

When a passage is vague rather than defensive, add a concrete detail instead of deleting it. Use only facts you can verify.

- **English** “The service guarantees 99.9% uptime.” → “The service guarantees 99.9% uptime, about 43 minutes of downtime in a 30-day month.”
- **Chinese** “服务保证 99.9% 的可用性。” → “服务保证 99.9% 的可用性，按 30 天计算约允许 43 分钟停机。”
- **English** “The CLI supports several output formats.” → “The CLI supports `json`, `yaml`, and `table`.” (only when those formats exist)
- **Chinese** “CLI 支持多种输出格式。” → “CLI 支持 `json`、`yaml` 和 `table` 三种输出格式。” (仅在实现支持时)

If the arithmetic or list cannot be verified, simplify the sentence or flag the gap instead of inventing a number.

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

### F. Excessive qualification, promotion, and hidden actors — context-dependent

Watch for:

- Promotional adjectives: “robust”, “seamless”, “powerful”, “pivotal”, “game-changer”, “revolutionary”, “cutting-edge”, “best-in-class”, “enhance”, “unlock”, “empower”, “showcase”, and “plays a crucial role”.
- Stacked qualifiers: “may potentially”, “could possibly”, “might arguably”. Collapse them to one accurate hedge.
- Shallow `-ing` phrases: “highlighting”, “ensuring”, “enabling”, “allowing you to”, “helping teams”. Check whether the clause states a real consequence.
- Copulative avoidance: “serves as”, “acts as”, “boasts”, “features”. Use `is`, `are`, or `has` when the sentence defines what something is.
- Borrowed authority: “industry best practices”, “experts recommend”, “widely considered”. Name the source and what it says, or remove the appeal.
- Passive voice that hides the actor. Keep the passive when the actor is unknown or irrelevant, and keep compact interface labels such as “No configuration needed”.

**Action:** substitute exact behavior, measurable evidence, or a plain verb. Keep real uncertainty, version constraints, experimental status, and a single accurate hedge.

- **English** “Our powerful and flexible uploader lets you upload multiple files at once.” → “You can upload multiple files at once.”
- **Chinese** “强大而灵活的上传功能支持一次上传多个文件。” → “可以一次上传多个文件。”
- **English** “The service retries failed requests, ensuring reliability.” → “The service retries a failed request up to three times.” (only when verified)
- **Chinese** “服务会重试失败请求，从而确保可靠性。” → “服务最多重试失败请求三次。” (仅在已验证时)
- **English** “The worker may potentially delay the job.” → “The worker may delay the job.”
- **Chinese** “工作进程可能会延迟任务。” → “工作进程可能延迟任务。”
- **English** “The service acts as a proxy for the API.” → “The service is a proxy for the API.”
- **Chinese** “该服务充当 API 的代理。” → “该服务是 API 的代理。”
- **English** “Industry best practices recommend rotating keys every 90 days.” → “Rotate keys every 90 days.” (when the interval is a project requirement)
- **Chinese** “行业最佳实践建议每 90 天轮换一次密钥。” → “每 90 天轮换一次密钥。” (当该间隔是项目要求时)

### G. Mechanical formatting and rhythm — weak alone

**Watch for:** every list item has a bold label; repeated three-part phrases; decorative emoji or headings; em dashes as default connectors; repeated sentence openings; filler transitions; redundant headings that immediately restate their titles; a heading repeated in the first sentence.

**Action:** use the documentation's established style. Remove decoration and formulaic repetition where they impede scanning. Preserve meaningful lists, semantic bolding, standard Markdown, and exact table/schema structure. Keep a three-item list when each item is a distinct requirement. Keep labels that help scanning, definitions, steps, warnings, or comparison. Preserve hyphens and dashes in code, commands, paths, URLs, numeric ranges, and established notation such as 20–25 °C. Do not rewrite a required technical enumeration merely because it has three items.

### H. Chat, drafting, and knowledge-limit residue — strong signal

Watch for:

- Chat wrappers: “here's the revised text”, “hope this helps”, “Great question!”, “You're absolutely right”, and reviewer self-praise.
- Editing-process notes in finalized docs or code comments.
- Knowledge-limit disclaimers: “as of my knowledge cutoff”, “based on the available information”, “I can't verify”, “it appears”, and “likely” with no evidence.
- Document narration: “this document describes”, “the table below compares”, “compiled from”, and “this section covers”.

**Action:** remove the wrapper. Keep an as-of date or a documented gap when it affects interpretation. Keep provenance and methods needed to reproduce results. Keep review history in the PR description or commit message, not the user-facing document.

## Keep these

A pattern match is not a mandate. Preserve these when they carry a real contract:

- Security requirement: “The token is never written to logs.”
- Unknown actor: “The file was deleted before the backup ran.”
- Order dependency: “Start the worker. Wait for it to report ready. Start the scheduler.”
- Real enumeration: “The endpoint requires `read`, `write`, and `admin` scopes.”
- Quoted error: “`EACCES: permission denied, open '/etc/app.conf'`”
- Real correction: “We didn't lose the backups. We lost the encryption keys.”
- Deliberate contrast: “The policy is strict, but it is not retroactive.”

## Rules by artifact type

### Inline comments and module headers

- Delete a comment that only restates the code. Keep the reason, invariant, order dependency, side effect, lifecycle, or non-obvious assumption that a maintainer could otherwise miss.
- Say what the adjacent code does only when that is not already clear from names and types.
- Do not invent rationale. If a comment is stale or contradicts the code, flag it or update it only with verified behavior.
- Never make a comment more certain than the code supports. Preserve the original degree of uncertainty.
- Remove “we deliberately avoid doing X because someone might think Y” and similar negative tails. Prefer a single positive behavior or primary error outcome. Keep an exceptional boundary only if the maintainer needs it to avoid an implementation mistake.
- Keep comments close to the behavior they describe; remove stale comments rather than polishing false claims.
- Preserve comment syntax, `@module` paths, export descriptions, `TODO`/`FIXME`/`HACK`/`NOTE`, and meaningful lint/compiler directives.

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
- Keep non-obvious preconditions, nullability, default behavior, exceptions, and side effects. Never describe thrown errors as returned values or vice versa, and do not collapse distinct statuses into “an error”.
- Preserve retryability, fatal-versus-recoverable behavior, and any action the caller must take.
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
- Do not turn a limitation into a benefit. Keep warnings, unsupported-platform notes, and required approvals that affect use.
- Audit the feature list against actual modules and tool categories when coverage auditing is requested. Do not repeat obsolete totals or invent a replacement count.

- **English** “Enable scheduled backups to create a backup at the configured time. You won't have to click **Back up** manually.” → “With scheduled backups enabled, the app creates a backup at the configured time.”
- **Chinese** “启用定时备份后，应用会在设定时间创建备份，无须手动点击「备份」。” → “启用定时备份后，应用会在设定时间创建备份。”

If remote transfer or approval is material to the user's decision, state it clearly in the quick start and configuration reference instead of silently removing it.

### API, tools, and configuration references

- Prioritize exactness where it affects use: parameter names, required/optional fields, default values, counts, accepted values, permissions, return shape, error codes, and primary failure results. Do not list every unavailable fallback just because implementation could be described that way.
- Use a predictable sequence: purpose, availability, inputs, outputs, errors, and an example if useful.
- When a heading announces N tools but only some appear in the section, add an explicit cross-reference to the others; do not conceal the discrepancy by removing the count.
- Explain distinct status codes and branches when callers actually choose actions based on them. Otherwise state the observed outcome and omit speculative alternatives or negative clarifications.
- Do not collapse thrown versus returned errors, retryable versus fatal errors, or a warning versus an error into one vague sentence.

- **English** “The endpoint returns `400` when the CSV header is missing a required column. It doesn't guess field names from the column order.” → “The endpoint returns `400` when the CSV header is missing a required column.”
- **Chinese** “CSV 表头缺少必填列时，接口会返回 `400`，不会按列顺序猜测字段名。” → “CSV 表头缺少必填列时，接口会返回 `400`。”

### Architecture and developer guides

- Describe components, interfaces, dependencies, triggers, state transitions, and data flows in the present tense.
- Keep design rationale only when it explains an invariant, trade-off, or maintenance decision that remains relevant.
- Do not turn a design decision into a guarantee. Keep limitation, scope, and failure-mode statements precise.
- Put intricate lifecycle and security boundaries in the most relevant reference section instead of repeating them on every page.
- Verify counts, paths, commands, and checked-in asset descriptions against the repository when audit mode is requested.

### Troubleshooting and quick starts

- Troubleshooting: symptom → likely condition → actionable check or fix. Lead with the fix or answer, then give the evidence the reader needs. Cut background the reader supplied.
- Quick starts: prerequisite → action → expected result. A component's enablement conditions must match code and configuration documentation.
- Never delete a warning or permission step simply to make the prose sound more positive.

### Skills and agent instruction files

- Treat the description as a discovery contract and the body as an operational contract. Preserve trigger keywords, scope phrases, required sequences, tool names, trigger conditions, permission checks, disallowed operations, output schemas, and file paths.
- Preserve normative force: `must`/`should`/`may`, required/optional, always/never. Do not soften a rule or delete a prohibition to make the prose sound friendlier.
- Preserve examples that define behavior; do not rewrite them into general prose.
- Remove rhetorical safety declarations or duplicated explanations, but keep actual prohibited behavior and verification steps explicit.
- Do not reformat or rename YAML frontmatter keys casually; skill discovery may depend on them.
- Run the project's skill validator after editing a `SKILL.md` or agent instruction file.

## Chinese/English consistency

When a project maintains parallel documentation (for example, `docs/features.md` and `docs/features.en.md`):

1. Build a section map by heading and anchor, not just matching line numbers.
2. Compare technical tokens: numbers, defaults, limits, permissions, errors, commands, paths, links, and version strings.
3. Compare lists, tables, tool counts, heading structure, references, and examples after editing.
4. Use the implementation, schema, and tests as the source of truth, not either language version.
5. Preserve normative force. Do not translate 必须/应/可, 仅/最多/至少, or 全部/部分 loosely.
6. Write each language naturally. Do not translate defensive phrasing word-for-word.
7. If only one language was requested, do not silently edit the other; flag known divergence. If both are in scope, update them together.
8. Report parity status: aligned, divergence, or not checked.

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

## Sources

The patterns draw on Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and edits to real technical documents. [El Attar et al.](https://arxiv.org/abs/2606.04177) and [Rallapalli et al.](https://aclanthology.org/2026.findings-emnlp.1375/) show how writing signals vary by model and genre. Some editing checks adapt ideas from [blader/humanizer](https://github.com/blader/humanizer), a general English prose editor.
