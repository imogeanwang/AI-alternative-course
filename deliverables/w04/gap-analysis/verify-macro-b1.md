# 宏观审慎强度方向 · 批 1 核验（G-01 – G-10）

> 角色：gap-verifier（**只核验不裁决**）。
> 输入：`20-gaps-draft.md`（G-01–G-10）、`corpus/10-pool.md`（25 篇）、`corpus/30-notes/`（25 篇）、`corpus/90-final.md`、`35-paper-notes.md`（印度 2026 / EU 2024 全文精读）、`../../w03/data/abstracts_macro.json`。
> 核验时间：2026-12-02。
> 判定口径：**伪空白** = 已有文献做过同一问题（须给作者/年份/出处/发现/链接）；**相邻** = 有近似工作但未完全覆盖（须给 1–2 篇最近邻逐项对比 + 差异声明）；**候选真空白** = 未发现反证与近似工作（须附检索覆盖说明，标「待人工抽查」）。

## 本批方法说明（影响可信度，请与人审一并看）

1. **每条先做「池内回扫」再查池外**。本批回扫的两个硬结果：
   - **G-01 的反例就在池内，而且出现两次**（`#17` 与 `#23` 是 Chari–Dilts-Stedman–Forbes 同一篇的 WoS 版与 NBER 版）。该文摘要/正文直接写“captures the intensity of policy stances”，等于把「跨国没有强度变量」当场否掉。
   - **G-10 的反例在池内**：`#01` Eller et al. (2020) 的在线附录明确构造了三种日期口径的指数，并写明「收紧用公告日、放松用实施日」的理由。
2. **证据分级**（便于人审复核）：`[摘要]` = 读到期刊/数据库摘要；`[全文片段]` = 只读到检索引擎返回的 PDF/HTML 片段（未通读原文）；`[题名级]` = 只有题名与出处；`[转引]` = 从他人引用中得知。
3. **工具与权限限制（本批的实际覆盖）**：
   - OpenAlex 有 API 但**无 key**（与同 IP 共享日额度），`fulltext.search` 对概念近义不友好、噪声极大，只作线索；
   - **PDF 不能直接抓取**（工具不支持 `application/pdf`），所有 PDF 内容均来自检索引擎返回的文本片段 → 标注为 `[全文片段]`，未通读；
   - **无 WoS / Scopus / CNKI 检索权限**；Semantic Scholar 本轮未用。中文文献只能经网页检索间接覆盖，漏检风险高于英文期刊。
4. **与旧批文件的关系**：`verify-batch1.md` / `verify-batch2.md` 是**旧方向（监管不确定性）**的核验，G 编号同号不同义，不可与本文件混用。本文件对应新方向（宏观审慎强度测量），命名为 `verify-macro-b1.md`。
5. **池的重复**：25 篇里 `#03`=`#12`（印度 2026）、`#17`=`#23`（Chari et al. 2022），独立文献实为 **23 篇**。重复不是无害的——它让 G-01 的反例在池内被计了两次覆盖。

---

## G-01 · 相邻（**字面版本应判伪空白**；收窄版可重开为「候选真空白」）

**候选原文**：跨国层面没有「强度」变量：iMaPP 只有 ±1，有强度的都是单国/单区域。
**锚点**：《Digging Deeper》(2019)；综述 §1。

### 池内回扫（25 篇）→ 直接命中反例

- **`#17` / `#23` Chari, Dilts-Stedman & Forbes (2022, *JIE* 136: 103582)**：构造四个「stance」度量，其中 **Broad Intensity Index** 是 CCyB（BIS/ESRB 水平）、LTV（iMaPP 水平）、FX stance（自算）标准化后的等权指数；另有 Narrow Intensity Index、CCyB 与 LTV 的第一主成分、以及国家/时间相对哑变量。原文两句可直接引用：*"the only two measures of intensity that are comparable across countries (the CCyB and LTV ratio)"*；*"we focus on macroprudential measures that capture the intensity of policies rather than using dummies that do not capture magnitudes"*。**[全文片段]**
  → **跨国强度变量不但存在，而且就在池里，还出现两次。**
- `#01` Eller et al. (2020, OeNB *Focus on European Economic Integration* Q2/20)：11 个 CESEE 国家的强度调整指数（MPPI）。属「单区域」，与候选的第二半句不冲突；但同文给出关键背景：*"Most studies use an index where a tightening measure is coded with +1 … a simple time series of overall macroprudential extensity"*，且 *"constructing a 'perfect' index is practically impossible"*。**[全文片段]**
- `#08` Alam et al. (2019, iMaPP)：摘要自述 *"we exploit novel numerical information on loan-to-value (LTV) limits"*。**[摘要]**
  → 所以「iMaPP 只有 ±1」这句**也不完全准确**：iMaPP 主体是 ±1，但 LTV 这一项带数值信息，只是没有被转成强度权重。
- 其余池内篇目（`#02` EU 强度指数、`#03` 印度生命周期权重、`#15` 欧元区模型 stance、`#18` 罗马尼亚前瞻规则）都是单国/单区域，与候选一致。

### 三档结论：**相邻**

按字面（「跨国层面没有强度变量」）应判**伪空白**——反例是池内 `#17`/`#23`。判相邻的理由是：这些跨国强度**只覆盖 2–3 类工具**（CCyB、LTV、FX 粗口径），其余十余类工具在跨国层面仍然只有 ±1 累加。把命题收窄到「全工具、跨国、可与 iMaPP 对齐的强度变量」，才是一个没被占的位置。

### 最近邻逐项对比

| 维度 | 最近邻 A：Chari, Dilts-Stedman & Forbes (2022)【池内 #17/#23】 | 最近邻 B：Bergant & Forbes (2021) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 事前宏观审慎立场强度 → 全球金融周期冲击下的债券/股票组合流 | 「政策空间」（危机前累积的强度）→ COVID 期间的缓冲能力 | 造一个**跨国、全工具、可更新**的强度变量本身 | A、B 都用强度做解释变量，测量是手段而非对象；本 gap 的对象就是测量 |
| 测量口径 | CCyB 水平（BIS/ESRB）+ LTV 水平（iMaPP）+ FX stance，标准化后等权；另有 PC1(CCyB, LTV) | 同一套三件套（"better captures the intensity of different policies across countries and time"） | iMaPP 的 17 类工具 × 幅度 × 法律约束力 | A/B 覆盖 3 类；其余 14 类仍回到 ±1；且 A/B 的幅度直接取自公开数值，不做文本抽取 |
| 数据情境 | 多国、周度/月度 | 多国、年度 | 跨国、月/季度、面向 iMaPP 的 134 国口径 | 覆盖与频率都差一个量级 |
| 核心发现 | 事前越紧，全球风险冲击对组合流的放大越强 | 收紧越多、政策空间越大，危机中压力越小 | —（本 gap 是测量问题） | A/B 证明「有跨国强度变量能做实证」，同时暴露「只做得到 CCyB/LTV」这一边界 |

**差异声明**：A/B 已经把「跨国强度」做出来了——这是本批最需要正视的事实。可站住的差异有三条同时成立：①**工具覆盖**：不是 2–3 类，而是 iMaPP 全部 17 类；②**幅度来源**：从法规/通告文本抽取幅度与 scope，而不是只能取公开的 CCyB 利率与 LTV 上限；③**可对齐**：以 iMaPP 的国家—月—工具格为骨架，能直接替换现有跨国研究里的 ±1。不可站住的版本：任何形式的「跨国没有强度变量」。

### 边界说明

