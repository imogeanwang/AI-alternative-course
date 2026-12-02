# 批 1 核验 · 新颖性三档判定（G-01 / G-02 / G-04 / G-06 / G-07 / G-11 / G-18）

> 角色：gap-verifier（只核验不裁决）。
> 输入：`20-gaps-draft.md` 候选清单 + `deliverables/w02/data/screened.csv`（172 条记录，其中拟纳入 29 篇）。
> 逐篇笔记：`deliverables/w04/corpus/30-notes/`。
> 核验时间：2026-12-02。
> 判定口径：**伪空白** = 已有文献做过同一问题（须给作者/年份/期刊/发现/链接）；**相邻** = 有近似工作（须给 1–2 篇最近邻逐项对比 + 差异声明）；**候选真空白** = 未发现反证与近似工作（须附检索覆盖说明，标注「待人工抽查」）。
>
> 三条贯穿全批的方法说明（影响可信度，请与人审一并看）：
> 1. **本轮共命中 3 条伪空白，其中 G-04、G-18 可由「池内文献」自证**——即 29 篇池本身就含有与之矛盾的文章。这不是检索强度问题，是抽取阶段把「池内没做」误当「没人做」。
> 2. 我已检索但**未获得** WoS / Scopus / CNKI 的检索权限，只能通过 OpenAlex、Semantic Scholar（本轮限流）、以及网页检索（聚合 ScienceDirect / Wiley / Emerald / Springer / SSRN / RePEc / 央行工作论文）间接覆盖。中文文献与会议论文的漏检风险高于英文期刊。
> 3. Semantic Scholar API 本轮返回 429（限流），未取得结果；OpenAlex 的 `title_and_abstract.search` 为字面匹配，对「概念近义」不友好——**「未命中」不等于「不存在」**，这是我给「相邻」而不是「判死」的边界原因。

---

## G-01 · 相邻

**候选原文**：「监管不确定性」从未与「市场势力/集中度」作为结果变量结合检验。
**锚点**：综述 §6 缺口 3；Killins, Johnk & Egly (2020, *Studies in Economics and Finance*)。

**三档结论：相邻**（有近似工作，且近似度偏高）。最接近的一篇已经把「监管口径的变动/不确定性」放在自变量、把「竞争（市场势力的反面）」放在因变量；差异主要落在测量口径与因变量构念上，若不做进一步区分，差异有退化为「换指数、换构念」的风险。

### 最近邻逐项对比

| 维度 | 最近邻 A：Ferrari & Badunenko (2026) | 最近邻 B：Zhou & Liu (2021) 周爱民、刘欣蕊 | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题（因变量/自变量） | 自变量：审慎监管四类指数（activities restrictions / capital stringency / supervisory powers / market discipline）的水平与**变动频率**；因变量：**竞争度**（借贷市场与收费业务两个市场，分短期/长期） | 自变量：EPU（Baker 等指数）；因变量：银行风险（经营风险、信用风险、风险承担）；**集中度作调节变量** | 自变量：监管不确定性；因变量：**市场势力/集中度**（HHI、Lerner） | A 的因变量是竞争度而非集中度，但「竞争度↓」与「市场势力↑」同构；B 把集中度放进模型，但位置是调节项。**「集中度作为内生结果」这一位形仍未在两篇中出现** |
| 理论机制 | 监管变动 → 合规与调整成本上升、进入与扩张受抑 → 长期竞争变弱（"policy churn is costly"） | 集中度调节风险传导（charter value / 竞争-稳定之争） | 未在候选陈述中指定；需明确是「退出-并购渠道」还是「定价权渠道」 | A 给出的是成本渠道，未涉及并购/退出；本 gap 若只重复「不确定性↑→集中度↑」而不指定渠道，机制层面无增量 |
| 方法 | 随机前沿四分量模型（Bolt–Humphrey 竞争-效率框架 + Colombi 等扩展），把竞争作为无效率项估计 | 动态面板 + 交互项 | 未指定 | A 用前沿法而非 HHI/Lerner，方法上不同源；这既是差异点，也说明「换方法重做」的空间比「换问题」更大 |
| 数据情境 | 8 个亚洲经济体（中、港、印、印尼、日、马、菲、泰），银行个体数据，2001–2018 | 中国银行业面板 | 未指定 | A 已是「新兴市场 + 银行个体 + 跨国」——与 G-18 的「缺新兴市场」主张也冲突（见 G-18） |

