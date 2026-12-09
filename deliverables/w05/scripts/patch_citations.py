# -*- coding: utf-8 -*-
"""给开题报告脚本加正文引用标注（顺序编码制）并重排参考文献。"""
import re
from pathlib import Path

p = Path(r"C:\Users\ZhuanZ\Desktop\ai4s-portfolio\deliverables\w05\scripts\make_proposal_docx.py")
s = p.read_text(encoding="utf-8")

pairs = [
    ("目前跨国研究中最广泛使用的数据库是国际货币基金组织的 iMaPP 数据库。",
     "目前跨国研究中最广泛使用的数据库是国际货币基金组织的 iMaPP 数据库[[alam2019]]。"),
    ("以 iMaPP（Alam 等，2019）为代表，将每条动作记为 ±1",
     "以 iMaPP（Alam 等，2019）[[alam2019]] 为代表，将每条动作记为 ±1"),
    ("Cerutti 等（2017）利用 119 个国家的数据发现",
     "Cerutti 等（2017）[[cerutti2017]] 利用 119 个国家的数据发现"),
    ("Akinci 与 Olmstead-Rumsey（2018）区分价格型与数量型工具",
     "Akinci 与 Olmstead-Rumsey（2018）[[akinci2018]] 区分价格型与数量型工具"),
    ("Bruno 等（2017）在 12 个亚太经济体的样本上",
     "Bruno 等（2017）[[bruno2017]] 在 12 个亚太经济体的样本上"),
    ("Richter 等（2019）则从成本角度指出",
     "Richter 等（2019）[[richter2019]] 则从成本角度指出"),
    ("Araujo 等（2020）汇总 58 项研究",
     "Araujo 等（2020）[[araujo2020]] 汇总 58 项研究"),
    ("Chari 等（2022）的 Broad Intensity Index ",
     "Chari 等（2022）[[chari2022]] 的 Broad Intensity Index "),
    ("（Devi 与 Bardhan，2026）",
     "（Devi 与 Bardhan，2026）[[devi2026]]"),
    ("以欧盟团队（2024）为代表。",
     "以欧盟团队（2024）[[esrb2024]] 为代表。"),
    ("欧洲央行（2024）以 89 家银行、19 个经济体的距离尾部",
     "欧洲央行（2024）[[ecb2024]] 以 89 家银行、19 个经济体的距离尾部"),
    ("克罗地亚（2024）以分位回归评估政策立场的收益与成本；"
     "罗马尼亚（2025）将 LTV 与逆周期资本缓冲纳入带滞后预期的前瞻规则。",
     "克罗地亚（2024）[[croatia2024]] 以分位回归评估政策立场的收益与成本。"),
    ("叙事路线则以 Rojas 等（2020）",
     "叙事路线则以 Rojas 等（2020）[[rojas2020]]"),
    ("（Gentzkow 等，2019）",
     "（Gentzkow 等，2019）[[gentzkow2019]]"),
    ("（Hassan 等，2019）",
     "（Hassan 等，2019）[[hassan2019]]"),
    ("（Hansen 与 McMahon，2016）",
     "（Hansen 与 McMahon，2016）[[hansen2016]]"),
    ("如以文本与机器学习方法度量影子银行监管强度。",
     "如以文本与机器学习方法度量影子银行监管强度（Sun 等，2024）[[sun2024]]。"),
    ("Müller-Bloch 与 Kranz（2015）",
     "Müller-Bloch 与 Kranz（2015）[[mullerbloch2015]]"),
    ("Sandberg 与 Alvesson（2011）",
     "Sandberg 与 Alvesson（2011）[[sandberg2011]]"),
    ("Co-Scientist（2026）",
     "Co-Scientist（2026）[[gottweis2026]]"),
    ("（Jordà，2005）",
     "（Jordà，2005）[[jorda2005]]"),
    ("（Hansen，1999）",
     "（Hansen，1999）[[hansen1999]]"),
    ("Meuleman 与 Vander Vennet，2020）",
     "Meuleman 与 Vander Vennet，2020）[[meuleman2020]]"),
    ("本文的文献检索遵循系统性综述的可复现原则",
     "本文的文献检索遵循系统性综述的可复现原则（Snyder，2019）[[snyder2019]]"),
    ("将 17 类宏观审慎工具的政策动作编码为 +1（收紧）",
     "将 17 类宏观审慎工具（分类可追溯至早期工具清单研究，Lim 等，2011）[[lim2011]] "
     "的政策动作编码为 +1（收紧）"),
    ("Richter 等（2019）[[richter2019]] 则从成本角度指出",
     "Acharya 等（2020）[[acharya2020]] 利用贷款级数据拆解 LTV 与 LTI 的传导机制，"
     "发现信用收缩集中于被直接约束的贷款；Cizel 等（2019）[[cizel2019]] 则发现"
     "宏观审慎政策会引发跨部门替代——银行信贷受约束后，非银信贷上升。"
     "Richter 等（2019）[[richter2019]] 则从成本角度指出"),
    ("叙事路线则以 Rojas 等（2020）[[rojas2020]] 为代表",
     "此外，政策泄漏（Bengui 与 Bianchi，2018）[[bengui2018]] 会削弱强度测量的解释力；"
     "Meuleman 与 Vander Vennet（2022）[[meuleman2022]] 则将强度加权指数与货币政策立场交互，"
     "发现两类政策相互强化。叙事路线则以 Rojas 等（2020）[[rojas2020]] 为代表"),
    ("其贡献在于区分了",
     "CESEE 研究（Eller 等，2020）[[eller2020]] 对 11 国 1997—2018 年构造强度调整指数，"
     "并以三种日期口径做稳健性检验。其贡献在于区分了"),
    ("第五，AI4S 对研究质量的实质影响。",
     "研究问题的「有趣性」标准（Davis，1971）[[davis1971]] 也提示：真正有价值的问题往往挑战"
     "受众的既有假设，而非仅仅填补空白。\n    para(doc, \"第五，AI4S 对研究质量的实质影响。"),
    ("结果变量包括信贷增速、银行风险指标（不良率、Z 值）与房价增速。",
     "结果变量包括信贷增速、银行风险指标（不良率、Z 值）与房价增速；中国样本的稳定性背景"
     "可参照《中国金融稳定报告》（中国人民银行，2024）[[pbc2024]]。"),
]

for old, new in pairs:
    if old not in s:
        print("NOT FOUND:", old[:50])
    s = s.replace(old, new)

# 替换参考文献区块
start = s.index("    # ================= 七、参考文献 =================")
end = s.index("    # ================= 附录 =================")
s = s[:start] + '''    # ================= 七、参考文献（按引用顺序编号） =================
    order = _resolve_citations(doc)
    heading(doc, "七、参考文献", 1)
    _render_refs(doc, order)

''' + s[end:]

# 插入 REFS 与工具函数
helper = '''
import re as _re

CITE_RE = _re.compile(r"\\[\\[([a-z0-9_,]+)\\]\\]")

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

'''
anchor = "def build():"
s = s.replace(anchor, helper + "\n" + anchor, 1)

p.write_text(s, encoding="utf-8")
print("patched")
