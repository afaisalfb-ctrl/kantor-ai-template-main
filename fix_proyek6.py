# -*- coding: utf-8 -*-
import pathlib
html = r"""<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Proyek - Timeline | Jira</title>
<style>
*{box-sizing:border-box}body{font-family:-apple-system,system-ui,sans-serif;margin:0;background:#fff;color:#172b4d;font-size:14px}
header{display:flex;gap:14px;align-items:center;padding:12px 18px;border-bottom:1px solid #dfe1e6}header a{color:#0052cc;text-decoration:none;font-weight:600}
.topbar{display:flex;gap:8px;flex-wrap:wrap;padding:10px 18px;align-items:center;border-bottom:1px solid #dfe1e6;position:sticky;top:0;z-index:5;background:#fff}
input,select,button,textarea{padding:7px 10px;border:1px solid #dfe1e6;border-radius:6px;font-size:13px;background:#fff;font-family:inherit}button{cursor:pointer}button.pri{background:#0052cc;color:#fff;border-color:#0052cc}
.grid{display:grid;grid-template-columns:minmax(360px,42%) 110px 190px 1fr;border-bottom:1px solid #dfe1e6;align-items:center}
.head{font-weight:700;color:#42526e;background:#fafbfc;position:sticky;top:48px;z-index:4}.head>div{padding:8px 10px;border-right:1px solid #dfe1e6}
.row{border-bottom:1px solid #f0f0f0}.row>div{padding:7px 10px;border-right:1px solid #f0f0f0;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.epic-row{font-weight:600}.child-row{color:#42526e}.child-row>div:first-child{padding-left:34px}
.key{color:#0052cc;font-weight:600}.nm{cursor:pointer}.nm:hover{text-decoration:underline;color:#0052cc}
.ic{cursor:pointer;border:1px solid #dfe1e6;border-radius:6px;padding:2px 7px;background:#fff}
.badge{padding:4px 8px;border-radius:6px;font-size:12px;background:#e3fcef;border:1px solid #abf5d1}
.ava{width:26px;height:26px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:11px}
.assName{cursor:pointer}.assName:hover{text-decoration:underline}
.barwrap{position:relative;height:26px}.bar{position:absolute;top:5px;height:16px;border-radius:6px;background:#65a30d;cursor:pointer}.bar.epic{height:18px}.bar.done{background:#65a30d}.bar.review{background:#f59e0b}.bar.todo{background:#94a3b8}.bar.prog{background:#3b82f6}
.tlhead{display:flex;height:100%;align-items:center}.tlhead span{flex:1;text-align:center;font-size:11px;color:#5e6c84;border-left:1px solid #f0f0f0}
.footer{position:fixed;left:0;right:0;bottom:0;background:#fff;border-top:1px solid #dfe1e6;padding:10px 18px;display:flex;gap:10px;align-items:center;z-index:10}
.seg{display:flex;border:1px solid #dfe1e6;border-radius:8px;overflow:hidden}.seg button{border:0;border-right:1px solid #dfe1e6;padding:7px 14px}.seg button.on{background:#e9f2ff;color:#0052cc;font-weight:700}
.muted{color:#5e6c84;font-size:12px}
/* Drawer detail */
#overlay{display:none;position:fixed;inset:0;background:rgba(9,30,66,.35);z-index:20}
#drawer{display:none;position:fixed;top:0;right:0;bottom:0;width:min(760px,96vw);background:#fff;z-index:21;overflow-y:auto;padding:18px 20px 90px;box-shadow:-4px 0 20px rgba(0,0,0,.15)}
#drawer.open,#overlay.open{display:block}
.d-title{display:flex;gap:10px;align-items:flex-start}.d-title input{font-size:20px;font-weight:700;border:1px solid transparent;flex:1;padding:6px 8px}.d-title input:focus{border-color:#0052cc}
.d-cols{display:grid;grid-template-columns:1fr 260px;gap:20px;margin-top:14px}@media(max-width:700px){.d-cols{grid-template-columns:1fr}}
.d-label{font-weight:700;margin:14px 0 6px}.d-desc{width:100%;min-height:300px;line-height:1.6;padding:12px;background:#f4f5f7;border:1px solid #dfe1e6}
.d-card{border:1px solid #dfe1e6;border-radius:10px;padding:14px}.d-row{margin-bottom:14px}.d-row label{display:block;color:#5e6c84;font-size:12px;margin-bottom:4px}.d-row input,.d-row select,.d-row textarea{width:100%}
.pic{display:inline-flex;gap:6px;align-items:center;margin-right:8px}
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
<div id="wrap"></div>
<div class="footer"><button onclick="addEpic()">+ Create</button><span class="muted" id="footCount" style="margin-left:auto"></span>
<div class="seg"><button data-v="today" onclick="setRange('today',this)">Today</button><button data-v="week" onclick="setRange('week',this)" class="on">Weeks</button><button data-v="month" onclick="setRange('month',this)">Months</button><button data-v="quarter" onclick="setRange('quarter',this)">Quarters</button></div><span class="muted">ⓘ</span></div>
<div style="height:60px"></div>
<div id="overlay" onclick="closeDetail()"></div>
<aside id="drawer"></aside>
<script>
const KEY='proyek_epics_v1';
let RANGE='week';
let CUR=null;
function descTpl(name){return `A. Ringkasan Eksekutif\nJelaskan secara singkat (2-4 kalimat) produk/fitur apa yang diusulkan, untuk siapa, dan mengapa hal ini penting bagi bisnis maupun pengguna.\n\n[${name} - ringkasan singkat di sini]\n\nB. Latar Belakang\n[Konteks bisnis, tren pasar, atau kondisi saat ini yang melatarbelakangi kebutuhan ini]\n\nC. Tujuan & Sasaran (Goals & Objectives)\nC.1. Tujuan Bisnis\n[...]\nC.2. Tujuan Product\n[...]\n\nD. Target Pengguna & Persona\n[...]`;}
function seed(){return [{id:'E1',name:'01/PC/VII-2026 - Switching Rintis',key:'SCRUM-3',status:'In Progress',assignee:'fransiscus.deddy',date:'2026-07-08',startDate:'2026-07-08',dueDate:'2026-09-11',storyPoint:8,labels:'',sprint:'Sprint 1',pic:'fransiscus.deddy, rafif.taqiuddin',description:descTpl('01/PC/VII-2026 - Switching Rintis'),children:[
{id:'C1',key:'SCRUM-58',name:'Analys',type:'Task',status:'Done',assignee:'fransiscus.deddy',date:'2026-07-08',startDate:'2026-07-08',dueDate:'2026-07-10',storyPoint:3,labels:'',sprint:'Sprint 1',pic:'fransiscus.deddy',description:descTpl('Analys')},
{id:'C2',key:'SCRUM-4',name:'BE - Dev API',type:'Task',status:'Done',assignee:'fransiscus.deddy',date:'2026-07-10',startDate:'2026-07-10',dueDate:'2026-07-14',storyPoint:5,labels:'',sprint:'Sprint 1',pic:'fransiscus.deddy',description:descTpl('BE - Dev API')},
{id:'C3',key:'SCRUM-59',name:'Integration',type:'Task',status:'Done',assignee:'fransiscus.deddy',date:'2026-07-12',startDate:'2026-07-12',dueDate:'2026-07-15',storyPoint:3,labels:'',sprint:'Sprint 1',pic:'fransiscus.deddy',description:descTpl('Integration')},
{id:'C4',key:'SCRUM-322',name:'Bugfix',type:'Bugs',status:'Done',assignee:'fransiscus.deddy',date:'2026-07-13',startDate:'2026-07-13',dueDate:'2026-07-14',storyPoint:1,labels:'',sprint:'Sprint 1',pic:'fransiscus.deddy',description:descTpl('Bugfix')},
{id:'C8',key:'SCRUM-6',name:'SIT',type:'Task',status:'Done',assignee:'rafif.taqiuddin',date:'2026-07-15',startDate:'2026-07-15',dueDate:'2026-07-17',storyPoint:2,labels:'',sprint:'Sprint 1',pic:'rafif.taqiuddin',description:descTpl('SIT')},
{id:'C9',key:'SCRUM-60',name:'Deploy to prod',type:'Task',status:'Done',assignee:'fransiscus.deddy',date:'2026-07-17',startDate:'2026-07-17',dueDate:'2026-07-18',storyPoint:2,labels:'',sprint:'Sprint 1',pic:'fransiscus.deddy',description:descTpl('Deploy to prod')}]}];}
let data=JSON.parse(localStorage.getItem(KEY)||'null')||seed();
data.forEach(e=>{if(e.status==='Interview')e.status='In Review';if(!e.description)e.description=descTpl(e.name);if(!e.startDate)e.startDate=e.date||'';if(!e.dueDate)e.dueDate=e.date||'';e.children.forEach(c=>{if(c.status==='Interview')c.status='In Review';if(!c.description)c.description=descTpl(c.name);if(!c.startDate)c.startDate=c.date||'';if(!c.dueDate)c.dueDate=c.date||'';});});
let collapsed={};
function save(){localStorage.setItem(KEY,JSON.stringify(data));render();}
function esc(s){return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function ini(a){return (a||'?').trim().split(/[._ ,]+/).map(x=>x[0]).join('').slice(0,2).toUpperCase()}
function col(a){const c=['#0052cc','#008da6','#6554c0','#36b37e','#ff8b00','#ff5630'];let h=0;for(let ch of (a||'x'))h+=ch.charCodeAt(0);return c[h%c.length]}
function icon(t){return t==='Bugs'?'🐞':t==='Feature'?'✨':t==='Story'?'📖':t==='Epic'?'🟪':'☑'}
// 1. Dropdown Tim: cek semua key yg mungkin di dashboard ini, + link ke menu Tim
function teamList(){
  const keys=['tim_members','team_members','team','members','users','tim','dashboard_users','teamList','anggota_tim'];
  for(let k of keys){try{let m=JSON.parse(localStorage.getItem(k)||'null');if(Array.isArray(m)&&m.length){let out=m.map(x=>typeof x==='string'?x:(x.name||x.email||x.username||'')).filter(Boolean);if(out.length)return [...new Set(out)];}}catch(e){}}
  let s=new Set();data.forEach(e=>{s.add(e.assignee);if(e.pic)e.pic.split(',').forEach(x=>s.add(x.trim()));e.children.forEach(c=>{s.add(c.assignee);if(c.pic)c.pic.split(',').forEach(x=>s.add(x.trim()))})});return [...s].filter(Boolean);
}
function teamOptions(cur){return teamList().map(a=>`<option ${a===cur?'selected':''} value="${esc(a)}">${esc(a)}</option>`).join('')+`<option value="__link__">Lihat Tim... ↗</option>`}
function rangeInfo(){const n=new Date();n.setHours(0,0,0,0);let days=14,start=new Date(n);if(RANGE==='today'){days=1;}else if(RANGE==='week'){days=14;start.setDate(n.getDate()-6);}else if(RANGE==='month'){days=31;start.setDate(n.getDate()-15);}else if(RANGE==='quarter'){days=91;start.setDate(n.getDate()-45);}return {start,days};}
function inTime(d,mode){if(!mode||!d)return true;const x=new Date(d+'T00:00:00'),n=new Date();n.setHours(0,0,0,0);if(mode==='today')return x.getTime()===n.getTime();if(mode==='week'){const s=new Date(n);s.setDate(n.getDate()-n.getDay());const e=new Date(s);e.setDate(s.getDate()+6);return x>=s&&x<=e;}if(mode==='month')return x.getFullYear()===n.getFullYear()&&x.getMonth()===n.getMonth();if(mode==='quarter')return x.getFullYear()===n.getFullYear()&&Math.floor(x.getMonth()/3)===Math.floor(n.getMonth()/3);return true;}
function childMatch(c){const q=(document.getElementById('q').value||'').toLowerCase(),st=document.getElementById('fStatus').value,as=document.getElementById('fAssignee').value,tm=document.getElementById('fTime').value;if(q&&!(c.name.toLowerCase().includes(q)||c.assignee.toLowerCase().includes(q)||(c.type||'').toLowerCase().includes(q)))return false;if(st&&c.status!==st)return false;if(as&&c.assignee!==as)return false;if(tm&&!inTime(c.startDate||c.date,tm))return false;return true;}
function matches(e){const q=(document.getElementById('q').value||'').toLowerCase(),st=document.getElementById('fStatus').value,as=document.getElementById('fAssignee').value,tm=document.getElementById('fTime').value;if(!q&&!st&&!as&&!tm)return true;if(q&&(e.name.toLowerCase().includes(q)||e.assignee.toLowerCase().includes(q)))return true;if(st&&e.status===st)return true;if(as&&e.assignee===as)return true;if(tm&&inTime(e.startDate||e.date,tm))return true;return e.children.some(childMatch);}
function prog(e){if(!e.children.length)return 0;return Math.round(e.children.filter(c=>c.status==='Done').length/e.children.length*100)}
function barPos(s,e){const {start,days}=rangeInfo();const sd=new Date((s||new Date().toISOString().slice(0,10))+'T00:00:00');const ed=new Date((e||s||new Date().toISOString().slice(0,10))+'T00:00:00');let off=Math.floor((sd-start)/86400000);off=Math.max(0,Math.min(days-1,off));let w=Math.max(1,Math.floor((ed-sd)/86400000)+1);w=Math.min(days-off,w);return {left:(off/days*100).toFixed(2),width:(w/days*100).toFixed(2)};}
function render(){
  const ass=new Set();data.forEach(e=>{ass.add(e.assignee);e.children.forEach(c=>ass.add(c.assignee))});
  const sel=document.getElementById('fAssignee');const cur=sel.value;sel.innerHTML='<option value="">Semua Assignee</option>'+[...ass].map(a=>`<option>${esc(a)}</option>`).join('');sel.value=cur;
  const fAss=sel.value;let shown=data.filter(matches);
  const totalChild=data.reduce((a,e)=>a+e.children.length,0);const shownChild=shown.reduce((a,e)=>a+e.children.filter(childMatch).length,0);
  document.getElementById('count').textContent=shown.length+' Epic - '+shownChild+' Child';
  document.getElementById('footCount').textContent=shownChild+' of '+totalChild+' shown';
  const {start,days}=rangeInfo();const months=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
  let h=`<div class="grid head"><div>Work &nbsp;<span class="muted">Sprints</span></div><div>Status</div><div>Assignee</div><div><div class="tlhead">${Array.from({length:days},(_,i)=>{const d=new Date(start);d.setDate(start.getDate()+i);return `<span>${RANGE==='quarter'&&i%7!==0?'':months[d.getMonth()]+' '+d.getDate()}</span>`}).join('')}</div></div></div>`;
  shown.forEach(e=>{
    const kids=e.children.filter(childMatch);const p=prog(e);const epicAssOk=!fAss||e.assignee===fAss;const ep=barPos(e.startDate||e.date,e.dueDate||e.date);
    h+=`<div class="grid row epic-row"><div><span class="ic" onclick="toggle('${e.id}')">${collapsed[e.id]?'&gt;':'v'}</span> 🟪 <span class="key">${esc(e.key)}</span> <span class="nm" onclick="openDetail('${e.id}','')">${esc(e.name)}</span></div><div><div style="height:8px;background:#dfe1e6;border-radius:99px;overflow:hidden"><div style="width:${p}%;height:100%;background:#65a30d"></div></div><span class="muted">${p}%</span></div><div>${epicAssOk?`<span class="ava" style="background:${col(e.assignee)}">${ini(e.assignee)}</span> <span class="assName" onclick="openAssigneePicker(this,'${e.id}','')">${esc(e.assignee)}</span>`:`<span class="muted">— bukan ${esc(fAss)}</span>`} <button class="ic" onclick="addChildPrompt('${e.id}')">+</button></div><div><div class="barwrap"><div class="bar epic" onclick="openDetail('${e.id}','')" title="${esc(e.name)} - ${e.startDate} s/d ${e.dueDate}" style="left:${ep.left}%;width:${ep.width}%"></div></div></div></div>`;
    if(!collapsed[e.id]) kids.forEach(c=>{
      const bp=barPos(c.startDate||c.date,c.dueDate||c.date);const cls=c.status==='Done'?'done':c.status==='In Review'?'review':c.status==='In Progress'?'prog':'todo';
      h+=`<div class="grid row child-row"><div>${icon(c.type)} <span class="key">${esc(c.key)}</span> <span class="nm" onclick="openDetail('${e.id}','${c.id}')">${esc(c.name)}</span></div><div><select class="badge" onchange="setStatus('${e.id}','${c.id}',this.value)"><option ${c.status==='To Do'?'selected':''}>To Do</option><option ${c.status==='In Progress'?'selected':''}>In Progress</option><option ${c.status==='Done'?'selected':''}>Done</option><option ${c.status==='In Review'?'selected':''}>In Review</option></select></div><div><span class="ava" style="background:${col(c.assignee)}">${ini(c.assignee)}</span> <span class="assName" onclick="openAssigneePicker(this,'${e.id}','${c.id}')">${esc(c.assignee)}</span></div><div><div class="barwrap"><div class="bar ${cls}" onclick="openDetail('${e.id}','${c.id}')" title="${esc(c.name)} - ${c.startDate} s/d ${c.dueDate}" style="left:${bp.left}%;width:${bp.width}%"></div></div></div></div>`;
    });
  });
  document.getElementById('wrap').innerHTML=h||'<div style="padding:20px">Tidak ada item. Coba Reset.</div>';
}
function setRange(v,btn){RANGE=v;document.querySelectorAll('.seg button').forEach(b=>b.classList.toggle('on',b.dataset.v===v));render();}
function toggle(id){collapsed[id]=!collapsed[id];render();}
function newKey(pre){return pre+'-'+Math.floor(100+Math.random()*900);}
function addEpic(){const n=prompt('Nama Epic baru');if(!n)return;const a=prompt('Assignee Epic','fransiscus.deddy')||'Unassigned';data.unshift({id:'E'+Date.now(),name:n,key:newKey('SCRUM'),status:'To Do',assignee:a,date:new Date().toISOString().slice(0,10),startDate:new Date().toISOString().slice(0,10),dueDate:new Date().toISOString().slice(0,10),storyPoint:0,labels:'',sprint:'',pic:a,description:descTpl(n),children:[]});save();openDetail(data[0].id,'');}
function getItem(eid,cid){const e=data.find(x=>x.id===eid);if(!e)return null;if(!cid)return {e,it:e,parent:null};const c=e.children.find(x=>x.id===cid);return {e,it:c,parent:e};}
function openDetail(eid,cid){const g=getItem(eid,cid);if(!g||!g.it)return;CUR={eid,cid};const it=g.it;const parentName=g.parent?g.parent.name+' ('+g.parent.key+')':'- (Epic utama)';const pics=(it.pic||it.assignee||'').split(',').map(s=>s.trim()).filter(Boolean);document.getElementById('drawer').innerHTML=`
<div class="d-title"><span style="font-size:22px">${icon(it.type||'Epic')}</span><input id="dName" value="${esc(it.name)}" onblur="saveDetailField('name',this.value)"><button onclick="closeDetail()">✕</button></div>
<div style="display:flex;gap:8px;margin-top:10px;align-items:center"><select id="dStatus" onchange="saveDetailField('status',this.value)" style="background:#e3fcef;font-weight:700"><option ${it.status==='To Do'?'selected':''}>To Do</option><option ${it.status==='In Progress'?'selected':''}>In Progress</option><option ${it.status==='Done'?'selected':''}>Done</option><option ${it.status==='In Review'?'selected':''}>In Review</option></select><span>✔ ${esc(it.status||'')}</span><span style="margin-left:auto">👁 1</span><span>···</span></div>
<div class="d-cols"><div><div class="d-label">Description</div><textarea class="d-desc" id="dDesc" onblur="saveDetailField('description',this.value)">${esc(it.description||descTpl(it.name))}</textarea><div class="muted" style="margin-top:6px">Show full description</div><button style="margin-top:12px" onclick="addChildPrompt('${g.e.id}')">+ Add linked work item</button><div class="d-label">Attachments</div><div class="muted">Belum ada attachment — drag file ke sini (nanti bisa ditambah).</div></div>
<div><div class="d-card"><b>Details</b>
<div class="d-row"><label>Assignee</label><select id="dAssignee" onchange="assigneeChanged(this)">${teamOptions(it.assignee)}</select><div style="margin-top:4px"><a href="tim.html" style="font-size:12px;color:#0052cc">Lihat daftar Tim ↗</a></div></div>
<div class="d-row"><label>Labels</label><input id="dLabels" value="${esc(it.labels||'')}" placeholder="misal: switching, rintis" onblur="saveDetailField('labels',this.value)"></div>
<div class="d-row"><label>Parent</label><div>${esc(parentName)}</div></div>
<div class="d-row"><label>Team</label><input id="dTeam" value="${esc(it.team||'Squad Switching')}" onblur="saveDetailField('team',this.value)"></div>
<div class="d-row"><label>Due date</label><input type="date" id="dDue" value="${esc(it.dueDate||it.date||'')}" onchange="saveDetailField('dueDate',this.value)"></div>
<div class="d-row"><label>Start date</label><input type="date" id="dStart" value="${esc(it.startDate||it.date||'')}" onchange="saveDetailField('startDate',this.value)"></div>
<div class="d-row"><label>Sprint</label><input id="dSprint" value="${esc(it.sprint||'')}" placeholder="Sprint 1" onblur="saveDetailField('sprint',this.value)"></div>
<div class="d-row"><label>Story point estimate</label><input type="number" id="dSP" value="${esc(it.storyPoint==null?'':it.storyPoint)}" placeholder="0" onblur="saveDetailField('storyPoint',this.value)"></div>
<div class="d-row"><label>PIC</label><input id="dPIC" value="${esc(it.pic||'')}" placeholder="fransiscus.deddy, rafif.taqiuddin" onblur="saveDetailField('pic',this.value)"><div style="margin-top:6px">${pics.map(a=>`<span class="pic"><span class="ava" style="background:${col(a)}">${ini(a)}</span>${esc(a)}</span>`).join('')}</div></div>
</div><button class="pri" style="width:100%;margin-top:10px" onclick="closeDetail()">Done</button></div></div>`;
document.getElementById('drawer').classList.add('open');document.getElementById('overlay').classList.add('open');}
function assigneeChanged(sel){if(sel.value==='__link__'){location.href='tim.html';return;}saveDetailField('assignee',sel.value);saveDetailField('pic',sel.value);}
function saveDetailField(f,v){if(!CUR)return;const g=getItem(CUR.eid,CUR.cid);if(!g||!g.it)return;if(f==='storyPoint')v=parseInt(v||'0',10)||0;g.it[f]=v;if(f==='startDate'||f==='dueDate')g.it.date=g.it.startDate||g.it.date;if(f==='name')document.getElementById('dName').value=v;save();if(f==='assignee'||f==='pic'||f==='startDate'||f==='dueDate')openDetail(CUR.eid,CUR.cid);}
function closeDetail(){CUR=null;document.getElementById('drawer').classList.remove('open');document.getElementById('overlay').classList.remove('open');}
function openAssigneePicker(el,eid,cid){const g=getItem(eid,cid);if(!g)return;const s=document.createElement('select');s.innerHTML=teamOptions(g.it.assignee);s.onchange=()=>{if(s.value==='__link__'){location.href='tim.html';return;}g.it.assignee=s.value;g.it.pic=s.value;save();};el.replaceWith(s);s.focus();}
function addChildPrompt(epicId){const e=data.find(x=>x.id===epicId);if(!e)return;const n=prompt('Create child - Nama Task / Feature / Bugs');if(!n)return;const t=prompt('Tipe (Task / Feature / Bugs)','Task')||'Task';const a=prompt('Assignee',e.assignee)||e.assignee;e.children.push({id:'C'+Date.now(),key:newKey('SCRUM'),name:n,type:t,status:'To Do',assignee:a,date:new Date().toISOString().slice(0,10),startDate:new Date().toISOString().slice(0,10),dueDate:new Date().toISOString().slice(0,10),storyPoint:0,labels:'',sprint:e.sprint||'',pic:a,description:descTpl(n)});save();openDetail(epicId,e.children[e.children.length-1].id);}
function setStatus(eid,cid,v){const e=data.find(x=>x.id===eid);const c=e&&e.children.find(x=>x.id===cid);if(!c)return;c.status=v;save();}
function delChild(eid,cid){if(!confirm('Hapus child ini?'))return;const e=data.find(x=>x.id===eid);e.children=e.children.filter(x=>x.id!==cid);save();}
function resetFilter(){document.getElementById('q').value='';document.getElementById('fStatus').value='';document.getElementById('fAssignee').value='';document.getElementById('fTime').value='';render();}
render();
</script></body></html>
"""
pathlib.Path("proyek.html").write_text(html, encoding="utf-8")
print("OK proyek.html detail drawer, len:", len(html))
