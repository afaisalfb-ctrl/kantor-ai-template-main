// Team Office — part 2: avatars, movement, data, sidebar
let state = { teams: [], other_tasks: [], total_tasks: 0, gateway: false };
const avatars = {};
const FULL_IMG = { jira: 'ina-full.png', data: 'jojo-full.png', visual: 'ian-full.png', messenger: 'budi-full.png', lounge: 'faisal-full.png' };
const FULL_CACHE = {};
function fullImg(zone){
  if(!FULL_CACHE[zone]){
    const im = new Image();
    im.src = (FULL_IMG[zone] || 'faisal-full.png') + '?v=3';
    FULL_CACHE[zone] = im;
  }
  return FULL_CACHE[zone];
}

function targetFor(team, i) {
  const seat = DESK[team.zone] || [11.5, 7.5];
  switch (team.status) {
    case 'working': case 'idle': return seat;
    case 'waiting': return MEET[i % MEET.length];
    case 'done':    return LOUNGE[i % LOUNGE.length];
    default:        return DOOR;   // offline
  }
}

// rute lewat koridor: horizontal y=7.5, vertikal x=15.5
function planPath(a, tgt) {
  const cy = 7.5, cx = 15.5;
  const pts = [];
  if (Math.abs(a.y - cy) > .3) pts.push([a.x, cy]);
  if ((tgt[0] > 15.5) !== (a.x > 15.5)) {
    pts.push([cx, cy]);
    if (Math.abs(tgt[1] - cy) > .3) pts.push([cx, tgt[1]]);
  } else if (Math.abs(tgt[0] - a.x) > .3) {
    pts.push([tgt[0], cy]);
  }
  pts.push(tgt);
  return pts;
}

function syncAvatars() {
  state.teams.forEach((t, i) => {
    let a = avatars[t.zone];
    const tgt = targetFor(t, i);
    if (!a) {
      a = avatars[t.zone] = { x: tgt[0], y: tgt[1], path: [], status: t.status, phase: Math.random() * 6 };
    } else if (a.status !== t.status) {
      a.path = planPath(a, tgt);
      a.status = t.status;
    }
    a.team = t;
  });
}

function stepAvatar(a, dt) {
  if (!a.path.length) { a.walk = false; return; }
  const [tx, ty] = a.path[0];
  const dx = tx - a.x, dy = ty - a.y, d = Math.hypot(dx, dy), v = 3.0 * dt;
  a.walk = true;
  if (d <= v) { a.x = tx; a.y = ty; a.path.shift(); }
  else { a.x += dx / d * v; a.y += dy / d * v; }
}

function bubble(x, y, text, color) {
  ctx.font = `${Math.max(10, 11 * scale)}px system-ui`;
  const w = Math.min(ctx.measureText(text).width, 190 * scale) + 16;
  const h = 21 * Math.max(scale, .8);
  ctx.fillStyle = '#0d1117f2'; ctx.strokeStyle = color; ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.roundRect(x - w / 2, y - h, w, h, 7); ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(x - 5, y); ctx.lineTo(x + 5, y); ctx.lineTo(x, y + 6);
  ctx.fillStyle = '#0d1117f2'; ctx.fill();
  ctx.fillStyle = '#e6edf3';
  ctx.save(); ctx.beginPath(); ctx.rect(x - w / 2 + 5, y - h, w - 10, h); ctx.clip();
  ctx.fillText(text, x - w / 2 + 8, y - h / 2 + 4); ctx.restore();
}

