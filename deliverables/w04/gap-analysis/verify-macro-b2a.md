# 批 2a 核验（G-13~G-16）

> 角色：gap-verifier（**只核验不裁决**）。
> 输入：`20-gaps-draft.md`（G-13–G-16 原文）、`corpus/10-pool.md`（25 篇池）、`corpus/30-notes/`（25 篇摘要）、`35-paper-notes.md`（印度/EU 两篇全文精读）、`verify-macro-b1.md`（判定口径；本文件不重复 G-01–G-10）、`verify-macro-b2.md`（G-11、G-12）。
> 核验时间：2026-12-08。
> 判定口径（沿用批 1）：**伪空白** = 已有文献做过同一问题（给作者/年份/出处/发现，可复核）；**相邻** = 有近似工作但未完全覆盖（1–2 篇最近邻 + 研究问题/方法/数据/测量口径逐项对比 + 一句差异声明）；**候选真空白** = 未发现反证与近似工作（附检索覆盖说明，标「待人工抽查」）；**存疑** = 证据不足，升级人工。
> 证据分级：`[摘要]` / `[全文片段]` / `[题名级]` / `[转引]`。
> 工具限制（与批 1 相同）：OpenAlex 无 key（共享日额度，`fulltext.search` 噪声大）、PDF 不可直接抓取（只能读检索引擎返回的片段）、无 WoS/Scopus/CNKI 权限。

## 本批方法说明

1. 每条先做**池内回扫**（23 篇独立文献；`#03`=`#12`、`#17`=`#23` 为重复），再查池外。
2. **吸取批 1 教训**：不按题名判定。本轮专门读了摘要与在线附录/稳健性附录的片段（G-13 的关键证据就在两篇池内文献的附录里）。
3. 「反例常藏在摘要」在本批再次应验：G-15 的两篇反例——Meuleman & Vander Vennet (2022, *IJCB*)、De Luigi, Eller & Stelzer (2025, OeNB)——**题名里都没有「intensity」**，强度只写在方法节；只看题名会漏掉。

---

## G-13 · 相邻（「少有人做」只能按字面勉强成立；候选的括号注**归因错误**）

**候选原文**：强度指数的权重敏感性少有人系统做（EU 试了三种权重）。
**锚点**：《Assessing…EU》(2024)、《CESEE》(2020)。

### 池内回扫（25 篇）→ 已有三篇做过替代权重，但都只是稳健性附录

- `#01` **Eller et al. (2020) 在线附录**：明写 *"We exemplified the codification of the measures feeding into the MPPI by differentiating between **three basic weighting approaches** (see section 1 of the paper)"*，并给出每类工具的权重表；正文另有「建议类权重 < 法律约束类权重」的第二套加权规则。**[全文片段]** → 「三种权重」在池内，但属于 **CESEE 篇（`#01`）**，不是 EU 篇。
- `#17`/`#23` **Chari et al. (2022, NBER w29670)**：在等权 Broad Intensity Index 之外另造 CCyB+LTV 的第一主成分，并给出理由：*"This measure has the advantage of **'letting the data speak'** to extract the macroprudential stance **without forcing a weight** on the different subcomponents."* **[全文片段]** → 这是对「等权是任意选择」的正面回应，属于**权重选择**的方法论证，不是敏感性网格。
- `#06` **Fernández-Gallardo, Lloyd & Manuel (2025, BDE WP 2519／2026 JAE)**：附设 *"Alternative Macroprudential Policy Index"* 稳健性：*"our baseline measure weights different policy actions depending on their type … this alternative weighting scheme is **very similar but not exactly equal to assigning equal weight** to all policy actions"*。**[全文片段]** → 池内第三篇做过替代权重。
- `#02` **Coulier & De Schryder (2024)**：`35-paper-notes.md` 记录的是 timing/scope/阈值/法律可执行性**四个维度**，未记录「三种权重」；其 NBB 2022 会议稿有一句更关键的：*"**Results not robust to alternative (qualitative) index** of macroprudential policy!"* **[全文片段]**（会议稿，非同行评议）。
- `#03`/`#12` 印度 2026：权重是研究者按理论预设的固定值（`35-paper-notes.md`），**未做**权重敏感性；作者自己承认类别间不可比。

**归因订正（重要）**：候选括号里的「EU 试了三种权重」在本轮可核范围内**找不到依据**——「three basic weighting approaches」是 `#01` Eller et al.（CESEE，11 国）的附录；EU 2024（`#02`）测的是**指数形式**（强度 vs 定性）的稳健性，不是「三种权重」。抽取时把 `#01` 的附录记到了 `#02` 头上。**这一句若原样进正文，会被审稿人直接指出出处错误。**

### 三档结论：**相邻**

「权重敏感性」这件事**有人做，但都是「换一套权重当稳健性」**：池内至少 3 篇（`#01` 三套加权规则、`#17` 等权 vs 主成分、`#06` 基线 vs 等权替代），池外还有把「删掉某个分量」当敏感性检验的（UCP 2024 硕士论文：*"I run the same models, but excluding the capital conservation buffer from the macroprudential intensity index"*）。**[全文片段]**

因此：
- 「**少有人做**」作为频率判断**勉强成立**（没有一篇把权重当研究对象）；
- 「**权重敏感性**」作为知识真空**不成立**（至少 5 处做过 1–3 套替代权重，且已有人明确报告「对替代指数不稳健」）。

真正剩下的位置不是「做敏感性」，而是「**把权重方案当作处理变量，报告结论翻转的边界**」——但这与批 1 已判的 **G-02/G-07** 差异声明几乎重合（G-02 的差异声明就是「把赋权方案本身当处理变量」）。**若单列，同一贡献会被数两次。**

### 最近邻逐项对比

