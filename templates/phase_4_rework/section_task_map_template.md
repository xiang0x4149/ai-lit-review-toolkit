# Section–Task Map (rework_{N})

> This file binds review chapters to rework subtasks. It defines what each task is responsible for and in what order tasks should execute.

## Map

<!-- Fill in one row per rework subtask. Include reused sections that don't need rewriting. -->

| Section | Source | Title(s) | Task Type | Dependencies |
|---------|--------|----------|-----------|-------------|
| {e.g., "Chapters 1–2"} | {e.g., "`full_review_draft_v3.md`"} | {e.g., "一、概述, 二、框架"} | Reuse (no rewriting) | None |
| {e.g., "T3-rework"} | {e.g., "`rework_prompt_T3.md` + citations_T3"} | {e.g., "三、实证研究进展"} | Rewrite | None (independent) |
| {e.g., "T5-rework"} | {e.g., "`rework_prompt_T5.md` + citations_T5"} | {e.g., "四、研究不足"} | Rewrite | Depends on T3-rework |
| {e.g., "T6-rework"} | {e.g., "`rework_prompt_T6.md` + citations_T6"} | {e.g., "五、研究展望"} | Rewrite | Depends on T5-rework |
| {e.g., "T7-rework"} | {e.g., "`rework_prompt_T7.md` + citations_T7"} | {e.g., "摘要, 引言"} | Rewrite | Depends on T3/T5/T6 |
| {e.g., "Merge"} | {e.g., "`merge_prompt.md`"} | Full document | Assembly | All above |

## Execution Order

1. **Batch 1 (parallel):** {e.g., "T3-rework"}
2. **Batch 2 (after Batch 1):** {e.g., "T5-rework"}
3. **Batch 3 (after Batch 2):** {e.g., "T6-rework"}
4. **Batch 4 (after Batch 1–3):** {e.g., "T7-rework (needs all chapter outputs as context)"}
5. **Merge (after all):** Assemble all outputs + reused sections

## Reuse Rules

For sections marked "Reuse":
- Copy the text verbatim from the specified source file
- Do not modify content, only apply format corrections if needed during merge
- These sections are NOT regenerated in this rework round

## Notes

<!-- Any additional context about why certain sections are rewritten and others reused. -->

- {e.g., "Chapters 1–2 met the target format in v3 and received no revision feedback. They are reused as-is."}
- {e.g., "Chapters 3–5 had fragmented paragraphs and needed full rewrite to meet the new paragraph form requirements."}
