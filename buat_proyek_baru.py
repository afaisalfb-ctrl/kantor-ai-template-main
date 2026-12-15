# -*- coding: utf-8 -*-
import json, pathlib
data = json.load(open("proyek-backup.json"))
print("backup:", len(data), "epic,", sum(len(e["children"]) for e in data), "child")
rows = []
for e in data:
    rows.append(f"<h3>{e['name']} - {e['assignee']} - {e['status']}</h3>")
    for c in e["children"]:
        rows.append(f"<div>{c['key']} | {c['name']} | {c['type']} | {c['status']} | {c['assignee']} | {c['date']}</div>")
html = "<!DOCTYPE html><html><head><meta charset='utf-8'><title>Proyek Baru - Cek Data</title></head><body><h1>Proyek - Data dari laporan-jira.json</h1><p>Kalau halaman ini muncul isinya, berarti datanya selamat.</p>" + "".join(rows) + "</body></html>"
pathlib.Path("proyek-baru.html").write_text(html, encoding="utf-8")
print("OK proyek-baru.html dibuat")
