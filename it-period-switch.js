// Daily / Weekly / Monthly - versi rapi, kanban di-hide saat period view aktif
(function(){
  function el(tag, txt, style){ var e=document.createElement(tag); if(txt!=null) e.textContent=txt; if(style) e.setAttribute('style', style); return e; }
  function setKanbanVisible(v){
    var dash=document.getElementById('dash'); if(!dash) return;
    Array.prototype.forEach.call(dash.children, function(c){
      if(c.id!=='period-view') c.style.display = v ? '' : 'none';
    });
  }
  function render(data, label){
    var old=document.getElementById('period-view'); if(old) old.remove();
    var box=el('div', null, 'background:#1e293b;border-radius:14px;padding:16px;margin-top:12px;width:100%;box-sizing:border-box');
    box.id='period-view';
    box.appendChild(el('h3', '📅 '+label+' — '+(data._periode||label), 'margin:0 0 4px;font-size:18px'));
    box.appendChild(el('p', 'Total task terfilter: '+(data._total_filtered!=null?data._total_filtered:'-')+' dari '+(data._total_daily!=null?data._total_daily:'-')+' daily • Generated: '+(data._generated_at||'-'), 'font-size:12px;color:#94a3b8;margin:0 0 14px'));
    var grid=el('div', null, 'display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:12px;align-items:start');
    Object.keys(data).filter(function(k){return k.charAt(0)!=='_'}).forEach(function(agent){
      var v=data[agent]||{};
      var card=el('div', null, 'background:#0f172a;border-radius:10px;padding:14px;overflow:hidden');
      card.appendChild(el('b', v.ringkasan||agent, 'font-size:14px;display:block;margin-bottom:8px;word-break:break-word'));
      if(v.menunggu && v.menunggu.length){
        v.menunggu.forEach(function(t){
          var p=el('p', '• '+t, 'font-size:12.5px;color:#fbbf24;margin:4px 0;line-height:1.5;word-break:break-word');
          card.appendChild(p);
        });
      } else {
        card.appendChild(el('p', 'Menunggu: — (semua selesai)', 'font-size:12.5px;color:#10b981;margin:4px 0'));
      }
      if(v.selesai && v.selesai.length) card.appendChild(el('p', '✅ Selesai: '+v.selesai.length, 'font-size:12px;color:#94a3b8;margin-top:8px'));
      grid.appendChild(card);
    });
    box.appendChild(grid);
    var dash=document.getElementById('dash'); if(dash) dash.prepend(box);
    setKanbanVisible(false);
    box.scrollIntoView({behavior:'smooth'});
  }
  function loadPeriod(mode){
    document.querySelectorAll('[data-period-btn]').forEach(function(b){ b.style.background = b.dataset.periodBtn===mode ? '#38bdf8' : '#334155'; b.style.color = b.dataset.periodBtn===mode ? '#0f172a' : '#fff'; });
    if(mode==='daily'){ var old=document.getElementById('period-view'); if(old) old.remove(); setKanbanVisible(true); return; }
    var path = mode==='weekly' ? 'weekly/laporan-weekly.json' : 'monthly/laporan-monthly.json';
    fetch(path+'?_='+Date.now(), {cache:'no-store'}).then(function(r){ return r.json(); }).then(function(j){ render(j, mode.toUpperCase()); }).catch(function(){ alert('Gagal load '+path+' — jalankan dulu aggregate_weekly_monthly.py'); });
  }
  function init(){
    var top=document.querySelector('.top'); if(!top || document.querySelector('[data-period-btn]')) return;
    var wrap=el('div', null, 'display:flex;gap:8px;margin-top:10px;flex-wrap:wrap');
    [['daily','📅 Daily'],['weekly','📅 Weekly (7 hari)'],['monthly','📅 Monthly (30 hari)']].forEach(function(pair){
      var b=el('button', pair[1], 'padding:9px 14px;border:0;border-radius:8px;background:#334155;color:#fff;font-weight:700;cursor:pointer');
      b.setAttribute('data-period-btn', pair[0]);
      b.onclick=function(){ loadPeriod(pair[0]); };
      wrap.appendChild(b);
    });
    top.appendChild(wrap);
    var d=wrap.querySelector('[data-period-btn="daily"]'); if(d){ d.style.background='#38bdf8'; d.style.color='#0f172a'; }
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
