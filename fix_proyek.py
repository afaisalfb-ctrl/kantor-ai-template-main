import pathlib
p = pathlib.Path("proyek.html")
t = p.read_text()

# 1. CSS sidebar + layout — sisipkan sebelum </style>
css = """.side{width:260px;background:#fff;border-right:1px solid #eef0f5;min-height:100vh;padding:14px;position:fixed;left:0;top:0;bottom:0;overflow:auto;z-index:20}.side .logo{font-weight:800;font-size:20px;color:#0052cc;margin-bottom:12px}.side .logo span{font-size:12px;color:#8993a4}.side a{display:flex;gap:10px;padding:9px 10px;border-radius:8px;color:#42526e;text-decoration:none;font-size:14px}.side a.active{background:#eaf0ff;color:#0052cc;font-weight:600}.main{margin-left:260px;flex:1;min-width:0}@media(max-width:900px){.side{display:none}.main{margin-left:0}}"""
assert "</style>" in t
t = t.replace("</style>", css + "</style>", 1)

# 2. Ganti <header> atas jadi sidebar + buka <div class=main>
old_header = '<header><a href="dashboard-jira-baru.html">Beranda</a><a href="board.html">Board</a><b>Proyek</b><span class="muted">Sprints - Timeline</span></header>'
new_header = '<div class="side"><div class="logo">◆ Ina Jira <span>5173</span></div><a href="dashboard-jira-baru.html">🏠 Beranda</a><a href="board.html">📋 Board Saya</a><a class="active" href="proyek.html">📁 Proyek</a><a href="scrum.html">📊 Scrum</a><a href="laporan.html">📄 Laporan</a><a href="analitik.html">📈 Analitik</a><a href="kalender.html">📅 Kalender</a><a href="tim.html">👥 Tim</a></div><div class="main"><header><b>Proyek - Timeline</b><span class="muted">Sprints - Timeline</span></header>'
assert old_header in t, "header proyek tidak ketemu"
t = t.replace(old_header, new_header, 1)

# 3. Tutup </div> main SETELAH </script> — bukan di dalam script!
assert "</script></body></html>" in t or "</script>" in t
if "</script></body></html>" in t:
    t = t.replace("</script></body></html>", "</script></div></body></html>", 1)
else:
    t = t.replace("</script>", "</script></div>", 1)

p.write_text(t)
print("OK - proyek.html ter-patch sidebar")
