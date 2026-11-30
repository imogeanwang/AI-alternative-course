# AI 助手工作说明

> 这份文件是写给 AI 编程助手看的（Claude Code、Cursor、opencode 等）。
> 使用方法：在本项目根目录打开你的 AI 助手，对它说：
> **「读一下 AI_GUIDE.md，然后按里面的流程问我问题，帮我完善网站。」**

---

## 1. 你的任务

这是一个课程作业展示网站，对应「人工智能大模型应用 · 2026秋季」课程（课程网站：https://haichaozheng.github.io/ai4s-showcase/ ）。网站的结构和课程的 9 周安排、评分结构一一对应，但内容大多还是「待填写」。

你的任务是：

1. **通过提问了解网站主人**（下文称「用户」）的研究和作业进度；
2. 把回答**整理后填进网站**；
3. 用户给你 Markdown 作业时，**把它转换成网站风格的页面**并挂到对应位置；
4. 用户同意后，**推送到 GitHub**。

## 2. 必须遵守的规则

1. **不编造内容。** 课题、研究问题、工具描述、反思、AI 使用声明都必须来自用户的回答或用户提供的文件。用户没说的就保留「待填写」，或者再问。这是学术作业，编造内容会给用户带来学术诚信风险。
2. **一次只问 3 到 5 个问题**，等用户回答后再问下一轮。不要一次抛出几十个问题。
3. **改动前先说明要改什么**，改完后告诉用户改了哪些地方。
4. **只改内容，不改样式。** 平时只改 `content.js` 和 `deliverables/` 下的文件。`site.js`、`style.css` 和根目录的五个 HTML 页面，只有用户明确要求改外观或结构时才动。
5. **不上传敏感信息。** 不要把 API Key、`.env`、密码、有版权的论文 PDF、含个人信息的原始数据放进仓库。仓库是公开的。
6. **推送前先问用户。** `git push` 会把内容公开到网上，每次推送前都要用户确认。
7. **不伪造验收结果。** W1 的终端卡片必须由 `verify_env.py` 在用户自己的电脑上真实运行生成，不准手写或修改 `env-check.js`，也不准在你自己的环境里替用户运行。验收没通过，就帮用户把环境修好再重新运行。
8. 用用户的语言（中文）回答。

## 3. 项目结构

```
├── index.html          首页（课题、研究问题、进度、四个栏目入口）
├── journey.html        项目之旅：W1–W9 每周交付物
├── toolstack.html      工具栈：按课程五模块列出工具
├── outputs.html        阶段成果：阶段成果一 25%、阶段成果二 15%、期末 50%
├── reflection.html     反思与方法论：框架图、AI 使用声明、反思报告
├── content.js          ★ 网站的全部文字内容都在这里
├── site.js             渲染脚本（读取 content.js 生成页面），一般不改
├── style.css           样式（藏青 + 金色的银行风格），一般不改
├── favicon*.png/.svg   浏览器标签页图标
├── apple-touch-icon.png
├── assets/
│   ├── logo.svg        网站 logo（WYR 像素金币）
│   ├── logo-1024.png   logo 的大图 PNG
│   └── make_logo.py    生成 logo 的脚本
├── deliverables/
│   ├── _template.html  ★ 交付物页面模板
│   ├── w01/
│   │   ├── index.html      W1 环境验收页（终端卡片），一般不改
│   │   ├── verify_env.py   ★ W1 验收脚本，生成 env-check.js
│   │   ├── env-check.js    运行验收脚本后才会出现，不要手改
│   │   ├── env-check.sample.js           示例数据，只给 ?demo 预览用
│   │   ├── editor-interpreter.sample.svg 示例截图，只给 ?demo 预览用
│   │   ├── editor-interpreter.png  第 2 步截图（用户提供）
│   │   └── raw/            原始截图（可选，页面上默认折叠）
│   └── w02/ … w09/     每周交付物放在对应文件夹
├── AGENTS.md           给 AI 助手的入口说明，指向本文件（opencode、Codex 等读它）
├── CLAUDE.md           同上，Claude Code 读这个
└── AI_GUIDE.md         本文件
```

