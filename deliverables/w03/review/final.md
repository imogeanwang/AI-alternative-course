# 综述定稿（W3 二稿 · 宏观审慎测量）

> 定稿于 2026-12-02。方向从「监管不确定性 → 银行/市场」改为「宏观审慎政策的强度测量」，证据池换成 W2 新检索的 25 篇。
> 大纲采用候选 A（按测量路线组织）。18/25 有摘要，其余按题名级引用。

---

# 04 · 分节草稿（W3 二稿 · 宏观审慎测量方向）

> 依据：`../w02/data/macro/screened.csv`（181 条，拟纳入 25），摘要见 `../w03/data/abstracts_macro.json`（18/25 可得）。
> 摘要不可得的条目只引用题名能支撑的部分，标「题名级」。

## 1　引言：±1 之后还剩什么问题

IMF 的 iMaPP 数据库覆盖 134 个国家、1990 年至今，把 17 类工具的动作记成 +1 / 0 / −1（《Digging Deeper》，Alam et al. 2019）。它解决的是「有没有动作、方向朝哪」，没解决「动作有多大」。把 LTV 上限从 90% 压到 85% 与从 90% 压到 60%，在这个编码里是同一个 +1。

本文关心的是：过去十年，文献怎么把「方向」变成「强度」，这些做法各自付了什么代价，以及还剩什么没做。

## 2　四条测量路线

**① 哑变量累加（extensity）**。iMaPP 的做法：逐条记 ±1，按国家—时间累加。优点是覆盖广、可比、可更新；缺点是只反映「次数×方向」，不反映力度。一篇用 58 项研究、6,000 多个估计做的元分析（《Effects of macroprudential policy: Evidence from over 6,000 estimates》）显示，现有估计在量级上差异极大——这本身说明测量口径是分歧来源之一。

**② 生命周期赋权**。印度 MaPPDI / IMaPPII 从央行通告建库，133 个动作、14 类工具、2004–2025，按工具生命周期给固定权重：首次引入 +1、水平调整 ±0.25、范围变化 ±0.10、维持 +0.05、退出归零（题名级：《Macroprudential policy actions for India》）。它把「引入」与「微调」区分开，但权重是理论预设的固定值，不随文件内容变化。

**③ 多维强度指数**。EU 的做法更进一步：对 28 国、2003–2019 的 borrower-based 工具，用 scope、量化阈值、**法律可执行性** 三个维度构造强度指数，并记录公告日与生效日（《Assessing the effects of borrower-based macroprudential policy on credit in the EU using intensity-based indices》，2024）。其结论很关键：**用强度指数时，借款人工具对信贷的效果约为 ±1 指数的两倍**。

**④ 模型法与叙事法**。欧元区用 89 家银行、19 个经济体的半结构模型，以 distance-to-tail 测政策立场（《Measuring the macroprudential policy stance in the euro area》，2024）；克罗地亚用分位回归评估政策立场的收益与成本（《Macroprudential policy stance assessment: the case of Croatia》，2024）；罗马尼亚把 LTV 与 CCyB 放进带滞后预期的前瞻规则（《On the Macroprudential Policy Stance in an Emerging Economy》，2025）。另一支是叙事法：用法律储备金要求调整的原始文件构造外生冲击（《The Macroeconomic Effects of Macroprudential Policy: Evidence from a Narrative Approach》，2020）。

还有一类是「能力/框架」指数，比如对 46 个经济体构造部署宏观审慎政策的能力指数（《Benchmarking macroprudential policies》，2016），以及用 GMPI 调查区分借款人工具与贷款人工具（《Borrower- and lender-based macroprudential policies》，2022）。它们测的不是强度，而是「有没有工具、用没用」。

## 3　强度测出来，结论会变吗

会。三个方向的证据：

- **效应量级**：EU 2024 的强度指数把 borrower-based 工具的效应放大到 ±1 指数的约两倍；只用 ±1 会系统性低估。
- **传导机制**：用监督层面的贷款级数据拆解 LTV/LTI 的传导，发现信用收缩集中在被直接约束的贷款上，并对其他资产类别有溢出（《The Anatomy of the Transmission of Macroprudential Policies》，2020）。
- **跨境溢出**：事前宏观审慎立场越紧，全球风险冲击对债券与股票组合流动的影响越大（《Spillovers at the Extremes》，2022）——这里的「立场」已经是强度意义上的度量，而不是次数。

反过来，测强度也有代价：工具覆盖不全（EU 只能做部分类别）、样本期短（借款人工具变化次数少）、以及人工编码的可复制性问题。

## 4　四条路线的共同边界

把上面的工作放在一起，有三条共同边界：

1. **覆盖有限**：iMaPP 覆盖 134 国但只有方向；有强度的（印度、EU、CESEE）都是单国或单区域。
2. **人工编码**：生命周期权重、scope 判断、法律可执行性，全部由研究者读文件后编码；不同团队的标准难以对齐。
3. **工具不全**：EU 明确说无法为所有工具构造强度指数；印度也声明类别之间不可比。

## 5　缺口：自动、可复现、可对齐

综合来看，剩下的空间不是「再做一个强度指数」，而是三件互相咬合的事：

- **自动抽取**：用大模型从原始政策文件里抽幅度、范围、例外与约束力，替代人工编码；
- **与 iMaPP 对齐**：让强度变量能直接替换现有跨国研究里的 ±1，而不是另建一套只有自己用得上的库；
- **效度基准**：印度 IMaPPII 与 EU 强度指数是现成的人工编码，正好可以用来检验自动抽取准不准。

这三件事合起来，才是一个方法论贡献；只做第一件，会落进已有工作的射程。

## 6　结论

宏观审慎政策的测量已经从「方向」走到「强度」，但强度测量目前是**小范围、人工、不可比**的。下一步的关键不是再发明一种加权，而是让强度可以被自动、可复现地测出来，并且能和 iMaPP 这样的全球库对接。这也是本课题要做的部分。

## 引用清单（标题 → 支撑段落）

| 标题 | 支撑 |
|---|---|
| Digging Deeper（iMaPP, 2019） | §1 编码与覆盖 |
| Effects of macroprudential policy: 6,000 estimates | §2① 估计分歧 |
| Macroprudential policy actions for India（MaPPDI） | §2② 生命周期赋权（题名级） |
| Assessing the effects of borrower-based…EU（2024） | §2③、§3 效应量级 |
| Measuring the macroprudential policy stance in the euro area | §2④ 半结构模型 |
| Macroprudential policy stance assessment: Croatia | §2④ 分位回归 |
| On the Macroprudential Policy Stance in an Emerging Economy | §2④ 前瞻规则 |
| The Macroeconomic Effects of MaPP: Narrative Approach | §2④ 叙事法 |
| Benchmarking macroprudential policies（2016） | §2 能力指数 |
| Borrower- and lender-based macroprudential policies（2022） | §2 工具分类 |
| The Anatomy of the Transmission of MaPP（2020） | §3 传导 |
| Spillovers at the Extremes（2022） | §3 跨境溢出 |
| Macroprudential policies in CESEE–an intensity-adjusted approach | §4 覆盖有限 |
