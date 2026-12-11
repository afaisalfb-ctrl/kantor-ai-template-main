(() => {
  if (document.getElementById('f-bar')) return;
  const bar = document.createElement('div');
  bar.id = 'f-bar';
  bar.style.cssText = 'position:fixed;top:0;left:0;right:0;z-index:99999;display:flex;gap:8px;align-items:center;flex-wrap:wrap;background:#0f172a;color:#fff;padding:10px 12px;box-shadow:0 2px 12px rgba(0,0,0,.4);font-family:system-ui,sans-serif';
  bar.innerHTML = '<b>Filter Live</b>'
    + '<input id="f-search" placeholder="Cari judul / key tiket..." style="flex:1;min-width:180px;padding:8px;border-radius:8px;border:0">'
    + '<select id="f-status" style="padding:8px;border-radius:8px;border:0"><option value="">Semua Status</option><option value="todo">To Do</option><option value="running">In Progress</option><option value="done">Done</option></select>'
    + '<select id="f-people" style="padding:8px;border-radius:8px;border:0"><option value="">Semua Orang</option></select>'
    + '<span id="f-last" style="font-size:12px;opacity:.8">Terakhir update: -</span>'
    + '<button id="f-pause" style="padding:8px 12px;border-radius:8px;border:0;background:#f59e0b;cursor:pointer">Pause ⏸</button>'
    + '<span id="f-count" style="font-size:12px"></span>';
  document.body.appendChild(bar);
  document.body.style.paddingTop = '54px';

  const $ = id => document.getElementById(id);
  let paused = false;
  let lastUpdate = new Date();

  function getTasks(){
    return [...document.querySelectorAll('.task')];
  }
  function apply(){
    const q = $('f-search').value.toLowerCase().trim();
    const st = $('f-status').value;
    const pe = $('f-people').value;
    let show = 0;
    getTasks().forEach(el => {
      const txt = (el.textContent || '').toLowerCase();
      const okQ = !q || txt.includes(q);
      const okS = !st || txt.includes(st) || (st==='running' && (txt.includes('in progress') || txt.includes('in_progress')));
      const okP = !pe || txt.includes(pe.toLowerCase());
      const vis = okQ && okS && okP;
      el.style.display = vis ? '' : 'none';
      if(vis) show++;
    });
    $('f-count').textContent = show + ' tiket tampil';
  }
  function rebuildPeople(){
    const names = new Set();
    getTasks().forEach(el => {
      const m = (el.textContent || '').match(/(Ina|Jojo|Ian|Budi|Faisal|jira-hunter|data-analyst|visual-designer|messenger)/i);
      if(m) names.add(m[1]);
    });
    const cur = $('f-people').value;
    $('f-people').innerHTML = '<option value="">Semua Orang</option>' + [...names].map(n => `<option>${n}</option>`).join('');
    $('f-people').value = cur;
  }
  ['f-search','f-status','f-people'].forEach(id => $(id).addEventListener('input', apply));
  $('f-pause').onclick = () => {
    paused = !paused;
    $('f-pause').textContent = paused ? 'Resume ▶' : 'Pause ⏸';
    $('f-pause').style.background = paused ? '#22c55e' : '#f59e0b';
    $('f-last').textContent = paused ? 'Di-pause (data tetap jalan)' : 'Terakhir update: ' + lastUpdate.toLocaleTimeString('id-ID');
  };
  setInterval(() => {
    const now = new Date();
    if(now - lastUpdate > 1000){ lastUpdate = now; if(!paused) $('f-last').textContent = 'Terakhir update: ' + now.toLocaleTimeString('id-ID'); }
    rebuildPeople(); apply();
  }, 1000);
  apply();
})();
