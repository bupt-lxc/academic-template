---
project: skillmark
type: moc
created: 2026-05-28
---

# 精读笔记索引

> 75 篇结构化论文笔记，所有笔记本体在 `kb/10-Reading-Notes/`，此页通过 Dataview 按 `project: skillmark` 聚合。

## 水印算法 (10-Watermark)

```dataview
TABLE tags, file.ctime AS "创建日期"
FROM "10-Reading-Notes/10-Watermark"
WHERE project = "skillmark"
SORT file.name ASC
```

## 数据集 & Benchmark (20-Datasets)

```dataview
TABLE tags, file.ctime AS "创建日期"
FROM "10-Reading-Notes/20-Datasets"
WHERE project = "skillmark"
SORT file.name ASC
```

## 跨域探索 (30-Cross-Domain)

```dataview
TABLE tags, file.ctime AS "创建日期"
FROM "10-Reading-Notes/30-Cross-Domain"
WHERE project = "skillmark"
SORT file.name ASC
```

## Agent Skills (40-Agent-Skills)

```dataview
TABLE tags, file.ctime AS "创建日期"
FROM "10-Reading-Notes/40-Agent-Skills"
WHERE project = "skillmark"
SORT file.name ASC
```
