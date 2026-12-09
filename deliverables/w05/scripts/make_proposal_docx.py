# -*- coding: utf-8 -*-
"""生成《个人项目开题报告》DOCX（王艺睿 / 126020204045）——学术加深版。"""

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

SONG = "宋体"
HEI = "黑体"
KAI = "楷体"
EN = "Times New Roman"


def style_run(run, cn=SONG, size=12, bold=False, en=EN, color=None):
    run.font.name = en
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:ascii"), en)
    rfonts.set(qn("w:hAnsi"), en)
    rfonts.set(qn("w:eastAsia"), cn)
    run.font.size = Pt(size)
    run.font.bold = bold
    if color:
        run.font.color.rgb = RGBColor(*color)


def para(doc, text="", cn=SONG, size=12, bold=False, align=None, indent=True,
         before=0, after=0, spacing=1.5, color=None):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing = spacing
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    if indent:
        pf.first_line_indent = Pt(size * 2)
    if align is not None:
        p.alignment = align
    if text:
        style_run(p.add_run(text), cn=cn, size=size, bold=bold, color=color)
    return p


def heading(doc, text, level=1):
    size = {1: 16, 2: 14, 3: 12}[level]
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(14 if level == 1 else 8)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.5
    style_run(p.add_run(text), cn=HEI, size=size, bold=True)
    return p


def table(doc, header, rows, widths=None, size=10.5, header_cn=HEI):
    t = doc.add_table(rows=1 + len(rows), cols=len(header))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader")
    th.set(qn("w:val"), "true")
    trPr.append(th)
    for j, h in enumerate(header):
        cell = t.rows[0].cells[j]
        cell.text = ""
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        style_run(p.add_run(h), cn=header_cn, size=size, bold=True)
    for i, row in enumerate(rows, 1):
        for j, val in enumerate(row):
            cell = t.rows[i].cells[j]
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.2
            style_run(p.add_run(str(val)), cn=SONG, size=size)
    if widths:
        tbl = t._tbl
        layout = OxmlElement("w:tblLayout")
        layout.set(qn("w:type"), "fixed")
        tbl.tblPr.append(layout)
        for gridCol, w in zip(tbl.tblGrid.findall(qn("w:gridCol")), widths):
            gridCol.set(qn("w:w"), str(int(w * 567)))
        for j, w in enumerate(widths):
            for row in t.rows:
                row.cells[j].width = Cm(w)
    return t


def add_page_number_footer(section):
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = "PAGE"
    fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "end")
    run._r.append(fld1); run._r.append(instr); run._r.append(fld2)
    style_run(run, cn=SONG, size=9)



import re as _re

CITE_RE = _re.compile(r"\[\[([a-z0-9_,]+)\]\]")

REFS = {
    "alam2019": "Alam, M., Alter, A., Eiseman, J., Gelos, G., Kang, H., Narita, M., Nier, E., & Wang, N. (2019). Digging Deeper—Evidence on the Effects of Macroprudential Policies from a New Database. IMF Working Paper No. 19/66.",
    "lim2011": "Lim, C. H., Columba, F., Costa, A., Kongsamut, P., Otani, A., Saiyid, M., Wezel, T., & Wu, X. (2011). Macroprudential Policy: What Instruments and How to Use Them? Lessons from Country Experiences. IMF Working Paper No. 11/238.",
    "cerutti2017": "Cerutti, E., Claessens, S., & Laeven, L. (2017). The Use and Effectiveness of Macroprudential Policies: New Evidence. Journal of Financial Stability, 28, 203–224.",
    "akinci2018": "Akinci, O., & Olmstead-Rumsey, J. (2018). How Effective Are Macroprudential Policies? An Empirical Investigation. Journal of Financial Intermediation, 33, 33–57.",
    "bruno2017": "Bruno, V., Shim, I., & Shin, H. S. (2017). Comparative Assessment of Macroprudential Policies. Journal of Financial Stability, 28, 183–202.",
    "richter2019": "Richter, B., Schularick, M., & Shim, I. (2019). The Costs of Macroprudential Policy. Journal of International Economics, 118, 263–282.",
    "gambacorta2020": "Gambacorta, L., & Murcia, A. (2020). The Impact of Macroprudential Policies in Latin America: An Empirical Comparison Using Credit Register Data. Journal of Financial Stability, 48, 100733.",
    "araujo2020": "Araujo, J., Patnam, M., Popescu, A., Valencia, F., & Yao, W. (2020). Effects of Macroprudential Policy: Evidence from over 6,000 Estimates. IMF Working Paper No. 20/67.",
    "chari2022": "Chari, A., Dilts-Stedman, K., & Forbes, K. (2022). Spillovers at the Extremes: The Macroprudential Stance and Vulnerability to the Global Financial Cycle. Journal of International Economics, 136, 103582.",
    "devi2026": "Devi, V., & Bardhan, S. (2026). Macroprudential Policy Actions for India: Construction of Database and Intensity Based Index. Economic Change and Restructuring, 59, 148.",
    "eller2020": "Eller, M., Martin, R., Schuberth, H., & Vashold, L. (2020). Macroprudential Policies in CESEE—An Intensity-Adjusted Approach. Focus on European Economic Integration, Q2/20, 65–81.",
    "esrb2024": "European Systemic Risk Board. (2024). Assessing the Effects of Borrower-Based Macroprudential Policy on Credit in the EU Using Intensity-Based Indices. Journal of International Money and Finance, 103022.",
    "ecb2024": "European Central Bank. (2024). Measuring the Macroprudential Policy Stance in the Euro Area with a Semi-Structural Model. ECB Working Paper.",
    "croatia2024": "Škrinjarić, T. (2024). Macroprudential Policy Stance Assessment: The Case of Croatia. Croatian National Bank Working Paper.",
    "rojas2020": "Rojas, D., Vegh, C. A., & Vuletin, G. (2020). The Macroeconomic Effects of Macroprudential Policy: Evidence from a Narrative Approach. NBER Working Paper No. 27687.",
    "acharya2020": "Acharya, V. V., Bergant, K., Crosignani, M., Eisert, T., & McCann, F. (2020). The Anatomy of the Transmission of Macroprudential Policies. NBER Working Paper No. 27512.",
    "cizel2019": "Cizel, J., Frost, J., Houben, A., & Wierts, P. (2019). Effective Macroprudential Policy: Cross-Sector Substitution from Price and Quantity Measures. Journal of Money, Credit and Banking, 51(5), 1209–1235.",
    "meuleman2020": "Meuleman, E., & Vander Vennet, R. (2020). Macroprudential Policy and Bank Risk. Journal of Financial Stability, 47, 100724.",
    "meuleman2022": "Meuleman, E., & Vander Vennet, R. (2022). Macroprudential Policy and Bank Risk: The Role of Monetary Policy. International Journal of Central Banking, 18(4), 259–323.",
    "bengui2018": "Bengui, J., & Bianchi, J. (2018). Macroprudential Policy with Leakages. NBER Working Paper No. 25056.",
    "gentzkow2019": "Gentzkow, M., Kelly, B., & Taddy, M. (2019). Text as Data. Journal of Economic Literature, 57(3), 535–574.",
    "hassan2019": "Hassan, T. A., Hollander, S., van Lent, L., & Tahoun, A. (2019). Firm-Level Political Risk: Measurement and Effects. Quarterly Journal of Economics, 134(4), 2135–2202.",
    "hansen2016": "Hansen, S., & McMahon, M. (2016). Shocking Language: Understanding the Macroeconomic Effects of Central Bank Communication. Journal of International Economics, 99, S114–S133.",
    "sun2024": "Sun, Y., Qian, Y., & Yu, Y. (2024). Shadow Banking Regulation Intensity: A Text and Machine Learning Approach. Pacific-Basin Finance Journal, 88, 102565.",
    "mullerbloch2015": "Müller-Bloch, C., & Kranz, J. (2015). A Framework for Rigorously Identifying Research Gaps in Qualitative Literature Reviews. ICIS 2015 Proceedings.",
    "sandberg2011": "Sandberg, J., & Alvesson, M. (2011). Ways of Constructing Research Questions: Gap-Spotting or Problematization? Organization, 18(1), 23–44.",
    "snyder2019": "Snyder, H. (2019). Literature Review as a Research Methodology: An Overview and Guidelines. Journal of Business Research, 104, 333–339.",
    "gottweis2026": "Gottweis, J., et al. (2026). Accelerating Scientific Discovery with Co-Scientist. Nature, 655(8122), 487–496.",
    "davis1971": "Davis, M. S. (1971). That's Interesting! Towards a Phenomenology of Sociology and a Sociology of Phenomenology. Social Studies of Science, 1(2), 309–344.",
    "jorda2005": "Jordà, Ò. (2005). Estimation and Inference of Impulse Responses by Local Projections. American Economic Review, 95(1), 161–182.",
    "hansen1999": "Hansen, B. E. (1999). Threshold Effects in Non-Dynamic Panels: Estimation, Testing, and Inference. Journal of Econometrics, 93(2), 345–368.",
    "pbc2024": "中国人民银行. (2024). 中国金融稳定报告（2024）. 北京: 中国金融出版社.",
}


