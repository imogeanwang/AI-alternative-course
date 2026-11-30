---
name: my-paper-search
description: 多源文献检索。当用户说「检索文献」「查文献」「查论文」「找几篇关于某主题的论文」「多源检索」「更新原始文献库」时使用。调用 arXiv / Google Scholar / Web of Science 的官方 API，输出带 query/source/retrieved_at 留痕列的 CSV，并可导入 Zotero。不做知网/CNKI，不替用户决定纳入排除标准。
---

# my-paper-search

把 W2 写的三个检索脚本收编成一个可复用入口：一句话触发，按同一套约定干活。

## 何时用

- 用户要按主题检索文献、补文献库、做多源覆盖对比时。
- 用户要把检索结果导入 Zotero 时。

## 用法

```bash
# 单源（默认 arxiv）
python deliverables/w02/skill/my-paper-search/scripts/search_all.py \
    --query-file deliverables/w02/data/queries/arxiv.txt --sources arxiv

# 多源（key 到位后）
python .../search_all.py --query-file q.txt --sources arxiv,scholar,wos --max-results 50
```

参数：

| 参数 | 说明 | 默认 |
|---|---|---|
| `--query` / `--query-file` | 检索式；建议用文件，避免终端吃掉引号 | 必填 |
| `--sources` | 逗号分隔：`arxiv` / `scholar` / `wos` | `arxiv` |
| `--max-results` | 每个源返回条数上限 | 50 |
| `--out-dir` | 输出目录 | `deliverables/w02/data/` |

## 工作流程

1. **先确认检索式**：把用户的主题拆成概念块（不确定性 / 银行 / 结果变量 / 文本方法），写成布尔串；至少让用户看一眼。
2. **选源**：没有 key 的源自动跳过并提示，不报错退出（降级）。
3. **运行**：每个源一个 CSV，统一带 `query`、`source`、`retrieved_at` 三列。
4. **去重**：优先级 DOI → arXiv ID → 规范化题名。
5. **回报**：命中数、去重后条数、各源独有文献举例。
6. **入库**（用户同意后）：`zotero_import.py` 写入 Zotero，标签按周次。

## 边界

- **不做**中文数据库（知网/CNKI）。
- **不替用户决定**纳入排除标准——本 skill 只负责检索、留痕、去重、入库；筛选由人定标准、AI 标注、人抽查。
- **不伪造**：检索不到就如实说 0 条，不补写。
- key 只从环境变量 / `.env` 读，绝不写进代码或提交。

## 目录

```
deliverables/w02/skill/my-paper-search/
├── SKILL.md
└── scripts/
    └── search_all.py      # 统一入口，调用 ../scripts/ 下的各源客户端
```
