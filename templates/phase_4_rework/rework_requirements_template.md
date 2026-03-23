# Rework Requirements (rework_{N})

> This file defines the additional constraints for rework round {N}.
> It does NOT replace the original `writing_requirements.md` — it layers on top with higher priority.
> Create one such file per rework round. Never edit older requirement files.

---

## 1. File Roles & Boundaries

<!-- Clarify which existing files are content sources vs. format-only references. -->

- `full_review_draft.md` (and any prior versions): **format reference only**, not a content source. Use these only to observe the target layout, title hierarchy, and paragraph form. Do not extract facts, arguments, or sentences from them.
- `full_review_draft_v{latest}.md`: Use to identify the **target format state** (what the output should look like structurally).
- The original writing subtask prompts and citation assignments remain the **content authority** for what each section should cover.

## 2. Rule Priority Hierarchy

This rework round follows this priority order (highest first):

1. Current conversation instructions from the user
2. **This file** (`rework_requirements.md`)
3. `section_task_map.md` (chapter-task binding for this rework)
4. Rework subtask prompts (`rework_{N}/runs/prompts/prompt_T*.md`)
5. Original Phase 2 subtask prompts (`phase_2/.../prompt_T*.md`)
6. Original `writing_requirements.md`

If any earlier file's requirements conflict with this file, **this file wins**.

## 3. Core Rework Objectives

<!-- State what this rework round is trying to achieve. Be specific. -->

- {e.g., "Rewrite chapters 3–5 to consolidate fragmented short paragraphs into large narrative blocks"}
- {e.g., "Preserve chapter framework and citation assignments, but regenerate all prose"}
- {e.g., "Bring paragraph form closer to the target state shown in `full_review_draft_v3.md`"}
- The fundamental principle: **rewrite from the task framework, do not patch old drafts.**

## 4. Title & Structure Requirements

<!-- Define the heading hierarchy for this rework round. -->

- Maximum heading levels allowed: {e.g., "2 levels"}
- Level 1 format: {e.g., "`一、` prefix"}
- Level 2 format: {e.g., "`1. ` prefix"}
- Special titles: {e.g., "`Abstract` and `Introduction` as standalone Level 1"}
- Chapters that should have NO Level 2 headings: {e.g., "Chapters 3, 4, 5 — only Level 1 + long paragraphs"}
- Prohibited: {e.g., "No Level 3+ headings, no `[1.1 ...]` labels, no `3.1.1` notation, no Markdown `##` headers"}

## 5. Layout & Punctuation Requirements

- {e.g., "No Markdown formatting in final text (no lists, bold, italics, code blocks)"}
- {e.g., "Quotation marks: Chinese full-width `""` only"}
- {e.g., "No manual spaces between numbers/English and Chinese characters"}
- {e.g., "No English double quotes `\"...\"`"}

## 6. Paragraph Form Requirements

<!-- Define how paragraphs should be shaped in this rework round. -->

- {e.g., "Prefer long over short ('宁长勿短'): merge two-paragraph content into one where the topic is coherent"}
- {e.g., "Each paragraph should be a complete, self-contained academic narrative unit"}
- {e.g., "Adjacent paragraphs must have natural logical transitions"}
- {e.g., "No bullet-point style, no note-style, no one-sentence paragraphs"}

## 7. Content Discipline

- Content sources for rework: the original task framework, original subtask prompts, assigned citations, and dependency files.
- **Do NOT extract** facts, arguments, chapter arrangements, or ready-made expressions from prior full draft files.
- **Do NOT treat** sentences from old drafts as must-preserve items.
- If you need to determine what a section should cover, consult the original Phase 2 subtask prompt and assigned citations — not the old draft text.

## 8. Output Discipline

- Each rework subtask processes only the titles and content assigned to it in `section_task_map.md`.
- Do not handle full-document term standardization in subtask phase — that is reserved for the merge phase.
- Subtask output must be merge-ready prose. No meta-commentary, no execution logs in the output text.
