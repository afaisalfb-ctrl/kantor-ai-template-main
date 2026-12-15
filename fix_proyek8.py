# -*- coding: utf-8 -*-
import pathlib, re
p = pathlib.Path("proyek.html")
t = p.read_text(encoding="utf-8")
t = re.sub(r"function prog\(e\)\{[^}]*\}", "function prog(e){if(e.status==='Done')return 100;if(!e.children.length)return 0;return Math.round(e.children.filter(c=>c.status==='Done').length/e.children.length*100)}", t)
if "function setEpicStatus" not in t:
    t = t.replace("function setStatus(", "function setEpicStatus(eid,v){const e=data.find(x=>x.id===eid);if(!e)return;e.status=v;if(v==='Done'){e.children.forEach(c=>{c.status='Done';if(c.children)c.children.forEach(s=>s.status='Done');});}save();}\nfunction setStatus(")
t = t.replace("openAssigneePicker", "openAssigneeDropdown")
t = t.replace("editAssigneeEpic", "openAssigneeDropdown")
t = t.replace("editAssigneeChild", "openAssigneeDropdown")
t = t.replace("""<span class="nm" onclick="openDetail('${e.id}','')">${esc(e.name)}</span>""", """<span class="nm" onclick="openDetail('${e.id}','')">${esc(e.name)}</span> <button class="ic" onclick="addChildPrompt('${e.id}')" title="Tambah Task / Feature / Bugs">+</button>""")
t = t.replace("""<span class="nm" onclick="openDetail('${e.id}','${c.id}')">${esc(c.name)}</span>""", """<span class="nm" onclick="openDetail('${e.id}','${c.id}')">${esc(c.name)}</span> <button class="ic" onclick="addSubtaskPrompt('${e.id}','${c.id}')" title="Tambah Subtask">+</button>""")
old = """<div><div style="height:8px;background:#dfe1e6;border-radius:99px;overflow:hidden"><div style="width:${p}%;height:100%;background:#65a30d"></div></div><span class="muted">${p}%</span></div>"""
new = """<div><select class="badge" onchange="setEpicStatus('${e.id}',this.value)"><option ${e.status==='To Do'?'selected':''}>To Do</option><option ${e.status==='In Progress'?'selected':''}>In Progress</option><option ${e.status==='Done'?'selected':''}>Done</option><option ${e.status==='In Review'?'selected':''}>In Review</option></select><div style="height:8px;background:#dfe1e6;border-radius:99px;overflow:hidden;margin-top:4px"><div style="width:${p}%;height:100%;background:#65a30d"></div></div><span class="muted">${p}%</span></div>"""
if old in t:
    t = t.replace(old, new)
t = re.sub(r"\.grid\{[^}]*\}", ".grid{display:grid;grid-template-columns:var(--work-w,420px) 130px 190px 1fr;border-bottom:1px solid #dfe1e6;align-items:center}", t)
if "proyek_work_w" not in t:
    t = t.replace("</script></body>", """(function(){function applyW(w){document.querySelectorAll('.grid').forEach(g=>{g.style.gridTemplateColumns=w+' 130px 190px 1fr';});}const s=localStorage.getItem('proyek_work_w');if(s){document.documentElement.style.setProperty('--work-w',s);}const h=document.getElementById('resizeHandle');if(!h)return;let sx=0,sw=420,drag=false;h.addEventListener('mousedown',e=>{drag=true;sx=e.clientX;sw=parseInt(getComputedStyle(document.documentElement).getPropertyValue('--work-w'))||420;e.preventDefault();});document.addEventListener('mousemove',e=>{if(!drag)return;let w=Math.max(220,Math.min(900,sw+(e.clientX-sx)));let ws=w+'px';document.documentElement.style.setProperty('--work-w',ws);applyW(ws);localStorage.setItem('proyek_work_w',ws);});document.addEventListener('mouseup',()=>{drag=false;});})();\n</script></body>""")
if "function openAssigneeDropdown" not in t:
    t = t.replace("function setStatus(", """function closeAssDrop(){document.querySelectorAll('.ass-drop').forEach(x=>x.remove());}
function openAssigneeDropdown(el,eid,cid){closeAssDrop();const r=el.getBoundingClientRect();const d=document.createElement('div');d.className='ass-drop';d.style.left=r.left+'px';d.style.top=(r.bottom+4)+'px';d.innerHTML=`<div style="padding:8px 12px;font-weight:700">Pilih Assignee <span style="float:right;cursor:pointer" onclick="closeAssDrop()">✕</span></div>`+teamList().map(a=>`<button onclick="setAssigneeFromDrop('${eid}','${cid}','${esc(a)}')"><span class="ava" style="background:${col(a)}">${ini(a)}</span>${esc(a)}</button>`).join('')+`<button onclick="location.href='tim.html'" style="color:#0052cc;font-weight:700">Lihat Menu Tim</button>`;document.body.appendChild(d);}
function setAssigneeFromDrop(eid,cid,name){const g=getItem(eid,cid);if(!g||!g.it)return;g.it.assignee=name;g.it.pic=name;closeAssDrop();save();}
function setStatus(""")
p.write_text(t, encoding="utf-8")
print("OK fix8, len", len(t))
