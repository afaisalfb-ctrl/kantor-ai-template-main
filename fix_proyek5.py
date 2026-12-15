# -*- coding: utf-8 -*-
import pathlib
html = r"""<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Proyek - Timeline | Jira</title>
<style>
*{box-sizing:border-box}body{font-family:-apple-system,system-ui,sans-serif;margin:0;background:#fff;color:#172b4d;font-size:14px}
header{display:flex;gap:14px;align-items:center;padding:12px 18px;border-bottom:1px solid #dfe1e6}header a{color:#0052cc;text-decoration:none;font-weight:600}header b{color:#172b4d}
.topbar{display:flex;gap:8px;flex-wrap:wrap;padding:10px 18px;align-items:center;border-bottom:1px solid #dfe1e6;background:#fff;position:sticky;top:0;z-index:5}
input,select,button{padding:7px 10px;border:1px solid #dfe1e6;border-radius:6px;font-size:13px;background:#fff}button{cursor:pointer}button.pri{background:#0052cc;color:#fff;border-color:#0052cc}
.wrap{display:flex;flex-direction:column}
.grid{display:grid;grid-template-columns:minmax(360px,42%) 110px 190px 1fr;border-bottom:1px solid #dfe1e6;align-items:center}
.head{font-weight:700;color:#42526e;background:#fafbfc;position:sticky;top:48px;z-index:4}.head>div{padding:8px 10px;border-right:1px solid #dfe1e6}
.row{border-bottom:1px solid #f0f0f0}.row>div{padding:7px 10px;border-right:1px solid #f0f0f0;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.epic-row{background:#fff;font-weight:600}.child-row{color:#42526e}.child-row>div:first-child{padding-left:34px}
.key{color:#0052cc;font-weight:600;cursor:pointer}.key:hover{text-decoration:underline}
.ic{cursor:pointer;border:1px solid #dfe1e6;border-radius:6px;padding:2px 7px;background:#fff}
.badge{padding:4px 8px;border-radius:6px;font-size:12px;background:#e3fcef;border:1px solid #abf5d1;cursor:pointer}
.ava{width:26px;height:26px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:11px;flex-shrink:0}
.assName{cursor:pointer}.assName:hover{text-decoration:underline}
.barwrap{position:relative;height:26px}.bar{position:absolute;top:5px;height:16px;border-radius:6px;background:#65a30d;cursor:pointer}.bar.epic{background:#65a30d;height:18px}.bar.done{background:#65a30d}.bar.review{background:#f59e0b}.bar.todo{background:#94a3b8}.bar.prog{background:#3b82f6}
.tlhead{display:flex;height:100%;align-items:center}.tlhead span{flex:1;text-align:center;font-size:11px;color:#5e6c84;border-left:1px solid #f0f0f0}
.footer{position:fixed;left:0;right:0;bottom:0;background:#fff;border-top:1px solid #dfe1e6;padding:10px 18px;display:flex;gap:10px;align-items:center;z-index:10}
.seg{display:flex;border:1px solid #dfe1e6;border-radius:8px;overflow:hidden}.seg button{border:0;border-right:1px solid #dfe1e6;padding:7px 14px}.seg button.on{background:#e9f2ff;color:#0052cc;font-weight:700}
[contenteditable]{outline:none;border-radius:4px;padding:1px 4px}[contenteditable]:focus{background:#fff8c5}
.muted{color:#5e6c84;font-size:12px}
@media(max-width:900px){.grid{grid-template-columns:1fr 90px 150px}.grid>div:nth-child(4){display:none}.head>div:nth-child(4){display:none}}
</style></head><body>
<header><a href="dashboard-jira-baru.html">Beranda</a><a href="board.html">Board</a><b>Proyek</b><span class="muted">Sprints - Timeline</span></header>
<div class="topbar">
<input id="q" placeholder="Search Epic / Child / Assignee..." style="min-width:230px" oninput="render()">
<select id="fStatus" onchange="render()"><option value="">Semua Status</option><option>To Do</option><option>In Progress</option><option>Done</option><option>In Review</option></select>
<select id="fAssignee" onchange="render()"><option value="">Semua Assignee</option></select>
<select id="fTime" onchange="render()"><option value="">Semua Waktu</option><option value="today">Today</option><option value="week">This Week</option><option value="month">This Month</option><option value="quarter">This Quarter</option></select>
<button onclick="resetFilter()">Reset</button><span class="muted" id="count"></span>
<button class="pri" style="margin-left:auto" onclick="addEpic()">+ Create Epic</button>
</div>
<div class="wrap" id="wrap"></div>
<div class="footer"><button onclick="addEpic()">+ Create</button><span class="muted" id="footCount" style="margin-left:auto"></span>
<div class="seg" id="seg"><button data-v="today" onclick="setRange('today',this)">Today</button><button data-v="week" onclick="setRange('week',this)" class="on">Weeks</button><button data-v="month" onclick="setRange('month',this)">Months</button><button data-v="quarter" onclick="setRange('quarter',this)">Quarters</button></div>
<span class="muted" title="Timeline range">ⓘ</span></div>
<div style="height:60px"></div>
<script>
const KEY='proyek_epics_v1';
let RANGE='week';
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
data.forEach(e=>{if(e.status==='Interview')e.status='In Review';e.children.forEach(c=>{if(c.status==='Interview')c.status='In Review';});});
let collapsed={};
function save(){localStorage.setItem(KEY,JSON.stringify(data));render();}
function esc(s){return String(s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function ini(a){return (a||'?').trim().split(/[._ ]+/).map(x=>x[0]).join('').slice(0,2).toUpperCase()}
function col(a){const c=['#0052cc','#008da6','#6554c0','#36b37e','#ff8b00','#ff5630'];let h=0;for(let ch of (a||'x'))h+=ch.charCodeAt(0);return c[h%c.length]}
function icon(t){return t==='Bugs'?'🐞':t==='Feature'?'✨':t==='Story'?'📖':t==='Epic'?'⚡':'☑'}
function teamList(){try{let m=JSON.parse(localStorage.getItem('tim_members')||'null');if(Array.isArray(m)&&m.length)return m.map(x=>typeof x==='string'?x:(x.name||x.email||'')).filter(Boolean);}catch(e){}let s=new Set();data.forEach(e=>{s.add(e.assignee);e.children.forEach(c=>s.add(c.assignee))});return [...s];}
function rangeInfo(){const n=new Date();n.setHours(0,0,0,0);let days=14,start=new Date(n);if(RANGE==='today'){days=1;}else if(RANGE==='week'){days=14;start.setDate(n.getDate()-6);}else if(RANGE==='month'){days=31;start.setDate(n.getDate()-15);}else if(RANGE==='quarter'){days=91;start.setDate(n.getDate()-45);}return {start,days,end:new Date(start.getTime()+(days-1)*86400000)};}
function inTime(d,mode){if(!mode||!d)return true;const x=new Date(d+'T00:00:00'),n=new Date();n.setHours(0,0,0,0);if(mode==='today')return x.getTime()===n.getTime();if(mode==='week'){const s=new Date(n);s.setDate(n.getDate()-n.getDay());const e=new Date(s);e.setDate(s.getDate()+6);return x>=s&&x<=e;}if(mode==='month')return x.getFullYear()===n.getFullYear()&&x.getMonth()===n.getMonth();if(mode==='quarter')return x.getFullYear()===n.getFullYear()&&Math.floor(x.getMonth()/3)===Math.floor(n.getMonth()/3);return true;}
function childMatch(c){const q=(document.getElementById('q').value||'').toLowerCase(),st=document.getElementById('fStatus').value,as=document.getElementById('fAssignee').value,tm=document.getElementById('fTime').value;if(q&&!(c.name.toLowerCase().includes(q)||c.assignee.toLowerCase().includes(q)||(c.type||'').toLowerCase().includes(q)||(c.key||'').toLowerCase().includes(q)))return false;if(st&&c.status!==st)return false;if(as&&c.assignee!==as)return false;if(tm&&!inTime(c.date,tm))return false;return true;}
function matches(e){const q=(document.getElementById('q').value||'').toLowerCase(),st=document.getElementById('fStatus').value,as=document.getElementById('fAssignee').value,tm=document.getElementById('fTime').value;if(!q&&!st&&!as&&!tm)return true;if(q&&(e.name.toLowerCase().includes(q)||e.assignee.toLowerCase().includes(q)||e.key.toLowerCase().includes(q)))return true;if(st&&e.status===st)return true;if(as&&e.assignee===as)return true;if(tm&&inTime(e.date,tm))return true;return e.children.some(childMatch);}
function prog(e){if(!e.children.length)return 0;return Math.round(e.children.filter(c=>c.status==='Done').length/e.children.length*100)}
function barPos(dateStr,dur){const {start,days}=rangeInfo();const d=new Date((dateStr||new Date().toISOString().slice(0,10))+'T00:00:00');let off=Math.floor((d-start)/86400000);off=Math.max(0,Math.min(days-1,off));const w=Math.max(1,Math.min(days-off,dur));return {left:(off/days*100).toFixed(2),width:(w/days*100).toFixed(2)};}
function durFor(it,idx){if(it.type==='Bugs')return 1;if(it.type==='Feature')return 4;return 2+(idx%3);}
function render(){
  const ass=new Set();data.forEach(e=>{ass.add(e.assignee);e.children.forEach(c=>s2(c))});function s2(c){ass.add(c.assignee)}
  const sel=document.getElementById('fAssignee');const cur=sel.value;sel.innerHTML='<option value="">Semua Assignee</option>'+[...ass].map(a=>`<option>${esc(a)}</option>`).join('');sel.value=cur;
  const fAss=sel.value;
  let shown=data.filter(matches);
  const totalChild=data.reduce((a,e)=>a+e.children.length,0);
  const shownChild=shown.reduce((a,e)=>a+e.children.filter(childMatch).length,0);
  document.getElementById('count').textContent=shown.length+' Epic - '+shownChild+' Child';
  document.getElementById('footCount').textContent=shownChild+' of '+totalChild+' shown';
  const {start,days}=rangeInfo();
  const months=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
  let h=`<div class="grid head"><div>Work &nbsp;<span class="muted">Sprints</span></div><div>Status</div><div>Assignee</div><div><div class="tlhead">${Array.from({length:days},(_,i)=>{const d=new Date(start);d.setDate(start.getDate()+i);return `<span>${RANGE==='quarter'&&i%7!==0?'':months[d.getMonth()]+' '+d.getDate()}</span>`}).join('')}</div></div></div>`;
  shown.forEach(e=>{
    const kids=e.children.filter(childMatch);
    const p=prog(e);
    const epicAssOk=!fAss||e.assignee===fAss;
    const ep=barPos(e.date,Math.max(3,kids.length));
    h+=`<div class="grid row epic-row"><div><span class="ic" onclick="toggle('${e.id}')">${collapsed[e.id]?'&gt;':'v'}</span> ⚡ <span class="key">${esc(e.key)}</span> <span contenteditable="true" onblur="renameEpic('${e.id}',this.innerText)" onkeydown="if(event.key==='Enter'){event.preventDefault();this.blur()}" title="Klik untuk edit">${esc(e.name)}</span></div><div><div style="height:8px;background:#dfe1e6;border-radius:99px;overflow:hidden"><div style="width:${p}%;height:100%;background:#65a30d"></div></div><span class="muted">${p}%</span></div><div>${epicAssOk?`<span class="ava" style="background:${col(e.assignee)}">${ini(e.assignee)}</span> <span class="assName" onclick="editAssigneeEpic(this,'${e.id}')">${esc(e.assignee)}</span>`:`<span class="muted">— bukan ${esc(fAss)}</span>`} <button class="ic" onclick="addChildPrompt('${e.id}')">+</button></div><div><div class="barwrap"><div class="bar epic" title="${esc(e.name)} - ${e.date}" style="left:${ep.left}%;width:${ep.width}%"></div></div></div></div>`;
    if(!collapsed[e.id]) kids.forEach((c,idx)=>{
      const bp=barPos(c.date,durFor(c,idx));
      const cls=c.status==='Done'?'done':c.status==='In Review'?'review':c.status==='In Progress'?'prog':'todo';
      h+=`<div class="grid row child-row"><div>${icon(c.type)} <span class="key">${esc(c.key)}</span> <span contenteditable="true" onblur="renameChild('${e.id}','${c.id}',this.innerText)" onkeydown="if(event.key==='Enter'){event.preventDefault();this.blur()}" title="Klik untuk edit">${esc(c.name)}</span></div><div><select class="badge" onchange="setStatus('${e.id}','${c.id}',this.value)"><option ${c.status==='To Do'?'selected':''}>To Do</option><option ${c.status==='In Progress'?'selected':''}>In Progress</option><option ${c.status==='Done'?'selected':''}>Done</option><option ${c.status==='In Review'?'selected':''}>In Review</option></select></div><div><span class="ava" style="background:${col(c.assignee)}">${ini(c.assignee)}</span> <span class="assName" onclick="editAssigneeChild(this,'${e.id}','${c.id}')">${esc(c.assignee)}</span></div><div><div class="barwrap"><div class="bar ${cls}" title="${esc(c.name)} - ${c.assignee} - ${c.date} - ${c.status}" style="left:${bp.left}%;width:${bp.width}%"></div></div></div></div>`;
    });
  });
  document.getElementById('wrap').innerHTML=h||'<div style="padding:20px">Tidak ada item. Coba Reset.</div>';
}
function setRange(v,btn){RANGE=v;document.querySelectorAll('#seg button').forEach(b=>b.classList.toggle('on',b.dataset.v===v));render();}
function toggle(id){collapsed[id]=!collapsed[id];render();}
function newKey(pre){return pre+'-'+Math.floor(100+Math.random()*900);}
function addEpic(){const n=prompt('Nama Epic baru');if(!n)return;const a=prompt('Assignee Epic','fransiscus.deddy')||'Unassigned';const s=prompt('Status (To Do / In Progress / Done / In Review)','To Do')||'To Do';data.unshift({id:'E'+Date.now(),name:n,key:newKey('SCRUM'),status:s,assignee:a,date:new Date().toISOString().slice(0,10),children:[]});save();}
function renameEpic(id,txt){const e=data.find(x=>x.id===id);if(!e)return;txt=txt.trim();if(txt&&txt!==e.name){e.name=txt;save();}}
function renameChild(eid,cid,txt){const e=data.find(x=>x.id===eid);const c=e&&e.children.find(x=>x.id===cid);if(!c)return;txt=txt.trim();if(txt&&txt!==c.name){c.name=txt;save();}}
function assSelect(cur,fn){const opts=teamList().map(a=>`<option ${a===cur?'selected':''}>${esc(a)}</option>`).join('');const s=document.createElement('select');s.innerHTML=opts+'<option value="__link__">Lihat Tim...</option>';s.onchange=()=>{if(s.value==='__link__'){location.href='tim.html';return;}fn(s.value);};return s;}
function editAssigneeEpic(el,id){const e=data.find(x=>x.id===id);if(!e)return;const s=assSelect(e.assignee,(v)=>{e.assignee=v;save();});el.replaceWith(s);s.focus();}
function editAssigneeChild(el,eid,cid){const e=data.find(x=>x.id===eid);const c=e&&e.children.find(x=>x.id===cid);if(!c)return;const s=assSelect(c.assignee,(v)=>{c.assignee=v;save();});el.replaceWith(s);s.focus();}
function addChildPrompt(epicId){const e=data.find(x=>x.id===epicId);if(!e)return;const n=prompt('Create child - Nama Task / Feature / Bugs');if(!n)return;const t=prompt('Tipe (Task / Feature / Bugs)','Task')||'Task';const a=prompt('Assignee',e.assignee)||e.assignee;const s=prompt('Status (To Do / In Progress / Done / In Review)','To Do')||'To Do';e.children.push({id:'C'+Date.now(),key:newKey('SCRUM'),name:n,type:t,status:s,assignee:a,date:new Date().toISOString().slice(0,10)});save();}
function setStatus(eid,cid,v){const e=data.find(x=>x.id===eid);const c=e&&e.children.find(x=>x.id===cid);if(!c)return;c.status=v;save();}
function delChild(eid,cid){if(!confirm('Hapus child ini?'))return;const e=data.find(x=>x.id===eid);e.children=e.children.filter(x=>x.id!==cid);save();}
function resetFilter(){document.getElementById('q').value='';document.getElementById('fStatus').value='';document.getElementById('fAssignee').value='';document.getElementById('fTime').value='';render();}
render();
</script></body></html>
"""
pathlib.Path("proyek.html").write_text(html, encoding="utf-8")
print("OK proyek.html timeline baru, len:", len(html))