| 维度 | 最近邻 A：Eller et al. (2020)【池内 #01】 | 最近邻 B：Fernández-Gallardo, Lloyd & Manuel (2025/2026)【池内 #06】 | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 强度调整指数（三套加权规则）→ 信贷/房价 | 宏观审慎动作 → GDP 增长分布尾部；附替代权重指数 | 「权重选择是否改变结论」本身 | A/B 的权重是**手段**，只在附录里换一次；本 gap 要权重当**处理变量** |
| 测量口径 | 三套基本加权 + 建议类折价；11 个 CESEE 国家 | MaPPED 生命周期权重（Meuleman–Vander Vennet 式）+ 等权替代 | 同一事件集上的权重网格（等权/生命周期/PC1/scope-阈值/法律约束力/drop-one-component） | A/B 各只测 2–3 套，且不报告「几套权重下结论翻转」 |
| 方法 | 面板回归 + 稳健性 | 叙事筛选 + 分位回归 + 稳健性附录 | 固定结果变量与识别策略，只换权重，报告系数区间与显著性翻转率 | A/B 的稳健性服务于主结果；本 gap 的主结果就是稳健性 |
| 数据情境 | 11 国、1997–2018 | 12 个发达经济体（MaPPED，约 480 个动作） | 未指定（可复用 EU/MaPPED 事件集） | — |
| 核心发现 | borrower-based 措施效应更大更稳健 | 中心近零、尾部显著 | —（测量方法命题） | — |

**差异声明**：可站住的差异 = **把权重方案作为处理变量**：在同一批政策事件、同一结果变量、同一识别策略下，至少跑 5–8 套权重（等权、Meuleman–Vander Vennet 生命周期、PC1、scope/阈值型、含/不含法律约束力、drop-one-component），报告系数符号一致率、量级区间与显著性翻转率，并指出「哪些结论对权重不敏感」。不可站住的版本 =「少有人做权重敏感性」——池内三篇 + 池外至少两处已经做过替代权重，且 Coulier & De Schryder 已明说「对替代指数不稳健」；也不可写「EU 试了三种权重」（归因错误）。

### 边界说明与合并

- 本条与 **G-02**（四条测法对照）、**G-07**（跨工具可比性）语义重叠；批 1 已建议「G-07 + G-13」合并、并把 G-20 的赋权问题吸收进 G-02。**合并后本条不应再单独计数。**
- 若保留独立版本，必须把落点从「做敏感性」改成「**权重不确定性下的结论稳健性边界**」，否则等于把三篇论文的稳健性附录重做一遍。

### 检索覆盖说明

- 库/入口：OpenAlex（`search`、`title.search`、`fulltext.search`）、网页检索（BDE、OeNB、NBER、Ugent biblio、ScienceDirect、NBB、SUERF、LSE/CFM）。
- 关键词：`macroprudential policy index weighting`、`alternative macroprudential policy index`、`composite indicator weighting sensitivity`、`macroprudential intensity index robustness equal weights`、`principal component macroprudential stance`。
- 命中：Eller et al. (2020) 附录、Chari et al. (2022)、Fernández-Gallardo et al. (2025)、Coulier & De Schryder (2022 NBB 稿)、Li (2026, *JFS*)。
- **负结果（用于说明覆盖）**：检索到唯一一篇标题就落在「加权规则」上的 2026 *JFS* 论文（Li, J., *Comparability before portability*），读摘要后确认它加权的是**跨经济体证据（foreign observations）**、不是指数内部的工具权重 → **不同对象，不能算命中**。**[摘要]**
- 未覆盖：WoS / Scopus / CNKI；PDF 全文不可抓取（附录只读到片段）。

### 供人工复查的线索

