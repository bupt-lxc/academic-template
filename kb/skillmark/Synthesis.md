---
project: skillmark
type: moc
created: 2026-05-28
---

# 综合页面

> 算法全景、攻击方法、文献综述、跨论文整合。

## 核心综合文档

| 文档 | 内容 | 日期 |
|------|------|------|
| [[../30-Synthesis/06-Literature-Review\|系统文献综述]] | skillmark 水印方向完整文献综述 | 2026-05-23 |
| [[../30-Synthesis/13-Skill-Self-Evolution-Literature-Review\|Skill 自进化深度综述]] | **NEW** Agent Skill 自进化方向 50+ 论文综述 | 2026-06-11 |
| [[../30-Synthesis/08-Skill-Evolution-Watermark-Ideas\|Skill 自进化 × 水印 Ideas]] | 15 个研究 Idea (演化水印交叉) | 2026-05-27 |
| [[../30-Synthesis/09-Skill-Evolution-Datasets\|Skill 自进化数据集全景]] | 25+ Benchmark 复用分析 | 2026-05-27 |
| [[../30-Synthesis/01-Watermark-Algorithms\|水印算法全景]] | LLM 水印算法分类与对比 | 2026-05 |
| [[../30-Synthesis/02-Attack-Methods\|攻击方法全景]] | 水印攻击与防御方法 | 2026-05 |
| [[../30-Synthesis/03-Agent-Skills\|Agent Skills 综合]] | Skill 基础设施与安全审计 | 2026-05 |
| [[../30-Synthesis/07-Model-Agnostic-Watermark-Review\|模型无关水印综述]] | 跨模型水印方案 | 2026-05 |
| [[../30-Synthesis/11-Thesis-Chapter-Outline\|大论文章节大纲]] | 博士论文章节结构 | 2026-05 |
| [[../30-Synthesis/12-Thesis-Restructure-Proposal\|大论文结构调整方案]] | 第三四章结构调整论证 | 2026-06 |
| [[../30-Synthesis/14-Skill-Evolution-Watermark-Final-Ideas\|Skill 自进化×水印 — 最终 Idea]] | 对抗迭代精选 4 Idea (BiasMark/GateMark/CanaryMark/StatMark) | 2026-06-11 |
| [[../30-Synthesis/15-GateMark-Experiment-Report\|GateMark 实验完整报告]] | **NEW** 5轮实验+Agent验证 — 结论:部分可行,需修正 | 2026-06-12 |

```dataview
TABLE tags, file.ctime AS "创建日期"
FROM "30-Synthesis"
WHERE project = "skillmark"
SORT file.name ASC
```
