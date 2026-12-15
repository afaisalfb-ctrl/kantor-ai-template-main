# -*- coding: utf-8 -*-
import pathlib
html = r"""<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Scrum - Sprint Planning</title>
<style>*{box-sizing:border-box}body{font-family:-apple-system,system-ui,sans-serif;margin:0;font-size:14px;color:#172b4d}
header{display:flex;gap:14px;padding:12px 18px;border-bottom:1px solid #dfe1e6;align-items:center}header a{color:#0052cc;text-decoration:none;font-weight:600}
.topbar{display:flex;gap:8px;flex-wrap:wrap;padding:10px 18px;border-bottom:1px solid #dfe1e6;position:sticky;top:0;background:#fff;z-index:5}
input,select,button{padding:7px 10px;border:1px solid #dfe1e6;border-radius:6px;font-size:13px;background:#fff}button{cursor:pointer}button.pri{background:#0052cc;color:#fff;border-color:#0052cc}button.green{background:#00875a;color:#fff;border-color:#00875a}
.wrap{display:grid;grid-template-columns:1fr 1fr;gap:0;min-height:80vh}.col{padding:14px;border-right:1px solid #dfe1e6}.col h2{margin:0 0 6px}.muted{color:#5e6c84;font-size:12px}
.card{border:1px solid #dfe1e6;border-radius:10px;padding:10px;margin:8px 0;background:#fff}.card.epic{border-left:5px solid #403294}.card.sub{margin-left:22px;background:#fafbfc}
.type-ic{display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:5px;color:#fff;font-size:12px;font-weight:700}.bug{background:#de350b}.feat{background:#6554c0}.task{background:#0052cc}.story{background:#00875a}.sub{background:#6b778c}.epic{background:#403294}
.ava{width:24px;height:24px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:11px}
.sp{background:#e9f2ff;color:#0052cc;font-weight:700;border-radius:99px;padding:2px 8px;font-size:12px}
.sum{border:1px solid #dfe1e6;border-radius:10px;padding:10px;background:#f4f5f7;margin:10px 0}
.sumrow{display:flex;justify-content:space-between;padding:4px 0;border-bottom:1px solid #eee}
#modal{display:none;position:fixed;inset:0;background:rgba(9,30,66,.4);z-index:20;align-items:center;justify-content:center}#modal.open{display:flex}
.modal-box{background:#fff;border-radius:12px;padding:20px;width:min(480px,92vw)} .modal-box label{display:block;color:#5e6c84;font-size:12px;margin:12px 0 4px}.modal-box input,.modal-box select{width:100%}
.banner{background:#e6fcff;border:1px solid #00b8d9;border-radius:10px;padding:10px;margin:10px 0}
@media(max-width:900px){.wrap{grid-template-columns:1fr}}
</style></head><body>
<header><a href="dashboard-jira-baru.html">Beranda</a><a href="board.html">Board</a><a href="proyek.html">Proyek</a><b>Scrum</b><span class="muted">Sprint Planning</span></header>
<div class="topbar"><input id="q" placeholder="Cari Epic / Task / Assignee..." style="min-width:230px" oninput="render()"><select id="fAssignee" onchange="render()"><option value="">Semua Assignee</option></select><select id="fType" onchange="render()"><option value="">Semua Tipe</option><option>Task</option><option>Feature</option><option>Bugs</option><option>Story</option><option>Subtask</option></select><button onclick="resetF()">Reset</button><span class="muted" id="count"></span><button class="green" style="margin-left:auto" onclick="openStart()">▶ Start Sprint</button></div>
<div id="activeBanner"></div>
<div class="wrap"><div class="col"><h2>📋 Backlog</h2><div class="muted">Tasklist yang belum masuk sprint. Klik <b>→ Scrum</b> untuk masukin ke sprint yang akan jalan.</div><div id="backlog"></div></div>
<div class="col" style="background:#f8fafc"><h2>🏃 Scrum <span class="muted">- Sprint yang akan jalan</span></h2><div id="scrumSum"></div><div id="scrumList"></div></div></div>
<div id="modal"><div class="modal-box"><h3 style="margin:0">▶ Start Sprint</h3><label>Nama Sprint</label><input id="sName" value="SCRUM Sprint 8"><label>Start Date</label><input type="date" id="sStart"><label>End Date</label><input type="date" id="sEnd"><label>Goal Sprint (opsional)</label><input id="sGoal" placeholder="misal: Switching Rintis go-live"><div id="sSumModal" class="muted" style="margin-top:10px"></div><div style="display:flex;gap:8px;margin-top:16px"><button class="pri" style="flex:1" onclick="saveSprint()">Save & Start Sprint</button><button onclick="closeStart()">Batal</button></div></div></div>
<script>
const KEY='proyek_epics_v1';const SKEY='scrum_plan_v1';const AKEY='scrum_active_v1';
let data=[];let scrumIds=new Set();let active=null;
try{data=JSON.parse(localStorage.getItem(KEY)||'null')||[];}catch(e){data=[];}
try{scrumIds=new Set(JSON.parse(localStorage.getItem(SKEY)||'[]'));}catch(e){}
try{active=JSON.parse(localStorage.getItem(AKEY)||'null');}catch(e){}
async function load(){if(data.length){render();return;}try{let r=await fetch('proyek-data.json');let j=await r.json();if(Array.isArray(j))data=j;}catch(e){}try{let r2=await fetch('laporan-jira.json');let j2=await r2.json();if(j2.active_tasks){let g={};j2.active_tasks.forEach(it=>{let s=it.sprint||'Tanpa Sprint';if(!g[s])g[s]={id:'E-'+s,name:s,key:'SPRINT',status:'In Progress',assignee:it.assignee||'',children:[]};g[s].children.push({id:it.id,key:it.id,name:it.title,type:it.issuetype==='Bug'?'Bugs':it.issuetype||'Task',status:it.status||'To Do',assignee:it.assignee||'',storyPoint:0,children:[]});});data=Object.values(g);}}catch(e){}render();}
function esc(s){return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function ini(a){return (a||'?').trim().split(/[._ ,]+/).map(x=>x[0]).join('').slice(0,2).toUpperCase()}
function col(a){const c=['#0052cc','#008da6','#6554c0','#36b37e','#ff8b00','#ff5630'];let h=0;for(let ch of (a||'x'))h+=ch.charCodeAt(0);return c[h%c.length]}
function icon(t){if(t==='Bugs')return '<span class="type-ic bug">●</span>';if(t==='Feature')return '<span class="type-ic feat">◆</span>';if(t==='Story')return '<span class="type-ic story">▣</span>';if(t==='Subtask')return '<span class="type-ic sub">↳</span>';if(t==='Epic')return '<span class="type-ic epic">⚡</span>';return '<span class="type-ic task">✓</span>';}
function flat(){let out=[];data.forEach(e=>{out.push({kind:'Epic',epic:e,it:e,parent:null});e.children.forEach(c=>{out.push({kind:c.type,epic:e,it:c,parent:e});(c.children||[]).forEach(s=>out.push({kind:'Subtask',epic:e,it:s,parent:c}));});});return out;}
function spOf(it){return parseInt(it.storyPoint||0,10)||0;}
function match(it){const q=(document.getElementById('q').value||'').toLowerCase(),a=document.getElementById('fAssignee').value,ty=document.getElementById('fType').value;if(q&&!(it.name.toLowerCase().includes(q)||(it.assignee||'').toLowerCase().includes(q)))return false;if(a&&it.assignee!==a)return false;if(ty&&it.type!==ty&&!(ty==='Subtask'&&it.type==='Subtask')){if(ty!==(it.type||''))return false;}return true;}
function render(){
  const all=flat();
  const ass=new Set(all.map(x=>x.it.assignee).filter(Boolean));const sel=document.getElementById('fAssignee');const cur=sel.value;sel.innerHTML='<option value="">Semua Assignee</option>'+[...ass].map(a=>'<option>'+esc(a)+'</option>').join('');sel.value=cur;
  document.getElementById('count').textContent=all.length+' item - '+scrumIds.size+' di Scrum';
  let bl='',sc='',scItems=[];
  all.forEach(x=>{if(!match(x.it))return;const inSc=scrumIds.has(x.it.id);const card='<div class="card '+(x.kind==='Epic'?'epic':x.kind==='Subtask'?'sub':'')+'">'+icon(x.kind==='Epic'?'Epic':x.it.type)+' <b>'+esc(x.it.key||'')+'</b> '+esc(x.it.name)+' <span style="float:right"><span class="sp">'+spOf(x.it)+' SP</span></span><div class="muted" style="margin-top:6px">Epic: '+esc(x.epic.name)+' • '+esc(x.kind)+' • '+esc(x.it.status||'')+'</div><div style="margin-top:6px;display:flex;gap:6px;align-items:center"><span class="ava" style="background:'+col(x.it.assignee)+'">'+ini(x.it.assignee)+'</span>'+esc(x.it.assignee||'')+' <span style="margin-left:auto">SP: <input type="number" min="0" value="'+spOf(x.it)+'" style="width:60px" onchange="setSP(\\''+x.it.id+'\\',this.value)"> '+(inSc?'<button onclick="removeScrum(\\''+x.it.id+'\\')">← Backlog</button>':'<button class="pri" onclick="addScrum(\\''+x.it.id+'\\')">→ Scrum</button>')+'</span></div></div>';if(inSc){sc+=card;scItems.push(x.it);}else{bl+=card;}});
  document.getElementById('backlog').innerHTML=bl||'<div class="muted" style="padding:16px">Backlog kosong / terfilter.</div>';
  document.getElementById('scrumList').innerHTML=sc||'<div class="muted" style="padding:16px">Scrum masih kosong. Klik <b>→ Scrum</b> di Backlog.</div>';
  // total SP per assignee di Scrum
  let per={};let tot=0;scItems.forEach(it=>{let a=it.assignee||'Unassigned';per[a]=(per[a]||0)+spOf(it);tot+=spOf(it);});
  let sumHtml='<div class="sum"><b>Jumlah Story Point di Scrum: '+tot+' SP - '+scItems.length+' item</b>'+Object.entries(per).sort((a,b)=>b[1]-a[1]).map(([a,sp])=>'<div class="sumrow"><span><span class="ava" style="background:'+col(a)+'">'+ini(a)+'</span> '+esc(a)+'</span><b>'+sp+' SP</b></div>').join('')+'</div>';
  document.getElementById('scrumSum').innerHTML=sumHtml;
  document.getElementById('activeBanner').innerHTML=active?'<div class="banner"><b>🏃 Sprint aktif: '+esc(active.name)+'</b> — '+esc(active.start)+' s/d '+esc(active.end)+' • '+esc(active.goal||'')+' • '+active.count+' item • '+active.sp+' SP <button style="float:right" onclick="finishSprint()">Selesaikan Sprint</button></div>':'';
  document.getElementById('sSumModal').textContent='Isi Scrum saat ini: '+scItems.length+' item, '+tot+' SP';
}
function saveScrum(){localStorage.setItem(SKEY,JSON.stringify([...scrumIds]));}
function addScrum(id){scrumIds.add(id);saveScrum();render();}
function removeScrum(id){scrumIds.delete(id);saveScrum();render();}
function setSP(id,v){let f=flat().find(x=>x.it.id===id);if(!f)return;f.it.status=f.it.status;f.it.storyPoint=parseInt(v||'0',10)||0;localStorage.setItem(KEY,JSON.stringify(data));render();}
function resetF(){document.getElementById('q').value='';document.getElementById('fAssignee').value='';document.getElementById('fType').value='';render();}
function openStart(){const t=new Date();const e=new Date();e.setDate(t.getDate()+13);document.getElementById('sStart').value=t.toISOString().slice(0,10);document.getElementById('sEnd').value=e.toISOString().slice(0,10);document.getElementById('modal').classList.add('open');render();}
function closeStart(){document.getElementById('modal').classList.remove('open');}
function saveSprint(){const name=document.getElementById('sName').value.trim()||'SCRUM Sprint';const start=document.getElementById('sStart').value;const end=document.getElementById('sEnd').value;const goal=document.getElementById('sGoal').value;if(!start||!end){alert('Isi Start Date & End Date dulu');return;}let items=flat().filter(x=>scrumIds.has(x.it.id));let sp=items.reduce((a,x)=>a+spOf(x.it),0);active={name,start,end,goal,count:items.length,sp,ids:[...scrumIds],savedAt:new Date().toISOString()};localStorage.setItem(AKEY,JSON.stringify(active));localStorage.setItem('scrum_history_'+Date.now(),JSON.stringify(active));closeStart();render();alert('Sprint "'+name+'" dimulai: '+start+' s/d '+end+' • '+items.length+' item • '+sp+' SP');}
function finishSprint(){if(!confirm('Selesaikan sprint aktif "'+active.name+'"?'))return;active=null;localStorage.removeItem(AKEY);scrumIds.clear();saveScrum();render();}
load();
</script></body></html>
"""
pathlib.Path("scrum.html").write_text(html, encoding="utf-8")
print("OK scrum.html dibuat, len:", len(html))
