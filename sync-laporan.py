import json, urllib.request, datetime, os
today = datetime.date.today().isoformat()
url = "http://127.0.0.1:9130/api/team-status"
data = json.loads(urllib.request.urlopen(url, timeout=5).read())
MAP = {"ina":"ina","jojo":"jojo","ian":"ian","budi":"budi","faisal":"faisal"}
ROLES = {"faisal":"Head PMO","ina":"PM - Ambil data dari Jira","jojo":"PM","ian":"PM","budi":"PM"}
out = {}
for team in data.get("teams", []):
    name = (team.get("name") or team.get("assignee") or "").strip()
    key = MAP.get(name.lower())
    if not key: continue
    c = team.get("counts", {}) or {}
    total = sum(v for k,v in c.items() if isinstance(v,int))
    done = c.get("done",0)
    todo = c.get("todo",0) + c.get("triage",0)
    prog = c.get("running",0) + c.get("ready",0)
    blocked = c.get("blocked",0)
    pct = (done/total*100) if total else 0
    tasks = team.get("tasks", []) or []
    menunggu = [t["title"] for t in tasks if t.get("status") in ("blocked","waiting","todo")][:3]
    if not menunggu:
        menunggu = [f"Status: {team.get('status','-')} - update {today}"]
    out[key] = {
        "ringkasan": f"{ROLES[key]} - Jira {today}: {total} issue, {done} Done ({pct:.1f}%). Data Jira real dari 9130.",
        "menunggu": menunggu,
        "angka": [
            {"label":"Total issue","nilai":f"{total} issue"},
            {"label":"Done","nilai":f"{done} issue ({pct:.1f}%)"},
            {"label":"To Do","nilai":f"{todo} issue"},
            {"label":"In Progress","nilai":f"{prog} issue"},
            {"label":"Blocked","nilai":f"{blocked} issue"},
            {"label":f"{name} Done","nilai":f"{done} tugas"},
            {"label":f"{name} Total","nilai":f"{total} tugas"},
            {"label":"Periode","nilai":"Harian"},
            {"label":"Data Jira","nilai":"Live dari 9130"},
        ]
    }
try:
    old = json.load(open("src/laporan.json"))
    for k,v in old.items():
        out.setdefault(k, v)
except: pass
for fname in ["src/laporan.json","src/laporan-weekly.json","src/laporan-monthly.json","laporan.json"]:
    json.dump(out, open(fname,"w"), indent=2, ensure_ascii=False)
    print(f"OK {fname} - {len(out)} agen")
print(json.dumps({k: v["ringkasan"] for k,v in out.items()}, indent=2, ensure_ascii=False))
