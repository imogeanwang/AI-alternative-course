# 综述定稿（v1）

> 定稿于 2026-12-01。大纲采用候选 A（机制链）；G-终审 采纳第 1、2、5 条修改建议（测量路线可比性、提案期 vs 实施期、市场影响力的可观测变量）。
> 证据池 29 篇，其中 18 篇有摘要、11 篇为「题名级证据」。

---

# 04 · 分节草稿（二稿，基于 29 篇四源证据池）

> 引用以完整标题为锚点，便于回查。摘要不可得的条目（Google Scholar / WoS Starter 不返回摘要）只引用题名能支撑的部分，并在行文里标「题名级证据」。

## 1　引言

监管变化本身就是不确定性来源：规则怎么设计、什么时候落地、怎么解释、执行到什么程度，都会改变银行对未来的判断。这类不确定性与一般的经济政策不确定性（EPU）不同——后者关心财政、货币、贸易政策的整体摇摆，前者专门针对「规则本身」。本速览基于 W2 四源检索（arXiv / Google Scholar / Web of Science / NBER，172 条，纳入 29 篇），按「概念与测量 → 银行行为 → 市场结果 → 溢出 → 缺口」组织，目的是给本课题定位。

## 2　概念与测量：先把「监管」从「政策」里分出来

近两年最直接的努力是把概念讲清楚。有一篇工作论文把监管不确定性定义为「关于监管的设计、时点、实施、解释与执行的不确定性，它直接改变现金流、可行行动、制度约束与市场预期」，并据此建立资产配置与资产定价的分析框架——这正是把监管不确定性从宽泛的 EPU 里剥离出来的尝试（题名级：《Regulatory Uncertainty: Asset Allocation and Asset Pricing》）。

另一条线是「可信度」。以受监管的布朗运动建模的研究表明，当监管干预可信且成本足够低时，银行体系的波动可以显著下降而不损失生产率；反之，监管不可信本身就构成波动来源（《The role of regulatory credibility in effective bank regulation》）。这提示：监管不确定性的对立面不是「没有监管」，而是「监管可预期」。

测量上有三条路。第一条是现成指数：有研究直接用 Baker 等（2016）的金融监管政策不确定性（FRPU）指数，配合 FDIC 的 call reports（2000Q1–2016Q4，4,760 余家商业银行），检验其对银行利润与风险的影响（《The impact of financial regulation policy uncertainty on bank profits and risk》）。第二条是事件窗口：巴塞尔 III 从讨论、采纳到实施跨越数年，本身就是天然的不确定性实验（《Responding to regulatory uncertainty: Evidence from Basel III》）。第三条是文本度量——有研究用文本方法构造监管不确定性，再用美国贷款数据检验信贷供给波动（题名级：《Does Regulatory Uncertainty Increase Credit Supply Volatility? Evidence from Text-Based Analysis and US Lending Data》）。

三条路的可比性并不一样。**指数法**胜在覆盖长、跨国可比（FRPU 有现成的连续序列），但它是把财政、货币、贸易、监管混在一个篮子里构造的，回答不了「监管这一来源单独贡献了多少」；**事件窗口**胜在识别干净（规则从讨论到落地之间的时间差相对外生），但只能覆盖少数大事件，不同事件的制度背景不可比；**文本度量**胜在能指定来源与主体（从监管文件、银行年报里直接抽「监管」语义），代价是语料与词典要自建、跨国可比性靠人工校准。本课题的落点是「监管这一来源」，所以选文本——不是因为更先进，而是因为只有它能拆开来源。

## 3　银行行为：先变定价与配给，再变资本与对冲

**信贷端**。法国 AnaCredit 贷款级数据的研究发现，银行对通胀的主观预测分歧与信念不对称会推高平均放款利率、并使利率分布右偏，对融资约束企业影响更大；指标从 25 分位升到 75 分位，平均借款成本上升逾 10 个基点，约合非金融企业每年多付 5 亿欧元（《Monetary Policy, Uncertainty, and Credit Supply》）。监管不确定性对放款标准的直接影响也有专门证据（题名级：《Lending on hold: Regulatory uncertainty and bank lending standards》）。一篇综述性框架把机制归为四类：等待的期权价值、对不确定性敏感的贷款定价与配给、预防性资产负债表管理、以及制度条件下的风险承担（《When Banks Face Uncertainty: Credit Allocation, Risk-Taking, and Financial Resilience》）。

**资本与对冲**。监管不确定性会推高银行的自愿资本缓冲（题名级：《In the danger zone! Regulatory uncertainty and voluntary bank capital surpluses》）。巴塞尔 III 的证据更细：银行在规则还在讨论阶段就开始游说，同时调整业务模式、做策略性的报表处理——「预期中的监管」已经改变了行为（《Responding to regulatory uncertainty: Evidence from Basel III》）。Dodd-Frank 时期风险权重长期未定，直接限制了小银行的「普通」利率对冲；当不确定性成本被移除后，小银行的利率风险对冲增加 97%–120%，抵押贷款证券化收入增加 65.2%（《Disproportionate costs of uncertainty: Small bank hedging and Dodd-Frank》）。

