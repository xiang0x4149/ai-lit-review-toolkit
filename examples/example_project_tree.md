# Example Project Directory Tree

This shows the complete directory structure of a review project after all 4 phases, using the "Urban Greenspace and Mental Health" example.

```
my-greenspace-review/
│
├── inputs/
│   ├── outline.md                              # 综述大纲
│   ├── 开题报告_最终版.md                        # 风格范本
│   ├── citation_pool_main.json                  # 主引文池（CSL-JSON）
│   ├── citation_pool_supplement.json            # 补充引文池
│   └── value_notes/                             # 阅读笔记（可选）
│       └── doi_10.1016_j.healthplace.2021.009012.json
│
├── shared/
│   ├── writing_requirements.md                  # V1 写作需求（Phase 2 后冻结）
│   ├── citations_T1.json                        # T1 分配引文
│   ├── citations_T2.json                        # T2 分配引文
│   └── citations_T3.json                        # T3 分配引文
│
├── runs/                                        # Phase 2 写作输出
│   ├── prompts/
│   │   ├── prompt_T1_greenspace_concepts.md
│   │   ├── prompt_T2_mechanisms.md
│   │   ├── prompt_T3_evidence.md
│   │   └── prompt_T4_intro_abstract.md
│   ├── run_T1_greenspace_concepts/
│   │   ├── output_draft.md
│   │   └── self_check.md
│   ├── run_T2_mechanisms/
│   │   ├── output_draft.md
│   │   └── self_check.md
│   ├── run_T3_evidence/
│   │   ├── output_draft.md
│   │   └── self_check.md
│   └── run_T4_intro_abstract/
│       ├── output_draft.md
│       └── self_check.md
│
├── integration/                                 # Phase 3 整合输出
│   ├── merge_prompt.md
│   ├── full_review_draft.md                     # 首版完整综述
│   └── merge_notes.md                           # 合并决策记录
│
└── rework_1/                                    # Phase 4 返工（第一轮）
    ├── rework_requirements.md                   # 本轮返工需求（新增文件）
    ├── section_task_map.md                      # 章节-任务映射
    ├── citation_pool_support_check.md           # 引文支撑检查
    ├── runs/
    │   ├── prompts/
    │   │   ├── prompt_T3_evidence_rework.md
    │   │   └── prompt_merge_rework.md
    │   ├── run_T3_evidence_rework/
    │   │   ├── output_draft.md
    │   │   └── self_check.md
    │   └── run_merge_rework/
    │       ├── output_draft.md                  # 合并后的完整综述 v2
    │       └── merge_notes.md
    └── full_review_draft_v2.md                  # 最终输出
```

## Key Observations

1. **`inputs/`** is read-only after project start — source materials never change.
2. **`shared/`** is frozen after Phase 2 — citation assignments and writing requirements don't change.
3. **`runs/`** contains one directory per subtask, each with exactly `output_draft.md` + `self_check.md`.
4. **`rework_1/`** is a self-contained layer — it has its own `runs/`, its own prompts, and its own requirements file. It does NOT modify anything in `shared/` or the original `runs/`.
5. A second rework round would create `rework_2/` alongside `rework_1/`, not inside it.
