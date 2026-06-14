# academic

> 个人学术研究工作台 — 基于 Obsidian 的知识库级文献管理，支持多研究方向并存

## 架构

```
本地文件系统 (PDF + MD) → Obsidian Vault (kb/) — 跨项目共享笔记本体
                        → <project>/ — 各研究方向的项目级管理目录（_index.yaml + README）
```

- **本体集中，项目分离**: 笔记本体全在 `kb/`，通过 `project` frontmatter 标记归属；各研究方向的 MOC 索引 (`kb/<project>/`) 用 Dataview 自动聚合
- **多项目支持**: 新增方向只需 2 步 — `kb/<project>/` MOC 目录 + 新笔记添加 `project: <project>` frontmatter
- **跨项目发现**: 论文可标记多个 `project` 实现双归属

## 目录结构

```
academic/
├── README.md
├── kb/                            # Obsidian Vault 根目录（笔记本体）
│   ├── .obsidian/                 # Obsidian 配置文件
│   ├── 00-Inbox/                  # 临时笔记、待整理内容
│   ├── 10-Reading-Notes/          # 论文精读笔记 + PDF（按方向分类，一一对应）
│   │   ├── 10-Watermark/          #   水印论文笔记 + PDF
│   │   ├── 20-Datasets/           #   数据集/Benchmark 笔记 + PDF
│   │   ├── 30-Cross-Domain/       #   跨域探索笔记 + PDF
│   │   └── 40-Agent-Skills/       #   Agent Skill 笔记 + PDF
│   ├── 20-Research-Log/           # 研究日志（按日期组织）
│   ├── 30-Synthesis/              # MOC、文献综述、跨论文整合
│   ├── 40-Reports/                # 周报、月报等汇报产出
│   │   └── weekly/
│   ├── 90-System/                 # 模板、工作流文档
│   │   ├── Workflow.md
│   │   └── Templates/
│   └── skillmark/                 # MOC 索引页（Dataview 聚合 project=skillmark）← 示例方向
│       ├── README.md              #   项目主页入口
│       ├── Reading-Notes.md       #   精读笔记索引
│       ├── Research-Log.md        #   研究日志索引
│       └── Synthesis.md           #   综合页面索引
└── config/                        # 项目配置
```

## 快速开始

### 1. 打开 Obsidian

用 Obsidian 打开 `kb/` 目录作为 Vault。

### 2. 安装必要插件

- **Dataview**: 数据查询（所有 MOC 的 dataview 块需要）
- **Templater**: 模板插入

### 3. 日常流程

```
新论文 → 下载 PDF → 按分类放入 kb/10-Reading-Notes/{category}/
         ↓
      用模板创建同名 .md 笔记（模板已含 project frontmatter）
         ↓
      研究日志 → kb/20-Research-Log/YYYY-MM-DD.md（加 project frontmatter）
         ↓
      周报 → kb/40-Reports/weekly/YYYY-Www.md
```

### 4. 查阅知识库

- **项目维度**: 打开 `kb/<project>/README.md` → Dataview 自动展示该项目全部笔记
- **全局搜索**: 在 Obsidian 中按 `project: <项目名>` 搜索

### 5. 新增研究方向

```bash
# 1. 在 config/directions.yaml 注册新方向
# 2. 创建 Vault 内 MOC 目录（参考 kb/skillmark/ 示例）
mkdir kb/new-project

# 3. 新笔记加 frontmatter
# ---
# project: new-project
# ---
```

## 工作流技能

| 技能 | 用途 |
|------|------|
| `/paper-fetch` | 搜索并下载论文 |
| `/paper-note` | 创建结构化论文笔记 |
| `/paper-moc` | 创建 Maps of Content |
| `/ars-lit-review` | 生成文献综述 |
| `/ars-outline` | 论文大纲设计 |
| `/weekly-summary` | 生成周报 |

## Git 策略

- **跟踪**: 所有 Markdown、`.obsidian/` 配置（不含 workspace.json）
- **不跟踪**: PDF 文件、IDE 配置、Python 虚拟环境、`.venv/`
- **Commit 风格**: 中文消息，如 `feat: 精读 XX 论文`
