# Plugin Architecture: Additive Requirement Files

This document explains how writing requirements, formatting rules, and rework constraints are managed as "plugins" — independent files injected into the model's context.

## Core Philosophy: One File Per Iteration

Instead of maintaining a single, ever-growing requirements document that gets repeatedly edited, this toolkit treats each iteration as an additive layer:

```
V1:  writing_requirements.md                    ← initial requirements
V2:  writing_requirements.md + rework_requirements.md       ← rework adds a new file
V3:  writing_requirements.md + rework_requirements.md + rework_2_requirements.md  ← another layer
```

**Key rules:**
- Old files are **frozen** once a writing pass completes. Never edit them.
- New constraints go into a **new file** that explicitly takes priority over older files.
- The writing model receives all applicable files and follows the priority cascade.

## Why Not Split Into Many Micro-Plugins?

You might be tempted to create separate files for every concern: `style.md`, `format.md`, `citation_rules.md`, `paragraph_form.md`, etc. In practice, this is over-engineering for most projects:

- Most reviews have a single, coherent set of requirements that fit in one file
- Splitting creates management overhead (which file was this rule in? did I update the right one?)
- The real iteration boundary is not "topic of constraint" but "round of revision"

**When to split:** Only if your accumulated requirements across multiple rework rounds become genuinely unwieldy (e.g., 3000+ words across 4+ files). At that point, consolidate into a clean new version — but keep the old files archived for audit.

## Rule Priority Cascade

When multiple requirement files exist, conflicts are resolved by this priority order (highest first):

1. **Current conversation** — live instructions from the user in the active session
2. **Latest rework requirements** — e.g., `rework_2_requirements.md`
3. **Section-task map** — `section_task_map.md` (defines which task covers which chapters)
4. **Rework subtask prompt** — the specific prompt for this rework subtask
5. **Original subtask prompt** — the Phase 2 prompt for this section
6. **Original writing requirements** — `writing_requirements.md` from Phase 2

**Example:** If the original `writing_requirements.md` says "paragraphs should be 150–300 characters" but `rework_requirements.md` says "paragraphs should be at least 250 characters (prefer longer)", the rework requirement wins.

## How to Initialize Requirements for a New Project

When starting a new review project, create your first `writing_requirements.md` by working through these areas:

1. **Writing style** — Academic register, tone, causal language conventions
2. **Paragraph form** — Length range, density expectations, anti-fragmentation rules
3. **Output format** — Markdown allowed? Pure text? Section labels?
4. **Citation conventions** — Author-year vs. numbered? Language-specific rules?
5. **Citation discipline** — Max citations per point, fabrication prohibition, required citation handling
6. **Information gap handling** — What to do when a needed reference isn't in the pool
7. **Content constraints** — Domain-specific rules (neutral comparisons, terminology precision, etc.)
8. **Style reference** — Path to an exemplar document with specific sections to imitate

Use [templates/phase_2_writing/writing_requirements_template.md](../templates/phase_2_writing/writing_requirements_template.md) as your starting skeleton.

## How to Add a Rework Layer

When the first draft needs revision:

1. **Do NOT edit** the original `writing_requirements.md` or subtask prompts
2. Create a new `rework_requirements.md` using [templates/phase_4_rework/rework_requirements_template.md](../templates/phase_4_rework/rework_requirements_template.md)
3. In this file, specify:
   - Which files are format-only references vs. content sources
   - The rule priority hierarchy (copy and customize the cascade above)
   - Core rework objectives (what changed, what's the target state)
   - Any new formatting or structural constraints
   - Content discipline: "rewrite from task framework, don't patch old drafts"
4. Create rework subtask prompts that reference **both** the original writing requirements and the new rework requirements
5. The model reads all files and follows the priority cascade

## Practical Example: Two Rounds of Rework

```
project/
├── shared/
│   └── writing_requirements.md          ← V1, frozen after Phase 2
├── runs/
│   └── prompts/prompt_T1.md             ← original prompt, frozen
├── rework_1/
│   ├── rework_requirements.md           ← added constraints (title format, paragraph density)
│   ├── section_task_map.md              ← chapter-task binding for this rework
│   └── runs/prompts/prompt_T1_rework.md ← references both old + new requirements
└── rework_2/
    ├── rework_2_requirements.md         ← further constraints (term standardization)
    └── runs/prompts/prompt_T1_rework2.md ← references all three requirement files
```

Each rework layer is a self-contained directory. You can see exactly what was added at each stage by comparing directories.

## When to Consolidate

If you accumulate 4+ rework layers and the total requirements text exceeds ~3000 words, consider consolidating:

1. Archive all existing requirement files into a `history/` directory
2. Create a fresh `writing_requirements_v2.md` that merges all surviving rules
3. Reset the priority cascade with the new file as the base
4. Document what was consolidated and why

This should be rare — most reviews complete within 1–2 rework rounds.
