/*
 * 网站的全部内容都在这个文件里。更新规则见 AI_GUIDE.md：
 *   - 把「待填写」换成真实内容
 *   - 完成一周后把 status 改成 "done"（进行中用 "wip"，未开始用 "todo"）
 *   - links 里的 url 填网页相对路径（如 "deliverables/w02/search-tools.html"）或完整网址；
 *     url 留空会显示「待上传」
 */

const PROFILE = {
    name: "Yirui Wang",
    major: "金融学",
    topic: "金融监管的不确定",
    question: "如何利用各国银行间数据，并结合银行年报与各国监管官方文件的文本分析，研究金融监管不确定性对市场波动、市场影响力等方面的影响。",
    github: "https://github.com/imogeanwang/AI-alternative-course",
    course: "人工智能大模型应用 · 2026秋季",
    courseSite: "https://haichaozheng.github.io/ai4s-showcase/",
    updated: "2026-11-30",
};

/* 9 周 · 4 阶段，与课程「项目之旅」一一对应 */
const PHASES = [
    {
        name: "Foundation · 工具准备 + 文献检索与综述",
        weeks: "W1 – W3",
        items: [
            {
                no: "W1", title: "工具准备 — AI 工作环境搭建", status: "done",
                deliver: "工具环境就绪（六步验收截图）+ 第一个 Prompt 驱动脚本 + 最简版 AGENTS.md",
                links: [
                    { text: "六步验收报告", url: "deliverables/w01/index.html" },
                    { text: "AGENTS.md", url: "deliverables/w01/index.html#agents" },
                ],
                reflect: "环境验收最难的其实不是装软件，而是让「脚本认可的版本」和「我实际在用的版本」都站得住：课程要求 3.13、我装的是 3.15，最后选择在卡片上如实标注版本，而不是改脚本骗过检查。另一个收获是工具要能被验证——把自己的助手加进检测清单，比临时装一个课程示范的工具更贴近真实工作流。",
            },
            {
                no: "W2", title: "文献检索 — 检索工具与策略", status: "done",
                deliver: "文献检索工具列表（数据库 / API / 工具 / 检索式 / 纳入排除标准）+ 原始文献库",
                links: [
                    { text: "检索工具列表", url: "deliverables/w02/search-tools.html" },
                    { text: "原始文献库（181 条·宏观审慎）", url: "deliverables/w02/library.html" },
                    { text: "多源检索 skill", url: "deliverables/w02/skill/my-paper-search.html" },
                ],
                reflect: "这次最意外的是 arXiv 的 API 被学校网络按路径拦了——换 IP、换 UA 都没用，最后靠 OAI-PMH 才把数据拿到。另一件事：按题名筛完 93 条「待定」，真正提供测量方法的只有 6 条，大半文献在回答「政策有没有用」，而不是「政策有多强」。",
            },
            {
                no: "W3", title: "文献综述 — RAG 知识库 + AI 综述", status: "done",
                deliver: "RAG 知识库 + 综述文稿 + 阶段反思日志（计入阶段成果一）",
                links: [
                    { text: "综述定稿（25 篇·测量）", url: "deliverables/w03/review.html" },
                    { text: "RAG 知识库（73 篇）", url: "deliverables/w03/rag.html" },
                    { text: "综述生成 skill", url: "deliverables/w03/skill/review-gen.html" },
                    { text: "分享提纲", url: "deliverables/w03/share.html" },
                ],
                reflect: "",
            },
        ],
    },
    {
        name: "Design · 选题 + 研究设计",
        weeks: "W4 – W5",
        items: [
            {
                no: "W4", title: "gap 分析与假设候选生成多智能体", status: "done",
                deliver: "研究问题陈述（含 Gap 证据表与协变量结构）+ 假设候选清单 + 子智能体核验日志与人工修正记录",
                links: [
                    { text: "Gap 证据表", url: "deliverables/w04/index.html#gaps" },
                    { text: "研究问题陈述", url: "deliverables/w04/index.html#rq" },
                    { text: "假设候选清单", url: "deliverables/w04/index.html#hyp" },
                ],
                reflect: "",
            },
            {
                no: "W5", title: "开题报告（proposal-gen 全流程）", status: "done",
                deliver: "研究问题陈述 + 假设清单（4 条定稿）+ 研究概述（含四档参考文献表）+ 三闸口裁决记录",
                links: [
                    { text: "开题报告（页面）", url: "deliverables/w05/index.html" },
                    { text: "开题报告（PDF）", url: "deliverables/w05/个人项目开题报告_王艺睿_126020204045.pdf" },
                    { text: "研究概述", url: "deliverables/w05/proposal/60-overview.md" },
                    { text: "假设清单", url: "deliverables/w05/proposal/50-hypotheses.md" },
                ],
                reflect: "这周最意外的是 Elo 和人裁的错位：H1.3 排第二却被我刷掉，因为演化版更强——机械按名次会选错。另一件事是 generator 有 4 个术语没入表就用，lab 预言过的失败模式真的发生了。",
            },
        ],
    },
    {
        name: "Implementation · 数据集 · 实证 · 仿真 · 智能体设计",
        weeks: "W6 – W8",
        items: [
            {
                no: "W6", title: "数据集 + 实证（StatsPAI）", status: "done",
                deliver: "StatsPAI 接入（MCP）+ Card 1995 锚点验证 + 审计链 + 回归表导出",
                links: [
                    { text: "数据与实证结果", url: "deliverables/w06/index.html" },
                    { text: "MCP 对话记录", url: "deliverables/w06/data/mcp_transcript.md" },
                    { text: "回归表", url: "deliverables/w06/data/regtable_card1995.docx" },
                ],
                reflect: "Card 1995 的 0.1323 不是我说出来的，是 MCP 工具返回、再被 audit_result 逐项核过的。最有用的一项：nearc2 的工具 F 只有 2.8，StatsPAI 直接 refuse 了区间——弱工具不是靠人自觉不说，是工具自己拒绝。",
            },
            {
                no: "W7", title: "仿真（DeepSeek Harness + Mesa + LLM 智能体）", status: "wip",
                deliver: "dsh 上手实验（第1节）+ 基线模型 + 仿真结果 + LLM 调用日志 + 验证报告 + 分析 Skill",
                links: [
                    { text: "dsh 上手实验（第1节）", url: "deliverables/w07/index.html" },
                    { text: "仿真与评估报告", url: "" },
                ],
                reflect: "同一提示词，单会话里连玩 30 次：29 个 0、1 个 50；每次独立调用则 25 个 0、5 个 50。A 更“齐”，正因为第 2 轮起模型能看见自己前面所有答案——上下文本身就是一种干预。",
            },
            {
                no: "W8", title: "大模型智能体设计 — 基于 LangGraph", status: "todo",
                deliver: "科研智能体设计方案 + 运行记录 + 阶段反思日志；提交工具栈汇总（阶段成果二）",
                links: [
                    { text: "智能体设计方案", url: "" },
                    { text: "工具栈汇总", url: "toolstack.html" },
                ],
                reflect: "",
            },
        ],
    },
    {
        name: "Writing & Integration · 论文写作 + 整合展示",
        weeks: "W9",
        items: [
            {
                no: "W9", title: "论文写作 — 起草 · 评审 · 修订 · 展示", status: "todo",
                deliver: "论文初稿 + 终稿 + 引用核验报告 + 工具栈仓库 + 反思报告（期末 50%）",
                links: [
                    { text: "期末成果", url: "outputs.html#final" },
                ],
                reflect: "",
            },
        ],
    },
];

