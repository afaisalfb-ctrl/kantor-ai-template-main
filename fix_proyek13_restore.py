# -*- coding: utf-8 -*-
import pathlib, json, re, collections
p = pathlib.Path("proyek.html")
t = p.read_text(encoding="utf-8")
d = json.load(open("laporan-jira.json"))
items = d.get("active_tasks") or d.get("board") or []
print("total item Jira:", len(items))
print("contoh item:", items[0] if items else None)
def clean_assignee(a):
    if not a: return "Unassigned"
    if isinstance(a, dict): return a.get("name") or a.get("displayName") or a.get("email") or "Unassigned"
    return str(a)
def map_status(s, js):
    s = (s or js or "").strip()
    low = s.lower()
    if "done" in low or "selesai" in low or low == "done": return "Done"
    if "progress" in low or "jalan" in low: return "In Progress"
    if "review" in low: return "In Review"
    if "to do" in low or "todo" in low or "open" in low or "backlog" in low: return "To Do"
    return "To Do" if not s else s[:20]
def map_type(it):
    it = (it or "").lower()
    if "bug" in it: return "Bugs"
    if "feature" in it or "epic" in it: return "Feature"
    if "story" in it: return "Story"
    return "Task"
# group per sprint -> Epic
groups = collections.OrderedDict()
for it in items:
    sprint = it.get("sprint") or "Tanpa Sprint"
    groups.setdefault(sprint, []).append(it)
epics = []
for sprint, lst in groups.items():
    children = []
    for it in lst:
        children.append({
            "id": str(it.get("id") or ("C"+str(len(children)))),
            "key": str(it.get("id") or ""),
            "name": str(it.get("title") or "Tanpa judul"),
            "type": map_type(it.get("issuetype")),
            "status": map_status(it.get("status"), it.get("jira_status")),
            "assignee": clean_assignee(it.get("assignee")),
            "date": str(it.get("date") or it.get("created_at") or "2026-12-13")[:10],
            "startDate": str(it.get("date") or it.get("created_at") or "2026-12-13")[:10],
            "dueDate": str(it.get("date") or it.get("created_at") or "2026-12-13")[:10],
            "storyPoint": 0, "labels": "", "sprint": sprint,
            "pic": clean_assignee(it.get("assignee")),
            "description": "", "children": []
        })
    # Epic = Sprint-nya, assignee = orang paling banyak di sprint itu
    cnt = collections.Counter(c["assignee"] for c in children)
    top = cnt.most_common(1)[0][0] if cnt else "Unassigned"
    epics.append({
        "id": "E-"+re.sub(r"[^A-Za-z0-9]+","-",sprint),
        "name": sprint,
        "key": "SPRINT-"+str(len(epics)+1),
        "status": "Done" if all(c["status"]=="Done" for c in children) else "In Progress",
        "assignee": top,
        "date": children[0]["date"] if children else "2026-12-13",
        "startDate": children[0]["date"] if children else "2026-12-13",
        "dueDate": children[-1]["date"] if children else "2026-12-13",
        "storyPoint": 0, "labels": "", "sprint": sprint,
        "pic": top, "description": "", "children": children
    })
print("epic dibuat:", len(epics), "total child:", sum(len(e["children"]) for e in epics))
js_data = json.dumps(epics, ensure_ascii=False)
# ganti seed() lama dengan data Jira real
t = re.sub(r"function seed\(\)\{return \[.*?\];\}", "function seed(){return "+js_data+";}", t, flags=re.S)
# teamList: dahulukan ai_team dari laporan-jira.json
team_names = [x.get("name") for x in d.get("ai_team",[]) if x.get("name")]
print("team dari ai_team:", team_names)
if team_names:
    js_team = json.dumps(team_names, ensure_ascii=False)
    # sisipkan di awal teamList()
    t = t.replace("function teamList(){", "function teamList(){try{let _t="+js_team+";if(_t.length)return _t;}catch(e){}")
# tambah tombol Export/Import + auto-backup di save()
if "exportData" not in t:
    t = t.replace("function save(){localStorage.setItem(KEY,JSON.stringify(data));render();}", "function save(){localStorage.setItem(KEY,JSON.stringify(data));try{localStorage.setItem(KEY+'_backup_'+new Date().toISOString().slice(0,10),JSON.stringify(data));localStorage.setItem(KEY+'_backup',JSON.stringify(data));}catch(e){}render();}\nfunction exportData(){const b=new Blob([JSON.stringify(data,null,2)],{type:'application/json'});const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='proyek-backup-'+new Date().toISOString().slice(0,10)+'.json';a.click();}\nfunction importData(){const i=document.createElement('input');i.type='file';i.accept='.json';i.onchange=()=>{const f=i.files[0];if(!f)return;const r=new FileReader();r.onload=()=>{try{let j=JSON.parse(r.result);if(Array.isArray(j))data=j;else if(j.data)data=j.data;else throw new Error('format salah');save();alert('Import berhasil: '+data.length+' Epic');}catch(e){alert('Import gagal: '+e.message);}};r.readAsText(f);};i.click();}\nfunction restoreBackup(){try{let b=localStorage.getItem(KEY+'_backup');if(!b){alert('Tidak ada backup');return;}data=JSON.parse(b);save();alert('Restore dari backup berhasil');}catch(e){alert('Restore gagal');}}")
    # tambah tombol di topbar (setelah tombol Reset)
    t = t.replace('<button onclick="resetFilter()">Reset</button>', '<button onclick="resetFilter()">Reset</button><button onclick="exportData()" title="Download backup JSON">⬇ Export</button><button onclick="importData()" title="Import dari JSON">⬆ Import</button><button onclick="restoreBackup()" title="Kembalikan dari backup otomatis">↩ Restore</button>')
    print("tombol Export/Import nempel")
# simpan backup file juga di disk
pathlib.Path("proyek-backup.json").write_text(json.dumps(epics, ensure_ascii=False, indent=2), encoding="utf-8")
p.write_text(t, encoding="utf-8")
print("OK fix13 restore, epic:", len(epics))
