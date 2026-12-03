import json, urllib.request, datetime, pathlib

BASE = pathlib.Path(__file__).parent
URL = "http://127.0.0.1:5174/laporan.json"

# mapping assignee Jira -> key kantor 5173
MAP = {
    "faisal": "faisal", "a.faisal": "faisal", "fransiscus.deddy": "faisal",
    "ina": "ina", "jojo": "jojo", "ian": "ian", "budi": "budi",
}
# fallback: cari dari ai_team di 5174 kalau ada
def load_5174():
    with urllib.request.urlopen(URL, timeout=10) as r:
        return json.load(r)

def parse_dt(s):
    try:
        return datetime.datetime.fromisoformat(s.replace("+0700","+07:00").replace("Z","+00:00"))
    except: return None

def build(data, items, title, periode_label):
    total = len(items)
    done = sum(1 for x in items if x.get("status")=="Done")
    todo = sum(1 for x in items if x.get("status") in ("To Do","Open","Backlog"))
    prog = total - done - todo
    pct = (done/total*100) if total else 0
    out = {}
    # hitung per orang dari assignee
    per = {}
    for x in items:
        a = str(x.get("assignee","")).lower()
        k = MAP.get(a, None)
        if not k:
            # coba match nama depan
            for key in ["faisal","ina","jojo","ian","budi"]:
                if key in a: k=key; break
        if not k: k="faisal"  # default ke Head PMO biar total tetap kehitung
        per.setdefault(k, {"total":0,"done":0})
        per[k]["total"]+=1
        if x.get("status")=="Done": per[k]["done"]+=1
    for key in ["faisal","ina","jojo","ian","budi"]:
        p = per.get(key, {"total":0,"done":0})
        if key=="faisal":
            ringk = f"Head PMO - Jira {title}: {total} issue, {done} Done ({pct:.1f}%). Data Jira real dari 5174."
            menunggu = [f"Status: working - update {title}"]
        else:
            ringk = f"PM - Jira {title}: {total} issue SCRUM, {done} Done, {todo} To Do, {prog} In Progress."
            menunggu = [f"Review {total} issue SCRUM - {periode_label}"]
        out[key] = {
            "ringkasan": ringk,
            "menunggu": menunggu,
            "angka": [
                {"label":"Total issue","nilai":f"{total} issue"},
                {"label":"Done","nilai":f"{done} issue ({pct:.1f}%)" if key=="faisal" else f"{done} issue"},
                {"label":"To Do","nilai":f"{todo} issue"},
                {"label":"In Progress","nilai":f"{prog} issue"},
                {"label":f"{key.capitalize()} Done","nilai":f"{p['done']} tugas"},
                {"label":f"{key.capitalize()} Total","nilai":f"{p['total']} tugas"},
                {"label":"Periode","nilai":periode_label},
                {"label":"Data Jira","nilai":"Live dari 5174"},
            ]
        }
    return out

data = load_5174()
report = data.get("report", [])
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7)))
today_str = now.strftime("%Y-%m-%d")

def in_days(x, n):
    d = parse_dt(x.get("updated_at") or x.get("created_at") or "")
    if not d: return True
    if d.tzinfo is None: d = d.replace(tzinfo=now.tzinfo)
    return (now - d).days <= n

daily = build(data, report, today_str, "Harian")
weekly = build(data, [x for x in report if in_days(x,7)], today_str, "WEEKLY - 7 HARI TERAKHIR")
monthly = build(data, [x for x in report if in_days(x,30)], today_str, "MONTHLY - 30 HARI TERAKHIR")

for name, obj in [("laporan.json",daily),("laporan-weekly.json",weekly),("laporan-monthly.json",monthly)]:
    p = BASE/"src"/name
    p.write_text(json.dumps(obj, indent=2, ensure_ascii=False))
    print(f"OK {name} total {obj['faisal']['angka'][0]['nilai']} done {obj['faisal']['angka'][1]['nilai']}")

print(f"OK sync {today_str} {now.isoformat()} -> src/laporan*.json | daily {len(report)} weekly {len([x for x in report if in_days(x,7)])} monthly {len([x for x in report if in_days(x,30)])}")
