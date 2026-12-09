# -*- coding: utf-8 -*-
"""生成《个人项目开题报告》DOCX（王艺睿 / 126020204045）。

内容依据：W2 检索（181→25）、W3 综述、W4 gap 证据表、W5 proposal-gen 产出。
"""

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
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
    pf.space_before = Pt(12 if level == 1 else 8)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.5
    style_run(p.add_run(text), cn=HEI, size=size, bold=True)
    return p


def table(doc, header, rows, widths=None, size=10.5):
    t = doc.add_table(rows=1 + len(rows), cols=len(header))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    # 表头跨页重复
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader")
    th.set(qn("w:val"), "true")
    trPr.append(th)
    for j, h in enumerate(header):
        cell = t.rows[0].cells[j]
        cell.text = ""
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        style_run(p.add_run(h), cn=HEI, size=size, bold=True)
    for i, row in enumerate(rows, 1):
        for j, val in enumerate(row):
            cell = t.rows[i].cells[j]
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.2
            style_run(p.add_run(str(val)), cn=SONG, size=size)
    if widths:
        tbl = t._tbl
        tblPr = tbl.tblPr
        layout = OxmlElement("w:tblLayout")
        layout.set(qn("w:type"), "fixed")
        tblPr.append(layout)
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
    fld1 = OxmlElement("w:fldChar")
    fld1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    fld2 = OxmlElement("w:fldChar")
    fld2.set(qn("w:fldCharType"), "end")
    run._r.append(fld1)
    run._r.append(instr)
    run._r.append(fld2)
    style_run(run, cn=SONG, size=9)


