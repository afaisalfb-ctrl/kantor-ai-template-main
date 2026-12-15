// LOCKED-SOURCE-JIRA: Kartu Dashboard/Board WAJIB dari laporan-jira.json (100 Jira). 9130 HANYA untuk panel Team AI
(() => {
  const cards = [...document.querySelectorAll('#dash .card .big')];
  const bars = [...document.querySelectorAll('#dash .bar > div')];
  const columns = [...document.querySelectorAll('#board .col')];
  const box = document.querySelector('#dash .chartbox');
  let busy = false;
  async function refresh() { return; // DISABLED-9130: kartu Jira hanya dari laporan-jira.json (100), 9130 cuma buat Team AI
    if (busy) return;
    busy = true;
    try {
      let response;
      try { response = await fetch('http://127.0.0.1:9130/api/team-status', {cache: 'no-store'}); if (!response.ok) throw new Error('no team-status'); const lj = await response.json(); const ai = new Set(['Ina','Jojo','Ian','Budi','Faisal','default','jira-hunter','data-analyst','visual-designer','messenger']); const raw = [...(lj.teams||[]).flatMap(t=>[...(t.tasks||[]), ...(t.recent_done||[])]), ...(lj.other_tasks||[])]; const seen = new Set(); const tasks = raw.filter(x=>ai.has(x.assignee) && !seen.has(x.id) && seen.add(x.id)).map(x=>({id:x.id, title:x.title, status:(x.status==='done'?'done':x.status==='running'||x.status==='in_progress'?'running':'todo'), assignee:x.assignee})); if(!tasks.length) throw new Error('empty'); const data={board:'new-team', tasks}; throw {__useData:data}; } catch(e){ if(e.__useData){ const data=e.__useData; const groups=[[],[],[]]; for(const task of data.tasks){ const index=task.status==='done'?2:['running','review'].includes(task.status)?1:0; groups[index].push(task);} const counts=groups.map(g=>g.length); const max=Math.max(1,...counts); groups.forEach((group,i)=>{ cards[i].textContent=bars[i].textContent=counts[i]; bars[i].style.height=`${Math.max(24,Math.round(150*counts[i]/max))}px`; const rows=group.map(task=>{ const row=document.createElement('div'); row.className='task'; row.dataset.taskId=task.id; const title=document.createElement('b'); title.textContent=task.title; row.append(title, ` ${task.id} · ${task.status} · ${task.assignee||'Belum ditugaskan'}`); return row;}); columns[i].replaceChildren(columns[i].querySelector('h3'), ...rows);}); box.querySelector('[role="status"]').textContent=''; busy=false; return; } }
      throw new Error('Wajib pakai laporan-jira.json, fallback 9131 dimatikan');
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      const data = await response.json();
      if (data.board !== 'new-team' || !Array.isArray(data.tasks)) throw new Error('Data Kanban tidak valid');
      const groups = [[], [], []];
      for (const task of data.tasks) {
        const index = task.status === 'done' ? 2 : ['running', 'review'].includes(task.status) ? 1 : 0;
        groups[index].push(task);
      }
      const counts = groups.map(group => group.length);
      const max = Math.max(1, ...counts);
      groups.forEach((group, i) => {
        cards[i].textContent = bars[i].textContent = counts[i];
        bars[i].style.height = `${Math.max(24, Math.round(150 * counts[i] / max))}px`;
        const rows = group.map(task => {
          const row = document.createElement('div');
          row.className = 'task';
          row.dataset.taskId = task.id;
          const title = document.createElement('b');
          title.textContent = task.title;
          row.append(title, `${task.id} · ${task.status} · ${task.assignee || 'Belum ditugaskan'}`);
          return row;
        });
        columns[i].replaceChildren(columns[i].querySelector('h3'), ...rows);
      });
      box.querySelector('[role="status"]').textContent = '';
    } catch (error) {
      box.querySelector('[role="status"]').textContent = 'Data Kanban tidak dapat dimuat. Coba refresh.';
    } finally {
      busy = false;
    }
  }
  refresh();
  setInterval(refresh, 15000);
})();