若把候选正式改写为「**没有覆盖 iMaPP 全工具、且与 iMaPP 分母对齐的跨国强度变量**」，本轮检索**未命中**任何近似工作，可上调为**候选真空白（待人工抽查）**。这是本研究最该站的位置，也是本批唯一一个「字面判死、收窄后可活」的条目。

### 检索覆盖说明

- 库/入口：OpenAlex（`search` / `title_and_abstract` / `fulltext.search`，均无 key）、网页检索（NBER、ScienceDirect、Wiley、Springer、OeNB、ESRB、ECB、RePEc/EconPapers、BIS、央行工作论文库）。
- 关键词（多组）：`macroprudential policy intensity index cross-country`、`Chari Dilts-Stedman Forbes intensity policy stances`、`Bergant Forbes macroprudential stance intensity countries`、`Cerutti prudential policy intensity 64 countries`、`ESRB macroprudential stance framework quantification`。
- 时间范围：不限（命中集中 2017–2026）。
- 未覆盖：WoS / Scopus / CNKI；PDF 全文不可抓取（只能读片段）。
- 说明：G-01 的判定**不依赖检索完备性**——池内 `#17`/`#23` 已足以否定字面版本。

### 供人工复查的线索

1. **Chari, A., Dilts-Stedman, K. & Forbes, K. (2022)**，*Spillovers at the extremes: The macroprudential stance and vulnerability to the global financial cycle*，*Journal of International Economics* 136: 103582，DOI [10.1016/j.jinteco.2022.103582](https://doi.org/10.1016/j.jinteco.2022.103582)。**← 池内 #17 / #23（同一篇两个版本）**
2. **Bergant, K. & Forbes, K. (2021)**，*Macroprudential Policy during COVID-19: The Role of Policy Space*，NBER WP 29346，DOI [10.3386/w29346](https://doi.org/10.3386/w29346)。摘要原话：*"a new measure of the macroprudential stance that better captures the intensity of different policies across countries and time"*；同文第 2 页另有：*"Most of the data … only tracks if a country changes its policy—not the intensity of any change or the starting point"*。**[摘要+全文片段]**
3. **Cerutti, Correa, Fiorentino & Segalla (2017)**，*Changes in prudential policy instruments—A new cross-country database*，*IJCB* 13(S1)：64 国，目标原话是 *"Capture changes in prudential policy intensity in a cross-country, cross-time consistent way"*，但其 “usage intensity” 实际是 +1/−1/0。**[全文片段]**（作者顺序待核）→ 这是 G-09「术语混用」的直接证据。
4. **ESRB (2024-01)**，*Improvements to the ESRB macroprudential stance framework*：分类规则手册含 (1) 法律状态、(2) 方向、(3) **effect 的分步量化**，覆盖 EU/EEA。→ 区域内「全工具量化」已有官方版本。**[全文片段]** [PDF](https://www.esrb.europa.eu/pub/pdf/reports/esrb.macroprudentialstanceframework~bcfa385e4d.en.pdf)

---

## G-02 · 相邻

**候选原文**：四条测法（±1 / 生命周期赋权 / 多维指数 / 模型）结论不可比，无同一数据上的对照。
**锚点**：《Assessing…EU》(2024)、《India》(2026)、《CESEE》(2020)。

### 池内回扫（25 篇）

- `#02` Coulier & De Schryder (2024)：强度指数 vs ±1，**同一样本上**结论不同（强度口径下效应约两倍）。池内已出现「同一数据上两种口径对照」的雏形。**[全文片段/摘要]**
- `#03`/`#12` 印度 2026：生命周期固定权重；`#01` Eller et al.：三种加权规则；`#15` Budnik et al. (2024)：半结构模型 distance-to-tail；`#24` Rojas–Vegh–Vuletin (2020)：叙事法。
- 结论：**四条路线在池内各自齐备，但没有一篇把它们放到同一数据上比**。候选的事实前提在池内成立。

### 三档结论：**相邻**

池外已有「同一数据上两种口径对照」的先例（Coulier & De Schryder；Chari et al. 在同一组回归里并置四个 stance 度量；Hristov 用 MaPPED 调整指标与 iMaPP 指标互为稳健性），因此「无对照」的强表述要打折；但「四条路线并置、且以赋权方案为处理变量」仍未见。

### 最近邻逐项对比

| 维度 | 最近邻 A：Coulier & De Schryder (2024, *JIMF*) | 最近邻 B：Chari, Dilts-Stedman & Forbes (2022)【池内】 | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 借款人工具对信贷的效应：用强度指数 vs 用标准 dummy | 事前强度 → 组合流；并置四个 stance 度量做稳健性 | 四条测量路线在**同一政策事件集**上的结论可比性 | A 比的是「强度 vs dummy」两条；B 比的是同一家族的四个变体；本 gap 要比四条**不同构造哲学**的路线 |
| 测量口径 | timing / scope / 数量阈值 / 法律可执行性四维 → 强度指数；28 个 EU 经济体 | CCyB + LTV + FX，等权/PC1 | ±1 累加、生命周期权重、多维指数、模型隐含 | A、B 都只覆盖其中一路或一路的变体 |
| 方法 | 局部投影（16 季度），分工具类别 | 两阶段最小二乘 + 高频风险测度 | 同一事件集上换四套度量，比较系数符号/量级/显著性 | A 的结论是「dummy 会给出误导性、不完整的结果，且对离群值更敏感」——这已经是「口径改变结论」的实证 |
| 数据情境 | EU-28，2003–2019 | 多国，周度/月度 | 未指定 | 情境差异不构成贡献 |

**差异声明**：可站住的差异 = 把「**赋权方案本身**」当作处理变量：在同一批政策事件、同一结果变量、同一识别策略下，分别用 ①±1 累加、②生命周期固定权重、③scope/阈值/约束力多维、④模型隐含的 stance，比较四组系数是否同号、排序是否稳定、量级差多少。不可站住的版本 = 只再说一遍「口径不可比」——A 已经用数据说过一次了。

### 边界说明与合并

本条与 **G-08、G-20** 语义高度重叠（都是「不同测量/识别路线没被放在一起」）。建议合并为一条「测量路线与识别策略的对照」，否则同一命题会被数成三次贡献。详见本批小结。

### 检索覆盖说明

- 关键词：`comparison macroprudential policy indices same sample`、`intensity versus dummy macroprudential measure effects`、`iMaPP MaPPED comparison indicators`、`four approaches measuring macroprudential policy`。
- 命中：Coulier & De Schryder (RUG WP 22/1044 / JIMF 2024)、Hristov（IJCB 即出，MaPPED 调整指标 + iMaPP 指标）、CESifo WP 9342、Chari et al. (2022)。
- 未覆盖：WoS / Scopus / CNKI；未做「四路线」的精确短语检索（同义表述太多，只能靠主题检索）。

### 供人工复查的线索

1. **Coulier, L. & De Schryder, S. (2024)**，*Assessing the effects of borrower-based macroprudential policy on credit in the EU using intensity-based indices*，*JIMF* 142: 103022，DOI [10.1016/j.jimonfin.2024.103022](https://doi.org/10.1016/j.jimonfin.2024.103022)。工作论文版：RUG WP 22/1044（[EconPapers 摘要](https://econpapers.repec.org/scripts/a/abstract.pf?p=y;h=RePEc:rug:rugwps:22/1044)），原话：*"standard dummy approaches … signal different effects … and are more sensitive to outliers, resulting in deceptive and incomplete results"*。**← 池内 #02**
2. **Hristov（IJCB 即出；名待核）**，比较 MaPPED 调整指标与 iMaPP 资本类指标。**[全文片段]** [IJCB PDF](https://www.ijcb.org/journal/hristov_forth.pdf)
3. **CESifo Working Paper 9342（2021；作者待核）**，明说 *"a harmonization of iMaPP and MaPPED is beyond the scope of our analysis, we take such differences as given"*。**[全文片段]** [PDF](https://www.econstor.eu/bitstream/10419/245523/1/cesifo1_wp9342.pdf)

---

## G-03 · 相邻

**候选原文**：强度测量的**效度**没有外部验证：没人回答「哪种强度更准」。
**锚点**：《Effects of MaPP: 6,000 estimates》(2020)。

### 池内回扫（25 篇）

- `#04` Araujo et al. (2020)：58 篇、6,627 个估计的元分析；把测量与设定特征编码为异质性来源。**它做的是「效应多大」，不是「哪种测量更准」**。**[摘要]**
- `#02` 给出「dummy 会误导」的判断（内部论证，不是效度检验）；`#01` 自陈「完美指数不可能」；`#09` 说结论依赖变量定义。
- 结论：池内**没有任何效度检验**；候选在池内成立。

### 三档结论：**相邻**

「哪种强度更准」已经有人从**反面**回答了一半（Coulier & De Schryder：dummy 会给出误导性结果）；「文本型监管强度指数要做 validity tests」在邻近领域也已是常规动作（Sun et al. 2024）。缺的是把「效度」做成**对外部基准的收敛/预测检验**（拿 MaPPDI、EU 指数、专家编码当 criterion）。

### 最近邻逐项对比

| 维度 | 最近邻 A：Coulier & De Schryder (2024) | 最近邻 B：Sun, Qian & Yu (2024, *PBJ*) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 强度口径与 dummy 口径给出不同结论 → 哪种更可信（隐含效度判断） | 用文本+机器学习构造中国影子银行监管强度指数，并做多项 validity tests | 「强度测量」本身有没有效度、哪种更准 | A 只做内部比较（同一数据两种口径），没有外部基准；B 有效度检验，但对象是影子银行监管、且是单国 |
| 测量口径 | 四维强度指数（含法律可执行性） | 文本抽取 + ML 打分（政策发文机关、政策力度、政策措施） | 待定（人工编码 vs 自动抽取） | A 无外部 criterion；B 无宏观审慎工具分类 |
| 方法 | 局部投影 + 离群值敏感性 | 文本挖掘 + 有效性检验（相关性/事件对照） | 收敛效度 + 预测效度（对 MaPPDI / EU 指数 / 结果变量） | 本 gap 要的是「基准—被测」两套测量的对照，A、B 都没有 |
| 数据情境 | EU-28 | 中国 | 未指定 | — |

**差异声明**：可站住的差异 = 把「哪种强度更准」改写成可检验命题：以两份人工编码（印度 MaPPDI、EU 强度指数）为 criterion，比较不同自动/半自动测量的**收敛效度**（与人工编码的相关、排序一致性、分歧位置）与**预测效度**（对信贷/房价/风险的样本外解释力），并报告分歧量级。不可站住的版本 = 只说「没有效度验证」而不给基准与判据——审稿人会反问：那你打算怎么定义「更准」？

### 检索覆盖说明

- 关键词：`validity macroprudential policy index measurement`、`validity tests regulation intensity text index`、`measurement error macroprudential policy attenuation`、`macroprudential index construct validity`。
- 命中：Coulier & De Schryder (2024)、Sun et al. (2024)、BoE SWP 1075 (2024) 综述、*Journal of Economic Surveys* (2026) 综述（均把「强度测量」列为未解难题）。
- 未命中：以外部基准检验宏观审慎强度指数的正式研究。
- 未覆盖：WoS / Scopus / CNKI。

### 供人工复查的线索

1. **Coulier & De Schryder (2024)**，见 G-02 线索 1。
2. **Sun, S., Qian, G. & Yu, J. (2024)**，*The impacts of China's shadow banking regulation on bank lending—An empirical analysis based on textual analysis and machine learning*，*Pacific-Basin Finance Journal* 88: 102565，DOI [10.1016/j.pacfin.2024.102565](https://doi.org/10.1016/j.pacfin.2024.102565)。摘要含 *"several validity tests are conducted to verify our index"*。**[摘要]**
3. **Bank of England Staff Working Paper No. 1075 (2024)**，*Growth-at-risk for macroprudential policy stance assessment: a survey*：*"analyses actually apply what is called the frequency of the measures, and not the intensity … heterogeneity of other relevant variable definitions … disables comparison purposes"*。**[摘要]** [EconPapers](https://EconPapers.repec.org/paper/boeboeewp/1075.htm)

---

## G-04 · 相邻（**本批翻盘风险最高**；收窄版可重开为「候选真空白」）

**候选原文**：文本自动抽取没有被用于宏观审慎强度（现有全是人工编码）。
**锚点**：《Assessing…EU》(2024) 的三维人工编码。

### 池内回扫（25 篇）→ 池内成立

- `#02` EU 2024：scope / 阈值 / 法律可执行性三维**人工**编码；`#03` 印度 2026：生命周期权重由研究者按理论预设给定，通告只用来**判断动作类型**（`35-paper-notes.md` 已核）；`#01` CESEE：三套加权规则人工设定；`#09` 克罗地亚：变量定义人工选择；`#24` 叙事法：作者逐份读法律文件。
- 结论：**池内没有人做文本抽取**——候选的事实前提在池内成立。但池内没有反证材料，不等于池外没有（这正是旧批 G-04 的教训）。

### 三档结论：**相邻**

「文本/机器学习做监管强度」在**邻近对象**上已经发生，而且不止一处：
1. **中国影子银行监管强度**：Sun, Qian & Yu (2024, *PBJ* 88: 102565) 明写 *"We develop China's shadow banking regulation intensity change index using textual analysis and machine learning methods"*，语料是从官网爬取的政策文本，按「政策发文机关 / 政策力度 / 政策措施」结构化，并做 validity tests；Sun, Xu, Yan & Gong (2025, *SAGE Open*) 用 LDA 做同类指数，自称 *"reducing manual workload"*。**[摘要]**
2. **监管处罚/监管措施文本**：ECB WP 3308（Agati, Fontana, Matos Leite & Schwarz, 2026-11）用 **LLM 分析监管叙述与结案理由**，构造 measure-level 的监管有效性指标（8,106 项措施）。**[摘要]**
3. **宏观审慎沟通/立场**：IMF 的 AEA 2026 论文用 LLM 把 Article IV Staff Appraisal 里的政策建议分类为 Loosen/Neutral/Tighten/Unclear（含宏观审慎建议）；Bank Indonesia（Jabbar et al., 2022, BIS IFC 会议卷）用机器学习+新闻文本构造**宏观审慎可信度**指数；斯洛伐克央行 Silva (WP 1139) 用 ChatGPT 给 FSR 句子做主题编码。**[全文片段]**
4. **中文**：《财经研究》一篇用文本处理 2009–2019 年人行/监管层口头沟通，构造「宏观审慎监管口头沟通指数」；《技术经济》2026 年第 1 期（郭皓晨等）用 LLM 做「税收政策语义强度指数」。**[题名/摘要片段]**

所以「现有全是人工编码」作为**一般陈述**是错的；作为「**宏观审慎措施本身的强度**」的陈述，本轮仍未命中直接工作。

### 最近邻逐项对比

| 维度 | 最近邻 A：Sun, Qian & Yu (2024) | 最近邻 B：Agati, Fontana, Matos Leite & Schwarz (2026, ECB WP 3308) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 影子银行监管强度变化 → 银行信贷 | 监管措施（SSM 发现/措施）是否达成完全整改 → 监管有效性 | 宏观审慎**措施**的强度 → 可替换 iMaPP 的 ±1 | A 的对象是影子银行监管、单国；B 的对象是**监管处罚/整改**，不是宏观审慎工具箱；两者都不是「政策动作的幅度」 |
| 测量口径 | 文本+ML 打分：发文机关层级、政策力度、政策措施 → 强度变化指数 | LLM 读叙述 → measure-level 有效性指标（是否彻底整改） | LTV/DSTI 数值、覆盖范围、例外、法律约束力、生效日 | A 是「文件级力度打分」，不是参数级抽取；B 是结果（整改与否），不是措施幅度 |
| 方法 | 文本挖掘 + ML + validity tests | LLM 抽取 + logistic/久期模型 | LLM 结构化抽取 + 与人工编码对表 | A 不用 LLM；B 用 LLM 但目标是「有效性」而非「强度」 |
| 数据情境 | 中国，单国 | 欧元区银行监管（机密数据） | 跨国、面向 iMaPP 134 国 | 情境与目标都不同 |

**差异声明**：可站住的差异必须**四条同时成立**：①对象是**宏观审慎措施**（不是影子银行监管、不是监管处罚、不是央行沟通）；②抽取的是**参数与范围**（上限数值、适用贷款类型、例外条款、法定约束力、生效日），不是词频/主题/情绪/立场方向；③**跨国**，且以 iMaPP 的 17 类工具为骨架对齐；④用 MaPPDI 与 EU 强度指数做**效度基准**。缺任何一条，都会退回 A 或 B 的射程。**不可站住的版本**：任何形式的「没人用文本做宏观审慎」。

### 边界说明（必须由人审决定）

- 若人审接受「**影子银行监管属于宏观审慎工具箱**」（中国语境下 MPA 确实覆盖影子银行），则 Sun et al. (2024/2025) **直接判死本条** → G-04 应改判**伪空白**。
- 若把候选正式改写为「**LLM 从宏观审慎法规文本抽取参数级幅度、跨国、与 iMaPP 对齐**」，本轮检索未命中任何近似工作 → 可上调为**候选真空白（待人工抽查）**。
- 这两条互斥，取决于一句口径定义。**这是本批最需要人审拍板的地方。**

### 检索覆盖说明

- 库/入口：OpenAlex（`search`/`title_and_abstract`/`fulltext.search`）、网页检索（ScienceDirect、Wiley、Springer、SAGE、AEA、BIS、ECB、IMF、央行工作论文、CNKI 系页面）。
- 关键词：`textual analysis macroprudential policy intensity`、`machine learning regulation intensity index policy text`、`LLM extract macroprudential measures`、`iMaPP natural language processing automation`、`large language model central bank regulation`、中文 `宏观审慎 文本分析 强度指数`、`大模型 政策文本 强度`。
- 时间范围：不限（命中集中 2022–2026）。
- 未覆盖：WoS / Scopus / CNKI 全文；PDF 全文不可抓取；非英文文献（西语、葡语等央行工作论文）基本未覆盖。

### 供人工复查的线索

1. **Sun, S., Qian, G. & Yu, J. (2024)**，*Pacific-Basin Finance Journal* 88: 102565，DOI [10.1016/j.pacfin.2024.102565](https://doi.org/10.1016/j.pacfin.2024.102565)。**[摘要]**
2. **Sun, S., Xu, R., Yan, T. & Gong, Q. (2025)**，*The Impacts of China's Shadow Banking Regulation Intensity on Bank Risks*，*SAGE Open*，DOI [10.1177/21582440251395782](https://doi.org/10.1177/21582440251395782)。**[摘要]**
3. **Agati, A., Fontana, A., Matos Leite, J. & Schwarz, C. (2026)**，*Unlocking supervisory effectiveness in credit risk: insights from the ECB's supervisory findings and measures*，ECB WP No. 3308（2026-11-09）。**[摘要]** [ECB 页面](https://www.ecb.europa.eu/pub/research/authors/profiles/claudia-schwarz.en.html)
4. **IMF / AEA (2026)**，*The IMF provides mixed guidance on macroprudential policy*（AEA 2026 年会论文页，含 "Analysis of textual economic data with LLMs" 附录）。**[全文片段]** [AEA 页面](https://www.aeaweb.org/conference/2026/program/paper/teyss3zF)
5. **Jabbar, M. A., Wibisono, O., Prapono, N. H. & Zulen, A. A. (2022)**，BIS IFC–Bank Indonesia 会议卷（ifcb58）中关于宏观审慎可信度的机器学习文本指数。**[全文片段]** [PDF](https://www.bis.org/ifc/publ/ifcb58.pdf)

---

## G-05 · 相邻（残余空间很窄）

**候选原文**：「法律可执行性」只在 EU 用过，未做跨国推广。
**锚点**：《Assessing…EU》(2024)。

### 池内回扫（25 篇）→ 部分反例

- `#01` **Eller et al. (2020)** 已在指数里区分 **recommendations 与 legally binding measures** 并给不同权重：*"the weight attributed to recommendations in the index is lower than the weight attributed to equivalent measures that are legally binding"*，覆盖 11 个 CESEE 国家。→ 「只在 EU 用过」在**区域层面**已被推广。**[全文片段]**
- `#02` EU 2024 的 legal enforceability 是三维之一；`#17` Chari et al. 的跨国强度**不含**法律维度。
- 结论：池内构成**部分反例**——法律约束力在欧洲内部已经不止一篇在用。

### 三档结论：**相邻**

欧洲内部已经从「一篇论文的一个维度」变成「官方框架的一个分类字段」：ESRB (2024-01) 的规则手册把 **legal status**（legally binding / legally binding recommendation）列为分类第一列，覆盖 EU/EEA 通知库与 MaPPED 派生指数。真正的空白只剩「**欧洲之外**」：iMaPP（134 国）与 Cerutti et al. (2017) 的 64 国库都没有法律状态字段（本轮未见）。

### 最近邻逐项对比

| 维度 | 最近邻 A：Eller et al. (2020)【池内 #01】 | 最近邻 B：ESRB (2024) stance framework | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 11 个 CESEE 国家的强度调整指数 → 信贷/房价 | 给成员国打「stance = tight/neutral/loose」，并量化措施 | 把法律可执行性维度推广到**全球**跨国测量 | A 是研究论文的加权处理；B 是官方分类框架；两者都在欧洲 |
| 测量口径 | 建议类权重 < 法律约束类权重 | legal status 字段 + 方向 + effect 分步量化 | 法律约束力 × 幅度 × scope 的交互 | A/B 已经做了「有没有约束力」，但没做「约束力如何改变幅度」 |
| 数据情境 | 11 国（均为 EU 成员） | EU/EEA | 全球（iMaPP 134 国） | 地理覆盖是唯一实质差异 |
| 结论 | 建议类措施效应更弱 | 框架用于国别 stance 判定 | — | — |

**差异声明**：可站住的差异只有一条：把 legal status 变成**全球库可用**的字段，并检验「同样的幅度，法律约束力不同 → 效应差多少」（交互项，而非仅加权）。不可站住的版本：「只在 EU 用过」——EU 内部已经推广到 EEA 官方框架，且 `#01` 已在指数里加权。若人审认为「跨出欧洲」本身不足以支撑一条 gap，本条应降为 G-01 的一个子维度。

### 检索覆盖说明

- 关键词：`legally binding macroprudential measures database`、`legal status macroprudential classification`、`comply or explain macroprudential recommendation`、`MaPPED legal basis`、`iMaPP legal bindingness`。
- 命中：ESRB (2024)、MaPPED（Budnik & Kleibl 2018）、Eller et al. (2020)、EU 法律文本对 "legally binding borrower-based measures" 的定义（EUR-Lex）。
- 未命中：非欧洲的全球库中有法律状态字段。
- 未覆盖：WoS / Scopus；ESRB 通知库本身不可下载核对。

### 供人工复查的线索

1. **Eller, Martin, Schuberth & Vashold (2020)**，OeNB *Focus on European Economic Integration* Q2/20，[PDF](https://www.oenb.at/dam/jcr:35584f83-a9a2-4608-818e-21953e8ff583/04_feei_Q220_Macroprudential-policies-in-CESEE.pdf)。**← 池内 #01**
2. **ESRB (2024-01)**，*Improvements to the ESRB macroprudential stance framework*，附录 A.3 "Rule book for classifying macroprudential measures"，分类列含 legal status / direction / stepwise quantification。**[全文片段]** [PDF](https://www.esrb.europa.eu/pub/pdf/reports/esrb.macroprudentialstanceframework~bcfa385e4d.en.pdf)
3. **EUR-Lex (2019/C 366)**，ESRB 建议中对 *"legally binding borrower-based measures"* 的定义。**[全文片段]** [EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:C:2019:366:FULL)

---

## G-06 · 相邻（建议与 G-03 合并）

**候选原文**：强度指数把效应放大到约两倍 vs 元分析显示估计差异极大，分歧归因于测量还是模型不明。
**锚点**：《Assessing…EU》(2024)、《6,000 estimates》(2020)。

### 池内回扫（25 篇）

- `#02`：强度口径下借款人工具效应约为 ±1 口径的**两倍**。`#04`：58 篇 / 6,627 个估计，异质性极大，且按工具、数据层级、发达/新兴分层。`#01`：borrower-based 措施的效应更大更稳健。
- 结论：池内提供的是**两个事实**（放大两倍、异质性大），没有把两者接起来做归因。

### 三档结论：**相邻**

元分析本身已经把「测量与设定特征」编码为异质性来源（`#04`，IMF WP/20/67），因此「没人在意测量口径」不成立；缺的是**把测量口径作为 moderator 正式估计**、并报告它在总异质性里占多大份额。

### 最近邻逐项对比

| 维度 | 最近邻 A：Araujo, Patnam, Popescu & Valencia (2020) | 最近邻 B：Coulier & De Schryder (2024) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 6,627 个估计的均值效应与异质性来源（工具、数据层级、国家组、方法） | 同一 EU 样本上强度 vs dummy 的系数差 | 效应量级的分歧有多少来自**测量口径**、多少来自**模型/识别** | A 把测量当控制变量之一；B 只给一个样本上的差值；本 gap 要的是**方差分解** |
| 方法 | 元分析 + 元回归 | 局部投影 | 元回归 + 方差分解 / Shapley 分解 | A 的框架现成，但没做分解；B 的样本太小无法分解 |
| 数据 | 58 篇文献 | EU-28 | 文献估计集 + 同一数据复核 | — |
| 结论 | 效应显著但异质；新兴市场与微观数据更强 | dummy 会低估/误判 | — | — |

**差异声明**：可站住的差异 = 在 `#04` 的估计集上，把「测量口径」（±1 / 生命周期 / 多维 / 模型 / 文本）作为一组 moderator，估计其对效应量方差的贡献，并用 `#02` 的同一数据做一次「同数据验证」。不可站住的版本 = 只复述「两倍 vs 异质性大」。

**待核（会影响判定）**：IMF WP/20/67 是否已按测量类型分层报告结果（其摘要提到数据库里约三分之一是「policy in place / 是否在施行」类研究）。若已分层且给出系数差，本条应改判**伪空白**。本轮只读到摘要与片段，**未读到表 4–6**。

### 检索覆盖说明

- 关键词：`meta-analysis macroprudential policy effect size heterogeneity measurement`、`intensity index effect twice dummy`、`measurement versus model heterogeneity meta-regression`。
- 命中：Araujo et al. (2020, IMF WP/20/67)、Coulier & De Schryder (2024)、*Journal of Economic Surveys* (2026, DOI 10.1111/joes.70052) 综述。
- 未覆盖：WoS / Scopus；WP/20/67 全文未读。

### 供人工复查的线索

1. **Araujo, J. D., Patnam, M., Popescu, A. & Valencia, F. (2020)**，*Effects of macroprudential policy: Evidence from over 6,000 estimates*，IMF WP/20/67，[PDF](https://www.imf.org/-/media/Files/Publications/WP/2020/English/wpiea2020067-print-pdf.ashx)。**← 池内 #04**
2. **Coulier & De Schryder (2024)**，同 G-02 线索 1。
3. *Journal of Economic Surveys* (2026)，*Impact of Macroprudential Policy on Economic Growth: A Survey on Growth-at-Risk Approach*，DOI [10.1111/joes.70052](https://doi.org/10.1111/joes.70052)：*"Key challenges include the measurement and intensity of the MP variable … evaluating the stance of macroprudential policy remains challenging."* **[摘要]**

---

## G-07 · 相邻

**候选原文**：工具间强度不可比（LTV vs CCyB），印度自己声明类别间不可比。
**锚点**：《India》(2026)、《Borrower- and lender-based》(2022)。

### 池内回扫（25 篇）

- `#03`/`#12` 印度 2026：自陈只比时间维度、类别之间不可比（`35-paper-notes.md`）。`#01` Eller et al.：三套加权规则，举例 *"Increasing the CCyB by 50 basis points might …"*，等于承认跨工具量纲不同。`#02`：无法为全部工具构造强度指数（类别 8–11 缺数据）。`#21` Apergis et al.：把总指数拆到借款人/贷款人工具，但拆完仍以计数为基础。
- 结论：池内**自证了「不可比」这个事实**，但没有给出换算方案。

### 三档结论：**相邻**

「跨工具不可比」已被反复陈述（`#01`、`#02`、`#03`），也被官方框架正面处理过：ESRB (2024) 用「effect 的分步量化」做跨工具标度；斯洛伐克央行（NBS）的借款人工具指数文章明确讨论**聚合权重应以约束力/stringency 为基础**，并给了三个可操作方案（按接近上限的贷款分布、按对新增业务量的影响等）。因此「没人管」不成立；「没有基数等价尺度」仍成立。

### 最近邻逐项对比

| 维度 | 最近邻 A：NBS（斯洛伐克央行）*Index of borrower-based measures* | 最近邻 B：ESRB (2024) stance framework | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 如何把多类借款人工具加成一个指数 | 如何把成员国所有工具量化成 stance | LTV 与 CCyB 之间的**基数换算** | A 只在借款人工具内部聚合；B 用专家分步打分而非数据标定 |
| 权重依据 | 三种方案：贷款分布接近上限的比例 / 对新增业务量的影响 / 约束力 | 规则手册的分步量化 | 等价尺度（如 LTV ↓X 个百分点 = CCyB 的等价 bp） | A 的方案仍是「同一类工具内」；B 是专家判断，不是估计 |
| 数据情境 | 斯洛伐克 | EU/EEA | 跨国 | — |
| 结论 | 权重选择不唯一 | 可跨国比较的 stance | — | — |

**差异声明**：可站住的差异 = 给出**用数据标定的等价尺度**：把 LTV/DSTI 的幅度换算成「对信贷增速的等价冲击」，再与 CCyB 的 bp 换算对接；并用跨工具回归检验换算是否稳定。不可站住的版本 = 只重申「工具间不可比」（池内三篇已说过）。本条与 G-13（权重敏感性）重叠，建议合并。

### 检索覆盖说明

- 关键词：`macroprudential instrument intensity comparability`、`aggregation weights macroprudential index stringency`、`LTV versus CCyB equivalent tightening`、`index of borrower-based measures Slovakia`。
- 命中：NBS 指数文章、ESRB (2024)、Eller et al. (2020)、Meuleman & Vander Vennet (2020) 的权重方案（被印度与多篇复用）。
- 未命中：跨工具基数换算的研究。
- 未覆盖：WoS / Scopus；NBS 文章的作者与年份待核。

### 供人工复查的线索

1. **NBS（Národná banka Slovenska）**，*Index of borrower-based measures in Slovakia*：*"the aggregation of different measures should be based on the respective stringency … choosing weights for the aggregation are not straightforward. We offer three options …"*。**[全文片段]** [PDF](https://nbs.sk/dokument/2cded390-3311-4022-86ff-63df1e0ce457/stiahnut?force=false)（年份/作者待核）
2. **ESRB (2024-01)**，同 G-05 线索 2。
3. **Meuleman & Vander Vennet (2020)** 的生命周期权重方案（印度 `#03` 与多篇复用）——事实上假设了跨工具可比。**[转引]**（经 `35-paper-notes.md` 与多篇正文引用确认存在，未取原文）

---

## G-08 · 相邻（与 G-02 高度重叠，建议合并）

**候选原文**：事件/叙事识别（外生性好）与连续指数（覆盖广）没有在同一数据上对照。
**锚点**：《Narrative Approach》(2020)、《Digging Deeper》(2019)。

### 池内回扫（25 篇）→ 部分反例

- `#17`/`#23` Chari et al. (2022)：**同一篇里同时用了高频事件式识别与强度指数**——*"a policy-shocks approach that corrects for reverse causality by combining high-frequency risk measures with weekly data … and a new measure of macroprudential regulations that captures the intensity of policy stances"*。这已经是「事件式识别 + 强度度量」的混合体，池内构成**部分反例**。**[全文片段]**
- `#24` Rojas–Vegh–Vuletin (2020)：叙事法（准备金要求，阿根廷/巴西/乌拉圭）；`#06` Fernández-Gallardo & Lloyd (2026)：叙事法 + 尾部；`#02`：连续强度 + 局部投影。
- 结论：**路线齐全，但没有一篇做「同一问题上的并置对照」**。

### 三档结论：**相邻**

与 G-02 是同一命题的两种说法（G-02 说「四条测法」，G-08 说「事件 vs 连续」）。池外已有把叙事记录塞进分位回归的做法（Galán 2026）、事件研究做法（BoC 2025、Paris Dec 2023 的 CCyB surprise），但**没有**「同一数据、同一结果变量、两种识别策略系数并置」的研究。

### 最近邻逐项对比

| 维度 | 最近邻 A：Chari et al. (2022)【池内】 | 最近邻 B：Galán (2026, CFM DP 2026-11) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 强度 stance × 全球金融周期 → 组合流 | 宏观审慎政策 → GDP 增长的条件分位数（用叙事记录筛选逆周期措施） | 事件/叙事识别 vs 连续指数：同一数据上的系数对照 | A 把两者**组合**使用（不比较）；B 用叙事做筛选、用分位回归做估计（不比较） |
| 识别策略 | 高频风险测度 + 周度数据「校正反向因果」 | 叙事筛选 + 一步分位回归控制残余内生性 | 把「外生性 vs 跨期可比性」当两种识别策略比较 | A/B 都是「用一种策略」，本 gap 要「比两种策略」 |
| 数据 | 多国周度 | 12 个发达经济体（MaPPED，约 480 个动作） | 未指定 | — |

**差异声明**：可站住的差异 = 说明两者估计的是**不同的目标参数**（事件窗口 ≈ 局部平均处理效应；连续指数 ≈ 条件相关），并在同一数据上把两个估计并置，报告「符号是否一致、量级差多少、结论会不会翻转」。不可站住的版本 = 各跑一遍再比系数大小（会被审稿人指为不可比）。

### 边界说明

与 **G-02** 合并后只需保留一条；单独保留会把同一贡献数两次。

### 检索覆盖说明

- 关键词：`narrative approach versus event study macroprudential`、`event study continuous index identification comparison`、`macroprudential policy shocks high frequency identification`。
- 命中：Rojas et al. (2020)、Fernández-Gallardo & Lloyd (2026)、Chari et al. (2022)、Galán (2026)、BoC SAN 2025-4、Paris Dec 2023 CCyB 事件研究。
- 未命中：同一数据上的识别策略对照。
- 未覆盖：WoS / Scopus。

### 供人工复查的线索

1. **Rojas, D., Vegh, C. A. & Vuletin, G. (2020)**，*The Macroeconomic Effects of Macroprudential Policy: Evidence from a Narrative Approach*，NBER WP 27687。**← 池内 #24**
2. **Fernández-Gallardo, Á. & Lloyd, S. (2026)**，*The transmission of macroprudential policy in the tails: evidence from a narrative approach*，*Journal of Applied Econometrics*，DOI [10.1002/jae.70082](https://doi.org/10.1002/jae.70082)。**← 池内 #06**（摘要不可得，题名级）
3. **Galán, J. (2026)**，*A Macroprudential Policy Index*（含叙事筛选 + 分位回归），CFM Discussion Paper 2026-11。**[全文片段]** [PDF](https://www.lse.ac.uk/CFM/assets/pdf/CFM-Discussion-Papers-2026/CFMDP2026-11-Paper.pdf)（作者名依 PDF 首页片段，待核）

---

## G-09 · 相邻

**候选原文**：「stance（立场）」与「intensity（强度）」混用，缺统一口径。
**锚点**：ECB 2024、Croatia 2024、Romania 2025。

### 池内回扫（25 篇）→ 混用是**池内可直接观察的事实**

同一批池内文献，对「stance」至少有四种所指：
- `#17`/`#23` Chari et al.：把**强度指数**叫 stance（*"macroprudential stance"* = intensity index）；
- `#15` Budnik et al. (2024)：把**模型 distance-to-tail** 叫 stance（半结构模型，89 家银行/19 个经济体）；
- `#09` Škrinjarić (2024)：把**分位回归下的政策松紧**叫 stance，并明说结果依赖变量定义；
- `#18` Alupoaiei et al. (2025)：把**前瞻规则（CCyB + LTV）**叫 stance；
- 而 `#01`/`#02` 用的是 intensity（强度）。
→ 术语混用不是文献缺口，是**池内现状**。**[摘要/全文片段]**

### 三档结论：**相邻**

「混用」这个观察本身已被至少三篇综述/框架指出：ESRB (2024-01) 专门给 stance 下定义（tight/neutral/loose）并配分类规则；Arslan & Upper (2017, BIS Papers 94b) 指出测量 stance 的困难与 inaction bias；Škrinjarić (2024, HNB WP / SUERF) 做了 measurement 问题的系统梳理；BoE SWP 1075 (2024) 与 *JoES* (2026) 综述也把「stance 评估仍困难」列为结论。因此「指出混用」不构成贡献；**给出可操作的二维口径**才构成。

### 最近邻逐项对比

| 维度 | 最近邻 A：ESRB (2024) stance framework | 最近邻 B：Škrinjarić (2024) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 如何判定一国 stance 为 tight/neutral/loose，并跨国可比 | stance 评估的测量问题（变量定义、工具、方法） | stance 与 intensity 的概念边界与映射 | A 给了操作定义但未与 intensity 明确区分；B 梳理了问题但未给统一口径 |
| 口径 | stance = 风险 vs 措施的松紧判断；措施按 legal status/方向/分步量化 | 结论依赖变量定义与设定 | 两维：intensity = 单次动作幅度；stance = 累积强度相对风险的判断 | A 实际把 intensity 的元素装进 stance，仍未分离 |
| 数据情境 | EU/EEA | 克罗地亚（示例） | 未指定 | — |

**差异声明**：可站住的差异 = 给出一个**可操作的映射**：intensity 是可加的幅度测度（μ），stance 是 μ 的累积与风险基准的比较（例如 μ 的 z-score 过阈值即判 tight），并说明两者在什么条件下会给出相反信号。不可站住的版本 = 只指出「术语混用」——这已被 ESRB、BIS、Škrinjarić、BoE 四家说过。

### 检索覆盖说明

- 关键词：`macroprudential stance definition measurement`、`stance versus intensity macroprudential`、`ESRB stance framework`、`macroprudential stance assessment literature review`。
- 命中：ESRB (2024)、Arslan & Upper (2017)、Škrinjarić (2024)、BoE SWP 1075 (2024)、JoES (2026)、Budnik et al. (2024)、Chari et al. (2022)。
- 未命中：把两者形式化分离并给出映射规则的学术论文。
- 未覆盖：WoS / Scopus。

### 供人工复查的线索

1. **ESRB (2024-01)**，*Improvements to the ESRB macroprudential stance framework*，[PDF](https://www.esrb.europa.eu/pub/pdf/reports/esrb.macroprudentialstanceframework~bcfa385e4d.en.pdf)。**[全文片段]**
2. **Arslan, Y. & Upper, C. (2017)**，*Macroprudential frameworks: implementation and effectiveness*，BIS Papers No 94b：*"these challenges naturally extend to measuring 'macroprudential policy stance'"*，并记录 EM 的 inaction bias。**[摘要]** [BIS Papers 94](https://www.bis.org/publ/bppdf/bispap94.pdf)
3. **Škrinjarić, T. (2024)**，*Macroprudential stance assessment: problems of measurement, literature review and some comments for the case of Croatia*，HNB 工作论文；SUERF Policy Note 版亦可见。**[摘要]** [SUERF](https://www.suerf.org/publications/suerf-policy-notes-and-briefs/macroprudential-stance-assessment-problems-of-measurement-and-literature-review/)
4. **BoE SWP No. 1075 (2024)**，同 G-03 线索 3。

---

## G-10 · 伪空白（**字面判死**；收窄版可重开为「相邻」）

**候选原文**：公告日 vs 生效日的效应差异缺系统检验（EU 记录了两者但只用其一）。
**锚点**：《Assessing…EU》(2024)。

### 池内回扫（25 篇）→ 直接命中反例

- `#01` **Eller et al. (2020) 在线附录**：明确构造了**三种日期口径**的 MPPI——按实施日、按公告日、以及**混合版**（收紧用公告日、放松用实施日），并写明理由：*"a loosening policy action for the same instrument would in turn not allow for an instantaneous reaction as the old regulations stay in place until the implementation date. Hence … we used announcement dates for tightening policy measures, while factoring in the implementation dates for loosening measures."* 该混合版用于正文的计量分析。**[全文片段]**
  → 「没人处理公告/生效之别」在池内即被否掉。
- `#02` Coulier & De Schryder (2024)：指数是**公告**口径（"indices of macroprudential policy announcements"），确实只用其一——候选这句话在这一篇上成立，但不构成「缺检验」。**[摘要]**

### 三档结论：**伪空白**

判死依据是四组独立证据，其中一组在池内：

| # | 文献/出处 | 做了什么 | 与本 gap 的关系 | 证据等级 |
|---|---|---|---|---|
| 1 | **Eller, Martin, Schuberth & Vashold (2020)**，OeNB FEI Q2/20 及其在线附录（池内 `#01`） | 三种日期口径的指数并给出选择理由，混合版进入正文计量 | 公告/生效的口径差异已被**系统处理**（构造层面） | [全文片段] |
| 2 | **Duprey, T., Fernandes, V., Tuzcuoglu, K. & Walia, R. (2025)**，*Effects of macroprudential policy announcements on perceptions of systemic risks*，Bank of Canada Staff Analytical Note 2025-4（2025-02-06） | 建 1980s 以来加拿大 MPP 事件史，测量**公告→实施滞后**（借款人侧中位数 1 个月、贷款人侧约 6 个月），并估计**公告**对市场型系统性风险感知的短期效应 | 公告日效应被系统估计；滞后被量化 | [全文片段] |
| 3 | **UCP（葡萄牙天主教大学）2024 硕士论文**，*Macroprudential Policy Spillovers: Do Capital Buffers Influence Non-Bank Financial Intermediation in the Euro Area?* | 专设一节 "Comparison of intensity using the enforcement or announcement date"：phase-in 的 CCB 在实施口径下呈阶梯、在公告口径下呈跳变 | 两种日期构造的指数被**并置比较** | [全文片段]（非同行评议） |
| 4 | **德国 CCyB 研究（Eesti Pank 研讨会，2026-03-23）** | 2022 年德国 CCyB 上调，银行贷款与利率的变化**出现在公告之后、实施之前** | 直接给出「公告效应领先于生效效应」的证据 | [摘要片段]（作者待核） |

**判死依据**：候选的两半都站不住——①「缺系统检验」被 #1–#4 否定（构造层面、事件研究层面、滞后计量层面都有人做）；②「EU 记录两者但只用其一」只对 `#02` 一篇成立，而 `#01` 恰恰是「两者都用、且按方向分别用」。

### 边界说明（留一条可重开的口子）

仍未被覆盖的是：**同一数据集、同一结果变量上，把公告口径与生效口径的系数并置估计，并量化两者之差**（#3 比的是指数路径不是效应；#4 是单国单工具；#1 是构造选择）。若人审把候选收窄为这一句，可重开为**相邻**——本轮未命中该版本。按现文本（「缺系统检验」），判伪空白。

### 检索覆盖说明

- 关键词：`announcement versus implementation macroprudential policy effects`、`anticipation effect macroprudential announcement implementation lag`、`countercyclical capital buffer announcement effect`、`announcement date enforcement date index`。
- 命中：Eller et al. (2020)、BoC SAN 2025-4、UCP 2024、德国 CCyB 研究、Paris Dec 2023 CCyB surprise 事件研究、巴西央行 WP 503（预期到的 CCyB 激活）。
- 未覆盖：WoS / Scopus；BoC/UCP/德国研究均未读到全文，只读片段。
- 说明：本条判定**部分依赖非同行评议材料**（硕士论文、研讨会摘要），这是本批证据链最弱的一处，已在人工复核清单中标出。

### 供人工复查的线索

1. **Eller et al. (2020)** 在线附录，[PDF](https://www.oenb.at/dam/jcr:a928c04a-661c-4965-ba31-efa8ec8acf0d/eller_online_supplement_feei_2_20.pdf)。**← 池内 #01**
2. **Duprey, Fernandes, Tuzcuoglu & Walia (2025)**，Bank of Canada Staff Analytical Note 2025-4，[PDF](https://www.banqueducanada.ca/wp-content/uploads/2025/02/san2025-4.pdf)；政府出版物记录：[链接](https://publications.aws.tpsgc-pwgsc.cloud-nuage.canada.ca/site/eng/9.949497/publication.html)。
3. **UCP (2024)** 硕士论文，[全文](https://repositorio.ucp.pt/server/api/core/bitstreams/81383036-9dd2-40bd-8dfc-614f6d3b5971/content)（作者待核）。
4. **Eesti Pank 研讨会（2026-03-23）**，*The impact of the countercyclical capital buffer on corporate loans: the German experience*，[页面](https://www.eestipank.ee/en/calendar/research-seminar-impact-countercyclical-capital-buffer-corporate-loans-german-experience-23032026)。

---

# 本批小结

## 计数

| 判定 | 条目 | 数量 |
|---|---|---|
| **伪空白** | G-10 | **1** |
| **相邻** | G-01、G-02、G-03、G-04、G-05、G-06、G-07、G-08、G-09 | **9** |
| **候选真空白（主判定）** | （无） | **0** |
| 收窄后可重开为「候选真空白（待人工抽查）」 | G-01、G-04 | （2） |

与旧批（监管不确定性方向：17 条 → 0 真空白 / 4 伪空白）相比，本批的形态不同：**伪空白只有 1 条，但「字面版本该判死」的有 3 条**（G-01、G-04、G-10）——它们的问题都是**措辞写过头**，而不是命题无价值。

## 需要人工重点复核的条目（按优先级）

1. **G-01｜措辞必须改，且改法决定贡献大小**。反例在池内（`#17`/`#23` Chari et al. 2022；`#23` 的 NBER 版与 `#17` 的 WoS 版同文，等于被数了两次）。必须把「跨国没有强度变量」改为「跨国强度只覆盖 CCyB/LTV/FX 三类工具，其余 14 类仍是 ±1」。**复核动作**：读 Chari et al. 的 Section 3.1 测量定义 + Bergant & Forbes (2021) 的三件套，确认覆盖边界。这一条的收窄版是本课题唯一一个「字面判死、收窄后可能成立」的位置。

2. **G-04｜本批最高翻盘风险，取决于一句口径**。Sun, Qian & Yu (2024, *PBJ*) 与 Sun, Xu, Yan & Gong (2025, *SAGE Open*) 已经用「文本 + 机器学习」构造了中国**影子银行监管强度**指数并做效度检验。若人审接受「影子银行监管属宏观审慎工具箱」，本条直接判**伪空白**；若不接受，则必须把贡献写成「参数级抽取（阈值/scope/例外/约束力）× 跨国 × 与 iMaPP 对齐 × 用 MaPPDI/EU 指数做效度基准」四条同时成立。**复核动作**：读 Sun et al. (2024) 的指标构造章节，确认它是「文件级力度打分」还是「参数抽取」——这是唯一能救本条的事实区分。

3. **G-10｜已按字面判死，但证据链最弱**。四条反证里，池内 `#01` 最硬（构造层面），BoC (2025) 次之，UCP 硕士论文与德国研讨会摘要都不算同行评议。**复核动作**：读 Eller et al. 在线附录第 3 节与 BoC SAN 2025-4 的实证部分；若人审只认期刊，可把本条上调为「相邻」，但必须放弃「缺系统检验」的说法。

4. **G-05｜残余很窄，需拍板「跨出欧洲」算不算一条 gap**。欧洲内部已从单篇推广到 ESRB 官方框架（legal status 是分类第一列），且池内 `#01` 已给建议类与法律约束类不同权重。**复核动作**：确认 iMaPP 与 Cerutti et al. (2017) 64 国库确实没有 legal status 字段（本轮只做了网页检索，未核数据字典）。

5. **G-06｜判定依赖一篇未读的元分析**。若 IMF WP/20/67 已按测量类型分层报告系数，本条应改判伪空白。**复核动作**：读 WP/20/67 表 4–6 与 Appendix 中 "Results from other MPM measurements" 一节。

6. **G-02 / G-08 / G-20 合并后再核**。三条是同一命题的三种说法，分开计数会虚增贡献。合并后是否仍「相邻」，取决于能否把「目标参数不同」写清楚。

## 建议合并的条目

| 合并组 | 成员 | 合并后的命题 | 备注 |
|---|---|---|---|
| A | **G-02 + G-08**（吸收 G-20 的赋权问题） | 测量路线与识别策略的对照：同一政策事件集上，四套度量 / 两类识别给出什么 | 与旧批 U2 的形态一致；这是最可做的一条 |
| B | **G-03 + G-06** | 强度测量的效度与结论分歧的归因 | 都需要「外部基准」和「方差分解」，共用数据 |
| C | **G-07 + G-13**（G-13 在批 2） | 跨工具可比性与权重敏感性 | 同一问题的两面 |
| 不合并 | **G-01** | 跨国全工具强度变量是否存在 | 它是「变量层」命题，与其他条不同层 |
| 降级 | **G-05** | 全球法律约束力维度 | 建议降为 G-01 的一个子维度，而非独立 gap |
| 独立保留 | **G-09、G-10** | 概念口径 / 日期口径 | G-10 已判死，仅保留其收窄版 |

## 对抽取与流程的两条观察

1. **「池内回扫」缺失再次出现，而且这次更严重**：G-01 的反例在池内出现两次（同文两版），抽取时按题名（"Spillovers at the extremes…"）判断，没有读摘要里的 "intensity"；G-10 的反例藏在池内 `#01` 的**在线附录**里——只读摘要必然漏掉。建议抽取阶段强制「摘要 + 附录关键词扫描」两步。
2. **25 篇池里有两组重复**（`#03`=`#12`、`#17`=`#23`），独立文献 23 篇。重复会虚增「池内覆盖」的错觉，建议 corpus 先去重再算覆盖，并复核 `10-pool.md` 的「摘要可得 18/25」是否把重复篇目也重复计了。

## 本批检索覆盖总表

| 库 / 入口 | 是否使用 | 限制 |
|---|---|---|
| OpenAlex API | 是（`search` / `title_and_abstract` / `fulltext.search`） | **无 API key**，与同 IP 共享日额度；`fulltext.search` 噪声极大，仅作线索 |
| 网页检索 | 是 | 聚合 NBER、ScienceDirect、Wiley、Springer、SAGE、AEA、BIS、ECB、ESRB、OeNB、BoC、NBS、IMF、RePEc/EconPapers、econstor、央行工作论文 |
| PDF 全文 | **否** | 工具不支持 `application/pdf`；所有 PDF 内容均为检索引擎返回片段，未通读 |
| WoS / Scopus / CNKI | **否** | 无检索权限；中文文献仅网页间接覆盖 |
| Semantic Scholar | 否 | 本轮未用（上一批曾 429） |
| 时间范围 | 不限 | 命中集中在 2016–2026 |

**一句话结论**：G-01–G-10 里没有一条是干净的「候选真空白」；G-10 按字面判死，G-01 与 G-04 的**字面版本也该判死**，但两者各有一个收窄后仍然站得住的版本——**G-01 收窄为「全工具跨国强度」、G-04 收窄为「参数级 LLM 抽取 + iMaPP 对齐 + 人工编码基准」**。这两个收窄版是本课题真正的落点，其余条目应合并或降级。
