# -*- coding: utf-8 -*-
import pathlib, re
p = pathlib.Path("proyek.html")
t = p.read_text(encoding="utf-8")
# 1. CSS icon tipe
if ".type-ic" not in t:
    t = t.replace("</style>", """.type-ic{display:inline-flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:5px;color:#fff;font-size:12px;font-weight:700;flex-shrink:0;vertical-align:middle}
.type-ic.bug{background:#de350b}.type-ic.feat{background:#6554c0}.type-ic.task{background:#0052cc}.type-ic.story{background:#00875a}.type-ic.sub{background:#6b778c}.type-ic.epic{background:#403294}
</style>""")
    print("css icon nempel")
# 2. ganti fungsi icon() lama (emoji) jadi kotak berwarna
t = re.sub(r"function icon\(t\)\{return[^}]*\}", "function icon(t){if(t==='Bugs')return '<span class=\"type-ic bug\" title=\"Bugs\">\\u25cf</span>';if(t==='Feature')return '<span class=\"type-ic feat\" title=\"Feature\">\\u25c6</span>';if(t==='Story')return '<span class=\"type-ic story\" title=\"Story\">\\u25a3</span>';if(t==='Subtask')return '<span class=\"type-ic sub\" title=\"Subtask\">\\u21b3</span>';if(t==='Epic')return '<span class=\"type-ic epic\" title=\"Epic\">\\u26a1</span>';return '<span class=\"type-ic task\" title=\"Task\">\\u2713</span>';}", t)
print("icon() baru:", "type-ic" in t)
p.write_text(t, encoding="utf-8")
print("OK fix11")