(() => {
  const tbody = document.querySelector('#tbody');
  const count = document.querySelector('#count');
  const members = [...document.querySelectorAll('#team .member[data-profile]')];
  const names = Object.fromEntries(members.map(card => [card.dataset.profile, card.querySelector('h3').textContent.trim().replace(/^\S+\s+/, '')]));
  const labels = {
    created: ['Task dibuat', 'Dibuat'], spawned: ['Agent mulai mengerjakan', 'Mulai'],
    completed: ['Task selesai', '✅ Selesai'], blocked: ['Task tertahan', 'Terblokir'],
    unblocked: ['Blokir dibuka', 'Dibuka'], gave_up: ['Percobaan dihentikan', 'Berhenti'],
    crashed: ['Eksekusi gagal', 'Gagal']
  };
  const day = new Intl.DateTimeFormat('id-ID', {year:'numeric', month:'short', day:'numeric', timeZone:'Asia/Jakarta'});
  const clock = new Intl.DateTimeFormat('en-GB', {hour:'2-digit', minute:'2-digit', timeZone:'Asia/Jakarta'});
  async function load(path) {
    if (path === '/api/team-status') path = 'http://127.0.0.1:9130/api/team-status';
    const res = await fetch(path, {cache:'no-store', signal:AbortSignal.timeout(5000)});
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return res.json();
  }
  function options(id, entries) {
    const select = document.getElementById(id);
    const value = select.value;
    if (value && !entries.includes(value)) entries.push(value);
    select.replaceChildren(select.options[0], ...entries.map(entry => new Option(entry, entry)));
    select.value = value;
  }
  async function report() {
    try {
      let kanban; try { const lj = await load('http://127.0.0.1:9130/api/team-status'); const prof = {'jira-hunter':'Ina','data-analyst':'Jojo','visual-designer':'Ian','messenger':'Budi','default':'Faisal'}; const ai = new Set([...Object.keys(prof), ...Object.values(prof)]); const raw = [...(lj.teams||[]).flatMap(t=>[...(t.tasks||[]), ...(t.recent_done||[])]), ...(lj.other_tasks||[])]; const seen = new Set(); kanban = {tasks: raw.filter(x=>ai.has(x.assignee) && !seen.has(x.id) && seen.add(x.id)).map(x=>({id:x.id, title:x.title, status:x.status, assignee: prof[x.assignee]||x.assignee, created_at:x.created_at, completed_at:x.completed_at}))}; } catch { kanban = {tasks: []}; }
      const events = kanban.tasks.flatMap(task => { const out = []; if (task.created_at) out.push({id: task.id+'-c', created_at: task.created_at, assignee: task.assignee, kind: 'created', title: task.title, task_id: task.id}); if (task.completed_at) out.push({id: task.id+'-d', created_at: task.completed_at, assignee: task.assignee, kind: 'completed', title: task.title, task_id: task.id}); return out; });
      delete count.dataset.sourceError;
      const agents = new Set(), years = new Set();
      const rows = events.map(event => {
        const time = new Date(event.created_at * 1000);
        const parts = Object.fromEntries(day.formatToParts(time).map(p => [p.type,p.value]));
        const agent = names[event.assignee] || event.assignee || 'Belum ditugaskan';
        const [activity,status] = labels[event.kind];
        const row = document.createElement('tr');
        Object.assign(row.dataset, {eventId:event.id, taskId:event.task_id, agent, year:parts.year,
          date:`${parts.year}-${String(time.toLocaleString('en-GB',{timeZone:'Asia/Jakarta',month:'2-digit'}))}-${parts.day.padStart(2,'0')}`});
        agents.add(agent);
        years.add(parts.year);
        row.insertCell().append(day.format(time), document.createElement('br'), clock.format(time));
        for (const value of [agent,activity,`${event.title} · ${event.task_id}`,status]) row.insertCell().textContent = value;
        return row;
      });
      options('fAgent',[...agents].sort());
      options('fYear',[...years].sort().reverse());
      // log25 palsu dihapus - Report sekarang murni dari laporan-jira.json
      tbody.replaceChildren(...rows);
      filterReport();
    } catch (e) {
      console.warn('report gagal, pakai data lama:', e);
      count.textContent = 'Gagal refresh Report, menampilkan data terakhir dari laporan-jira.json';
    }
  }
  async function team() {
    let byProfile = new Map();
    try {
      const data = await load('http://127.0.0.1:9130/api/team-status');
      const agents = Array.isArray(data) ? data : (data.teams || []);
      byProfile = new Map(agents.map(agent => [agent.profile, agent]));
    } catch { /* LOCKED: jangan fallback ke laporan.json, biar 5173 == 5174 */ }
    const labels = {working:'Bekerja', waiting:'Menunggu', idle:'Siaga', offline:'Offline', error:'Gangguan', blocked:'Terblokir', done:'Selesai', completed:'Selesai', todo:'To Do', running:'Bekerja'};
    // FIX: List Team AI (#list-team) juga diisi dari data 9130 yang sama
    const profileByName = {Ina:'jira-hunter', Jojo:'data-analyst', Ian:'visual-designer', Budi:'messenger', Faisal:'default'};
    for (const row of document.querySelectorAll('#list-team tbody tr')) {
      const name = row.cells[0].textContent.replace(/[^A-Za-z]/g, '');
      const agent = byProfile.get(profileByName[name]) || {};
      const span = row.querySelector('[data-live-status]');
      if (span) span.textContent = Object.hasOwn(labels, agent.status) ? labels[agent.status] : 'Tidak tersedia';
    }
    for (const card of members) {
      const agent = byProfile.get(card.dataset.profile) || {};
      const status = agent.status;
      card.querySelector('[data-live-status]').textContent = Object.hasOwn(labels, status) ? labels[status] : 'Tidak tersedia';
      let detail = card.querySelector('[data-live-detail]');
      if (!detail) { detail = document.createElement('div'); detail.setAttribute('data-live-detail', ''); detail.style.cssText = 'font-size:12px;opacity:.85;margin-top:4px'; card.appendChild(detail); }
      const task = (agent.tasks && agent.tasks[0]) || null;
      const last = (agent.recent_done && agent.recent_done[0]) || null;
      const c = agent.counts || {};
      const parts = [];
      if (task) parts.push('Tugas aktif: ' + (task.title || task.id));
      else if (last) parts.push('Terakhir: ' + (last.title || last.id));
      if (c.done !== undefined) parts.push('Done: ' + c.done + (c.todo !== undefined ? ' | To Do: ' + c.todo : '') + (c.running !== undefined ? ' | Running: ' + c.running : ''));
      detail.textContent = parts.join(' • ') || '';
    }
  }
  async function refresh() {
    await Promise.all([report(),team()]);
    setTimeout(refresh,15000);
  }
  refresh();
})();

