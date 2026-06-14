---
project: skillmark
type: moc
created: 2026-05-28
---

# skillmark — 项目主页

> Agent Skills 数字水印版权保护 — 多通道鲁棒水印框架
> 核心目标: 构建可检测、抗改写、不影响 Agent 任务完成质量的 Skill 水印方案

## 入口导航

| 页面 | 内容 |
|------|------|
| [[Reading-Notes\|精读笔记]] | 75 篇结构化论文笔记，Dataview 按分类自动索引 |
| [[Research-Log\|研究日志]] | 按日期组织的检索、实验、决策记录 |
| [[Synthesis\|综合页面]] | 算法全景、攻击方法、文献综述等跨论文整合 |
| [[Paper-Index\|论文索引]] | 35 篇论文标注（P0/P1/P2 + status + tags） |

## 笔记统计

```dataview
TABLE length(rows) AS "笔记数"
FROM "10-Reading-Notes"
WHERE project = "skillmark"
GROUP BY "Total" AS 类别
```

## 研究概览

Agent Skills（如 Claude Code Skills、ChatGPT GPTs）是 LLM Agent 的核心组件，封装了 instruction、metadata、scripts、resources 及 agent behavior。目前该领域无专门的版权保护机制。skillmark 旨在填补这一空白。

### 核心研究问题

1. **Skill 水印的定义与威胁模型**: 什么构成"好"的 Skill 水印？攻击者有哪些专门针对 Skill 的攻击手段？
2. **多通道水印机制**: 如何利用 Skill 的多模态特性（NL instruction + 代码 scripts + 结构化 metadata）设计互补的水印通道？
3. **保真度约束**: 水印不能影响 Agent 的任务完成质量，如何在鲁棒性和保真度之间取得平衡？
4. **Benchmark 构建**: 首个 Agent Skill Watermark Benchmark，覆盖不同攻击模型和 Skill 类型。

### 研究空白确认

经 5-Round 系统检索，**Agent Skill Watermark 确认为真实研究空白**：
- 无直接匹配 "agent skill watermark" / "skill watermark" 的论文
- "Prompt watermark" 仅覆盖 NLP prompt，未考虑 Skill 多组件复合结构
- 最接近的工作为 Visual Prompt 水印 (Ren et al., 2024)

> 详见 [[2026-05-22-domain-init]] 和 [[2026-05-22-literature-search]]

## 多通道水印架构

```
                    ┌─────────────────────┐
                    │   Original Skill    │
                    └────────┬────────────┘
                             │
              ┌──────────────┼──────────────┐
              ▼              ▼              ▼
        ┌──────────┐  ┌──────────┐  ┌──────────┐
        │ Channel A│  │ Channel B│  │ Channel C│
        │  (Text)  │  │  (Code)  │  │ (Struct) │
        │ SemStamp │  │ CodeMark │  │ Schema   │
        └────┬─────┘  └────┬─────┘  └────┬─────┘
             │              │              │
             ▼              ▼              ▼
        ┌──────────────────────────────────────┐
        │       Multi-Channel Encoder          │
        │   (交叉验证 + 冗余编码)               │
        └────────────────┬─────────────────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Watermarked     │
                │    Skill        │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │   Detector      │
                │ (单通道可用 +    │
                │  交叉验证增强)   │
                └─────────────────┘
```

## Threat Model

| 攻击类型 | 描述 | 影响的通道 |
|----------|------|------------|
| T1: 指令改写 | 用 LLM 改写 SKILL.md 文本 | Channel A (文本) |
| T2: 代码混淆 | 重命名变量、打乱结构 | Channel B (代码) |
| T3: Metadata 剥离 | 删除/修改 name/description 等 | Channel C (结构) |
| T4: 组件重组 | 替换部分 scripts 或 instruction | Channel A+B |
| T5: Skill 拼接 | 合并多个 Skill，隐藏来源 | All |
| T6: 模型蒸馏/fine-tune | 将 Skill 知识蒸馏到模型中 | All |

## 评估指标

1. **检测率**: 无攻击下正确检测水印的概率
2. **抗攻击鲁棒性**: T1-T6 攻击下的检测率保持
3. **任务保真度**: 水印嵌入后 Agent 任务完成质量的变化 (Δ-Accuracy)
4. **误检率 (FPR)**: 未加水印 Skill 被误判的概率
5. **通道贡献度**: 各通道在水印检测中的信息贡献（消融实验）

## 可用数据集 & Baseline

### Channel A — 文本水印
| 数据集 | 规模 | 用途 |
|--------|------|------|
| C4 RealNewsLike | 500+ prompts/次 | 主流水印评测 |
| Wikitext-103 | 100M tokens | 跨域评测 |
| WaterBench (ACL 2024) | 9 任务, 5 类别 | 首个水印 Benchmark |

### Channel B — 代码水印
| 数据集 | 语言 | 用途 |
|--------|------|------|
| HumanEval | Python, 164 题 | 代码正确性 (pass@k) |
| MBPP | Python, ~1000 题 | 跨语言评测 |
| CodeWMBench (2025) | 多语言 | 首个代码水印评测平台 |