def _iter_paras(doc):
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    for child in doc.element.body.iterchildren():
        if child.tag == qn("w:p"):
            yield Paragraph(child, doc)
        elif child.tag == qn("w:tbl"):
            t = Table(child, doc)
            for row in t.rows:
                for cell in row.cells:
                    for par in cell.paragraphs:
                        yield par


def _resolve_citations(doc):
    order = []
    for par in _iter_paras(doc):
        for m in CITE_RE.findall(par.text):
            for k in m.split(","):
                if k not in order:
                    order.append(k)
    num = {k: i + 1 for i, k in enumerate(order)}

    def repl(m):
        return "[" + ",".join(str(num[k]) for k in m.group(1).split(",")) + "]"

    for par in _iter_paras(doc):
        for run in par.runs:
            if "[[" in run.text:
                run.text = CITE_RE.sub(repl, run.text)
    missing = [k for k in REFS if k not in num]
    if missing:
        print("警告：未被引用的文献", missing)
    return order


def _render_refs(doc, order):
    for i, k in enumerate(order, 1):
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.line_spacing = 1.25
        pf.space_after = Pt(4)
        pf.left_indent = Pt(24)
        pf.first_line_indent = Pt(-24)
        style_run(p.add_run(f"[{i}] "), cn=SONG, size=10.5)
        style_run(p.add_run(REFS[k]), cn=SONG, size=10.5)


