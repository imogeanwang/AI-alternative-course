# iMaPP 方向的补充核验（2026-12-02）

> 触发：研究方向从「监管不确定性 → 市场势力」改为「iMaPP 的 ±1 → 文本强度测量」。
> 方法：用 W2 的四源客户端重跑关键词（arXiv 本轮 403 限流，未取得结果；Scholar / WoS / NBER 三源共 131 条去重）。
> 角色：gap-verifier（只核验不裁决）。

## 一、直接相关的最近邻（都不是「真空白」）

| # | 文献 | 做了什么 | 与本方向的差异 |
|---|---|---|---|
| 1 | **Digging deeper — Evidence on the effects of macroprudential policies from a new database**（Alam et al. 2019，iMaPP 原始论文） | 建 iMaPP 库：17 类工具、±1 编码、每条动作带 description | 它就是 ±1 的来源，本身不做强度测量 |
| 2 | **Macroprudential policies in CESEE — an intensity-adjusted approach**（2020） | 用强度调整后的指数评估 11 国 1997–2018 的宏观审慎使用强度，检验对信贷与房价的影响 | 强度来自「加权/调整」，不是从政策文件文本抽取；区域性 |
| 3 | **Assessing the effects of borrower-based macroprudential policy on credit in the EU using intensity-based indices**（2024, JIMF） | 对借款人工具（LTV/DTI 等）构造 intensity-based indices，评估对信贷的影响 | 同类思路，但限定在 EU 与借款人工具；是否用原始文本待读全文 |
| 4 | **Macroprudential policy actions for India: construction of database and intensity based index**（2026） | 建印度数据库 + 基于强度的指数 | **最接近**：单国、自建库；是否逐条读原始文件待读全文（OpenAlex 无摘要） |
| 5 | **Measuring the macroprudential policy stance in the euro area with a semi-structural model**（2024） | 用半结构模型的 distance-to-tail 测政策立场 | 是模型法，不是文本法 |
| 6 | **On the Macroprudential Policy Stance in an Emerging Economy**（2024） | 罗马尼亚：LTV + CCyB 的前瞻规则 | 规则法，不是文本法 |

## 二、判定：相邻（不是伪空白，也不是真空白）

- **不能说「没人测强度」**：CESEE 2020、EU 2024、印度 2026 都做了强度指数。
- **也不能说「有人做了我要做的」**：这几篇的强度要么来自加权/规则/模型，要么限定在单区域或单类工具；**没有一篇是「以 iMaPP 逐条动作的 description 为锚点、逐条回到原始政策文件做文本抽取、再做跨国比较」**。
- 因此残余空间要收窄成三句话：
  1. **逐条动作**（action-level），不是年度/国别聚合指数；
  2. **原始文件文本**（document-grounded），不是专家权重或模型推导；
  3. **跨国可比**（cross-country），不是单国或单区域。

## 三、检索覆盖与限制

- 源：Google Scholar（SerpAPI，40 条）、Web of Science Starter（50 条，库内 305）、NBER（45 条），去重 131 条。
- **arXiv 本轮 403 限流**（连续重试仍 403），未取得结果；arXiv 对宏观审慎测量本来覆盖也薄，但这是缺口。
- 未覆盖：CNKI（中文文献）、Scopus、SSRN 全文；India 2026 与 EU 2024 两篇**只有题录没有摘要**，需要读全文才能确定残余空间是否成立。
- 「未命中」≠「不存在」——这是判「相邻」而不是「判死」的理由。

## 四、给人工闸口的建议

1. 先读 India 2026 与 EU 2024 两篇全文（尤其前者：它已经叫 "construction of database and intensity based index"）。
2. 如果 India 2026 已经是「逐条动作 + 原始文件文本」，则本方向的独立空间只剩「跨国」与「与 iMaPP 对接」；若它只是加权，残余空间成立。
3. 在读到全文之前，研究问题里「还没有人做」的措辞必须改成「看起来还没人做」。
