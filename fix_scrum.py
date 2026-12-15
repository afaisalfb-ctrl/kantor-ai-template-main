import pathlib
p = pathlib.Path("scrum.html")
t = p.read_text()

# --- 3. SIDEBAR KIRI + LAYOUT ---
t = t.replace(
  "@media(max-width:900px){.wrap{grid-template-columns:1fr}}",
  ".side{width:260px;background:#fff;border-right:1px solid #eef0f5;min-height:100vh;padding:14px;position:fixed;left:0;top:0;bottom:0;overflow:auto}.side .logo{font-weight:800;font-size:20px;color:#0052cc;margin-bottom:12px}.side .logo span{font-size:12px;color:#8993a4}.side a{display:flex;gap:10px;padding:9px 10px;border-radius:8px;color:#42526e;text-decoration:none;font-size:14px}.side a.active{background:#eaf0ff;color:#0052cc;font-weight:600}.main{margin-left:260px;flex:1;min-width:0}.modal{position:fixed;inset:0;background:rgba(0,0,0,.4);display:none;align-items:center;justify-content:center;z-index:99}.modal.open{display:flex}.modal .box{background:#fff;border-radius:14px;padding:20px;width:420px;max-width:92vw}.modal .box label{display:block;font-size:13px;font-weight:600;margin:12px 0 4px}.modal .box input{width:100%}@media(max-width:900px){.wrap{grid-template-columns:1fr}.side{display:none}.main{margin-left:0}}"
)

# ganti <header> atas jadi sidebar + buka <div class=main>
t = t.replace(
  '<header><a href="dashboard-jira-baru.html">Beranda</a><a href="board.html">Board</a><a href="proyek.html">Proyek</a><b>Scrum</b><a href="tim.html">Tim</a><a href="laporan.html">Laporan</a><span style="margin-left:auto" id="ver">v6</span></header>',
  '<div class="side"><div class="logo">◆ Ina Jira <span>5173</span></div><a href="dashboard-jira-baru.html">🏠 Beranda</a><a href="board.html">📋 Board Saya</a><a href="proyek.html">📁 Proyek</a><a class="active" href="scrum.html">📊 Scrum</a><a href="tim.html">👥 Tim</a><a href="laporan.html">📄 Laporan</a></div><div class="main"><header><b>Scrum - Sprint Planning</b><span style="margin-left:auto" id="ver">v7</span></header>'
)

# tutup </div> main sebelum </script>
t = t.replace("</script></body></html>", "</div></script></body></html>")

# tambah modal Start Sprint sebelum <script>
modal = '''<div class="modal" id="sprintModal"><div class="box"><h3 style="margin:0">▶ Start Sprint</h3><label>Nama Sprint</label><input id="spName" value="SCRUM Sprint 8"><label>Start Date</label><input type="date" id="spStart"><label>End Date</label><input type="date" id="spEnd"><label>Goal Sprint (opsional)</label><input id="spGoal" placeholder="Contoh: Selesaikan modul login"><div style="display:flex;gap:8px;margin-top:16px"><button class="green" onclick="saveSprint()">▶ Mulai Sprint</button><button onclick="closeSprintModal()">Batal</button></div><p class="muted" style="margin:10px 0 0">End Date otomatis = Start + 14 hari, bisa diubah manual.</p></div></div><script>'''
t = t.replace("<script>", modal, 1)

# --- 2. DONE HILANG DARI BACKLOG ---
t = t.replace(
  "all.forEach(x=>{if(scrumIds.has(x.it.id)){sc+=cardHtml(x);scItems.push(x.it);}else{bl+=cardHtml(x);}});",
  "all.forEach(x=>{let isDone=String(x.it.status||'').toLowerCase()==='done';if(scrumIds.has(x.it.id)){sc+=cardHtml(x);scItems.push(x.it);}else if(!isDone){bl+=cardHtml(x);}});"
)

# --- 1. START SPRINT PAKAI DATE PICKER ---
old_start = "function startSprint(){let n=prompt('Nama Sprint:','SCRUM Sprint 8');if(!n)return;let s=prompt('Start Date (YYYY-MM-DD):',new Date().toISOString().slice(0,10));if(!s)return;let e=prompt('End Date (YYYY-MM-DD):','');if(!e)return;let g=prompt('Goal Sprint (opsional):','');let items=flat().filter(x=>scrumIds.has(x.it.id));let sp=items.reduce((a,x)=>a+spOf(x.it),0);active={name:n,start:s,end:e,goal:g,count:items.length,sp};localStorage.setItem('scrum_active_v1',JSON.stringify(active));render();alert('Sprint \"'+n+'\" disimpan: '+s+' s/d '+e+' - '+items.length+' item - '+sp+' SP');}"
new_start = """function startSprint(){let today=new Date().toISOString().slice(0,10);let d=new Date();d.setDate(d.getDate()+14);document.getElementById('spStart').value=today;document.getElementById('spEnd').value=d.toISOString().slice(0,10);document.getElementById('sprintModal').classList.add('open');}
function closeSprintModal(){document.getElementById('sprintModal').classList.remove('open');}
function saveSprint(){let n=document.getElementById('spName').value.trim();let s=document.getElementById('spStart').value;let e=document.getElementById('spEnd').value;let g=document.getElementById('spGoal').value.trim();if(!n)return alert('Nama Sprint wajib diisi');if(!s)return alert('Start Date wajib dipilih');if(!e)return alert('End Date wajib dipilih');if(e<s)return alert('End Date tidak boleh sebelum Start Date');let items=flat().filter(x=>scrumIds.has(x.it.id));let sp=items.reduce((a,x)=>a+spOf(x.it),0);active={name:n,start:s,end:e,goal:g,count:items.length,sp};localStorage.setItem('scrum_active_v1',JSON.stringify(active));closeSprintModal();render();alert('Sprint \"'+n+'\" dimulai: '+s+' s/d '+e+' - '+items.length+' item - '+sp+' SP');}
document.getElementById('spStart').addEventListener('change',function(){if(!this.value)return;let d=new Date(this.value+'T00:00:00');d.setDate(d.getDate()+14);document.getElementById('spEnd').value=d.toISOString().slice(0,10);});"""
assert old_start in t, "startSprint tidak ketemu"
t = t.replace(old_start, new_start)

p.write_text(t)
print("OK - scrum.html ter-patch")
