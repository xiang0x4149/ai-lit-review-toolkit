# Model Recommendations

This guide helps you choose models for each phase of the workflow. Specific model names are examples as of early 2026 — the principles behind the recommendations are more durable than any particular model version.

## Planning Phase

**Requirements:** Long context window, strong structured reasoning, ability to hold an entire outline + citation pool simultaneously.

**Recommended:** Claude Opus 4.6 or comparable long-context reasoning model.

**Tasks:**
- Analyze the review outline for logical flow and coverage
- Distribute citations across subtasks, ensuring each section has adequate support
- Identify critical citation gaps (references the outline needs but the pool lacks)
- Generate subtask prompts with content requirements, citation assignments, and gap-handling strategies
- Determine subtask dependencies and batching (which tasks can run in parallel)

**Why this type:** Planning requires holding 50–200 pages of context (outline + multiple citation pools + prior drafts) and making global structural decisions. Models with large context windows and strong reasoning handle this well.

## Writing Phase

**Requirements:** Low hallucination rate, strong instruction following, citation fidelity (uses exactly and only what's assigned).

**Recommended:** GPT-5.4 or comparable instruction-following model.

**Tasks:**
- Generate academic prose following the subtask prompt
- Adhere to all formatting constraints (paragraph length, no Markdown, citation style)
- Use only assigned citations — no fabrication, no borrowing from unassigned pools
- Produce self-check reports documenting citation usage and content coverage

**Why this type:** Writing subtasks are highly constrained (specific citations, specific format, specific content points). Models optimized for instruction following and factual grounding produce more reliable output. The subtask is self-contained and doesn't require a massive context window.

## Stylization (Optional, Use With Caution)

**When:** After the main draft is complete, you may want to polish the prose style.

**Caution:** Some models (e.g., certain Gemini variants) produce beautifully fluent text but introduce factual inaccuracies, unsupported claims, or subtle citation misattributions. In practice, running a GPT-5.4 review pass on Gemini-stylized output reveals numerous issues that require correction.

**If you use a stylization model:**
1. Run it on the completed draft as a separate pass
2. Constrain it to style-only changes (no adding/removing citations, no changing factual claims)
3. **Mandatory:** Re-verify the stylized output with a rigorous model before finalizing

**Recommendation:** Skip the stylization step unless you have a specific style problem. The writing model, guided by a good style exemplar, usually produces adequate prose.

## Anti-Patterns

| Don't Do This | Why Not | Do This Instead |
|---------------|---------|-----------------|
| Let the writing model pick citations from the full pool | It may cherry-pick convenient but irrelevant references, or miss critical ones | Pre-assign citation subsets during planning |
| Use one model for both planning and writing in one session | Context pollution — planning context interferes with writing constraints | Separate sessions: planning outputs files, writing consumes them |
| Use a "creative" model for final text without fact-checking | Beautiful prose + fabricated claims = a retraction waiting to happen | Use a rigorous model for text generation; optionally polish style afterward with verification |
| Skip the self-check output | You lose the audit trail; errors hide until advisor review | Always require self_check.md alongside every draft |