/* 工具栈：按课程五模块 + AI 系统评估归类。self: true 表示自设计工具（阶段成果二要求至少 2 个） */
const TOOL_MODULES = [
    {
        name: "文献智能", sub: "检索 → 阅读 → 综述",
        tools: [
            { name: "多源文献检索 skill", self: true, week: "W2", desc: "四源已接入：arXiv、Google Scholar（SerpAPI）、Web of Science（Starter）、NBER（公开 JSON 端点）。合并去重 172 条、29 篇拟纳入，全部入 Zotero；统一入口 --sources，缺 key 时降级不中断，输出带 query / source / retrieved_at 留痕列。", tags: ["Skill", "Python"], repo: "https://github.com/imogeanwang/AI-alternative-course/tree/main/deliverables/w02/skill/my-paper-search", doc: "deliverables/w02/skill/my-paper-search.html" },
            { name: "个人文献 RAG 知识库", self: true, week: "W3", desc: "41 篇摘要建本地向量库：分词 → TF-IDF → SVD → 余弦检索，纯 numpy 实现；含语义检索与字面包含对照。本机应用控制策略拦截 torch，未使用神经句向量模型。", tags: ["RAG", "Python"], repo: "https://github.com/imogeanwang/AI-alternative-course/tree/main/deliverables/w03/scripts", doc: "deliverables/w03/rag.html" },
            { name: "综述生成 skill（review-gen）", self: true, week: "W3", desc: "六步流程 + 三个闸口（G-纳入 / G-大纲 / G-终审）：AI 干检索、提取、起草、打分，人在闸口裁决；产出文献池、提取笔记、候选大纲、草稿与审查意见。", tags: ["Skill", "人在环路"], repo: "https://github.com/imogeanwang/AI-alternative-course/tree/main/deliverables/w03/skill/review-gen", doc: "deliverables/w03/skill/review-gen.html" },
            { name: "Zotero + Zotero MCP", self: false, week: "W3", desc: "文献管理与智能体直连检索、引用核验。", tags: ["MCP"], repo: "https://github.com/54yyyu/zotero-mcp", doc: "" },
        ],
    },
    {
        name: "研究选题与假设构建", sub: "gap 分析 → 问题 → 假设候选",
        tools: [
            { name: "gap 分析多智能体", self: true, week: "W4", desc: "待填写：1 主 Agent + 7 子智能体，产出带证据锚点的 Gap 证据表。", tags: ["Agent", "opencode"], repo: "", doc: "" },
        ],
    },
    {
        name: "研究设计", sub: "生成 → 审计 → 裁决 → 定稿",
        tools: [
            { name: "方法审计配置", self: true, week: "W5", desc: "待填写：可被智能体加载的方法审计配置。", tags: ["Agent"], repo: "", doc: "" },
        ],
    },
    {
        name: "研究实施", sub: "数据 → 实证 → 仿真",
        tools: [
            { name: "StatsPAI", self: false, week: "W6", desc: "agent-native 计量库，用于回归 / DID / IV / DML 估计与出版级表格。", tags: ["计量"], repo: "https://github.com/brycewang-stanford/statspai", doc: "" },
            { name: "Mesa / Mesa-LLM", self: false, week: "W7", desc: "智能体仿真：规则驱动基线与 LLM 驱动对比。", tags: ["ABM"], repo: "https://github.com/projectmesa/mesa", doc: "" },
            { name: "LangGraph 科研智能体", self: true, week: "W8", desc: "待填写：显式共享状态、checkpointer 持久化、关键节点人工断点。", tags: ["LangGraph"], repo: "", doc: "" },
        ],
    },
    {
        name: "论文写作", sub: "写作 - 审计双 Agent",
        tools: [
            { name: "写作-审计双 Agent", self: true, week: "W9", desc: "待填写：生成与核验分离，引用可回溯 Zotero / DOI。", tags: ["Agent"], repo: "", doc: "" },
            { name: "论文评审 skill", self: true, week: "W9", desc: "待填写：五维模拟评审。", tags: ["Skill"], repo: "", doc: "" },
        ],
    },
];

