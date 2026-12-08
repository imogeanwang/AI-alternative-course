# 宏观审慎强度方向 · 批 2 核验（G-11 – G-20）

> 角色：gap-verifier（**只核验不裁决**）。
> 输入：`20-gaps-draft.md`（G-11–G-20）、`corpus/10-pool.md`（25 篇）、`corpus/30-notes/`（25 篇）、`corpus/90-final.md`、`35-paper-notes.md`（印度 2026 / EU 2024 全文精读）、`verify-macro-b1.md`（批 1 已判 G-01–G-10，本文件不重复）。
> 核验时间：2026-12-08。
> 判定口径：**伪空白** = 已有文献做过同一问题（须给作者/年份/出处/发现/链接）；**相邻** = 有近似工作但未完全覆盖（须给 1–2 篇最近邻逐项对比 + 差异声明）；**候选真空白** = 未发现反证与近似工作（须附检索覆盖说明，标「待人工抽查」）。
> 证据分级：`[摘要]` / `[全文片段]` / `[题名级]` / `[转引]`（沿用批 1 口径）。

## 本批方法说明

1. 每条先做池内回扫（23 篇独立文献；`#03`=`#12`、`#17`=`#23` 为重复），再查池外。
2. 池内篇目以 `30-notes` 的摘要为准；摘要不可得者（`#02`、`#03`、`#16` 等）依 `35-paper-notes.md` 的全文精读补足，仍缺的标「题名级」。
3. 工具限制与批 1 相同：OpenAlex 无 key、PDF 不可抓取、无 WoS/Scopus/CNKI 权限。**所有池外文献均可按 DOI/标题复核，未命中即标「存疑」而非硬判**。

---

## G-11 · 相邻（「只有印度、罗马尼亚两国」这半句按字面判死）

**候选原文**：新兴市场强度测量稀缺（印度、罗马尼亚各一国）。
**锚点**：《India》(2026)、《Romania》(2025)。

### 池内回扫（25 篇）

- `#03`/`#12` Devi & Bardhan (2026)：印度 MaPPDI，生命周期固定权重，单国、14 类工具（`35-paper-notes.md` 全文精读）。
- `#18` Alupoaiei, Kubinschi & Neagu (2025)：罗马尼亚，LTV + CCyB 的前瞻规则；**测的是模型隐含 stance，不是强度指数**。
- `#01` Eller et al. (2020)：11 个 CESEE 国家——其中多数是新兴市场（虽为 EU 成员），已有强度调整指数。**池内就已不止「印度 + 罗马尼亚」两国**。
- `#09` Škrinjarić (2024)：克罗地亚（新兴市场）stance 评估；`#21` Apergis et al. (2022)：65 国 GMPI（含大量 EMs），但指数是计数型。
- 结论：候选的描述对「池」大致成立（有强度指数的 EM 只有印度、CESEE 区域），但把「池内观察」写成了「文献稀缺」——这一步在池外不成立。

### 三档结论：**相邻**

判相邻而不判伪空白，理由是：池外确有新兴市场的强度/立场指数，但**没有一个是跨国、跨工具的 EM 强度库**；「稀缺」作为相对判断仍站得住，「只有两国」作为事实判断已被否掉。

### 最近邻逐项对比

| 维度 | 最近邻 A：Funke, Tsang & Zhu (2018) | 最近邻 B：Fendoğlu (2017, *JBF* 79) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 中国 70 个城市的**区域差异化**宏观审慎强度 → 房价 | 18 个主要 EME 的宏观审慎立场指数 → 信贷周期与资本流 | 新兴市场的**跨国**强度测量为何稀缺、缺在哪 | A 是次国家级、单国；B 是跨国但只覆盖「广泛使用的工具」且以动作库累加为基础 |
| 测量口径 | 「time-varying city-level macroprudential policy intensity indicator」，2010–2017 | 「an index of the macroprudential policy stance for widely-used tools」，自建 + 国别来源 | 与 iMaPP 对齐的 EM 强度变量 | A 不跨国；B 的指数是否含幅度**未通读原文，待核**（题名/摘要只说 stance index） |
| 数据情境 | 中国、城市—年 | 18 个 EME、季度 | 全球 EM | 覆盖与颗粒度均不同 |
| 核心发现 | 工具箱向城市级精细化演进 |  borrower-based 工具、境内导向工具、本币准备金要求更有效 | —（测量问题） | A/B 证明「EM 强度不是无人做」，但都没做成可复用的跨国库 |

**差异声明**：可站住的差异 = 「**跨国 + 全工具 + 可与 iMaPP 对齐**的新兴市场强度变量」仍缺；不可站住的版本 = 「新兴市场只有印度、罗马尼亚两国在做强度」——中国（70 城）、18 个 EME、哥伦比亚都有。若人审要保留本条，必须把措辞改为「EM 强度测量零散、单国/次国家、不可比」，并直接并入 G-01 的收窄版（全工具跨国强度），否则会被审稿人用 Funke et al. 与 Fendoğlu 一句话打掉。

### 检索覆盖说明

- 库/入口：OpenAlex（`title_and_abstract.search`，按被引排序）、网页检索（ScienceDirect、Springer、TCMB、BIS、ESRB、Semantic Scholar 引用列表）。
- 关键词：`macroprudential intensity index`（36 条命中）、`macroprudential stance measure`（89 条命中）、`macroprudential policy intensity index emerging markets Brazil Turkey`、`macroprudential policy intensity index China construction`。
- 时间范围：不限（命中 2014–2026）。
- 未覆盖：WoS / Scopus / CNKI / 西语葡语文献；Fendoğlu (2017) 与 Funke et al. (2018) 均**未读全文**，指数是否含幅度待核。

### 供人工复查的线索

