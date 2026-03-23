# Writing Task T{X}: {Section Title}

> **Model:** Use a low-hallucination, instruction-following model (e.g., GPT-5.4) for this task.
> **Entry point:** This file is the complete instruction set for one writing subtask.

## 1. Task Identity & Scope

- **Task ID**: T{X}
- **Batch**: {batch_number} ({parallel/sequential}, dependencies: {list or "none"})
- **Outline coverage**: {outline section numbers, e.g., "Chapter 2: Sections 2.1, 2.2, 2.3"}
- **Position in the review**: {e.g., "Conceptual foundation, after the introductory overview"}
- **Estimated paragraphs**: {N}–{M}
- **Estimated word count**: {N}–{M} characters/words

## 2. Content Requirements

<!-- Repeat the following block for each subsection covered by this task -->

### {Section Number} {Section Title}

- **Key points:**
  1. {Point 1}
  2. {Point 2}
  3. {Point 3}
- **Citation threads:** {Author1 et al., Year}, {Author2 & Author3, Year}
- **Estimated paragraphs for this subsection:** {N}

<!-- End repeated block -->

## 3. Assigned Citations

Citation file path: `shared/citations_T{X}.json` ({N} entries)

| Author-Year | Short Title | Has Value Notes |
|-------------|-------------|-----------------|
| {Author et al., Year} | {Abbreviated title} | {Yes/No} |
| {作者等, Year} | {缩写标题} | {Yes/No} |

**Citation gap handling:**

- **{Missing Reference, Year}** (not in citation pool): {Workaround strategy. E.g., "Use {Substitute Reference, Year} to indirectly address this point. {Substitute} reviews {Missing}'s argument in Section 3. Do not fabricate a citation for {Missing}."}

## 4. Writing Requirements

See `shared/writing_requirements.md` for the full specification. Key reminders:

- {Reminder 1, e.g., "Academic Chinese, large paragraphs (150–300 characters each), pure continuous text"}
- {Reminder 2, e.g., "Author-year citation system; `et al` without period in Chinese context"}
- {Reminder 3, e.g., "No citation fabrication; max 2 citations per reference point"}
- {Reminder 4, e.g., "All Chinese-language references in the assigned set must appear in the text"}
- {Reminder 5, e.g., "Conservative causal language: use 'related to', 'suggests', 'consistent with'"}

## 5. Style Reference

- **Exemplar document:** `{path_to_style_sample}`
- **Key section to imitate:** {e.g., "Section 2, paragraphs 5–12 (lines 26–33)"} — observe paragraph rhythm, citation density, and transition phrasing.
- **Low-sample warning:** With only one exemplar, imitate conservatively. Do not innovate on style.

## 6. Input Pointer Table

| Resource | Path |
|----------|------|
| Full outline | `{path}` |
| Writing requirements | `shared/writing_requirements.md` |
| Style exemplar | `{path}` |
| Assigned citations | `shared/citations_T{X}.json` |
| Value notes (if any) | See `value_note_file` field in each citation entry |

## 7. Output Specification

- **Output directory:** `runs/run_T{X}_{short_name}/`
- **Main file:** `output_draft.md`
  - Pure continuous paragraphs in the target language
  - Optional: one section label per paragraph top, e.g., `[2.1 Section Title]`
  - Paragraphs separated by blank lines
- **Self-check file:** `self_check.md`
  - Used citations list (author-year)
  - Unused citations list with reasons
  - Uncovered content points (if any)
  - Gap workarounds applied
  - Paragraph count

## 8. Submission Checklist

- [ ] Every citation comes from the assigned `citations_T{X}.json`
- [ ] No fabricated citations
- [ ] Required citations (especially any mandatory ones noted above) are included
- [ ] Output format matches specification (no prohibited formatting)
- [ ] Paragraph count is within the estimated range (±1)
- [ ] Causal language is conservative (no "proves", "causes", "determines")
- [ ] Text reads as continuous narrative, not paper-by-paper summary
- [ ] Gap citations handled per the specified workaround (not fabricated)
