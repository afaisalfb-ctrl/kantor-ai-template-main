# -*- coding: utf-8 -*-
import pathlib, re
p = pathlib.Path("proyek.html")
t = p.read_text(encoding="utf-8")
# 6. Interview -> In Review (semua, termasuk data lama)
t = t.replace("Interview", "In Review")
# --- helper tim: ambil dari localStorage tim, fallback ke assignee yg ada ---
if "TEAM_LIST" not in t:
    t = t.replace("const KEY='proyek_epics_v1';",
        "const KEY='proyek_epics_v1';\nfunction teamList(){try{let m=JSON.parse(localStorage.getItem('tim_members')||'null');if(Array.isArray(m)&&m.length)return m.map(x=>typeof x==='string'?x:(x.name||x.email||'')).filter(Boolean);}catch(e){}let s=new Set();data.forEach(e=>{s.add(e.assignee);e.children.forEach(c=>s.add(c.assignee))});return [...s];}\nfunction esc2(s){return String(s||'').replace(/\"/g,'&quot;')}")
# --- ganti matches + render lama dgn yg filter child juga ---
t = re.sub(r"function matches\(e\)\{.*?function prog", """function childMatch(c){
  const q=(document.getElementById('q').value||'').toLowerCase(),st=document.getElementById('fStatus').value,as=document.getElementById('fAssignee').value,tm=document.getElementById('fTime').value;
  if(q&&!(c.name.toLowerCase().includes(q)||c.assignee.toLowerCase().includes(q)||(c.type||'').toLowerCase().includes(q)))return false;
  if(st&&c.status!==st)return false;
  if(as&&c.assignee!==as)return false;
  if(tm&&!inTime(c.date,tm))return false;
  return true;
}
function matches(e){
  const q=(document.getElementById('q').value||'').toLowerCase(),st=document.getElementById('fStatus').value,as=document.getElementById('fAssignee').value,tm=document.getElementById('fTime').value;
  if(!q&&!st&&!as&&!tm)return true;
  if(q&&(e.name.toLowerCase().includes(q)||e.assignee.toLowerCase().includes(q)))return true;
  if(st&&e.status===st)return true;
  if(as&&e.assignee===as)return true;
  if(tm&&inTime(e.date,tm))return true;
  return e.children.some(childMatch);
}
function prog""", t, flags=re.S)
# --- render: filter child yg ditampilin + nama bisa edit langsung + assignee jadi dropdown ---
t = re.sub(r"function render\(\)\{.*?\\nfunction toggle", """function render(){
  const ass=new Set();data.forEach(e=>{ass.add(e.assignee);e.children.forEach(c=>ass.add(c.assignee))});
  const sel=document.getElementById('fAssignee');const cur=sel.value;
  sel.innerHTML='<option value="">Semua Assignee</option>'+[...ass].map(a=>`<option>${esc(a)}</option>`).join('');sel.value=cur;
  let shown=data.filter(matches);
  document.getElementById('count').textContent=shown.length+' Epic - '+shown.reduce((a,e)=>a+e.children.filter(childMatch).length,0)+' Child (terfilter)';
  renderTimeline(shown);
  let h='';
  shown.forEach(e=>{
    const p=prog(e);
    const kids=e.children.filter(childMatch);
    h+=`<tr class="epic"><td><span class="ic" onclick="toggle('${e.id}')" title="Expand / Collapse">${collapsed[e.id]?'&gt;':'v'}</span> <span title="Epic">⚡</span> <span class="key">${esc(e.key)}</span> <span contenteditable="true" onblur="renameEpic('${e.id}',this.innerText)" onkeydown="if(event.key==='Enter'){event.preventDefault();this.blur()}" title="Klik untuk edit nama Epic">${esc(e.name)}</span></td><td><div class="bar"><i style="width:${p}%"></i></div> <span class="muted">${p}%</span></td><td><span class="ava" style="background:${col(e.assignee)}">${ini(e.assignee)}</span> <span class="assName" onclick="editAssigneeEpic(this,'${e.id}')" title="Klik untuk ganti assignee">${esc(e.assignee)}</span></td><td><button class="ic" onclick="addChildPrompt('${e.id}')" title="Create child item">+</button> <button class="ic" onclick="epicMenu('${e.id}')" title="More">...</button></td></tr>`;
    if(!collapsed[e.id]){kids.forEach(c=>{
      h+=`<tr class="child"><td>${icon(c.type)} <span class="key">${esc(c.key)}</span> <span contenteditable="true" onblur="renameChild('${e.id}','${c.id}',this.innerText)" onkeydown="if(event.key==='Enter'){event.preventDefault();this.blur()}" title="Klik untuk edit nama">${esc(c.name)}</span></td><td><select class="badge" onchange="setStatus('${e.id}','${c.id}',this.value)"><option ${c.status==='To Do'?'selected':''}>To Do</option><option ${c.status==='In Progress'?'selected':''}>In Progress</option><option ${c.status==='Done'?'selected':''}>Done</option><option ${c.status==='In Review'?'selected':''}>In Review</option></select></td><td><span class="ava" style="background:${col(c.assignee)}">${ini(c.assignee)}</span> <span class="assName" onclick="editAssigneeChild(this,'${e.id}','${c.id}')" title="Klik untuk ganti assignee">${esc(c.assignee)}</span></td><td><button class="ic" onclick="delChild('${e.id}','${c.id}')" title="Delete child">🗑️</button></td></tr>`
    })}
  });
  document.getElementById('list').innerHTML=h||'<tr><td colspan="4" style="padding:20px">Tidak ada Epic yang cocok. Coba Reset.</td></tr>';
}
function renderTimeline(shown){
  let box=document.getElementById('timeline');
  if(!box)return;
  const tm=document.getElementById('fTime').value;
  let days=30,label='30 hari terakhir';
  if(tm==='today'){days=1;label='Today';} else if(tm==='week'){days=7;label='This Week';} else if(tm==='month'){days=30;label='This Month';} else if(tm==='quarter'){days=90;label='This Quarter';}
  const n=new Date();n.setHours(0,0,0,0);
  const start=new Date(n);start.setDate(n.getDate()-days+1);
  let h=`<div style="display:flex;justify-content:space-between;align-items:center"><b>Timeline - ${label}</b><span class="muted">${start.toISOString().slice(0,10)} s/d ${n.toISOString().slice(0,10)}</span></div>`;
  shown.forEach(e=>{
    const kids=e.children.filter(childMatch);
    const all=[e,...kids];
    all.forEach((it,i)=>{
      const d=new Date((it.date||n.toISOString().slice(0,10))+'T00:00:00');
      const off=Math.max(0,Math.min(days-1,Math.floor((d-start)/86400000)));
      const left=(off/days*100).toFixed(1);
      const nm=i===0?('EPIC '+e.name):(icon(it.type)+' '+it.name);
      h+=`<div style="display:flex;gap:8px;align-items:center;margin-top:6px"><span style="width:260px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:13px">${esc(nm)}</span><div style="flex:1;background:#f1f5f9;height:18px;border-radius:99px;position:relative"><div title="${esc(it.name)} - ${it.date||''} - ${it.status||''}" style="position:absolute;left:${left}%;width:${Math.max(4,100/days)}%;height:100%;border-radius:99px;background:${i===0?'#2563eb':(it.status==='Done'?'#22c55e':it.status==='In Review'?'#f59e0b':'#94a3b8')}"></div></div><span class="muted" style="width:90px;font-size:12px">${it.date||''} - ${it.status||''}</span></div>`;
    });
  });
  box.innerHTML=h||'<span class="muted">Tidak ada item di range ini.</span>';
}
function renameEpic(id,txt){const e=data.find(x=>x.id===id);if(!e)return;txt=txt.trim();if(txt&&txt!==e.name){e.name=txt;save();}}
function renameChild(eid,cid,txt){const e=data.find(x=>x.id===eid);const c=e&&e.children.find(x=>x.id===cid);if(!c)return;txt=txt.trim();if(txt&&txt!==c.name){c.name=txt;save();}}
function assSelect(cur,fn){const opts=teamList().map(a=>`<option ${a===cur?'selected':''}>${esc(a)}</option>`).join('');const s=document.createElement('select');s.innerHTML=opts+'<option value="__link__">Lihat Tim...</option>';s.onchange=()=>{if(s.value==='__link__'){location.href='tim.html';return;}fn(s.value);};s.onblur=()=>{setTimeout(()=>{if(s.parentNode)s.parentNode.replaceChild(document.createTextNode(cur),s);render();},150)};return s;}
function editAssigneeEpic(el,id){const e=data.find(x=>x.id===id);if(!e)return;const s=assSelect(e.assignee,(v)=>{e.assignee=v;save();});el.replaceWith(s);s.focus();}
function editAssigneeChild(el,eid,cid){const e=data.find(x=>x.id===eid);const c=e&&e.children.find(x=>x.id===cid);if(!c)return;const s=assSelect(c.assignee,(v)=>{c.assignee=v;save();});el.replaceWith(s);s.focus();}
function toggle""", t, flags=re.S)
# --- tambah box timeline di atas tabel, kalau belum ada ---
if 'id="timeline"' not in t:
    t = t.replace('<table>', '<div id="timeline" style="margin:12px 20px;padding:12px;border:1px solid #e5e7eb;border-radius:12px;background:#fff"></div><table>')
# --- status di add/edit prompt juga In Review ---
t = t.replace("In Progress / Done / Interview", "In Progress / Done / In Review")
t = t.replace("(To Do / In Progress / Done / Interview)", "(To Do / In Progress / Done / In Review)")
# --- migrasi data lama di localStorage: Interview -> In Review saat load ---
t = t.replace("let data=JSON.parse(localStorage.getItem(KEY)||'null')||seed();",
  "let data=JSON.parse(localStorage.getItem(KEY)||'null')||seed();\ndata.forEach(e=>{if(e.status==='Interview')e.status='In Review';e.children.forEach(c=>{if(c.status==='Interview')c.status='In Review';});});")
p.write_text(t, encoding="utf-8")
print("OK fix_proyek3 selesai, len:", len(t))