def build():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.54)
    sec.bottom_margin = Cm(2.54)
    sec.left_margin = Cm(3.17)
    sec.right_margin = Cm(3.17)
    sec.different_first_page_header_footer = True
    add_page_number_footer(sec)

    normal = doc.styles["Normal"]
    normal.font.name = EN
    normal.font.size = Pt(12)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), SONG)

    # ================= 封面 =================
    for _ in range(3):
        para(doc, "", indent=False)
    para(doc, "人工智能大模型应用（2026 秋季）", cn=HEI, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    para(doc, "", indent=False)
    para(doc, "个人项目开题报告", cn=HEI, size=26, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, before=6, after=6)
    para(doc, "", indent=False)
    para(doc, "宏观审慎政策的强度测量：", cn=HEI, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    para(doc, "从方向识别到可对齐的自动强度变量", cn=HEI, size=16, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    for _ in range(4):
        para(doc, "", indent=False)
    para(doc, "姓　　名：王艺睿", cn=SONG, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    para(doc, "学　　号：126020204045", cn=SONG, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    para(doc, "研究方向：宏观审慎政策与金融监管", cn=SONG, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    for _ in range(3):
        para(doc, "", indent=False)
    para(doc, "2026 年 12 月", cn=SONG, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    # 封面底部：作业网站
    for _ in range(2):
        para(doc, "", indent=False)
    p = para(doc, "作业网站：", cn=SONG, size=9, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=0)
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    style_run(p2.add_run("https://imogeanwang.github.io/AI-alternative-course/"), cn=SONG, size=9)
    doc.add_page_break()

    # ================= 摘要 =================
    heading(doc, "摘　要", 1)
    para(doc, "宏观审慎政策的效应评估依赖于对政策力度的精确测度。现行跨国数据库 iMaPP 将政策动作编码为"
              "+1/0/−1，仅记录方向而不记录力度：贷款价值比（LTV）上限由 90% 下调至 85% 与下调至 60%，"
              "在编码中同为 +1。若真实自变量为强度而回归使用方向变量，则方向变量构成强度的含噪代理，"
              "经典测量误差将使系数系统性向零衰减，从而低估政策效应；若强度效应存在阈值或工具族异质性，"
              "方向变量只能识别平均效应，无法刻画政策在何种条件下生效。本文以 iMaPP 的逐条政策动作事件表为锚，"
              "提出一套覆盖全部 17 类工具、跨国可比、且能与 iMaPP 逐条对齐的强度变量构造方案：将单条动作分解为"
              "参数幅度、覆盖范围与时变约束力三个维度，结合政策文本与执行强度代理进行结构化抽取，"
              "并以 Chari 等（2022）的 Broad Intensity Index、印度 MaPPDI（2026）与欧盟强度指数（2024）"
              "三套独立人工编码作为构念效度基准。研究拟回答三个问题：强度变量如何构造；自动抽取的强度在何种"
              "文件条件与编码质量下与人工基准一致；强度置换后政策效应的估计如何变化、变化源于精度提升还是样本重加权。"
              "本文同时报告了基于 review-gen、gap-analysis 与 proposal-gen 三套多智能体系统完成文献检索、"
              "综述、研究空白识别与假设生成的过程、审计结果与方法论反思。")
    para(doc, "关键词：宏观审慎政策；政策强度；测量误差；构念效度；iMaPP；大语言模型", cn=SONG, size=12, bold=True, indent=False)

    # ================= 一、选题背景 =================
    heading(doc, "一、选题背景", 1)

    heading(doc, "（一）宏观审慎政策的兴起与评估需求", 2)
    para(doc, "2008 年全球金融危机之后，宏观审慎政策由边缘性的监管工具上升为金融稳定的主要政策支柱。"
              "其理论依据在于金融体系的顺周期性：信贷扩张与资产价格相互强化，个体机构的最优行为在加总层面"
              "产生系统性外部性，因而需要一类超越微观审慎的、以系统性风险为靶向的政策工具。"
              "在此背景下，逆周期资本缓冲、贷款价值比与债务收入比上限、流动性覆盖率、杠杆率等工具被广泛引入，"
              "各国监管当局亦逐步建立起政策工具库与决策框架。")
    para(doc, "政策工具的大量使用提出了一个经验问题：这些政策是否有效？回答该问题需要识别政策冲击，"
              "而识别的前提是测量——政策在何时、以何种工具、朝哪个方向、以多大力度的变化。"
              "测量的质量直接决定了效应估计的可信度：若政策变量只记录方向而丢失力度，则识别出的「政策效应」"
              "实际上是方向变化与力度变化混合后的平均结果，其经济含义与政策含义都将被稀释。")

    heading(doc, "（二）现行测量体系及其局限", 2)
    para(doc, "目前跨国研究中最广泛使用的数据库是国际货币基金组织的 iMaPP 数据库[[alam2019]]。该数据库覆盖 134 个国家、"
              "1990 年至今，将 17 类宏观审慎工具（分类可追溯至早期工具清单研究，Lim 等，2011）[[lim2011]] 的政策动作编码为 +1（收紧）、0（不变）、−1（放松），"
              "并为每条动作保留简要描述。其优势在于覆盖广、跨国可比、可持续更新，因而成为跨国面板研究的标准数据源。"
              "然而，该编码体系存在三方面局限。")
    para(doc, "第一，方向与力度不可分离。iMaPP 记录的是「是否收紧」，而非「收紧多少」。以 LTV 上限为例，"
              "由 90% 下调至 85% 与下调至 60% 在编码中同为 +1，但二者对借款人杠杆的约束强度相差数倍。"
              "当研究者将 +1 直接作为强度代理时，等于假设所有政策动作的力度相同。")
    para(doc, "第二，工具族之间不可通约。17 类工具作用于金融体系的不同环节：借款人工具（LTV、DTI）约束需求端杠杆，"
              "资本类工具（逆周期资本缓冲、系统重要性附加资本）约束供给端扩张能力，流动性工具约束期限错配。"
              "将不同工具的动作简单相加，隐含了「一单位 LTV 调整与一单位资本缓冲调整等价」的强假设，"
              "而该假设缺乏理论与经验支持。")
    para(doc, "第三，约束力被忽略。同一条政策文本可能包含例外条款、豁免范围与过渡期安排，其实际约束力"
              "取决于执行力度。仅依据「是否发布」编码，会将「宣示性政策」与「严格执行的政策」同等对待。")

    heading(doc, "（三）测量误差的理论后果", 2)
    para(doc, "上述局限并非纯粹的技术瑕疵，它们具有明确的理论后果。设真实政策强度为 x*，观测到的方向变量为 x，"
              "且 x = x* + ε，其中 ε 为测量误差。在经典测量误差假设下，回归系数的最小二乘估计依概率收敛于")
    para(doc, "plim β̂ = β · Var(x*) / [Var(x*) + Var(ε)]，", cn=KAI, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    para(doc, "即系数按信噪比向零衰减。这意味着，若以方向变量替代强度，估计出的政策效应将被系统性低估；"
              "且不同工具族的强度方差不同，衰减程度亦不同，从而导致跨工具族的效应比较失真。"
              "此外，若强度效应存在阈值（银行资本与流动性缓冲可吸收小幅收紧），方向变量只能识别平均效应，"
              "既可能高估「小幅收紧」的作用，也可能低估「大幅收紧」的作用。")
    para(doc, "因此，测量问题不是数据工作的细节，而是识别策略的组成部分。本文的选题正是从这一判断出发："
              "在 iMaPP 的事件表基础上，构造一套可解释、可复现、可与现行编码对齐的强度变量，"
              "并系统评估其对政策效应估计的影响。")

    heading(doc, "（四）研究意义", 2)
    para(doc, "理论意义上，本文将「政策强度」作为一个可测量的构念加以操作化，区分参数幅度、覆盖范围与约束力"
              "三个维度，为宏观审慎政策的测量文献提供一个可检验的框架。方法意义上，本文不主张以自动测量取代人工编码，"
              "而是界定自动测量的效度边界——在何种文件条件与编码质量下，自动强度可以被信任——"
              "这为后续大规模跨国研究提供了可审计的工具。政策意义上，若方向变量确实导致效应低估，"
              "则既有基于 ±1 的政策评估可能低估宏观审慎政策的实际作用，这对政策力度校准具有直接含义。")

    # ================= 二、文献综述 =================
    heading(doc, "二、文献综述", 1)

    heading(doc, "（一）文献检索策略", 2)
    para(doc, "本文的文献检索遵循系统性综述的可复现原则（Snyder，2019）[[snyder2019]]，围绕「宏观审慎政策」「强度/测量」「跨国比较」"
              "三个概念簇构建检索式，并采用四源交叉检索以降低单一数据库的覆盖偏差。四个来源分别为："
              "Google Scholar（经 SerpAPI 接口调用）、Web of Science Starter API、NBER 工作论文公开接口，"
              "以及 arXiv。其中 Web of Science 采用主题检索语法，检索式如下：")
    para(doc, "TS=(\"macroprudential\" OR \"macro-prudential\") AND TS=(\"intensity\" OR \"measurement\" "
              "OR \"index\" OR \"stance\" OR \"database\" OR \"iMaPP\") AND PY=2010-2026", cn=SONG, size=10.5, indent=False)
    para(doc, "检索过程遇到一项值得记录的工程约束：arXiv 的 API 路径在运行环境中被网络中间层按 URL 规则拦截，"
              "返回 403 且响应不含 Cloudflare 特征头，而同一主机的网页与 OAI-PMH 通道均正常。更换出口 IP、"
              "更换 User-Agent、补全浏览器请求头均无效，说明拦截发生在路径层而非身份层。最终改用 arXiv 官方的"
              "OAI-PMH 批量协议，按分类（econ、q-fin）与日期拉取元数据，再于本地按关键词过滤，"
              "扫描约 26,000 条记录后获得 47 条相关记录。该经历表明，系统化检索的可靠性不仅取决于检索式设计，"
              "也取决于数据通道的备选方案。")
    para(doc, "四源去重后共得 181 条记录。筛选分两轮：第一轮依据题名判断相关性，得到拟纳入 19 条、待定 93 条、"
              "拟排除 69 条；第二轮对待定记录逐条阅读摘要与题名重新判定，净增 6 条纳入，最终得到拟纳入 25 篇、"
              "待定 7 篇、拟排除 149 篇。纳入标准为：提供宏观审慎政策的测量方法（强度指数、政策立场、"
              "叙事识别或文本抽取）、提供新的政策数据库，或可作为效应量级基准的元分析。")
    table(doc,
          ["来源", "原始记录", "去重后", "覆盖特点"],
          [["Google Scholar", "60", "55", "覆盖最广，含期刊与工作论文；无摘要"],
           ["Web of Science", "50", "50", "正式期刊为主；库内共 405 条，取前 50"],
           ["NBER", "45", "42", "美国工作论文；3 条与 Scholar 重复"],
           ["arXiv（OAI 通道）", "47", "31", "预印本；扫描 26,000 条后按关键词命中"],
           ["合计", "202", "181", "拟纳入 25 / 待定 7 / 排除 149"]],
          widths=[3.6, 2.4, 2.0, 6.6])

    heading(doc, "（二）宏观审慎政策的效应研究", 2)
    para(doc, "效应研究构成了测量问题的经验背景。早期文献以工具清单与国别经验为主，随后转向跨国面板。"
              "Cerutti 等（2017）[[cerutti2017]] 利用 119 个国家的数据发现，借款人工具对信贷增长具有显著抑制作用，"
              "而资本类工具的作用相对较弱。Akinci 与 Olmstead-Rumsey（2018）[[akinci2018]] 区分价格型与数量型工具，"
              "发现数量型工具对信贷与房价的抑制更为显著。Gambacorta 与 Murcia（2020）[[gambacorta2020]] 利用信贷登记数据发现，宏观审慎政策对信贷供给的抑制在大银行与小银行之间并不对称；Bruno 等（2017）[[bruno2017]] 在 12 个亚太经济体的样本上"
              "比较资本类与借款人工具，得到类似结论。Acharya 等（2020）[[acharya2020]] 利用贷款级数据拆解 LTV 与 LTI 的传导机制，发现信用收缩集中于被直接约束的贷款；Cizel 等（2019）[[cizel2019]] 则发现宏观审慎政策会引发跨部门替代——银行信贷受约束后，非银信贷上升。Richter 等（2019）[[richter2019]] 则从成本角度指出，"
              "宏观审慎政策在降低危机概率的同时也压低了产出增长，其净福利取决于政策设计。")
    para(doc, "上述研究的一个共同特征是：政策变量以离散的方向编码或工具哑变量进入回归。这既受限于数据可得性，"
              "也反映了一个隐含假设——政策动作的力度差异可以忽略。Araujo 等（2020）[[araujo2020]] 汇总 58 项研究、"
              "6,000 余个估计，发现效应量级在研究与工具之间差异极大，测量口径被视为分歧的重要来源之一。"
              "这一发现为本文提供了直接动机：若测量口径是分歧来源，则改进测量本身即是贡献。")
    print("")

    heading(doc, "（三）政策强度的测量路线", 2)
    para(doc, "既有强度测量可归纳为四条路线，每条路线在覆盖范围与测量精度之间做出了不同取舍。")

    para(doc, "1. 方向累加路线。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "以 iMaPP（Alam 等，2019）[[alam2019]] 为代表，将每条动作记为 ±1 并按国家—时间累加，形成「广度」指数。"
              "该路线覆盖 134 个国家、17 类工具、时间跨度近三十年，是目前唯一具备全球覆盖的方向性指标。"
              "其局限已如前述：只反映动作次数与方向，不反映力度，且在工具族之间不可通约。"
              "尽管如此，该路线构成了本文对齐的基准——任何新的强度变量若不能与 iMaPP 的逐条动作对应，"
              "便无法直接用于既有的跨国面板。")

    para(doc, "2. 生命周期赋权路线。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "以印度 MaPPDI 与 IMaPPII 为代表（Devi 与 Bardhan，2026）[[devi2026]]。该研究从印度储备银行通告与 IMF 年度调查"
              "出发，记录 133 个政策动作、14 类工具、2004—2025 年的完整生命周期，并按阶段赋权：首次引入 +1、"
              "水平调整 ±0.25、范围变化 ±0.10、维持不变 +0.05、退出时减记至零。该路线的理论依据在于"
              "「首次引入构成结构性制度变迁，其预期效应最大；后续调整属于边际微调」。CESEE 研究（Eller 等，2020）[[eller2020]] 对 11 国 1997—2018 年构造强度调整指数，并以三种日期口径做稳健性检验。其贡献在于区分了"
              "「引入」与「微调」，但其权重为研究者依理论预设的固定值，不随政策文本内容变化；"
              "且作者本人亦指出，不同工具类别之间的强度不可直接比较。")

    para(doc, "3. 多维强度指数路线。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "以欧盟团队（2024）[[esrb2024]] 为代表。该研究对 28 个经济体、2003—2019 年的借款人工具构造强度指数，"
              "维度包括政策范围（scope）、量化阈值与法律可执行性（legal enforceability），"
              "并同时记录公告日与生效日。其核心发现是：使用强度指数时，借款人工具对信贷的长期效应"
              "约为 ±1 指数的两倍；纳入法律可执行性维度后，效应估计进一步改变。该研究还明确指出，"
              "受数据限制，并非所有工具类别都能构造强度指数（类别 8—11 缺失），且样本期内借款人工具的变化次数有限。")

    para(doc, "4. 模型与叙事路线。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "模型路线以半结构模型估计「政策立场」，如欧洲央行（2024）[[ecb2024]] 以 89 家银行、19 个经济体的距离尾部"
              "（distance-to-tail）度量政策立场；克罗地亚（2024）[[croatia2024]] 以分位回归评估政策立场的收益与成本。"
              "此外，政策泄漏（Bengui 与 Bianchi，2018）[[bengui2018]] 会削弱强度测量的解释力；"
              "Meuleman 与 Vander Vennet（2022）[[meuleman2022]] 则将强度加权指数与货币政策立场交互，"
              "发现两类政策相互强化。叙事路线则以 Rojas 等（2020）[[rojas2020]]"
              "为代表，从法律储备金要求的原始文件中识别外生政策冲击，其识别更干净，但依赖人工阅读与样本覆盖。")

    para(doc, "除上述四条主线外，尚有两类相关工作。其一是能力指数，如对 46 个经济体构造部署宏观审慎政策的能力指数，"
              "度量的是制度容量而非政策力度。其二是工具分类研究，如基于全球宏观审慎工具调查（GMPI）区分"
              "借款人工具与贷款人工具（2022），为工具族异质性分析提供了分类基础。这两类工作提示："
              "测量强度之前，须先厘清「测什么」——是制度能力、工具使用，还是约束强度。")

    heading(doc, "（四）文本与机器学习在金融监管研究中的应用", 2)
    para(doc, "文本作为数据（text as data）已成为经济学经验研究的重要方法（Gentzkow 等，2019）[[gentzkow2019]]。"
              "在金融与监管领域，文本方法主要应用于三个方面：一是度量不确定性，如基于企业年报文本构造"
              "企业层面政治风险指标（Hassan 等，2019）[[hassan2019]]；二是识别政策冲击，如利用措辞变化识别货币政策冲击"
              "（Hansen 与 McMahon，2016）[[hansen2016]]；三是构造监管强度指标，如以文本与机器学习方法度量影子银行监管强度（Sun 等，2024）[[sun2024]]。"
              "近年来，大语言模型进一步降低了结构化抽取的门槛，出现了以 LLM 分析央行沟通、构造货币政策立场"
              "指标的研究。")
    para(doc, "然而，将文本方法用于宏观审慎政策强度的参数级抽取，仍存在两处空白：其一，既有文本工作多用于"
              "方向分类（收紧/放松）或主题识别，鲜有抽取「参数幅度」（阈值变化多少个百分点）与「覆盖范围」；"
              "其二，文本测量的效度缺乏外部基准，多数研究只报告内部一致性，未与人工编码对照。"
              "这两处空白构成了本文的直接切入点。")

    heading(doc, "（五）研究空白分析", 2)
    para(doc, "为系统识别研究空白，本文采用「抽取—核验—侦察」的识别链，其方法论依据为 Müller-Bloch 与 Kranz（2015）[[mullerbloch2015]]"
              "提出的研究空白识别框架。该框架区分六类空白（证据空白、知识真空、方法冲突、评价真空、"
              "理论应用真空、矛盾证据），并强调「真空须核验」——任何被宣称的空白都必须经过文献回扫与外部检索，"
              "否则只是研究者的主观判断。")
    para(doc, "抽取阶段以 25 篇纳入文献的三层语料（逐篇笔记、综述终稿、文献池）为输入，产出 20 条候选空白，"
              "并按六类型标注、附池内锚点与信号强度。核验阶段对每条候选执行池内回扫与池外检索，"
              "采用三档判定：伪空白（已有直接反例）、相邻（存在最近邻但可界定差异）、候选真空白（未命中近似工作）。"
              "侦察阶段从数据、方法、时间与伦理四个维度评估可行性，并提出最小可行研究（MVR）。")
    para(doc, "核验结果为：20 条候选中，伪空白 3 条、相邻 16 条、存疑 1 条、候选真空白 0 条。这一结果具有方法论含义："
              "「宏观审慎政策测量」已是活跃领域，任何「尚无人测量强度」的笼统断言都会被反例推翻。"
              "例如「跨国层面不存在强度变量」这一候选，其反例即位于文献池内——Chari 等（2022）[[chari2022]] 的 Broad Intensity Index "
              "已是跨国强度指数，只是仅覆盖逆周期资本缓冲与 LTV 等 2—3 类工具。")
    para(doc, "经收窄与合并，真正站得住的研究空间为两个单元：其一，覆盖全部 17 类工具、跨国、且与 iMaPP 逐条动作"
              "对齐的强度变量——现有强度指数均只覆盖部分工具，其余工具仍为 ±1；其二，以政策文本抽取"
              "「参数级幅度」并以人工编码为效度基准——现有文本工作多用于方向分类，尚未用于宏观审慎强度的"
              "参数级抽取。本文以第一个单元为主研究空间，第二个单元作为其方法核心。")

    # ================= 三、研究目标与研究假设 =================
    heading(doc, "三、研究目标与研究假设", 1)

    heading(doc, "（一）研究目标", 2)
    para(doc, "第一，构造一套覆盖全部 17 类工具、跨国可比、可与 iMaPP 逐条对齐的强度变量，并公开数据与代码，"
              "使其可被后续研究直接替换 ±1 变量。")
    para(doc, "第二，界定自动强度测量的构念效度边界：在何种文件条件与编码质量下，自动抽取的强度与人工编码一致；"
              "不一致时，差异源于工具定义、文件粒度还是编码规则。")
    para(doc, "第三，检验强度置换对政策效应估计的影响，并区分「测量精度提升」与「样本重加权」两种机制。")

    heading(doc, "（二）研究问题", 2)
    para(doc, "问题一：如何将 iMaPP 的逐条政策动作映射为强度变量？不同工具族的强度如何换算至同一尺度，"
              "换算的等价锚点从何而来？")
    para(doc, "问题二：在何种条件下，基于政策文本自动构造的强度与现有人工强度指数一致？不一致的来源是什么？")
    para(doc, "问题三：将 ±1 替换为强度变量后，宏观审慎政策对信贷增长与银行风险的效应估计如何变化？"
              "变化源于测量精度提升，还是源于样本有效权重的改变？")

    heading(doc, "（三）理论机制与假设推导", 2)
    para(doc, "假设一（强度的三维结构）。宏观审慎政策的约束强度并非单一维度，而可分解为参数幅度、覆盖范围与"
              "约束力三个维度。参数幅度决定约束松紧的边际变化，覆盖范围决定受影响贷款或机构的份额，"
              "约束力决定政策是否被实际执行。三者相乘构成「有效强度」。既有指数多以单一权重捕捉其中一维，"
              "因而在覆盖面不均或执行力度变化时产生系统性偏差。进一步地，约束力并非常数：监管检查频率、"
              "处罚案例与公开通报构成执行强度的可观测代理，其变化会改变同一文本条款的实际约束力。"
              "据此提出：")
    para(doc, "H1：单条政策的强度可分解为「参数幅度 × 覆盖范围 × 时变约束力」；以执行强度代理测度约束力时，"
              "三维时变强度对信贷的解释力优于固定权重与单维加权。")
    para(doc, "假设二（自动测量的效度门槛）。自动抽取的可靠性取决于两项前置条件：其一，政策文本包含可抽取的"
              "数值参数（如 LTV 上限的具体百分比），此类文本的抽取误差较小；其二，人工编码者之间对同一动作"
              "的判断具有一致性（以 Cohen's κ 度量），一致性高说明构念边界清晰，自动抽取亦有明确目标。"
              "两项条件同时满足时，自动强度与人工基准的相关性较高；仅满足其一时相关性居中；均不满足时相关性低。"
              "据此提出：")
    para(doc, "H2：自动强度与人工基准的一致性由「文件含数值参数」与「编码者间一致性 κ>0.6」两道门槛决定；"
              "两道门槛均过的工具相关系数高于 0.7，仅过一道的在 0.4—0.7 之间，均不过的低于 0.4。")
    para(doc, "假设三（工具族异质性）。不同工具族作用于金融体系的不同环节：借款人工具直接约束需求端杠杆，"
              "传导链条短、见效快；资本类工具通过供给端资金成本传导，链条长、见效慢。若将两类工具的动作"
              "简单相加，方向相反的效应可能相互抵消，从而低估借款人工具的作用。据此提出：")
    para(doc, "H3：强度效应按工具族分化，借款人型工具（LTV、DTI）的强度效应强于资本类工具；±1 的加总掩盖族间差异。")
    para(doc, "假设四（阈值非线性）。银行持有资本与流动性缓冲，能够吸收一定幅度内的政策收紧；当收紧幅度"
              "超过缓冲能力时，银行才被迫调整资产负债表。因此强度效应在阈值以下不显著、阈值以上显著，"
              "而方向变量只能估计跨阈值的平均效应。据此提出：")
    para(doc, "H4：强度效应存在阈值；门限回归的阈值显著，且阈值以下系数不显著。")

    heading(doc, "（四）假设汇总", 2)
    table(doc,
          ["编号", "假设陈述", "可证伪预测"],
          [["H1", "强度可分解为「参数幅度 × 覆盖范围 × 时变约束力」；三维时变强度对信贷的解释力优于固定权重与单维加权。",
            "若时变版本样本外拟合不优于固定权重版（ΔAIC<0），或约束力系数不显著，则不成立。"],
           ["H2", "自动强度与人工基准的一致性由「文件含数值」与「编码者间 κ>0.6」两道门槛决定。",
            "若按门槛分组后相关系数无单调差异，则不成立。"],
           ["H3", "强度效应按工具族分化，借款人型工具强于资本类；±1 加总掩盖族间差异。",
            "若族间系数差异的 Wald 检验不显著（p>0.05），则不成立。"],
           ["H4", "强度效应存在阈值；阈值以下不显著、阈值以上显著。",
            "若门限回归阈值不显著，或阈值以下系数仍显著，则不成立。"]],
          widths=[1.2, 8.4, 5.0])

    # ================= 四、创新点 =================
    heading(doc, "四、创新点", 1)
    para(doc, "第一，测量对象的推进：从「动作类型」到「参数级幅度」。既有强度指数测量的是动作类型"
              "（引入、调整、范围变化），本文测量的是参数级幅度——LTV 上限下调多少个百分点、覆盖哪些贷款、"
              "有无例外条款、约束力如何随时间变化。这把测量从「动作计数」推进到「约束强度」，"
              "使强度变量具备明确的经济解释。")
    para(doc, "第二，方法定位的调整：以效度边界替代指数竞赛。本文不主张自动强度优于人工编码，"
              "而是给出「在何种条件下可以替代」的门槛（文件含数值、编码者一致），并以两套现成的人工编码为基准。"
              "这使自动测量从黑箱变为可审计的工具，其贡献在于界定适用边界，而非又构造一个指数。")
    para(doc, "第三，数据接口的对齐：与 iMaPP 逐条动作匹配。多数强度指数自成一套工具分类，无法直接替换"
              "跨国研究中的 ±1；本文以 iMaPP 的逐条动作为锚，产出可按「国家—年月—工具」匹配的强度变量，"
              "可直接嵌入既有面板，降低后续研究的迁移成本。")
    para(doc, "第四，证据的三角验证：三套独立基准。同时以 Chari 等（2022）的 Broad Intensity Index、"
              "印度 MaPPDI（133 个动作）与欧盟 28 国指数作为效度基准，降低单一基准的构念偏差；"
              "并通过对分歧案例的人工复核，识别差异来源。")

    # ================= 五、研究方法与技术路线 =================
    heading(doc, "五、研究方法与技术路线", 1)

    heading(doc, "（一）研究设计概览", 2)
    para(doc, "本文采用「测量构造—效度检验—效应检验」的三阶段设计。第一阶段构造强度变量，"
              "第二阶段以人工编码为基准检验其构念效度，第三阶段将强度变量代入效应回归并与 ±1 对照。"
              "三阶段共享同一事件表与同一识别策略，确保差异仅来自测量。")

    heading(doc, "（二）数据来源与样本", 2)
    para(doc, "政策事件表来自 iMaPP 数据库，字段包括国家、年月、工具类别、方向（+1/0/−1）与动作描述。"
              "政策文本依据动作描述定位至央行公告、监管法规或新闻稿；执行强度代理包括监管检查记录、"
              "处罚案例与公开通报。结果变量包括信贷增速、银行风险指标（不良率、Z 值）与房价增速；中国样本的稳定性背景可参照《中国金融稳定报告》（中国人民银行，2024）[[pbc2024]]。"
              "样本策略为「先窄后宽」：先选取 5—10 个文件质量较好的国家、3 类工具（LTV、逆周期资本缓冲、"
              "资本要求）构造首版强度，验证通过后再扩展。")

    heading(doc, "（三）强度变量的构造", 2)
    para(doc, "第一步，参数抽取。对每条动作对应的政策文本，抽取四类信息：数值变化（如 LTV 上限由 90% 降至 80%）、"
              "覆盖范围（新房/全部住房/全部贷款）、例外与豁免条款、生效时间。抽取采用结构化提示词与大语言模型，"
              "并以人工标注的验证集评估抽取准确率。")
    para(doc, "第二步，维度赋分。参数幅度按百分点变化标准化至 [0,1] 区间；覆盖范围按受影响贷款份额赋权；"
              "约束力按「强制/建议」属性与执行记录赋分。三维相乘得到单条动作的强度分值。")
    para(doc, "第三步，合成与对齐。按「国家—年月—工具」将单条动作强度累加，并与 iMaPP 的 ±1 逐条匹配，"
              "形成「方向 + 强度」双列变量。")
    para(doc, "第四步，时变化。以执行强度代理（检查频次、处罚金额、通报次数）对约束力做年度调整，"
              "形成时变强度序列。")

    heading(doc, "（四）效度检验设计", 2)
    para(doc, "效度检验以三套人工编码为基准：Chari 等（2022）的 Broad Intensity Index（跨国、2—3 类工具）、"
              "印度 MaPPDI（单国、133 个动作、生命周期权重）、欧盟强度指数（28 国、借款人工具、三维编码）。"
              "在工具与年份重叠的子样本上计算自动强度与人工强度的 Pearson 与 Spearman 相关系数；"
              "按「文件含数值」与「编码者间 κ」两道门槛分组，检验相关系数的单调性（H2）；"
              "对分歧最大的 20 条动作进行人工复核，归类差异来源。")

    heading(doc, "（五）效应检验设计", 2)
    para(doc, "识别策略以监管事件为冲击，采用事件窗口与面板固定效应。基准模型为：")
    para(doc, "Y_it = α_i + γ_t + Σ_k β_k · Intensity_i,t−k + X_it'δ + ε_it，", cn=KAI, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    para(doc, "其中 Y_it 为信贷增速或银行风险，Intensity 为强度变量，k 为滞后阶数，X 为控制变量。"
              "为刻画动态效应，采用局部投影方法（Jordà，2005）[[jorda2005]]估计脉冲响应；为检验阈值（H4），"
              "采用门限回归（Hansen，1999）[[hansen1999]]并报告阈值置信区间；为检验工具族异质性（H3），分族估计并做"
              "Wald 检验。为区分「精度提升」与「样本重加权」两种机制，采用分解法：先在 ±1 变量上施加"
              "与强度变量相同的样本权重，比较系数差异的变化幅度。")

    heading(doc, "（六）稳健性检验", 2)
    para(doc, "稳健性检验包括：替代结果变量（房价、银行风险）、替代样本（仅文件质量高的国家）、"
              "替代强度口径（等权、生命周期权重、文本强度三套权重并置）、安慰剂检验（随机化事件时点）、"
              "以及事件前趋势检验。若结论在不同口径下保持方向一致，则测量改进的贡献得到支持。")

    heading(doc, "（七）技术路线与时间安排", 2)
    table(doc,
          ["阶段", "主要工作", "产出", "时间"],
          [["一", "样本与文本准备：事件子样本、工具分层、文件清单", "事件表、文本库", "第 1—2 月"],
           ["二", "强度构造：参数抽取、三维赋分、时变约束力", "强度变量 v1", "第 2—4 月"],
           ["三", "效度检验：三套基准、门槛分组、κ 估计、分歧复核", "效度报告", "第 4—5 月"],
           ["四", "效应检验：强度置换、分族、阈值、分解", "主结果表", "第 5—6 月"],
           ["五", "写作与公开：论文、数据与代码", "定稿", "第 6 月"]],
          widths=[1.2, 7.4, 3.8, 2.2])

    heading(doc, "（八）研究局限与风险应对", 2)
    para(doc, "第一，非英语国家的政策文本获取与语言处理是最大风险。应对策略为「先窄后宽」，"
              "并将覆盖偏差本身作为研究问题（覆盖率回归），而非假设覆盖完整。")
    para(doc, "第二，执行强度代理覆盖有限。应对策略为分层处理，缺失值标注「待接地」，不做强行插补，"
              "并在结论中限定适用范围。")
    para(doc, "第三，阈值估计的稳定性。应对策略为多候选阈值与 Bootstrap 置信区间，并报告阈值对样本的敏感性。")
    para(doc, "第四，结论可能「无显著变化」。但「无变化」本身构成效度证据——说明方向变量在该样本上"
              "足以代理强度，这同样是可发表的发现。")

    # ================= 六、AI4S 经验 =================
    heading(doc, "六、使用 AI4S 的阶段性经验总结", 1)

    heading(doc, "（一）研究流程的智能化重构", 2)
    para(doc, "本学期依次使用了三套多智能体系统：第三周的 review-gen（文献综述生成）、第四周的 gap-analysis"
              "（研究空白识别）与第五周的 proposal-gen（问题凝练与假设生成）。三套系统共享同一套纪律——"
              "唯一写入口、闸口必停、裁决留痕——但工作流由各自的方法论决定：review-gen 依据 LiRA 框架，"
              "gap-analysis 依据 Müller-Bloch 与 Kranz（2015）[[mullerbloch2015]]的空白识别框架，proposal-gen 则嫁接"
              "Sandberg 与 Alvesson（2011）[[sandberg2011]]的问题构造理论与 Co-Scientist（2026）[[gottweis2026]]的生成—评审—排序—演化循环。"
              "三者衔接为「检索 → 综述 → 空白 → 问题 → 假设」的完整链条。")

    heading(doc, "（二）五条经验", 2)
    para(doc, "第一，检索自动化必须准备备选通道。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "四源检索的覆盖差异显著：Google Scholar 覆盖最广但无摘要，Web of Science 期刊质量高但不返回"
              "被引与摘要，NBER 仅覆盖美国工作论文，arXiv 以预印本为主。更关键的是，arXiv 的 API 在运行中"
              "被网络按路径拦截，更换 IP 与 UA 均无效，最终依靠同主机的 OAI-PMH 通道才恢复数据获取。"
              "若检索脚本仅依赖单一接口，整个研究流程将停摆。这一经验指向一个一般性设计原则："
              "自动化流程的鲁棒性取决于冗余通道，而非单点优化。")
    para(doc, "第二，多智能体的产出必须带锚点，且锚点必须支撑命题。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "gap-analysis 要求每条研究空白指向文献池内的具体文献。初始实现中，锚点仅保证「主题相关」，"
              "核验阶段却发现至少 9 处错配：有的张冠李戴，有的将「主题相近」误作「命题支撑」，"
              "还有的归属错误（如将生命周期权重归于印度论文，实际出自 Meuleman 与 Vander Vennet，2020）[[meuleman2020]]。"
              "这促使本文修订锚点标准：锚点须能回答「哪一句原文支撑该陈述」，否则不构成有效锚点。"
              "该教训具有一般性——知识生产的可审计性依赖于「主张—证据」的逐句对应，而非主题层面的关联。")
    para(doc, "第三，AI 提供候选，判断不可委托。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "proposal-gen 以 Elo 锦标赛对 15 条假设排序。人工裁决与 Elo 排序在三分之二的条目上一致，"
              "但存在一处关键错位：排名第二的假设被排除，原因是其演化版本更强。若机械依据名次筛选，"
              "反而会遗漏更优假设。此外，三档判定对表述高度敏感：同一批候选、同一语料，两套独立核验在"
              "十分之二的条目上给出不同判定，差异均源于「原表述的强度」。这说明研究问题的措辞、"
              "假设的边界与空白的收窄，最终必须由研究者判断。")
    para(doc, "第四，AI 的「诚实」需要制度设计保障。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "系统中两项设计尤为关键：其一，检索接地要求生成时标注 [检索新增] 并由评审逐条核验真伪；"
              "其二，「先入表再用」的术语纪律，保证假设的可读性。但实际运行中两项纪律均出现偏差："
              "本次生成链的 [检索新增] 引用数为零（未真正执行外部检索），术语表覆盖率仅为 4/8。"
              "这说明纪律写入提示词并不足够，还需审计环节将其量化——否则「看似完成」与「实际完成」难以区分。")
    para(doc, "研究问题的「有趣性」标准（Davis，1971）[[davis1971]] 也提示：真正有价值的问题往往挑战"
              "受众的既有假设，而非仅仅填补空白。")
    para(doc, "第五，AI4S 对研究质量的实质影响。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "该流程将 181 条检索记录收敛为 25 篇纳入文献，将 20 条候选空白收敛为 1 个主研究空间，"
              "将 15 条假设收敛为 4 条可检验命题。更重要的是，它使开题报告写作之前即完成三项工作："
              "明确既有研究做了什么（综述）、明确尚缺什么（空白证据表）、明确自身假设可能错在何处"
              "（反方批评与可证伪预测）。就此而言，AI4S 的价值不在于替代研究判断，而在于迫使研究者"
              "将每一步判断显性化、留痕化与可复核化。")

    # ================= 七、参考文献（按引用顺序编号） =================
    order = _resolve_citations(doc)
    heading(doc, "七、参考文献", 1)
    _render_refs(doc, order)

    # ================= 附录 =================
    heading(doc, "附录一　主要检索式", 1)
    para(doc, "Web of Science：", cn=HEI, size=10.5, bold=True, indent=False)
    para(doc, "TS=(\"macroprudential\" OR \"macro-prudential\") AND TS=(\"intensity\" OR \"measurement\" OR "
              "\"index\" OR \"stance\" OR \"database\" OR \"iMaPP\") AND PY=2010-2026", cn=SONG, size=10.5, indent=False)
    para(doc, "Google Scholar：", cn=HEI, size=10.5, bold=True, indent=False, before=6)
    para(doc, "\"macroprudential policy\" intensity measurement index", cn=SONG, size=10.5, indent=False)
    para(doc, "NBER：", cn=HEI, size=10.5, bold=True, indent=False, before=6)
    para(doc, "\"macroprudential policy\"；\"macroprudential regulation\"；\"macroprudential tools\"", cn=SONG, size=10.5, indent=False)
    para(doc, "arXiv（OAI-PMH）：", cn=HEI, size=10.5, bold=True, indent=False, before=6)
    para(doc, "ListRecords, metadataPrefix=arXiv, set=econ / q-fin, from=2022-01-01", cn=SONG, size=10.5, indent=False)

    heading(doc, "附录二　核心术语表", 1)
    table(doc,
          ["术语", "解释"],
          [["政策强度（intensity）", "同一方向的政策动作对约束松紧的边际影响程度，区别于仅记录方向的编码"],
           ["衰减偏误（attenuation bias）", "自变量含经典测量误差时，回归系数依概率向零收缩的系统性偏差"],
           ["构念效度（construct validity）", "测量工具是否捕捉到目标构念的程度，此处指自动强度与人工编码的一致性"],
           ["约束力（bindingness）", "政策条款是否被实际执行、是否存在例外与豁免，决定文本规定与实际约束的差距"],
           ["覆盖范围（scope）", "政策约束所覆盖的贷款或机构比例，决定政策的实际影响面"],
           ["时变约束力", "约束力随执行力度（检查、处罚、通报）变化的属性"],
           ["工具族（instrument family）", "按约束对象划分的工具组，如借款人工具、资本类工具、流动性工具"],
           ["编码者间一致性（κ）", "多名编码者对同一动作判断的一致程度，用于衡量构念边界是否清晰"]],
          widths=[4.4, 10.2], size=10)

    out = r"C:\Users\ZhuanZ\Desktop\ai4s-portfolio\deliverables\w05\个人项目开题报告_王艺睿_126020204045.docx"
    doc.save(out)
    print("saved:", out)


if __name__ == "__main__":
    build()
