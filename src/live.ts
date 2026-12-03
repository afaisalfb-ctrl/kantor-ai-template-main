import { officeDesks, type Doing } from './office';
export type Task = { id: string; title: string; assignee: string | null; status: string };
export type Team = { profile: string; status: string };
const NAME_TO_KEY: Record<string, string> = {
  'Ina': 'ina', 'jira-hunter': 'ina',
  'Jojo': 'jojo', 'data-analyst': 'jojo',
  'Ian': 'ian', 'visual-designer': 'ian',
  'Budi': 'budi', 'messenger': 'budi',
  'Faisal': 'faisal', 'default': 'faisal',
};
const profiles: Record<string, string> = { faisal: 'default', ina: 'jira-hunter', ian: 'visual-designer', jojo: 'data-analyst', budi: 'messenger' };
export const taskOwner = (task: Task) => {
  if (!task.assignee) return undefined;
  return NAME_TO_KEY[task.assignee];
};
const toWorking = (status?: string) => {
  if (status === 'running' || status === 'working' || status === 'review') return 'working';
  return 'idle';
};
export function liveDesks(teams: Team[] | null, tasks: Task[] | null, hari = 1, time = '12:00') {
  return officeDesks(hari, time).map((d) => {
    const profile = profiles[d.agen.key];
    const rawStatus = teams?.find((team) => team.profile === profile)?.status;
    const status = toWorking(rawStatus);
    const doing: Doing = { activity: status === 'working' ? 'kerja' : 'siaga', label: !profile ? 'Belum ada profil Hermes' : status === 'working' ? 'Sedang bekerja' : rawStatus === 'done' ? 'Baru selesai tugas' : status === 'idle' ? 'Siaga' : rawStatus ?? 'Status tidak tersedia' };
    const assigned = tasks?.filter((task) => d.agen.key === 'faisal' || taskOwner(task) === d.agen.key) ?? [];
    return { ...d, doing, bubble: assigned.find((task) => task.status === 'in_progress' || task.status === 'running')?.title ?? assigned.find((t) => t.status === 'done')?.title ?? d.bubble, waiting: d.waiting, urgent: d.urgent, tasks: assigned };
  });
}
export async function liveList<T>(url: string, key: string, fields: string[]): Promise<T[]> {
  const res = await fetch(url, { cache: 'no-store', signal: AbortSignal.timeout(5000) });
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const payload = await res.json();
  const list = payload?.[key];
  if (!Array.isArray(list) || !list.every((item) => item && fields.every((field) => typeof item[field] === 'string') && (key !== 'tasks' || item.assignee === null || typeof item.assignee === 'string'))) throw new Error('Format data tidak valid');
  return list;
}
