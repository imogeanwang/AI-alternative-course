# 60 · 研究概述（overview 综合候选 · 待本人审定）

> 输入：主 gap U1、押中问题 Q1–Q3、最终假设 H1.3e / H2.1e / H3.4 / H3.3、评审与裁决记录、W4 Gap 证据表。
> 状态：AI 综合候选；研究问题陈述与第 3 节逐条审定待本人完成。

## 1　研究背景与问题

IMF 的 iMaPP 数据库覆盖 134 个国家、1990 年至今，把 17 类宏观审慎工具的动作记成 +1 / 0 / −1。它解决「有没有动作、方向朝哪」，不解决「动作有多大」：LTV 上限从 90% 压到 85% 与压到 60%，在编码里都是 +1。

现有强度测量有四条路线，各有代价：哑变量累加（覆盖广、只有方向）、生命周期赋权（印度 MaPPDI，权重预设）、多维强度指数（EU 2024，覆盖工具不全）、模型与叙事法（依赖模型设定或人工阅读）。三条共同边界：覆盖有限、人工编码、工具不全。

**本课题要回答**：能否用政策文件自动构造一套覆盖全部 17 类工具、跨国可比、且能与 iMaPP 逐条对齐的强度变量？这套强度与现有基准的一致性边界在哪？换用强度后，宏观审慎政策效应的估计会怎么变？

## 2　研究问题（三问）

- **Q1**：如何把 iMaPP 的逐条动作映射成强度变量？不同工具族的强度如何换算到同一尺度？
- **Q2**：在什么条件下，自动构造的强度与人工基准（Chari 2022、MaPPDI、EU 2024）一致？不一致来自工具定义、文件粒度还是编码规则？
- **Q3**：把 ±1 换成强度后，宏观审慎政策对信贷与银行风险的估计会怎样变化？变化来自测量精度还是重加权？

## 3　研究设计与假设

| 假设 | 内容 | 检验设计 |
|---|---|---|
| **H1.3e** | 强度 = 幅度 × 覆盖面 × 时变约束力；时变约束力用执行强度代理测量时，对信贷的解释力优于固定权重 | 跨国面板，比较三维时变 vs 固定权重 vs 单维的样本外拟合与系数 |
| **H2.1e** | 自动强度与人工基准的一致性由两道门槛决定：文件含数值参数、编码者间 κ>0.6 | 按门槛分组算 ρ；用 MaPPDI 与 EU 两套并行编码估 κ |
| **H3.4** | 强度效应按工具族分化：借款人型强于资本类；±1 加总掩盖族间差异 | 分族回归 + Wald 检验族间系数差异 |
| **H3.3** | 强度效应存在阈值：小幅收紧被缓冲吸收，大幅收紧才触发调整 | 门限回归 + Bootstrap；多候选阈值稳健性 |

**识别策略**：以监管事件为冲击，事件窗口 + 面板固定效应；用事件前趋势做对照。

**数据**：iMaPP 事件表（主）；政策文件（央行公告、法规原文）；执行强度代理（检查/处罚记录，覆盖有限，标待接地）；宏观结果变量（信贷增速、银行风险指标）。

## 4　技术路线与实施步骤

| 阶段 | 内容 | 产出 | 时间 |
|---|---|---|---|
| 1 数据与样本 | 抽 iMaPP 事件子样本；按工具族分层；确定 5–10 国起做的范围 | 事件表 + 文件清单 | 第 1–2 月 |
| 2 强度构造 | 文件抽取（数值参数 / 覆盖面 / 例外 / 约束力）→ 三维强度 → 时变约束力 | 强度变量 v1 | 第 2–4 月 |
| 3 效度检验 | 与 Chari / MaPPDI / EU 对齐；门槛分组；κ 估计 | 效度报告 | 第 4–5 月 |
| 4 效应检验 | 换强度重跑 H3.4、H3.3；与 ±1 对照 | 主结果表 | 第 5–6 月 |
| 5 写作 | 论文与开题报告 | 定稿 | 第 6 月 |

