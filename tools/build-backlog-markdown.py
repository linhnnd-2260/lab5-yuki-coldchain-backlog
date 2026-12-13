# -*- coding: utf-8 -*-
"""Render backlog/backlog.md from backlog.csv, the reviewed SWP payload and the GitHub issue numbers.

Usage: python build-backlog-markdown.py <lab5-root>
"""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
spec = importlib.util.spec_from_file_location("cgb", ROOT / "tools" / "create-github-backlog.py")
cgb = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], str(ROOT), "noop"]
spec.loader.exec_module(cgb)


def main():
    state = cgb.load_state()
    payload = json.loads((ROOT / ".state/swp/payload-final.json").read_text(encoding="utf-8"))
    num2key = {v["number"]: k for k, v in state["issues"].items()}
    swp = {num2key[int(i["issueRef"].split("#")[1])]: i["finalSWP"] for i in payload["issues"]}
    rows = cgb.read_rows()
    cgb.plan_sprints(rows)
    num = lambda k: state["issues"][k]["number"]
    tot = lambda rs, f: sum(f(r) for r in rs)
    out = ["# Backlog LAB-5 — Product B (Yuki Cold Chain)\n",
           "Sinh từ `backlog/backlog.csv` bằng `tools/build-backlog-markdown.py`. "
           "Giờ KH = giờ gốc, cộng 25% với task 🚚 (ràng buộc giờ làm tài xế 2024).\n",
           "## Tổng hợp theo epic\n",
           "| Epic | Issue | Số task | SWP | Giờ gốc | Giờ KH |", "|---|---|---:|---:|---:|---:|"]
    for code, (name, _) in cgb.EPICS.items():
        er = [r for r in rows if r["epic"] == code]
        out.append(f"| {code} — {name} | #{num(code)} | {len(er)} | {tot(er, lambda r: swp[r['id']])} | "
                   f"{tot(er, lambda r: int(r['hours']))} | {tot(er, lambda r: r['hours_plan'])} |")
    out.append(f"| **Tổng** | | **{len(rows)}** | **{tot(rows, lambda r: swp[r['id']])}** | "
               f"**{tot(rows, lambda r: int(r['hours']))}** | **{tot(rows, lambda r: r['hours_plan'])}** |\n")
    for code, (name, src) in cgb.EPICS.items():
        er = [r for r in rows if r["epic"] == code]
        out += [f"## {code} — {name} (#{num(code)})\n", f"Spec nguồn: {src}\n",
                "| Issue | Story | Task | Loại | Phụ trách | SWP | Giờ gốc | Giờ KH | Sprint | Phụ thuộc |",
                "|---|---|---|---|---|---:|---:|---:|---|---|"]
        for r in er:
            story = f"{r['parent']} (#{num(r['parent'])})" if r["parent"] else "—"
            deps = ", ".join(f"#{num(d)}" for d in r["deps"]) or "—"
            mark = "🚚 " if r["constraint"] == "Y" else ""
            out.append(f"| #{num(r['id'])} | {story} | {mark}{r['id']} {r['title']} | {r['type']} | {r['owner']} | "
                       f"{swp[r['id']]} | {r['hours']} | {r['hours_plan']} | S{r['sprint'] + 1} | {deps} |")
        out.append("")
    (ROOT / "backlog" / "backlog.md").write_text("\n".join(out), encoding="utf-8")
    print("rows", len(rows))


if __name__ == "__main__":
    main()
