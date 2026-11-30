# W3 · 文献综述

## 文件

| 路径 | 说明 |
|---|---|
| `rag.html` | RAG 知识库页：实现说明、四组检索记录、三个观察问题 |
| `review.html` | 综述初稿页：六步流程、三个闸口、正文、审查意见 |
| `scripts/build_corpus.py` | 从 W2 的 `screened.csv` 生成语料 |
| `scripts/rag_demo.py` | 建库 + 检索（纯 numpy：TF-IDF + SVD） |
| `data/corpus.json` | 41 篇语料（标题 / 作者 / 年份 / 摘要） |
| `data/rag_runs.md` | 检索运行记录 |
| `rag_db/` | 向量库（`index.npz` + 词表 + 元数据） |
| `review/` | 综述流程产物：文献池 / 笔记 / 大纲 / 草稿 / 审查 / 闸口记录 |
| `skill/review-gen/` | 人在环路的综述生成 skill |

## 运行

```bash
# 生成语料（依赖 W2 的 screened.csv）
python deliverables/w03/scripts/build_corpus.py

# 建库
python deliverables/w03/scripts/rag_demo.py --build

# 单次检索
python deliverables/w03/scripts/rag_demo.py --query "bank credit supply and inflation uncertainty"

# 交互式
python deliverables/w03/scripts/rag_demo.py
```

## 实现说明（重要）

本机开启了 Windows 应用控制策略（Smart App Control），实测拦截 `torch`（`WinError 4551`）、
`onnxruntime`（3.15 无 wheel）、`chroma-hnswlib`（只到 cp311，源码编译需 MSVC）。

因此检索改用**纯 numpy 的 TF-IDF + SVD**：切分 → 向量化 → 存库 → 余弦检索四步不变，
但表示能力弱于神经句向量（见 `rag_runs.md` 第 ④ 组失败的查询）。
若要严格按课程用 `sentence-transformers + chromadb`，需换一台未开应用控制策略的电脑，
或在 Python 3.13 环境重装整套依赖。
