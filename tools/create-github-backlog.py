# -*- coding: utf-8 -*-
"""Create LAB-5 backlog on GitHub: issues (epic -> issue -> sub-issue) and a ProjectV2 board.

Usage: python create-github-backlog.py <lab5-root> plan|issues|project
State (issue numbers, ids) is kept in .state/github-ids.json so reruns skip finished work.
"""
import csv
import json
import math
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(sys.argv[1])
OWNER, REPO = "linhnnd-2260", "lab5-yuki-coldchain-backlog"
PROJECT_TITLE = "LAB-5 Yuki Cold Chain — Backlog & Sprint"
STATE_PATH = ROOT / ".state" / "github-ids.json"
CSV_PATH = ROOT / "backlog" / "backlog.csv"
BUFFER = 0.25
CAPACITY = {"Dev-A": 54, "Dev-B": 54, "Dev-C": 54, "Dev-D": 54, "QA": 54, "BrSE": 16}
SPRINTS = [
    ("Sprint 1", "2026-12-14"), ("Sprint 2", "2027-01-04"), ("Sprint 3", "2027-01-18"),
    ("Sprint 4", "2027-02-01"), ("Sprint 5", "2027-02-15"), ("Sprint 6", "2027-03-01"),
]
EPIC_PRIORITY = ["E00", "E01", "E09", "E02", "E05", "E03", "E06", "E04", "E07", "E08", "E10"]
EPICS = {
    "E00": ("Nền tảng & chuyển đổi từ LAB-2", "ADR-001, 002, 004, 009, 010; PREMISE §4"),
    "E01": ("Phân quyền & đăng nhập", "SPEC-YK-001, 013, 112; ADR-003, 011"),
    "E02": ("Master & phiên bản chính sách", "SPEC-YK-011, 015, 111, 208; ADR-007"),
    "E03": ("Nhập hàng", "SPEC-YK-003, 101, 201"),
    "E04": ("Tồn kho & lot", "SPEC-YK-004, 005, 102"),
    "E05": ("Đơn hàng, phân bổ, xuất, POD", "SPEC-YK-006, 007, 008, 103–106, 202–205; ADR-005, 006, 012"),
    "E06": ("Nhiệt độ & deviation", "SPEC-YK-009, 107, 108, 206, 207"),
    "E07": ("Truy xuất", "SPEC-YK-010"),
    "E08": ("Tổng quan & audit", "SPEC-YK-002, 012"),
    "E09": ("Điều xe & giới hạn giờ làm tài xế 2024 (拘束時間)",
            "SPEC-YK-014, 109, 110, 209, 210; ADR-008; PREMISE §3.4"),
    "E10": ("Kiểm thử hệ thống", "15 screen spec SPEC-YK-001..015"),
}
STORIES = {
    "S9.1": "Dữ liệu & quyền điều xe",
    "S9.2": "Lập route bán thủ công",
    "S9.3": "Engine kiểm tra 拘束時間 (SCH_DUTY_CHECK)",
    "S9.4": "API kiểm tra, publish, giờ tích lũy",
    "S9.5": "Màn YK_DISPATCH_BOARD",
    "S9.6": "Test điều xe",
    "S9.7": "Pháp lý 2024: đối chiếu OPS-LAW-01",
}
CONSTRAINT_LABEL = "constraint:2024-driver-hours"
DOD = ("Code và unit test chạy xanh; review bởi 1 người; lỗi trả đúng mã M_xxx; "
       "thao tác ghi dữ liệu có audit; cập nhật spec nếu phát hiện chỗ khác thiết kế.")


def gh(args, input_text=None, retries=3):
    err = ""
    for attempt in range(retries):
        p = subprocess.run(["gh", *args], input=input_text, capture_output=True,
                           text=True, encoding="utf-8")
        if p.returncode == 0:
            return p.stdout
        err = p.stderr.strip()
        if "rate limit" in err.lower() or "502" in err or "abuse" in err.lower():
            time.sleep(20 * (attempt + 1))
            continue
        break
    raise RuntimeError(f"gh {' '.join(args[:4])} failed: {err}")


def graphql(query, **variables):
    payload = json.dumps({"query": query, "variables": variables})
    return json.loads(gh(["api", "graphql", "--input", "-"], input_text=payload))


def load_state():
    return json.loads(STATE_PATH.read_text(encoding="utf-8")) if STATE_PATH.exists() else {}


def save_state(state):
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")


def read_rows():
    with CSV_PATH.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        h = int(r["hours"])
        r["hours_plan"] = math.ceil(h * (1 + BUFFER)) if r["constraint"] == "Y" else h
        r["deps"] = [d.strip() for d in r["depends"].split(";") if d.strip()]
        r["earliest"] = int(r.get("earliest") or 1) - 1
    return rows