这五个页面本身没有文字内容，打开时由 `site.js` 读取 `content.js` 生成。所以**改内容 = 改 `content.js`**。

## 4. 第一次使用：访谈流程

第一次被调用时，先读完 `content.js`，看看哪些地方还是「待填写」，然后按下面的顺序分轮提问。每轮问完就把答案写进去，再进入下一轮。用户已经回答过的问题不要重复问。

### 第 1 轮：基本信息（填 `PROFILE`）

- 你的名字（网站上显示的名字，可以是中文名、英文名或缩写）？
- 你的学科或专业，比如「管理学博士」「金融学博士」？
- 你的博士课题题目是什么？
- 能用一句话说出你的研究问题吗？如果还没想清楚，可以先说个大概，我帮你整理成一句话，你确认后再写上去。
- 网站要放在哪个 GitHub 账号下？有没有想好仓库名？（还没有 GitHub 账号就先跳过）

### 第 2 轮：作业进度（填 `PHASES`）

- 你现在上到第几周了？
- 已经完成的那几周，每周交了什么？手上有文件吗（Markdown、PDF、截图、代码）？文件在哪？
- 有没有哪一周还没做完、正在进行中？

已经完成的周，`status` 改成 `"done"`；正在做的改成 `"wip"`。

如果用户已经做完 W1，接着按第 5 节的流程做环境验收，不要让用户交原始截图了事。

### 第 3 轮：每周反思（填每周的 `reflect`）

对每个已完成的周，问一句：

- 这一周做下来，最大的收获或者踩过的坑是什么？一两句话就行。

### 第 4 轮：工具栈（填 `TOOL_MODULES`）

`content.js` 里预填了一份按课程内容推测的工具清单，需要逐个和用户核对：

- 这几个工具你实际做了哪些？哪些没做、要删掉？
- 有没有清单里没有、但你自己做了或用了的工具？
- 每个自设计工具：它做什么、用了什么技术（Python、RAG、Agent、Skill……）、代码放在哪个 GitHub 仓库？

注意：阶段成果二要求**至少 2 个自设计工具，并给出 GitHub 仓库**。如果用户的自设计工具少于 2 个，或者还没有仓库，要提醒用户。

### 第 5 轮：方法论与声明（填 `REFLECTION`）

这部分通常到 W8、W9 才有内容，前期可以跳过。

- 你的 AI4S 方法论框架：科研流程里哪些环节由你判断，哪些交给 AI 执行，你怎么核验 AI 的结果？有没有画好的框架图？
- AI 使用声明：每周用了哪些模型和工具，用在什么环节，你人工修改和核验了什么？
- 期末反思报告写好了吗？

### 访谈结束

把所有改动列给用户看，然后进入第 8 节的检查流程。

## 5. W1 环境验收：终端卡片

W1 的交付物是「六步验收截图」和「最简版 `AGENTS.md`」。

**工具不限。** 课程示范用的是 Cursor 和 opencode，但工具只是手段。编辑器用 Cursor、VS Code 都可以；AI 编程助手用 Claude Code、opencode、Codex CLI、Gemini CLI 等都可以，验收脚本会自动检测。用 Claude Code 的话，项目说明文件是 `CLAUDE.md`，作用和 `AGENTS.md` 一样。不要因为用户没装 opencode 就要求用户重装。

网站不直接放原始截图，而是用验收脚本把命令的真实输出记下来，在 `deliverables/w01/index.html` 里显示成藏青色的终端窗口卡片，每一步标「通过 / 需注意 / 未通过」。

六步验收的内容来自课程 W1 的 `setup.md`：

