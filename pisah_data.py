# -*- coding: utf-8 -*-
import pathlib, json, re
# 1. data dipindah ke file sendiri
data = json.load(open("proyek-backup.json"))
pathlib.Path("proyek-data.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print("proyek-data.json dibuat:", len(data), "epic")
# 2. proyek.html: ganti INITIAL_DATA jadi load dari proyek-data.json, fallback ke localStorage
t = pathlib.Path("proyek.html").read_text(encoding="utf-8")
# hapus INITIAL_DATA yang nempel di script, ganti jadi fetch
t = re.sub(r"const INITIAL_DATA = .*?;\n", "let INITIAL_DATA=[];\n", t, flags=re.S)
t = t.replace(
  "if(!Array.isArray(data)||!data.length){data=JSON.parse(JSON.stringify(INITIAL_DATA));localStorage.setItem(KEY,JSON.stringify(data));}",
  "async function loadData(){try{let r=await fetch('proyek-data.json');let j=await r.json();if(Array.isArray(j)&&j.length){INITIAL_DATA=j;if(!Array.isArray(data)||!data.length){data=JSON.parse(JSON.stringify(j));localStorage.setItem(KEY,JSON.stringify(data));}render();}}catch(e){console.log('load proyek-data.json gagal, pakai localStorage',e);}} loadData();"
)
pathlib.Path("proyek.html").write_text(t, encoding="utf-8")
print("OK proyek.html sekarang load dari proyek-data.json")