def load_swp(state):
    """Reviewed SWP per task: the estimate-swp payload plus tasks added after that run."""
    payload = json.loads((ROOT / ".state" / "swp" / "payload-final.json").read_text(encoding="utf-8"))
    num2key = {v["number"]: k for k, v in state["issues"].items()}
    swp = {num2key[int(i["issueRef"].split("#")[1])]: i["finalSWP"] for i in payload["issues"]}
    extra = json.loads((ROOT / "backlog" / "swp-additions.json").read_text(encoding="utf-8"))
    swp.update({k: v["swp"] for k, v in extra.items()})
    return swp


def plan_sprints(rows):
    by_id = {r["id"]: r for r in rows}
    load = {(o, s): 0 for o in CAPACITY for s in range(len(SPRINTS))}
    done = {}
    pending = sorted(rows, key=lambda r: (EPIC_PRIORITY.index(r["epic"]), r["id"]))
    while pending:
        progressed = False
        for r in list(pending):
            if any(d not in done for d in r["deps"]):
                continue
            earliest = max([done[d] for d in r["deps"]] + [r["earliest"]])
            s = earliest
            while s < len(SPRINTS) - 1 and load[(r["owner"], s)] + r["hours_plan"] > CAPACITY[r["owner"]]:
                s += 1
            load[(r["owner"], s)] += r["hours_plan"]
            done[r["id"]] = s
            r["sprint"] = s
            pending.remove(r)
            progressed = True
            break
        if not progressed:
            raise RuntimeError(f"dependency cycle or unknown dep in {[r['id'] for r in pending]}")
    for r in rows:
        if any(by_id[d]["sprint"] > r["sprint"] for d in r["deps"]):
            raise RuntimeError(f"{r['id']} planned before one of its dependencies")
    over = [(o, s + 1, h) for (o, s), h in load.items() if h > CAPACITY[o]]
    if over:
        print(f"WARNING over capacity (owner, sprint, hours): {over}", file=sys.stderr)
    return load


def cmd_plan():
    rows = read_rows()
    load = plan_sprints(rows)
    print("owner  " + " ".join(f"S{i + 1:>4}" for i in range(len(SPRINTS))))
    for o in CAPACITY:
        print(f"{o:6} " + " ".join(f"{load[(o, s)]:>5}" for s in range(len(SPRINTS))))
    for s in range(len(SPRINTS)):
        ids = [r["id"] for r in rows if r["sprint"] == s]
        print(f"S{s + 1}: {len(ids)} task, {sum(r['hours_plan'] for r in rows if r['sprint'] == s)}h: {' '.join(ids)}")
    return rows


def ensure_labels():
    wanted = {"epic": "5319e7", "story": "1d76db", "task": "c5def5", CONSTRAINT_LABEL: "d93f0b"}
    for t in ["be", "fe", "db", "infra", "test", "doc"]:
        wanted[f"area:{t}"] = "bfdadc"
    for code in EPICS:
        wanted[f"epic:{code}"] = "fbca04"
    existing = {l["name"] for l in json.loads(gh(["label", "list", "-R", f"{OWNER}/{REPO}", "--limit", "200", "--json", "name"]))}
    for name, color in wanted.items():
        if name not in existing:
            gh(["label", "create", name, "-R", f"{OWNER}/{REPO}", "--color", color])


def create_issue(state, key, title, body, labels):
    if key in state["issues"]:
        return state["issues"][key]
    args = ["api", f"repos/{OWNER}/{REPO}/issues", "-X", "POST", "-f", f"title={title}", "-f", f"body={body}"]
    for l in labels:
        args += ["-f", f"labels[]={l}"]
    try:
        res = json.loads(gh(args, retries=1))
    except RuntimeError:
        recent = json.loads(gh(["api", f"repos/{OWNER}/{REPO}/issues?state=all&per_page=20&sort=created&direction=desc"]))
        res = next((i for i in recent if i["title"] == title), None)
        if res is None:
            raise
    state["issues"][key] = {"number": res["number"], "id": res["id"], "node_id": res["node_id"], "url": res["html_url"]}
    save_state(state)
    time.sleep(1.2)
    return state["issues"][key]


def link_sub(state, parent_key, child_key):
    link = f"{parent_key}>{child_key}"
    if link in state["links"]:
        return
    parent, child = state["issues"][parent_key], state["issues"][child_key]
    gh(["api", f"repos/{OWNER}/{REPO}/issues/{parent['number']}/sub_issues", "-X", "POST",
        "-F", f"sub_issue_id={child['id']}"])
    state["links"].append(link)
    save_state(state)


