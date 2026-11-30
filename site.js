/* 页面渲染脚本：读取 content.js 里的数据生成导航、页脚和各页内容。一般不需要改这个文件。 */
(function () {
    const NAV = [
        { href: "index.html", text: "首页" },
        { href: "journey.html", text: "项目之旅" },
        { href: "toolstack.html", text: "工具栈" },
        { href: "outputs.html", text: "阶段成果" },
        { href: "reflection.html", text: "反思与方法论" },
    ];
    const STATUS = { done: ["done", "已完成"], wip: ["wip", "进行中"], todo: ["todo", "未开始"] };

    const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
    const isPh = (s) => String(s ?? "").startsWith("待填写");
    const txt = (s) => (isPh(s) ? `<span class="placeholder">${esc(s)}</span>` : esc(s));
    const badge = (st) => { const [c, t] = STATUS[st] || STATUS.todo; return `<span class="badge ${c}">${t}</span>`; };
    const ext = (u) => (/^https?:/.test(u) ? ' target="_blank" rel="noopener"' : "");
    const link = (l) => l.url
        ? `<li><a href="${esc(l.url)}"${ext(l.url)}>${esc(l.text)} →</a></li>`
        : `<li class="empty">${esc(l.text)}（待上传）</li>`;
    const head = (eyebrow, title, sub) => `
<header class="page-head bleed">
  <div class="eyebrow">${eyebrow}</div>
  <h1 class="page-title">${title}</h1>
  <p class="page-subtitle">${sub}</p>
</header>`;

    /* 交付物页面在 deliverables/wXX/ 下，用 <body data-root="../../"> 指回网站根目录 */
    const ROOT = document.body.dataset.root || "";
    const hasGit = () => PROFILE.github && !isPh(PROFILE.github);

    function chrome(page) {
        const navHtml = NAV.map((n) => `<li><a href="${ROOT}${n.href}"${n.href.startsWith(page) ? ' class="active"' : ""}>${n.text}</a></li>`).join("");
        const who = isPh(PROFILE.name) ? "AI for Social Science" : PROFILE.name;
        document.body.insertAdjacentHTML("afterbegin", `
<div class="utility"><div class="utility-inner">
  <span>${esc(PROFILE.course)} · 课程作业</span>
  <span><a href="${esc(PROFILE.courseSite)}" target="_blank" rel="noopener">课程网站 ↗</a></span>
</div></div>
<nav><div class="nav-inner">
  <a href="${ROOT}index.html" class="logo"><img class="logo-mark" src="${ROOT}assets/logo.svg" alt="WYR" width="48" height="48">
    <span class="logo-text"><span class="logo-title">我的 AI4S 工具栈</span><span class="logo-subtitle">${esc(who)}</span></span></a>
  <input type="checkbox" id="nav-toggle" class="nav-toggle">
  <label for="nav-toggle" class="nav-toggle-label" aria-label="菜单"><span></span><span></span><span></span></label>
  <ul class="nav-links">${navHtml}</ul>
</div></nav>`);
        document.body.insertAdjacentHTML("beforeend", `
<footer><div class="footer-inner">
  <div><div class="footer-title">我的 AI4S 工具栈</div>${esc(PROFILE.course)} · 课程作业</div>
  <div><a href="${esc(PROFILE.courseSite)}" target="_blank" rel="noopener">课程网站</a>${hasGit() ? ` · <a href="${esc(PROFILE.github)}" target="_blank" rel="noopener">GitHub</a>` : ""}<br>最后更新 ${esc(PROFILE.updated)}</div>
</div></footer>`);
    }

    const allWeeks = () => PHASES.flatMap((p) => p.items);
    const allTools = () => TOOL_MODULES.flatMap((m) => m.tools);

    const pages = {
        index() {
            const weeks = allWeeks();
            const done = weeks.filter((w) => w.status === "done").length;
            const selfTools = allTools().filter((t) => t.self).length;
            const outItems = OUTPUTS.flatMap((o) => o.items);
            const outDone = outItems.filter((i) => i.done).length;
            const cards = [
                ["journey.html", "项目之旅", "W1–W9 每周交付物与反思"],
                ["toolstack.html", "工具栈", "按五模块整理的个人 AI4S 工具栈"],
                ["outputs.html", "阶段成果", "阶段成果一、二与期末科研报告"],
                ["reflection.html", "反思与方法论", "方法论框架重构图与 AI 使用声明"],
            ];
            return `
<section class="hero bleed"><div class="hero-inner">
  <div class="eyebrow">${esc(PROFILE.course)} · ${txt(PROFILE.major)}</div>
  <h1>${txt(PROFILE.topic)}</h1>
  <p>${txt(PROFILE.question)}</p>
  <div class="hero-actions">
    <a class="btn btn-primary" href="journey.html">查看项目之旅</a>
    ${hasGit() ? `<a class="btn btn-ghost" href="${esc(PROFILE.github)}" target="_blank" rel="noopener">GitHub 仓库</a>` : ""}
  </div>
</div></section>
<div class="figures">
  <div class="figure"><div class="figure-value">${done}<span>/ ${weeks.length} 周</span></div><div class="figure-label">课程进度</div>
    <div class="progress-bar"><div class="progress-fill" style="width:${(done / weeks.length) * 100}%"></div></div></div>
  <div class="figure"><div class="figure-value">${TOOL_MODULES.length}<span>个模块</span></div><div class="figure-label">工具栈覆盖科研全流程</div></div>
  <div class="figure"><div class="figure-value">${selfTools}<span>个</span></div><div class="figure-label">自设计工具</div></div>
  <div class="figure"><div class="figure-value">${outDone}<span>/ ${outItems.length} 项</span></div><div class="figure-label">提交物已完成</div></div>
</div>
<div class="nav-cards">${cards.map(([h, t, d], i) => `
  <a href="${h}" class="nav-card"><div class="nav-card-no">0${i + 1}</div><div class="nav-card-title">${t}</div><div class="nav-card-desc">${d}</div><div class="nav-card-more">了解详情 →</div></a>`).join("")}
</div>`;
        },

        journey() {
            return `${head("Project Journey", "项目之旅", "9 周 · 4 个阶段 · 与课程「项目之旅」逐周对应")}
${PHASES.map((p, i) => `
<div class="phase">
  <div class="phase-head"><span class="phase-num">0${i + 1}</span><span class="phase-name">${esc(p.name)}</span><span class="phase-weeks">${esc(p.weeks)}</span></div>
  ${p.items.map((w) => `
  <div class="card week" id="${w.no.toLowerCase()}">
    <div class="week-head"><span class="week-no">${esc(w.no)}</span><span class="week-title">${esc(w.title)}</span>${badge(w.status)}</div>
    <div class="deliver"><b>交付：</b>${esc(w.deliver)}</div>
    <ul class="links">${w.links.map(link).join("")}</ul>
    ${w.reflect ? `<div class="reflect">反思：${esc(w.reflect)}</div>` : ""}
  </div>`).join("")}
</div>`).join("")}`;
        },

        toolstack() {
            return `${head("Toolstack", "工具栈", '按课程五模块组织 · <span class="badge self">自设计</span> 为自己开发的工具，<span class="badge oss">开源</span> 为直接采用的项目')}
${TOOL_MODULES.map((m) => `
<div class="section">
  <h2 class="section-title">${esc(m.name)}<small>${esc(m.sub)}</small></h2>
  <div class="grid">${m.tools.map((t) => `
    <div class="card tool-card">
      <div class="tool-head"><span class="tool-name">${esc(t.name)}</span>${t.self ? '<span class="badge self">自设计</span>' : '<span class="badge oss">开源</span>'}<span class="tag">${esc(t.week)}</span></div>
      <div class="tool-desc">${txt(t.desc)}</div>
      <div class="tags">${t.tags.map((g) => `<span class="tag">${esc(g)}</span>`).join("")}</div>
      <div class="tool-links">${t.repo ? `<a href="${esc(t.repo)}"${ext(t.repo)}>GitHub →</a>` : '<span class="links empty">仓库待上传</span>'}${t.doc ? `<a href="${esc(t.doc)}"${ext(t.doc)}>说明文档 →</a>` : ""}</div>
    </div>`).join("")}
  </div>
</div>`).join("")}`;
        },

        outputs() {
            return `${head("Deliverables", "阶段成果", "对应课程评分结构：总评 = 平时 50% + 期末 50%")}
${OUTPUTS.map((o) => `
<div class="section" id="${o.id}">
  <h2 class="section-title">${esc(o.name)}<small>权重 ${esc(o.weight)} · ${esc(o.due)}</small></h2>
  <div class="card table-wrap"><table>
    <thead><tr><th>提交物</th><th>状态</th><th>链接</th></tr></thead>
    <tbody>${o.items.map((it) => `<tr><td>${esc(it.text)}</td><td>${it.done ? '<span class="badge done">已完成</span>' : '<span class="badge todo">未完成</span>'}</td><td>${it.url ? `<a href="${esc(it.url)}"${ext(it.url)}>查看 →</a>` : "—"}</td></tr>`).join("")}</tbody>
  </table></div>
</div>`).join("")}`;
        },

        reflection() {
            const r = REFLECTION;
            return `${head("Methodology", "反思与方法论", "个人 AI4S 方法论框架 · AI 使用声明 · 期末反思")}
<div class="section"><h2 class="section-title">个人 AI4S 方法论框架重构图</h2>
  <div class="card">${r.frameworkImage ? `<img src="${esc(r.frameworkImage)}" alt="方法论框架图" style="max-width:100%;margin-bottom:14px">` : ""}<p>${txt(r.framework)}</p></div></div>
<div class="section" id="ai-statement"><h2 class="section-title">AI 使用声明</h2><div class="card"><p>${txt(r.aiStatement)}</p></div></div>
<div class="section"><h2 class="section-title">反思报告</h2><div class="card"><p>${txt(r.report)}</p></div></div>`;
        },
    };

    const page = document.body.dataset.page;
    chrome(page === "doc" ? "journey" : page);
    /* doc 页面的正文直接写在 HTML 里，不由脚本生成 */
    if (pages[page]) document.getElementById("app").innerHTML = pages[page]();
})();
