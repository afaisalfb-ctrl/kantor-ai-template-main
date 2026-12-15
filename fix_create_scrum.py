# -*- coding: utf-8 -*-
import pathlib, re
p = pathlib.Path("scrum.html")
t = p.read_text(encoding="utf-8")
# ganti openCreate modal -> prompt (pasti muncul)
old = re.search(r"function openCreate.*?^function closeCreate", t, flags=re.S|re.M)
if old:
    new_fn = """function openCreate(type,parentId){createParentId=parentId||'';let t2=parentId?'Subtask':(type||'Task');let nm=prompt('Create '+t2+' - Nama / Judul:');if(!nm)return;let sp=prompt('Story Point untuk "'+nm+'" (angka):','3');let ass=prompt('Assignee (ketik nama):',TEAM[0]);if(!ass)ass=TEAM[0];let epicId='';if(!parentId&&t2!=='Epic'){epicId=prompt('Masuk Epic mana? Ketik angka: 0=Buat Epic baru, atau nama Epic (misal: Switching Rintis)','0');}let nid='N'+Date.now();let key='SCRUM-'+Math.floor(100+Math.random()*900);let obj={id:nid,key,name:nm,type:t2,status:'To Do',assignee:ass,date:new Date().toISOString().slice(0,10),startDate:new Date().toISOString().slice(0,10),dueDate:new Date().toISOString().slice(0,10),storyPoint:parseInt(sp||'0',10)||0,labels:'',sprint:'',pic:ass,description:'',children:[]};if(t2==='Epic'){data.unshift(obj);saveAll();render();return;}if(createParentId){let f=flat().find(x=>x.it.id===createParentId);if(f){if(!f.it.children)f.it.children=[];f.it.children.push(obj);saveAll();render();return;}}if(epicId&&epicId!=='0'){let e=data.find(x=>x.name.toLowerCase().includes(epicId.toLowerCase()));if(e){e.children.push(obj);saveAll();render();return;}}data.unshift({id:'E'+Date.now(),name:'Epic untuk '+nm,key:'SCRUM-'+Math.floor(100+Math.random()*900),status:'To Do',assignee:ass,date:new Date().toISOString().slice(0,10),startDate:new Date().toISOString().slice(0,10),dueDate:new Date().toISOString().slice(0,10),storyPoint:0,labels:'',sprint:'',pic:ass,description:'',children:[obj]});saveAll();render();}
"""
    t = t[:old.start()] + new_fn + t[old.end():]
    print("openCreate diganti ke prompt")
else:
    print("openCreate tidak ketemu - scrum.html masih versi lama, jalankan buat_scrum2.py dulu")
# pastikan tombol create manggil openCreate
p.write_text(t, encoding="utf-8")
print("OK fix_create_scrum selesai")
