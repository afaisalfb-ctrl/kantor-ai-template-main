# -*- coding: utf-8 -*-
import pathlib
p = pathlib.Path("proyek.html")
t = p.read_text(encoding="utf-8")
# 1. state untuk minimize subtask per Task/Feature/Bugs
if "collapsedSub" not in t:
    t = t.replace("let collapsed={};", "let collapsed={};\nlet collapsedSub={};\nfunction toggleSub(id){collapsedSub[id]=!collapsedSub[id];render();}")
# 2. di baris Task/Feature/Bugs, tambah icon v/> di depan icon-nya kalau punya subtask
old = """<div class="grid row child-row"><div>${icon(c.type)}"""
new = """<div class="grid row child-row"><div>${(c.children||[]).length?`<span class="ic" onclick="toggleSub('${c.id}')" title="Minimize / tampilkan Subtask">${collapsedSub[c.id]?'&gt;':'v'}</span>`:''} ${icon(c.type)}"""
if old in t:
    t = t.replace(old, new)
    print("toggle subtask nempel di baris child")
else:
    print("WARN pola child-row tidak ketemu")
# 3. subtask cuma di-render kalau TIDAK di-minimize
old2 = "(c.children||[]).forEach(s=>{"
new2 = "(!collapsedSub[c.id] ? (c.children||[]) : []).forEach(s=>{"
if old2 in t:
    # hanya yang di dalam render (yang pertama) - replace 1x saja biar yang di detail drawer gak kena
    t = t.replace(old2, new2, 1)
    print("subtask bisa di-minimize")
else:
    print("WARN pola subtask forEach tidak ketemu")
# 4. biar keliatan ada subtask-nya, tambahin hitungan di nama child: (2 subtask)
old3 = """<span class="nm ${cDone?'done':''}" onclick="openDetail('${e.id}','${c.id}','')">${esc(c.name)}</span>"""
new3 = """<span class="nm ${cDone?'done':''}" onclick="openDetail('${e.id}','${c.id}','')">${esc(c.name)}</span> ${(c.children||[]).length?`<span class="muted">(${(c.children||[]).length} subtask)</span>`:''}"""
if old3 in t:
    t = t.replace(old3, new3)
    print("hitungan subtask nempel")
p.write_text(t, encoding="utf-8")
print("OK fix10")