把这两条证据放在一起看，关键不在「监管落地之后」，而在「监管被预告、但尚未落地」的这段时间：巴塞尔 III 的游说与报表调整发生在提案期，Dodd-Frank 的对冲抑制发生在风险权重悬而未决的那四年。也就是说，**不确定性本身就在改变银行行为**，而不只是监管条文的内容。

## 4　市场结果：成本上升与下行风险

**市场层面**。三国比较发现领先滞后关系并不一致：中国的 EPU 驱动股市，英美则是股市领先，且关系对极端事件反应显著（《How does economic policy uncertainty comove with stock markets》）。EPU 上升会显著推高美国股市崩盘风险，疫情后这一关系更强（《Preventing crash in stock market》）。把结果变量换成金融市场韧性后，中国市场的韧性呈事件驱动特征，外汇市场是溢出的主要发出方，地缘政治风险、经贸政策不确定性与中美关系紧张对总体韧性有显著负向影响（《Uncertainty and financial market resilience: Evidence from China》）。

**定价与信息**。监管过程产生的不确定性会加剧投资者意见分歧，从而延迟银行盈余公告的股价反应，表现为盈余错误定价（《Is the mispricing of bank earnings related to financial regulation uncertainty?》）。台湾的四个案例则从合规成本角度补充：监管不确定性与合规风险带来的成本，可能远超「满足监管要求」本身的成本（《Compliance Risk and Regulatory Uncertainty in Taiwan》）。

## 5　溢出：跨境与跨行

欧洲的证据把政策不确定性与金融不确定性分开识别，发现两类冲击都有显著跨境溢出，且国内冲击跨境后会出现新的放大机制；欧洲央行对金融不确定性的反应更强但更不持久，对政策不确定性反而更主动（《Uncertainty spill-overs: when policy and financial realms overlap》）。

银行体系内部的溢出则更像「信息传染」：2023 年美国银行业危机中，风险并未沿直接的资产负债关联传导，而是沿「业务模式感知相似性」传导，SVB、FRC、WAL 是主要净发出方，溢出被 VIX 与 EPU 显著放大（《Dynamic Risk in the U.S. Banking System》）。跨境层面还有中资银行海外分支的证据：东道国政治不确定性影响其风险暴露，双边政治与贸易关系起调节作用（《Host country political uncertainty and risk in Chinese state-owned commercial banks》）。

## 6　缺口：本课题可以站的位置

1. **监管维度的测量仍靠现成指数或事件窗口**。FRPU 指数把「监管」混在一篮子政策里；文本度量（题名级那篇）还没有做成跨国可比的常规工具。用各国监管官方文件 + 银行年报文本把监管来源抽出来，是缺口。
2. **跨国银行个体证据稀缺**。现有证据分散在法国贷款级数据、越南银行面板、台湾案例、美国 call reports 与事件窗口，缺少跨国银行面板。
3. **市场影响力（market power）基本没被作为结果变量**。已有结果变量集中在波动、崩盘风险、韧性、利差、利润与合规成本；竞争与市场势力维度缺席。要把这一维度补上，可观测的候选变量包括 Lerner 指数、HHI（存款或贷款市场份额）、以及贷款利差在监管事件前后的结构变化。
4. **识别仍难**。监管、政策、金融三类不确定性高度重叠，需要外生冲击、高频识别或文本来源拆分。

## 引用清单（标题 → 支撑的段落）

| 标题 | 支撑 |
|---|---|
| Regulatory Uncertainty: Asset Allocation and Asset Pricing | §2 概念定义 |
| The role of regulatory credibility in effective bank regulation | §2 可信度 |
| The impact of financial regulation policy uncertainty on bank profits and risk | §2 FRPU 指数 |
| Responding to regulatory uncertainty: Evidence from Basel III | §2 事件窗口、§3 游说与报表 |
| Does Regulatory Uncertainty Increase Credit Supply Volatility?… | §2 文本度量（题名级） |
| Monetary Policy, Uncertainty, and Credit Supply | §3 信贷定价 |
| Lending on hold: Regulatory uncertainty and bank lending standards | §3 放款标准（题名级） |
| When Banks Face Uncertainty: Credit Allocation, Risk-Taking, and Financial Resilience | §3 四机制框架 |
| In the danger zone! Regulatory uncertainty and voluntary bank capital surpluses | §3 资本缓冲（题名级） |
| Disproportionate costs of uncertainty: Small bank hedging and Dodd-Frank | §3 对冲成本 |
| How does economic policy uncertainty comove with stock markets | §4 领先滞后 |
| Preventing crash in stock market… | §4 崩盘风险 |
| Uncertainty and financial market resilience: Evidence from China | §4 韧性 |
| Is the mispricing of bank earnings related to financial regulation uncertainty? | §4 盈余定价 |
| Compliance Risk and Regulatory Uncertainty in Taiwan | §4 合规成本 |
| Uncertainty spill-overs: when policy and financial realms overlap | §5 跨境溢出 |
| Dynamic Risk in the U.S. Banking System | §5 跨行溢出 |
| Host country political uncertainty and risk in Chinese state-owned commercial banks | §5 跨境（银行分支） |