/* 阶段成果与期末，与课程评分结构对应。某项交完后在它后面加 done: true，例如
   { text: "综述文稿", url: "deliverables/w03/review.pdf", done: true } */
const OUTPUTS = [
    {
        id: "stage1", name: "阶段成果一：研究选题与研究设计（含文献综述）", weight: "25%", due: "W5",
        items: [
            { text: "检索工具列表", url: "deliverables/w02/search-tools.html", done: true },
            { text: "RAG 知识库", url: "deliverables/w03/rag.html", done: true },
            { text: "综述文稿", url: "deliverables/w03/review.html", done: true },
            { text: "gap 多智能体分析", url: "" },
            { text: "研究问题陈述", url: "" },
            { text: "假设候选清单", url: "" },
            { text: "研究设计方案", url: "" },
        ],
    },
    {
        id: "stage2", name: "阶段成果二：个人科研工具栈汇总", weight: "15%", due: "W8",
        items: [
            { text: "工具栈汇总页", url: "toolstack.html" },
            { text: "自设计工具 1 的 GitHub 仓库", url: "" },
            { text: "自设计工具 2 的 GitHub 仓库", url: "" },
        ],
    },
    {
        id: "final", name: "期末：个人科研报告", weight: "50%", due: "W9",
        items: [
            { text: "论文初稿", url: "" },
            { text: "论文终稿", url: "" },
            { text: "引用核验报告", url: "" },
            { text: "AI 使用声明", url: "reflection.html#ai-statement" },
            { text: "论文评审 skill", url: "" },
            { text: "工具栈仓库", url: "" },
            { text: "反思报告（含个人 AI4S 方法论框架重构图）", url: "reflection.html" },
        ],
    },
];

/* 反思与方法论页 */
const REFLECTION = {
    framework: "待填写：描述你的个人 AI4S 方法论框架。哪些环节由人判断，哪些交给 AI 执行，如何核验。",
    frameworkImage: "", // 例如 "assets/framework.png"
    aiStatement: "待填写：AI 使用声明。按周列出用了哪些模型 / 工具、用于什么环节、人工修改与核验了什么，对照 W1–W8 审计记录。",
    report: "待填写：期末反思报告摘要。",
};