(() => {
  const panels = Object.fromEntries(['dash', 'board', 'report'].map(id => [id, document.getElementById(`jira-${id}`)]));
  const statusGroup = value => ['To Do', 'In Progress', 'Done'].includes(value) ? value : 'Status lain';
  function node(tag, text) {
    const el = document.createElement(tag);
    el.textContent = text;
    return el;
  }
  function issueLink(issue) {
    const link = node('a', issue.key);
    link.href = `https://inacash-team.atlassian.net/browse/${encodeURIComponent(issue.key)}`;
    link.target = '_blank';
    link.rel = 'noopener';
    link.title = `Buka ${issue.key} di Jira Real (inacash-team.atlassian.net) - bukan Zira Local`;
    link.setAttribute('aria-label', `Buka ${issue.key} di Jira Real`);
    link.textContent = `${issue.key} ↗`;
    link.style.color = '#38bdf8';
    return link;
  }
  async function refresh() {
    try {
      let response; try { const lj = await (await fetch('laporan-jira.json',{cache:'no-store'})).json(); const issues=(lj.active_tasks||lj.board||[]).map(x=>({key:x.id, summary:x.title, status:x.status, assignee:x.assignee})); const date=lj.updated_at?lj.updated_at.slice(0,10):new Date().toISOString().slice(0,10); const today=new Date().toISOString().slice(0,10); const groups=new Map(['To Do','In Progress','Done'].map(s=>[s,[]])); for(const issue of issues){ const g=['To Do','In Progress','Done'].includes(issue.status)?issue.status:'Status lain'; if(!groups.has(g)) groups.set(g,[]); groups.get(g).push(issue);} // === FIX: isi header tanggal + kartu Dashboard dari laporan.json ===
      try {
        const _top = document.getElementById('top-date');
        if (_top) {
          const _d = new Date(date + 'T00:00:00+07:00');
          _top.textContent = 'Tanggal: ' + _d.toLocaleDateString('id-ID', {day:'numeric', month:'long', year:'numeric'}) + ' • Update: ' + (lj.updated_at||'').slice(11,16) + ' WIB • Total ' + ((lj.summary && lj.summary.total) || issues.length) + ' tugas';
        }
        const _cards = document.querySelectorAll('#dash .cards .card .big');
        if (_cards.length >= 3 && lj.summary) {
          _cards[0].textContent = lj.summary.todo ?? groups.get('To Do').length;
          _cards[1].textContent = lj.summary.in_progress ?? groups.get('In Progress').length;
          _cards[2].textContent = lj.summary.done ?? groups.get('Done').length;
        }
        const _bars = document.querySelectorAll('#dash .bars .bar div');
        if (_bars.length >= 3) {
          const _max = Math.max(1, issues.length);
          _bars[0].style.height = Math.max(20, (groups.get('To Do').length/_max)*150) + 'px';
          _bars[0].textContent = groups.get('To Do').length;
          _bars[1].style.height = Math.max(20, (groups.get('In Progress').length/_max)*150) + 'px';
          _bars[1].textContent = groups.get('In Progress').length;
          _bars[2].style.height = Math.max(20, (groups.get('Done').length/_max)*150) + 'px';
          _bars[2].textContent = groups.get('Done').length;
        }
        const _lc = document.getElementById('last-check');
        if (_lc) _lc.textContent = (lj.updated_at||'').slice(11,16) + ' WIB';
      } catch(e) { console.warn('update header dash gagal', e); }
      panels.dash.querySelector('[data-jira-content]').replaceChildren(node('p', `${issues.length} tiket · ${[...groups].map(([l,r])=>`${l}: ${r.length}`).join(' · ')}`)); const board=node('div',''); board.className='board'; for(const [label,rows] of groups){ const col=node('div',''); col.className='col'; col.append(node('h3', `${label} (${rows.length})`)); for(const issue of rows){ const card=node('div',''); card.className='task'; card.dataset.jiraKey=issue.key; card.append(issueLink(issue), ` · ${issue.summary} · ${issue.status} · ${issue.assignee||'Belum ditugaskan'}`); col.append(card);} board.append(col);} panels.board.querySelector('[data-jira-content]').replaceChildren(board); const table=node('table',''); const header=table.createTHead().insertRow(); for(const title of ['Tiket','Ringkasan','Status','Assignee']) header.append(node('th', title)); const body=table.createTBody(); for(const issue of issues){ const row=body.insertRow(); row.dataset.jiraKey=issue.key; row.insertCell().append(issueLink(issue)); for(const v of [issue.summary, issue.status, issue.assignee||'Belum ditugaskan']) row.insertCell().textContent=v;} panels.report.querySelector('[data-jira-content]').replaceChildren(table); for(const panel of Object.values(panels)) panel.querySelector('[role=status]').textContent=`Snapshot ${date} WIB`; setTimeout(refresh,15000); return; } catch(e){} throw new Error('Jira fallback dimatikan'); response = await fetch('/api/jira-daily', {cache: 'no-store', signal: AbortSignal.timeout(5000)});
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      const {date, today, issues} = await response.json();
      const groups = new Map(['To Do', 'In Progress', 'Done'].map(status => [status, []]));
      for (const issue of issues) {
        const group = statusGroup(issue.status);
        if (!groups.has(group)) groups.set(group, []);
        groups.get(group).push(issue);
      }
      panels.dash.querySelector('[data-jira-content]').replaceChildren(node('p',
        `${issues.length} tiket · ${[...groups].map(([label, rows]) => `${label}: ${rows.length}`).join(' · ')}`));
      const board = node('div', '');
      board.className = 'board';
      for (const [label, rows] of groups) {
        const col = node('div', '');
        col.className = 'col';
        col.append(node('h3', `${label} (${rows.length})`));
        for (const issue of rows) {
          const card = node('div', '');
          card.className = 'task';
          card.dataset.jiraKey = issue.key;
          card.append(issueLink(issue), ` · ${issue.summary} · ${issue.status} · ${issue.assignee || 'Belum ditugaskan'}`);
          col.append(card);
        }
        board.append(col);
      }
      panels.board.querySelector('[data-jira-content]').replaceChildren(board);
      const table = node('table', '');
      const header = table.createTHead().insertRow();
      for (const title of ['Tiket', 'Ringkasan', 'Status', 'Assignee']) header.append(node('th', title));
      const body = table.createTBody();
      for (const issue of issues) {
        const row = body.insertRow();
        row.dataset.jiraKey = issue.key;
        row.insertCell().append(issueLink(issue));
        for (const value of [issue.summary, issue.status, issue.assignee || 'Belum ditugaskan']) row.insertCell().textContent = value;
      }
      panels.report.querySelector('[data-jira-content]').replaceChildren(table);
      for (const panel of Object.values(panels)) panel.querySelector('[role=status]').textContent =
        date === today ? `Snapshot ${date} WIB` : `Belum ada snapshot ${today} WIB · menampilkan snapshot ${date} WIB`;
    } catch {
      for (const panel of Object.values(panels)) {
        panel.querySelector('[data-jira-content]').replaceChildren();
        panel.querySelector('[role=status]').textContent = 'Snapshot Jira belum tersedia atau tidak dapat dimuat.';
      }
    } finally {
      setTimeout(refresh, 15000);
    }
  }
  refresh();
})();
