# W2 · 文献检索

本目录放 W2 的检索工具、脚本和原始文献库。

## 文件

| 文件 | 说明 |
|---|---|
| `search-tools.html` | 交付物网页：工具矩阵、检索式、纳入排除标准、三源对比 |
| `data/arxiv_results.csv` | arXiv 检索结果，41 条，含 query / source / retrieved_at 留痕列 |
| `data/queries/arxiv.txt` | 实际使用的 arXiv 检索式（避免终端吞引号，用文件传参） |
| `scripts/arxiv_search.py` | arXiv 检索脚本 |
| `scripts/zotero_import.py` | 把检索结果 CSV 写入 Zotero 本地库 |

## 运行

先建虚拟环境（仓库根目录）：

```bash
python -m venv --without-pip .venv
python -m pip --python .venv\Scripts\python.exe install -r requirements.txt
```

检索：

```bash
.venv\Scripts\python.exe deliverables\w02\scripts\arxiv_search.py --query-file deliverables\w02\data\queries\arxiv.txt
```

导入 Zotero（需 Zotero 打开，设置 → 高级 里开启本地 API）：

```bash
.venv\Scripts\python.exe deliverables\w02\scripts\zotero_import.py --csv deliverables\w02\data\arxiv_results.csv
```

## 状态

- arXiv：已接入，41 条已入库
- Zotero：已接入（本地 API，自动去重 + 打标签）
- Google Scholar（SerpAPI）：待接入
- Web of Science Starter：待接入
