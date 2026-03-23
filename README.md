# AI Literature Review Toolkit

English | [中文](README_zh.md)

A battle-tested methodology framework for writing academic literature reviews with large language models. Extracted from a real Chinese-language review writing project, generalized into reusable templates and documentation.

## Core Design Principles

1. **Planning/Execution Separation** — Use a long-context model (e.g., Claude Opus 4.6) for structural planning (outline analysis, citation assignment, subtask splitting), then a low-hallucination model (e.g., GPT-5.4) for text generation. Different models excel at different tasks; don't force one model to do everything.

2. **Citation Discipline** — Every writing subtask receives a pre-assigned citation subset. The writing model may only cite from this subset. Missing references are handled through explicit gap-bridging strategies, never fabrication. Every subtask outputs a `self_check.md` audit trail.

3. **Additive Iteration** — When rework is needed, add new requirement files instead of modifying existing prompts. Old files stay frozen; new files take priority. This preserves version history and makes auditing straightforward.

4. **Plugin-Style Requirements Injection** — Writing style, formatting rules, and citation conventions are injected as separate files into the model's context, not hardcoded into prompts. Each iteration adds a new requirements file rather than editing the old one.

## Model Recommendations

| Phase | Recommended Type | Example | Role |
|-------|-----------------|---------|------|
| Planning | Long-context, strong reasoning | Claude Opus 4.6 | Outline review, citation assignment, subtask splitting, gap analysis |
| Writing | Low hallucination, instruction-following | GPT-5.4 | Generate text per prompt, obey citation discipline |
| Stylization (optional) | Fluent writing | — | Style polish only; must re-verify facts afterward |

> **Warning:** Models that produce beautiful prose but weak factual accuracy (e.g., some Gemini variants) should NOT be used for final text generation. In practice, a single GPT-5.4 review pass reveals numerous inaccuracies and unsupported claims in such outputs. These models can be useful for stylistic polishing, but the result must be fact-checked by a more rigorous model.

See [docs/model_recommendations.md](docs/model_recommendations.md) for details.

## Workflow Overview

```
Phase 1: PLANNING (long-context model)
  Input:  outline + citation pool(s)
  Output: subtask split, citation assignments, gap analysis
     │
     ▼
Phase 2: SPLIT WRITING (instruction-following model, per subtask)
  Input:  subtask prompt + assigned citations + writing requirements
  Output: output_draft.md + self_check.md (per subtask)
     │
     ▼
Phase 3: INTEGRATION
  Input:  all subtask drafts
  Output: merged full review (title unification, term standardization, junction smoothing)
     │
     ▼
Phase 4: REWORK (if needed, additive iteration)
  Input:  full review + new rework requirements file
  Output: revised subtask drafts → re-merge
```

## Quick Start

### Step 0: Prepare Your Citation Pool

Export your references from Zotero as CSL-JSON. See [docs/citation_pool_format.md](docs/citation_pool_format.md) for the expected format.

### Step 1: Planning

Feed your outline and citation pool(s) to the planning model using [templates/phase_1_planning/planning_prompt.md](templates/phase_1_planning/planning_prompt.md). The model will:
- Split the review into subtasks
- Assign citation subsets to each subtask
- Identify critical citation gaps

### Step 2: Split Writing

For each subtask, create a prompt using [templates/phase_2_writing/subtask_prompt_template.md](templates/phase_2_writing/subtask_prompt_template.md). Assemble your writing requirements using [templates/phase_2_writing/writing_requirements_template.md](templates/phase_2_writing/writing_requirements_template.md). Feed each subtask to the writing model.

### Step 3: Integration

Merge all subtask outputs into a full review using [templates/phase_3_integration/merge_prompt_template.md](templates/phase_3_integration/merge_prompt_template.md).

### Step 4: Rework (if needed)

Create a `rework_requirements.md` using [templates/phase_4_rework/rework_requirements_template.md](templates/phase_4_rework/rework_requirements_template.md). This file takes priority over original requirements. Re-run affected subtasks, then re-merge.

## Repository Structure

```
ai-lit-review-toolkit/
├── README.md                       ← You are here
├── docs/
│   ├── methodology.md              # Why this workflow works
│   ├── model_recommendations.md    # Model selection guide
│   ├── citation_pool_format.md     # Citation data format spec
│   └── plugin_architecture.md      # Additive iteration philosophy
├── templates/
│   ├── phase_1_planning/           # Planning model prompts
│   ├── phase_2_writing/            # Writing subtask templates
│   ├── phase_3_integration/        # Merge/assembly templates
│   └── phase_4_rework/             # Rework iteration templates
├── examples/                       # Worked example with fictional topic
└── scripts/
    └── extract_citations.py        # Citation subset extraction utility
```

## Prerequisites

- A set of references exported as CSL-JSON (recommended: manage with [Zotero](https://www.zotero.org/))
- A review outline (at least two levels of headings)
- Optional: structured reading notes ("value notes") for key papers
- Access to at least two LLMs: one for planning, one for writing

## Acknowledgments

This toolkit's methodology was developed and validated during a real Chinese-language academic literature review project. The toolkit contains no domain-specific content — only the reusable process framework and file templates.
