# -*- coding: utf-8 -*-
import pathlib
html = open("scrum.html", encoding="utf-8").read() if pathlib.Path("scrum.html").exists() else ""
print("scrum.html lama len:", len(html))
# tulis ulang v5 minimal tapi lengkap - tombol dijamin jalan duluan
v5 = """<!DOCTYPE html><html><head><meta charset="utf-8"><title>Scrum v5</title><style>body{font-family:sans-serif;margin:0;font-size:14px}header{padding:12px;border-bottom:1px solid #ddd;display:flex;gap:12px}button{padding:8px 12px;margin:4px}.wrap{display:grid;grid-template-columns:1fr 1fr}.col{padding:14px;border-right:1px solid #ddd;min-height:400px}.card{border:1px solid #ddd;padding:10px;margin:8px 0;border-radius:8px;background:#fff}.card.sub{margin-left:22px;background:#f5f5f5}.sp{background:#e9f2ff;padding:2px 8px;border-radius:99px;font-weight:700}</style></head><body>
<header><b>Scrum v5</b><span id="ver">JS belum jalan</span><button onclick="alert('TOMBOL JALAN')">Test Tombol</button></header>
<div style="padding:10px"><button onclick="buat('Epic')">+ Create Epic</button><button onclick="buat('Task')">+ Create Task</button><button onclick="buat('Feature')">+ Create Feature</button><button onclick="buat('Bugs')">+ Create Bugs</button><button onclick="startSprint()">Start Sprint</button><span id="err" style="color:red"></span></div>
<div class="wrap"><div class="col"><h2>Backlog</h2><div id="backlog">Loading...</div></div><div class="col"><h2>Scrum</h2><div id="scrumSum"></div><div id="scrumList">Scrum kosong</div></div></div>
<script>
window.onerror=function(m){document.getElementById('err').textContent='ERROR: '+m;};
document.getElementById('ver').textContent='JS JALAN - '+new Date().toLocaleTimeString();
let DATA=[];let scrumIds=new Set(JSON.parse(localStorage.getItem('scrum_plan_v1')||'[]'));
function esc(s){return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function flat(){let o=[];DATA.forEach(e=>{o.push({kind:'Epic',epic:e,it:e});(e.children||[]).forEach(c=>{o.push({kind:c.type||'Task',epic:e,it:c});(c.children||[]).forEach(s=>o.push({kind:'Subtask',epic:e,it:s}));});});return o;}
function spOf(it){return parseInt(it.storyPoint||0,10)||0;}
function render(){let all=flat();let bl='',sc='',scItems=[];all.forEach(x=>{let c='<div class="card '+(x.kind==='Subtask'?'sub':'')+'"><b>'+esc(x.it.key||'')+'</b> '+esc(x.it.name)+' <span style="float:right"><span class="sp">'+spOf(x.it)+' SP</span></span><br><small>'+esc(x.epic.name)+' - '+esc(x.kind)+' - '+esc(x.it.assignee||'')+'</small><br><button onclick="buatSub(\\''+x.it.id+'\\')">+ Subtask</button> '+(scrumIds.has(x.it.id)?'<button onclick="pindah(\\''+x.it.id+'\\',false)">Backlog</button>':'<button onclick="pindah(\\''+x.it.id+'\\',true)">Scrum</button>')+'</div>';if(scrumIds.has(x.it.id)){sc+=c;scItems.push(x.it);}else{bl+=c;}});document.getElementById('backlog').innerHTML=bl||'Backlog kosong - klik + Create';document.getElementById('scrumList').innerHTML=sc||'Scrum kosong - klik Scrum di Backlog';let tot=0,per={};scItems.forEach(it=>{tot+=spOf(it);per[it.assignee||'Unassigned']=(per[it.assignee||'Unassigned']||0)+spOf(it);});document.getElementById('scrumSum').innerHTML='<b>Total Scrum: '+tot+' SP - '+scItems.length+' item</b><br>'+Object.entries(per).map(([a,s])=>a+': '+s+' SP').join('<br>');}
function save(){localStorage.setItem('proyek_epics_v1',JSON.stringify(DATA));localStorage.setItem('scrum_plan_v1',JSON.stringify([...scrumIds]));}
function pindah(id,to){if(to)scrumIds.add(id);else scrumIds.delete(id);save();render();}
function buat(type){let nm=prompt('Create '+type+' - Nama:');if(!nm)return;let sp=prompt('Story Point:','3');let ass=prompt('Assignee:','fransiscus.deddy');let obj={id:'N'+Date.now(),key:'SCRUM-'+Math.floor(100+Math.random()*900),name:nm,type:type,status:'To Do',assignee:ass||'',storyPoint:parseInt(sp||'0',10)||0,children:[]};if(type==='Epic')DATA.unshift(obj);else{let e=DATA[0];if(e)e.children.push(obj);else DATA.unshift({id:'E'+Date.now(),name:'Epic untuk '+nm,key:'SCRUM-1',status:'To Do',assignee:ass||'',children:[obj]});}save();render();alert('Berhasil '+type+' "'+nm+'"');}
function buatSub(pid){let nm=prompt('Create Subtask - Nama:');if(!nm)return;let f=flat().find(x=>x.it.id===pid);if(!f)return;if(!f.it.children)f.it.children=[];f.it.children.push({id:'S'+Date.now(),key:'SCRUM-'+Math.floor(100+Math.random()*900),name:nm,type:'Subtask',status:'To Do',assignee:f.it.assignee,storyPoint:1,children:[]});save();render();}
function startSprint(){let n=prompt('Nama Sprint:','SCRUM Sprint 8');if(!n)return;let s=prompt('Start Date:','2026-12-14');let e=prompt('End Date:','2026-12-27');let items=flat().filter(x=>scrumIds.has(x.it.id));let sp=items.reduce((a,x)=>a+spOf(x.it),0);alert('Sprint "'+n+'" disimpan: '+s+' s/d '+e+' - '+items.length+' item - '+sp+' SP');}
fetch('proyek-data.json').then(r=>r.json()).then(j=>{DATA=j;render();}).catch(e=>{document.getElementById('err').textContent='FETCH GAGAL: '+e.message;render();});
render();
</script></body></html>
"""
pathlib.Path("scrum.html").write_text(v5, encoding="utf-8")
print("OK scrum.html v5 dibuat, len:", len(v5))
