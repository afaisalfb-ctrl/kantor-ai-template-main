import pathlib
p = pathlib.Path("proyek.html")
t = p.read_text(encoding="utf-8")
# 1. Icon beda per tipe - ganti fungsi icon lama
old = "function icon(t){return t==='Bugs'?'🐞':t==='Feature'?'✨':t==='Story'?'📖':'☑'}"
new = "function icon(t){if(t==='Bugs')return '🐞';if(t==='Feature')return '✨';if(t==='Story')return '📖';if(t==='Subtask')return '↳';if(t==='Epic')return '⚡';return '☑'}"
assert old in t, "fungsi icon lama tidak ketemu - jalanin fix_proyek2.py dulu"
t = t.replace(old, new)
# 2. Epic pakai icon Epic + warna latar beda, child pakai icon tipenya + label tipe
t = t.replace('<span title="Epic">⚡</span>', '<span title="Epic">⚡</span>')
# 3. Tambah legend di bawah tombol Add Epic biar user tahu artinya
old2 = '<p style="padding:0 20px"><button class="pri" onclick="addEpic()">+ Add Epic</button>'
new2 = '<p style="padding:0 20px"><button class="pri" onclick="addEpic()">+ Add Epic</button> <span class="muted">Legend: ⚡ Epic | ☑ Task | 📖 Story | ✨ Feature | 🐞 Bugs | ↳ Subtask</span></p><p style="padding:0 20px">'
if old2 in t:
    t = t.replace(old2, new2)
# 4. Di baris child, tampilkan juga label tipe di depan nama biar makin jelas
t = t.replace("${icon(c.type)} <span", "${icon(c.type)} [${esc(c.type)}] <span")
p.write_text(t, encoding="utf-8")
print("OK icons dibedain: Epic ⚡, Task ☑, Story 📖, Feature ✨, Bugs 🐞, Subtask ↳")

