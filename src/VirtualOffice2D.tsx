import { useEffect, useState } from 'react';

type P = { id: string; name: string; shirt: string; x: number; y: number; typing: boolean; msg: string };
const START: P[] = [
  { id: 'faisal', name: 'Faisal', shirt: '#1e3a8a', x: 38, y: 22, typing: true, msg: 'menulis laporan harian...' },
  { id: 'budi', name: 'Budi', shirt: '#2563eb', x: 22, y: 52, typing: true, msg: 'menulis laporan harian...' },
  { id: 'ina', name: 'Ina', shirt: '#ec4899', x: 55, y: 48, typing: true, msg: 'menulis laporan harian...' },
  { id: 'jojo', name: 'Jojo', shirt: '#3b82f6', x: 28, y: 82, typing: true, msg: 'menulis laporan harian...' },
  { id: 'ian', name: 'Ian', shirt: '#16a34a', x: 78, y: 82, typing: true, msg: 'menulis laporan harian...' },
];

export default function VirtualOffice2D() {
  const [people, setPeople] = useState<P[]>(START);
  const [tab, setTab] = useState('Daily');
  const [sel, setSel] = useState('faisal');

  // bubble chat ganti-ganti + ngetik kedip
  useEffect(() => {
    const t = setInterval(() => {
      setPeople(prev => prev.map(p => {
        const r = Math.random();
        if (r < 0.3) return { ...p, typing: !p.typing, msg: p.typing ? '' : 'menulis laporan harian...' };
        if (r < 0.4) return { ...p, msg: 'PM - Jira 2026-12-11 70 issue SCRUM, 53 Done, 1 To Do, 16 In Progress' };
        return p;
      }));
    }, 4000);
    return () => clearInterval(t);
  }, []);

  const Desk = ({ x, y, carpet = '#fb923c' }: any) => (
    <div style={{ position: 'absolute', left: `${x}%`, top: `${y}%`, transform: 'translate(-50%,-50%)', zIndex: 5 }}>
      <div style={{ width: 110, height: 46, background: carpet, borderRadius: 8, transform: 'rotate(-2deg)', opacity: 0.9 }} />
      <div style={{ position: 'absolute', left: '50%', top: '50%', transform: 'translate(-50%,-60%)', width: 86, height: 52, background: '#d6a05a', border: '2px solid #a16207', borderRadius: 6, boxShadow: '0 8px 0 #a16207' }}>
        <div style={{ position: 'absolute', left: 10, top: 6, width: 34, height: 24, background: '#0f172a', borderRadius: 3, border: '2px solid #334155' }}>
          <div style={{ position: 'absolute', inset: 3, background: '#e0f2fe', borderRadius: 2, fontSize: 6, padding: 2, color: '#0369a1', fontWeight: 800 }}>JIRA<br />•••</div>
        </div>
        <div style={{ position: 'absolute', right: 8, top: 10, width: 14, height: 14, background: '#facc15', borderRadius: '50%', border: '2px solid #a16207' }} />
        <div style={{ position: 'absolute', left: 12, bottom: 4, width: 30, height: 4, background: '#fff', borderRadius: 2 }} />
      </div>
      <div style={{ position: 'absolute', left: '50%', top: 52, transform: 'translateX(-50%)', width: 54, height: 24, background: '#475569', borderRadius: '0 0 10px 10px', border: '2px solid #1e293b' }} />
    </div>
  );

  const Person = ({ p }: { p: P }) => (
    <div onClick={() => setSel(p.id)} style={{ position: 'absolute', left: `${p.x}%`, top: `${p.y}%`, transform: 'translate(-50%,-90%)', zIndex: 20, cursor: 'pointer', textAlign: 'center' }}>
      {p.msg && (
        <div style={{ background: '#0f172a', color: '#fff', padding: '6px 10px', borderRadius: 14, fontSize: 11, fontWeight: 600, whiteSpace: 'nowrap', boxShadow: '0 4px 12px rgba(0,0,0,.3)', marginBottom: 4, maxWidth: 220, overflow: 'hidden', textOverflow: 'ellipsis', border: sel === p.id ? '2px solid #facc15' : 'none' }}>
          <span style={{ color: p.shirt === '#ec4899' ? '#f9a8d4' : '#93c5fd' }}>● {p.name}</span> {p.msg} {p.typing && <span style={{ color: '#facc15' }}>!</span>}
        </div>
      )}
      <div style={{ background: '#fff', padding: '4px 8px', borderRadius: 999, fontSize: 10, fontWeight: 800, display: 'inline-block', marginBottom: 4, boxShadow: '0 2px 6px rgba(0,0,0,.2)' }}>•••</div>
      <div style={{ width: 52, height: 64, position: 'relative', margin: '0 auto' }}>
        <div style={{ position: 'absolute', bottom: -2, left: '50%', transform: 'translateX(-50%)', width: 44, height: 8, background: 'rgba(0,0,0,.22)', borderRadius: '50%' }} />
        <div style={{ position: 'absolute', bottom: 0, left: 4, width: 18, height: 26, background: '#334155', borderRadius: '0 0 6px 6px', border: '2px solid rgba(0,0,0,.2)' }} />
        <div style={{ position: 'absolute', bottom: 18, left: 2, right: 2, height: 28, background: p.shirt, border: '2px solid rgba(0,0,0,.2)', borderRadius: 6, display: 'grid', placeItems: 'center' }}>
          <div style={{ width: 22, height: 12, background: '#fff', borderRadius: 3, fontSize: 6, fontWeight: 800, color: '#0f172a', paddingTop: 2 }}>💻</div>
        </div>
        <div style={{ position: 'absolute', top: 0, left: 10, right: 10, height: 22, background: '#ffdbac', border: '2px solid rgba(0,0,0,.2)', borderRadius: 6 }}>
          <div style={{ position: 'absolute', top: 8, left: 5, width: 3, height: 3, background: '#0f172a', borderRadius: '50%' }} />
          <div style={{ position: 'absolute', top: 8, right: 5, width: 3, height: 3, background: '#0f172a', borderRadius: '50%' }} />
          <div style={{ position: 'absolute', bottom: 4, left: '50%', transform: 'translateX(-50%)', width: 8, height: 3, background: '#0f172a', borderRadius: 4 }} />
        </div>
        <div style={{ position: 'absolute', top: -3, left: 8, right: 8, height: 9, background: '#0f172a', borderRadius: '6px 6px 0 0' }} />
        {p.typing && <div style={{ position: 'absolute', right: -6, top: 22, background: '#fff', padding: '2px 5px', borderRadius: 999, fontSize: 9, fontWeight: 800, boxShadow: '0 2px 6px rgba(0,0,0,.2)', animation: 'blink 0.8s infinite' }}>⌨️</div>}
      </div>
      <div style={{ display: 'inline-block', background: '#0f172a', color: '#fff', padding: '2px 8px', borderRadius: 999, fontSize: 11, fontWeight: 700, marginTop: 2 }}>{p.name}</div>
      <style>{`@keyframes blink { 0%,100% { opacity: 1 } 50% { opacity: .3 } }`}</style>
    </div>
  );

  return (
    <div style={{ display: 'flex', flexDirection: 'column', height: '100vh', background: '#0f172a', fontFamily: 'Inter, system-ui, sans-serif', color: '#0f172a', overflow: 'hidden' }}>
      <header style={{ display: 'flex', alignItems: 'center', gap: 14, padding: '10px 16px', background: '#fff', borderBottom: '1px solid #e2e8f0' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}><b style={{ fontSize: 18 }}>Kantor Faisal</b><span style={{ background: '#dcfce7', color: '#166534', padding: '3px 8px', borderRadius: 999, fontSize: 11, fontWeight: 800 }}>● LIVE SYNC</span></div>
        <div style={{ fontSize: 12, color: '#64748b' }}>5 bekerja • 0 santai • 5 misi</div>
        <div style={{ marginLeft: 'auto', display: 'flex', gap: 6, background: '#f1f5f9', padding: 4, borderRadius: 999 }}>{['Daily', 'Weekly', 'Monthly'].map(t => <button key={t} onClick={() => setTab(t)} style={{ background: tab === t ? '#0f172a' : 'transparent', color: tab === t ? '#fff' : '#334155', border: 0, padding: '6px 14px', borderRadius: 999, fontWeight: 700, fontSize: 13 }}>{t}</button>)}</div>
        <span style={{ fontSize: 20 }}>•••</span>
      </header>

      <div style={{ flex: 1, position: 'relative', background: '#e8e2d5', overflow: 'hidden', minHeight: 0 }}>
        <div style={{ position: 'absolute', inset: 0, transform: 'rotateX(52deg) rotateZ(-42deg) scale(1.25)', transformOrigin: 'center', background: '#f5f0e6', border: '8px solid #fff' }}>
          <div style={{ position: 'absolute', left: '12%', top: '18%', width: '38%', height: '26%', background: '#dbeafe', borderRadius: 10 }} />
          <div style={{ position: 'absolute', left: '10%', top: '48%', width: '38%', height: '28%', background: '#fdba74', borderRadius: 10 }} />
          <div style={{ position: 'absolute', left: '52%', top: '18%', width: '36%', height: '28%', background: '#fde68a', borderRadius: 10 }} />
          <div style={{ position: 'absolute', left: '54%', top: '52%', width: '34%', height: '26%', background: '#bfdbfe', borderRadius: 10 }} />
          <div style={{ position: 'absolute', left: '6%', top: '8%', fontSize: 30 }}>🌿</div>
          <div style={{ position: 'absolute', right: '6%', top: '12%', fontSize: 30 }}>🌿</div>
          <div style={{ position: 'absolute', left: '4%', bottom: '8%', fontSize: 30 }}>🌿</div>
        </div>

        <div style={{ position: 'absolute', inset: 0 }}>
          <Desk x={38} y={28} carpet="#bfdbfe" />
          <Desk x={24} y={56} carpet="#fdba74" />
          <Desk x={56} y={54} carpet="#fde68a" />
          <Desk x={30} y={86} carpet="#fde68a" />
          <Desk x={78} y={86} carpet="#bfdbfe" />
          <div style={{ position: 'absolute', right: 16, top: 80, width: 110, height: 80, background: '#fff', border: '3px solid #0f172a', borderRadius: 8, padding: 6 }}>
            <b style={{ fontSize: 10 }}>MISSION BOARD</b>
            <div style={{ display: 'flex', gap: 4, marginTop: 6 }}>{['#facc15', '#f9a8d4', '#ef4444', '#93c5fd'].map(c => <div key={c} style={{ width: 20, height: 28, background: c, borderRadius: 3 }} />)}</div>
          </div>
          <div style={{ position: 'absolute', left: 12, top: 12, background: '#0f172a', color: '#fff', padding: '6px 10px', borderRadius: 999, fontSize: 12, fontWeight: 700 }}>🏢 Kantor Faisal</div>
          <div style={{ position: 'absolute', right: 12, top: 12, background: '#fff', padding: '6px 10px', borderRadius: 999, fontSize: 12, boxShadow: '0 2px 8px rgba(0,0,0,.15)' }}>🪴 Tanaman • 💡 Lampu • 🪟 Jendela</div>
          {people.map(p => <Person key={p.id} p={p} />)}
          <div style={{ position: 'absolute', left: '50%', top: 6, transform: 'translateX(-50%)', width: 10, height: 46, background: '#0f172a', borderRadius: 999 }} />
          <div style={{ position: 'absolute', left: '50%', top: 52, transform: 'translateX(-50%)', width: 34, height: 14, background: '#0f172a', borderRadius: '50%' }} />
        </div>

        <div style={{ position: 'absolute', left: 12, bottom: 12, background: '#0f172a', color: '#fff', padding: '10px 14px', borderRadius: 12, fontSize: 12 }}>
          <b>ON BOARD</b> • {tab} • Klik orang buat pilih • {people.find(p => p.id === sel)?.name} lagi {people.find(p => p.id === sel)?.typing ? 'ngetik...' : 'istirahat'}
        </div>
        <div style={{ position: 'absolute', right: 12, bottom: 12, display: 'flex', gap: 8, background: '#0f172a', padding: '8px 10px', borderRadius: 999 }}>
          {['🎤', '📹', '🖥️', '💬'].map(x => <button key={x} style={{ background: '#1e293b', color: '#fff', border: 0, width: 36, height: 36, borderRadius: '50%' }}>{x}</button>)}
          <button style={{ background: '#ef4444', color: '#fff', border: 0, padding: '0 14px', borderRadius: 999, fontWeight: 700 }}>Keluar</button>
        </div>
      </div>
      <footer style={{ padding: '6px 16px', fontSize: 12, color: '#94a3b8', background: '#0f172a', display: 'flex', justifyContent: 'space-between' }}><span>Server: localhost:5173 • Terhubung • LIVE SYNC</span><span>v1.0.0 • Kantor Faisal</span></footer>
    </div>
  );
}