### Channel C — Agent Skill 数据集
| 数据集 | 规模 | 用途 |
|--------|------|------|
| SkillNet (2026) | 200K+ skills | 最大 Skill 仓库 |
| Claude Marketplace (Ling 2026) | 40,285 skills | 实证分析 |
| ClawHub (SkillProbe 2026) | 2,500 skills | 安全审计标注 |
| AgentIF (NeurIPS 2025) | 707 指令 | 最接近 Skill instruction |

### 开源 Baseline

| 方法 | 论文 | 代码 |
|------|------|------|
| KGW | ICML 2023 | 多 GitHub fork (MIT) |
| SemStamp | NAACL 2024 | github.com/abehou/SemStamp |
| SynthID-Text | Nature 2024 | PyPI `synthid-text` (Apache 2.0) |
| Codable WM | ICLR 2024 | github.com/lancopku/codable-watermarking-for-llm |
| WaterBench | ACL 2024 | github.com/THU-KEG/WaterBench |

## 进度追踪

| 阶段 | 状态 | 截止 |
|------|------|------|
| 文献检索 | ✅ 完成 (46+ 篇) | 2026-05-22 |
| 数据集调研 | ✅ 完成 (三通道 + 8 baseline) | 2026-05-22 |
| 论文精读 | ✅ 完成 (75 篇, 5 阶段) | 2026-05-24 |
| 系统文献综述 | ✅ 完成 | 2026-05-23 |
| 威胁模型形式化 | ⏳ 待开始 | - |
| 多通道水印设计 | ⏳ 待开始 | - |
| Benchmark 构建 | ⏳ 待开始 | - |
| 实验验证 | ⏳ 待开始 | - |
| 论文撰写 | ⏳ 待开始 | - |

## 核心洞察

- **Channel A 最优**: k-SemStamp (AUC 90.8%) > SemStamp (AUC 83.3%)，BiMark 适合短文本，SAEMark 唯一黑盒方案
- **多通道必要性**: 蒸馏攻击可完全消除单通道水印 (T6)，代码水印单通道 ~50% 残存率
- **Watermark Stealing**: $50 预算即可逆向水印密钥，对多技能标记场景是最大威胁
- **三难困境**: WaterMax "计算换鲁棒"思路 → skillmark 面临 3D Pareto 前沿（检测 × 鲁棒 × 保真 × 3 通道）
- **APO 新威胁**: 自动 prompt 优化可通过语义改写意外擦除水印

> 详见 [[../30-Synthesis/01-Watermark-Algorithms|水印算法全景]]、[[../30-Synthesis/02-Attack-Methods|攻击方法全景]]、[[../30-Synthesis/06-Literature-Review|系统文献综述]]

## 活跃 IDEA

- [2026-05-22] 多通道 Skill 水印框架 — 三通道 (Text + Code + Struct) 交叉验证
- [2026-05-22] Skill-Specific Threat Model — T1-T6 六类攻击
- [2026-05-22] 首个 Agent Skill Watermark Benchmark — 多类型 Skill + 标准化攻击 pipeline
- [2026-05-23] 跨域探索 — 代码水印不可能性 + LLM 隐写替代 + RL 攻击威胁 + 行为指纹脆弱性
- [2026-05-23] Agent Skill 数据集与自动生成调研 — 11 篇精读
- [2026-05-23] 系统文献综述 — 4 子代理并行提取 58 篇精读笔记
- [2026-05-24] 综述扩展精读 — 10 篇优先论文
- [2026-05-27] Skill 自进化 × 水印调研 — 15 Ideas, 25+ 数据集
- [2026-06-11] **Skill 自进化方向深度文献综述** — 50+ 论文系统综述，含研究脉络/方法卡/对比表/空白分析 → [[../30-Synthesis/13-Skill-Self-Evolution-Literature-Review|详见综述]]
- [2026-06-11] **对抗迭代精选 4 Idea** — 22→4 精选 (BiasMark/GateMark/CanaryMark/StatMark)，含完整 critique 留痕 → [[../30-Synthesis/14-Skill-Evolution-Watermark-Final-Ideas|详见 Idea 报告]]

## 下一步

1. Clone 并运行 k-SemStamp + SynthID-Text + KGW 开源代码
2. 基于 SkillNet / ClawHub / Claude marketplace 构建初始数据集
3. 基于 AgentIF / ToolBench / SWE-bench + SciSkillBench + OSWorld-MCP 构建评测 pipeline
4. 复现 WaterBench 评测流程
5. 设计 Skill-Specific Attack Pipeline（纳入 APO + 字符级扰动 + RL 攻击 + 指纹擦除）
6. 基于 Externalization 框架设计分层水印: Skills 层 (P0) + Memory/Protocols/Harness (P1/P2)
7. 设计多通道编码器原型（Channel B 走 AST 逻辑层 + BCH 纠错 + LEGO 七字段格式）