def task_body(r, num_of):
    deps = ", ".join(f"#{num_of[d]} ({d})" for d in r["deps"]) or "Không có"
    lines = [
        f"**Mã task:** {r['id']} · **Epic:** {r['epic']} · **Loại:** {r['type']}",
        "", "## Việc cần làm", r["title"],
        "", "## Phạm vi và tiêu chí xong", f"- {r['note']}", f"- Chung: {DOD}",
        "", "## Spec nguồn (LAB-4)", r["source"],
        "", "## Phụ thuộc", deps,
    ]
    if r["constraint"] == "Y":
        lines += ["", "## Ràng buộc giờ làm tài xế 2024",
                  "Task chịu ràng buộc giới hạn giờ làm tài xế xe tải từ 2024. "
                  "Thiết kế điều xe chỉ đóng băng sau khi có kết quả đối chiếu OPS-LAW-01, "
                  "nên phần này có thể phải sửa theo kết quả đó."]
    return "\n".join(lines)


def cmd_issues():
    rows = cmd_plan()
    state = load_state()
    state.setdefault("issues", {})
    state.setdefault("links", [])
    ensure_labels()
    for code, (name, specs) in EPICS.items():
        body = (f"## Epic {code} — {name}\n\nSpec LAB-4: {specs}\n\n"
                "Issue con là các task đã ước lượng; tổng SWP và giờ của epic bằng tổng các issue con.")
        if code == "E09":
            body += ("\n\n## Ràng buộc đặc thù\nEpic chứa toàn bộ phần chịu giới hạn giờ làm tài xế 2024: "
                     "dữ liệu điều xe, engine kiểm tra 拘束時間, cổng publish, màn điều xe, test và đối chiếu pháp lý.")
        labels = ["epic", f"epic:{code}"] + ([CONSTRAINT_LABEL] if code == "E09" else [])
        create_issue(state, code, f"[{code}] Epic: {name}", body, labels)
    for skey, sname in STORIES.items():
        body = (f"## Nhóm việc {skey} — {sname}\n\nThuộc epic E09. Tách nhóm này thành sub-issue vì "
                "gồm nhiều phần kiểm tra/xử lý độc lập, mỗi phần cần test riêng.")
        create_issue(state, skey, f"[E09][{skey}] {sname}", body, ["story", "epic:E09", CONSTRAINT_LABEL])
    num_of = {}
    for r in rows:
        labels = ["task", f"epic:{r['epic']}", f"area:{r['type']}"]
        if r["constraint"] == "Y":
            labels.append(CONSTRAINT_LABEL)
        info = create_issue(state, r["id"], f"[{r['epic']}][{r['id']}] {r['title']}", task_body(r, {d: '?' for d in r['deps']}), labels)
        num_of[r["id"]] = info["number"]
    for r in rows:
        if state.get("body_done", {}).get(r["id"]):
            continue
        gh(["api", f"repos/{OWNER}/{REPO}/issues/{num_of[r['id']]}", "-X", "PATCH", "-f", f"body={task_body(r, num_of)}"])
        state.setdefault("body_done", {})[r["id"]] = True
        save_state(state)
    for skey in STORIES:
        link_sub(state, "E09", skey)
    for r in rows:
        link_sub(state, r["parent"] or r["epic"], r["id"])
    print(f"issues={len(state['issues'])} links={len(state['links'])}")


SET_FIELD = """mutation($p:ID!,$i:ID!,$f:ID!,$v:ProjectV2FieldValue!){
 updateProjectV2ItemFieldValue(input:{projectId:$p,itemId:$i,fieldId:$f,value:$v}){projectV2Item{id}}}"""


def set_fields_batch(project_id, updates):
    """updates: list of (item_id, field_id, value_dict). Sent 25 per request via aliases."""
    for i in range(0, len(updates), 25):
        chunk = updates[i:i + 25]
        parts = []
        for j, (item, field, value) in enumerate(chunk):
            v = json.dumps(value).replace('"number"', "number").replace('"singleSelectOptionId"', "singleSelectOptionId") \
                .replace('"iterationId"', "iterationId").replace('"text"', "text")
            parts.append(f'u{j}: updateProjectV2ItemFieldValue(input:{{projectId:"{project_id}",itemId:"{item}",'
                         f'fieldId:"{field}",value:{v}}}){{projectV2Item{{id}}}}')
        graphql("mutation{" + "\n".join(parts) + "}")


