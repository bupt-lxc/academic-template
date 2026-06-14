# 项目工作区

> 实验代码与训练管线
>
> **知识库在 `kb/` (Obsidian Vault)**，本目录只存放代码和实验。

---

## 目录结构

```
projects/
├── README.md                 ← 本文件
├── <project>/                ← 每个研究方向一个子目录
│   ├── algorithm/            # ★ 主算法源码
│   │   ├── __init__.py
│   │   ├── embed.py          # 水印嵌入模块
│   │   ├── verify.py         # 水印验证/检测模块
│   │   └── evolve.py         # 技能演化主循环
│   ├── baselines/            # ★ 对比算法（每个基线一个子目录）
│   ├── datasets/             # 数据集下载脚本 + 软链接到 shared/
│   │   ├── download.py
│   │   └── README.md
│   ├── scripts/              # 项目级运行脚本
│   │   ├── train.py          # 训练/演化入口
│   │   ├── evaluate.py       # 评测入口
│   │   ├── attack.py         # 攻击测试脚本
│   │   └── run_baselines.py  # 批量运行对比算法
│   ├── configs/              # 配置文件 (YAML)
│   │   ├── base.yaml
│   │   └── experiments/
│   ├── logs/                 # 训练日志
│   ├── checkpoints/          # 模型检查点
│   ├── results/              # 实验结果
│   ├── requirements.txt      # Python 依赖
│   └── README.md             # 项目说明
└── shared/                   ← 多项目共享
    ├── datasets/             # 公共数据集
    ├── models/               # 预训练模型缓存
    ├── utils/                # 通用工具代码
    └── templates/            # 实验/论文模板
```

---

## 对比算法参考

以下为 Agent Skill 水印领域的常用对比算法，可作为 baselines/ 实现的参考：

### 文本水印
| 缩写 | 论文 | 机构 | 年份 | 机制 |
|------|------|------|------|------|
| **KGW** | A Watermark for LLMs | UMD | ICML 2023 | 绿红名单 token 采样偏差 |
| **SemStamp** | SemStamp | — | NAACL 2024 | 语义空间水印 |
| **SynthID-Text** | SynthID-Text | DeepMind | Nature 2024 | 锦标赛采样水印 |

### 行为水印
| 缩写 | 论文 | 机构 | 年份 | 机制 |
|------|------|------|------|------|
| **AgentMark** | AgentMark | BUPT | ACL 2026 | 规划决策分布保持采样 |
| **Agent Guide** | Agent Guide | BUPT | 2025 | 行为-动作解耦 + z-统计 |
| **AgentWM** | AgentWM | HKUST | 2025 | 语义等价动作序列替换 |

### 技能演化基础
| 缩写 | 论文 | 年份 | 机制 |
|------|------|------|------|
| **SkillOpt** | Yang et al. | 2026 | 文本空间技能优化器 |
| **Skills-Coach** | Tian et al. | 2026 | 免训练 GRPO 技能优化 |

### 条件触发/后门
| 缩写 | 论文 | 年份 | 机制 |
|------|------|------|------|
| **BadSkill** | Tie et al. | 2026 | Model-in-skill 后门投毒 |
| **Chain-of-Trigger** | Qiu et al. | 2025 | 多步触发链后门 |
| **MemMark** | Zhang et al. | 2026 | Agent 记忆水印 |

---

## 共用数据集

| 数据集 | 规模 | 用途 | 许可 |
|--------|------|------|------|
| **Skill-X** | 48 skills (29 文本 + 19 代码) | 技能演化起点 & 水印嵌入载体 | 开源 |
| **WaterBench** | 9 tasks, 5 categories | 水印检测标准化评测 | 开源 |
| **AppWorld** | 750 tasks, 9 apps, 457 APIs | Agent 执行评测 | MIT |
| **GAIA** | 466 questions (L1-L3) | 行为分布测量 | HuggingFace |
| **SWE-bench Verified** | 500 issues | 代码技能演化 | HuggingFace |
| **ToolBench** | 工具调用轨迹 | 行为特征提取 | 开源 |
| **ALFWorld** | 3,553 tasks | 快速消融实验 | MIT |
| **MCP-Universe** | 6 domains, MCP tools | 工具使用多样性 | 开源 |

---

## 同步工作流（参考）

如果使用远程 GPU 服务器训练，推荐以下同步模式：

```
┌──────────────────────────────────────────────────────────┐
│  本地 (开发端)                    服务器 (训练端)          │
│                                                          │
│  编写代码 → sync push →           运行训练                │
│  分析结果 ← sync pull ←           保存结果                │
└──────────────────────────────────────────────────────────┘
```

同步规则参考：

| 方向 | 内容 | 排除 |
|------|------|------|
| **PUSH** → Server | `algorithm/`, `scripts/`, `configs/` | `.git/`, `__pycache__/`, `*.pyc` |
| **PULL** → Local | `logs/`, `results/`, `checkpoints/` | — |
| **不同步** | `datasets/`, `models/` (各自下载) | — |

---

## 关联资源

- [知识库入口](../kb/skillmark/README.md)