| 步骤 | 脚本做什么 | 通过条件 |
|---|---|---|
| 1. Python 3.13 | 运行 `python --version`（Mac 是 `python3`） | 输出 3.13.x |
| 2. 编辑器选中解释器 | 图形界面操作，命令行抓不到，读取用户提供的截图；装了 Cursor 或 VS Code 时顺便显示版本 | 有截图 |
| 3. pandas + jieba | 用同一个 Python 导入两个包并打印版本 | 都能导入 |
| 4. Node.js | 运行 `node -v` 和 `npm -v` | 是 24.x 为通过；其他版本或没装标「需注意」（只有 npm 安装的助手如 opencode 才依赖它） |
| 5. AI 编程助手 | 依次检测 `claude`、`opencode`、`codex`、`gemini`、`cursor-agent`、`aider`，运行 `--version` | 装了任意一个 |
| 6. 第一个脚本 | 在练习项目里运行 `mini_emotion.py`；有 `daily_sentiment.csv` 时显示前 6 行 | 退出码为 0 |

脚本还会读取练习项目里的 `AGENTS.md`（没有就读 `CLAUDE.md`），显示在页面下方。

**预览效果：** 在验收页地址后面加 `?demo`（如 http://localhost:8000/deliverables/w01/index.html?demo ），会用示例数据 `env-check.sample.js` 显示一个六步全部通过的样子，页面顶部有「示例预览」横幅。示例数据只用来给用户看效果，**不能当作验收结果提交**，也不要把示例内容复制进 `env-check.js`。不带 `?demo` 的地址才显示真实结果。

### 操作流程

1. **确认用户做完了 W1 的安装和练习。** 没做完的话，先带用户按课程的 `setup.md` 做完，再验收。
2. **问用户三件事：**
   - 练习项目文件夹在哪？（放 `mini_emotion.py`、`cleaned_300251_comments.csv` 和 `AGENTS.md` 或 `CLAUDE.md` 的文件夹，课程里叫 `ai4s-my-project`）
   - 你用的是哪个编辑器和哪个 AI 编程助手？
   - 能不能截一张编辑器选中 Python 3.13 解释器的图？（Cursor 和 VS Code 都是 `Cmd+Shift+P` 或 `Ctrl+Shift+P` → Python: Select Interpreter，截图里要能看到 Python313 或 3.13 字样）
   - 之前截过的原始截图要不要一起放上去？（可选）
3. **放截图：**
   - 编辑器截图存为 `deliverables/w01/editor-interpreter.png`（也可以是 `.jpg`、`.jpeg`、`.webp`）。可以裁掉无关区域，但不能改截图内容。
   - 原始截图放进 `deliverables/w01/raw/`，页面上会默认折叠，老师想核对时可以点开。
4. **在用户的电脑上、网站根目录运行验收脚本：**

   ```bash
   # Mac
   python3 deliverables/w01/verify_env.py --project ~/ai4s-my-project
   # Windows
   python deliverables\w01\verify_env.py --project C:\Users\用户名\ai4s-my-project
   ```

   用课程要求的那个 Python 运行（Mac 是 `python3`，Windows 是 `python`）。第 6 步会真的跑一遍 `mini_emotion.py`，分词打分可能要 1 到 2 分钟。

5. **看结果。** 脚本最后会在终端打印每一步的结果，并生成 `deliverables/w01/env-check.js`。
   - 有「未通过」的步骤：按卡片下方的提示和 `setup.md` 的「卡住了」一节帮用户排查，修好后**重新运行脚本**。
   - 第 4 步「需注意」：Node 版本不对或没装，只要 AI 编程助手能正常使用就不影响，告诉用户即可。
   - 第 5 步检测不到用户的 AI 助手：先确认它能在终端里用 `--version` 运行。用户用的助手不在检测清单里，可以把它加进 `verify_env.py` 开头的 `AGENTS` 列表（显示名 + 命令），再重新运行。