def project_fields(project_id):
    q = """query($p:ID!){node(id:$p){... on ProjectV2{fields(first:50){nodes{
      ... on ProjectV2FieldCommon{id name dataType}
      ... on ProjectV2SingleSelectField{options{id name}}
      ... on ProjectV2IterationField{configuration{iterations{id title startDate}}}}}}}}"""
    return {f["name"]: f for f in graphql(q, p=project_id)["data"]["node"]["fields"]["nodes"] if f}


def cmd_project():
    rows = cmd_plan()
    state = load_state()
    if "project" not in state:
        res = json.loads(gh(["project", "create", "--owner", OWNER, "--title", PROJECT_TITLE, "--format", "json"]))
        state["project"] = {"number": res["number"], "id": res["id"], "url": res["url"]}
        save_state(state)
        gh(["project", "edit", str(res["number"]), "--owner", OWNER, "--visibility", "PUBLIC",
            "--description", "LAB-5 Product B: epic → issue → sub-issue, SWP, giờ ước lượng, sprint giả lập"])
        gh(["project", "link", str(res["number"]), "--owner", OWNER, "--repo", f"{OWNER}/{REPO}"])
    pnum, pid = str(state["project"]["number"]), state["project"]["id"]
    fields = project_fields(pid)
    if "SWP" not in fields:
        gh(["project", "field-create", pnum, "--owner", OWNER, "--name", "SWP", "--data-type", "NUMBER"])
    if "Giờ ước lượng" not in fields:
        gh(["project", "field-create", pnum, "--owner", OWNER, "--name", "Giờ ước lượng", "--data-type", "NUMBER"])
    if "Phụ trách (giả định)" not in fields:
        gh(["project", "field-create", pnum, "--owner", OWNER, "--name", "Phụ trách (giả định)",
            "--data-type", "SINGLE_SELECT", "--single-select-options", ",".join(CAPACITY)])
    if "Sprint" not in fields:
        graphql("""mutation($p:ID!,$its:[ProjectV2Iteration!]!){createProjectV2Field(input:{
          projectId:$p,dataType:ITERATION,name:"Sprint",
          iterationConfiguration:{startDate:"2026-12-14",duration:14,iterations:$its}}){projectV2Field{... on ProjectV2IterationField{id}}}}""",
                p=pid, its=[{"title": t, "startDate": d, "duration": 14} for t, d in SPRINTS])
    fields = project_fields(pid)
    status = fields["Status"]
    names = [o["name"] for o in status["options"]]
    if names not in (["Todo", "In Progress", "Done"], ["Todo", "In Progress", "In Review", "Blocked", "Done"]):
        raise RuntimeError(f"Status options were changed by hand ({names}); fix them on the board first")
    if names == ["Todo", "In Progress", "Done"]:
        graphql("""mutation($f:ID!,$o:[ProjectV2SingleSelectFieldOptionInput!]!){updateProjectV2Field(input:{
          fieldId:$f,singleSelectOptions:$o}){projectV2Field{... on ProjectV2SingleSelectField{id}}}}""",
                f=status["id"], o=[{"name": n, "color": c, "description": d} for n, c, d in [
                    ("Todo", "GRAY", "Chưa làm"), ("In Progress", "YELLOW", "Đang làm"),
                    ("In Review", "BLUE", "Chờ review"), ("Blocked", "RED", "Bị chặn"), ("Done", "GREEN", "Xong")]])
        fields = project_fields(pid)
    state.setdefault("items", {})
    new_items = set()
    for key, info in state["issues"].items():
        if key not in state["items"]:
            new_items.add(key)
            res = json.loads(gh(["project", "item-add", pnum, "--owner", OWNER, "--url", info["url"], "--format", "json"]))
            state["items"][key] = res["id"]
            save_state(state)
    owner_opt = {o["name"]: o["id"] for o in fields["Phụ trách (giả định)"]["options"]}
    todo = next(o["id"] for o in fields["Status"]["options"] if o["name"] == "Todo")
    its = {it["title"]: it["id"] for it in fields["Sprint"]["configuration"]["iterations"]}
    updates = []
    for r in rows:
        item = state["items"][r["id"]]
        updates += [
            (item, fields["Phụ trách (giả định)"]["id"], {"singleSelectOptionId": owner_opt[r["owner"]]}),
            (item, fields["Sprint"]["id"], {"iterationId": its[SPRINTS[r["sprint"]][0]]}),
        ]
    for key in new_items:
        updates.append((state["items"][key], fields["Status"]["id"], {"singleSelectOptionId": todo}))
    set_fields_batch(pid, updates)
    print(f"project={state['project']['url']} items={len(state['items'])} updates={len(updates)}")


if __name__ == "__main__":
    {"plan": cmd_plan, "issues": cmd_issues, "project": cmd_project}[sys.argv[2]]()