**差异声明**：最近邻 A 已经做了「监管变动/不确定性 → 竞争（市场势力）」这一因果位形，且是在银行个体、跨国（亚洲 8 国）样本上做的；最近邻 B 已经在中国样本里把「集中度」与「EPU」放进同一个风险方程。两者都没做的是：把 **HHI/Lerner 这类集中度指标当作被解释变量**，并识别「监管不确定性 → 行业集中度」的结构性渠道（退出、并购、进入抑制）。因此本 gap 的独立空间只剩三处：①因变量换成集中度（而非竞争度估计值）；②渠道识别（并购/退出）；③换用新闻型或调查型不确定性指数。**若只做①+③，差异接近测量替换，需在人工闸口重点审视。**

### 检索覆盖说明

- 库：OpenAlex API（`title_and_abstract.search`；组合 `"regulatory uncertainty" AND "market power"` → 14 条，无银行业相关命中；AND `bank` AND `concentration` → 5 条，全为无关领域）；网页检索聚合 ScienceDirect / Wiley / Springer / Emerald / SSRN / RePEc / SUERF / 央行工作论文。
- 关键词（多组）：`regulatory uncertainty bank market power`、`economic policy uncertainty bank concentration`、`bank consolidation regulatory uncertainty`、`bank merger regulatory uncertainty`、`uncertainty and bank market structure entry`、`"policy uncertainty" "bank concentration" dependent variable`。
- 时间范围：不限（实际命中集中在 1985–2026）。
- 未覆盖：WoS / Scopus / CNKI（无权限）；Semantic Scholar（429）。
- 反证边界：**没有**找到比我列出的两篇更贴近「监管不确定性 → 集中度」的期刊论文。

### 最近邻与线索（供人工复查）