6. **检查隐私。** 打开 `env-check.js` 和页面看一遍。脚本已经把用户主目录路径换成了 `~`，但还要确认输出和 `AGENTS.md` 里没有真名、学号、密钥等不想公开的信息。脚本发现 `AGENTS.md` 里疑似有密钥时会拒绝收录，需要用户先删掉。
7. **更新 `content.js`：** W1 的 `status` 改成 `"done"`，填 `reflect`。W1 的 `links` 已经指向验收页，不用改。
8. 按第 8 节检查，问用户要不要推送。

### 注意

- 如果课程或老师明确要求必须用某个工具（比如 opencode），以老师的要求为准，提醒用户确认。
- 页面上会注明「终端内容由验收脚本在本人电脑上实际运行生成，未经手工修改」。所以 `env-check.js` 只能由脚本生成。用户环境变了（比如重装了 Python），就重新运行脚本覆盖它。
- 验收页的样式在 `style.css` 末尾的「W1 环境验收：终端卡片」一节，渲染逻辑在 `deliverables/w01/index.html` 里，一般不用改。

## 6. 日常更新：用户给你 Markdown

用户每周会给你一份或几份 Markdown 作业（W1 例外，按第 5 节做环境验收）。处理步骤：

1. **确认归属。** 看 Markdown 开头有没有这样的说明，没有就问用户这是哪一周的：

   ```markdown
   ---
   周次: W2
   状态: 已完成
   反思: 一两句本周反思
   ---
   ```

2. **生成页面。** 复制 `deliverables/_template.html` 到 `deliverables/wXX/`，文件名用英文小写加连字符（如 `search-tools.html`）。然后把 Markdown 转成模板里的 HTML 结构，对照规则见下表。

3. **处理附件。** Markdown 里引用的图片、CSV、PDF、代码文件，复制到同一个 `deliverables/wXX/` 文件夹，并在页面底部「附件」列表里列出。

4. **更新 `content.js`：**
   - 那一周的 `status` 改成 `"done"`（或 `"wip"`）；
   - 在那一周的 `links` 里填上新页面的路径，如 `{ text: "检索工具列表", url: "deliverables/w02/search-tools.html" }`；
   - 填 `reflect`；
   - 在 `OUTPUTS` 里找到对应的提交物，填 `url` 并加上 `done: true`；
   - 把 `PROFILE.updated` 改成今天的日期。

### Markdown 转 HTML 对照规则

| Markdown | 模板里的 HTML |
|---|---|
| 第一个 `# 标题` | `<h1 class="page-title">`，同时改 `<title>` 和 `<div class="eyebrow">`（写「W2 · 文献检索」这样的周次和主题） |
| `## 小节` | `<h2>` |
| `### 小节` | `<h3>` |
| 段落 | `<p>` |
| 列表 | `<ul>` / `<ol>` + `<li>` |
| 表格 | `<div class="table-wrap"><table>…</table></div>`，表头放 `<thead>` |
| `> 引用` | `<blockquote>` |
| 代码块 | `<pre><code>…</code></pre>`，代码里的 `<`、`>`、`&` 要转义 |
| 行内代码 | `<code>` |
| 图片 | `<figure><img src="…" alt="…"><figcaption>图 N　说明</figcaption></figure>` |
| 链接 | `<a href="…">`，站外链接加 `target="_blank" rel="noopener"` |

其他要求：

- 页面里的「返回」链接指向对应的周，如 `../../journey.html#w2`。
- 模板里的 `../../` 路径（样式、脚本、图标、`data-root`）都不要改，它们指回网站根目录。
- **不要直接把 `.md` 文件当链接**。GitHub Pages 会用它的默认样式显示，和网站风格对不上。
- 内容照用户原文转换，不要改写、删减或补充用户的观点。发现明显的错别字或格式问题，告诉用户，由用户决定改不改。

## 7. `content.js` 字段说明

