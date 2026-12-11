import json, datetime
today = datetime.date.today().isoformat()
src = "/Users/a.faisal/.hermes/team-office-web/it-dashboard-public/laporan.json"
d = json.load(open(src))
dash = d.get("dashboard", {}) or {}
total = dash.get("total", 0)
done = dash.get("done", 0)
todo = dash.get("todo", 0)
prog = dash.get("in_progress", dash.get("inProgress", 0))
pct = (done/total*100) if total else 0
ROLES = {"faisal":"Head PMO","ina":"PM","jojo":"PM","ian":"PM","budi":"PM"}
out = {}
try:
    old = json.load(open("src/laporan.json"))
except:
    old = {}
for key, role in ROLES.items():
    out[key] = {
        "ringkasan": f"{role} - Jira {today}: {total} issue, {done} Done ({pct:.1f}%). Data Jira real dari 5174.",
        "menunggu": old.get(key, {}).get("menunggu", [f"Status: update {today}"]),
        "angka": [
            {"label":"Total issue","nilai":f"{total} issue"},
            {"label":"Done","nilai":f"{done} issue ({pct:.1f}%)"},
            {"label":"To Do","nilai":f"{todo} issue"},
            {"label":"In Progress","nilai":f"{prog} issue"},
            {"label":"Periode","nilai":"Harian"},
            {"label":"Data Jira","nilai":"Live dari 5174"},
        ]
    }
for fname in ["src/laporan.json","laporan.json"]:
    json.dump(out, open(fname,"w"), indent=2, ensure_ascii=False)
    print(f"OK {fname} - {len(out)} agen dari 5174")
print(f"Total {total} | Done {done} ({pct:.1f}%) | Source 5174")
