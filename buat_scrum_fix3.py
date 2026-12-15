# -*- coding: utf-8 -*-
import pathlib, json
# pastikan ada file data terpisah
if not pathlib.Path("proyek-data.json").exists():
    data = json.load(open("proyek-backup.json"))
    pathlib.Path("proyek-data.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print("proyek-data.json dibuat dari backup")
html = r"""<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Scrum - Sprint Planning</title>
<style>*{box-sizing:border-box}body{font-family:-apple-system,system-ui,sans-serif;margin:0;font-size:14px;color:#172b4d}
header{display:flex;gap:14px;padding:12px 18px;border-bottom:1px solid #dfe1e6;align-items:center}header a{color:#0052cc;text-decoration:none;font-weight:600}
.topbar{display:flex;gap:8px;flex-wrap:wrap;padding:10px 18px;border-bottom:1px solid #dfe1e6;position:sticky;top:0;background:#fff;z-index:5}
input,select,button{padding:7px 10px;border:1px solid #dfe1e6;border-radius:6px;font-size:13px;background:#fff}button{cursor:pointer}button.pri{background:#0052cc;color:#fff;border-color:#0052cc}button.green{background:#00875a;color:#fff;border-color:#00875a}
.wrap{display:grid;grid-template-columns:1fr 1fr;min-height:80vh}.col{padding:14px;border-right:1px solid #dfe1e6;min-height:400px}.col.drag-over{background:#e9f2ff;outline:2px dashed #0052cc}
.col h2{margin:0 0 6px}.muted{color:#5e6c84;font-size:12px}
.card{border:1px solid #dfe1e6;border-radius:10px;padding:10px;margin:8px 0;background:#fff;cursor:grab}.card.epic{border-left:5px solid #403294}.card.sub{margin-left:22px;background:#fafbfc}
.ava{width:24px;height:24px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:11px}
.sp{background:#e9f2ff;color:#0052cc;font-weight:700;border-radius:99px;padding:2px 8px;font-size:12px}
.sum{border:1px solid #dfe1e6;border-radius:10px;padding:10px;background:#f4f5f7;margin:10px 0}.sumrow{display:flex;justify-content:space-between;padding:4px 0;border-bottom:1px solid #eee}
.banner{background:#e6fcff;border:1px solid #00b8d9;border-radius:10px;padding:10px;margin:10px 0}
@media(max-width:900px){.wrap{grid-template-columns:1fr}}
</style></head><body>
<header><a href="dashboard-jira-baru.html">Beranda</a><a href="board.html">Board</a><a href="proyek.html">Proyek</a><b>Scrum</b><span class="muted">v4 - data via fetch</span></header>
<div class="topbar"><button onclick="alert('TOMBOL JALAN - JS hidup!')">🔍 Test Tombol</button><input id="q" placeholder="Cari..." style="min-width:230px" oninput="render()"><span class="muted" id="count"></span><button class="green" style="margin-left:auto" onclick="startSprint()">▶ Start Sprint</button></div>
<div id="activeBanner"></div>
<div class="wrap">
<div class="col" id="colBacklog" ondragover="event.preventDefault();this.classList.add('drag-over')" ondragleave="this.classList.remove('drag-over')" ondrop="dropIt(event,'backlog')"><h2>📋 Backlog</h2><div class="muted">Task yang belum masuk sprint. Geser ke kanan atau klik → Scrum.</div><div style="margin:8px 0"><button onclick="buat('Epic')">+ Create Epic</button> <button onclick="buat('Task')">+ Create Task</button> <button onclick="buat('Feature')">+ Create Feature</button> <button onclick="buat('Bugs')">+ Create Bugs</button></div><div id="backlog"><p class="muted">Loading data...</p></div></div>
<div class="col" id="colScrum" style="background:#f8fafc" ondragover="event.preventDefault();this.classList.add('drag-over')" ondragleave="this.classList.remove('drag-over')" ondrop="dropIt(event,'scrum')"><h2>🏃 Scrum <span class="muted">- Sprint yang akan jalan</span></h2><div class="muted">Geser card dari Backlog ke sini.</div><div id="scrumSum"></div><div id="scrumList"></div></div></div>
<script>
let DATA=[];let scrumIds=new Set();let active=null;
try{scrumIds=new Set(JSON.parse(localStorage.getItem('scrum_plan_v1')||'[]'));}catch(e){}
try{active=JSON.parse(localStorage.getItem('scrum_active_v1')||'null');}catch(e){}
function esc(s){return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function ini(a){return (a||'?').trim().split(/[._ ,]+/).map(x=>x[0]).join('').slice(0,2).toUpperCase()}
function flat(){let o=[];(DATA||[]).forEach(e=>{o.push({kind:'Epic',epic:e,it:e});(e.children||[]).forEach(c=>{o.push({kind:c.type||'Task',epic:e,it:c});(c.children||[]).forEach(s=>o.push({kind:'Subtask',epic:e,it:s}));});});return o;}
function spOf(it){return parseInt(it.storyPoint||0,10)||0;}
function cardHtml(x){let inSc=scrumIds.has(x.it.id);return '<div class="card '+(x.kind==='Epic'?'epic':x.kind==='Subtask'?'sub':'')+'" draggable="true" ondragstart="event.dataTransfer.setData(\'text/plain\',\''+x.it.id+'\')"><div><b>'+esc(x.it.key||'')+'</b> '+esc(x.it.name)+' <span style="float:right"><span class="sp">'+spOf(x.it)+' SP</span></span></div><div class="muted">Epic: '+esc(x.epic.name)+' • '+esc(x.kind)+' • '+esc(x.it.status||'')+'</div><div style="margin-top:6px"><span class="ava" style="background:#0052cc">'+ini(x.it.assignee)+'</span> '+esc(x.it.assignee||'')+' <span style="float:right">SP: <input type="number" value="'+spOf(x.it)+'" style="width:55px" onchange="setSP(\\''+x.it.id+'\\',this.value)"> '+(x.kind!=='Subtask'?'<button onclick="buatSub(\\''+x.it.id+'\\')">+ Subtask</button> ':'')+(inSc?'<button onclick="pindah(\\''+x.it.id+'\\',false)">← Backlog</button>':'<button class="pri" onclick="pindah(\\''+x.it.id+'\\',true)">→ Scrum</button>')+'</span></div></div>';}
function render(){let q=(document.getElementById('q').value||'').toLowerCase();let all=flat().filter(x=>!q||x.it.name.toLowerCase().includes(q)||(x.it.assignee||'').toLowerCase().includes(q));let bl='',sc='',scItems=[];all.forEach(x=>{if(scrumIds.has(x.it.id)){sc+=cardHtml(x);scItems.push(x.it);}else{bl+=cardHtml(x);}});document.getElementById('backlog').innerHTML=bl||'<p class="muted">Backlog kosong. Klik + Create di atas.</p>';document.getElementById('scrumList').innerHTML=sc||'<p class="muted">Scrum masih kosong. Geser card dari Backlog ke sini.</p>';let per={},tot=0;scItems.forEach(it=>{let a=it.assignee||'Unassigned';per[a]=(per[a]||0)+spOf(it);tot+=spOf(it);});document.getElementById('scrumSum').innerHTML='<div class="sum"><b>Jumlah Story Point di Scrum: '+tot+' SP - '+scItems.length+' item</b>'+Object.entries(per).sort((a,b)=>b[1]-a[1]).map(([a,sp])=>'<div class="sumrow"><span>'+esc(a)+'</span><b>'+sp+' SP</b></div>').join('')+'</div>';document.getElementById('count').textContent=all.length+' item - '+scrumIds.size+' di Scrum';document.getElementById('activeBanner').innerHTML=active?'<div class="banner"><b>🏃 Sprint aktif: '+esc(active.name)+'</b> — '+esc(active.start)+' s/d '+esc(active.end)+' • '+esc(active.goal||'')+' • '+active.count+' item • '+active.sp+' SP <button style="float:right" onclick="selesaiSprint()">Selesaikan Sprint</button></div>':'';}
function save(){try{localStorage.setItem('proyek_epics_v1',JSON.stringify(DATA));localStorage.setItem('scrum_plan_v1',JSON.stringify([...scrumIds]));}catch(e){}}
function pindah(id,toScrum){if(toScrum)scrumIds.add(id);else scrumIds.delete(id);save();render();}
function dropIt(ev,target){ev.preventDefault();document.querySelectorAll('.col').forEach(c=>c.classList.remove('drag-over'));let id=ev.dataTransfer.getData('text/plain');if(!id)return;pindah(id,target==='scrum');}
function setSP(id,v){let f=flat().find(x=>x.it.id===id);if(!f)return;f.it.storyPoint=parseInt(v||'0',10)||0;save();render();}
function buat(type){let nm=prompt('Create '+type+' - Nama:');if(!nm)return;let sp=prompt('Story Point:','3');let ass=prompt('Assignee:','fransiscus.deddy');let obj={id:'N'+Date.now(),key:'SCRUM-'+Math.floor(100+Math.random()*900),name:nm,type:type,status:'To Do',assignee:ass||'',date:new Date().toISOString().slice(0,10),startDate:new Date().toISOString().slice(0,10),dueDate:new Date().toISOString().slice(0,10),storyPoint:parseInt(sp||'0',10)||0,children:[]};if(type==='Epic'){DATA.unshift(obj);}else{let ep=prompt('Masuk Epic mana? Ketik nama Epic (kosong = Epic baru):','');let e=ep?DATA.find(x=>x.name.toLowerCase().includes(ep.toLowerCase())):null;if(e)e.children.push(obj);else DATA.unshift({id:'E'+Date.now(),name:'Epic untuk '+nm,key:'SCRUM-'+Math.floor(100+Math.random()*900),status:'To Do',assignee:ass||'',date:new Date().toISOString().slice(0,10),startDate:new Date().toISOString().slice(0,10),dueDate:new Date().toISOString().slice(0,10),storyPoint:0,children:[obj]});}save();render();alert('Berhasil! '+type+' "'+nm+'" masuk Backlog');}
function buatSub(parentId){let nm=prompt('Create Subtask - Nama:');if(!nm)return;let f=flat().find(x=>x.it.id===parentId);if(!f)return;if(!f.it.children)f.it.children=[];f.it.children.push({id:'S'+Date.now(),key:'SCRUM-'+Math.floor(100+Math.random()*900),name:nm,type:'Subtask',status:'To Do',assignee:f.it.assignee,date:new Date().toISOString().slice(0,10),startDate:new Date().toISOString().slice(0,10),dueDate:new Date().toISOString().slice(0,10),storyPoint:1,children:[]});save();render();}
function startSprint(){let name=prompt('Nama Sprint:','SCRUM Sprint 8');if(!name)return;let start=prompt('Start Date (YYYY-MM-DD):',new Date().toISOString().slice(0,10));let end=prompt('End Date (YYYY-MM-DD):','');let goal=prompt('Goal Sprint (opsional):','');let items=flat().filter(x=>scrumIds.has(x.it.id));let sp=items.reduce((a,x)=>a+spOf(x.it),0);active={name,start,end,goal,count:items.length,sp};localStorage.setItem('scrum_active_v1',JSON.stringify(active));render();alert('Sprint "'+name+'" dimulai: '+start+' s/d '+end+' • '+items.length+' item • '+sp+' SP');}
function selesaiSprint(){if(!confirm('Selesaikan sprint "'+active.name+'"?'))return;active=null;localStorage.removeItem('scrum_active_v1');scrumIds.clear();save();render();}
// data di-load belakangan, tombol sudah jalan duluan
fetch('proyek-data.json').then(r=>r.json()).then(j=>{if(Array.isArray(j)&&j.length)DATA=j;render();}).catch(()=>{try{let d=JSON.parse(localStorage.getItem('proyek_epics_v1')||'[]');if(d.length)DATA=d;}catch(e){}render();});
render();
</script></body></html>
"""
pathlib.Path("scrum.html").write_text(html, encoding="utf-8")
print("OK scrum.html v4 dibuat")
