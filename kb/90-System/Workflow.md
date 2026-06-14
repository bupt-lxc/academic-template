---
project: skillmark
---

# skillmark 工作流

> 基于 Obsidian 的学术知识库工作流 — PDF 与笔记同目录共置

## 日常流程

### 1. 论文检索与获取
```bash
# 使用 /paper-fetch 技能搜索论文
/paper-fetch "agent skill watermarking"

# 或手动从 arXiv 等平台下载 PDF
```

下载 PDF 后，按分类放入 `10-Reading-Notes/{category}/`，并分配序号（与已有笔记连续编号）。

### 2. 论文阅读与笔记
1. 复制 `90-System/Templates/paper-note.md` 为 `{nn}-{keyword}.md`（与 PDF 同名前缀）
2. 笔记放入 PDF 所在目录 `10-Reading-Notes/{category}/`
3. 填充元数据、核心贡献、方法详解等内容

### 3. 研究日志
- 日报: `20-Research-Log/YYYY-MM-DD.md`
- 使用模板 `90-System/Templates/daily-report.md`

### 4. 文献综述
- 使用 `/ars-lit-review` 生成综述
- 输出到 `30-Synthesis/`

### 5. 汇报
- 周报: `40-Reports/weekly/YYYY-Www.md`
- 月报: `40-Reports/monthly/YYYY-MM.md`

## 目录结构

```
10-Reading-Notes/    论文精读笔记 + PDF（按方向分类，pdf/md 同名对应）
20-Research-Log/     研究日志（按日期组织）
30-Synthesis/        MOC、文献综述、跨论文整合
40-Reports/          周报、月报等汇报产出
90-System/           模板、工作流文档
00-Inbox/            临时笔记、待整理内容
```

## 文件命名规范

```
{nn}-{keyword}.md     # 精读笔记
{nn}-{keyword}.pdf    # 论文 PDF（同序号，一一对应）

示例:
  01-kgw.md / 01-kgw.pdf
  02-semstamp.md / 02-semstamp.pdf
```

## 技能集成

| 技能 | 用途 |
|------|------|
| `/paper-fetch` | 搜索并下载论文 |
| `/paper-note` | 创建结构化论文笔记 |
| `/paper-moc` | 创建 Maps of Content |
| `/ars-lit-review` | 生成文献综述 |
| `/ars-outline` | 论文大纲设计 |
| `/weekly-summary` | 生成周报 |