1. **Ferrari, A. & Badunenko, O. (2026)**，*Prudential regulation, stabilization and bank competition: Short and long run evidence from Asia*，SUERF Policy Brief No. 1471（2026-06-11）。关键词自标 `regulatory uncertainty`；发现「监管变动频率（regulatory variability）与长期竞争显著负相关，收费业务尤甚」。→ [SUERF 页面](https://www.suerf.org/publications/suerf-policy-notes-and-briefs/prudential-regulation-stabilization-and-bank-competition-short-and-long-run-evidence-from-asia/)。**注意：这是政策简报，完整论文作者称可向 Loughborough 索取，尚未见期刊版**——这是它不能直接判死 G-01 的唯一理由。
2. **周爱民、刘欣蕊（2021）**《经济政策不确定性、银行集中度与银行风险》，《经济理论与经济管理》41(3): 10–25（CSSCI）。发现「集中度在 EPU 对银行风险的影响中具有调节效应」。→ [期刊页](http://jjll.ruc.edu.cn/CN/Y2021/V41/I3/10)。
3. **Liu, Amy Z. (2026)**，*Regulatory Stringency and Bank Consolidation: Evidence from a Text-Based Index*，Princeton 经济系本科毕业论文（导师 Jonathan Payne）。文本型监管严格度指数 1995–2025 → 银行合并/行业结构。→ [Princeton 论文库](https://theses-dissertations.princeton.edu/entities/publication/30a5e65c-f68e-456b-905d-8f8db4d997a3)。**非同行评议，仅作线索。**

---

## G-02 · 相邻

**候选原文**：三条测量路线（FRPU 指数 / 事件窗口 / 文本）结论不可比，缺同一数据上的对照。
**锚点**：Killins et al. (2020)；Hendricks & Neilson (2016)；Solanki (2025)。

**三档结论：相邻**。「不同不确定性指标彼此不一致」这件事本身已被系统研究，甚至已被量化；但没有找到「在同一银行样本上并置 FRPU 连续指数 / 监管事件窗口 / 文本度量三条路线并比较符号与量级」的研究。差异不在数据情境，而在**对照设计的对象**（指标之间 vs. 测量路线+识别策略之间）。

### 最近邻逐项对比

| 维度 | 最近邻 A：Azqueta-Gavaldón, Diakonova, Ghirelli & Pérez (2026) | 最近邻 B：Tinbergen DP 22-069《Commonality in uncertainty measures》 | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 文本型（EPU 类）与市场型（VIX、CLIFS）不确定性指标为何给出冲突信号；用新闻叙事重建一致性 | 各类不确定性度量之间有多少共同成分（相关结构、类内/类间分块） | 三条**监管**不确定性测量路线在**同一银行数据**上的结论可比性 | A、B 的问句是「指标为何不一致/有多少共性」；本 gap 的问句是「换一条测量路线，结论（符号、量级、显著性）会不会翻转」——后者是**结论稳健性**问题，不是指标一致性问题 |
| 理论机制 | 每个指标捕捉不确定性的不同维度，分歧是特征而非缺陷 | 无行为机制，纯测量统计 | 需指定：路线差异通过「外生性假设」（事件窗口）与「信息集」（新闻文本）影响估计 | A 明确否定「某一指标更优」，本 gap 若预设「三条路线应有同一答案」，理论上与 A 相悖，需先处理 |
| 方法 | 文本叙事重构 + 指标比较 | 相关矩阵、主成分/共同成分分解 | 同一回归样本上换三种度量，比较系数 | A、B 不做结果变量回归；本 gap 必须接银行结果变量才成立 |
| 数据情境 | 欧元区/西班牙宏观，非银行个体 | 跨国宏观不确定性指标集合 | 银行个体数据（US 或跨国） | 情境不同，但这是本 gap 唯一的实质差异来源——**需警惕：若差异只来自「换成银行数据」，按 verifier 口径属实质伪空白** |

**差异声明**：最近邻证明了「指标不一致」是常态（平均相关仅 40.8%，类内 63% / 类间 34%），但停留在**指标层面**；本 gap 要求的是**测量路线层面**的对照，且要落在银行结果变量上。可站住的差异是：①把「事件窗口的外生性识别」与「连续指数的跨期可比性」当作两种**识别策略**而非两种指标来比较；②给出「同一问题、同一数据、三条路线」的系数对照表。不可站住的版本：只是把 A/B 的相关分析搬到银行数据上重做一遍。

### 检索覆盖说明

- 库：OpenAlex（`"regulatory uncertainty" AND "event study"` → 15 条，均为学位论文/加密资产/能源类，无银行三路线对照）；网页检索聚合 Elsevier / Wiley / Emerald / Springer / SSRN / 央行工作论文。
- 关键词：`measuring regulatory uncertainty banks news index event study comparison`、`alternative measures of policy uncertainty compared same sample bank lending`、`uncertainty measures do not agree correlation EPU VIX text event study`、`comparison regulatory uncertainty proxies same data banks conclusions differ`、`three measures of regulatory uncertainty disagree bank lending`。
- 时间范围：不限（命中 2016–2026 为主）。
- 未覆盖：WoS / Scopus（无权限）；S2 限流。
- 判「相邻」而非「候选真空白」的理由：已存在两篇直接研究「指标不一致」的工作，属近似工作；只是对照对象不同。

### 反证线索 / 最近邻出处

1. **Azqueta-Gavaldón, A., Diakonova, M., Ghirelli, C. & Pérez, J. J. (2026)**，*Diverging signals from economic uncertainty measures: Uncovering coherence through news narratives*，Banco de España, Documentos de Trabajo，DOI [10.53479/43045](https://doi.org/10.53479/43045)。核心主张：指标分歧「不是缺陷而是特征」，各指标捕捉不同维度。
2. **Tinbergen Institute Discussion Paper 22-069**，*Commonality in uncertainty measures*。量化结论：指标平均相关 40.8%，类内 63.0%、类间 34.0%。→ [PDF](https://papers.tinbergen.nl/22069.pdf)。
3. **Ho, T., Lee, E., Lobo, G. J. & Zhu, Z. (2024)**，*Is the mispricing of bank earnings related to financial regulation uncertainty?*，*Journal of Accounting and Public Policy*，DOI [10.1016/j.jaccpubpol.2024.107180](https://doi.org/10.1016/j.jaccpubpol.2024.107180)（池内 #23）。**这篇已在同一数据上做两两对照**：把其他政策不确定性指数对 FinU 回归取残差（XPU）以正交化——是「同一数据上的指数对照」的现成先例，虽不是三路线并置。
4. 方法侧对照物（池内已有）：Gissler, Oldfather & Ruffino (2016, *JME*) 用银行自报的监管不确定性感知（调查/感知路线）；Solanki (2025, SSRN) 用文本路线；Hendricks & Neilson (2016) 用 Basel III 事件窗口。

---

## G-04 · 伪空白

**候选原文**：缺跨国银行个体面板：现有证据分散在法国、越南、台湾、美国各自样本。
**锚点**：Vansteenberghe (2025)；Huynh (2024)；Yu, Wu & Zhao (2025)。

**三档结论：伪空白**。跨国银行个体面板不但存在，而且**池内就有一篇标题写着「global evidence」**——这条候选与自己的语料自相矛盾。

### 反证线索（作者 / 年份 / 期刊 / 发现 / 链接）

| # | 文献 | 期刊 | 样本 | 发现 | 链接 |
|---|---|---|---|---|---|
| 1 | **Samarasinghe, A. & Ahmed, A. D. (2025)**，*Economic Policy Uncertainty–Bank Risk Nexus: Cross-Country Evidence* | *Accounting & Finance*（Wiley），DOI 10.1111/acfi.70069 | **600 家商业银行，70 个发达与发展中国家，2001–2021** | 文本词频型 EPU 与银行系统性风险（SRISK、MES 1%/5%）**正相关**；媒体自由度放大该效应，社会信任缓解之 | [DOI](https://doi.org/10.1111/acfi.70069) |
| 2 | **Ali, M. H., Uddin, M. A., Rahman, M. A. & Hassan, M. K. (2026)**，*From uncertainty to banking instability: global evidence* | *Journal of Banking Regulation*，DOI 10.1057/s41261-026-00316-2 | 全球样本 | 「不确定性 → 银行业不稳定」的全球证据 | [DOI](https://doi.org/10.1057/s41261-026-00316-2)　**← 池内 #10，与本 gap 直接冲突** |
| 3 | **Nasim, A., Downing, G. & Nasir, M. A. (2026)**，*The role of uncertainty, regulatory and economic environment and quantitative tightening in banks' performance* | *International Journal of Finance & Economics*，DOI 10.1002/ijfe.3128 | **G7 + E7，2001–2020** | 不确定性、监管与经济环境、货币政策 regime 共同作用于银行绩效（多指标） | [DOI](https://doi.org/10.1002/ijfe.3128)　**← 池内 #12** |
| 4 | **Shabir, M., Jiang, P., Shahab, Y. & Wang, P. (2023)**，*Geopolitical, economic uncertainty and bank risk: do CEO power and board strength matter?* | *International Review of Financial Analysis* | **574 家银行，19 国，2009–2020** | 经济与地缘政治不确定性影响银行风险；CEO 权力/董事会强度调节 | 经引文索引命中，未取到 DOI，请人工核 |

**结论要点**：候选陈述「现有证据分散在法国、越南、台湾、美国各自样本」在事实上不成立——至少在 2023 年之后已有多篇 19–70 国的银行个体面板。#1 更是直接用**文本型**不确定性度量做 70 国面板，同时覆盖了本 gap 的「跨国」诉求与 G-02 的「文本路线」。

### 残余口径（事实陈述，不构成判定）

以 **FRPU（Baker 等「金融监管」新闻子指数）** 为自变量、跨国的银行个体面板，本轮**未命中**。但这更可能是**数据可得性**问题（FRPU 国家级序列覆盖面远窄于 EPU），而不是文献空白——候选陈述如果把「跨国面板」偷换成「跨国 FRPU 面板」，需要另行论证 FRPU 在多少国家可得。

### 检索覆盖说明

- 库：OpenAlex（DOI 精确查询 + `title_and_abstract.search`）；网页检索聚合 Wiley / Taylor & Francis / Springer / Emerald / RePEc。
- 关键词：`economic policy uncertainty and bank stability cross-country panel`、`regulatory uncertainty bank panel cross-country emerging markets`、`policy uncertainty bank risk taking multinational panel`、`"financial regulation policy uncertainty" cross-country bank panel FRPU international`。
- 时间范围：不限（重点看 2021–2026）。
- **内部一致性检查**（本批新增步骤）：对每条候选反查 `screened.csv` 拟纳入清单与 `90-final.md`，看池内是否已含反例。G-04、G-18 均由该步骤直接命中。

---

## G-06 · 相邻

**候选原文**：结果变量各自为政（波动/崩盘/韧性/利差/利润/合规成本），缺统一比较框架。
**锚点**：综述 §4、§5 各节。

**三档结论：相邻**。有两篇「框架/综述」类工作可作为最近邻：一篇是监管不确定性的**概念-建模框架**，一篇是 EPU 与银行业的**文献综述**。但两者都没有做「把六类结果变量映射到同一可比尺度」这件事。

### 最近邻逐项对比

| 维度 | 最近邻 A：Bäuerle, Branger, Chen & Gehde-Trapp (2026) | 最近邻 B：Ozili (2021) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 如何一致地在资产配置与资产定价模型中刻画监管不确定性；何时它只是现金流、何时要求风险溢价 | EPU 对银行的影响有哪些主题、进展到哪、未来可做什么 | 银行侧**结果变量**（波动/崩盘/韧性/利差/利润/合规成本）互不可比，缺统一比较框架 | A 的对象是**模型入口**（理论），B 的对象是**研究主题**（文献）；本 gap 的对象是**结果变量的可通约化**（测量/评价） |
| 理论机制 | 四入口：现金流动态、信念与学习、监管约束（含税）、中介资本与流动性约束 | 无统一机制框架，按主题罗列（信贷供给下降、贷款重新定价等） | 要求跨机制的结果变量对齐（同一机制下的不同结果变量如何排序） | A 提供了最接近的「共同语言」，但其语言是**建模语言**，不是**结果变量分类学** |
| 方法 | 概念框架（无实证） | 叙述性文献综述 | 需可比性矩阵 / 共同度量 / 元数据编码 | 三者都是「非实证」，方法层面差异不大——**这是本 gap 的软肋：容易被读成「再写一篇综述」** |
| 数据情境 | 覆盖金融监管、气候政策、税收、保险四个域 | 银行业 | 银行业，六类结果变量 | A 域更宽但不落银行结果变量；B 落银行但不做变量对齐 |

**差异声明**：最近邻 A 已经提供了「连接理论建模、测量与实证分析的共同语言」——这与本 gap 的措辞高度重叠，是本批里**最危险的重叠**。可站住的差异只有一条：A 的框架回答「监管不确定性如何进入模型」，本 gap 要回答「同一个冲击下，六类结果变量的效应量级是否可比、能否换算」。若不能给出可操作的换算/对齐方案（例如统一到「等价基点」或「等价资本冲击」），本 gap 会退化为「Bäuerle 框架的银行版导言」。

### 检索覆盖说明

- 库：OpenAlex、网页检索（Emerald / Springer / Wiley / Elsevier / IGI Global / RePEc）。
- 关键词：`systematic literature review policy uncertainty bank performance meta-analysis`、`review bank risk stability under uncertainty fragmented outcomes comparability`、`survey bank behavior under uncertainty outcome variables comparison framework`、`Ozili economic policy uncertainty in banking literature review`。
- 时间范围：不限。
- 未命中：把「六类结果变量」做统一换算或元分析的实证/方法论文（本轮未见）。

### 最近邻出处

1. **Bäuerle, N., Branger, N., Chen, A. & Gehde-Trapp, M. (2026)**，*Regulatory Uncertainty: Asset Allocation and Asset Pricing*，*Journal of Business Economics*（Springer），DOI [10.1007/s41471-026-00257-6](https://doi.org/10.1007/s41471-026-00257-6)（池内 #14）。把监管不确定性定义为「关于监管的**设计、时点、实施、解释、执行**的不确定性」，并给出四个建模入口与「connecting theoretical modeling, measurement, and empirical analysis」的定位。
2. **Ozili, P. K. (2021)**，*Economic Policy Uncertainty in Banking: A Literature Review*，载 *Handbook of Research on Financial Management During Economic Downturn and Recovery*（IGI Global），第 15 章，pp. 275–290；工作论文版 MPRA 108017。→ [EconPapers](https://econpapers.repec.org/paper/pramprapa/108017.htm)。

---

## G-07 · 伪空白

**候选原文**：「监管」来源未单列：FRPU 把财政/货币/贸易/监管混装，无法回答监管单独贡献。
**锚点**：Killins et al. (2020)；Bäuerle et al. (2026)。

**三档结论：伪空白**。这条候选的前提陈述与 Baker–Bloom–Davis 的实际构造不符，且「分离监管来源的单独贡献」已有现成做法。

### 反证线索

| # | 线索 | 要点 | 链接 |
|---|---|---|---|
| 1 | **Baker, Bloom & Davis (2016) 的分类 EPU 数据** | BBD 已单独发布 **12 个类别子指数**，其中第 9 类为 `regulation`、第 10 类为 **`financial regulation`**；FRED 序列号 `EPUFINREG`。→ 「监管来源未单列」**直接不成立**：**FRPU 本身就是从「金融监管」类新闻单独抽取的子指数，不是财政/货币/贸易的混合物** | [FRED EPUFINREG](https://fred.stlouisfed.org/series/EPUFINREG)、[分类 EPU 方法页](https://www.policyuncertainty.com/categorical_epu.html) |
| 2 | **Ho, T., Lee, E., Lobo, G. J. & Zhu, Z. (2024)**，*JAPP*，DOI 10.1016/j.jaccpubpol.2024.107180 | 把其他政策不确定性指数**对 FinU（FRPU）正交化**取残差构造 XPU，并据此**分别**估计 monetary / taxation / sovereign debt / government expenditure / trade policy 各类不确定性的效应。→ 「监管单独贡献」已有可操作分解方案（池内 #23） | [DOI](https://doi.org/10.1016/j.jaccpubpol.2024.107180) |
| 3 | **GovCEPU (2026)**，*Government-Sourced Categorical Economic Policy Uncertainty*，*International Review of Economics & Finance* | 从政府公文（而非新闻）构造分类不确定性指数（monetary / fiscal / trade…），明确以「disentangle the sources of uncertainty」为卖点，并接到银行 **loan loss provisions 与 risk-taking**（越南为测试案例） | [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1059056026010804) |
| 4 | **Sinclair, T. M. & Xie, Z. (2021/2023)**，*Sentiment and Uncertainty about Regulation*，GW Regulatory Studies Center 工作论文 | 用 7 家美国报纸 60.8 万篇监管类新闻（1985–2021）构造监管情绪与**监管不确定性**月指数，并给出 **14 个监管政策领域**的分类指数。→ 监管不确定性不仅单列，还做了领域内分解 | [PDF](https://www.clevelandfed.org/-/media/project/clevelandfedtenant/clevelandfedsite/events/conference-on-real-time-data/zhoudan-xie-paper.pdf) |

**判死依据**：候选的核心断言（FRPU 混装财政/货币/贸易/监管）与数据构造事实相反；即便退一步把它读成「需要分离监管的净贡献」，Ho et al. (2024) 的正交化与 GovCEPU 的分类指数都已给出做法。

**给人工的一条提示（事实层面）**：若这条候选的原意是「**监管事件**的净效应（而非新闻词频）如何与财政/货币事件分离」，那是一个**不同的**问题，与现有陈述不是同一命题，需要重写后才能重新核验——本轮不对此作判定。

### 检索覆盖说明

- 库：OpenAlex（DOI/题名精确查询）；网页检索（FRED、policyuncertainty.com、Elsevier、Wiley、RePEc、Cleveland Fed）。
- 关键词：`policy uncertainty category decomposition fiscal monetary trade regulation separate effects banks`、`Baker Bloom Davis category EPU subindices regulation financial regulation separate`、`financial regulation policy uncertainty FRPU construction`。
- 时间范围：1996–2026（BBD 指数构造文献起点）。
- 说明：本条的判定主要依赖**数据构造事实**（分类指数存在与否），不依赖文献检索的完整性——因此可信度高于本批其他条目。

---

## G-11 · 相邻

**候选原文**：监管不确定性的「解释/执行」维度（定义五维中的后两维）没有被单独测量。
**锚点**：Bäuerle, Branger, Chen & Gehde-Trapp (2026) 的五维定义（design / timing / implementation / interpretation / enforcement）。

**三档结论：相邻**。这是本批里最接近「真空白」的一条，但**「没有被单独测量」的强表述站不住**：已有工作在银行监管情境下，把「监管者对规则的解释与适用」操作化为可测量的离散度。可保留的是更窄的命题：后两维没有被**拆开**、也没有与其他三维**并置比较**。

### 最近邻逐项对比

| 维度 | 最近邻 A：Eckley, Francis & Mathur (2019/2021) | 最近邻 B：Hoffmann, Trautmann & Schneider (2008) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 围绕监管要求的不确定性 → 银行自愿持有超额资本 | 给出监管不确定性的**分类学**，并在 EU ETS 情境中检验各维度的可感知性 | 「解释」与「执行」两维是否被单独测量、能否与 design/timing 分离 | A 已经把「解释/适用」定义为不确定性的一个来源并测量之；B 把 implementation 单列为维度。**两者都没有把 interpretation 与 enforcement 分开**，这正是本 gap 的落点 |
| 理论机制 | 银行对「监管者如何理解其风险、如何解释与适用规则」的不确定性 → 预防性持资本 | Miles–Snow 环境不确定性 + 四维分类（basic direction / procedural / implementation / interdependence） | 需指定：解释不确定性 vs 执行不确定性作用于银行行为的机制差异（如前者影响合规成本预期，后者影响处罚概率分布） | A 把「解释 + 适用」合并为一个不确定源，未做机制拆分；B 是概念分类，无银行行为机制 |
| 方法 | 用**银行特定最低资本要求（supervisory top-ups）的离散度**度量不确定性；英国机密监管数据，面板回归，1989–2013 | 问卷 + 分类学（EU ETS 企业调查） | 未指定；候选指向「单独测量」，可能需要文本/调查/监管处罚数据 | A 的度量是**跨银行离散度**（同一规则下的差异化适用），这是「解释/执行」维度的直接代理；本 gap 若另造文本指数，需说明为何离散度不足以刻画 |
| 数据情境 | 英国银行，机密监管数据 | 欧盟 ETS 覆盖企业（非银行） | 银行业（未指定国家） | A 已是银行监管情境，情境差异不成立；差异只能来自「拆分两维」与「跨维度比较」 |

**差异声明**：最近邻 A 已经在银行监管数据上把「监管者对规则的解释与适用」的不确定性做成了两个可测量指标之一（原话：*"uncertainty surrounding the supervisor: specifically, their understanding of the risks facing the bank and interpretation and application of rules to the bank"*），并用银行特定要求的离散度实现。因此「后两维没有被单独测量」**过强**。仍未被覆盖的是：①把 interpretation 与 enforcement **拆成两个独立测量**（A 把二者合并）；②把五维放在**同一银行样本**上并置，检验哪一维的解释力更强（Hoffmann 是概念分类，A 只测两维）；③用文本/时序口径（而非跨银行横截面离散度）构造可与其他维度时间序列对接的指数。这三点构成可站住的差异。

### 检索覆盖说明

- 库：OpenAlex（`"regulatory uncertainty" AND "market power"`、`"regulatory uncertainty" AND "event study"` 等组合）；网页检索（Elsevier、Springer、Emerald、SSRN、RePEc、央行/监管机构工作论文、GW Regulatory Studies Center）。
- 关键词：`regulatory enforcement uncertainty measure index banks supervision`、`"enforcement uncertainty" index measure`、`"supervisory uncertainty" measure banks`、`"regulatory discretion" uncertainty measure banks`、`regulatory uncertainty determinants dimensions ambiguity enforcement discretion`、`Hoffmann Trautmann Hamprecht regulatory uncertainty four categories`。
- 时间范围：不限（命中 2008–2026）。
- 未命中：把 interpretation 与 enforcement 作为**两个独立变量**测量的研究；用文本方法专门测「执行不确定性」的银行研究。
- 相邻判断的边界：本轮只命中「合并测量」与「概念分类」两类工作，因此判**相邻**而非伪空白；若人工读 A 的原文后认为其度量实质只覆盖「解释」而不含「执行」，则本 gap 可上调为候选真空白——**该判断依赖原文 §4 的度量细节，本轮未取得全文**。

### 最近邻出处

1. **Eckley, P., Francis, W. & Mathur, A.**，*In the danger zone! Regulatory uncertainty and voluntary bank capital surpluses*——池内 #17（2019 工作论文版）；会议/工作论文版见 [EFM 2021 PDF](https://aakritimathur.github.io/Dangerzone/efm2021_uncertainty_and_voluntary_bank_capital_surpluses.pdf)、[Graduate Institute JMP 版](https://www.graduateinstitute.ch/sites/internet/files/2019-10/mathur_jmp_Sep2019.pdf)。**期刊出处待人工确认**（两个版本文件名指向不同年份，池内记录为 2019 年）。
2. **Hoffmann, V. H., Trautmann, T. & Schneider, M. (2008)**，*A taxonomy for regulatory uncertainty—application to the European Emission Trading Scheme*，*Environmental Science & Policy* 11(8): 712–722，DOI [10.1016/j.envsci.2008.07.001](https://doi.org/10.1016/j.envsci.2008.07.001)。
3. **对照物（测「水平」而非「不确定性」）**：Barth 等 World Bank *Bank Regulation and Supervision Survey* 的 **supervisory power index**；World Bank WGI 的 **regulatory quality**；会计领域的 **ISIDRO / accounting enforcement** 指标。这些是执法强度/质量的**水平**度量，不是围绕执法的**不确定性**度量——这一区分本身可作为本 gap 的立论支点（事实陈述）。

---

## G-18 · 伪空白

**候选原文**：样本偏发达国家；新兴市场只有越南面板与台湾个案。
**锚点**：Huynh (2024, 越南)；Yu, Wu & Zhao (2025, 台湾)。

**三档结论：伪空白**。新兴市场不但有跨国银行面板，而且是 2023 年以来这一支文献最密集的方向之一；池内 #12 的 G7+E7 样本本身就构成反例。

### 反证线索

| # | 文献 | 期刊 | 样本（新兴市场部分） | 发现 | 链接 |
|---|---|---|---|---|---|
| 1 | **Geopolitical risk, economic policy uncertainty, and bank stability in BRICS countries (2023)** | *Cogent Economics & Finance*，DOI 10.1080/23322039.2023.2290368 | **金砖国家 105 家商业银行，2009–2021（1,365 观测）** | panel VAR + system GMM：地缘政治风险与 EPU 均**降低**银行稳定性；按国家分两组面板比较 | [DOI](https://doi.org/10.1080/23322039.2023.2290368) |
| 2 | **Samarasinghe & Ahmed (2025)**，*EPU–Bank Risk Nexus: Cross-Country Evidence* | *Accounting & Finance* | **70 个发达与发展中国家，600 家银行，2001–2021** | 文本词频 EPU → 系统性风险（SRISK/MES）正相关 | [DOI](https://doi.org/10.1111/acfi.70069) |
| 3 | **Nasim, Downing & Nasir (2026)**，*The role of uncertainty, regulatory and economic environment and quantitative tightening in banks' performance* | *IJFE* | **G7 + E7，2001–2020** | 不确定性、监管环境与 QT 共同影响银行绩效 | [DOI](https://doi.org/10.1002/ijfe.3128)　**← 池内 #12，与候选直接冲突** |
| 4 | **GovCEPU (2026)**，*Government-Sourced Categorical Economic Policy Uncertainty* | *International Review of Economics & Finance* | **越南**（政府公文型分类指数） | 货币/财政不确定性显著影响银行 **loan loss provisions 与 risk-taking**；定位为对「聚合新闻型指标」的替代 | [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1059056026010804) |
| 5 | **Navigating bank risk-taking under excess liquidity: the moderating role of EPU (2024)** | *Cogent Economics & Finance*，DOI 10.1080/23322039.2024.2422958 | **33 个国家/地区，445 个国家层观测** | EPU 调节超额流动性与银行风险承担的关系；跨国异质性含新兴市场 | [DOI](https://doi.org/10.1080/23322039.2024.2422958) |
| 6 | **Shabir, Jiang, Shahab & Wang (2023)** | *International Review of Financial Analysis* | **19 国，574 家银行，2009–2020** | 经济与地缘政治不确定性 → 银行风险，CEO 权力与董事会强度调节 | 经引文索引命中，DOI 待人工核 |

**结论要点**：候选的「只有越南面板与台湾个案」在事实上已被推翻至少 5 次。#1 是新兴市场专项跨国面板，#3 是**池内已收录**的 G7+E7 样本。此外 #4 说明「越南」这条线也已经从「单一面板」推进到「分类不确定性 + 银行结果」。

### 检索覆盖说明

- 库：OpenAlex、网页检索（Taylor & Francis、Wiley、Springer、Elsevier、RePEc）。
- 关键词：`economic policy uncertainty and bank stability cross-country panel evidence`、`policy uncertainty bank risk emerging markets panel`、`BRICS bank stability EPU geopolitical risk`、`regulatory uncertainty bank panel emerging markets`。
- 时间范围：不限（命中集中在 2021–2026）。
- 内部一致性检查：命中池内 #12（G7+E7）。

---

## 本批小结

### 计数

| 判定 | 条目 | 数量 |
|---|---|---|
| **伪空白** | G-04、G-07、G-18 | **3** |
| **相邻** | G-01、G-02、G-06、G-11 | **4** |
| **候选真空白** | （无） | **0** |
| 合计 | | 7 |

### 需要人工重点复核的条目（按优先级）

1. **G-07 —— 优先复核「命题是否写错」而非「有没有人做」**。判定依赖的是指数构造事实：BBD 已单列 `regulation` 与 `financial regulation` 分类指数（FRED `EPUFINREG`），FRPU 不是「财政/货币/贸易混装」。若团队原意是「监管**事件**的净效应分离」，这是一个新命题，需重写后重新送核验；按现文本，该条无法成立。
2. **G-04 与 G-18 高度重叠，应合并复核**。两条都指向「样本覆盖/面板结构」，反证文献大量重合（Samarasinghe & Ahmed 2025、Nasim et al. 2026、Shabir et al. 2023 同时出现在两条的反证里）。此外两条均可由**池内文献**自证（#10「global evidence」、#12「G7+E7」），说明抽取阶段的「池内→文献」外推出了问题，建议审查同批其他条目的抽取记录。
3. **G-01 —— 复核「差异是否只是测量替换」**。最近邻 Ferrari & Badunenko (2026) 已把「监管变动 → 竞争」做完，且样本是 8 个亚洲经济体的银行个体数据。唯一未被覆盖的是「集中度（HHI/Lerner）作为内生结果」与「并购/退出渠道」。**另一个风险点：该文目前只是 SUERF 政策简报，期刊版尚未出现——若期刊版落地且用了 HHI/Lerner，本条应重新判定。**
4. **G-11 —— 判定对一篇原文的度量细节敏感**。我把 Eckley–Francis–Mathur 的「supervisory top-ups 离散度」读作「解释/适用」维度的测量；若人工读 §4 后认为它只覆盖「解释」不含「执行」，本条应上调为候选真空白。本轮未取得该文全文，这是本批**唯一一处判定可能因原文细节而翻转**的地方。另需确认该文的正式期刊出处（池内记 2019，PDF 文件名标 efm2021）。
5. **G-06 —— 与 Bäuerle et al. (2026) 的重叠风险最高**。该文自述要提供「connecting theoretical modeling, measurement, and empirical analysis」的共同语言，与本 gap 措辞几乎同义；差异只剩「结果变量的可通约化」。若拿不出可操作的换算方案，这条容易被读成「给已有框架写导言」。
6. **G-02 —— 唯一需要方法论证而非文献论证的条目**。文献层面只有「指标不一致」的近似工作；能否站住取决于能否把「事件窗口的外生性」与「连续指数的可比性」论证为两种**识别策略**的冲突，而不只是两种指标的选择。

### 对核验流程本身的两条观察

- 本批 3 条伪空白里 2 条可由池内文献自证，说明 `20-gaps-draft.md` 的抽取环节缺一道「池内反例回扫」。建议批 2 前补上（我已对本批做了这一步）。
- 29 篇池中有 11 篇只有题名级证据（`20-gaps-draft.md` 第 36 行已自述）。本批 4 条「相邻」全部依赖池外检索才成立——**只靠 29 篇池无法完成新颖性判定**，这是方法论层面的结论，不只是本批的结论。
