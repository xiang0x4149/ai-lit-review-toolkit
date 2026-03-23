# AI 辅助学术文献综述写作工具包

[English](README.md) | 中文

一套经过实战验证的方法论框架，用于借助大语言模型撰写学术文献综述。提炼自一个真实的中文综述写作项目，泛化为可复用的流程模板与文档。

## 核心设计理念

1. **规划与执行分离** — 用长上下文模型（如 Claude Opus 4.6）做结构规划（大纲分析、引文分配、子任务拆分），再用低幻觉模型（如 GPT-5.4）执行文本生成。不同模型擅长不同任务，不要让一个模型包办一切。

2. **引文纪律** — 每个写作子任务只能使用预分配的引文子集。缺失文献通过显式"缺口绕行策略"处理，绝不捏造。每个子任务强制输出 `self_check.md` 审计文件。

3. **加法式迭代** — 返工时只添加新需求文件，不修改已有提示词。旧文件冻结、新文件优先。保留完整版本历史，便于审计。

4. **插件式需求注入** — 写作风格、格式规则、引用体例作为独立文件注入模型上下文，而非硬编码到提示词中。每次迭代新增一个需求文件而非修改旧文件。

## 模型分工建议

| 阶段 | 推荐类型 | 示例 | 职责 |
|------|---------|------|------|
| 规划 | 长上下文 + 强推理 | Claude Opus 4.6 | 大纲审查、引文分配、子任务拆分、缺口分析 |
| 写作 | 低幻觉 + 强指令遵从 | GPT-5.4 | 按提示词生成正文、遵守引文纪律 |
| 风格化（可选） | 文字流畅型 | — | 仅做风格润色，须再过事实核查 |

> **注意：** 文字优美但事实准确性弱的模型（如部分 Gemini 变体）**不适合**最终文本生成。实践中，用 GPT-5.4 对其输出做一轮审查，会发现大量不严谨甚至错误的内容。这类模型可用于风格润色，但结果必须经严谨模型核查。

详见 [docs/model_recommendations.md](docs/model_recommendations.md)。

## 工作流概览

```
阶段 1：规划（长上下文模型）
  输入：大纲 + 引文池
  输出：子任务拆分方案、引文分配表、缺口分析
     │
     ▼
阶段 2：分割写作（指令遵从模型，逐子任务执行）
  输入：子任务提示词 + 分配引文 + 写作需求
  输出：output_draft.md + self_check.md（每子任务一份）
     │
     ▼
阶段 3：全文整合
  输入：所有子任务稿件
  输出：合并后的完整综述（标题统一、术语标准化、接缝平滑）
     │
     ▼
阶段 4：返工（按需，加法式迭代）
  输入：完整综述 + 新返工需求文件
  输出：修订后的子任务稿件 → 重新合并
```

## 快速上手

### 第 0 步：准备引文池

从 Zotero 导出 CSL-JSON 格式的引文数据。格式要求详见 [docs/citation_pool_format.md](docs/citation_pool_format.md)。

### 第 1 步：规划

将大纲和引文池交给规划模型，使用 [templates/phase_1_planning/planning_prompt.md](templates/phase_1_planning/planning_prompt.md) 作为提示词。模型将：
- 将综述拆分为写作子任务
- 为每个子任务分配引文子集
- 识别关键引文缺口

### 第 2 步：分割写作

为每个子任务创建提示词，参考 [templates/phase_2_writing/subtask_prompt_template.md](templates/phase_2_writing/subtask_prompt_template.md)。使用 [templates/phase_2_writing/writing_requirements_template.md](templates/phase_2_writing/writing_requirements_template.md) 组装写作需求。将每个子任务交给写作模型。

### 第 3 步：全文整合

使用 [templates/phase_3_integration/merge_prompt_template.md](templates/phase_3_integration/merge_prompt_template.md) 将所有子任务输出合并为完整综述。

### 第 4 步：返工（如需）

使用 [templates/phase_4_rework/rework_requirements_template.md](templates/phase_4_rework/rework_requirements_template.md) 创建 `rework_requirements.md`。新文件优先于原始需求。重新执行受影响的子任务，再合并。

## 目录结构

```
ai-lit-review-toolkit/
├── README.md                       # 英文说明
├── README_zh.md                    ← 你在这里
├── docs/
│   ├── methodology.md              # 方法论详解
│   ├── model_recommendations.md    # 模型选型指南
│   ├── citation_pool_format.md     # 引文数据格式规范
│   └── plugin_architecture.md      # 加法式迭代哲学
├── templates/
│   ├── phase_1_planning/           # 规划模型提示词
│   ├── phase_2_writing/            # 写作子任务模板
│   ├── phase_3_integration/        # 合并/组装模板
│   └── phase_4_rework/             # 返工迭代模板
├── examples/                       # 虚构主题的完整示例
└── scripts/
    └── extract_citations.py        # 引文子集提取工具
```

## 前提条件

- 一组 CSL-JSON 格式的引文数据（建议用 [Zotero](https://www.zotero.org/) 管理和导出）
- 一份综述大纲（至少到二级标题层次）
- 可选：重要文献的结构化阅读笔记（value notes）
- 至少两个 LLM 的访问权限：一个用于规划，一个用于写作

## 致谢与说明

本工具包方法论在一个真实的中文学术文献综述项目中开发并验证。工具包不包含任何领域专有内容，仅提供可复用的流程框架与文件模板。
