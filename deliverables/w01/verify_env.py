#!/usr/bin/env python3
"""W1 环境验收脚本。

在你自己的电脑上依次运行课程要求的六步验收命令，把真实输出记录到
同目录的 env-check.js，W1 页面（index.html）会把它显示成终端卡片。

用法（在网站根目录运行）：
    Mac:      python3 deliverables/w01/verify_env.py --project ~/ai4s-my-project
    Windows:  python deliverables\\w01\\verify_env.py --project C:\\Users\\你\\ai4s-my-project

--project 指向你 W1 的练习项目文件夹，也就是放 mini_emotion.py、
cleaned_300251_comments.csv 和 AGENTS.md（或 CLAUDE.md）的那个文件夹。

工具不限：编辑器可以是 Cursor、VS Code 等，AI 编程助手可以是 Claude Code、
opencode、Codex CLI 等，脚本会自动检测装了哪些。

不要手动修改 env-check.js：它是验收证据，内容必须来自真实运行。
"""
import argparse
import datetime
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOME = str(Path.home())
IMAGE_EXT = (".png", ".jpg", ".jpeg", ".webp")
# 第 2 步截图的文件名，按顺序查找（cursor-interpreter 是旧名字，仍然认）
SHOT_NAMES = ("editor-interpreter", "cursor-interpreter")
# 第 5 步检测的 AI 编程助手：(显示名, 命令)
AGENTS = [
    ("Claude Code", "claude"),
    ("opencode", "opencode"),
    ("Codex CLI", "codex"),
    ("Gemini CLI", "gemini"),
    ("DeepSeek Harness", "dsh"),
    ("Cursor CLI", "cursor-agent"),
    ("Aider", "aider"),
]
# 第 2 步检测的编辑器：(显示名, 命令)
EDITORS = [("Cursor", "cursor"), ("VS Code", "code")]
# 项目说明文件，不同 AI 助手读不同的文件名
PROJECT_MEMORY = ("AGENTS.md", "CLAUDE.md")
MAX_LINES = 40
SECRET_PATTERNS = re.compile(r"(sk-[A-Za-z0-9]{16,}|api[_-]?key\s*[:=]|secret\s*[:=]|password\s*[:=]|token\s*[:=])", re.I)


def clean(text):
    """去掉输出里的用户主目录路径，避免把用户名公开到网上。"""
    for h in {HOME, HOME.replace("\\", "/")}:
        text = text.replace(h, "~")
    return text.strip()


def truncate(text, limit=MAX_LINES):
    lines = text.splitlines()
    if len(lines) <= limit:
        return text
    return "\n".join(lines[:limit] + [f"…（共 {len(lines)} 行，只显示前 {limit} 行）"])


def run(args, cwd=None, timeout=60):
    """运行命令，返回 (退出码, 输出)。命令不存在时退出码为 None。"""
    exe = shutil.which(args[0])
    if not exe:
        return None, f"找不到命令：{args[0]}"
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
    # Windows 上 .cmd / .bat 是批处理文件，不能直接 CreateProcess，要交给 cmd.exe
    cmd = [exe, *args[1:]]
    if os.name == "nt" and exe.lower().endswith((".cmd", ".bat")):
        cmd = ["cmd", "/c", exe, *args[1:]]
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout, env=env)
    except subprocess.TimeoutExpired:
        return None, f"超时：超过 {timeout} 秒没有结束"
    except OSError as e:
        return None, f"无法运行：{e}"
    out = p.stdout.strip()
    if p.stderr.strip():
        out = (out + "\n" + p.stderr.strip()).strip()
    return p.returncode, clean(out)


def show(args):
    return " ".join(f'"{a}"' if " " in a else a for a in args)


def find_python():
    """找课程要求的那个 Python（终端里输入的 python / python3），优先 3.13。"""
    if os.name == "nt":
        candidates = [["python"], ["py", "-3.13"], ["python3"]]
    else:
        candidates = [["python3"], ["python"], ["python3.13"]]
    found = []
    for c in candidates:
        rc, out = run(c + ["--version"])
        if rc == 0:
            if re.search(r"Python 3\.13\.", out):
                return c
            found.append(c)
    return found[0] if found else candidates[0]


