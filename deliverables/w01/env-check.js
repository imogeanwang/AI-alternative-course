/* 由 verify_env.py 自动生成，请勿手动修改 */
window.ENV_CHECK = {
  "generated": "2026-11-30 22:31",
  "platform": "Windows 11 (AMD64)",
  "steps": [
    {
      "no": 1,
      "title": "Python 3.13+",
      "status": "pass",
      "note": "课程要求 Python 3.13.x，本机为 3.15（更高版本），已确认可用",
      "commands": [
        {
          "cmd": "python --version",
          "out": "Python 3.15.2"
        }
      ]
    },
    {
      "no": 2,
      "title": "编辑器选中 Python 解释器",
      "status": "manual",
      "note": "图形界面操作，以截图为证",
      "commands": [
        {
          "cmd": "cursor --version",
          "out": "3.32.10"
        },
        {
          "cmd": "code --version",
          "out": "1.146.0"
        }
      ]
    },
    {
      "no": 3,
      "title": "pandas + jieba",
      "status": "pass",
      "note": "",
      "commands": [
        {
          "cmd": "python -c \"import pandas, jieba; print('pandas', pandas.__version__); print('jieba', jieba.__version__)\"",
          "out": "pandas 3.1.1\njieba 0.42.1"
        }
      ]
    },
    {
      "no": 4,
      "title": "Node.js",
      "status": "pass",
      "note": "",
      "commands": [
        {
          "cmd": "node -v",
          "out": "v24.22.2"
        },
        {
          "cmd": "npm.cmd -v",
          "out": "11.19.1"
        }
      ]
    },
    {
      "no": 5,
      "title": "AI 编程助手",
      "status": "pass",
      "note": "检测到：DeepSeek Harness",
      "commands": [
        {
          "cmd": "dsh --version",
          "out": "0.2.2-rc.5"
        }
      ]
    },
    {
      "no": 6,
      "title": "第一个 Prompt 驱动脚本",
      "status": "pass",
      "note": "",
      "commands": [
        {
          "cmd": "python mini_emotion.py",
          "out": "读入 124,126 条评论，覆盖 2011-07-14 至 2019-04-10，共 2755 个交易日\n积极词命中 122,156 次，消极词命中 109,090 次\n平均每日情绪 0.1064\n\n最正面的 5 天（当天至少 20 条评论，共 1617 天）：\n  2018-03-11  情绪 +0.886  （23 条）\n  2013-09-15  情绪 +0.818  （30 条）\n  2013-12-08  情绪 +0.760  （31 条）\n  2017-09-29  情绪 +0.745  （28 条）\n  2013-06-16  情绪 +0.733  （51 条）\n\n最负面的 5 天：\n  2012-05-02  情绪 -0.898  （56 条）\n  2017-06-25  情绪 -0.889  （21 条）\n  2011-09-16  情绪 -0.795  （41 条）\n  2018-11-26  情绪 -0.727  （32 条）\n  2018-06-15  情绪 -0.700  （23 条）\n\n已写入 ~\\ai4s-my-project\\daily_sentiment.csv\nBuilding prefix dict from the default dictionary ...\nDumping model to file cache ~\\AppData\\Local\\Temp\\jieba.cache\nLoading model cost 0.659 seconds.\nPrefix dict has been built successfully."
        },
        {
          "cmd": "daily_sentiment.csv（前 6 行）",
          "out": "date,comments,pos_hits,neg_hits,sentiment\n2011-07-14,6,4,6,-0.2\n2011-07-15,2,1,0,1.0\n2011-07-16,1,1,0,1.0\n2011-07-17,1,0,3,-1.0\n2011-07-18,5,13,0,1.0",
          "kind": "file"
        }
      ]
    }
  ],
  "memory_file": "AGENTS.md",
  "agents_md": "# ai4s-my-project\n\nW1 练习项目：光线传媒（300251）股吧评论情绪分析。\n\n## 目录\n\n- `cleaned_300251_comments.csv`：清洗后的股吧评论，约 12.4 万条\n- `mini_emotion.py`：jieba 分词 + 情感词典打分，按日聚合成 `daily_sentiment.csv`\n- `userdict.txt`：金融/股吧领域用户词典\n- `stopwordsHIT.txt`：哈工大停用词表\n- `zhang_unformal_pos.txt` / `zhang_unformal_neg.txt`：非正式语体正负情感词典\n- `daily_sentiment.csv`：脚本输出（每天一条情绪分数）\n\n## 运行\n\n```bash\npython mini_emotion.py\n```\n\n分词约需 1–2 分钟，跑完在同目录生成 `daily_sentiment.csv`。\n\n## 规则\n\n- 这是课程练习项目，数据仅用于课堂演示，不对外发布。\n- 改脚本前先说清楚改哪里、为什么改。\n- 运行结果要真实，不要手改 `daily_sentiment.csv`。\n- 不要放 API Key、密码等敏感信息。",
  "agents_note": "",
  "editor_screenshot": "editor-interpreter.png",
  "raw_screenshots": []
};
