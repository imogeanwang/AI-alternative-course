# 批 2b 核验（G-17~G-20）

> 角色：gap-verifier（**只核验不裁决**）。
> 输入：`20-gaps-draft.md`（G-17–G-20 原文）、`corpus/10-pool.md`（25 篇池）、`corpus/30-notes/`（25 篇摘要）、`35-paper-notes.md`（印度/EU 全文精读）、`verify-macro-b1.md`（判定口径）、`verify-macro-b2.md`（G-11、G-12）、`verify-macro-b2a.md`（G-13 起，本文件不重复）。
> 核验时间：2026-12-08。
> 判定口径（沿用批 1/2）：**伪空白** = 已有文献做过同一问题（给作者/年份/出处/发现，可复核）；**相邻** = 有近似工作但未完全覆盖（1–2 篇最近邻 + 研究问题/方法/数据/测量口径逐项对比 + 差异声明）；**候选真空白** = 未发现反证与近似工作（附检索覆盖说明，标「待人工抽查」）；**存疑** = 证据不足，升级人工。
> 证据分级：`[摘要]` / `[全文片段]` / `[题名级]` / `[检索片段]` / `[转引]`。

## 本批方法说明

1. 每条先做**池内回扫**（23 篇独立文献；`#03`=`#12`、`#17`=`#23` 为重复），再查池外（OpenAlex `title_and_abstract.search` 为主，网页检索为辅）。
2. 本轮特别标注**「命题与锚点是否对得上」**：本批 4 条里有 3 条（G-18、G-19、G-20）的问题出在**抽取时把命题记串**（estimand 混用 / 对象错位 / 归属错误），而非文献空白——这类错误在裁决阶段修不好，必须在正文写作前逐句核对锚点原文。
3. 工具限制：OpenAlex 无 key（共享日额度，`fulltext.search` 噪声极大，已改用 `title_and_abstract.search`）；PDF 不可抓取（`application/pdf` 直接报错，只能读检索引擎返回的片段）；IMF eLibrary 直连 403；无 WoS/Scopus/CNKI 权限。

---

## G-17 · 存疑，升级人工（「只有能拿到文件的国家被编码」是**已被承认的 caveat**；「覆盖与国家选择相关」则查不到任何实证检验）

**候选原文**：数据可得性偏差：只有能拿到文件的国家被编码，覆盖与国家选择相关。
**锚点**：《India》(2026)、《CESEE》(2020)。

### 池内回扫（25 篇）→ 这半句在池内**已经被作者自己写出来**，属已知限制而非未知

- `#02` **Coulier & De Schryder (2024, *JIMF* 142)**：`35-paper-notes.md` 记录其自述边界——*「无法为全部工具构造强度指数（类别 8–11 缺数据）；只覆盖有数据的国家；样本期内只有 14 次借款人工具变化」*。**[全文片段]** → 「只有能拿到文件的国家/工具被编码」是**作者自述的方法边界**。
- `#08` **Alam et al. (2019) / iMaPP**：iMaPP 覆盖 134 国（36 AE + 98 EMDE），但附录 I Table 1 列的是「国家名单」、Table 2 只有 **66 个经济体**有平均 LTV 上限水平。**[摘要/检索片段]** → 同一库内「国家级覆盖」与「工具级覆盖」本就不同步。
- iMaPP 文档原话：*"**Data availability differs across time and countries, largely reflecting reporting differences**"*，并说明「观测数随时间改善，2000 年后尤其明显」。**[检索片段]** → 官方把差异归因于**报告差异**，而不是「国家被挑选」。
- `#01` **Eller et al. (2020, CESEE)**：11 个 CESEE 国家、1997–2018，逐条编码。其**在线附录**转述 MaPPED：*"provides extensive details about macroprudential policies conducted by **all current members of the EU**, as reported by the various national authorities … covers the period from **1951 to 2019** on a monthly basis"*。**[检索片段]** → 在 EU 一侧，MaPPED 是**全成员国、央行专家编码**，不存在「拿不到文件就不编」的国家选择；「按文件可得性取样」更贴近 Coulier & De Schryder 的自建编码与非 EU 国家。
- `#03`/`#12` **Devi & Bardhan (2026)**：数据 = RBI 通告 + IMF 年度 MaPP Survey；单国，本不存在跨国覆盖问题。[全文片段]
- 结论：候选把一条**池内已公开的方法论 caveat** 写成了「评价真空」。

### 池外检索 → 有「覆盖差异被文档化」，没有「覆盖偏差被检验」