def step(no, title, status, commands, note=""):
    return {"no": no, "title": title, "status": status, "note": note, "commands": commands}


def check_python(py):
    args = py + ["--version"]
    rc, out = run(args)
    m = re.search(r"Python (\d+)\.(\d+)\.", out or "")
    ok = rc == 0 and m is not None and (int(m.group(1)), int(m.group(2))) >= (3, 13)
    note = ""
    if ok and m.group(2) != "13":
        # 课程写的是 3.13，学生用更高版本时如实标注，不假装是 3.13
        note = f"课程要求 Python 3.13.x，本机为 {m.group(1)}.{m.group(2)}（更高版本），已确认可用"
    elif not ok:
        note = "课程要求 Python 3.13 及以上，见 setup.md 第一部分"
    return step(1, "Python 3.13+", "pass" if ok else "fail", [{"cmd": show(args), "out": out}], note)


def check_editor():
    """编辑器选解释器是图形界面操作，命令行抓不到，以截图为证。"""
    cmds = []
    for name, cmd in EDITORS:
        if shutil.which(cmd):
            rc, out = run([cmd, "--version"], timeout=30)
            if rc == 0:
                cmds.append({"cmd": f"{cmd} --version", "out": out.splitlines()[0] if out else ""})
    shot = next((f"{n}{e}" for n in SHOT_NAMES for e in IMAGE_EXT if (HERE / f"{n}{e}").exists()), "")
    if shot:
        return step(2, "编辑器选中 Python 解释器", "manual", cmds, "图形界面操作，以截图为证"), shot
    note = "请截一张编辑器（Cursor、VS Code 等）选中 Python 3.13 解释器的图，存为 deliverables/w01/editor-interpreter.png 后重新运行"
    return step(2, "编辑器选中 Python 解释器", "pending", cmds, note), ""


def check_packages(py):
    code = "import pandas, jieba; print('pandas', pandas.__version__); print('jieba', jieba.__version__)"
    args = py + ["-c", code]
    rc, out = run(args)
    ok = rc == 0 and "pandas" in out and "jieba" in out
    note = "" if ok else f"先运行：{show(py)} -m pip install pandas jieba"
    return step(3, "pandas + jieba", "pass" if ok else "fail", [{"cmd": f'{show(py)} -c "{code}"', "out": out}], note)


def check_node():
    rc, out = run(["node", "-v"])
    cmds = [{"cmd": "node -v", "out": out}]
    m = re.match(r"v(\d+)\.", out)
    if rc != 0 or not m:
        return step(4, "Node.js", "warn", cmds,
                    "没有检测到 Node.js。用 npm 安装的 AI 助手（如 opencode）需要它；你的助手不依赖 Node 可以忽略")
    npm = "npm.cmd" if os.name == "nt" and shutil.which("npm.cmd") else "npm"
    rc2, out2 = run([npm, "-v"])
    cmds.append({"cmd": f"{npm} -v", "out": out2})
    major = int(m.group(1))
    if major == 24:
        return step(4, "Node.js", "pass", cmds)
    return step(4, "Node.js", "warn", cmds, f"当前是 Node {major}，课程建议 LTS 24.x；AI 编程助手能正常使用就不影响")


def check_agents():
    """检测装了哪些 AI 编程助手，装了任意一个就算通过。"""
    cmds = []
    for name, cmd in AGENTS:
        if not shutil.which(cmd):
            continue
        rc, out = run([cmd, "--version"], timeout=30)
        if rc == 0 and out:
            cmds.append({"cmd": f"{cmd} --version", "out": truncate(out, 2), "name": name})
    if cmds:
        names = "、".join(c.pop("name") for c in cmds)
        return step(5, "AI 编程助手", "pass", cmds, f"检测到：{names}")
    tried = "、".join(n for n, _ in AGENTS)
    return step(5, "AI 编程助手", "fail", [],
                f"没有检测到 AI 编程助手（查找了 {tried}）。任选一个安装即可，课程示范用的是 opencode，见 setup.md 第三部分")