def build():
    doc = Document()

    # 页面设置：A4，上下 2.54cm，左右 3.17cm
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.54)
    sec.bottom_margin = Cm(2.54)
    sec.left_margin = Cm(3.17)
    sec.right_margin = Cm(3.17)
    sec.different_first_page_header_footer = True
    add_page_number_footer(sec)

    # 默认正文样式
    normal = doc.styles["Normal"]
    normal.font.name = EN
    normal.font.size = Pt(12)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), SONG)

    # ---------------- 封面 ----------------
    for _ in range(4):
        para(doc, "", indent=False)
    para(doc, "人工智能大模型应用（2026 秋季）", cn=HEI, size=14,
         align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    para(doc, "", indent=False)
    para(doc, "个人项目开题报告", cn=HEI, size=26, bold=True,
         align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, before=6, after=6)
    para(doc, "", indent=False)
    para(doc, "宏观审慎政策的强度测量：", cn=HEI, size=16,
         align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    para(doc, "从二元编码到可对齐的自动强度变量", cn=HEI, size=16,
         align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    for _ in range(6):
        para(doc, "", indent=False)
    para(doc, "姓　　名：王艺睿", cn=SONG, size=14,
         align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    para(doc, "学　　号：126020204045", cn=SONG, size=14,
         align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    para(doc, "研究方向：宏观审慎政策与金融监管", cn=SONG, size=14,
         align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    for _ in range(4):
        para(doc, "", indent=False)
    para(doc, "2026 年 12 月", cn=SONG, size=14,
         align=WD_ALIGN_PARAGRAPH.CENTER, indent=False)
    doc.add_page_break()

    # ---------------- 摘要 ----------------
    heading(doc, "摘　要", 1)
    para(doc, "宏观审慎政策的效应评估依赖对政策力度的精确测量。现有跨国数据库 iMaPP 将政策动作编码为"
              "+1/0/−1，只记录方向，不记录力度：贷款价值比（LTV）上限从 90% 压到 85% 与压到 60%，"
              "在编码中同为 +1。这种测量方式会带来衰减偏误，并使不同工具族的效应不可比。本文以 iMaPP 的"
              "逐条动作事件表为基础，提出一套覆盖全部 17 类工具、跨国可比、且能与 iMaPP 逐条对齐的强度变量构造方案："
              "将单条动作分解为幅度、覆盖面与时变约束力三个维度，用政策文件与执行强度代理进行自动抽取，"
              "并以 Chari 等（2022）、印度 MaPPDI 与欧盟 2024 强度指数三套人工编码为效度基准。"
              "研究拟回答三个问题：强度如何构造；自动强度在什么条件下与人工基准一致；强度置换后政策效应的估计如何变化。"
              "本文同时报告了使用多智能体系统（review-gen、gap-analysis、proposal-gen）完成检索、综述、"
              "研究空白识别与假设生成的过程与经验。")
    para(doc, "关键词：宏观审慎政策；政策强度；测量误差；iMaPP；大语言模型", cn=SONG, size=12, bold=True, indent=False)

    # ---------------- 一、选题背景 ----------------
    heading(doc, "一、选题背景", 1)
    para(doc, "2008 年全球金融危机之后，宏观审慎政策从边缘工具上升为金融稳定的主要政策支柱。"
              "各国央行与监管机构广泛使用逆周期资本缓冲、贷款价值比（LTV）与债务收入比（DTI）上限、"
              "流动性要求等工具，试图抑制系统性风险的顺周期积累。评估这些政策是否有效，"
              "前提是能够测量政策立场的变化——政策是收紧了还是放松了，收紧了多大幅度，影响了多大范围的信贷。")
    para(doc, "目前跨国研究中最常用的数据库是国际货币基金组织的 iMaPP（Integrated Macroprudential Policy）"
              "数据库。它覆盖 134 个国家、1990 年至今，将 17 类宏观审慎工具的政策动作编码为 +1（收紧）、"
              "0（不变）、−1（放松），并记录每条动作的简要描述。这一编码的优点是覆盖广、跨国可比、可持续更新；"
              "它的局限同样明显：只记录方向，不记录力度。")
    para(doc, "测量力度的缺失不是无关紧要的技术细节。如果真实的自变量是强度，而回归中使用的是方向变量，"
              "那么方向变量就是强度的有噪声代理，经典测量误差会使系数被系统性压向零，即衰减偏误。"
              "这意味着现有文献可能系统性低估宏观审慎政策的效应；反过来，如果强度效应存在非线性（阈值），"
              "方向变量只能估计平均效应，也会掩盖政策在什么条件下真正起作用。")
    para(doc, "近年来已有学者尝试测量强度。Chari、Dilts-Stedman 与 Forbes（2022）构造了跨国的 Broad Intensity Index，"
              "但只覆盖逆周期资本缓冲与 LTV 等 2—3 类工具，其余工具仍只能用 ±1。印度学者从央行通告出发"
              "建立了 MaPPDI 数据库并构造生命周期加权的 IMaPPII 指数（2026）；欧盟团队用范围、量化阈值与"
              "法律可执行性三个维度构造了 28 国的强度指数（2024）。这些工作证明了「强度重要」，"
              "但它们或局限于少数工具，或局限于单国/单区域，且都依赖人工编码，难以复制到 100 多个国家。")
    para(doc, "本文的选题正落在这一空隙上：能否用政策文件自动构造一套覆盖全部工具、跨国可比、"
              "且能与 iMaPP 逐条对齐的强度变量？这套强度与现有人工编码的一致性边界在哪里？"
              "把 ±1 换成强度之后，我们对宏观审慎政策效应的判断会怎样改变？")

    # ---------------- 二、文献综述 ----------------
    heading(doc, "二、文献综述", 1)
    heading(doc, "（一）文献检索", 2)
    para(doc, "本研究的文献检索围绕三个概念展开：宏观审慎政策、强度/测量、跨国比较。检索使用四个来源："
              "Google Scholar（经 SerpAPI 接口）、Web of Science Starter API、NBER 工作论文公开接口，"
              "以及 arXiv。检索式以 Web of Science 的主题检索语法为基准，例如："
              "TS=(\"macroprudential\" OR \"macro-prudential\") AND TS=(\"intensity\" OR \"measurement\" "
              "OR \"index\" OR \"stance\" OR \"database\" OR \"iMaPP\") AND PY=2010-2026。", indent=True)
    para(doc, "检索过程遇到一个值得记录的工程问题：arXiv 的 API 路径在当前网络环境下被中间层按 URL 规则拦截"
              "（返回 403，且响应不含 Cloudflare 特征头；而同一主机的网页与 OAI-PMH 通道均正常）。"
              "换出口 IP、更换 User-Agent、补全浏览器请求头均无效。最终改用 arXiv 官方的 OAI-PMH 批量协议，"
              "按分类（econ、q-fin）与日期拉取元数据，再在本地按关键词过滤，扫描约 26,000 条记录后获得 47 条相关记录。"
              "这一经历说明：文献检索的可靠性不仅取决于检索式，也取决于数据通道的备选方案。", indent=True)
    para(doc, "四个来源去重后共得 181 条记录。随后进行两轮筛选：第一轮按题名判断，得到拟纳入 19 条、"
              "待定 93 条、拟排除 69 条；第二轮对 93 条待定记录逐条阅读摘要与题名重新判定，"
              "净增 6 条纳入，最终得到拟纳入 25 篇、待定 7 篇、拟排除 149 篇。", indent=True)
    table(doc,
          ["来源", "原始记录", "去重后", "说明"],
          [["Google Scholar", "60", "55", "只有标题与片段，无摘要"],
           ["Web of Science", "50", "50", "库内共 405 条，取前 50"],
           ["NBER", "45", "42", "3 条与 Scholar 重复"],
           ["arXiv（OAI 通道）", "47", "31", "扫描 26,000 条后按关键词命中"],
           ["合计", "202", "181", "拟纳入 25 / 待定 7 / 排除 149"]],
          widths=[3.6, 2.4, 2.0, 6.6])
    para(doc, "", indent=False)

    heading(doc, "（二）文献综述：四条测量路线", 2)
    para(doc, "梳理 25 篇纳入文献，宏观审慎政策的测量可以归纳为四条路线，每条路线在「覆盖范围」与「测量精度」"
              "之间做了不同的取舍。", indent=True)

    para(doc, "1. 二元累加路线。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "iMaPP（Alam 等，2019）将每条政策动作记为 ±1，按国家—时间累加，形成「广度」（extensity）指数。"
              "该路线的优势是覆盖 134 个国家、17 类工具、时间跨度长；缺点是只反映「动作次数×方向」，"
              "不反映力度。一篇汇总 58 项研究、6,000 多个估计的元分析（Araujo 等，2020）显示，"
              "现有估计在量级上差异极大，测量口径被认为是分歧来源之一。")

    para(doc, "2. 生命周期赋权路线。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "印度 MaPPDI 数据库（Devi 与 Bardhan，2026）从印度储备银行通告与 IMF 年度调查出发，"
              "记录 133 个政策动作、14 类工具、2004—2025 年，并按工具生命周期阶段赋权：首次引入 +1、"
              "水平调整 ±0.25、范围变化 ±0.10、维持不变 +0.05、退出时归零。该路线把「引入」与「微调」区分开，"
              "但权重是研究者按理论预设的固定值，不随政策文件的内容变化。")

    para(doc, "3. 多维强度指数路线。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "欧盟团队（2024）对 28 个经济体、2003—2019 年的借款人工具构造强度指数，"
              "维度包括政策范围（scope）、量化阈值与法律可执行性（legal enforceability），"
              "并同时记录公告日与生效日。其核心结论是：使用强度指数时，借款人工具对信贷的效果"
              "约为 ±1 指数的两倍。这直接说明忽略强度会系统性低估政策效应。")

    para(doc, "4. 模型与叙事路线。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "欧洲央行（2024）用 89 家银行、19 个经济体的半结构模型，以「距离尾部」（distance-to-tail）"
              "测度政策立场；克罗地亚（2024）用分位回归评估政策立场的收益与成本；罗马尼亚（2025）"
              "把 LTV 与逆周期资本缓冲纳入带滞后预期的前瞻规则；另有研究用叙事法（narrative approach）"
              "从法律储备金要求的原始文件中识别外生政策冲击（2020）。这类方法识别更干净，但依赖模型设定或人工阅读。")

    para(doc, "除四条主线外，还有两类相关工作：一类是「能力指数」，如对 46 个经济体构造部署宏观审慎政策的能力指数"
              "（2016）；另一类是工具分类研究，如用全球宏观审慎工具调查（GMPI）区分借款人工具与贷款人工具（2022）。"
              "它们测的不是强度，而是「有没有工具、用没用」。", indent=True)

    heading(doc, "（三）研究空白分析", 2)
    para(doc, "为系统识别研究空白，本研究采用「抽取—核验—侦察」的识别链：先从 25 篇文献的逐篇笔记、"
              "综述终稿与文献池三层语料中抽取候选空白（共 20 条），再逐条核验其真伪（池内回扫 + 池外检索），"
              "最后做可行性侦察。核验采用三档判定：伪空白（已有反例）、相邻（有最近邻但存在差异）、"
              "候选真空白（未命中近似工作）。", indent=True)
    para(doc, "结果是：20 条候选中，伪空白 3 条、相邻 16 条、存疑 1 条、候选真空白 0 条。这一结果本身说明"
              "「宏观审慎政策测量」已是一个活跃领域，简单宣称「没人测过强度」会被反例直接推翻。"
              "例如「跨国层面没有强度变量」这一候选，其反例就在文献池内：Chari 等（2022）的 Broad Intensity Index "
              "已经是跨国强度指数，只是只覆盖 2—3 类工具。", indent=True)
    para(doc, "真正站得住的空间是收窄之后的两个单元：", indent=True)
    para(doc, "（1）覆盖全部 17 类工具、跨国、且与 iMaPP 的逐条动作对齐的强度变量——现有强度指数都只覆盖部分工具，"
              "其余工具仍是 ±1；", indent=True)
    para(doc, "（2）用大语言模型从政策文件中抽取「参数级幅度」（阈值变化多少、覆盖哪些贷款、有无例外、约束力强弱），"
              "并以现有人工编码为效度基准——现有文本工作多用于方向分类或影子银行监管，尚未用于宏观审慎强度的参数级抽取。", indent=True)
    para(doc, "此外还有两个附属单元：测量路线之间的同数据对照（±1、生命周期权重、多维强度、模型法从未在同一数据上比较），"
              "以及跨工具可比性与权重敏感性。本文以第一个单元为主 gap，其余作为后续章节。", indent=True)

    # ---------------- 三、研究目标与研究假设 ----------------
    heading(doc, "三、研究目标与研究假设", 1)
    heading(doc, "（一）研究目标", 2)
    para(doc, "第一，构造一套覆盖全部 17 类工具、跨国可比、可与 iMaPP 逐条对齐的强度变量，"
              "并公开数据与代码，使其可被后续研究直接替换 ±1 变量。", indent=True)
    para(doc, "第二，界定自动强度测量的效度边界：在什么文件条件、什么编码质量下，自动抽取的强度与人工编码一致。", indent=True)
    para(doc, "第三，检验强度置换对政策效应估计的影响，区分「测量精度提升」与「样本重加权」两种机制。", indent=True)

    heading(doc, "（二）研究问题", 2)
    para(doc, "问题一：如何把 iMaPP 的逐条政策动作映射成强度变量？不同工具族（数量型、价格型、借款人型）的强度"
              "如何换算到同一尺度，换算的等价锚点从哪里来？", indent=True)
    para(doc, "问题二：在什么条件下，用政策文件自动构造的强度与现有人工强度指数一致？不一致时，"
              "差异来自工具定义、文件粒度还是编码规则？", indent=True)
    para(doc, "问题三：把 ±1 换成强度变量后，宏观审慎政策对信贷增长与银行风险的影响估计会怎样变化？"
              "变化是来自测量精度的提升，还是来自被强度重新加权的国家与时期？", indent=True)

    heading(doc, "（三）研究假设", 2)
    table(doc,
          ["编号", "假设", "可证伪预测"],
          [["H1", "单条政策的强度可分解为「幅度 × 覆盖面 × 时变约束力」三个维度；约束力不是常数，"
                  "随执行力度（检查、处罚、公开通报）变化。三维时变强度对信贷的解释力优于固定权重与单维加权。",
            "若时变版本的样本外拟合不优于固定权重版（ΔAIC<0），或约束力系数不显著，则不成立。"],
           ["H2", "自动强度与人工基准的一致性由两道门槛决定：政策文件含可抽取的数值参数，且人工编码者之间"
                  "一致性高（κ>0.6）。两道门槛都过的工具相关系数高于 0.7，只过一道的在 0.4—0.7，都不过的低于 0.4。",
            "若按门槛分组后相关系数无单调差异，则不成立。"],
           ["H3", "强度效应按工具族分化：借款人型工具（LTV、DTI）的强度效应强于资本类工具；"
                  "±1 的加总会掩盖族间差异。",
            "若族间系数差异的 Wald 检验不显著（p>0.05），则不成立。"],
           ["H4", "强度效应存在阈值：小幅收紧被银行资本与流动性缓冲吸收，超过阈值才触发资产负债表调整；"
                  "±1 只能估计平均效应。",
            "若门限回归的阈值不显著，或阈值以下系数仍显著，则不成立。"]],
          widths=[1.2, 8.2, 5.2])

    # ---------------- 四、创新点 ----------------
    heading(doc, "四、创新点", 1)
    para(doc, "第一，测量对象的推进。已有强度指数测量的是「动作类型」（引入、调整、范围变化），本文测量的是"
              "「参数级幅度」：LTV 上限下调了多少个百分点、覆盖哪些贷款、有无例外条款、约束力强弱如何随时间变化。"
              "这把测量从「动作计数」推进到「约束强度」。", indent=True)
    para(doc, "第二，方法上的贡献是效度边界而非又做一个指数。本文不主张自动强度优于人工编码，而是给出"
              "「在什么条件下可以替代」的门槛（文件含数值、编码者一致），并用两套现成的人工编码做基准。"
              "这使自动测量从「黑箱」变成「可审计的工具」。", indent=True)
    para(doc, "第三，数据接口的对齐。多数强度指数自成一套工具分类，无法直接替换跨国研究中的 ±1；"
              "本文以 iMaPP 的逐条动作为锚，产出可按「国家—年月—工具」匹配的强度变量，可直接用于既有面板。", indent=True)
    para(doc, "第四，证据的三角验证。同时用 Chari 等（2022）的 Broad Intensity Index、印度 MaPPDI（133 个动作）"
              "与欧盟 28 国指数三套独立的人工编码做效度检验，减少单一基准的偏差。", indent=True)

    # ---------------- 五、研究方法与技术路线 ----------------
    heading(doc, "五、研究方法与技术路线", 1)
    heading(doc, "（一）数据来源", 2)
    para(doc, "政策事件表来自 iMaPP 数据库，包含国家、年月、工具类别、方向（+1/0/−1）与动作描述。"
              "政策文件按动作描述定位到央行公告、监管法规或新闻稿；执行强度代理包括监管检查记录、"
              "处罚案例与公开通报（覆盖有限，需逐国确认）。结果变量包括信贷增速、银行风险指标与房价。", indent=True)

    heading(doc, "（二）强度构造", 2)
    para(doc, "第一步，参数抽取：从每条动作对应的文件中抽取数值变化（如 LTV 上限从 90% 降至 80%）、"
              "覆盖范围（新房/全部住房/全部贷款）、例外条款与生效时间。第二步，维度赋分："
              "幅度按百分点变化标准化；覆盖面按受影响贷款份额赋权；约束力按「强制/建议」与执行记录赋分。"
              "第三步，合成：三维相乘得到单条动作强度，按国家—工具逐条累加。第四步，时变化："
              "用执行强度代理对约束力做年度调整。", indent=True)

    heading(doc, "（三）效度检验", 2)
    para(doc, "以 Chari 等（2022）、MaPPDI 与欧盟指数为基准，在工具与年份重叠的子样本上计算"
              "自动强度与人工强度的相关系数；按「文件含数值」「编码者间 κ」两道门槛分组，检验相关系数的单调性；"
              "对分歧最大的 20 条动作做人工复核，判断分歧来源（工具定义、文件粒度、编码规则）。", indent=True)

    heading(doc, "（四）效应检验", 2)
    para(doc, "以监管事件为冲击，采用事件窗口与面板固定效应；比较 ±1 与强度变量的系数，并用分解法"
              "区分「精度提升」与「重加权」两种机制；分工具族估计（H3）；用门限回归检验非线性（H4）；"
              "以事件前趋势、安慰剂检验与替换结果变量做稳健性。", indent=True)

    heading(doc, "（五）技术路线与时间安排", 2)
    table(doc,
          ["阶段", "内容", "产出", "时间"],
          [["一", "样本与文件准备：iMaPP 事件子样本、按工具族分层、确定起始国家", "事件表、文件清单", "第 1—2 月"],
           ["二", "强度构造：参数抽取、三维赋分、时变约束力", "强度变量 v1", "第 2—4 月"],
           ["三", "效度检验：三套基准对齐、门槛分组、κ 估计", "效度报告", "第 4—5 月"],
           ["四", "效应检验：强度置换、分族、阈值、分解", "主结果表", "第 5—6 月"],
           ["五", "写作与公开：论文、数据与代码", "定稿", "第 6 月"]],
          widths=[1.2, 7.4, 3.8, 2.2])

    heading(doc, "（六）风险与应对", 2)
    para(doc, "最大风险是非英语国家的政策文件获取与语言处理。应对：先做 5—10 个文件质量较好的国家，"
              "把「覆盖偏差」本身作为研究问题的一部分（覆盖率回归），而不是假装覆盖完整。"
              "第二个风险是执行强度代理覆盖有限。应对：分层处理，缺失的标「待接地」，不强行插补。"
              "第三个风险是阈值估计不稳定。应对：多候选阈值与 Bootstrap 置信区间。"
              "第四个风险是结论可能「没有变化」——但「没有变化」本身是效度证据，可以写。", indent=True)

    # ---------------- 六、AI4S 经验总结 ----------------
    heading(doc, "六、使用 AI4S 的阶段性经验总结", 1)
    para(doc, "本学期我依次使用了三套多智能体系统：第三周的 review-gen（文献综述生成）、"
              "第四周的 gap-analysis（研究空白识别）、第五周的 proposal-gen（问题凝练与假设生成）。"
              "它们串成一条链：检索 → 综述 → 空白 → 问题 → 假设。以下是我认为最值得记录的几点经验。", indent=True)

    para(doc, "第一，检索自动化必须准备备选通道。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "四个来源中，Google Scholar 覆盖最广但没有摘要，Web of Science 期刊质量高但不返回被引与摘要，"
              "NBER 只覆盖美国工作论文，arXiv 以预印本为主。更关键的是，arXiv 的 API 在某次运行中被网络按路径拦截，"
              "换 IP、换 UA 都无效，最后靠同主机的 OAI-PMH 通道才拿到数据。如果检索脚本只依赖一个接口，"
              "整个流程就会停摆。", indent=True)

    para(doc, "第二，多智能体的产出必须带锚点，而且锚点必须能支撑命题。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "gap-analysis 系统要求每条研究空白都指向文献池内的具体文献（锚点）。我最初以为「有锚点」就够了，"
              "但核验阶段发现至少 9 处锚点错配：有的是张冠李戴，有的是把「主题相近」当成了「命题支撑」，"
              "还有的是归属错误（如把生命周期权重归给印度论文，实际上出自 Meuleman 与 Vander Vennet 2020）。"
              "这让我改了一条规则：锚点要能回答「哪一句原文支撑了这个陈述」，答不上来就不算锚点。", indent=True)

    para(doc, "第三，AI 给候选，判断不可委托。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "proposal-gen 用 Elo 锦标赛给 15 条假设排序。我的裁决与 Elo 有 2/3 一致，但有一处关键错位："
              "排名第二的 H1.3 被我排除，原因是它的演化版 H1.3e 更强。如果机械按名次选，反而会选错。"
              "另一件事是三档判定对表述极其敏感：同一批候选、同一语料，两套独立核验在 2/10 条上给出了不同判定，"
              "差异全在「原表述说得有多满」。所以研究问题的措辞、假设的边界，最终必须由人来定。", indent=True)

    para(doc, "第四，AI 的「诚实」需要制度设计来保证。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "系统里有两个设计让我印象很深：一是检索接地要求生成时标注 [检索新增] 并由评审逐条核验真伪；"
              "二是「先入表再用」的术语纪律，保证读者能看懂每条假设。但实际运行时这两条都出过问题："
              "本次生成链的 [检索新增] 引用数为零（没有真正做外部检索），术语表覆盖率只有 4/8。"
              "这说明纪律写在 prompt 里还不够，还需要审计环节把它们量化出来，否则「看起来完成了」和「真的完成了」是一回事。", indent=True)

    para(doc, "第五，AI4S 对研究本身的直接帮助。", cn=HEI, size=12, bold=True, indent=False, before=6, after=2)
    para(doc, "这套流程帮我把 181 条检索记录收敛到 25 篇纳入文献，把 20 条候选空白收敛到 1 个主 gap，"
              "把 15 条假设收敛到 4 条可检验的命题。更重要的是，它让我在写开题报告之前就完成了三件事："
              "知道别人做了什么（综述）、知道还缺什么（空白证据表）、知道自己的假设可能错在哪里（反方批评与可证伪预测）。"
              "这是我认为 AI4S 最有价值的地方：不是替我做研究，而是逼我把每一步的判断都写下来、留下来、可复核。", indent=True)

    # ---------------- 七、文献列表 ----------------
    heading(doc, "七、文献列表", 1)
    refs = [
        "Alam, M., Alter, A., Eiseman, J., Gelos, G., Kang, H., Narita, M., Nier, E., & Wang, N. (2019). "
        "Digging Deeper—Evidence on the Effects of Macroprudential Policies from a New Database. IMF Working Paper No. 19/66.",
        "Araujo, J., Patnam, M., Popescu, A., Valencia, F., & Yao, W. (2020). Effects of Macroprudential Policy: "
        "Evidence from over 6,000 Estimates. IMF Working Paper No. 20/67.",
        "Chari, A., Dilts-Stedman, K., & Forbes, K. (2022). Spillovers at the Extremes: The Macroprudential Stance "
        "and Vulnerability to the Global Financial Cycle. Journal of International Economics, 136, 103582.",
        "Devi, V., & Bardhan, S. (2026). Macroprudential Policy Actions for India: Construction of Database and "
        "Intensity Based Index. Economic Change and Restructuring, 59, 148.",
        "Eller, M., Martin, R., Schuberth, H., & Vashold, L. (2020). Macroprudential Policies in CESEE—An "
        "Intensity-Adjusted Approach. Focus on European Economic Integration, Q2/20, 65–81.",
        "Meuleman, E., & Vander Vennet, R. (2020). Macroprudential Policy and Bank Risk. Journal of Financial "
        "Stability, 47, 100724.",
        "Rojas, D., Vegh, C. A., & Vuletin, G. (2020). The Macroeconomic Effects of Macroprudential Policy: "
        "Evidence from a Narrative Approach. NBER Working Paper No. 27687.",
        "Acharya, V. V., Bergant, K., Crosignani, M., Eisert, T., & McCann, F. (2020). The Anatomy of the "
        "Transmission of Macroprudential Policies. NBER Working Paper No. 27512.",
        "European Central Bank. (2024). Measuring the Macroprudential Policy Stance in the Euro Area with a "
        "Semi-Structural Model. ECB Working Paper.",
        "ESRB. (2024). Assessing the Effects of Borrower-Based Macroprudential Policy on Credit in the EU Using "
        "Intensity-Based Indices. Journal of International Money and Finance.",
        "Sandberg, J., & Alvesson, M. (2011). Ways of Constructing Research Questions: Gap-Spotting or "
        "Problematization? Organization, 18(1), 23–44.",
        "Gottweis, J., et al. (2026). Accelerating Scientific Discovery with Co-Scientist. Nature, 655(8122), 487–496.",
        "Müller-Bloch, C., & Kranz, J. (2015). A Framework for Rigorously Identifying Research Gaps in "
        "Qualitative Literature Reviews. ICIS 2015 Proceedings.",
        "Snyder, H. (2019). Literature Review as a Research Methodology: An Overview and Guidelines. "
        "Journal of Business Research, 104, 333–339.",
    ]
    for i, r in enumerate(refs, 1):
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.line_spacing = 1.3
        pf.space_after = Pt(4)
        pf.left_indent = Pt(0)
        pf.first_line_indent = Pt(-24)
        pf.left_indent = Pt(24)
        style_run(p.add_run(f"[{i}] "), cn=SONG, size=10.5)
        style_run(p.add_run(r), cn=SONG, size=10.5)

    # ---------------- 附录：检索式 ----------------
    heading(doc, "附录：主要检索式", 1)
    para(doc, "Web of Science：", cn=HEI, size=10.5, bold=True, indent=False)
    para(doc, "TS=(\"macroprudential\" OR \"macro-prudential\") AND TS=(\"intensity\" OR \"measurement\" OR "
              "\"index\" OR \"stance\" OR \"database\" OR \"iMaPP\") AND PY=2010-2026", cn=SONG, size=10.5, indent=False)
    para(doc, "Google Scholar：", cn=HEI, size=10.5, bold=True, indent=False, before=6)
    para(doc, "\"macroprudential policy\" intensity measurement index", cn=SONG, size=10.5, indent=False)
    para(doc, "NBER：", cn=HEI, size=10.5, bold=True, indent=False, before=6)
    para(doc, "\"macroprudential policy\"；\"macroprudential regulation\"；\"macroprudential tools\"", cn=SONG, size=10.5, indent=False)

    out = r"C:\Users\ZhuanZ\Desktop\ai4s-portfolio\deliverables\w05\个人项目开题报告_王艺睿_126020204045.docx"
    doc.save(out)
    print("saved:", out)


if __name__ == "__main__":
    build()
