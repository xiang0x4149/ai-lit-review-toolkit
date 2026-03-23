# Methodology

This document explains the reasoning behind each design decision in the toolkit.

## Why Separate Planning and Execution Models

Academic literature reviews involve two fundamentally different cognitive tasks:

1. **Structural planning** — analyzing an outline, assessing citation coverage, splitting work into subtasks, and assigning citations. This requires holding a large context (the full outline, all citation pools, cross-reference dependencies) and making architectural decisions.

2. **Text generation** — producing well-formed academic prose that precisely follows formatting rules, citation conventions, and content constraints. This requires instruction-following fidelity and factual accuracy.

No single model excels at both. Long-context models with strong reasoning (e.g., Claude Opus 4.6) handle planning well but may drift on micro-level formatting constraints over long outputs. Instruction-following models (e.g., GPT-5.4) produce reliable, constraint-compliant text but may struggle with holistic structural decisions when given too much context.

**Practical implication:** Let the planning model output structured artifacts (subtask prompts, citation assignment tables, gap analyses). Then feed each artifact to the writing model as a self-contained task. The writing model never sees the full citation pool — only its assigned subset.

## Why Split Into Subtasks

Splitting a 30-page review into 5–8 writing subtasks provides:

- **Citation assignment precision** — Each subtask receives only the citations relevant to its section. The writing model cannot wander into unassigned territory.
- **Failure isolation** — If one subtask produces unsatisfactory output, you re-run that subtask only, not the entire review.
- **Parallelism** — Independent subtasks can be run simultaneously across different model instances.
- **Manageable context** — Each subtask prompt + citations + requirements fits comfortably in a single context window.

## Citation Discipline

The most dangerous failure mode in AI-assisted academic writing is **citation fabrication** — the model invents references that don't exist. This toolkit addresses it at multiple levels:

1. **Pre-assigned citation subsets** — The planning model assigns specific citations to each subtask. The writing model's prompt explicitly states: "You may only cite from `citations_T{X}.json`. Any reference not in this file must not be cited."

2. **Citation gap declaration** — When the outline mentions a reference that isn't in the citation pool, the prompt includes an explicit gap-handling strategy: "Reference X is not available. Use Reference Y to indirectly address this point. Do not fabricate Reference X."

3. **Self-check reports** — Every subtask outputs a `self_check.md` alongside the draft, listing: used citations, unused citations with reasons, uncovered content points, gap workarounds applied, and paragraph count. This creates an audit trail for human review.

4. **Per-citation limit** — Each citation point in the text supports at most 2 references. This prevents citation stacking (listing 5+ references without demonstrating understanding) and makes each reference traceable.

## Low-Sample Style Learning

Academic writing has domain- and advisor-specific style preferences that are hard to specify in rules alone. When you have limited style exemplars (often just one previously approved document), the toolkit recommends:

- **Read-then-write** — The writing model must first read the exemplar and extract style features (paragraph rhythm, citation density, transition patterns) before generating text.
- **Conservative imitation** — With only one sample, the model should strictly mimic rather than innovate. If uncertain whether a phrasing fits the style, default to the exemplar's patterns.
- **Explicit exemplar pointer** — Each subtask prompt includes the path and specific line range of the style reference.

## Why self_check.md Is Mandatory

The self-check file serves multiple purposes:

- **Human review efficiency** — Reviewers can quickly scan which citations were used, which were skipped (and why), and whether all content points were covered, without re-reading the full draft.
- **Cross-subtask consistency** — After all subtasks complete, comparing self-check files reveals whether any citations were double-used or entirely missed across the review.
- **Rework targeting** — When a subtask needs revision, the self-check file pinpoints exactly what needs attention.

## Additive Iteration (Never Modify, Only Add)

When the first draft doesn't meet requirements, the instinct is to edit the original prompt. This toolkit explicitly forbids that. Instead:

1. The original prompt and writing requirements files are frozen.
2. A new `rework_requirements.md` is created, containing only the delta — what changed, what new constraints apply.
3. The rework prompt references both the original requirements and the new rework requirements, with a clear priority hierarchy.

**Why this matters:**
- **Version auditability** — You can always see what the original instructions were and what was added later.
- **No cascading errors** — Editing a shared requirements file risks breaking subtasks that were already correct.
- **Clear responsibility** — Each requirement file has a single author (either the original planner or the rework reviewer) and a single purpose.

See [plugin_architecture.md](plugin_architecture.md) for the full rule priority cascade.
