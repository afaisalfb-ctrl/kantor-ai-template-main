# -*- coding: utf-8 -*-
import pathlib
p = pathlib.Path("proyek.html")
html = r"""<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Proyek - Sprints | Jira</title>
<style>
body{font-family:-apple-system,system-ui,sans-serif;margin:0;background:#fff;color:#111}
header{background:#fff;padding:14px 20px;border-bottom:1px solid #e5e7eb;display:flex;gap:12px;flex-wrap:wrap;align-items:center}
header a{color:#2563eb;text-decoration:none;font-weight:600}
.topbar{display:flex;gap:8px;flex-wrap:wrap;padding:12px 20px;align-items:center;background:#fff;border-bottom:1px solid #e5e7eb}
input,select,button{padding:8px 10px;border:1px solid #d1d5db;border-radius:8px;font-size:14px}
button{cursor:pointer;background:#fff;color:#111}
button.pri{background:#111;color:#fff}
table{width:100%;border-collapse:collapse}
th{text-align:left;padding:10px 12px;border-bottom:1px solid #e5e7eb;background:#f8fafc;font-size:13px;color:#475569}
td{padding:10px 12px;border-bottom:1px solid #f1f5f9;vertical-align:middle}
tr.epic td{background:#dbeafe}
tr.child td{padding-left:36px}
.key{color:#2563eb;font-weight:600;cursor:pointer}
.ic{cursor:pointer;padding:4px 7px;border-radius:6px;border:1px solid #e5e7eb;background:#fff}
.ic:hover{background:#eef2ff}
.badge{padding:4px 9px;border-radius:8px;font-size:12px;background:#ecfccb;border:1px solid #d9f99d;cursor:pointer}
.ava{width:28px;height:28px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:12px}
.bar{width:90px;height:8px;background:#e5e7eb;border-radius:99px;overflow:hidden;display:inline-block}
.bar i{display:block;height:100%;background:#22c55e}
.muted{color:#6b7280;font-size:13px}
</style></head><body>
<header><a href="dashboard-jira-baru.html">Beranda</a><a href="board.html">Board</a><b>Proyek</b><span class="muted">Sprints - Epic ke Child</span></header>
<div class="topbar">
<input id="q" placeholder="Search Epic / Child / Assignee..." style="min-width:240px" oninput="render()">
<select id="fStatus" onchange="render()"><option value="">Semua Status</option><option>To Do</option><option>In Progress</option><option>Done</option><option>Interview</option></select>
<select id="fAssignee" onchange="render()"><option value="">Semua Assignee</option></select>
<select id="fTime" onchange="render()"><option value="">Semua Waktu</option><option value="today">Today</option><option value="week">This Week</option><option value="month">This Month</option><option value="quarter">This Quarter</option></select>
<button onclick="resetFilter()">Reset</button>
<span class="muted" id="count"></span>
<button class="pri" style="margin-left:auto" onclick="addEpic()" title="Add Epic">+ Add Epic</button>
</div>
<table><thead><tr><th>Sprints</th><th>Progress</th><th>Assignee</th><th></th></tr></thead><tbody id="list"></tbody></table>
<p style="padding:0 20px"><button class="pri" onclick="addEpic()">+ Add Epic</button> <span class="muted">Klik + di Epic untuk Create child item</span></p>
<script>
const KEY='proyek_epics_v1';
function seed(){return [{id:'E1',name:'01/PC/VII-2026 - Switching Rintis',key:'SCRUM-3',status:'In Progress',assignee:'fransiscus.deddy',date:new Date().toISOString().slice(0,10),children:[
{id:'C1',key:'SCRUM-58',name:'Analys',type:'Task',status:'Done',assignee:'fransiscus.deddy',date:new Date().toISOString().slice(0,10)},
{id:'C2',key:'SCRUM-4',name:'BE - Dev API',type:'Task',status:'Done',assignee:'fransiscus.deddy',date:new Date().toISOString().slice(0,10)},
{id:'C3',key:'SCRUM-59',name:'Integration',type:'Task',status:'Done',assignee:'fransiscus.deddy',date:new Date().toISOString().slice(0,10)},
{id:'C4',key:'SCRUM-322',name:'Bugfix',type:'Bugs',status:'Done',assignee:'fransiscus.deddy',date:new Date().toISOString().slice(0,10)},
{id:'C5',key:'SCRUM-445',name:'Bugfix 2',type:'Bugs',status:'Done',assignee:'fransiscus.deddy',date:new Date().toISOString().slice(0,10)},
{id:'C6',key:'SCRUM-412',name:'Sanity test',type:'Task',status:'Done',assignee:'fransiscus.deddy',date:new Date().toISOString().slice(0,10)},
{id:'C7',key:'SCRUM-21',name:'PTR',type:'Task',status:'Done',assignee:'fransiscus.deddy',date:new Date().toISOString().slice(0,10)},
{id:'C8',key:'SCRUM-6',name:'SIT',type:'Task',status:'Done',assignee:'rafif.taqiuddin',date:new Date().toISOString().slice(0,10)},
{id:'C9',key:'SCRUM-60',name:'Deploy to prod',type:'Task',status:'Done',assignee:'fransiscus.deddy',date:new Date().toISOString().slice(0,10)},
{id:'C10',key:'SCRUM-624',name:'UAT',type:'Task',status:'Done',assignee:'fransiscus.deddy',date:new Date().toISOString().slice(0,10)}]}];}
let data=JSON.parse(localStorage.getItem(KEY)||'null')||seed();
let collapsed={};
function save(){localStorage.setItem(KEY,JSON.stringify(data));render();}
function esc(s){return String(s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function ini(a){return (a||'?').trim().split(/[._ ]+/).map(x=>x[0]).join('').slice(0,2).toUpperCase()}
function col(a){const c=['#2563eb','#0891b2','#db2777','#059669','#d97706','#7c3aed'];let h=0;for(let ch of (a||'x'))h+=ch.charCodeAt(0);return c[h%c.length]}
function icon(t){return t==='Bugs'?'🐞':t==='Feature'?'✨':t==='Story'?'📖':'☑'}
function inTime(d,mode){if(!mode||!d)return true;const x=new Date(d+'T00:00:00'),n=new Date();n.setHours(0,0,0,0);if(mode==='today')return x.getTime()===n.getTime();if(mode==='week'){const s=new Date(n);s.setDate(n.getDate()-n.getDay());const e=new Date(s);e.setDate(s.getDate()+6);return x>=s&&x<=e;}if(mode==='month')return x.getFullYear()===n.getFullYear()&&x.getMonth()===n.getMonth();if(mode==='quarter')return x.getFullYear()===n.getFullYear()&&Math.floor(x.getMonth()/3)===Math.floor(n.getMonth()/3);return true;}
function matches(e){const q=(document.getElementById('q').value||'').toLowerCase(),st=document.getElementById('fStatus').value,as=document.getElementById('fAssignee').value,tm=document.getElementById('fTime').value;if(q&&!(e.name.toLowerCase().includes(q)||e.assignee.toLowerCase().includes(q)||e.children.some(c=>(c.name+c.assignee+c.type).toLowerCase().includes(q))))return false;if(st&&e.status!==st&&!e.children.some(c=>c.status===st))return false;if(as&&e.assignee!==as&&!e.children.some(c=>c.assignee===as))return false;if(tm&&!inTime(e.date,tm)&&!e.children.some(c=>inTime(c.date,tm)))return false;return true;}
function prog(e){if(!e.children.length)return 0;return Math.round(e.children.filter(c=>c.status==='Done').length/e.children.length*100)}
function render(){const ass=new Set();data.forEach(e=>{ass.add(e.assignee);e.children.forEach(c=>ass.add(c.assignee))});const sel=document.getElementById('fAssignee');const cur=sel.value;sel.innerHTML='<option value="">Semua Assignee</option>'+[...ass].map(a=>`<option>${esc(a)}</option>`).join('');sel.value=cur;let shown=data.filter(matches);document.getElementById('count').textContent=shown.length+' Epic - '+shown.reduce((a,e)=>a+e.children.length,0)+' Child';let h='';shown.forEach(e=>{const p=prog(e);h+=`<tr class="epic"><td><span class="ic" onclick="toggle('${e.id}')" title="Expand / Collapse">${collapsed[e.id]?'&gt;':'v'}</span> <span title="Epic">⚡</span> <span class="key" onclick="editEpic('${e.id}')">${esc(e.key)}</span> ${esc(e.name)}</td><td><div class="bar"><i style="width:${p}%"></i></div> <span class="muted">${p}%</span></td><td><span class="ava" style="background:${col(e.assignee)}">${ini(e.assignee)}</span> ${esc(e.assignee)}</td><td><button class="ic" onclick="editEpic('${e.id}')" title="Edit Epic">✏️</button> <button class="ic" onclick="addChildPrompt('${e.id}')" title="Create child item">+</button> <button class="ic" onclick="epicMenu('${e.id}')" title="More">...</button></td></tr>`;if(!collapsed[e.id]){e.children.forEach(c=>{h+=`<tr class="child"><td>${icon(c.type)} <span class="key" onclick="editChild('${e.id}','${c.id}')">${esc(c.key)}</span> ${esc(c.name)}</td><td><select class="badge" onchange="setStatus('${e.id}','${c.id}',this.value)"><option ${c.status==='To Do'?'selected':''}>To Do</option><option ${c.status==='In Progress'?'selected':''}>In Progress</option><option ${c.status==='Done'?'selected':''}>Done</option><option ${c.status==='Interview'?'selected':''}>Interview</option></select></td><td><span class="ava" style="background:${col(c.assignee)}">${ini(c.assignee)}</span> ${esc(c.assignee)}</td><td><button class="ic" onclick="editChild('${e.id}','${c.id}')" title="Edit child">✏️</button> <button class="ic" onclick="delChild('${e.id}','${c.id}')" title="Delete child">🗑️</button></td></tr>`})}});document.getElementById('list').innerHTML=h||'<tr><td colspan="4" style="padding:20px">Tidak ada Epic yang cocok. Coba Reset.</td></tr>';}
function toggle(id){collapsed[id]=!collapsed[id];render();}
function newKey(pre){return pre+'-'+Math.floor(100+Math.random()*900);}
function addEpic(){const n=prompt('Nama Epic baru - misal: 01/PC/VII-2026 - Switching Rintis');if(!n)return;const a=prompt('Assignee Epic','fransiscus.deddy')||'Unassigned';const s=prompt('Status (To Do / In Progress / Done / Interview)','To Do')||'To Do';data.unshift({id:'E'+Date.now(),name:n,key:newKey('SCRUM'),status:s,assignee:a,date:new Date().toISOString().slice(0,10),children:[]});save();}
function editEpic(id){const e=data.find(x=>x.id===id);if(!e)return;const n=prompt('Edit nama Epic',e.name);if(n===null)return;const a=prompt('Edit assignee',e.assignee);if(a===null)return;const s=prompt('Edit status (To Do / In Progress / Done / Interview)',e.status);if(s===null)return;e.name=n;e.assignee=a;e.status=s;save();}
function epicMenu(id){const act=prompt('Epic menu - ketik: add / edit / delete','add');if(act==='add')addChildPrompt(id);else if(act==='edit')editEpic(id);else if(act==='delete')delEpic(id);}
function delEpic(id){if(!confirm('Hapus Epic + semua child-nya?'))return;data=data.filter(x=>x.id!==id);save();}
function addChildPrompt(epicId){const e=data.find(x=>x.id===epicId);if(!e)return;const n=prompt('Create child item - Nama Task / Feature / Bugs');if(!n)return;const t=prompt('Tipe (Task / Feature / Bugs)','Task')||'Task';const a=prompt('Assignee',e.assignee)||e.assignee;const s=prompt('Status (To Do / In Progress / Done / Interview)','To Do')||'To Do';e.children.push({id:'C'+Date.now(),key:newKey('SCRUM'),name:n,type:t,status:s,assignee:a,date:new Date().toISOString().slice(0,10)});save();}
function addSubtask(epicId){addChildPrompt(epicId);}
function addChild(epicId){addChildPrompt(epicId);}
function setStatus(eid,cid,v){const e=data.find(x=>x.id===eid);const c=e&&e.children.find(x=>x.id===cid);if(!c)return;c.status=v;save();}
function editChild(eid,cid){const e=data.find(x=>x.id===eid);const c=e&&e.children.find(x=>x.id===cid);if(!c)return;const n=prompt('Edit nama child',c.name);if(n===null)return;const t=prompt('Edit tipe (Task / Feature / Bugs)',c.type);if(t===null)return;const s=prompt('Edit status (To Do / In Progress / Done / Interview)',c.status);if(s===null)return;const a=prompt('Edit assignee',c.assignee);if(a===null)return;c.name=n;c.type=t;c.status=s;c.assignee=a;save();}
function delChild(eid,cid){if(!confirm('Hapus child ini?'))return;const e=data.find(x=>x.id===eid);e.children=e.children.filter(x=>x.id!==cid);save();}
function resetFilter(){document.getElementById('q').value='';document.getElementById('fStatus').value='';document.getElementById('fAssignee').value='';document.getElementById('fTime').value='';render();}
render();
</script></body></html>
"""
p.write_text(html, encoding="utf-8")
print("OK proyek.html ditulis:", len(html), "karakter")
