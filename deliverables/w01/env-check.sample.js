/* 示例数据：只用于预览 W1 验收页的效果（index.html?demo），不是真实验收结果，不能用于提交。
   真实结果由 verify_env.py 在本人电脑上运行生成，写入 env-check.js。 */
window.ENV_CHECK = {
  "generated": "2026-11-30 17:50",
  "platform": "macOS 15.5 (arm64)",
  "steps": [
    {
      "no": 1, "title": "Python 3.13", "status": "pass", "note": "",
      "commands": [{ "cmd": "python3 --version", "out": "Python 3.13.5" }]
    },
    {
      "no": 2, "title": "编辑器选中 Python 解释器", "status": "manual", "note": "图形界面操作，以截图为证",
      "commands": [{ "cmd": "code --version", "out": "1.101.2" }]
    },
    {
      "no": 3, "title": "pandas + jieba", "status": "pass", "note": "",
      "commands": [{
        "cmd": "python3 -c \"import pandas, jieba; print('pandas', pandas.__version__); print('jieba', jieba.__version__)\"",
        "out": "pandas 2.3.1\njieba 0.42.1"
      }]
    },
    {
      "no": 4, "title": "Node.js", "status": "pass", "note": "",
      "commands": [
        { "cmd": "node -v", "out": "v24.4.1" },
        { "cmd": "npm -v", "out": "11.4.2" }
      ]
    },
    {
      "no": 5, "title": "AI 编程助手", "status": "pass", "note": "检测到：Claude Code",
      "commands": [{ "cmd": "claude --version", "out": "2.1.325 (Claude Code)" }]
    },
    {
      "no": 6, "title": "第一个 Prompt 驱动脚本", "status": "pass", "note": "",
      "commands": [
        {
          "cmd": "python3 mini_emotion.py",
          "out": "读取 cleaned_300251_comments.csv：124,137 条评论（2014-03-20 至 2024-12-31）\n\n关键词统计\n关键词    命中条数    最集中年份    当年条数\n韭菜       4,812        2018        1,236\n利好       9,307        2015        2,418\n崩盘       1,955        2018          503\n涨停       6,606        2015        2,971\n\n词典法每日情绪分数\n加载正面词 2,154 个、负面词 1,873 个\n分词打分完成，汇总为 3,642 天\n\n情绪最高的 5 天            情绪最低的 5 天\n2015-05-28   +1,284        2018-10-11     -962\n2015-04-08   +1,107        2015-07-08     -871\n2015-05-12     +998        2018-02-09     -803\n2015-03-24     +941        2016-01-07     -775\n2015-06-01     +915        2018-06-19     -702\n\n已保存 daily_sentiment.csv"
        },
        {
          "cmd": "daily_sentiment.csv（前 6 行）",
          "kind": "file",
          "out": "date,comments,pos_hits,neg_hits,score\n2014-03-20,37,21,9,12\n2014-03-21,52,30,18,12\n2014-03-24,46,19,25,-6\n2014-03-25,61,33,20,13\n2014-03-26,58,27,31,-4"
        }
      ]
    }
  ],
  "memory_file": "CLAUDE.md",
  "agents_md": "# CLAUDE.md\n\n## 项目目标\n用词典法分析光线传媒（300251）股吧评论的情绪，后续和大模型方法对比。\n\n## 技术栈\nPython 3.13 · pandas · jieba · Claude Code\n\n## 目录约定\n数据和脚本都放在项目根目录（课程 W1 约定），输出的 CSV 也放根目录。\n\n## 约定\n- 代码注释用中文\n- 改文件前先说明要改什么，改完运行一遍确认没有报错",
  "agents_note": "",
  "editor_screenshot": "editor-interpreter.sample.svg",
  "raw_screenshots": []
};
