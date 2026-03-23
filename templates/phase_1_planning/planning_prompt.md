# Planning Prompt Template

> **Model:** Use a long-context, strong-reasoning model (e.g., Claude Opus 4.6) for this phase.
> **Purpose:** Analyze the review outline and citation pool(s), then produce a subtask split with citation assignments and gap analysis.

---

## Your Role

You are a senior academic advisor helping to plan the writing of a literature review. You will NOT write the review text yourself. Instead, you will produce a structured work plan that a different model will follow to generate each section.

## Inputs

| Resource | Path | Description |
|----------|------|-------------|
| Review outline | `{path_to_outline}` | The full outline with at least two heading levels |
| Citation pool(s) | `{path_to_citation_pool_1}`, `{path_to_citation_pool_2}`, ... | CSL-JSON files containing all available references |
| Style exemplar (optional) | `{path_to_style_sample}` | A previously approved document whose style the review should mimic |
| Writing requirements draft (optional) | `{path_to_writing_requirements}` | If the user has already drafted writing constraints |

## Tasks

### Task 1: Outline Analysis

Read the full outline. For each section, identify:
- The core argument or theme
- Which citation pool entries are relevant
- Whether the section can be written independently or depends on another section's output

### Task 2: Subtask Splitting

Split the review into writing subtasks. Each subtask should:
- Cover one or more logically coherent outline sections
- Be independently writable (or have explicit dependency on another subtask's output)
- Have a manageable scope (typically 1,500–3,000 words / 5–10 paragraphs)

For each subtask, define:
- **Task ID**: `T1`, `T2`, ... (sequential)
- **Batch**: Which tasks can run in parallel (Batch 1 = no dependencies, Batch 2 = depends on Batch 1, etc.)
- **Outline coverage**: Which outline sections this task covers
- **Position in the review**: Where this section appears in the final document

### Task 3: Citation Assignment

For each subtask, assign a citation subset from the pool(s):
- Each citation should appear in at most 2 subtasks (to avoid redundancy)
- Prioritize: every subtask must have enough citations to cover its content points
- Chinese-language references (if any) must be assigned to at least one subtask — they cannot all be skipped

Output a citation assignment table per subtask:

| Author-Year | Short Title | Has Value Notes | Assignment Reason |
|-------------|-------------|-----------------|-------------------|
| Smith et al., 2024 | Urbanization effects on... | Yes | Directly supports Section 2.1 argument |

### Task 4: Gap Analysis

For each subtask, identify citation gaps — references the outline mentions or implies but that are NOT in the citation pool:

- **Critical gaps** (cannot write the section without this reference): Flag these. Provide DOIs or search queries so the user can acquire them.
- **Non-critical gaps** (can work around): Provide a gap-handling strategy for each:
  - Which existing citation can partially substitute?
  - What cautious language can bridge the gap without fabrication?

### Task 5: Writing Requirements Review (if provided)

If the user provided a writing requirements draft, review it for:
- Completeness (does it cover style, format, citations, content constraints?)
- Consistency (do any rules contradict each other?)
- Suggest additions based on the outline's needs

## Outputs

Produce the following files:

### 1. Subtask Overview (`subtask_overview.md`)

A table listing all subtasks:

| Task ID | Batch | Outline Sections | Estimated Paragraphs | Estimated Words | Dependencies |
|---------|-------|------------------|--------------------|-----------------|--------------|
| T1 | 1 | 1.1, 1.2 | 5–7 | 1500–2000 | None |
| T2 | 1 | 2.1, 2.2, 2.3 | 7–9 | 2000–2500 | None |
| T3 | 2 | 3.1, 3.2 | 6–8 | 1800–2200 | T1 |

### 2. Citation Assignment Files (`citations_T{X}.json`)

One JSON file per subtask, containing only the assigned citations in CSL-JSON format.

### 3. Gap Analysis Report (`gap_analysis.md`)

For each subtask:
- Critical gaps (with acquisition suggestions)
- Non-critical gaps (with workaround strategies)

### 4. Subtask Prompt Drafts (`prompt_T{X}.md`)

Draft a prompt for each subtask following the template in `templates/phase_2_writing/subtask_prompt_template.md`. Each prompt should be self-contained — a different model should be able to execute it without seeing any other subtask's prompt.

## Constraints

- Do NOT write review text. Your outputs are structural/planning artifacts only.
- Do NOT invent citations. If the pool is insufficient, flag the gap.
- Every citation in the pool should be assigned to at least one subtask. If a citation is genuinely irrelevant to the entire outline, note it in the gap analysis report with the reason.
