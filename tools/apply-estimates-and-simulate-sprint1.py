# -*- coding: utf-8 -*-
"""Write SWP + hours to the Project, apply the simulated Sprint 1 statuses, and build burndown data/SVG.

Usage: python apply-estimates-and-simulate-sprint1.py <lab5-root> [--dry-run]
SWP comes from the validated estimate-swp payload; hours from backlog.csv (direct estimate, +25% for 2024 tasks).
"""
import csv
import importlib.util
import json
import math
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
DRY = "--dry-run" in sys.argv
spec = importlib.util.spec_from_file_location("cgb", ROOT / "tools" / "create-github-backlog.py")
cgb = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], str(ROOT), "noop"]
spec.loader.exec_module(cgb)

DAYS = ["14/12", "15/12", "16/12", "17/12", "18/12", "21/12", "22/12", "23/12", "24/12", "25/12"]
# Simulated Sprint 1 outcome: task -> (status, day index finished or None)
SPRINT1 = {
    "T-004": ("Done", 1), "T-110": ("Done", 2), "T-001": ("Done", 3), "T-003": ("Done", 3),
    "T-002": ("Done", 4), "T-006": ("Done", 4), "T-117": ("Done", 4), "T-011": ("Done", 5),
    "T-017": ("Done", 6), "T-015": ("Done", 6), "T-005": ("Done", 7),
    "T-013": ("In Review", None), "T-114": ("In Review", None),
    "T-012": ("In Progress", None), "T-021": ("In Progress", None), "T-018": ("In Progress", None),
    "T-141": ("In Progress", None), "T-131": ("In Progress", None),
    "T-016": ("Todo", None), "T-027": ("Todo", None), "T-093": ("Todo", None),
    "T-102": ("Todo", None), "T-142": ("Todo", None),
}
PARENT_STATUS = {"E00": "In Progress", "E01": "In Progress", "E02": "In Progress",
                 "E09": "In Progress", "E10": "In Progress", "S9.3": "In Progress",
                 "S9.7": "In Progress"}


def load():
    state = cgb.load_state()
    swp = cgb.load_swp(state)
    rows = cgb.read_rows()
    cgb.plan_sprints(rows)
    return state, swp, rows


def rollups(rows, swp):
    agg = {}
    for r in rows:
        for key in filter(None, [r["parent"], r["epic"]]):
            a = agg.setdefault(key, [0, 0])
            a[0] += swp[r["id"]]
            a[1] += r["hours_plan"]
    return agg


def burndown(rows, swp):
    s1 = [r for r in rows if r["sprint"] == 0]
    if set(SPRINT1) != {r["id"] for r in s1}:
        raise RuntimeError(f"Sprint 1 plan changed: {set(SPRINT1) ^ {r['id'] for r in s1}}")
    total = sum(swp[r["id"]] for r in s1)
    out = []
    for d, day in enumerate(DAYS):
        done = sum(swp[t] for t, (st, fin) in SPRINT1.items() if st == "Done" and fin <= d)
        ideal = round(total * (1 - (d + 1) / len(DAYS)), 1)
        out.append({"day": day, "ideal": ideal, "actual": total - done})
    status = {}
    for r in s1:
        st = SPRINT1[r["id"]][0]
        e = status.setdefault(st, {"issues": 0, "swp": 0, "hours": 0, "ids": []})
        e["issues"] += 1
        e["swp"] += swp[r["id"]]
        e["hours"] += r["hours_plan"]
        e["ids"].append(r["id"])
    return {"total": total, "start": total, "days": out, "status": status}


def svg(bd):
    w, h, l, r_, t, b = 720, 380, 56, 120, 72, 44
    pw, ph = w - l - r_, h - t - b
    ymax = max(10, math.ceil(bd["total"] / 10) * 10)
    n = len(bd["days"])
    x = lambda i: l + pw * i / n
    y = lambda v: t + ph * (1 - v / ymax)
    ideal = [(x(0), y(bd["total"]))] + [(x(i + 1), y(d["ideal"])) for i, d in enumerate(bd["days"])]
    actual = [(x(0), y(bd["total"]))] + [(x(i + 1), y(d["actual"])) for i, d in enumerate(bd["days"])]
    pts = lambda ps: " ".join(f"{a:.1f},{c:.1f}" for a, c in ps)
    g = []
    for v in range(0, ymax + 1, 10):
        g.append(f'<line x1="{l}" x2="{l + pw}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="#e7e7e7" stroke-width="1"/>'
                 f'<text x="{l - 8}" y="{y(v) + 4:.1f}" text-anchor="end" font-size="12" fill="#666666">{v}</text>')
    labels = ["Bắt đầu"] + [d["day"] for d in bd["days"]]
    for i, lab in enumerate(labels):
        g.append(f'<text x="{x(i):.1f}" y="{t + ph + 18}" text-anchor="middle" font-size="11" fill="#666666">{lab}</text>')
    last = bd["days"][-1]
    dots = "".join(f'<circle cx="{a:.1f}" cy="{c:.1f}" r="4" fill="#257de0" stroke="#ffffff" stroke-width="2"/>' for a, c in actual)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d" font-family="Segoe UI, Arial, sans-serif">
