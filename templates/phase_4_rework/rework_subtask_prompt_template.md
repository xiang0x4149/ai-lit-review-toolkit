# Rework Task T{X}-rework: {Section Title}

> **Model:** Use the same instruction-following model as Phase 2 (e.g., GPT-5.4).
> **Key difference from Phase 2:** This task references both original requirements AND rework requirements.

## 0. Usage

- Default working directory: the rework round's root directory.
- All paths in this file are relative to that directory.

## 1. Task Positioning

- This task regenerates {e.g., "Chapter 3"} in its entirety. It is NOT a patch on the old draft.
- Old draft files are format references only, not content sources.
- Rule priority: `./rework_requirements.md` > `./section_task_map.md` > this file > `{path_to_original_prompt}` > `shared/writing_requirements.md`
- {Any task-specific positioning notes, e.g., "This chapter is now positioned as empirical evidence review, not a methods survey."}

## 2. Content Focus

<!-- Specify what this rework subtask should emphasize, de-emphasize, or change compared to the original. -->

- {e.g., "Focus on X and Y as main threads"}
- {e.g., "Topic Z should only be briefly mentioned when directly relevant, not expanded"}
- {e.g., "Advisor instruction: 'Do not write about things you are not sure about'"}

## 3. Required Reading

| Type | Path | Purpose |
|------|------|---------|
| Rework requirements | `./rework_requirements.md` | Format and layout constraints for this round |
| Section-task map | `./section_task_map.md` | Confirm this task's title coverage and output position |
| Original subtask prompt | `{path_to_original_prompt_TX}` | Background on content requirements (lower priority) |
| Original writing requirements | `shared/writing_requirements.md` | Stable writing constraints; rework requirements override if conflict |
| Assigned citations (primary) | `shared/citations_T{X}.json` | Main citation pool for this section |
| Assigned citations (supplementary) | `shared/citations_T{Y}.json` | Additional citations, use as needed |
| Target format sample | `{path_to_target_draft}` | Observe target format state only |
| Citation support analysis (optional) | `./citation_pool_support_check.md` | Understand citation pool's coverage and recommended approaches |

## 4. Output Target

- Regenerate all prose for this section ({N} subsections).
- Organize as {e.g., "'one paragraph per case cluster' — not a single ultra-dense paragraph with many citations"}.
- Paragraphs should be complete academic narratives with natural logical flow between them.
- Do NOT extract content from prior draft files.

## 5. Required Titles

<!-- List the exact titles this task must output. -->

- `{e.g., "三、实证研究进展"}`
- `{e.g., "1. 主要研究发现"}`
- `{e.g., "2. 影响因素与争议"}`
- ...

## 6. Per-Subsection Writing Points

### {Subsection Number} {Subsection Title} (estimated {N} paragraphs)

- {Point 1}
- {Point 2}
- {Point 3}
- Key citations: {Author1 et al., Year}, {Author2 & Author3, Year}

<!-- Repeat for each subsection -->

## 7. Output Location

- Main file: `./runs/run_T{X}_{name}/output_draft.md`
- Self-check file: `./runs/run_T{X}_{name}/self_check.md`

## 8. Self-Check Checklist

- [ ] Only assigned citations used
- [ ] Content focus matches Section 2 instructions
- [ ] No independent methodology survey paragraphs (methods woven into narrative)
- [ ] Paragraphs organized per output target instructions
- [ ] No content extracted from old draft files
- [ ] Only prescribed titles used, in correct format
- [ ] {e.g., "Distinguished 'observational evidence' from 'experimental evidence' in Section 3.2"}
