# W4 · gap 分析与假设候选

## 结构

| 路径 | 内容 |
|---|---|
| `corpus/` | gap 抽取用的三层语料（由 W3 综述资产重排） |
| `corpus/10-pool.md` | 文献池（29 篇，对应 lab 的 `10-pool.md`） |
| `corpus/30-notes/` | 逐篇笔记 29 个文件（单篇层，gap 密度最高） |
| `corpus/90-final.md` | 综述终稿（综述层） |
| `agents/gap-analysis/` | 5 个角色文件（1 主 + 4 子）的**网站副本** |
| `scripts/build_corpus.py` | 从 W3 资产生成三层语料 |
| `scripts/sync_agents.py` | 把 `.opencode/agents/` 的角色文件同步到这里 |
| `gap-analysis/` | 工作目录：`PROGRESS.md`、`memory/decisions.md`、`20-gaps.md`（运行后生成） |

## 角色文件的源在哪

课程要求放在 `.opencode/agents/gap-analysis/`（opencode 的发现路径），**那份是源**。
本目录 `agents/` 下是只读副本，供网站展示（`.opencode/` 以点开头，GitHub Pages 不发布）。
改角色请改 `.opencode/` 里的源，然后跑 `python deliverables/w04/scripts/sync_agents.py`。

## 运行方式（本机没有 opencode）

课程 lab 以 opencode 的 agent 机制（frontmatter + permissions）为准，角色文件按该规范写。
本机未装 opencode，实际执行用 DSH 的子代理/助手扮演同样角色，产出与留痕一致；
若日后装 opencode，把 `.opencode/agents/gap-analysis/` 放到项目根即可直接运行。

## 运行

```bash
# 1. 生成三层语料（依赖 W2 的 screened.csv 与 W3 的 abstracts.json）
python deliverables/w04/scripts/build_corpus.py

# 2. 同步角色文件到网站目录
python deliverables/w04/scripts/sync_agents.py
```

## 状态

- [x] 三层语料（29 篇池 / 29 篇笔记 / 终稿）
- [x] 5 个 gap-analysis 角色文件
- [ ] 识别链试跑（抽取 → 核验 → 侦察）
- [ ] 末端闸口人工裁决 → `20-gaps.md`
- [ ] 研究问题陈述 + 协变量结构
- [ ] 假设候选清单（Co-Scientist 式）