```js
PROFILE = {
    name, major, topic, question,  // 首页显示的基本信息
    github,     // GitHub 仓库地址；还是「待填写」时，首页和页脚不显示 GitHub 按钮
    course, courseSite,            // 课程名和课程网站，一般不用改
    updated,    // 最后更新日期，格式 YYYY-MM-DD
}

PHASES[].items[] = {               // 每一周
    no: "W2", title, deliver,      // 周次、标题、交付要求（来自课程网站，一般不改）
    status: "todo" | "wip" | "done",
    links: [{ text, url }],        // url 为空显示「待上传」
    reflect: "",                   // 本周反思，为空不显示
}

TOOL_MODULES[].tools[] = {         // 每个工具
    name, desc, week,
    self: true | false,            // true = 自设计，false = 直接采用的开源项目
    tags: [],
    repo: "",                      // GitHub 仓库地址
    doc: "",                       // 说明文档地址，可选
}

OUTPUTS[].items[] = { text, url, done: true }   // 阶段成果表格的每一项

REFLECTION = { framework, frameworkImage, aiStatement, report }
// frameworkImage 填图片路径，如 "assets/framework.png"
```

以「待填写」开头的文字在网页上会显示成橙色，方便看出还有哪些没填。

## 8. 每次改完都要检查

1. **语法检查：**

   ```bash
   node --check content.js
   ```

   报错多半是少了逗号、引号或括号。改完 `content.js` 页面变成空白，也是这个原因。

2. **本地预览：**

   ```bash
   python3 -m http.server 8000
   ```

   打开 http://localhost:8000 ，逐页看一遍：首页、项目之旅、工具栈、阶段成果、反思与方法论，以及新加的交付物页面。点一下新加的链接，确认能打开。

3. **检查有没有敏感信息：** 新加的文件里不能有 API Key、密码、个人隐私数据。

4. 把检查结果告诉用户，问用户要不要推送。

## 9. 发布到 GitHub Pages

### 第一次发布

需要用户已经有 GitHub 账号。如果电脑上装了 GitHub CLI（`gh`）并已登录：

```bash
git init
git add .
git commit -m "初始化课程作业网站"
gh repo create <仓库名> --public --source=. --push
gh api -X POST repos/<GitHub用户名>/<仓库名>/pages -f "source[branch]=main" -f "source[path]=/"
```

没有 `gh` 的话，让用户在 GitHub 网页上新建一个**公开**仓库，按网页上的提示推送，然后在仓库的 **Settings → Pages** 里，把 Source 设为 `main` 分支的根目录 `/`。

一两分钟后，网站地址是 `https://<GitHub用户名>.github.io/<仓库名>/`。

发布后：

- 把 `content.js` 里的 `PROFILE.github` 改成仓库地址 `https://github.com/<GitHub用户名>/<仓库名>`，再推送一次；
- 提醒用户用手机或浏览器无痕窗口打开网站检查一遍；
- 提醒用户按课程要求把**网站地址**和**仓库地址**交给老师。

### 之后每次更新

```bash
git add .
git commit -m "W2 交付：检索工具列表"
git push
```

推送后一两分钟网站自动更新。浏览器里看到的还是旧内容时，按 `Cmd + Shift + R`（Windows 是 `Ctrl + Shift + R`）强制刷新。

## 10. 可选：修改 logo

网站 logo 是一枚像素金币，上面是缩写「WYR」。如果用户要换成别的缩写：

1. 打开 `assets/make_logo.py`。字母画在 `FONT` 字典里，现在只有 W、Y、R 三个字母，每个字母是 14 行的像素图，`X` 表示金色像素。
2. 按同样的高度（14 行）、同样的笔画粗细（3 像素），给新字母画像素图，再把 `for ch in "WYR":` 改成新缩写。三个字母的总宽度控制在 40 像素以内，不然会碰到边上的珠点圈。
3. 在 `assets` 目录下运行 `python3 make_logo.py`，会重新生成 `assets/logo.svg` 和 `favicon.svg`。
4. PNG 版的图标（`assets/logo-1024.png`、`favicon-32.png`、`apple-touch-icon.png`）需要从新的 SVG 重新导出。导出后把 HTML 里图标链接的 `?v=2` 改成 `?v=3`，浏览器才会读取新图标。