- **IMF (2018)**，*The IMF's Annual Macroprudential Policy Survey—Objectives, Design, and Country Responses*（DOI [10.5089/9781498308410.007](https://doi.org/10.5089/9781498308410.007)，47 次被引）：题名即点明「国家回应（Country Responses）」。**[题名级]** → iMaPP 一类数据库的上游是**自愿申报 + 官方文件**，覆盖差异属设计属性。
- **MaPPED（Budnik & Kleibl 2018）**：ECB + 各国央行专家编码、覆盖 EU 全体成员、1951–2019 月度（经 `#01` 在线附录转述）。**[转引]**
- **负结果**：OpenAlex `title_and_abstract.search:macroprudential coverage` 命中 **149 条**，逐条标题筛查**未见**任何一篇研究「宏观审慎数据库的覆盖偏差 / 样本选择」；`macroprudential` + `data availability` / `selection bias` 的网页检索亦无命中。**[检索片段]**
- **未命中 ≠ 不存在**：本条的检验需要「覆盖矩阵 × 国家特征」的回归，属典型的数据工作论文题材，很可能以工作论文/央行内部报告形式存在但未被索引。

### 判定：**存疑，升级人工**

不判伪空白的理由：「覆盖受文件可得性约束」这半句在 `#02`、`#08` 都已被明说，作为「知识」不新；但作为**偏差**（覆盖是否与国家特征系统相关、是否扭曲跨国估计）**没有任何一端被证明或证伪**。也不判「候选真空白」：本条的前件已被文档化，真正剩下的只是「偏差量化」，且我无法排除未索引的工作论文。按任务口径（评论性条目、无实证反例不硬判死），升级人工。

**若人工决定保留，必须改写成可检验命题**（否则是一句正确但不可证伪的方法论评论）：

1. 用 iMaPP 的「国家 × 工具 × 月」**非缺失/非零矩阵**构造覆盖率指标；
2. 以「是否有该国官方文件/是否 AE/金融深度/央行透明度/是否做过 FSAP」回归覆盖率，检验是否可预测（= 选择偏差的存在性）；
3. 再把覆盖率作为权重或样本选择项重跑一条基准回归（Heckman / 逆概率加权），报告系数变动幅度（= 偏差的影响）。

### 检索覆盖说明

- 库/入口：OpenAlex（`title_and_abstract.search`；`macroprudential coverage` 149 条、`macroprudential decay` 7 条、`macroprudential policy database` 120 条）、网页检索（IMF eLibrary、AEA 2020 会议稿、OeNB、UGent biblio、Bundesbank）。
- 关键词：`macroprudential database coverage`、`data availability macroprudential`、`iMaPP countries sample`、`macroprudential policy index sample selection`。
- 时间范围：不限（命中 2012–2026）。
- **未覆盖**：WoS / Scopus / CNKI；IMF eLibrary 正文 403（只读到检索片段）；MaPPED 技术文档未通读；「覆盖率 × 国家特征」的专门检验未命中。

### 供人工复查的线索