## 5　预期贡献与风险

**贡献**：① 一套覆盖全工具、可与 iMaPP 对齐的强度变量（数据贡献）；② 自动抽取的效度边界（方法贡献）；③ 强度置换后结论变化的分解（经验贡献）。

**风险**：① 非英语国家文件获取（最大）；② 执行强度代理覆盖有限；③ 阈值估计不稳；④ 结论可能「没变化」——但「没变化」本身是效度证据，可写。

## 术语概念表（沿用 `50-hypotheses.md`）

工具族 / 等价冲击 / 衰减偏误 / 覆盖面 / 约束力 / 生命周期权重 —— 见 `50-hypotheses.md` 术语概念表。本轮新增：**时变约束力**（约束力随执行力度变化，用检查/处罚代理）、**编码者间一致性 κ**（多编码者对同一动作判断的一致程度）。

## 参考文献四档表

### 表 A · 正文引用（✅ 核验通过，池内）

| 书目 | 在本文中被用于 |
|---|---|
| Alam, M. et al. 2019. "Digging Deeper—Evidence on the Effects of Macroprudential Policies from a New Database." IMF Working Paper. | iMaPP 的编码与覆盖（134 国、17 类工具、1990–2016） |
| Chari, A., Dilts-Stedman, K. & Forbes, K. 2022. "Spillovers at the Extremes: The Macroprudential Stance and Vulnerability to the Global Financial Cycle." *Journal of International Economics* 136: 103582. | Broad Intensity Index（仅 2–3 类工具可比）——U1 的核心锚点 |
| Meuleman, E. & Vander Vennet, R. 2020. "Macroprudential Policy and Bank Risk." *Journal of Financial Stability* 47: 100724. | 生命周期权重方案 |
| Devi, V. & Bardhan, S. 2026. "Macroprudential Policy Actions for India: Construction of Database and Intensity Based Index." *Economic Change and Restructuring* 59: 148. | MaPPDI 133 动作、IMaPPII 权重（题名级 + 摘要） |
| European Central Bank / 作者团队. 2024. "Assessing the Effects of Borrower-Based Macroprudential Policy on Credit in the EU Using Intensity-Based Indices." *Journal of International Money and Finance*. | 三维强度（scope/阈值/法律可执行性）；公告日与生效日 |
| Eller, M., Martin, R., Schuberth, H. & Vashold, L. 2020. "Macroprudential Policies in CESEE—An Intensity-Adjusted Approach." *Focus on European Economic Integration*. | 强度调整指数；在线附录的三种日期口径 |
| Araujo, J. et al. 2020. "Effects of Macroprudential Policy: Evidence from over 6,000 Estimates." IMF Working Paper 20/67. | 元分析：估计量级差异 |
| Apergis, N. et al. 2022. "Borrower- and Lender-Based Macroprudential Policies." | 借款人/贷款人工具分类 |

### 表 B · 探索性（⚠ 相关但未全文核验）

| 书目 | 用途 |
|---|---|
| "From Text to Quantified Insights: A Large-Scale LLM Analysis of Central Bank Communication" (2025) | 文本测量的可行性边界（Q2 对照） |
| "Introducing Textual Measures of Central Bank Policy-Linkages Using ChatGPT" (2024) | 同上 |

### 表 C · 待接地清单

| 书目线索 | 待补什么 |
|---|---|
| 执行强度代理（监管检查/处罚数据） | 哪些国家有公开的检查与处罚记录，能否构造时变约束力 |
| 银行层面资本充足率 | 跨国银行面板的可得性（H3.3e 未保留，但 H3.3 阈值需分银行） |

### 表 D · 不采用

| 书目 | 理由 |
|---|---|
| 纯理论模型类（如 leakages / capital controls 理论） | 与测量问题无直接关系 |

## 人工审定记录（待填）

- [ ] 研究问题陈述（本人撰写）
- [ ] 第 3 节方法前提与可检验性逐条确认
- [ ] 参考文献四档齐全、无裸 arXiv 号
- [ ] 风险项与时间表确认