def check_script(py, project):
    script = project / "mini_emotion.py"
    if not script.exists():
        return step(6, "第一个 Prompt 驱动脚本", "fail", [],
                    f"在 {clean(str(project))} 里找不到 mini_emotion.py，用 --project 指定你的练习项目文件夹")
    print("    正在运行 mini_emotion.py，分词打分可能要 1 到 2 分钟……")
    args = py + ["mini_emotion.py"]
    rc, out = run(args, cwd=project, timeout=900)
    cmds = [{"cmd": show(args), "out": truncate(out)}]
    csv = project / "daily_sentiment.csv"
    if csv.exists():
        with open(csv, encoding="utf-8", errors="replace") as f:
            head = "".join(f.readline() for _ in range(6)).strip()
        cmds.append({"cmd": "daily_sentiment.csv（前 6 行）", "out": clean(head), "kind": "file"})
    ok = rc == 0
    note = "" if ok else "脚本运行报错，把上面的报错交给 opencode 修改后重新运行"
    return step(6, "第一个 Prompt 驱动脚本", "pass" if ok else "fail", cmds, note)


def read_project_memory(project):
    """读取练习项目的项目说明文件：AGENTS.md（opencode、Codex 等）或 CLAUDE.md（Claude Code）。"""
    for fname in PROJECT_MEMORY:
        path = project / fname
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if SECRET_PATTERNS.search(text):
            return fname, "", f"{fname} 里疑似有密钥或密码，为了安全没有收录。删掉后重新运行"
        return fname, clean(text)[:4000], ""
    return "", "", "在练习项目文件夹里没有找到 AGENTS.md 或 CLAUDE.md"


def platform_name():
    system = platform.system()
    if system == "Darwin":
        return f"macOS {platform.mac_ver()[0]} ({platform.machine()})"
    if system == "Windows":
        return f"Windows {platform.release()} ({platform.machine()})"
    return f"{system} {platform.release()} ({platform.machine()})"


def main():
    ap = argparse.ArgumentParser(description="W1 环境验收")
    ap.add_argument("--project", default=".", help="W1 练习项目文件夹（放 mini_emotion.py 的地方）")
    args = ap.parse_args()
    project = Path(os.path.expanduser(args.project)).resolve()

    py = find_python()
    print(f"使用 Python 命令：{show(py)}")
    print("[1/6] Python");          s1 = check_python(py)
    print("[2/6] 编辑器");          s2, shot = check_editor()
    print("[3/6] pandas + jieba");  s3 = check_packages(py)
    print("[4/6] Node.js");         s4 = check_node()
    print("[5/6] AI 编程助手");     s5 = check_agents()
    print("[6/6] mini_emotion.py"); s6 = check_script(py, project)
    memory_file, agents, agents_note = read_project_memory(project)

    raw_dir = HERE / "raw"
    raw = sorted(f"raw/{p.name}" for p in raw_dir.iterdir() if p.suffix.lower() in IMAGE_EXT) if raw_dir.is_dir() else []

    data = {
        "generated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "platform": platform_name(),
        "steps": [s1, s2, s3, s4, s5, s6],
        "memory_file": memory_file,
        "agents_md": agents,
        "agents_note": agents_note,
        "editor_screenshot": shot,
        "raw_screenshots": raw,
    }
    out = HERE / "env-check.js"
    out.write_text("/* 由 verify_env.py 自动生成，请勿手动修改 */\nwindow.ENV_CHECK = "
                   + json.dumps(data, ensure_ascii=False, indent=2) + ";\n", encoding="utf-8")

    mark = {"pass": "✓ 通过", "warn": "! 需注意", "fail": "✗ 未通过", "manual": "✓ 截图为证", "pending": "… 待截图"}
    print("\n验收结果：")
    for s in data["steps"]:
        print(f"  {s['no']}. {s['title']}  {mark[s['status']]}  {s['note']}")
    if agents_note:
        print(f"  项目说明文件：{agents_note}")
    print(f"\n已写入 {out.relative_to(HERE.parent.parent) if HERE.parent.parent in out.parents else out}")
    print("请打开 deliverables/w01/index.html 查看。发布前检查一遍内容，确认没有不想公开的信息。")


if __name__ == "__main__":
    main()