1. **Coulier, L. & De Schryder, S. (2024)**，*Assessing the effects of borrower-based macroprudential policy on credit in the EU using intensity-based indices*，*JIMF* 142（[UGent 记录](https://biblio.ugent.be/publication/01HQJ8MXG6EP2BHQ9TFDJ3AQP3)）——「类别 8–11 缺数据、只覆盖有数据的国家」自述。**← 池内 `#02`** **[全文片段]**
2. **Alam, Z. et al. (2019)**，*Digging Deeper—Evidence on the Effects of Macroprudential Policies from a New Database*，IMF WP 19/66，DOI [10.5089/9781498302708.001](https://doi.org/10.5089/9781498302708.001)（附录 I Table 1–2：134 国 / 66 个经济体有 LTV 水平）。**← 池内 `#08`** **[检索片段]**
3. **IMF (2018)**，*The IMF's Annual Macroprudential Policy Survey—Objectives, Design, and Country Responses*，DOI [10.5089/9781498308410.007](https://doi.org/10.5089/9781498308410.007)。**[题名级]**
4. **iMaPP 覆盖原文**：「Data availability differs across time and countries, largely reflecting reporting differences」（iMaPP 方法附录，经 AEA 2020 会议稿版本复现）。**[检索片段]**
5. **MaPPED 覆盖范围**（经 `#01` 在线附录转述）：all current EU members、1951–2019、月度 → **反例线索：EU 侧并非「按文件可得性抽样」**。[在线附录](https://www.oenb.at/dam/jcr:a928c04a-661c-4965-ba31-efa8ec8acf0d/eller_online_supplement_feei_2_20.pdf)

---

## G-18 · 相邻（量级差异的**来源**在池内元分析里已有系统回答；且「不一致」这一前提本身未复算）

**候选原文**：CESEE 与 EU 对借款人工具效应的量级不一致，原因不明。
**锚点**：《CESEE》(2020)、《Assessing…EU》(2024)。

### 池内回扫（25 篇）→ 两条结论根本不在同一 estimand 上

| 项 | `#01` Eller et al. (2020, CESEE) | `#02` Coulier & De Schryder (2024, EU) |
|---|---|---|
| 样本 | 11 个 CESEE 国家，1997–2018 | 28 个 EU 经济体，2003–2019（[UGent 记录](https://biblio.ugent.be/publication/01HQJ8MXG6EP2BHQ9TFDJ3AQP3)） |
| 强度构造 | 自建强度调整 MPPI，**对措施逐条赋权**（在线附录给出各工具权重规则；与 Meuleman–Vander Vennet 生命周期赋权同族） | timing / scope / 定量阈值 / **法律可执行性**四维；按工具构造 intensity-based index |
| 识别 | 面板回归（信贷增速、房价增速） | 局部投影 16 季度 |
| 关键结论 | borrower-based（LTV/DSTI）**相对其它工具**「更大更稳健」 | **同一工具族内**：用强度指数时效应**约为 ±1 指数的两倍** |

- **「更大」是工具族之间的排序**（borrower-based vs capital/liquidity）；**「两倍」是同一族内测量口径之比**（强度指数 vs ±1 虚拟变量）。两者不是同一命题，无法直接构成「量级冲突」。
- 指数标度不可通约：生命周期累计指数**无上界且随维持期累加**（印度 `#03` 权重表「维持不变 +0.05」，`35-paper-notes.md` 全文精读），而 Coulier & De Schryder 的指数按工具分别构造、含 scope/阈值/约束力维度（是否归一化**未核**）。同一「1 个单位」在两边含义很可能不同。**[全文片段]**
- `#04` **Araujo et al. (2020, 6,000 estimates)** 就在池内，且已给出量级分散的**系统来源**（见下）。**[摘要]**
- 结论：池内即可看出「量级不一致」是**抽取时把两条不同命题并置**；要成立，必须先在同一 estimand 上复算。

### 池外最近邻

**最近邻 A：Araujo, Patnam, Popescu, Valencia & Yao (2020 / 2024)**，*Effects of Macroprudential Policy: Evidence from Over 6,000 Estimates*（IMF WP 20/67，DOI [10.5089/9781513545400.001](https://doi.org/10.5089/9781513545400.001)；期刊版 *JBF* 169 (2024)，DOI [10.1016/j.jbankfin.2024.107273](https://doi.org/10.1016/j.jbankfin.2024.107273)）。二者与池内 `#04` 为同一工作。摘要原话：

> "…estimates average effects to find i) statistically significant effects on credit, but with **considerable heterogeneity across instruments**; ii) weaker and more imprecise effects on house prices; iii) quantitatively **stronger effects in emerging markets and among studies using micro-level data**; … statistically significant evidence of **leakages and spillovers**. Other findings include relatively **stronger impacts for tightening than loosening** actions…" **[摘要]**

→ 这几条正好覆盖 CESEE（全 EM、宏观面板）与 EU（AE 为主、局部投影）之间的差异来源。「原因不明」在**一般层面**已被部分回答：差异可归因于工具、市场组、数据层级、动作方向、泄漏。

**最近邻 B：Bruno, Shim & Shin (2017)**，*Comparative assessment of macroprudential policies*，*JFS*，DOI [10.1016/j.jfs.2016.04.001](https://doi.org/10.1016/j.jfs.2016.04.001)（工作论文版 BIS WP 502，[PDF](https://www.bis.org/publ/work502.pdf)）：跨国、跨工具族的比较评估，是「哪类工具在哪类经济体更有效」的直接对照。**摘要被出版商隐去，只到题名级**（Semantic Scholar 返回 `abstract: null`），故不引用其具体结论。**[题名级]**

### 三档结论：**相邻**（附「前提待核」）

不判伪空白：没有任何一篇把「CESEE 式强度指数」与「EU 式 scope/约束力指数」放在**同一数据、同一 estimand** 上对账——这是本条唯一可能站住的部分。不判候选真空白：「量级不一致」这一前提本身未复算（两篇系数表都未读到），且元分析已给出多条系统解释。故判**相邻**，并把「前提是否成立」留给人工复算。

### 最近邻逐项对比

| 维度 | 最近邻 A：Araujo et al. (2020/2024) 元分析 | 最近邻 B：Bruno, Shim & Shin (2017) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 6,000+ 个估计的**平均效应与异质性来源** | 跨经济体、跨工具族的**相对有效性** | CESEE 与 EU 两篇的**量级为何不一致** | A 是「跨研究」的元回归；B 是「同一数据上的跨工具」对照；都不是两篇具体论文的对账 |
| 测量口径 | 标准化效应量（统一到可比的标准化尺度） | 工具虚拟/计数型指标 | 两套强度指数（生命周期累计 vs scope/约束力） | A 的标准化恰恰是本 gap 缺的那一步：把两套指数换算到同一尺度 |
| 数据情境 | 58 项研究、覆盖 AE/EM/宏观/微观 | 多国面板（题名级，样本细节未读） | 11 个 CESEE 国 + 28 个 EU 国（样本**重叠**：CESEE 国多属 EU28） | 样本重叠意味着「同一国家、不同指数」的对照**是可行的** |
| 核心发现 | 工具异质性大；EM 与微观数据更强；有泄漏/溢出；收紧强于放松 | 未读，不引 | —（一致性命题） | A 给出的每条异质性来源都可作为「原因」的候选解释 |

**差异声明**：可站住的差异 = 在**同一国家—季度、同一结果变量、同一识别策略**下，把 CESEE 式生命周期累计指数与 Coulier & De Schryder 式 scope/约束力指数并排估计，直接报告「同一政策事件的隐含强度比」并解释残差。不可站住的版本 =「量级不一致、原因不明」——(i) 两条结论是不同 estimand，未复算前不构成矛盾；(ii) 即使构成，元分析已给出多条系统解释（工具、市场组、数据层级、动作方向、泄漏）；(iii) 两套指数覆盖**重叠国家**（CESEE 11 国多为 EU 成员，⊂ EU28），「不一致」更可能是指数标度问题而非经济事实。**若复算后差异消失，本条应并入 G-02（四条测法对照）与 G-06（强度把效应放大约两倍），不单独计数。**

### 检索覆盖说明

- 库/入口：OpenAlex（`title_and_abstract.search`；`macroprudential intensity` 148 条、`macroprudential policy database` 120 条）、Semantic Scholar Graph API（取摘要）、网页检索（BIS、UGent、ScienceDirect、IMF）。
- 关键词：`borrower-based measures effectiveness credit`、`macroprudential meta-analysis effect size`、`comparative assessment macroprudential policies`、`intensity index credit growth magnitude`。
- **未覆盖**：CESEE 与 EU 两篇的**全文系数表**均未读到（PDF 不可抓；`#01` 只有摘要级、`#02` 只有 `35-paper-notes.md` 的精读摘要）→ 「量级」二字目前**没有可比数值支撑**，这是本条最大的证据缺口。
- 未用 WoS/Scopus/CNKI。

### 供人工复查的线索

1. **Araujo, J., Patnam, M., Popescu, A., Valencia, F. & Yao, W. (2020)**，IMF WP 20/67；期刊版 (2024) *JBF* 169: 107273。**← 池内 `#04`** **[摘要]**
2. **Bruno, V., Shim, I. & Shin, H. S. (2017)**，*Comparative assessment of macroprudential policies*，*JFS*，DOI [10.1016/j.jfs.2016.04.001](https://doi.org/10.1016/j.jfs.2016.04.001)；BIS WP 502 [PDF](https://www.bis.org/publ/work502.pdf)。**[题名级]**
3. **Coulier & De Schryder (2024)** 摘要原话：*"We construct new intensity-adjusted indices … able to capture the **restrictiveness and bindingness** … 28 European Union (EU) economies … from **2003 to 2019**"*；另有 *"the measured effects change by taking into account the various dimensions of the policy changes' intensity, including their **legal enforceability**"*。**← 池内 `#02`** **[摘要]**
4. **Eller et al. (2020)** 在线附录（权重规则、三套加权思路）→ 可用来把 CESEE 指数**换算**到与 EU 指数可比的尺度。[PDF](https://www.oenb.at/dam/jcr:a928c04a-661c-4965-ba31-efa8ec8acf0d/eller_online_supplement_feei_2_20.pdf)

---

## G-19 · 相邻（按字面「政策效力递减未被建模」**已被池内池外否掉**；只剩「指数权重不含折旧」这一窄读法）

**候选原文**：强度的「时间衰减」（政策效力随实施时间递减）未被建模。
**锚点**：《Anatomy》(2020)、《Narrative》(2020)。

### 池内回扫（25 篇）→ 「效力随时间递减」恰恰是这几篇的**输出**，不是缺项

- `#25` **Acharya, Bergant, Crosignani, Eisert & McCann (2020, NBER w27292)**：爱尔兰 LTI/LTV，监管贷款级数据；摘要到 *"mortgage credit is"* 处被源截断（具体设定未核），但「贷款级 + 政策前后」的设计本身就指向**逐期**效应路径。**[摘要]**
- `#24` **Rojas, Vegh & Vuletin (2020, NBER w27687)**：阿根廷/巴西/乌拉圭法定准备金，叙事识别（Narrative approach）→ 动态效应路径（具体设定未核，但叙事法在文献中标准配置就是 IRF/局部投影）。**[摘要]**
- `#02` **Coulier & De Schryder (2024)**：局部投影 **16 个季度** → 效应路径逐年给出。**[全文片段]**
- `#06` **Fernández-Gallardo & Lloyd (2026)**：叙事法 + 尾部（分位）传导，动态。**[题名级]**
- `#03`/`#12` **Devi & Bardhan (2026)**：权重表里「**维持不变 = +0.05**」，退出时「减掉生命周期累计值」。**[全文片段]** → **指数层面的假设是「不衰减、且随维持期单调累加」**：只要措施在维持，强度每年继续加 0.05。
- 结论：池内同时存在两种相反的时间假设——**效应在衰减（IRF），指数在累加（权重表）**。候选说的其实是后者。

### 池外检索 → 「效应衰减」有明确估计；「强度折旧」无专门文献

- **Zdzienicka, Chen, Diaz Kalan, Laséen & Svirydzenka (2015)**，*Effects of Monetary and Macroprudential Policies on Financial Conditions: Evidence from the United States*，IMF WP 15/288，DOI [10.5089/9781513519159.001](https://doi.org/10.5089/9781513519159.001)。检索片段原话：*"macroprudential policy tightening reduces bank credit by about **0.2 percent after 1 quarter and 1.6 percent after 6 quarters**. The impact **progressively decreases to disappear after 12 quarters**"*；另一处：*"the impact of macroprudential measures seems to be **more immediate, but short-lasting**"*。**[检索片段]**（PDF 不可抓，正文未通读）→ **衰减时程被显式估计**，且给出了「先增后减、约三年消失」的形状。
- **负结果（关键）**：OpenAlex `title_and_abstract.search:macroprudential decay` 仅 **7 条**且全部无关（尼日利亚公债、数字资产波动等）；`macroprudential policy effects persistence` **34 条**中无一篇以「强度/权重的时间衰减」为主题。**[检索片段]** → 「把衰减写进强度指标」这件事，确实**没有专门文献**。
- 相关但不同对象：**泄漏/套利**文献解释效应为何减弱——Aiyar, Calomiris & Wieladek (2014)，*Does Macropru Leak? Evidence from a UK Policy Experiment*，*JMCB* 46（[SSRN](https://doi.org/10.2139/ssrn.1992991)）；Reinhardt & Sowerbutts (2015)，*Regulatory Arbitrage in Action*（[SSRN](https://doi.org/10.2139/ssrn.2660121)）。两者讲**渠道转移**，不是**强度权重的折旧函数**。**[题名级]**

### 三档结论：**相邻**

- 按字面（「政策效力随实施时间递减」）：**已被建模**——局部投影/IRF（`#02`、`#24`、`#06`）与显式衰减估计（Zdzienicka et al. 2015）都在做。这一半判**伪空白**。
- 按窄读法（「强度存量没有折旧/半衰期；没有把『实施时长』参数化为强度的一个维度」）：**未命中任何专门文献**，属**候选真空白**，但因只有负结果、无反证也不完整，按任务口径标**「待人工抽查」**，不单独升格。
- 因此整条判**相邻**：有近似工作（动态效应建模）但对象不同（效应路径 ≠ 指标折旧），且两者在池内暴露出一处**可检验的内部不一致**（效应递减 vs 权重累加）。

### 最近邻逐项对比

| 维度 | 最近邻 A：Coulier & De Schryder (2024)【池内 #02】 | 最近邻 B：Zdzienicka et al. (2015, IMF WP 15/288) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 强度指数（含 scope/阈值/约束力）→ 信贷的**动态**响应 | 宏观审慎 + 货币政策 → 金融条件；**效应持续多久** | 强度本身的**时间衰减**是否被建模 | A/B 建模的是**效应的衰减**；本 gap 要的是**强度的折旧** |
| 测量口径 | 局部投影 16 季度，横轴为「政策后第 h 季」 | 衰减时程（1/6/12 季度），横轴同为「政策后」 | 强度权重含折旧率 δ 或半衰期 | 两套坐标都是「事件后时间」，**不是「措施已实施时长」** |
| 数据情境 | 28 EU，2003–2019 | 美国 | 未指定（可复用 MaPPED/iMaPP 存量） | A/B 均未检验「同一措施维持 5 年后仍算同样强度吗」 |
| 核心发现 | 强度维度改变结论 | 效应短促、约 12 季度消失 | —（测量命题） | A/B 恰好说明：**效应在衰减，而指数假设不衰减** |

**差异声明**：可站住的差异 = **把「实施时长」写进强度**：给存量指数加一个折旧率 δ（或半衰期 h），使「同一措施维持第 t 年的强度」随时间递减，并用数据估计 δ（例如令 δ 使指数对信贷的解释力最大，或检验 δ 是否随工具类型/约束力/是否 borrower-based 而异）；同时检验「维持期 +0.05 的累加」与「效应递减」是否互相矛盾。不可站住的版本 =「时间衰减未被建模」——动态 IRF 与显式衰减估计都在做；也不可写成「没人研究衰减」，Zdzienicka et al. 已给出 1/6/12 季度的形状。

### 检索覆盖说明

- 库/入口：OpenAlex（`title_and_abstract.search`：`macroprudential decay`(7)、`macroprudential policy effects persistence`(34)、`macroprudential persistence`、`macroprudential leakage`(72)）、网页检索（IMF eLibrary、NBER、OeNB、ScienceDirect）。
- 关键词：`macroprudential policy effect decay`、`persistence macroprudential shock`、`depreciation intensity index`、`time-varying weights macroprudential`。
- 命中：衰减**效应**（Zdzienicka et al. 2015）、泄漏/套利（Aiyar et al. 2014；Reinhardt & Sowerbutts 2015）。
- **负结果**：无一篇把「强度权重的时间折旧」当研究对象 → 窄读法仍可写「未见专门文献」，但**必须写成检索意义上的「未见」，不能写成「无人研究」**。
- **未覆盖**：WoS/Scopus/CNKI；IMF eLibrary 正文 403；`#25`、`#24` 摘要被源截断（只能读前 40–50 词），IRF 细节未核。

### 供人工复查的线索

1. **Zdzienicka, A., Chen, S., Diaz Kalan, F., Laséen, S. & Svirydzenka, K. (2015)**，IMF WP 15/288，DOI [10.5089/9781513519159.001](https://doi.org/10.5089/9781513519159.001)——「0.2% / 1.6% / 12 季度消失」原话。**[检索片段]**
2. **Aiyar, S., Calomiris, C. & Wieladek, T. (2014)**，*Does Macropru Leak? Evidence from a UK Policy Experiment*，*JMCB* 46(1)，[SSRN 1992991](https://doi.org/10.2139/ssrn.1992991)。**[题名级]**
3. **Reinhardt, D. & Sowerbutts, R. (2015)**，*Regulatory Arbitrage in Action: Evidence from Banking Flows and Macroprudential Policy*，[SSRN 2660121](https://doi.org/10.2139/ssrn.2660121)。**[题名级]**
4. **印度权重表（原表可核对）**：首次引入 +1 / 水平 ±0.25 / scope ±0.10 / 维持 +0.05 / 退出扣减累计值 → 指数随维持期**单调递增**。**← 池内 `#03`/`#12`**，见 [`35-paper-notes.md`](35-paper-notes.md) **[全文片段]**
5. **IMF (2023)**，*Macroprudential Policy Effects: Evidence and Open Questions*（Departmental Paper，DOI [10.5089/9798400226304.087](https://doi.org/10.5089/9798400226304.087)）——「开放问题」型综述，**未读到正文**（eLibrary 403），建议人审时优先核它是否已把「持续性/衰减」列为开放问题。**[题名级]**

---

## G-20 · 相邻（**锚点归属错误**：生命周期权重不是「印度的」，它本身出自 EU 数据；两套方案已在重叠国家上分别实施）

**候选原文**：生命周期权重（印度）与 scope 权重（EU）无法互相验证。
**锚点**：《India》(2026)、《Assessing…EU》(2024)。

### 事实纠正 1：「生命周期权重」的出处是 EU 数据库，不是印度

- `35-paper-notes.md` 记录的印度 §2.2 原文：权重「按 **Meuleman & Vander Vennet (2020)** 的赋权方案」，即 首次引入 +1 / 水平调整 ±0.25 / **scope ±0.10** / 维持 +0.05 / 退出扣减累计值。**[全文片段]**
- **Meuleman, E. & Vander Vennet, R. (2020)**，*Macroprudential policy and bank systemic risk*，*JFS* 47: 100724，DOI [10.1016/j.jfs.2020.100724](https://doi.org/10.1016/j.jfs.2020.100724)。摘要原话：*"This paper investigates the effectiveness of macroprudential policy to contain the systemic risk of **European banks between 2000 and 2017**. We use a new database (**MaPPED**) collected by experts at the **ECB and national central banks** with narrative information on a broad range of instruments which are **tracked over their life cycle**."* **[摘要]**
- → 把「生命周期权重」标成「（印度）」是**归属错误**：印度是**使用者**，来源是**欧洲**（MaPPED / ECB + 各国央行）的方案。这一句若原样进正文，会被审稿人一句话打掉。

### 事实纠正 2：「scope」不是 EU 独有维度——印度权重表里就有 scope（±0.10）

- 印度：首次引入 / 水平 / **scope** / 维持 / 退出 五类动作，各给固定权重。**[全文片段]**
- EU 2024：timing / **scope** / 定量阈值 / 法律可执行性 四维，构造 intensity-based index。**[全文片段]**
- → 「生命周期 vs scope」是**假二分**：两套方案都含 scope；真正的差别是 (i) **权重来源**：理论预设的固定值 vs 从文件读出的 restrictiveness/bindingness；(ii) **参照点**：动作（action）vs 工具在时点的约束水平（instrument-level intensity）。

### 池内回扫（25 篇）→ 池内已有论文把生命周期权重用在 EU 数据上

- `#06` **Fernández-Gallardo & Lloyd (2026, *JAE*)** / BDE WP 2519 附录：*"Description of the weights used to construct the **cumulative index** for each policy instrument based on **Meuleman and Vander Vennet (2020)**"*。样本为 MaPPED 的发达经济体（`verify-macro-b2a.md` 记 12 个经济体、约 480 个动作）。**[检索片段]**
- `#01` **Eller et al. (2020)**：在线附录给出「**three basic weighting approaches**」及各工具权重规则 → CESEE 的 MPPI 同属「按动作类型给固定权重」家族。**[全文片段]**
- `#02` **Coulier & De Schryder (2024)**：四维（scope/阈值/约束力）指数，28 EU。**[全文片段]**
- `#03`/`#12` **Devi & Bardhan (2026)**：印度复用 Meuleman–Vander Vennet 权重。**[全文片段]**
- 结论：**同一批 EU 国家**（CESEE 11 国多为 EU 成员国）上，生命周期累计指数（`#01`/`#06`）与 scope/约束力指数（`#02`）**都已经存在**。「无法互相验证」不是数据不可行，而是**没人把它当研究对象**。

### 池外最近邻

**最近邻 A：Fernández-Gallardo, Á. & Payá, I. (2025)**，*Macroprudential Policy in the Euro Area*，*JMCB*，DOI [10.1111/jmcb.70014](https://doi.org/10.1111/jmcb.70014)：把 Meuleman–Vander Vennet 权重**应用到 MaPPED 构造欧元区累计指数**——检索片段原话 *"policy actions will be signed and weighted following the scheme proposed by **Meuleman and Vander Vennet (2020)** … A description of this weighting scheme applied to each macroprudential policy instrument can be found in Table 1"*。**[检索片段]** → 生命周期权重**已在 EU 层面实施**，不是「印度专属」。

**最近邻 B：Richter, Schularick & Shim (2019)**，*The Costs of Macroprudential Policy*，*JIE*（工作论文版 [PDF](http://sdw.zentral-bank.eu/pub/conferences/shared/pdf/20181217_monpol/Schularick_Thecosts.pdf)）：样本为 **23 个发达经济体 + 若干新兴市场**（含捷克、韩国、俄罗斯、新加坡、土耳其、乌克兰等），用生命周期强度指数。**[检索片段]** → 生命周期方案**本就是跨国构造**，「只能单国用」不成立。

**外部锚点线索（可用于「互相验证」而非比较权重）**：`#17`/`#23` **Chari, Dilts Stedman & Forbes (2022, *JIE* 136: 103582)** 自陈其首选 stance 指标是 CCyB 与 LTV 水平的等权指数，理由是它们 *"incorporate the two best intensity measures of macroprudential policy that are **comparable across countries** (the CCyB and LTV ratio)"*。**[全文片段]** → 工具的实际校准值（CCyB 率、LTV 上限）是现成的**外部效度锚**，两套权重指数都能拿它做检验。

### 三档结论：**相邻**

不判伪空白：检索未命中任何一篇「在同一国家—季度上同时构造两套权重指数并做一致性/换算检验」。不判候选真空白：「无法互相验证」的**强版本已被否掉**——两套方案已分别在重叠的 EU 国家上实施（`#01`/`#06` 生命周期 vs `#02` scope/约束力），池外还有欧元区层面的生命周期实施（Fernández-Gallardo & Payá 2025）与跨国生命周期指数（Richter et al. 2019）。故判**相邻**；但**归属错误必须先改**（生命周期权重不是印度的），否则本条一进正文就自相矛盾。

### 最近邻逐项对比

| 维度 | 最近邻 A：Fernández-Gallardo & Payá (2025) | 最近邻 B：Richter, Schularick & Shim (2019) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 欧元区宏观审慎**指数的构造与效应**（Meuleman 权重；正文未读，问题表述为推断） | 宏观审慎的**成本**：LTV 类措施 → 产出/通胀；指数按生命周期赋权（细节未读） | 两套权重指数**能否互相验证/换算** | A/B 只用一套权重，不做两套对照 |
| 测量口径 | MaPPED + Meuleman–Vander Vennet 权重（动作型固定权重） | 生命周期强度指数（引入/调整/维持/退出） | 同一国家—季度上两套指数的映射与一致性 | 口径同族（A/B 都是生命周期），**缺的正是跨家族对照** |
| 数据情境 | 欧元区成员国 | 23 AE + 若干 EM | EU28 / CESEE（重叠） | 样本重叠 → 对照可行 |
| 核心发现 | 生命周期方案可跨国外推（推断） | 强度指数可用于跨国成本估计 | —（测量命题） | A/B 证明「可外推」，未证明「与另一家族等价」 |

**差异声明**：可站住的差异 = **把两套指数放到同一坐标上对账**：在同一国家—季度上计算 (i) 两套指数的**秩相关**与**符号一致率**；(ii) 分歧时点清单（哪一年两套指数判断相反）；(iii) 用**外部锚**（CCyB 实际比率、LTV 上限水平）做效度检验——哪套指数与锚的秩相关更高；(iv) 给出（或证明不存在）单调映射。不可站住的版本 =「无法互相验证」——两套方案都已在**重叠的 EU 国家**上分别实施（`#01`/`#06` 生命周期、`#02` scope/约束力），池外还有欧元区层面的生命周期实施（Fernández-Gallardo & Payá 2025）与跨国生命周期指数（Richter et al. 2019），「无法验证」在数据上不成立；也不可写「生命周期权重（印度）」（归属错误）。

### 合并提示

`verify-macro-b2a.md` 已建议「把 G-20 的赋权问题吸收进 **G-02**」。本轮核验支持这一合并：G-20 的可站住部分（两套权重的一致性检验）与 G-02（四条测法对照）、G-13（权重敏感性）在贡献上高度重合。**若单列，同一贡献会被计数三次。**

### 检索覆盖说明

- 库/入口：OpenAlex（`title.search`、`title_and_abstract.search`；`macroprudential intensity` 148 条）、Semantic Scholar（取摘要）、网页检索（UGent biblio、Ugent/Semantic Scholar、Wiley JMCB、BIS/CEPR、NBER、BDE、OeNB、Bundesbank）。
- 关键词：`Meuleman Vander Vennet weighting scheme`、`life cycle macroprudential index`、`macroprudential policy index comparison`、`cumulative index MaPPED`、`CCyB LTV comparable intensity`。
- **未覆盖**：WoS/Scopus/CNKI；Wiley/Cloudflare 403（JMCB 正文未读，只读检索片段）；MaPPED 技术文档与 Table 1 权重全表未读到；**未命中**「两套指数在同一数据上的一致性或换算」这一具体工作 → 该子命题标「待人工抽查」。

### 供人工复查的线索

1. **Meuleman, E. & Vander Vennet, R. (2020)**，*JFS* 47: 100724，DOI [10.1016/j.jfs.2020.100724](https://doi.org/10.1016/j.jfs.2020.100724)；工作论文版 [SSRN 3372331](https://doi.org/10.2139/ssrn.3372331)。**[摘要]**
2. **Fernández-Gallardo, Á. & Payá, I. (2025)**，*Macroprudential Policy in the Euro Area*，*JMCB*，DOI [10.1111/jmcb.70014](https://doi.org/10.1111/jmcb.70014)（把 Meuleman 权重用于 MaPPED 构造欧元区指数）。**[检索片段]**
3. **Richter, B., Schularick, M. & Shim, I. (2019)**，*The Costs of Macroprudential Policy*，*JIE*；工作论文 [PDF](http://sdw.zentral-bank.eu/pub/conferences/shared/pdf/20181217_monpol/Schularick_Thecosts.pdf)；复现数据 [Mendeley 10.17632/7wbh2392g5.1](https://data.mendeley.com/datasets/7wbh2392g5/1)。**[检索片段]**
4. **Chari, A., Dilts Stedman, K. & Forbes, K. (2022)**，*JIE* 136: 103582（CCyB + LTV 作为「avoids forcing a weight」的外部锚）。**← 池内 `#17`/`#23`** [NBER PDF](https://www.nber.org/system/files/working_papers/w29670/w29670.pdf)。**[全文片段]**
5. **Coulier & De Schryder (2024)** 四维定义（timing/scope/阈值/法律可执行性）。**← 池内 `#02`**，见 [`35-paper-notes.md`](35-paper-notes.md)。**[全文片段]**

---

## 本批小结

| ID | 判定 | 一句话理由 | 关键证据（可复核） | 处置建议 |
|---|---|---|---|---|
| **G-17** | **存疑，升级人工** | 「按文件可得性编码」在 `#02`/`#08` 已被自述；「覆盖与国家选择相关」查不到任何实证检验或反例 | iMaPP「reporting differences」原文；MaPPED 全 EU 成员编码（反例线索）；IMF 2018 调查设计 | 改写成可检验命题（覆盖率回归），否则不单列 |
| **G-18** | **相邻** | 两条结论是不同 estimand（工具族排序 vs 测量口径比），「量级不一致」未复算；元分析已给出多条差异来源 | Araujo et al. 2020 摘要原话；`#01` vs `#02` 对比表；两套指数标度不可通约 | 复算后再定；若差异消失，**并入 G-02/G-06** |
| **G-19** | **相邻** | 字面版（效应递减未被建模）**已被否掉**（LP/IRF + 1/6/12 季度衰减）；窄读法（权重折旧）无专门文献但也无反证 | Zdzienicka et al. 2015 原话；印度「维持 +0.05」累加；`macroprudential decay` 仅 7 条无关命中 | 窄读法标「待人工抽查」；**改写成 δ/半衰期估计** |
| **G-20** | **相邻** | 锚点归属错误（生命周期权重出自 MaPPED/EU）；两套方案都含 scope；已分别在重叠 EU 国家实施 | Meuleman & Vander Vennet 2020 摘要；Fernández-Gallardo & Payá 2025；Richter et al. 2019 | **并入 G-02**（b2a 已建议），避免与 G-13 三重计数 |

**本批四条的共同点**：三条（G-18、G-19、G-20）的问题不在「文献空白」，而在**抽取时把命题记串了**——把工具族排序记成量级冲突（G-18）、把效应衰减记成强度折旧（G-19）、把 EU 起源的权重记成印度（G-20）。这类错误在裁决阶段无法靠「有没有人做过」修好，必须在正文写作前逐句核对锚点原文。

**未解决的最大证据缺口**：CESEE 与 EU 两篇的系数表均未读到（PDF 不可抓），因此 **G-18 的「量级」至今没有可比数值**；建议人审时优先补这一步——若两篇系数在统一尺度后并不冲突，G-18 应直接删除而不是弱化。
