---
name: grilling
description: >-
  User-invoked only. Grill the user relentlessly about a plan, decision, or
  idea, asking the whole frontier of questions each round until you share an
  understanding; docs mode also sharpens the project's domain model
  (CONTEXT.md, ADRs). Use when the user explicitly asks to be grilled,
  invokes this skill by name, or says "grill with docs"; also for explicit
  requests to sharpen terminology, a glossary, or an ADR.
disable-model-invocation: true
metadata:
  version: "1.0.0"
---

# Grilling

**User-invoked only.** Start this skill only when the user explicitly asks to be grilled, invokes it by name, or references it directly. Do not start or offer a grilling session on your own initiative.

Two disciplines, used together or separately:

- **Interview** — question rounds that map a design tree. Plain grilling runs this alone and leaves no files behind.
- **Domain modeling** — challenge terminology, maintain `CONTEXT.md`, and record ADRs. Run it with the interview in docs mode, or alone when the user only wants the project's language or decisions sharpened.

## Interview

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), look it up yourself — directly or with a sub-agent — and don't ask the user for anything you could find on your own. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

## Domain modeling

Read [references/domain-modeling.md](references/domain-modeling.md) and follow it. In short: challenge terms against the glossary, sharpen fuzzy language, probe definitions with concrete scenarios, check claims against the code, update `CONTEXT.md` the moment a term resolves, and offer an ADR only for decisions that are hard to reverse, surprising without context, and the result of a real trade-off. Formats: [context-format.md](references/context-format.md) and [adr-format.md](references/adr-format.md).

## Docs mode

Docs mode runs both disciplines. Switch to it when the user asks to grill "with docs" or "with ADRs", or when an existing project's language and decisions are part of the question. Then:

- Before the first round, read the relevant `CONTEXT.md` — root or the one named by `CONTEXT-MAP.md` — and the ADRs under `docs/adr/`.
- Apply the domain-modeling guidance during the interview: terminology conflicts and fuzzy terms become frontier questions, resolved terms are written inline, and ADRs are offered only with the user's agreement.
- Everything else decided stays in the conversation. `CONTEXT.md` is a glossary, not a spec.

## Finishing

The interview is done when the frontier is empty: every branch of the design tree visited, every fact looked up, nothing left silently assumed. A domain-modeling session is done when the terms and decisions raised are settled and written down, or deliberately left for later. Either way, do not start implementing until the user confirms you have reached a shared understanding.