function drawAvatar(a, t) {
  if (a.status === 'offline' && !a.path.length) return;
  const team = a.team, c = ZONES[team.zone].color;
  const [px, py] = iso(a.x, a.y);
  const s = scale;
  const seated = !a.walk && a.status !== 'offline';
  const sitOff = seated ? 9 * s : 0;
  const bob = a.walk ? Math.abs(Math.sin(t / 90 + a.phase)) * 4 * s
            : a.status === 'working' ? Math.sin(t / 130 + a.phase) * 1.1 * s : 0;
  const yb = py + sitOff - bob;
  ctx.fillStyle = '#00000055';
  ctx.beginPath(); ctx.ellipse(px, py + 2 * s, 12 * s, 6 * s, 0, 0, 7); ctx.fill();
  const img = fullImg(team.zone);
  const W = 34 * s, H = 52 * s;
  const walkSwing = a.walk ? Math.sin(t / 90 + a.phase) * 0.06 : 0;
  const typeShake = (a.status === 'working' && !a.walk) ? Math.sin(t / 70 + a.phase) * 1.2 * s : 0;
  const legTap = (a.status === 'working' && !a.walk) ? Math.abs(Math.sin(t / 110 + a.phase)) * 1.5 * s : 0;
  ctx.save();
  ctx.translate(px, yb);
  ctx.rotate(walkSwing);
  ctx.translate(-px, -yb);
  if (img.complete && img.naturalWidth > 0) {
    ctx.drawImage(img, px - W/2 + typeShake, yb - H + legTap, W, H);
  } else {
    ctx.fillStyle = shade(c, -32);
    ctx.beginPath(); ctx.roundRect(px - 9.5 * s, yb - 30 * s, 19 * s, 25 * s, 7 * s); ctx.fill();
    ctx.fillStyle = '#f0c8a0';
    ctx.beginPath(); ctx.arc(px, yb - 39 * s, 8.5 * s, 0, 7); ctx.fill();
  }
  ctx.restore();
  if (a.status === 'working' && !a.walk) {
    ctx.fillStyle = '#f0c8a0';
    const k = Math.sin(t / 70 + a.phase) * 2.2 * s;
    ctx.fillRect(px - 13 * s, yb - 17 * s + k, 4.5 * s, 4.5 * s);
    ctx.fillRect(px + 8.5 * s, yb - 17 * s - k, 4.5 * s, 4.5 * s);
  } else if (a.status === 'done' && !a.walk) {
    ctx.fillStyle = '#f0c8a0';
    ctx.fillRect(px + 8 * s, yb - 20 * s, 4.5 * s, 4.5 * s);
    ctx.fillStyle = '#39c5cf';
    ctx.beginPath(); ctx.arc(px + 13.5 * s, yb - 19 * s, 3.2 * s, 0, 7); ctx.fill();
  }
  const by = yb - 54 * s;
  const task = team.tasks && team.tasks[0];
  if (a.walk) bubble(px, by, '🚶 ' + team.name, c);
  else if (a.status === 'working') bubble(px, by, '⌨️ ' + (task ? task.title : 'sedang bekerja…'), c);
  else if (a.status === 'waiting') bubble(px, by, '⏸ ' + (task ? `[${task.status}] ${task.title}` : 'menunggu'), '#d29922');
  else if (a.status === 'done') bubble(px, by, '☕ selesai, santai', '#3fb950');
  else if (a.status === 'idle') bubble(px, by, '💤 idle', '#8b949e');
}
let last = performance.now();
function frame(t) {
  const dt = Math.min(.05, (t - last) / 1000); last = t;
  const r = cv.getBoundingClientRect();
  ctx.clearRect(0, 0, r.width, r.height);
  drawFloor(state);
  drawWalls();
  const items = drawFurniture(t);
  for (const a of Object.values(avatars)) {
    stepAvatar(a, dt);
    items.push({ d: a.x + a.y + .4, f: () => drawAvatar(a, t) });
  }
  items.sort((p, q) => p.d - q.d).forEach(i => i.f());
  requestAnimationFrame(frame);
}

function ago(ts) {
  if (!ts) return 'belum ada aktivitas';
  const s = Date.now() / 1000 - ts;
  if (s < 60) return Math.round(s) + ' dtk lalu';
  if (s < 3600) return Math.round(s / 60) + ' mnt lalu';
  if (s < 86400) return Math.round(s / 3600) + ' jam lalu';
  return Math.round(s / 86400) + ' hari lalu';
}
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

function renderSide() {
  document.getElementById('gw').textContent = state.gateway ? '🟢 gateway running' : '🔴 gateway offline';
  document.getElementById('upd').textContent = new Date().toLocaleTimeString('id-ID');
  document.getElementById('teams').innerHTML = state.teams.map(t => {
    const c = t.counts, z = ZONES[t.zone];
    const tasks = [...(t.tasks || []), ...(t.recent_done || [])].map(k => `<div class="task" data-task-id="${esc(k.id)}" data-task-status="${esc(k.status)}"><i>${esc(k.status)}</i>${esc(k.title)}</div>`).join('');
    return `<div class="card" style="--c:${z.color}">
      <div class="row"><b>${z.label}</b><span class="badge ${t.status}">${t.status}</span></div>
      <div class="meta">${t.profile} · aktivitas ${ago(t.last_activity)}</div>
      <div class="meta">run ${c.running} · ready ${c.ready} · todo ${c.todo} · blocked ${c.blocked} · done ${c.done}</div>
      ${tasks}</div>`;
  }).join('');
  document.getElementById('other').innerHTML = (state.other_tasks || []).map(k =>
    `<div class="task" data-task-id="${esc(k.id)}" data-task-status="${esc(k.status)}"><i>${esc(k.status)}</i>${esc(k.title)} <span style="color:#8b949e">@${esc(k.assignee || '—')}</span></div>`
  ).join('') || '<div class="meta">tidak ada</div>';
}

async function load() {
  try {
    const r = await fetch('/api/team-status', { cache: 'no-store' });
    if (!r.ok) throw new Error('HTTP ' + r.status);
    state = await r.json();
    document.getElementById('err').textContent = '';
    syncAvatars(); renderSide();
  } catch (e) {
    document.getElementById('err').textContent = '⚠ Gagal ambil data: ' + e.message + ' — jalankan server.py';
  }
}

resize(); load(); setInterval(load, 4000); requestAnimationFrame(frame);
