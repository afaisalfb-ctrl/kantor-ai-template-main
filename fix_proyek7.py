# -*- coding: utf-8 -*-
import pathlib, re
p = pathlib.Path("proyek.html")
t = p.read_text(encoding="utf-8")
# --- 3. CSS resize + dropdown assignee + subtask row ---
t = t.replace("</style>", """
:root{--work-w:420px}
.grid{grid-template-columns:var(--work-w) 110px 190px 1fr !important}
.th-work{position:relative;cursor:col-resize;user-select:none}
#resizeHandle{position:absolute;right:0;top:0;bottom:0;width:8px;cursor:col-resize;background:transparent}
#resizeHandle:hover{background:#0052cc}
.ass-drop{position:fixed;z-index:50;background:#fff;border:1px solid #dfe1e6;border-radius:10px;box-shadow:0 8px 24px rgba(0,0,0,.18);min-width:230px;overflow:hidden}
.ass-drop button{display:flex;gap:8px;align-items:center;width:100%;text-align:left;border:0;border-bottom:1px solid #f0f0f0;background:#fff;padding:9px 12px;cursor:pointer}
.ass-drop button:hover{background:#e9f2ff}
.sub-row{color:#5e6c84}.sub-row>div:first-child{padding-left:60px}
</style>""")
# --- header Work kasih handle resize ---
t = t.replace("Work &nbsp;<span class=\"muted\">Sprints</span>", "Work &nbsp;<span class=\"muted\">Sprints ⠿ drag untuk resize</span><span id=\"resizeHandle\" title=\"Tarik untuk resize kolom Work\"></span>")
t = t.replace('<div class="grid head"><div>', '<div class="grid head"><div class="th-work">')
# --- 2. + di child (Task/Feature/Bugs) untuk tambah Subtask ---
# di render child, setelah assignee span, sisipkan tombol + subtask
old_child_ass = """<span class="assName" onclick="openAssigneeChild(this,'${e.id}','${c.id}')">${esc(c.assignee)}</span></div>"""
new_child_ass = """<span class="assName" onclick="openAssigneeDropdown(this,'${e.id}','${c.id}')">${esc(c.assignee)}</span> <button class="ic" onclick="addSubtaskPrompt('${e.id}','${c.id}')" title="Tambah Subtask">+</button></div>"""
if old_child_ass in t:
    t = t.replace(old_child_ass, new_child_ass)
    print("child + nempel")
else:
    print("WARN child ass pattern tidak ketemu, coba cek manual")
# --- 1. Epic assignee juga pakai dropdown mengambang ---
t = t.replace("onclick=\"editAssigneeEpic(this,'${e.id}')\"", "onclick=\"openAssigneeDropdown(this,'${e.id}','')\"")
t = t.replace("onclick=\"openAssigneePicker(this,'${e.id}','')\"", "onclick=\"openAssigneeDropdown(this,'${e.id}','')\"")
# --- ganti fungsi openAssigneePicker lama dgn dropdown mengambang + link Tim ---
t = re.sub(r"function openAssigneePicker.*?function addChildPrompt", """function closeAssDrop(){document.querySelectorAll('.ass-drop').forEach(x=>x.remove());}
function openAssigneeDropdown(el,eid,cid){
  closeAssDrop();
  const r=el.getBoundingClientRect();
  const d=document.createElement('div');d.className='ass-drop';
  d.style.left=r.left+'px';d.style.top=(r.bottom+4)+'px';
  d.innerHTML=`<div style="padding:8px 12px;font-weight:700;border-bottom:1px solid #eee">Pilih Assignee <span style="float:right;cursor:pointer" onclick="closeAssDrop()">✕</span></div>`+teamList().map(a=>`<button onclick="setAssigneeFromDrop('${eid}','${cid}','${esc(a)}')"><span class="ava" style="background:${col(a)}">${ini(a)}</span>${esc(a)}</button>`).join('')+`<button onclick="location.href='tim.html'" style="color:#0052cc;font-weight:700">Lihat Menu Tim ↗</button><button onclick="const n=prompt('Tambah nama Tim baru');if(n){let k='tim_members';let m=[];try{m=JSON.parse(localStorage.getItem(k)||'[]')}catch(e){}m.push(n);localStorage.setItem(k,JSON.stringify(m));setAssigneeFromDrop('${eid}','${cid}',n)}" style="color:#0052cc">+ Tambah Nama Tim...</button>`;
  document.body.appendChild(d);
  setTimeout(()=>{document.addEventListener('click',function h(ev){if(!d.contains(ev.target)&&ev.target!==el){closeAssDrop();document.removeEventListener('click',h);}},true)},50);
}
function setAssigneeFromDrop(eid,cid,name){
  const g=getItem(eid,cid);if(!g||!g.it)return;g.it.assignee=name;g.it.pic=name;closeAssDrop();save();
  // kalau yg diubah subtask, getItem harus bisa cari subtask juga
}
function addChildPrompt""", t, flags=re.S)
# --- 2b. fungsi tambah Subtask + render subtask di bawah child ---
# pastikan tiap child punya children
t = t.replace("data.forEach(e=>{if(e.status==='Interview')", "data.forEach(e=>{e.children.forEach(c=>{if(!c.children)c.children=[];});if(e.status==='Interview')")
# tambah fungsi addSubtaskPrompt sebelum setStatus
t = t.replace("function setStatus(", """function addSubtaskPrompt(eid,cid){
  const g=getItem(eid,cid);if(!g||!g.it)return;const parent=g.it;
  const n=prompt('Subtask untuk: '+parent.name+' - Nama Subtask');if(!n)return;
  if(!parent.children)parent.children=[];
  parent.children.push({id:'S'+Date.now(),key:newKey('SCRUM'),name:n,type:'Subtask',status:'To Do',assignee:parent.assignee,date:new Date().toISOString().slice(0,10),startDate:new Date().toISOString().slice(0,10),dueDate:new Date().toISOString().slice(0,10),storyPoint:0,labels:'',sprint:parent.sprint||'',pic:parent.assignee,description:descTpl(n),children:[]});
  save();openDetail(eid,cid);
}
function setStatus(""")
# --- 3b. JS resize kolom Work ---
t = t.replace("render();\n</script>", """render();
(function(){
  const h=document.getElementById('resizeHandle');if(!h)return;
  let sx=0,sw=0,drag=false;
  h.addEventListener('mousedown',e=>{drag=true;sx=e.clientX;sw=parseInt(getComputedStyle(document.documentElement).getPropertyValue('--work-w'))||420;e.preventDefault();});
  document.addEventListener('mousemove',e=>{if(!drag)return;let w=Math.max(260,Math.min(800,sw+(e.clientX-sx)));document.documentElement.style.setProperty('--work-w',w+'px');});
  document.addEventListener('mouseup',()=>{drag=false;});
})();
</script>""")
p.write_text(t, encoding="utf-8")
print("OK fix_proyek7 selesai, len:", len(t))
