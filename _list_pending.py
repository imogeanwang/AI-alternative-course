import csv
from pathlib import Path

base = Path(r"C:\Users\ZhuanZ\Desktop\ai4s-portfolio\deliverables\w02\data\macro")
rows = [r for r in csv.DictReader(open(base / "screened.csv", encoding="utf-8-sig")) if r["label"] == "待定"]
print("待定", len(rows))
for i, r in enumerate(rows, 1):
    ab = "有摘要" if (r.get("abstract") or "").strip() else "无摘要"
    print(f"{i:02d}|{r['sources'][:12]:12s}|{r.get('year','')}|{ab}|{r['title'][:92]}")
