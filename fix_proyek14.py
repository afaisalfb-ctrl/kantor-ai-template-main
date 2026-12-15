# -*- coding: utf-8 -*-
import pathlib, json
p = pathlib.Path("proyek.html")
t = p.read_text(encoding="utf-8")
data = json.load(open("proyek-backup.json"))
print("backup epic:", len(data), "child:", sum(len(e["children"]) for e in data))
start = t.find("function seed(){")
end = t.find("\nlet data=", start)
print("seed start:", start, "seed end:", end)
if start != -1 and end != -1:
    new_seed = "function seed(){return " + json.dumps(data, ensure_ascii=False) + ";}"
    t = t[:start] + new_seed + t[end:]
    p.write_text(t, encoding="utf-8")
    print("OK fix14 seed diperbaiki")
else:
    print("WARN seed tidak ketemu")
