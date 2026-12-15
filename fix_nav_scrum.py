# -*- coding: utf-8 -*-
import pathlib
p = pathlib.Path("scrum.html")
t = p.read_text(encoding="utf-8")
old = '<header><b>Scrum v5</b><span id="ver">JS belum jalan</span><button onclick="alert(\'TOMBOL JALAN\')">Test Tombol</button></header>'
new = '<header><a href="dashboard-jira-baru.html">Beranda</a><a href="board.html">Board</a><a href="proyek.html">Proyek</a><b>Scrum</b><a href="tim.html">Tim</a><a href="laporan.html">Laporan</a><span id="ver" style="margin-left:auto">JS belum jalan</span><button onclick="alert(\'TOMBOL JALAN\')">Test Tombol</button></header><style>header a{color:#0052cc;text-decoration:none;font-weight:600}header b{color:#172b4d}</style>'
if old in t:
    t = t.replace(old, new)
    print("nav ditambah")
else:
    print("header lama tidak ketemu, cek file")
    # fallback: sisipkan nav di atas body
    t = t.replace("<body>", '<body><header><a href="dashboard-jira-baru.html">Beranda</a> | <a href="board.html">Board</a> | <a href="proyek.html">Proyek</a> | <b>Scrum</b> | <a href="tim.html">Tim</a></header>')
    print("nav fallback ditambah")
p.write_text(t, encoding="utf-8")
print("OK fix_nav selesai")
