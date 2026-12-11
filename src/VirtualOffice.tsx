import { Suspense, useMemo, useRef } from 'react';
import OfficeScene from './OfficeScene';
import { GAYA } from './config';
import { officeDesks, missionBoard } from './office';
const rooms = [
  { name: 'Meeting Room', cap: '6 kursi', status: 'Rapat Berlangsung', color: '#2563eb', who: 'Alya • Di Meeting Room' },
  { name: 'Focus Zone', cap: '8 kursi', status: 'Aktif', color: '#16a34a', who: 'Sarah • Di Focus Zone' },
  { name: 'Meja Kerja', cap: '12 meja', status: 'Aktif', color: '#f59e0b', who: 'Raka (Kamu) • Di Meja Kerja' },
  { name: 'Lounge', cap: '10 kursi', status: 'Santai', color: '#8b5cf6', who: 'Dimas • Di Lounge' },
];
const members = [
  { name: 'Raka (Kamu)', role: 'Developer', where: 'Di Meja Kerja', dot: '#22c55e', init: 'R' },
  { name: 'Alya', role: 'Product Manager', where: 'Di Meeting Room', dot: '#ef4444', init: 'A' },
  { name: 'Sarah', role: 'Designer', where: 'Di Focus Zone', dot: '#22c55e', init: 'S' },
  { name: 'Dimas', role: 'Backend Dev', where: 'Di Lounge', dot: '#f59e0b', init: 'D' },
];
export default function VirtualOffice() {
  const anchors = useRef(new Map<string, HTMLElement>());
  const boardAnchor = useRef<HTMLElement | null>(null);
  const drive = useRef<((t: number) => void) | null>(null);
  const desks = useMemo(() => officeDesks(new Date().getDay(), '09:00', false, 'daily'), []);
  const boardCount = useMemo(() => { try { const b: any = missionBoard(desks, 'daily'); return Array.isArray(b) ? b.length : 4; } catch { return 4; } }, [desks]);
  return (
    <div style={{ display: 'flex', flexDirection: 'column', height: '100vh', background: '#f1f5f9', fontFamily: 'Inter, system-ui, sans-serif', color: '#0f172a' }}>
      <header style={{ display: 'flex', alignItems: 'center', gap: 12, padding: '10px 16px', background: '#fff', borderBottom: '1px solid #e2e8f0' }}>
        <div style={{ width: 32, height: 32, borderRadius: 8, background: '#2563eb', color: '#fff', display: 'grid', placeItems: 'center', fontWeight: 800 }}>J</div>
        <div><div style={{ fontWeight: 800, fontSize: 15 }}>Jira 5173 <span style={{ color: '#64748b', fontWeight: 500 }}>| Virtual Office - Ruang kerja virtual tim • Standalone</span></div><div style={{ fontSize: 12, color: '#64748b' }}>Server: localhost:5173 • Terhubung</div></div>
        <div style={{ marginLeft: 'auto', display: 'flex', gap: 8, alignItems: 'center' }}><span style={{ background: '#dcfce7', color: '#166534', padding: '4px 10px', borderRadius: 999, fontSize: 12, fontWeight: 600 }}>● Online</span><span style={{ background: '#eff6ff', padding: '4px 10px', borderRadius: 999, fontSize: 12 }}>Raka</span></div>
      </header>
      <div style={{ display: 'flex', flex: 1, minHeight: 0 }}>
        <aside style={{ width: 210, background: '#fff', borderRight: '1px solid #e2e8f0', padding: 14, display: 'flex', flexDirection: 'column', gap: 4 }}>
          {['🏢 Office', '📅 Jadwal', '👥 Tim Saya', '⚡ Aktivitas', '📄 Dokumen', '⚙️ Pengaturan'].map((m, i) => (<div key={m} style={{ padding: '10px 12px', borderRadius: 10, background: i === 0 ? '#eff6ff' : 'transparent', color: i === 0 ? '#2563eb' : '#334155', fontWeight: i === 0 ? 700 : 500, fontSize: 14 }}>{m}</div>))}
          <div style={{ marginTop: 'auto', background: '#f8fafc', borderRadius: 12, padding: 12, fontSize: 12, color: '#475569' }}><b style={{ color: '#0f172a' }}>Tim Online</b><br />4 dari 4 anggota online</div>
        </aside>
        <main style={{ flex: 1, padding: 14, display: 'flex', flexDirection: 'column', gap: 12, minWidth: 0 }}>
          <div style={{ display: 'flex', gap: 8 }}>{['Daily', 'Weekly', 'Monthly'].map((t, i) => (<button key={t} style={{ padding: '6px 14px', borderRadius: 999, border: '1px solid #e2e8f0', background: i === 0 ? '#0f172a' : '#fff', color: i === 0 ? '#fff' : '#334155', fontWeight: 600 }}>{t}</button>))}<span style={{ marginLeft: 'auto', fontSize: 13, color: '#64748b' }}>Mode Jelajah: Klik ruangan untuk masuk</span></div>
          <div style={{ flex: 1, background: '#fff', borderRadius: 16, border: '1px solid #e2e8f0', overflow: 'hidden', position: 'relative', minHeight: 0 }}>
            <div style={{ position: 'absolute', top: 12, left: 12, zIndex: 5, background: 'rgba(255,255,255,.92)', padding: '8px 12px', borderRadius: 10, fontSize: 13 }}><b>Virtual Office — Denah 1 Lantai</b><div style={{ color: '#64748b', fontSize: 12 }}>Meeting Room • Focus Zone • Meja Kerja • Lounge</div></div>
            <Suspense fallback={<div style={{ padding: 20 }}>Loading 3D...</div>}><OfficeScene desks={desks} night={false} boardCount={boardCount} anchors={anchors} boardAnchor={boardAnchor} drive={drive} gaya={GAYA} cinematic /></Suspense>
          </div>
          <div style={{ display: 'flex', justifyContent: 'center', gap: 10, background: '#0f172a', padding: '10px', borderRadius: 999, alignSelf: 'center' }}>{['🎤 Mic', '📹 Video', '🖥️ Share', '💬 Chat'].map(x => <button key={x} style={{ background: '#1e293b', color: '#fff', border: 0, padding: '8px 16px', borderRadius: 999, fontWeight: 600 }}>{x}</button>)}<button style={{ background: '#ef4444', color: '#fff', border: 0, padding: '8px 16px', borderRadius: 999, fontWeight: 700 }}>Keluar</button></div>
        </main>
        <aside style={{ width: 270, background: '#fff', borderLeft: '1px solid #e2e8f0', padding: 14, overflowY: 'auto' }}>
          <b>Daftar Ruangan</b>
          {rooms.map(r => (<div key={r.name} style={{ border: '1px solid #e2e8f0', borderRadius: 12, padding: 10, margin: '8px 0' }}><div style={{ display: 'flex', justifyContent: 'space-between' }}><b style={{ fontSize: 13 }}>{r.name}</b><span style={{ fontSize: 11, background: '#eff6ff', color: r.color, padding: '2px 8px', borderRadius: 999 }}>{r.status}</span></div><div style={{ fontSize: 12, color: '#64748b' }}>{r.cap} • {r.who}</div><button style={{ marginTop: 8, width: '100%', background: '#2563eb', color: '#fff', border: 0, padding: '7px', borderRadius: 8, fontWeight: 600 }}>Gabung</button></div>))}
          <b>Anggota Tim</b>
          {members.map(m => (<div key={m.name} style={{ display: 'flex', gap: 10, alignItems: 'center', padding: '8px 0', borderBottom: '1px solid #f1f5f9' }}><div style={{ width: 32, height: 32, borderRadius: '50%', background: '#e0e7ff', display: 'grid', placeItems: 'center', fontWeight: 700 }}>{m.init}</div><div><div style={{ fontSize: 13, fontWeight: 600 }}>{m.name}</div><div style={{ fontSize: 11, color: '#64748b' }}>{m.role} • {m.where}</div></div><span style={{ marginLeft: 'auto', width: 8, height: 8, borderRadius: '50%', background: m.dot }} /></div>))}
        </aside>
      </div>
      <footer style={{ padding: '6px 16px', fontSize: 12, color: '#64748b', background: '#fff', borderTop: '1px solid #e2e8f0', display: 'flex', justifyContent: 'space-between' }}><span>Server: localhost:5173 • Terhubung</span><span>v1.0.0 • Virtual Office Standalone</span></footer>
    </div>
  );
}
