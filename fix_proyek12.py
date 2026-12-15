# -*- coding: utf-8 -*-
import pathlib, re
p = pathlib.Path("proyek.html")
t = p.read_text(encoding="utf-8")
# 1. prog() baru: hitung semua leaf (child + subtask), Done cuma 100% kalau semua leaf Done
old_prog = re.search(r"function prog\(e\)\{.*?\}", t)
print("prog lama ketemu:", bool(old_prog))
t = re.sub(r"function prog\(e\)\{.*?\}", "function prog(e){let tot=0,done=0;e.children.forEach(c=>{const subs=c.children||[];if(subs.length){subs.forEach(s=>{tot++;if(s.status==='Done')done++;});}else{tot++;if(c.status==='Done')done++;}});if(!tot)return e.status==='Done'?100:0;if(e.status==='Done'&&done===tot)return 100;return Math.round(done/tot*100);}", t)
# 2. tambah Task baru ke Epic Done -> Epic balik In Progress
if "if(e.status==='Done')e.status='In Progress';// fix12" not in t:
    t = t.replace("function addChildPrompt(epicId){const e=data.find(x=>x.id===epicId);if(!e)return;", "function addChildPrompt(epicId){const e=data.find(x=>x.id===epicId);if(!e)return;if(e.status==='Done')e.status='In Progress';// fix12")
    print("addChild fix nempel")
# 3. tambah Subtask baru ke Task Done -> Task + Epic balik In Progress
if "if(parent.status==='Done')parent.status='In Progress';// fix12-sub" not in t:
    t = t.replace("function addSubtaskPrompt(eid,cid){const g=getItem(eid,cid,'');if(!g||!g.it)return;const parent=g.it;", "function addSubtaskPrompt(eid,cid){const g=getItem(eid,cid,'');if(!g||!g.it)return;const parent=g.it;if(parent.status==='Done')parent.status='In Progress';// fix12-sub\nconst ep=data.find(x=>x.id===eid);if(ep&&ep.status==='Done')ep.status='In Progress';")
    print("addSubtask fix nempel")
# 4. kalau ada child yang di-ubah dari Done ke belum Done, Epic Done ikut turun (jaga2)
if "if(c.status==='Done'&&v!=='Done'" not in t:
    t = t.replace("function setStatus(eid,cid,v){const e=data.find(x=>x.id===eid);const c=e&&e.children.find(x=>x.id===cid);if(!c)return;c.status=v;save();}", "function setStatus(eid,cid,v){const e=data.find(x=>x.id===eid);const c=e&&e.children.find(x=>x.id===cid);if(!c)return;c.status=v;if(v!=='Done'&&e.status==='Done')e.status='In Progress';save();}")
    print("setStatus fix nempel")
p.write_text(t, encoding="utf-8")
print("OK fix12")
