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
