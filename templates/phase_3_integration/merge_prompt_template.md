# Merge Prompt Template

> **Purpose:** Assemble all subtask drafts into a single, coherent full review document.
> **Model:** Either the planning model (for structural judgment) or the writing model (for text-level smoothing). Choose based on whether the merge primarily needs structural decisions or prose polishing.

## Inputs

| Resource | Path | Description |
|----------|------|-------------|
| Subtask drafts | `runs/run_T{1}_{name}/output_draft.md`, `runs/run_T{2}_{name}/output_draft.md`, ... | All completed subtask outputs, in order |
| Self-check files | `runs/run_T{1}_{name}/self_check.md`, ... | For cross-checking citation coverage |
| Writing requirements | `shared/writing_requirements.md` | Format and style reference |
| Full outline | `{path_to_outline}` | For verifying structural completeness |

## Assembly Order

<!-- Define the exact concatenation order of subtask outputs. -->

1. {e.g., "T7 (Abstract + Introduction)"}
2. {e.g., "T1 (Chapter 1: Overview)"}
3. {e.g., "T2 (Chapter 2: Framework)"}
4. {e.g., "T3 (Chapter 3: Empirical Evidence)"}
5. {e.g., "T5 (Chapter 4: Challenges)"}
6. {e.g., "T6 (Chapter 5: Outlook)"}

## Merge Tasks

### 1. Title Unification

Ensure all section titles follow the prescribed format:

<!-- Define your title hierarchy. Example: -->
- Level 1: {e.g., "`一、` prefix" or "`1.` prefix"}
- Level 2: {e.g., "`1. ` prefix" or "`1.1 ` prefix"}
- Special titles: {e.g., "`Abstract` and `Introduction` are standalone Level 1 titles"}
- Prohibited: {e.g., "No Level 3+ headings, no Markdown `#` headers, no bracket labels `[...]`"}

Prescribed title list (the merged document must contain exactly these titles, in order):

1. {Title 1}
2. {Title 2}
3. ...

### 2. Term Standardization

<!-- Define how specialized terms should be standardized across the full document. -->

- First occurrence of each key term should include the English equivalent in parentheses: {e.g., "`替代(replacement)`"}
- Subsequent occurrences: target language only
- Track first-appearance positions across the entire merged document, not per-subtask

Key terms to standardize:

| Term ({language}) | First-occurrence format | Subsequent format |
|-------------------|------------------------|-------------------|
| {Term 1} | {e.g., "替代(replacement)"} | {e.g., "替代"} |
| {Term 2} | {e.g., "周转(turnover)"} | {e.g., "周转"} |

### 3. Format Cleanup

- Remove all Markdown formatting if prohibited by writing requirements
- Unify quotation marks: {e.g., "Chinese full-width `""` only; no English double quotes"}
- Remove section label tags if they were used for navigation only: {e.g., "Remove all `[1.1 ...]` labels"}
- {e.g., "No manual spaces between numbers/English and Chinese characters"}

### 4. Junction Smoothing

At the boundaries between subtask outputs:
- Check that the last paragraph of subtask N and the first paragraph of subtask N+1 have logical flow
- Add or adjust transition sentences if needed
- Do NOT rewrite content — only smooth the seams

### 5. Cross-Check

- Verify every section in the outline is covered in the merged document
- Compare self-check files across subtasks: are any citations used in multiple subtasks? (acceptable if ≤2 subtasks)
- Are any assigned citations completely unused across all subtasks? Note them.

## Output

- **Main file:** `full_review_draft.md` — the complete merged review
- **Merge notes:** `merge_notes.md` — document every decision made during merge:
  - Deduplication actions (if any)
  - Junction transitions added
  - Term standardization positions
  - Format corrections applied
  - Any issues discovered during cross-check