1. **Funke, M., Tsang, A. & Zhu, L. (2018)**，*Not all cities are alike: House price heterogeneity and the design of macro-prudential policies in China*，BOFIT Discussion Paper 17/2018（摘要原话：*"we construct a time-varying city-level macro-prudential policy intensity indicator for 70 Chinese cities from 2010-2017"*）。[BOFIT 记录](https://urn.fi/URN:NBN:fi:bof-201811142128)。**[摘要]**
2. **Fendoğlu, S. (2017)**，*Credit cycles and capital flows: Effectiveness of the macroprudential policy framework in emerging market economies*，*Journal of Banking & Finance* 79: 110–128，DOI [10.1016/j.jbankfin.2017.03.008](https://doi.org/10.1016/j.jbankfin.2017.03.008)；工作论文版 TCMB WP 17/13（[TCMB 页面](https://tcmb.gov.tr/wps/wcm/connect/EN/TCMB+EN/Main+Menu/Publications/Research/Working+Paperss/2017/17-13)）。**[摘要]**
3. **Gómez, Lizarazo, Mendoza & Murcia (2016/2019)**，哥伦比亚 MPP index（含 `ΔMPP_index × 宏观变量` 交互），BIS 会议稿与 *JFI* (2019) 版，DOI [10.1016/j.jfi.2019.100843](https://doi.org/10.1016/j.jfi.2019.100843)。**[全文片段]**
4. **Arakelyan, M. (2023)**，*Macroprudential Policies and Capital Controls Over Financial Cycles*（Semantic Scholar 引文列表显示其构造「large and granular dataset on prudential and capital measures」）。**[题名级]**

---

## G-12 · 相邻（「无法对话」这半句已被官方框架部分否掉）

**候选原文**：半结构模型 stance 与文本强度不可比，两套语言无法对话（ECB 2024 vs EU 2024）。
**锚点**：ECB 2024（池内 `#15` Budnik et al.）、EU 2024（池内 `#02` Coulier & De Schryder）。

### 池内回扫（25 篇）

- `#15` Budnik, Boucherie & Panos (2024, *Economics of Transition*? DOI 10.1111/ecno.12244)：89 家银行、19 个经济体的半结构模型 → distance-to-tail 的 stance。
- `#02` Coulier & De Schryder (2024)：scope / 阈值 / 法律约束力的人工编码强度指数（注意：**不是文本自动抽取**，候选把它叫「文本强度」不准确）。
- `#17`/`#23` Chari et al. (2022)：强度指数；`#18` 罗马尼亚：模型隐含 stance；`#09` 克罗地亚：分位回归 stance。
- 结论：池内**并存**模型派与指数派，但没有一篇做两者的对照或映射——候选的「池内前提」成立。

### 三档结论：**相邻**

池外最硬的证据是**ESRB 的 stance 框架本身就把两套语言装进同一个框架**：「The stance framework is based on a growth-at-risk (GaR) approach and indicator-based approaches. An indicator-based approach is used for both borrower-based measures (BBM) and for capital-based measures (CBM).」并明确「different tools can provide distinct stance assessments」。也就是说「模型 vs 指标」在官方层面已经被要求并置解读，只是没有做成**统计上可检验的一致性检验**。

### 最近邻逐项对比

| 维度 | 最近邻 A：ESRB (2024-01) stance framework | 最近邻 B：ESRB Expert Group on Macroprudential Stance, Phase II (2021-12) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 给成员国判 tight/neutral/loose，并**同时**用 GaR 与指标法 | 系统盘点 GaR / 半结构模型 / 指标法各自的适用面与局限 | 模型 stance 与（文本）强度是否可比、能否映射 | A/B 是**框架层面的并置**（同一报告里并列呈现），不是测量层面的等价性检验 |
| 测量口径 | GaR 分位回归 + BBM/CBM 指标法（含分步量化） | 同上，另含 semi-structural macro-micro model 一节 | 把 distance-to-tail 与强度指数放到同一标度 | A/B 没有给出两套分数的换算函数或相关性 |
| 数据情境 | EU/EEA | EU/EEA | 未指定（可跨国） | 地理上重叠 |
| 结论 | 不同工具可给出不同 stance，需综合解读 | 模型能补充传导渠道，但不能替代指标 | — | A/B 证明「两套语言可以放在一张表里」，但没证明「可换算」 |

**差异声明**：可站住的差异 = 把「可比性」变成可检验命题：在同一国家—季度上，计算 distance-to-tail 的 stance 与强度指数的**秩相关、符号一致率、分歧时点**，并给出一个单调映射（或证明不存在单调映射）。不可站住的版本 = 「两套语言无法对话」——ESRB 已在同一框架里并置，且 `#09` Škrinjarić (2024) 也已实证「变量定义不同 → 结论不同」。另需纠正：`#02` 是**人工编码**，不是文本抽取，候选把它与「文本强度」等同是事实错误。

### 检索覆盖说明

- 库/入口：OpenAlex（`macroprudential stance measure`，89 条）、网页检索（ESRB 报告库、HNB、SUERF、BIS）。
- 关键词：`macroprudential stance model-based versus index-based`、`distance-to-tail macroprudential stance composite indicator`、`GaR stance indicator approach comparison`、`ESRB stance framework`。
- 时间范围：不限（命中集中 2021–2026）。
- 未覆盖：WoS / Scopus；ESRB 两份报告的正文只读到检索片段（未通读）；**未命中**「模型 stance 与强度指数的统计一致性检验」这一具体工作 → 该子命题标「存疑，升级人工」。

### 供人工复查的线索

1. **ESRB (2024-01)**，*Improvements to the ESRB macroprudential stance framework*：摘要级原话见上。[PDF](https://www.esrb.europa.eu/pub/pdf/reports/esrb.macroprudentialstanceframework~bcfa385e4d.en.pdf)。**[全文片段]**
2. **ESRB (2021-12)**，*Report of the Expert Group on Macroprudential Stance – Phase II (Implementation)*：含「Semi-structural macro-micro model」一节，并写明「The tools emphasise specific aspects … and can provide distinct stance assessments」。[PDF](https://www.esrb.europa.eu/pub/pdf/reports/esrb.report_of_the_Expert_Group_on_Macroprudential_Stance_Phase_II202112~e280322d28.en.pdf)。**[全文片段]**
3. **Škrinjarić, T. (2023/2024)**，HNB 工作论文（[PDF](https://hnbnetra.hnb.hr/c/document_library/get_file?uuid=a01e2482-058a-bf2a-2a84-5931a727dea9&groupId=20182)）：实证显示「somewhat different results could be obtained based on variable definition」。**← 池内 #09**

---

## G-13 · 相邻（「少有人系统做」站得住；「没人做」站不住）

**候选原文**：强度指数的权重敏感性少有人系统做（EU 试了三种权重）。
**锚点**：《Assessing…EU》(2024)、《CESEE》(2020)。

### 池内回扫（25 篇）→ 权重敏感性在池内已出现两次

- `#01` Eller et al. (2020)：**三种加权规则**并列（正文与在线附录），等于做了一次「换权重看结论」的稳健性检查。候选括号里说的「EU 试了三种权重」其实指的是这一篇（CESEE），锚点写错了。
- `#06` Fernández-Gallardo & Lloyd (2025/2026)：其 MaPP 指数**按动作类型加权**（activation / recalibration / deactivation），并明确做「Alternative Macroprudential Policy Index」：把加权指数转成五值离散变量 \{−2,−1,0,1,2\} 重跑主回归，报告「results … qualitatively similar」。**[全文片段]**
- `#02` EU 2024：四个维度（timing / scope / threshold / legal enforceability）合成，未见系统权重敏感性检验（`35-paper-notes.md` 未提）。
- 结论：池内已有「换一种权重再跑一遍」的惯例动作，但没有「权重空间上的系统敏感性分析」。

### 三档结论：**相邻**

「少有人系统做」作为程度判断成立；作为「没人做」则不成立——2026 年已有一篇专门审计权重/构成选择的论文（Li 2026, *JFS*），IMF 的系统性脆弱指数也用了 PCA 最优聚合 + Monte Carlo。

### 最近邻逐项对比

| 维度 | 最近邻 A：Li (2026, *JFS*) | 最近邻 B：Fernández-Gallardo & Lloyd (2025/2026)【池内 #06】 | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 宏观审慎政策的**构成加权**（policy-composition / target-specific weights）如何影响跨国 bank risk（SRISK）结论 | 叙事法识别 MaPP 冲击；指数按动作类型加权 | 强度指数的权重选择会不会改变**效应估计** | A 审的是「风险归因 + 权重」对系数符号的影响（结论：换国别归因会**反转符号**），不是强度指数的权重；B 只做一次替代权重 |
| 测量口径 | iMaPP（35 经济体，2005–2019）+ 自建 policy-composition 权重；比较 alternative weights | 动作类型加权指数 + 五值离散替代 | 权重方案（等权/生命周期/多维/文本）对系数的影响 | A 的权重是「风险—政策映射」权重，不是「动作幅度」权重；B 的替代只换编码粒度 |
| 方法 | 固定模型与观测、只换权重与归因，重估系数和 | 局部投影/分位回归 + 替代指数重估 | 全局敏感性（Monte Carlo / Sobol / 权重扰动） | 两者都是「换一两个版本」，不是**方差分解式的系统敏感性** |
| 数据情境 | 35 经济体、月度 | 12 个发达经济体 | 未指定 | — |

**差异声明**：可站住的差异 = 做**权重空间的全局敏感性分析**：在单纯形上抽样权重（或对每一维权重做 Monte Carlo 扰动），报告系数符号翻转率、量级分布、显著性损失率，并给出「哪些结论对权重稳健」的清单。不可站住的版本 = 「没人做过权重敏感性」——Li (2026) 已把「权重/构成选择改变结论」做成了论文，`#01`、`#06` 也各做了一次替代权重。本条若单独成章，只能作为**稳健性小节**，不宜当贡献点（与 `30-scout.md` 的 U5 定位一致）。

### 检索覆盖说明

- 库/入口：OpenAlex（`macroprudential index weighting scheme` 仅 2 条 → 说明该短语在题名/摘要层面几乎无人用）、网页检索（ScienceDirect、BdE、IMF、ESRB、BIS）。
- 关键词：`macroprudential index weighting sensitivity`、`alternative weights composite indicator`、`policy-composition weighting`、`Monte Carlo composite indicator uncertainty`。
- 时间范围：不限（命中 2025–2026 为主）。
- 未覆盖：WoS / Scopus；**未做**方法学库（JRC/OECD 复合指标手册、*Environmental Modelling & Software* 的敏感性分析文献）的系统检索——这是本条最大的漏检风险，若人审要追「系统敏感性」的方法先例，应补这一次检索。

### 供人工复查的线索

1. **Li, J. (2026)**，*Comparability before portability: Macroprudential policy and market-implied bank risk across economies*，*Journal of Financial Stability*，DOI [10.1016/j.jfs.2026.101623](https://doi.org/10.1016/j.jfs.2026.101623)。摘要原话：*"Policy-composition weighting yields modest retrospective calibration gains. Alternative weights retain gains without establishing prospective performance."* **[摘要]**
2. **Fernández-Gallardo, Á. & Lloyd, S. (2025/2026)**，Banco de España WP 2519 / *Journal of Applied Econometrics*，DOI [10.1002/jae.70082](https://doi.org/10.1002/jae.70082)；「Alternative Macroprudential Policy Index」一节见 [BdE PDF](https://www.bde.es/f/webbe/SES/Secciones/Publicaciones/PublicacionesSeriadas/DocumentosTrabajo/25/Files/dt2519e.pdf)。**← 池内 #06**
3. **IMF WP/2025/146**，*Systemic Vulnerabilities Index*（PCA 最优聚合 + Monte Carlo），[PDF](https://www.imf.org/en/-/media/files/publications/wp/2025/english/wpiea2025146.pdf)：说明「聚合权重 + 不确定性」在邻近指标上已是标准动作。**[全文片段]**

---

## G-14 · 相邻（渠道已被反复测；「强度」这一维仍缺，但字面版本有判死风险）

**候选原文**：非银/影子银行渠道的强度效应未被测量。
**锚点**：《Borrower- and lender-based》(2022)。

### 池内回扫（25 篇）

- `#21` Apergis, Aysan & Bakkar (2022)：GMPI **总量指数拆成借款人/贷款人工具**，看对银行系统性风险的互补性；摘要提到「heterogeneous … may vary depending on the set of tools … bank size, TBTF, leverage, liquidity and concentration」。**它测的是银行系统性风险，不是非银渠道**；指数是计数型。
- `#25` Acharya et al. (2020)：LTI/LTV 的传导，含「其他未被直接约束的资产类别」的溢出——但对象是银行信贷与房价，不是 NBFI。
- `#08` Alam et al. (2019)：iMaPP；`#04` 元分析提到「leakages and spillovers」显著，但没单列非银。
- 结论：池内**没有任何一篇**测非银/影子银行渠道——候选的池内前提成立。

### 三档结论：**相邻**

池外这条渠道**已经被正面研究过两次以上**，缺的只是「强度」口径：

1. **Claessens, Cornelli, Gambacorta, Manaresi & Shiina (2021, BIS WP 927)**：24 个 FSB 监测辖区、2002–17，MaP episodes（净收紧）→ 银行资产与 NBFI（narrow measure）。发现本国净收紧**提高** NBFI 活动、降低银行资产；外国收紧则相反。**用的是 episode/净收紧，不是强度。**
2. **Hodula & Ngo (2024, *Economic Modelling* 132: 106657)**：23 个 EU 国家、1999–2019 季度数据，自建影子银行贷款数据集；发现宏观审慎收紧与影子银行贷款更快增长相关，低资本银行部门出现「策略性信贷转移」。**宏观审慎变量的口径待核**（摘要片段被截断，未见是否加权）。
3. **Sun, Qian & Yu (2024, *PBJ*)** 与 **Sun et al. (2025, *SAGE Open*)**：中国影子银行**监管强度**指数（文本 + ML）→ 银行信贷/银行风险。这是「强度」与「影子银行」同时出现的唯一一组——但测的是**监管强度对银行的影响**，不是「宏观审慎强度 → 非银规模」。

### 最近邻逐项对比

| 维度 | 最近邻 A：Claessens et al. (2021, BIS WP 927) | 最近邻 B：Hodula & Ngo (2024, *EM* 132) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 宏观审慎（本国/外国）→ NBFI 活动与占比 | 宏观审慎 → 影子银行贷款（泄露） | 宏观审慎**强度** → 非银/影子银行渠道 | A 用 episode（有无/净方向）；B 的口径待核；两者都没把「幅度」当处理变量 |
| 测量口径 | MaP episodes，net tightening（±1 型） | 自建 EU 宏观审慎指标 + 影子银行贷款 | 强度（scope/阈值/约束力） | 强度维度缺席 |
| 数据情境 | 24 辖区、2002–17 | 23 个 EU 国、1999–2019 季度 | 未指定 | 情境重叠度高 → 差异只能靠「口径」 |
| 核心发现 | 本国收紧 → NBFI 份额上升（监管套利） | 收紧 → 影子银行贷款增长更快；低资本部门更明显 | — | A/B 已证「渠道存在」，本 gap 只能证「幅度是否非线性」 |

**差异声明**：可站住的差异只有一条：把处理变量从「有无收紧」换成「收紧多少」，检验 NBFI 转移是否**随强度递增**（阈值效应/非线性），以及在低资本银行部门是否更强。**不可站住的版本**：「非银渠道的效应未被测量」——A、B 已测；若人审接受影子银行监管强度（Sun et al.）覆盖该渠道，本条直接判**伪空白**。这条与 G-04 共用同一个口径判断，建议合并处理。

### 检索覆盖说明

- 库/入口：OpenAlex（`macroprudential non-bank financial intermediation`，92 条命中）、网页检索（BIS、ScienceDirect、CNB、EconPapers）。
- 关键词：`macroprudential non-bank financial intermediation`、`shadow bank lending macroprudential leak`、`NBFI regulation intensity`。
- 时间范围：不限（命中 2021–2026）。
- 未覆盖：WoS / Scopus；Claessens et al. 与 Hodula & Ngo 均**只读摘要/片段**，Hodula & Ngo 的宏观审慎变量构造未核 → 标「待核」。

### 供人工复查的线索

1. **Claessens, S., Cornelli, G., Gambacorta, L., Manaresi, F. & Shiina, Y. (2021)**，*Do macroprudential policies affect non-bank financial intermediation?*，BIS Working Papers No 927（2021-02），[BIS 页面](https://www.bis.org/publications/working-paper-927-do-macroprudential-policies-affect-non-bank-financial-intermediation) / [PDF](https://www.bis.org/publ/work927.pdf)。**[摘要]**
2. **Hodula, M. & Ngo, N. A. (2024)**，*Does macroprudential policy leak? Evidence from shadow bank lending in EU countries*，*Economic Modelling* 132: 106657，DOI [10.1016/j.econmod.2024.106657](https://doi.org/10.1016/j.econmod.2024.106657)。**[摘要]**
3. **Sun, S., Qian, G. & Yu, J. (2024)**，*PBJ* 88: 102565，DOI [10.1016/j.pacfin.2024.102565](https://doi.org/10.1016/j.pacfin.2024.102565)（见批 1 G-04 线索 1）。**[摘要]**

---

## G-15 · 相邻（前提被文献自己确认；「强度缺席」仍成立，但射程很窄）

**候选原文**：宏观审慎与货币政策的交互研究几乎都用 ±1，强度维度缺席。
**锚点**：《Interactions between macro-prudential framework》(2019)。

### 池内回扫（25 篇）

- `#16` Kaur, Nathani & Chopra (2019, *DECISION* 46, DOI 10.1007/s40622-019-00203-y)：题名就是「宏观审慎框架与宏观指标的交互」；**摘要不可得，题名级**，无法判断其指数口径与本条前提。
- `#22`（2015, 罗马尼亚 monetary-macroprudential stance）与 `#18`（2025, 罗马尼亚前瞻规则）是「货币 + 宏观审慎同框」的模型派，但都不是交互效应的跨国实证。
- 其余池内篇目无货币政策交互项。
- 结论：池内**无法证实也无法否证**候选前提——这正是「题名级证据」的漏洞，须靠池外。

### 三档结论：**相邻**

池外证据**正面确认**了候选的前提，而且是文献自己写出来的：

1. **IBRN 跨国项目（Bussière, Hills 等，2019/2020）**：交互研究的标准做法是「proxy the stance with **cumulated macroprud actions over 2 years** before the monetary policy surprise」——即把 ±1 累加当立场，再与货币冲击交互，并控制银行规模/Tier1 等异质性。
2. **MP–MAP interaction 工作论文（econstor 10419/232034, 2021）**：明确写「the index of macroprudential policy (MAP) **intensity** based on the number of measures … **adds (subtracts) 1** if a new measure … tightens (loosens)」——**把「intensity」这个词用在了一个计数指标上**。这是 G-09（术语混用）之外的又一硬证据：不是「强度缺席」，而是「强度被重新定义为计数」。
3. **Hodula & Tiza Mimun (2025)**：欧元区投资基金的「monetary–macroprudential interplay」，用「macroprudential tightening」的国别数据集 + 状态依赖局部投影；口径仍是收紧事件而非幅度。

### 最近邻逐项对比

| 维度 | 最近邻 A：IBRN（Bussière et al., 2019/2020） | 最近邻 B：MP–MAP interaction WP (2021, econstor) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 货币冲击 × 宏观审慎立场 → 跨国银行信贷 | 货币政策与宏观审慎的相互反应（MAP 对 GDP/信贷的残差化） | 交互项的**测量口径**：±1 vs 强度 | A/B 都把交互做透了，只是口径是计数 |
| 测量口径 | 2 年累计 ±1 动作 | 「number of measures」±1 累加的 MAP intensity | scope/阈值/约束力加权的强度 | 强度维度确实缺席——**候选前提成立** |
| 数据情境 | 多国银行级 | 单国/多国时间序列 | 未指定 | — |
| 结论 | 交互效应存在且随银行特征变化 | MAP 对货币条件有系统性反应 | — | A/B 证明「换个口径重跑」有边际价值，但增量有限 |

**差异声明**：可站住的差异 = 把交互项的处理变量换成**幅度加权强度**，检验「同样的 100bp 收紧，强度不同 → 交互效应是否非线性」。不可站住的版本 = 「交互研究几乎都用 ±1」这句话本身**不是 gap，而是对现状的正确描述**——用它当 gap 会被反问「所以呢」。本条实质是 G-01/G-02 的一个应用场景，**建议并入 G-01 的收窄版**，不单独计数。

### 检索覆盖说明

- 库/入口：OpenAlex（`macroprudential monetary policy interaction`，395 条；`macroprudential bank heterogeneity`，163 条）、网页检索（NY Fed/IBRN、econstor、CNB、SUERF、BIS）。
- 关键词：`macroprudential monetary policy interaction`、`MAP intensity index interaction`、`monetary macroprudential interplay investment funds`。
- 时间范围：不限（命中 2019–2026）。
- 未覆盖：WoS / Scopus；**未命中**「强度加权 × 货币交互」的实证 → 若人审把命题收窄为这一句，可上调为「候选真空白（待人工抽查）」，但须补一次专门检索（含 CNB/BdF/BoE 工作论文库）。

### 供人工复查的线索

1. **Bussière, M., Hills, R. 等（IBRN, 2019）**，*Overview of IBRN initiative: Interactions between macroprudential and monetary policies*，[NY Fed PDF](https://www.newyorkfed.org/medialibrary/media/research/ibrn/IBRN_Bussiere_IMF_2019-1.pdf)：原话见上。**[全文片段]**
2. **MP–MAP interaction（2021）**，econstor 工作论文 10419/232034，[PDF](https://www.econstor.eu/bitstream/10419/232034/1/MP-and-MAP-interaction-25March2021.pdf)：图表注原文见上（作者/机构待核）。**[全文片段]**
3. **Hodula, M. & Tiza Mimun, A. (2025)**，*Investment funds and the monetary-macroprudential policy interplay*，CNB/SUERF Policy Brief 1363，[PDF](https://www.suerf.org/wp-content/uploads/2026/02/SUERF-Policy-Brief-1363_HodulaMimun.pdf)。**[摘要]**

---

## G-16 · 相邻（「未被检验」按字面判死；只剩「强度口径」这一层）

**候选原文**：强度与银行异质性（规模、资本）的交互未被检验。
**锚点**：《Anatomy of Transmission》(2020)。

### 池内回扫（25 篇）→ 池内已有反例

- `#21` Apergis, Aysan & Bakkar (2022)：摘要明写效应「may vary depending on … **bank' size, TBTF, leverage, liquidity and concentration**」。这就是「宏观审慎 × 银行异质性」的交互检验，只是指数为 GMPI 计数型。
- `#25` Acharya et al. (2020)：贷款级数据，按受约束/未受约束贷款拆分——异质性在**借款人**侧，不在银行规模/资本侧。
- `#17`/`#23` Chari et al.：跨国组合流，无银行层。
- 结论：**池内已有交互设计**，候选的「未被检验」在池内即被否掉一半。

### 三档结论：**相邻**

池外更硬：**Altunbas, Binici & Gambacorta (2018, *JIMF*)** 用 61 个 AE/EME 的银行面板，直接把宏观审慎指数与银行特征相乘（`MP_index × SIZE`、资本、批发性融资），结论是「small, weakly capitalised … react more strongly」。也就是说，「规模、资本 × 宏观审慎」的交互**已经是标准做法**；唯一没做的是把 ±1 指数换成强度指数。

### 最近邻逐项对比

| 维度 | 最近邻 A：Altunbas, Binici & Gambacorta (2018, *JIMF*) | 最近邻 B：Apergis et al. (2022)【池内 #21】 | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 宏观审慎 → 银行风险（EDF/Z-score），按银行特征分组 | 借款人/贷款人工具 → 银行系统性风险，按银行特征分组 | 强度 → 银行异质性反应 | A/B 的交互设计已完备，处理变量是计数指数 |
| 测量口径 | 聚合宏观审慎指数（Cerutti et al. 型，±1 累加）× SIZE / 资本 / 批发性融资 | GMPI 总量指数拆分 × size/TBTF/leverage/liquidity/concentration | 幅度加权强度 × size/capital | 只有「处理变量的度量精度」这一层差异 |
| 方法 | 动态面板 / 交互项 | 面板 + 交互项 | 交互项 + 强度 | 方法无差异 |
| 数据情境 | 61 国银行面板 | 多国银行 | 未指定 | — |

**差异声明**：可站住的差异 = 「**同一幅度、不同银行反应是否不同**」——即强度 × 异质性的**斜率异质性**，而不是「有无动作 × 异质性」。不可站住的版本 = 「交互未被检验」：A、B 都做了，且 B 就在池内。另需注意：**Forletta (2025, 博士论文)** 用 AnaCredit 贷款级数据 + CCB 的「heterogeneous treatment intensities」（按银行缓冲要求变动幅度），已经把「强度 × 银行异质性」做了一半（非同行评议，证据等级低）。本条若保留，只能作为 G-01 收窄版的一个**机制检验**，不宜独立成条。

### 检索覆盖说明

- 库/入口：OpenAlex（`macroprudential bank heterogeneity`，163 条）、网页检索（Bangor 机构库、BIS 会议稿、TCMB、SSRN）。
- 关键词：`macroprudential intensity bank size capital interaction`、`bank heterogeneity macroprudential transmission`、`heterogeneous treatment intensity countercyclical capital buffer`。
- 时间范围：不限（命中 2017–2025）。
- 未覆盖：WoS / Scopus；Forletta (2025) 只读到博士论文 PDF 片段；Altunbas et al. 只读摘要与 BIS 演示稿表格。

### 供人工复查的线索

1. **Altunbas, Y., Binici, M. & Gambacorta, L. (2018)**，*Macroprudential policy and bank risk*，*Journal of International Money and Finance*，DOI [10.1016/j.jimonfin.2017.11.012](https://doi.org/10.1016/j.jimonfin.2017.11.012)；摘要原话：*"banks that are small, weakly capitalised and with a higher share of wholesale funding react more strongly"*。**[摘要]**
2. **Apergis, N., Aysan, A. F. & Bakkar, Y. (2022)**，*Borrower- and lender-based macroprudential policies: What works best against bank systemic risk?*，DOI [10.1016/j.intfin.2022.101648](https://doi.org/10.1016/j.intfin.2022.101648)。**← 池内 #21**
3. **Forletta (2025)**，博士论文（Bangor University），用 AnaCredit + CCB 的「heterogeneous treatment intensities」估计银行贷款反应，[PDF](https://research.bangor.ac.uk/files/84650607/2025ForlettaPhD.pdf)。**[全文片段，非同行评议]**

---

## G-17 · 相邻（偏差被承认，但从未被量化）

**候选原文**：数据可得性偏差：只有能拿到文件的国家被编码，覆盖与国家选择相关。
**锚点**：《India》(2026)、《CESEE》(2020)。

### 池内回扫（25 篇）→ 池内两处自陈

- `#02` Coulier & De Schryder (2024)：作者自述边界「**只覆盖有数据的国家**」（`35-paper-notes.md` 逐字记录）。这是「可得性决定样本」的池内直接证据。
- `#03`/`#12` 印度 2026：数据来自 RBI 通告 + IMF 年度调查——**单国建库，天然无跨国选择问题**，但也就无法检验跨国偏差。
- `#01` CESEE：11 国，均为 EU 成员 → 覆盖本身就是「能拿到 EU 通知文件」的函数。
- 结论：池内**承认了这个偏差的存在**（至少两处），但没有一篇把它当成待检验对象。

### 三档结论：**相邻**

池外的情况是「承认得很充分、检验得很不足」：

1. **iMaPP（Alam et al. 2019/2020）** 自己在附录写：「Data availability differs across time and countries, reflecting both countries not having taken measures, and measures **not being captured by existing databases**」；正文另写「This is due in part to a reliance on **incomplete datasets in terms of the coverage of countries and measures**」。→ 数据库建造者承认覆盖不全，但把它当 caveat 而非可检验偏差。
2. **Cerutti et al. (2017, *IJCB*)**：64 国、以 IMF 调查为骨架——同样以「respondent 愿意填」为纳入条件。
3. **CESifo WP 9342 (2021)**：明说「a harmonization of iMaPP and MaPPED is **beyond the scope** of our analysis, we take such differences as given」→ 两库覆盖差异被明确回避。

### 最近邻逐项对比

| 维度 | 最近邻 A：Alam et al. (2019/2020, iMaPP) | 最近邻 B：CESifo WP 9342 (2021) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 建 134 国 × 1990–2016 的动作库并估效应 | 用 MaPPED/iMaPP 做跨国效应估计 | 覆盖选择是否**与结果相关**、偏差多大 | A/B 都把覆盖不全写成 caveat；本 gap 要把它写成**识别问题** |
| 测量口径 | ±1（LTV 例外，带数值） | ±1 / 调整指标 | 覆盖指标（是否有文件、文件语言、通知库成员） | A/B 没有构造「可得性」变量 |
| 方法 | 面板回归 | 面板 + 稳健性 | 选择模型 / 覆盖—结果相关性 / 界限分析（bounds） | **没有任何一篇做这一步** |
| 数据情境 | 134 国 | EU | 未指定 | — |

**差异声明**：可站住的差异 = 把「可得性」变成可观测变量（是否有官方英文通告、是否 ESRB/IMF 通知库成员、文件语言），检验它与 ①被编码动作数、②估计效应量 的相关，并给出偏差方向与量级（或用 bounds 给区间）。不可站住的版本 = 只重复「覆盖不全」——iMaPP 与 CESifo 都写过了。**这条是本批少数「前提被承认、检验确实缺」的条目**，建议保留但要明确写成「偏差的量化」，而非「偏差的存在」。

### 检索覆盖说明

- 库/入口：OpenAlex、网页检索（AEA 会议论文库、IMF eLibrary、econstor、ScienceDirect）。
- 关键词：`macroprudential database coverage bias`、`iMaPP data availability countries`、`MaPPED iMaPP harmonization`、`selection bias policy database coverage`。
- 时间范围：不限。
- 未覆盖：WoS / Scopus；**未检索**计量方法学中的「数据库覆盖选择偏差」文献（如跨国数据库的 coverage bias 研究），这是漏检风险点。

### 供人工复查的线索

1. **Alam, Z., Alter, A., Eiseman, J., Gelos, G., Kang, H., Narita, M., Nier, E. & Wang, N. (2019/2020)**，*Digging Deeper—Evidence on the Effects of Macroprudential Policies from a New Database*，[AEA 2020 会议稿](https://www.aeaweb.org/conference/2020/preliminary/paper/KHA5yQnG)：附录原文见上。**← 池内 #08**
2. **Cerutti, E., Correa, R., Fiorentino, E. & Segalla, S. (2017)**，*Changes in prudential policy instruments—A new cross-country database*，*IJCB* 13(S1)。**[全文片段]**
3. **CESifo Working Paper 9342 (2021)**，[PDF](https://www.econstor.eu/bitstream/10419/245523/1/cesifo1_wp9342.pdf)：原话见上。**[全文片段]**

---

## G-18 · 相邻（且**前提本身可能是假矛盾**，需人审先判断）

**候选原文**：CESEE 与 EU 对借款人工具效应的量级不一致，原因不明。
**锚点**：《CESEE》(2020)、《Assessing…EU》(2024)。

### 池内回扫（25 篇）→ 两篇估的不是同一个参数

- `#01` CESEE：11 国、1997–2018、季度；比较**借款人工具 vs 其他工具**（资本/流动性）在同一国家组内的效应强弱 → 结论「borrower-based 更大更稳健」。
- `#02` EU：28 国、2003–2019；比较**强度指数 vs ±1 指数**在同一批借款人工具事件上的系数 → 结论「强度口径约为 ±1 的两倍」。
- **两者没有估计同一个量**：一个是「工具类别之间的相对效应」，一个是「同一工具在不同度量下的系数放大倍数」。把它们并列说「量级不一致」在计量上不成立——这是**池内就能看出的假矛盾**。[全文片段/精读]
- `#04` 元分析：效应在**新兴市场**与**微观数据**中更强 → 提供了现成的调和因素。

### 三档结论：**相邻**

判相邻的理由：即便「不一致」是真问题，解释因素也已摆在桌上（样本构成、工具组合、结果变量、识别策略、度量口径），缺的只是把它们**同时**放进一个设计里做分解。这与 G-02/G-06 是同一命题的不同切面。

### 最近邻逐项对比

| 维度 | 最近邻 A：Araujo et al. (2020)【池内 #04】 | 最近邻 B：Vashold (WU Vienna WP) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 58 篇 / 6,627 个估计的均值与异质性来源 | CESEE 的动态响应与**国别异质性**（汇率制度等结构特征） | CESEE 与 EU 的量级差从哪来 | A 给出「EM vs AE、微观 vs 宏观」的分层；B 给出 CESEE 内部的结构异质性 |
| 测量口径 | 编码各研究的度量与设定 | 强度调整指数（与 `#01` 同源） | 度量口径 + 样本 + 结果变量 | A/B 都在解释异质性，但没有「同一数据上换样本/换口径」的对照 |
| 方法 | 元回归 | 局部投影 + 分组 | 分解（Oaxaca 型 / 重加权 / 同一事件的子样本） | 方法不同层 |
| 结论 | EM 与微观数据效应更强 | 响应因国别结构特征而异 | — | A/B 已给出**可能的**解释，但未针对「CESEE vs EU」这一对做检验 |

**差异声明**：可站住的差异 = 先证明「不一致」真实存在（同一工具、同一结果变量、可比的效应量单位），再做分解；不可站住的版本 = 直接把两篇的系数并列称「矛盾」——它们的目标参数不同（见上）。**本条的最大风险不是被文献占掉，而是前提不成立**；建议人审先做这一步判断，再决定是否并入 G-02/G-06。

### 检索覆盖说明

- 库/入口：OpenAlex、网页检索（OeNB、ScienceDirect、WU/Vashold 个人主页、IMF、CEPR/VoxEU）。
- 关键词：`borrower-based macroprudential credit growth CESEE`、`intensity index effect twice dummy`、`heterogeneous effects macroprudential CESEE`。
- 时间范围：不限。
- 未覆盖：WoS / Scopus；未做「把两篇系数换算到同一标度」的实际计算（需原文表格，PDF 不可抓）。

### 供人工复查的线索

1. **Eller, Martin, Schuberth & Vashold (2020)**，OeNB FEI Q2/20。**← 池内 #01**
2. **Coulier & De Schryder (2024)**，*JIMF* 142: 103022。**← 池内 #02**
3. **Vashold, L.**，*The heterogeneous effects of macroprudential policies in Central, Eastern, and Southeastern Europe*（WU Vienna 工作论文），[PDF](https://www.vashold.eu/files/wp_macropru-heterogeneity-cesee_V.pdf)：摘要原话「responses differ considerably across countries … structural characteristics such as the exchange rate regime」。**[摘要]**
4. **Biljanovska, N. 等 (2023)**，IMF 综述 / VoxEU 专栏：*"There is evidence of persistence, nonlinearities, diminishing marginal benefits, and leakages."* [VoxEU](https://cepr.org/voxeu/columns/macroprudential-policies-are-effective-limited-side-effects-open-questions-remain)。**[摘要]**

---

## G-19 · 伪空白（**字面判死**；收窄后可重开为「相邻」）

**候选原文**：强度的「时间衰减」（政策效力随实施时间递减）未被建模。
**锚点**：《Anatomy》(2020)、《Narrative》(2020)。

### 池内回扫（25 篇）→ 池内就在建模衰减

- `#02` Coulier & De Schryder (2024)：**局部投影，16 个季度**——逐季系数就是衰减路径本身（`35-paper-notes.md` 全文精读）。
- `#06` Fernández-Gallardo & Lloyd (2025/2026)：叙事法 + 分位回归/局部投影，同样给出逐期响应。
- `#01` CESEE：季度面板，动态响应隐含衰减。
- `#24` Rojas–Vegh–Vuletin (2020)：叙事法 VAR，脉冲响应即衰减。
- 结论：**「未被建模」在池内即被否掉**——只要用局部投影/VAR，衰减就是被估计的对象，而不是被忽略的假设。

### 三档结论：**伪空白**

判死依据三组，全部独立：

| # | 文献/出处 | 做了什么 | 与本 gap 的关系 | 证据等级 |
|---|---|---|---|---|
| 1 | `#02` Coulier & De Schryder (2024)；`#06`；`#24`（均池内） | 局部投影 / VAR / 分位局部投影，报告逐季度（逐月）响应 | 时间维度的效应路径被直接估计 | [全文片段] |
| 2 | **Biljanovska 等 (2023)**，IMF 综述（VoxEU 版） | 结论明写「There is evidence of **persistence**, nonlinearities, **diminishing marginal benefits**, and leakages」 | 「效力递减」已是综述级共识，不是空白 | [摘要] |
| 3 | **BoE SWP No. 1080 (2024)**，*The effects of macroprudential policy announcements on systemic risk* | 高频识别 + 局部投影，发现效应「persisting for several months」 | 衰减/持续时长被显式度量 | [摘要] |

**边界说明**：仍未被覆盖的是「**参数化衰减**」——估计半衰期、比较不同工具的衰减速度、把「动作年龄」写进强度定义（effective intensity = 幅度 × e^{−λ·age}），并检验 λ 是否随工具/国家变。若人审把候选收窄为这一句，可重开为**相邻**（本轮未命中该版本）。按现文本（「未被建模」），判伪空白。

### 检索覆盖说明

- 关键词：`macroprudential policy effects fade persistence`、`diminishing effects macroprudential`、`local projection macroprudential horizon`。
- 命中：Biljanovska et al. (2023)、BoE SWP 1080 (2024)、池内三篇 LP 研究。
- 未覆盖：WoS / Scopus；未专门检索「政策衰减率/半衰期」的计量文献（如 impulse response half-life 方法）。

### 供人工复查的线索

1. **Biljanovska, N., Gopinath, G., 等 (2023)**，IMF 工作论文 / VoxEU 专栏：[链接](https://cepr.org/voxeu/columns/macroprudential-policies-are-effective-limited-side-effects-open-questions-remain)。**[摘要]**
2. **BoE Staff Working Paper No. 1080 (2024)**，*The effects of macroprudential policy announcements on systemic risk*（UK 公告冲击 + 局部投影）。**[摘要]**
3. **Coulier & De Schryder (2024)**、**Fernández-Gallardo & Lloyd (2026)**、**Rojas–Vegh–Vuletin (2020)**：池内 `#02`、`#06`、`#24`。

---

## G-20 · 相邻（两种权重从未在同一批事件上互相验证，但「验证不可行」不成立）

**候选原文**：生命周期权重（印度）与 scope 权重（EU）无法互相验证。
**锚点**：《India》(2026)、《Assessing…EU》(2024)。

### 池内回扫（25 篇）

- `#03`/`#12` 印度：生命周期**固定**权重（引入 +1、水平 ±0.25、scope ±0.10、维持 +0.05）。
- `#02` EU：scope / 阈值 / 法律约束力三维合成。
- `#01` CESEE：三套加权规则并列（含生命周期式加权）。
- 结论：池内**三种权重哲学并存**，但没有一篇把它们放到同一批动作上比。候选的池内前提成立。

### 三档结论：**相邻**

「无法互相验证」这半句**不成立**：两种权重已经在**同一套欧洲数据源（MaPPED）**上分别落地过，验证在技术上完全可行，只是没人做。

- **生命周期权重在欧洲已有版本**：IMF WP/22/141 明写「we construct an intensity-adjusted macroprudential policy index which assigns different weights to the respective phases of the **life cycle** of a given policy instrument; see e.g., Vandenbussche et al. (2015), Richter et al. (2019), and **Meuleman and Vander Vennet (2020)**」——数据源是 MaPPED。
- **scope 权重也在欧洲**：`#02` Coulier & De Schryder (2024) 用 MaPPED + 各国法律文件。
- → 同一批 EU 借款人工具事件上，存在两套可比的加权结果；缺的是**收敛效度检验**（秩相关、排序一致率、分歧动作清单）。

### 最近邻逐项对比

| 维度 | 最近邻 A：IMF WP/22/141（生命周期权重 × MaPPED） | 最近邻 B：Hristov (IJCB, 即出) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 用生命周期加权指数估部门违约风险 | 比较 MaPPED 调整指标与 iMaPP 指标的脉冲响应 | 两套权重哲学能否互相验证 | A 只用了生命周期一套；B 比的是**两个数据库**，不是**两套权重** |
| 测量口径 | 生命周期阶段权重（引入/调整/退出） | MaPPED 调整指标 vs iMaPP 计数 | 生命周期权重 vs scope/阈值/约束力权重 | B 的差异是「库」不是「权重哲学」 |
| 方法 | 面板回归 | 贝叶斯 VAR + 替代指标稳健性 | 收敛效度（相关/排序/分歧案例） | 没有任何一篇做「同一事件、两套权重」的对照 |
| 数据情境 | EU（MaPPED） | EU | 印度 vs EU（候选版本）/ EU 内部（可行版本） | 候选把跨国不可比当成了验证障碍，其实障碍不存在 |

**差异声明**：可站住的差异 = 在**同一批动作**上分别用两种权重打分，报告 ①动作级排序相关、②国家—季度指数序列相关、③分歧最大的 20 个动作及其原因、④两套权重下回归系数是否同号。不可站住的版本 = 「无法互相验证」——IMF WP/22/141 与 `#02` 已经把两套权重放在同一数据源上，验证是**没做**，不是**不能做**。本条实质是 G-13 的一个具体切口，建议合并。

### 检索覆盖说明

- 库/入口：OpenAlex、网页检索（IMF eLibrary、Wiley、ScienceDirect、BOK、RePEc）。
- 关键词：`life cycle weights macroprudential index`、`intensity-adjusted MPI MaPPED`、`Meuleman Vander Vennet weighting`、`cross-validation intensity index`。
- 时间范围：不限（命中 2020–2026）。
- 未覆盖：WoS / Scopus；IMF WP/22/141 只读到正文片段（作者与完整标题待核）；Meuleman & Vander Vennet (2020) 原文未取。

### 供人工复查的线索

1. **IMF Working Paper WP/22/141**（*Macroprudential Regulation and Sector-Specific Default Risk*，作者待核），[IMF eLibrary PDF](https://www.elibrary.imf.org/downloadpdf/view/journals/001/2022/141/001.2022.issue-141-en.pdf)：原文见上。**[全文片段]**
2. **Meuleman, E. & Vander Vennet, R. (2020)**，生命周期/严格度/scope 加权方案（被印度 `#03` 与 IMF WP/22/141 同时引用）。**[转引]**
3. **Hristov（IJCB 即出；名待核）**，[IJCB PDF](https://www.ijcb.org/journal/hristov_forth.pdf)：用替代指标（剔除风险权重等）重估 VAR。**[全文片段]**

---

# 本批小结

## 计数

| 判定 | 条目 | 数量 |
|---|---|---|
| **伪空白** | G-19 | **1** |
| **相邻** | G-11、G-12、G-13、G-14、G-15、G-16、G-17、G-18、G-20 | **9** |
| **候选真空白（主判定）** | （无） | **0** |
| 收窄后可重开为「候选真空白（待人工抽查）」 | G-15（强度 × 货币交互）、G-17（可得性偏差的量化）、G-19（参数化衰减） | （3） |

与批 1（1 伪 / 9 邻）形态一致，但**成因不同**：批 1 的问题是「措辞写过头」，本批的问题更多是**锚点写错 + 命题层次混乱**（把「池内观察」写成「文献空白」，把「没做」写成「不能做」，把「两个不同参数」写成「矛盾」）。

## 需要人工重点复核的条目（按优先级）

1. **G-17｜本批最像真空白的一条，但需要方法学补检**。iMaPP 与 CESifo 都承认覆盖不全（原文已摘），但**没有一篇把「可得性」当变量去检验偏差方向与量级**。这是本批唯一「前提被承认、检验确实缺」的条目。**复核动作**：①核 iMaPP 附录 Table 1–2 的国别覆盖；②补检索计量方法学中的 coverage/selection bias 文献；③确认是否能拿到「是否有英文通告 / 是否 ESRB 通知库成员」这类可得性代理变量。

2. **G-19｜已按字面判死，但死因是「锚点选错」**。`#02`/`#06`/`#24` 都用局部投影/VAR，衰减本来就在被估计；Biljanovska et al. (2023) 更把「diminishing marginal benefits」写成综述结论。**复核动作**：读 `#02` 的 IRF 图，确认 16 季度路径是否单调衰减；若单调，本条彻底死。可保留的只有「半衰期参数化 + 动作年龄进强度定义」这一句。

3. **G-18｜前提可能是假矛盾，先判断再核**。CESEE 比的是「工具类别之间」，EU 比的是「同一工具的两种度量」——目标参数不同，量级不可直接并列。**复核动作**：把两篇的系数单位换算到同一标度（需原文表格），若换算后仍差一个量级，本条才成立；否则应改写为「同一工具在不同样本/度量下的效应分解」，并入 G-02。

4. **G-11｜「只有印度、罗马尼亚」是事实错误**。Funke et al. (2018) 有中国 70 城的强度指标，Fendoğlu (2017, *JBF*) 有 18 个 EME 的 stance 指数，哥伦比亚有 MPP index。**复核动作**：确认 Fendoğlu 的指数是否含幅度（决定它是「相邻」还是「直接反例」）；若含幅度，G-11 应并入 G-01 的收窄版。

5. **G-14｜与 G-04 共用一句口径判断**。Claessens et al. (2021, BIS WP 927) 已测 NBFI 渠道，Hodula & Ngo (2024) 已测影子银行泄露，Sun et al. (2024) 已测影子银行**监管强度**。**复核动作**：读 Hodula & Ngo 的宏观审慎变量构造（是否加权）；若已加权，本条判伪空白。

6. **G-12 / G-13 / G-20 / G-15 / G-16｜建议合并后只留 1–2 条**。这五条都是「测量口径的某个细节没被对照」，单独计数会虚增贡献（详见下表）。

## 建议合并的条目

| 合并组 | 成员 | 合并后的命题 | 备注 |
|---|---|---|---|
| A | **G-11 + G-15 + G-16** → 并入 **G-01 收窄版** | 「全工具、跨国、可与 iMaPP 对齐的强度变量」及其三个应用场景（EM、货币交互、银行异质性） | 三条的应用场景都已被 ±1 文献占满，只有「换口径」这一层差异 |
| B | **G-13 + G-20** | 权重方案（生命周期 / scope / 等权）的对照与敏感性 | G-20 是 G-13 的一个具体切口；合并后作为稳健性章 |
| C | **G-18 + G-06** | 效应量级分歧的归因（测量 vs 样本 vs 识别） | G-18 的「矛盾」若不成立，直接降为 G-06 的一个案例 |
| D | **G-14 + G-04** | 非银/影子银行渠道 × 强度测量 | 共用「影子银行监管是否属宏观审慎」这一口径判断 |
| 独立保留 | **G-17** | 数据可得性偏差的量化 | 唯一「承认但未检验」的条目，且不依赖口径定义 |
| 降级 | **G-19** | 参数化衰减（半衰期） | 从 gap 降为方法细节；字面版本已死 |
| 降级 | **G-12** | 模型 stance 与强度指数的映射 | ESRB 已在同一框架并置，只剩「统计一致性检验」这一小口 |

## 对抽取与流程的三条观察

1. **锚点错配在本批出现四次**：G-13 的括号「EU 试了三种权重」实际指 `#01` CESEE；G-12 把 `#02` 的人工编码叫「文本强度」；G-19 的锚点《Anatomy》并不建模衰减；G-11 把「池内只有两国」写成「文献只有两国」。**建议抽取阶段强制一步「锚点回读」**：每条 gap 的锚点必须能在该篇摘要/正文里找到对应句，否则降级为题名级线索。
2. **「池内观察」与「文献空白」被系统性混用**：G-11、G-15、G-18 都是「池内看不到 → 判为空白」。25 篇的池只能支撑「池内没有」，不能支撑「文献没有」；这两句话的证据要求差一个量级。
3. **本批的池外命中率明显高于批 1**（每条约 1–3 篇直接最近邻），说明该领域不是「没人做」，而是「做了但口径不同」。这对课题是好消息也是坏消息：**位置要靠「口径替换 + 对齐」而不是「首次研究」**。

## 本批检索覆盖总表

| 库 / 入口 | 是否使用 | 限制 |
|---|---|---|
| OpenAlex API | 是（`title_and_abstract.search`、`title.search`、`display_name.search`，按被引/年份排序） | 无 key、共享日额度；`search`（全全文）噪声极大，已改用题名/摘要过滤 |
| 网页检索 | 是 | 聚合 BIS、IMF eLibrary、ESRB、OeNB、CNB、BdE、TCMB、NY Fed/IBRN、econstor、ScienceDirect、Wiley、Springer、SUERF、CEPR/VoxEU |
| PDF 全文 | **否** | 工具不支持 `application/pdf`；所有 PDF 内容均为检索片段，未通读 |
| WoS / Scopus / CNKI | **否** | 无检索权限；中文文献仅网页间接覆盖 |
| Semantic Scholar | 间接 | 仅通过检索结果中的引文列表使用，未直接调 API |
| 时间范围 | 不限 | 命中集中 2017–2026 |

**一句话结论**：G-11–G-20 里没有干净的「候选真空白」；G-19 按字面判死，G-17 是唯一「承认了偏差但从未量化」的可用位置，其余七条要么是把池内观察写成文献空白（G-11、G-15、G-18），要么是已被同一问题的 ±1 版本占满、只剩「换口径」（G-12、G-13、G-14、G-16、G-20）。**本批真正的落点仍是批 1 指出的两个收窄版（全工具跨国强度、参数级 LLM 抽取），本批没有新增落点，只新增了一个可做的方法学切口（G-17 的可得性偏差量化）。**