1. **Eller, M., Martin, R., Schuberth, H. & Vashold, L. (2020)**，OeNB *Focus on European Economic Integration* Q2/20，在线附录第 1 节「three basic weighting approaches」。**← 池内 #01** [在线附录 PDF](https://www.oenb.at/dam/jcr:a928c04a-661c-4965-ba31-efa8ec8acf0d/eller_online_supplement_feei_2_20.pdf)
2. **Chari, A., Dilts-Stedman, K. & Forbes, K. (2022)**，NBER WP 29670 / *JIE* 136: 103582，PC1 与「without forcing a weight」原话。**← 池内 #17/#23** [NBER PDF](https://www.nber.org/system/files/working_papers/w29670/w29670.pdf)
3. **Fernández-Gallardo, Á., Lloyd, S. & Manuel, E. (2025)**，*The Transmission of Macroprudential Policy in the Tails: Evidence from a Narrative Approach*，Banco de España WP 2519（DOI [10.53479/39444](https://doi.org/10.53479/39444)），附录「Alternative Macroprudential Policy Index」。**← 池内 #06** [PDF](https://www.bde.es/f/webbe/SES/Secciones/Publicaciones/PublicacionesSeriadas/DocumentosTrabajo/25/Files/dt2519e.pdf)
4. **Coulier, L. & De Schryder, S. (2022)**，NBB Colloquium 幻灯片，*Evaluating heterogeneous effects of housing-sector-specific macroprudential policy tools on Belgian house price growth*：「Results not robust to alternative (qualitative) index」。[PDF](https://www.nbb.be/doc/ts/enterprise/conferences/colloquium-2022/session3_3.6.pdf)（会议稿，非同行评议）
5. **Li, J. (2026)**，*Comparability before portability: Macroprudential policy and market-implied bank risk across economies*，*Journal of Financial Stability*，DOI [10.1016/j.jfs.2026.101623](https://doi.org/10.1016/j.jfs.2026.101623)。**加权对象是「跨经济体证据」，不是指数权重 → 负结果。** [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S1572308926001257)
6. **UCP (2024) 硕士论文**，*Macroprudential Policy Spillovers: Do Capital Buffers Influence Non-Bank Financial Intermediation in the Euro Area?*：删掉 CCB 分量的敏感性检验（作者待核）。[全文](https://repositorio.ucp.pt/server/api/core/bitstreams/81383036-9dd2-40bd-8dfc-614f6d3b5971/content)

---

## G-14 · 相邻（**字面版本「未被测量」应判伪空白**：非银渠道被反复测过，且有人用强度指数测过，结果是零）

**候选原文**：非银/影子银行渠道的强度效应未被测量。
**锚点**：《Borrower- and lender-based》(2022)（池内 `#21` Apergis et al.）。

### 池内回扫（25 篇）→ 池内就有两处直接测过非银渠道

- `#07` **Cizel, Frost, Houben & Wierts (2019, *JMCB* 51(5): 1209–1235)**：*"A key question is whether this prompts substitution toward nonbank credit. Using two different global data sets on macroprudential measures … we find evidence of such substitution. **Substitution toward nonbank credit appears to be stronger when policy measures are binding** and are implemented in economies with well-developed nonbank credit markets."* **[摘要]** → 非银渠道不但被测过，而且**已经做了「约束力」这个强度维度**（binding 与否）。
- `#04` **Araujo et al. (2020, IMF WP/20/67)**：Table 6 题为 *"Average Leakages and Spillover Effects from Tightening MPMs"*，正文说明 *"uneven application is when the activity migrates to institutions that are not covered by the macroprudential instrument"*。**[全文片段]** → 元分析已把 **non-bank (leakage)** 作为结果变量之一。
- `#21` **Apergis et al. (2022)**：只做银行系统性风险与银行异质性，**不涉非银**——候选锚点本身就落在银行侧。
- 其余 22 篇：无一篇以非银/影子银行为结果变量。
- 结论：候选的「事实前提」在池内**不成立**（至少 `#07`、`#04` 涉及非银渠道）。

### 池外最近邻：非银渠道是成熟题目，且已有人用强度指数做过

1. **Hodula, M. & Ngo, N. A. (2024)**，*Does macroprudential policy leak? Evidence from shadow bank lending in EU countries*，*Economic Modelling* 132: 106657。23 个 EU 国家、1999–2019、季度数据；*"macroprudential tightening consistently drives increased shadow bank lending"*，且在**低资本化银行部门**更明显。**[摘要]** → 非银渠道 + 同行评议 + 跨国，**已占**；但其宏观审慎变量是**措施/动作**（MaPPED 口径），不是强度指数。
2. **Bandeira, A. G. (2024)**，*Macroprudential policy spillovers: do capital buffers influence non-bank financial intermediation in the Euro area?*，Universidade Católica Portuguesa **硕士论文**（2024-05-10）。摘要：*"building a **new measure of macroprudential policy intensity**, which weights the capital requirements by the exposures they cover. I find that **macroprudential shocks are not associated with spillovers to non-bank lending**, and this result is robust for different specifications of the model."* **[摘要/全文片段]** → **这一条直接命中「强度 × 非银」**，且结果是**零**。仅因非同行评议，才不据此判伪空白。
3. **Houben, Cizel, Frost & Wierts (2019)**，*Waterbed effects of macroprudential policies: Evidence on cross-sector substitution*：*"non-bank credit growth is roughly 11–14% higher than the baseline in the two years following the activation of macroprudential instruments"*。**[全文片段]** → 与 `#07` 同族，给出量级。

### 三档结论：**相邻**

- 若按字面「**非银/影子银行渠道未被测量**」→ **伪空白**（`#07` 池内即反例；Hodula & Ngo 2024 是同行评议的直接反例）。
- 若按「**强度**效应未被测量」→ 仍有**一条缝**，但极窄：Bandeira (2024) 已用「资本要求按敞口加权」的强度指数测过，结论是**没有溢出**；同行评议文献里，尚未见到**把借款人工具强度（LTV/DSTI 幅度）+ 贷款人工具强度一起**用于非银渠道的跨国检验。
- **Bandeira 的零结果本身就是重要信息**：它提示「强度越高 → 泄漏越多」这个直觉可能不成立（至少对资本类工具）。候选若保留，必须解释这个零结果，否则会被一句话打掉。

### 最近邻逐项对比

| 维度 | 最近邻 A：Hodula & Ngo (2024, *Economic Modelling*) | 最近邻 B：Bandeira (2024, UCP 硕士论文) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 宏观审慎收紧 → 影子银行信贷是否增加（泄漏） | 资本缓冲强度 → 非银金融中介溢出 | **非银渠道的强度效应** | A 的 MP 变量是动作/收紧，不是强度；B 是强度但只覆盖**资本要求**（贷款人侧），且未发表 |
| 测量口径 | MaPPED 动作口径（+1/−1 型），工具化处理内生性 | 强度指数 = 资本要求 × 覆盖敞口（跨国可比标度） | 借款人工具（LTV/DSTI 幅度）+ 贷款人工具（CCyB/CCoB）的强度 | A 无幅度；B 无借款人工具幅度 |
| 方法 | IV 面板（工具：监管当局强度指数） | 面板，含删分量稳健性 | 连续强度 → 非银信贷/货基/保险的分渠道边际效应 | A 估计的是 activation 的平均效应；本 gap 要**强度斜率**（是否随强度递增） |
| 数据情境 | 23 个 EU 国、1999–2019 | 欧元区 | 未指定（可跨国） | — |
| 核心发现 | 收紧 → 影子银行信贷↑，低资本银行部门更明显 | **无显著溢出**（稳健） | —（测量/传导命题） | A、B 结论相反 → 本 gap 若做，必须能解释分歧 |

**差异声明**：可站住的差异 = ①**强度而非动作**：检验「非银信贷对 MP 强度的弹性」，而不是「activation 的平均效应」；②**工具覆盖**：把借款人工具的幅度（LTV/DSTI 上限变化、scope）与贷款人工具（CCyB/CCoB）放进同一强度标度，检验哪一类强度更容易泄漏；③**解释零结果**：正面处理 Bandeira (2024) 的 null（是否因为只用资本要求、或因为欧元区非银与银行互补而非替代）。不可站住的版本 =「非银渠道未被测量」——`#07` 与 Hodula & Ngo (2024) 已做过，且 Bandeira (2024) 已用强度指数做过。

### 边界说明

- 与 **G-07/G-13** 的关系：本条若写成「强度测量的一个应用场景」，会与 G-13 的权重问题缠在一起；建议定位为**传导渠道的异质性**，而不是又一个测量问题。
- 人审必须回答一句：**硕士论文算不算「文献覆盖」**。算 → 本条按字面判**伪空白**（但可保留「借款人工具 + 强度斜率 + 解释 null」的收窄版）；不算 → 本条为**相邻**，且是候选真空白的最接近者之一。

### 检索覆盖说明

- 库/入口：OpenAlex（`title.search`：`shadow bank lending macroprudential`、`waterbed effects macroprudential`；`search`：`macroprudential shadow banking intensity`）、网页检索（ScienceDirect、CNB、UCP 仓储、UVA-DARE、CEPR/VoxEU、IMF、BIS）。
- 关键词：`macroprudential policy shadow banking`、`non-bank financial intermediation macroprudential intensity`、`leakage waterbed effect macroprudential`、`shadow bank lending EU`。
- 命中：Cizel et al. (2019)、Hodula & Ngo (2024)、Bandeira (2024)、Houben et al. (2019)、Araujo et al. (2020) Table 6。
- **未命中**：同行评议期刊里「借款人工具强度 × 非银渠道」的跨国研究。
- 未覆盖：WoS / Scopus / CNKI；Bandeira 论文只读到摘要与片段；Hodula & Ngo 的 MP 变量口径未读数据附录（依摘要与 CNB WP 描述判断为动作口径）。

### 供人工复查的线索

1. **Cizel, J., Frost, J., Houben, A. & Wierts, P. (2019)**，*Effective macroprudential policy: Cross-sector substitution from price and quantity measures*，*JMCB* 51(5): 1209–1235，DOI [10.1111/jmcb.12630](https://doi.org/10.1111/jmcb.12630)。**← 池内 #07**（注：`10-pool.md` 只列了 3 位作者，实为 4 位）
2. **Hodula, M. & Ngo, N. A. (2024)**，*Does macroprudential policy leak? Evidence from shadow bank lending in EU countries*，*Economic Modelling* 132: 106657，DOI [10.1016/j.econmod.2024.106657](https://doi.org/10.1016/j.econmod.2024.106657)；工作论文版 CNB WP 5/2021。[CNB 页面](https://www.cnb.cz/en/economic-research/research-publications/cnb-working-paper-series/Does-Macroprudential-Policy-Leak-Evidence-from-Non-Bank-Credit-Intermediation-in-EU-Countries/)
3. **Bandeira, A. G. (2024)**，*Macroprudential policy spillovers: do capital buffers influence non-bank financial intermediation in the Euro area?*，硕士论文，Universidade Católica Portuguesa，[记录页](https://repositorio.ucp.pt/entities/publication/9ef18f2c-6237-4671-b497-9042f3177b2b)、[全文 PDF](https://repositorio.ucp.pt/server/api/core/bitstreams/81383036-9dd2-40bd-8dfc-614f6d3b5971/content)。
4. **Houben, A., Cizel, J., Frost, J. & Wierts, P. (2019)**，*Waterbed effects of macroprudential policies: Evidence on cross-sector substitution*，[UVA-DARE PDF](https://pure.uva.nl/ws/files/44853906/Waterbed_effects_of_macroprudential_policies..pdf)。**[全文片段]**
5. **Araujo et al. (2020) IMF WP/20/67**，Table 6 "Average Leakages and Spillover Effects from Tightening MPMs"。**← 池内 #04** [PDF](https://www.imf.org/-/media/Files/Publications/WP/2020/English/wpiea2020067-print-pdf.ashx)

---

## G-15 · 伪空白（字面判死；收窄版可重开为「相邻」）

**候选原文**：宏观审慎与货币政策的交互研究几乎都用 ±1，强度维度缺席。
**锚点**：《Interactions between macro-prudential framework》(2019)（池内 `#16` Kaur et al.）。

### 池内回扫（25 篇）→ 候选在池内「成立」，但**锚点不存在**

- `#16` **Kaur, Nathani & Chopra (2019, *DECISION* 46(1): 59–73)**：摘要原话 *"an attempt to examine the macro-prudential measures with **capital flows, exchange rate, stock prices and GDP** of Asian emerging economies"*。**[摘要]** → 它研究的是宏观审慎与**宏观经济指标**的互动，**不是货币政策**。候选把它当作「宏观审慎 × 货币政策交互」的锚点，**锚错了**。
- `#22` Donath, Veronica & Oprea (2015)：罗马尼亚「monetary macroprudential policy stance」的定性讨论，无交互估计。**[摘要]**
- `#10` Kawata, Kurachi, Nakamura & Teranishi (2013)：金融宏观计量模型模拟，比较工具效果，无「货币政策立场 × 强度」的交互。**[摘要]**
- `#15` Budnik et al. (2024)：模型隐含 stance，无交互项；`#17`/`#23` Chari et al.：跨国强度但无货币政策变量。
- 结论：**池内没有任何一篇估计过「MP 强度 × 货币政策」**——候选的池内前提成立，但支撑它的锚点是一篇不研究货币政策的论文。

### 池外：这不是空白，已有一篇同行评议期刊论文用**强度指数**做了交互

1. **Meuleman, E. & Vander Vennet, R. (2022)**，*Macroprudential Policy, Monetary Policy, and Euro Zone Bank Risk*，**International Journal of Central Banking 18(4): 259–323**。摘要：*"We investigate the impact of macroprudential policy on the risk and return profile of euro zone banks between 2008 and 2018, **conditioning on the stance of monetary policy**. Using local projections…"*；作者单位摘录另有一句：*"With respect to the policy mix, we show that **tight macroprudential and monetary policies reinforce each other**."* 其宏观审慎变量用的是 **MaPPED 生命周期强度加权指数**（与该文 2020 *JFS* 同一套，即印度 2026 与 Fernández-Gallardo et al. 复用的 Meuleman–Vander Vennet 赋权方案）。**[摘要]**（「2022 文中的指数仍是强度加权」这一点依同一作者同一数据推断，**待核**）
2. **De Luigi, C., Eller, M. & Stelzer, A. (2025)**，*Conditional dynamics of monetary policy shocks: the mitigating role of macroprudential policy in CESEE*，OeNB *Bulletin* Q1/25（2025-03）。11 个 CESEE EU 国、2000–2019、**ST-VAR**；原文：*"To assess macroprudential policy tightness, we rely on the **intensity-adjusted Macroprudential Policy Index (MPPI)** developed by Eller et al. (2020)"*，以该指数划分宏观审慎 regime，估计货币政策冲击的条件动态。**[摘要/全文片段]**
3. **Cardot-Martin, R. (2023)**，博士论文（HAL），*Monetary and macroprudential policies and their transmission to credit growth*：*"we use the weighting scheme created by Meuleman and Vander Vennet (2020)"* 构造 MAPP 强度，并用 Altavilla et al. (2019) 的货币政策意外做交互。**[全文片段]**（学位论文，非同行评议）
4. **Bussière et al. (2021)**，*The interaction between macroprudential policy and monetary policy: Overview*，*Review of International Economics* 29(1): 1–19（IBRN 项目）：主解释变量是 *"our IBRN and IMF iMaPP indices of applied macroprudential measures"* —— **这一支确实以 ±1/计数为主**，是候选「几乎都用 ±1」的经验依据。**[摘要]**

### 三档结论：**伪空白**（按字面）

- 「**强度维度缺席**」**已被否掉**：Meuleman & Vander Vennet (2022, *IJCB*) 用强度加权指数、条件于货币政策立场、并报告了两类政策「相互强化」；De Luigi, Eller & Stelzer (2025) 用同一个强度 MPPI 做 ST-VAR；Cardot-Martin (2023) 用同一套权重做交互。
- 「**几乎都用 ±1**」作为**频率判断**仍成立（Bussière et al. 2021 的 IBRN 主线、以及大量 iMaPP 跨国研究），但**频率不等于真空**：要主张的是「没人做」，而有人做了，且发在 *IJCB*。
- 因此本条的**知识真空命题（理论应用真空）不成立**；能留下的只是「**在欧元区/CESEE 之外、以线性交互项估计强度边际效应**」这一窄缝。

### 边界说明（留一条可重开的口子）

仍未被覆盖的可能是：**跨国（非欧元区、非 CESEE）面板**里，把**连续强度指数**与**货币政策立场**相乘，直接报告「强度斜率随政策立场的符号/显著性变化」；Meuleman & Vander Vennet 是欧元区 2008–2018、De Luigi 等是 CESEE 2000–2019 且用 regime-switching 而非交互项。若人审把候选改写为这一句，可重开为**相邻**——但必须同时解释：为什么在已有两篇「强度 × 货币政策」之后，多覆盖一批国家仍是贡献，而不只是换样本。

### 最近邻逐项对比

| 维度 | 最近邻 A：Meuleman & Vander Vennet (2022, *IJCB*) | 最近邻 B：De Luigi, Eller & Stelzer (2025, OeNB) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 欧元区银行的风险/收益：MP 强度在**给定货币政策立场**下的效应 | 货币政策冲击的传导是否被 MP 强度 regime 削弱 | MP×MPP 交互中的强度维度 | A 已含「强度 × 货币政策立场」；B 已含「强度 regime × 货币冲击」；本 gap 若只说「强度缺席」=重复 |
| 测量口径 | MaPPED 生命周期强度加权（Meuleman–Vander Vennet 方案） | Eller et al. (2020) 强度调整 MPPI（11 国） | 计划中的跨国强度变量 | 测量口径**同源**，这正是最危险之处 |
| 方法 | 局部投影 + 条件于货币政策立场 | ST-VAR（以强度指数划分 regime） | 线性交互项 + 跨国面板 | A/B 一个用条件化、一个用 regime；**线性交互项**仍是空白，但差异很窄 |
| 数据情境 | 欧元区银行、2008–2018 | 11 个 CESEE、2000–2019 | 未指定（拟跨国） | 覆盖差异不构成贡献 |
| 核心发现 | 紧缩 MP 提升稳定性；紧 MP + 紧货币相互强化 | MP 强度高时货币冲击的宏观金融反应被削弱 | — | 两篇的结论方向相反（强化 vs 抵消）→ 这是一个**真问题**，但不是本 gap 的说法 |

**差异声明**：可站住的差异 = **跨国 + 线性交互项的显式估计**：把强度指数 × 货币政策立场作为回归项，报告交互系数与「强度分位数上的边际效应」，并解释 A（相互强化）与 B（相互抵消）的方向冲突。不可站住的版本 =「交互研究几乎都用 ±1，强度维度缺席」——A、B、C 三篇已用强度指数做了交互/条件化，其中 A 是同行评议期刊。

### 检索覆盖说明

- 库/入口：OpenAlex（`search`、`title.search`）、网页检索（IJCB、Ghent biblio、OeNB、SUERF、EconPapers/RePEc、HAL、AEA、Federal Reserve FEDS）。
- 关键词：`monetary macroprudential policy interaction intensity`、`policy mix macroprudential monetary stance`、`smooth transition VAR macroprudential monetary`、`interaction macroprudential monetary policy bank risk`、`iMaPP monetary policy interaction`。
- 命中：Meuleman & Vander Vennet (2022)、De Luigi et al. (2025)、Cardot-Martin (2023)、Bussière et al. (2021)、SBE 2023（37 国 Taylor rule + MP index）。
- 未覆盖：WoS / Scopus / CNKI；Meuleman & Vander Vennet (2022) 未读全文（只用摘要与作者单位摘要），其 2022 版的指数是否仍为强度加权**待核**。

### 供人工复查的线索

1. **Meuleman, E. & Vander Vennet, R. (2022)**，*Macroprudential Policy, Monetary Policy, and Euro Zone Bank Risk*，*IJCB* 18(4): 259–323。[IJCB 摘要页](https://www.ijcb.org/journal/v18n4/macroprudential-policy-monetary-policy-and-euro-zone-bank-risk)；[PDF](https://www.ijcb.org/journal/ijcb22q4a7.pdf)。
2. **De Luigi, C., Eller, M. & Stelzer, A. (2025)**，*Conditional dynamics of monetary policy shocks: the mitigating role of macroprudential policy in CESEE*，OeNB *Bulletin* Q1/25。[OeNB 页面](https://www.oenb.at/en/Publications/Economics/bulletin/2025/q1-25/q1-25-2)；[SUERF Policy Brief 1291](https://www.suerf.org/wp-content/uploads/2025/10/SUERF-Policy-Brief-1291_De-Luigi-Eller-Stelzer.pdf)。
3. **Bussière, M., Cao, J., de Haan, J., Hills, R., Lloyd, S., Meunier, B., Pedrono, J., Reinhardt, D., Sinha, S., Sowerbutts, R. & Styrin, K. (2021)**，*The interaction between macroprudential policy and monetary policy: Overview*，*Review of International Economics* 29(1): 1–19。[EconPapers](https://econpapers.repec.org/article/blareviec/v_3a29_3ay_3a2021_3ai_3a1_3ap_3a1-19.htm)。
4. **Kaur, J., Nathani, N. & Chopra, R. (2019)**，*Interactions between macro-prudential framework and macroeconomic indicators*，*DECISION* 46(1): 59–73，DOI [10.1007/s40622-019-00203-y](https://doi.org/10.1007/s40622-019-00203-y)。**← 池内 #16；注意：摘要只提资本流动/汇率/股价/GDP，不提货币政策。**
5. **Cardot-Martin, R. (2023)**，博士论文，[HAL 全文](https://theses.hal.science/tel-04600802/file/these_A_CARDOTMARTIN_Raphael_2023.pdf)（学位论文）。

---

## G-16 · 相邻（很窄；「资本」半句有被判伪空白的风险）

**候选原文**：强度与银行异质性（规模、资本）的交互未被检验。
**锚点**：《Anatomy of Transmission》(2020)（池内 `#25` Acharya et al.）。

### 池内回扫（25 篇）→ 两半各自有人做，但没合并

- `#21` **Apergis, Aysan & Bakkar (2022)**：摘要明写 *"their efficacy in mitigating instability is quite heterogeneous and may vary depending on the set of tools implemented, as well as **bank' size, TBTF, leverage, liquidity and concentration**"*。**[摘要]** → **「银行异质性 × 宏观审慎」在池内已做**（规模在列），但其宏观审慎指数是 GMPI 的**计数型**，不是强度。
- `#25` **Acharya, Bergant, Crosignani, Eisert & McCann (2020)**：爱尔兰贷款级数据、LTI/LTV 上限 → 按借款人/贷款特征切分，**没有银行规模/资本维度**。候选的锚点**不支撑「银行异质性」这半句**。
- `#17`/`#23` Chari et al.、`#01` Eller et al.、`#02` Coulier & De Schryder：有强度，但都是国别/总量层面，无银行异质性。
- 结论：池内**强度**与**银行异质性**分别存在（`#17`/`#01`/`#02` vs `#21`），**没有一篇把两者放在一起**——候选的池内前提成立，但锚点错配。

### 池外：两个半句都已被做过，只有一个交叉点还空着

1. **Meuleman, E. & Vander Vennet, R. (2020)**，*Macroprudential policy and bank systemic risk*，*Journal of Financial Stability* 47: 100724。**强度加权指数**（MaPPED 生命周期权重，即印度 2026 复用的那套）× 欧元区银行 2000–2017 月度动态面板；摘要：*"we find evidence for a risk-shifting effect which is more pronounced for **retail-oriented banks**. The effects are **heterogeneous across banks** … these tools appear to be **most effective for distressed banks**."* **[摘要]** → **「强度 × 银行异质性（业务模式、困境/资本）」已被检验**，且是同行评议期刊。这是本条最硬的反例。
2. **Altunbas, Y., Binici, M. & Gambacorta, L. (2018)**，*Macroprudential policy and bank risk*，*Journal of International Money and Finance* 81: 112–136：61 个发达/新兴经济体的大银行面板；结论 *"Banks that are **small, low capitalised** and with a higher share of wholesale funding react more to changes in MP tools"*。**[摘要/全文片段]** → **「规模 × 资本」异质性已被检验**，但宏观审慎变量是工具哑变量/动作，不是强度。
3. `#21` Apergis et al. (2022)（见上）：异质性维度最全（规模、TBTF、杠杆、流动性、集中度），但计数型指数。

### 三档结论：**相邻**

- 「**银行异质性未被检验**」→ **伪空白**（Altunbas et al. 2018；池内 `#21` 也已做）。
- 「**强度**与规模/资本的交互未被检验」→ **接近被判死**：Meuleman & Vander Vennet (2020) 用强度加权指数并报告了按银行类型与困境程度（≈资本）的异质性。若其分组明确包含**规模**（本轮未读到分组表，**待核**），则字面版本应直接判**伪空白**。
- 仍可能站住的只剩一个很窄的交叉点：**跨国面板 + 借款人工具强度 + 规模/资本交互项**，且要能说明「为什么 Meuleman & Vander Vennet（欧元区、银行风险）与 Altunbas et al.（哑变量、61 国）都没回答它」。

### 最近邻逐项对比

| 维度 | 最近邻 A：Meuleman & Vander Vennet (2020, *JFS*) | 最近邻 B：Altunbas, Binici & Gambacorta (2018, *JIMF*) | 本 gap | 差异 |
|---|---|---|---|---|
| 研究问题 | 强度加权的宏观审慎 → 欧元区银行系统性风险；异质性按银行类型/困境 | 宏观审慎工具 → 银行风险；异质性按规模/资本/批发性融资 | **强度 × 规模/资本**的交互 | A 有强度 + 异质性（维度是业务模式/困境，未必是规模）；B 有规模/资本但无强度；本 gap 要两者的乘积 |
| 测量口径 | MaPPED 生命周期强度加权（连续） | 工具哑变量/动作计数 | 连续强度指数（可跨国对齐 iMaPP） | A 的强度与 B 的异质性各占一半 |
| 方法 | 月度动态面板 + 分量分解（MES 的个体风险 vs 系统性联动） | 银行面板 + 规模/资本分组与交互 | 交互项 + 分组稳健性，报告强度斜率随规模/资本的变化 | A 的异质性是**分组**，不是**强度斜率**；本 gap 要边际效应 |
| 数据情境 | 欧元区银行、2000–2017 | 61 国、2000s–2010s | 未指定（拟跨国） | — |
| 核心发现 | 零售型银行风险转移更明显；困境银行受益最大 | 小银行、低资本银行对 MP 反应更强 | —（测量/异质性命题） | 两篇结论一致（小/弱银行更敏感）→ 本 gap 若只重复这个，无贡献 |

**差异声明**：可站住的差异 = **把强度当连续处理变量、把规模/资本当调节变量**，估计「强度边际效应随规模/资本的变化率」（交互系数），而不是按规模分组各跑一遍；并检验该斜率在**跨国**样本里是否稳定（A 只有欧元区、B 只有哑变量）。不可站住的版本 =「强度与银行异质性的交互未被检验」——Meuleman & Vander Vennet (2020) 已用强度指数做银行异质性，Altunbas et al. (2018) 已做规模/资本异质性。

### 边界说明

- 本条与 **G-03/G-06**（效度与结论归因）不同层；但与 **G-13**（权重）有一个共享风险：如果强度指数的权重本身不稳，那么「强度 × 规模」的交互系数也会跟着不稳——**权重敏感性没做，异质性结论就不可信**。这是两条可以互相支撑、也可能互相拖累的地方。
- 人审必须先回答：Meuleman & Vander Vennet (2020) 的分组里**有没有按规模**？有 → 本条降为「换样本重做」；没有 → 本条可保留为「规模维度的强度斜率」。

### 检索覆盖说明

- 库/入口：OpenAlex（`search`、`title.search`）、网页检索（ScienceDirect、Ghent biblio、BIS、IJCB、Brunel/Bangor 会议稿、RePEc）。
- 关键词：`macroprudential policy bank risk heterogeneity size capital`、`macroprudential intensity bank-level interaction`、`macroprudential policy small banks low capitalised`。
- 命中：Meuleman & Vander Vennet (2020, 2022)、Altunbas et al. (2018)、Apergis et al. (2022)（池内）。
- 未命中：以**连续强度指数 × 规模/资本交互项**为主结果的跨国研究。
- 未覆盖：WoS / Scopus；Meuleman & Vander Vennet (2020) 未读全文，分组维度待核；Altunbas et al. (2018) 只读到摘要与会议稿片段。

### 供人工复查的线索

1. **Meuleman, E. & Vander Vennet, R. (2020)**，*Macroprudential policy and bank systemic risk*，*JFS* 47: 100724，DOI [10.1016/j.jfs.2020.100724](https://doi.org/10.1016/j.jfs.2020.100724)；[Ghent 记录（含完整摘要）](https://bibliotest.ugent.be/publication/8644172)。**重点核：异质性分组是否含 bank size。**
2. **Altunbas, Y., Binici, M. & Gambacorta, L. (2018)**，*Macroprudential policy and bank risk*，*JIMF* 81: 112–136（BIS WP 646 为其工作论文版）；结论原话见 BIS 会议稿。[PDF](https://www.bcb.gov.br/conteudo/eventos/Documents/Seminarios-Riscos-Estabilidade-Financeira-Economia-Bancaria/2017_XIISemRiscosBCB/SNB_%20Altunbas_Binici_Gambacorta_11_August_2017.pdf)
3. **Apergis, N., Aysan, A. F. & Bakkar, Y. (2022)**，*Borrower- and lender-based macroprudential policies: What works best against bank systemic risk?*，*Journal of International Financial Markets, Institutions & Money*，DOI [10.1016/j.intfin.2022.101648](https://doi.org/10.1016/j.intfin.2022.101648)。**← 池内 #21**
4. **Acharya, V. V., Bergant, K., Crosignani, M., Eisert, T. & McCann, F. (2020)**，*The Anatomy of the Transmission of Macroprudential Policies*，NBER WP 27292。**← 池内 #25（无银行规模/资本维度）** [NBER](https://www.nber.org/papers/w27292)

---

# 本批小结

## 计数

| 判定 | 条目 | 数量 |
|---|---|---|
| **伪空白** | G-15 | **1** |
| **相邻** | G-13、G-14、G-16 | **3** |
| **候选真空白（主判定）** | （无） | **0** |
| 收窄后可重开为「相邻」 | G-15（跨国 + 线性交互项） | （1） |
| 字面应判伪空白、按「残余缝」留作相邻 | G-14、G-16 | （2） |
| 存疑/待核（影响判定） | G-15 的指数口径、G-16 的分组维度、G-14 的学位论文算不算覆盖 | （3） |

**一句话**：本批没有一条干净的「候选真空白」。G-15 被一篇 2022 年 *IJCB* 论文直接判死；G-14 与 G-16 的**字面版本**都应在池内就被否掉（`#07`/`#04`/`#21`），只剩很窄的缝；G-13 的候选里还有一处**出处错误**必须改。

## 本批最重要的发现：**四条锚点全部错配**

这是流程问题，不是判定问题，但会直接决定贡献可不可信：

| 条目 | 候选锚点 | 锚点实际做了什么 | 错在哪 |
|---|---|---|---|
| G-13 | 《Assessing…EU》(2024) | 测 timing/scope/阈值/法律可执行性四维；其稳健性是「强度指数 vs 定性指数」 | 「三种权重」是 **`#01` Eller et al.（CESEE）在线附录**，不是 EU 2024 → **归因错误** |
| G-14 | 《Borrower- and lender-based》(2022) = `#21` | 银行系统性风险 + 银行异质性（规模/TBTF/杠杆…） | **完全不涉非银/影子银行**；真正的反例是 `#07` Cizel et al. 与 `#04` Table 6 |
| G-15 | 《Interactions between macro-prudential framework》(2019) = `#16` | 宏观审慎与**资本流动、汇率、股价、GDP** 的关系（亚洲新兴市场） | **不研究货币政策**，「交互」也不是 MP×货币政策的交互 |
| G-16 | 《Anatomy》(2020) = `#25` | 爱尔兰贷款级 LTI/LTV → 按借款人/贷款切分 | **没有银行规模/资本维度**；异质性反例是 `#21` 与池外 Altunbas et al. |

**建议**：抽取阶段加一条硬规则——**锚点必须能由其摘要直接支撑候选陈述中的关键词**（G-14 的「非银」、G-15 的「货币政策」、G-16 的「规模/资本」在各自锚点的摘要里一个都没有）。否则 gap 一进正文就会「引错文」。

## 需要人工重点复核的条目（按优先级）

1. **G-15｜已按字面判死，但复核动作最简单、收益最大**。Meuleman & Vander Vennet (2022, *IJCB* 18(4): 259–323) 明确「conditioning on the stance of monetary policy」，且报告两类政策「相互强化」。**复核动作**：读该文的指数构造节，确认 2022 版用的仍是 MaPPED 生命周期**强度加权**（作者 2020 *JFS* 用的是）。若是 → 伪空白定案，G-15 只能留「跨国 + 线性交互项」的窄版。**风险提示**：这位作者正是本项目打算复用的赋权方案的提出者，撞车概率高。

2. **G-14｜取决于「硕士论文算不算覆盖」这一句判定**。Bandeira, A. G. (2024, UCP) 已经构造「资本要求 × 覆盖敞口」的强度指数，结论是**非银渠道无显著溢出**（稳健）。**复核动作**：①读 Bandeira 的指数构造与样本（是否只覆盖资本类工具、是否欧元区）；②读 Hodula & Ngo (2024) 的数据附录，确认其 MP 变量是动作口径而非强度。若人审认学位论文 → 本条按字面**伪空白**，保留「借款人工具强度 + 强度斜率 + 解释 null」的收窄版。

3. **G-16｜「资本」半句很可能已经判死**。Meuleman & Vander Vennet (2020, *JFS*) 用强度加权指数，并写「most effective for **distressed banks**」「heterogeneous across banks」。**复核动作**：读其异质性表，确认分组维度是否含 **bank size** 与 **capital ratio**。若含规模 → 本条降为「换样本重做」，建议并入 G-13 的「权重 × 异质性」或直接弃用。

4. **G-13｜先改错，再决定合并**。括号注「EU 试了三种权重」应改为「Eller et al. (2020) 在线附录试了三套加权规则」；且本条与 **G-02/G-07** 的差异声明几乎重合（都是「把赋权方案当处理变量」）。**复核动作**：读 Eller 在线附录第 1 节的三套权重表 + 确认 Coulier & De Schryder 的稳健性到底测的是「指数形式」还是「权重」。

## 三条跨条目的观察

1. **「池内回扫」这次救了两条**：G-14 的反例在 `#07` 摘要里（「nonbank credit」「when policy measures are binding」），G-16 的异质性在 `#21` 摘要里（「bank' size」）。两条都是**摘要一句话就能否掉**的，但抽取时按题名联想配了锚点 → 说明问题不在检索，在**锚点选择**。
2. **「强度」不是空白，是「强度的某个应用」才是**：G-13（权重）、G-14（非银）、G-15（货币政策）、G-16（银行异质性）四条的共同形态是——**强度指数本身已被造出来并被用于 A、B、C 三个场景，候选误把「没用在 D 场景」写成「强度维度缺席」**。这类命题的正确写法是「在 D 场景里，强度的**边际效应**尚未被估计」，而不是「强度缺席」。
3. **两篇 Meuleman & Vander Vennet（2020 *JFS*、2022 *IJCB*）同时压住 G-15 与 G-16**：它们用同一套强度加权指数，一篇做银行系统性风险异质性，一篇条件于货币政策立场。本项目的强度变量若要复用这套权重（印度 2026、Fernández-Gallardo et al. 都已复用），就必须**正面处理这两篇**，否则「新变量」的增量会被质疑为「换数据重跑」。

## 本批检索覆盖总表

| 库 / 入口 | 是否使用 | 限制 |
|---|---|---|
| OpenAlex API | 是（`search`、`title.search`、`fulltext.search`、按 DOI 取元数据） | **无 key**，与同 IP 共享日额度；`fulltext.search` 噪声极大（本轮一次命中 61 万条，不可用），实际靠 `title.search` + 网页检索 |
| 网页检索 | 是 | 聚合 ScienceDirect、Wiley、Springer、Elsevier、IJCB、OeNB、BDE、NBER、CNB、UCP、Ghent biblio、RePEc/EconPapers、SUERF、BIS、IMF、CEPR/VoxEU |
| PDF 全文 | **否** | 工具不支持 `application/pdf`；所有 PDF 内容为检索引擎返回的片段（`[全文片段]`），**未通读** |
| WoS / Scopus / CNKI | **否** | 无检索权限；本轮四条均无中文文献命中 |
| 时间范围 | 不限 | 命中集中 2018–2026 |

**证据强度自评**：本批的判死依据以 `[摘要]` 为主（G-15 的 IJCB 摘要、G-16 的 JFS 摘要、G-14 的 Economic Modelling 摘要），`[全文片段]` 为辅（Eller 附录、BDE 附录、Bandeira 摘要与片段）。**没有一条判死建立在通读全文之上**——这是本批最需要在人审时补的一步（尤其 G-15：读 IJCB 的指数构造节）。
