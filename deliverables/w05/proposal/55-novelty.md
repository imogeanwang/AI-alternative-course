# 55 · 人工查新记录（闸口②后）

> 人工查新 = 最终新颖性判断，AI 的 reflection 只给线索。三源：Google Scholar / Web of Science / NBER（NBER 本轮超时，注明）。
> 检索式与原始结果：`../data/novelty_*.csv`、`../data/queries/`。

## 逐条结论

### H1.3e · 三维分解 + 时变约束力

- **精确命中**：无。
- **相邻**：EU 2024（scope / 阈值 / 法律可执行性三维，但约束力是静态编码）；CESEE 2020（强度调整但单维加权）；印度 2026（生命周期权重，非三维）。
- **差异声明**：现有三维工作把「约束力」当静态属性；本条要求**时变**约束力（执行强度代理），并用外生执行数据检验。查新未命中「时变约束力 + 跨国 + 信贷」的组合。
- **结论**：可保留，但差异声明必须写清「时变」这一层，否则会被读成 EU 2024 的复制。

### H2.1e · 文件粒度 + 编码者间一致性双门槛

- **精确命中**：无。
- **相邻**：2025「From text to quantified insights: large-scale LLM analysis of central bank communication」；2024「Introducing textual measures of central bank policy-linkages using ChatGPT」——都是文本测量，但不是宏观审慎强度，也没有「双门槛」的效度框架。
- **差异声明**：本条贡献的是**效度边界条件**（什么文件/什么编码质量下自动强度可信），不是又做一个文本指数。
- **结论**：可保留；新颖性在「门槛」而非「文本抽取」本身。

### H3.4 · 工具族异质性

- **精确命中**：无。
- **相邻**：2025「Differential effects of macroprudential policy」；2026「Heterogeneous Impacts of Macroprudential Policy on GDP Tails」；2018「Effectiveness of macroprudential policies under borrower heterogeneity」——异质性已被研究，但多是「国别/银行」异质，不是「工具族的强度效应差异」。
- **差异声明**：本条比的是**同一强度尺度下**各工具族的系数，前提是 H1.3e 先把尺度做出来；没有 H1.3e，这条会退化成普通异质性研究。
- **结论**：可保留，但依赖 H1.3e 成立。

### H3.3 · 阈值（非线性）

- **精确命中**：无。
- **相邻**：6000 estimates 元分析（量级差异大，但没做阈值）；印度 2026（生命周期累加，隐含非线性但未检验）。
- **差异声明**：本条把「强度效应的非线性」当主命题，用门限回归 + Bootstrap 检验阈值；现有文献只估平均效应。
- **结论**：可保留；风险是阈值估计不稳，需多阈值稳健性。

## 三源覆盖说明

| 源 | 状态 | 命中 |
|---|---|---|
| Google Scholar | 3 组检索式，各 20 条 | 60 条，去重后相关约 12 条 |
| Web of Science | 2 组检索式 | 16 + 4 条 |
| NBER | 超时失败 | 0（已注明；不影响结论，因 NBER 以理论模型为主） |
| arXiv | 未单独跑（W2 已用 OAI 覆盖） | — |

**总判断**：四条假设均无精确占位者，但每条都有 1–3 篇相邻工作。**新颖性成立的前提是差异声明写准**——尤其 H1.3e（必须强调「时变」）与 H3.4（必须绑定 H1.3e 的尺度）。
