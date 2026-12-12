"""Write docs/STATUS.md: every unverified cell, its state, and the hold table.

Holds are kept in data/holds.csv (id,column,reason,tried). A cell listed there is
'保留'; any other unverified cell is '未着手'. Run after every change:
    python scripts/status.py
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from validate import missing  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(ROOT, "data/products.csv"), encoding="utf-8")))
holds_path = os.path.join(ROOT, "data/holds.csv")
holds = {}
if os.path.exists(holds_path):
    for h in csv.DictReader(open(holds_path, encoding="utf-8")):
        holds[(h["id"], h["column"])] = h

done = {"JP": 0, "KR": 0}
todo, held = [], []
for r in rows:
    m = missing(r)
    if not m:
        done[r["country"]] += 1
    for c in m:
        (held if (r["id"], c) in holds else todo).append((r["id"], r["brand"], c))

out = ["# APIX STATUS", "",
       f"- 全項目確認済み：日本 {done['JP']} 件 / 韓国 {done['KR']} 件（目標 各40件以上）",
       f"- 未確認セル：{len(todo)}（保留 {len(held)}）", "",
       "## 未確認セル（上から順に進める）", "", "| id | brand | 列 | 状態 |", "|---|---|---|---|"]
out += [f"| {i} | {b} | {c} | 未着手 |" for i, b, c in todo]
out += ["", "## 保留表", "", "| id | 列 | 理由 | 試した手順 |", "|---|---|---|---|"]
out += [f"| {h['id']} | {h['column']} | {h['reason']} | {h['tried']} |" for h in holds.values()]
open(os.path.join(ROOT, "docs/STATUS.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print(f"done JP={done['JP']} KR={done['KR']} todo={len(todo)} held={len(held)}")