<title id="t">Burndown Sprint 1 (giả lập) — SWP còn lại theo ngày</title>
<desc id="d">Bắt đầu {bd["total"]} SWP. Cuối sprint còn {last["actual"]} SWP, kế hoạch lý tưởng về 0.</desc>
<rect width="{w}" height="{h}" fill="#ffffff"/>
<text x="{l}" y="22" font-size="15" font-weight="600" fill="#191919">Burndown Sprint 1 — SWP còn lại (dữ liệu giả lập)</text>
<text x="{l}" y="38" font-size="11" fill="#666666">Chỉ tính issue Done; In Review chưa trừ. 14/12 – 25/12/2026, 10 ngày làm việc.</text>
{"".join(g)}
<line x1="{l}" x2="{l + pw}" y1="{t + ph}" y2="{t + ph}" stroke="#c2c2c2" stroke-width="1"/>
<polyline points="{pts(ideal)}" fill="none" stroke="#666666" stroke-width="2" stroke-dasharray="6 4"/>
<polyline points="{pts(actual)}" fill="none" stroke="#257de0" stroke-width="2"/>
{dots}
<text x="{x(n) + 8:.1f}" y="{y(0) + 4:.1f}" font-size="12" fill="#666666">Lý tưởng: 0</text>
<text x="{x(n) + 8:.1f}" y="{y(last["actual"]) + 4:.1f}" font-size="12" fill="#191919">Thực tế: {last["actual"]}</text>
<g font-size="12" fill="#191919"><line x1="{l + pw - 210}" x2="{l + pw - 186}" y1="{t - 18}" y2="{t - 18}" stroke="#257de0" stroke-width="2"/><text x="{l + pw - 180}" y="{t - 14}">Thực tế</text>
<line x1="{l + pw - 120}" x2="{l + pw - 96}" y1="{t - 18}" y2="{t - 18}" stroke="#666666" stroke-width="2" stroke-dasharray="6 4"/><text x="{l + pw - 90}" y="{t - 14}">Lý tưởng</text></g>
</svg>'''


def apply_project(state, swp, rows, agg):
    pid = state["project"]["id"]
    fields = cgb.project_fields(pid)
    st_opt = {o["name"]: o["id"] for o in fields["Status"]["options"]}
    ups = []
    for r in rows:
        item = state["items"][r["id"]]
        ups.append((item, fields["SWP"]["id"], {"number": swp[r["id"]]}))
        ups.append((item, fields["Giờ ước lượng"]["id"], {"number": r["hours_plan"]}))
        if r["id"] in SPRINT1:
            ups.append((item, fields["Status"]["id"], {"singleSelectOptionId": st_opt[SPRINT1[r["id"]][0]]}))
    for key, (s, hrs) in agg.items():
        item = state["items"][key]
        ups.append((item, fields["SWP"]["id"], {"number": s}))
        ups.append((item, fields["Giờ ước lượng"]["id"], {"number": hrs}))
        ups.append((item, fields["Status"]["id"], {"singleSelectOptionId": st_opt[PARENT_STATUS.get(key, "Todo")]}))
    cgb.set_fields_batch(pid, ups)
    for t, (st, _) in SPRINT1.items():
        if st == "Done" and not state.get("closed", {}).get(t):
            num = str(state["issues"][t]["number"])
            cgb.gh(["issue", "close", num, "-R", f"{cgb.OWNER}/{cgb.REPO}", "--reason", "completed",
                    "--comment", "Done trong Sprint 1 (giả lập LAB-5)."])
            state.setdefault("closed", {})[t] = True
            cgb.save_state(state)
        elif st != "Done" and state.get("closed", {}).get(t):
            num = str(state["issues"][t]["number"])
            cgb.gh(["issue", "reopen", num, "-R", f"{cgb.OWNER}/{cgb.REPO}",
                    "--comment", "Mở lại: kịch bản Sprint 1 giả lập được người duyệt sửa, issue chưa xong."])
            del state["closed"][t]
            cgb.save_state(state)
    return len(ups)


def main():
    state, swp, rows = load()
    agg = rollups(rows, swp)
    bd = burndown(rows, swp)
    out = ROOT / "progress"
    out.mkdir(exist_ok=True)
    (out / "sprint1-burndown.svg").write_text(svg(bd), encoding="utf-8")
    (ROOT / ".state" / "sprint1.json").write_text(json.dumps({"burndown": bd, "rollups": agg}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(bd, ensure_ascii=False))
    if not DRY:
        print("updates", apply_project(state, swp, rows, agg))


if __name__ == "__main__":
    main()
