# -*- coding: utf-8 -*-
import pathlib
html = """<!DOCTYPE html><html><head><meta charset="utf-8"><title>Scrum Test Create</title><style>body{font-family:sans-serif;padding:20px}button{padding:10px 16px;margin:4px}.card{border:1px solid #ddd;padding:10px;margin:6px 0;border-radius:8px}.sub{margin-left:30px;background:#f5f5f5}</style></head><body>
<h1>Scrum - Test Create (minimal)</h1>
<p>Kalau tombol di bawah ini bisa diklik & muncul prompt, berarti browser kamu sehat.</p>
<button onclick="buat('Epic')">+ Create Epic</button>
<button onclick="buat('Task')">+ Create Task</button>
<button onclick="buat('Feature')">+ Create Feature</button>
<button onclick="buat('Bugs')">+ Create Bugs</button>
<div id="list"></div>
<script>
let items=[];
function buat(type){let nm=prompt('Create '+type+' - Nama:');if(!nm){alert('Dibatalkan / kosong');return;}let sp=prompt('Story Point:','3');let ass=prompt('Assignee:','fransiscus.deddy');let id='N'+Date.now();items.unshift({id,type,name:nm,sp:sp||'0',ass:ass||''});render();}
function buatSub(parentId){let nm=prompt('Create Subtask - Nama:');if(!nm)return;let p=items.find(x=>x.id===parentId);p.subs=p.subs||[];p.subs.push({name:nm});render();}
function render(){document.getElementById('list').innerHTML=items.map(x=>'<div class="card"><b>'+x.type+'</b> '+x.name+' - '+x.sp+' SP - '+x.ass+' <button onclick="buatSub(\\''+x.id+'\\')">+ Subtask</button>'+(x.subs||[]).map(s=>'<div class="sub">↳ Subtask '+s.name+'</div>').join('')+'</div>').join('')||'<p>Belum ada item.</p>';}
render();
</script></body></html>
"""
pathlib.Path("scrum-test.html").write_text(html, encoding="utf-8")
print("OK scrum-test.html dibuat")
