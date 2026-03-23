# Writing Requirements (V1)

> This file defines the writing constraints for all subtasks in this review project.
> Fill in each section according to your project's needs. Delete the `<!-- instructions -->` comments when done.
> This file is frozen after Phase 2 completes. Future changes go into a separate `rework_requirements.md`.

---

## 1. Writing Style

<!-- Define the overall tone and register. Examples:
     - "Modular, high-density, fact-supported academic Chinese"
     - "Formal academic English, third-person, passive voice preferred"
     Specify causal language rules: which causal expressions are allowed vs. prohibited. -->

- Language: {target language}
- Register: {e.g., "academic, objective, conservative"}
- Causal language:
  - Allowed: {e.g., "related to", "suggests", "consistent with", "may", "appears to"}
  - Prohibited: {e.g., "causes", "proves", "determines", "demonstrates that"}
- Narrative approach: continuous thematic narrative, NOT paper-by-paper summary

## 2. Paragraph Form

<!-- Define paragraph length expectations and anti-fragmentation rules. -->

- Target paragraph length: {e.g., "150–300 Chinese characters" or "100–200 English words"}
- Anti-fragmentation: {e.g., "No paragraphs shorter than 2 sentences. Prefer merging related points into one dense paragraph over splitting into many short ones."}
- Transitions: adjacent paragraphs should have logical connective flow

## 3. Output Format

<!-- Define what formatting is allowed in the output text. -->

- {e.g., "Pure continuous text. No Markdown formatting (no lists, bold, italics, headers)."}
- Allowed structural markers: {e.g., "One section label per paragraph: `[2.1 Section Title]`" or "None"}
- Paragraph separation: {e.g., "Blank lines between paragraphs"}

## 4. Citation Conventions

<!-- Define the citation style. Must match your target journal/institution requirements. -->

- Citation system: {e.g., "Author-year" or "Numbered"}
- English references: {e.g., "`(Author et al., 2020)` or `Author et al. (2020)`. Note: `et al` without period."}
- Chinese references: {e.g., "`(作者等, 2020)` or `作者等 (2020)`. Use '与'/'和', not '&'."}
- Two-author English: {e.g., "`(Author1 & Author2, 2020)` or `Author1 and Author2 (2020)`"}
- Multi-source citation: {e.g., "`(Author1 et al., 2020; Author2 & Author3, 2019)` — semicolon separated, chronological"}

## 5. Citation Discipline

<!-- These rules prevent citation fabrication and ensure accountability. -->

- **No fabricated citations.** Every citation must come from the assigned `citations_T{X}.json` file. References not in the assigned file must not be cited.
- **Max citations per point:** {e.g., "2 per reference point. If more support is needed, split into traceable per-sentence citations."}
- **Mandatory citations:** {e.g., "If Chinese-language references are in the assigned set, they must appear in the text."}
- **Citation quality:** Each citation should demonstrate understanding of the referenced work, not just list author-year mechanically.

## 6. Information Gap Handling

<!-- What to do when the outline needs a reference that isn't in the citation pool. -->

- Do not fabricate or hard-fill. Use cautious language: {e.g., "'existing research suggests', 'may', 'pending further verification'"}
- Each subtask prompt specifies per-gap workaround strategies. Follow those instructions.
- The final text should not read as "missing references" to the reader, but the self-check file must document all gaps.

## 7. Content Constraints

<!-- Domain-specific rules about what to write and what to avoid. -->

- {e.g., "Framework comparisons must be neutral — do not favor one over another"}
- {e.g., "Do not equate pattern X with process Y — these are related but distinct concepts"}
- {e.g., "Advisor rule: if uncertain about a claim, omit it rather than speculate"}

## 8. Style Reference & Low-Sample Learning

<!-- Point to the exemplar document the writing model should imitate. -->

- **Exemplar document:** `{path}`
- **Key section:** {e.g., "Section 2.2, lines 26–33"}
- **What to extract:** paragraph rhythm, citation density, transition phrasing
- **Low-sample warning:** With only one exemplar, the writing model should imitate conservatively. If uncertain whether a phrasing fits the style, default to the exemplar's patterns rather than innovating.
