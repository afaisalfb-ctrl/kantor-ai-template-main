/**
 * ✏️ UBAH DI SINI: nama kantor, ruangan, agen, jadwal, dan data contoh.
 * Semua yang tampil di kantor diambil dari file ini. Nama dan angka di bawah fiktif.
 */

import laporanAgen from './laporan.json';
import laporanWeekly from './laporan-weekly.json';
import laporanMonthly from './laporan-monthly.json';
import type { GayaId } from './gaya/daftar';

export const KANTOR = {
  nama: 'Kantor Faisal',
  /** Baris kecil di bawah nama (mis. nama perusahaan). */
  subjudul: 'Perusahaan AF',
};

/**
 * Gaya 3D kantor (lihat README, "Ganti gaya 3D"): 'asli' | 'clay' | 'felt' | 'voxel' | 'vinyl' | 'diorama' | 'kayu' |
 * 'stickman' | 'pulau' | 'toko' | 'menara' | 'taman' | 'gedung30' | 'hologram' | 'angkringan' | 'pecellele' | 'bakso'. Bisa ditimpa lewat ?gaya=<id> atau pemilih di layar.
 */
export const GAYA: GayaId = 'clay';
/** Tombol pemilih gaya di pojok kanan bawah. false = sembunyikan (mis. untuk video final). */
export const TAMPIL_PEMILIH_GAYA = true;

/** Tiga ruangan dari kiri ke kanan. Lebarnya ikut `x0`–`x1` (meter), lantainya `warna`, karpetnya `karpet`. */
export const RUANGAN = [
  { key: 'meeting', label: 'Meeting Room', x0: -7, x1: -3.5, warna: '#eef2f7', karpet: '#2563eb' },
  { key: 'focus', label: 'Focus Zone', x0: -3.5, x1: 0, warna: '#ffffff', karpet: '#16a34a' },
  { key: 'kerja', label: 'Meja Kerja', x0: 0, x1: 3.5, warna: '#eef2f7', karpet: '#f59e0b' },
  { key: 'lounge', label: 'Lounge', x0: 3.5, x1: 7, warna: '#ffffff', karpet: '#8b5cf6' },
] as const;
export type RoomKey = (typeof RUANGAN)[number]['key'];

export interface Agen {
  key: string;
  nama: string;
  /** Tugasnya, satu baris. */
  tugas: string;
  ruang: RoomKey;
  /** Warna baju. */
  warna: string;
  /** Posisi meja (x kiri–kanan −7…7, z belakang–depan −3…3). */
  x: number;
  z: number;
}

export type Aktivitas = 'kerja' | 'laporan' | 'belajar';

/** Jadwal kerja (WIB). `agen: '*'` = semua agen. `hari` 1 = Senin … 7 = Minggu. `menit` = lama tampil. */
export const AGEN: Agen[] = [
  { key: 'faisal', nama: 'Faisal', tugas: 'Head PMO - Kontrol all tugas', ruang: 'meeting', warna: '#e4572e', x: -5.2, z: -1.4 },
  { key: 'ina', nama: 'Ina', tugas: 'PM - Ambil data dari Jira', ruang: 'meeting', warna: '#2a9d8f', x: -3.2, z: -1.4 },
  { key: 'budi', nama: 'Budi', tugas: 'IT Dev - Development semua kebutuhan', ruang: 'kerja', warna: '#8e6bd8', x: -4.2, z: 1.2 },
  { key: 'ian', nama: 'Ian', tugas: 'Design - Design kebutuhan', ruang: 'focus', warna: '#3a86ff', x: 3.6, z: -1.2 },
  { key: 'jojo', nama: 'Jojo', tugas: 'Analys - Analis kebutuhan', ruang: 'kerja', warna: '#ff5d8f', x: 5.4, z: 0.8 },
];

/** Jam kantor: di luar jadwal, agen "siap menerima perintah" (atau ngopi, lihat papan, ngobrol). */
export const JADWAL: { agen: string[] | '*'; mulai: string; menit: number; hari: number[]; aktivitas: Aktivitas; label: string }[] = [
  { agen: ['faisal'], mulai: '07:32', menit: 25, hari: [1, 2, 3, 4, 5], aktivitas: 'kerja', label: 'merapikan email pagi…' },
  { agen: ['faisal'], mulai: '07:57', menit: 30, hari: [1, 2, 3, 4, 5], aktivitas: 'kerja', label: 'radar tender…' },
  { agen: ['ina'], mulai: '08:05', menit: 30, hari: [1, 2, 3, 4, 5], aktivitas: 'kerja', label: 'cari calon klien…' },
  { agen: ['budi'], mulai: '08:12', menit: 30, hari: [1, 2, 3, 4, 5], aktivitas: 'kerja', label: 'riset pasar…' },
  { agen: ['faisal'], mulai: '08:18', menit: 30, hari: [1, 2, 3, 4, 5], aktivitas: 'kerja', label: 'menyisir email lama…' },
  { agen: ['*'], mulai: '15:42', menit: 25, hari: [1, 2, 3, 4, 5], aktivitas: 'laporan', label: 'menulis laporan harian…' },
  { agen: ['*'], mulai: '20:00', menit: 120, hari: [1, 2, 3, 4, 5, 6, 7], aktivitas: 'belajar', label: 'belajar malam…' },
];

export const JAM_KANTOR = { buka: '00:00', tutup: '23:59' };

export interface Laporan {
  /** Ringkasan hari ini (gelembung di atas kepala). */
  ringkasan?: string;
  /** Butir yang menunggu keputusanmu (tanda "!" dan Mission Board). */
  menunggu?: string[];
  /** Butir mendesak (mejanya berkedip). */
  mendesak?: string[];
  /** Angka hari ini (Mission Board). Jangan isi nominal uang kalau videonya mau dibagikan. */
  angka?: { label: string; nilai: string }[];
}

/**
 * Laporan hari ini per agen. Ini data contoh; untuk data asli, isi dari API/JSON agenmu (lihat README, "Sambungkan agen
 * asli").
 */
export const LAPORAN: Record<string, Laporan> = laporanAgen as unknown as Record<string, Laporan>;
export const LAPORAN_WEEKLY: Record<string, Laporan> = laporanWeekly as Record<string, Laporan>;
export const LAPORAN_MONTHLY: Record<string, Laporan> = laporanMonthly as Record<string, Laporan>;
export type Periode = 'daily' | 'weekly' | 'monthly';
export const getLaporan = (periode: Periode): Record<string, Laporan> => periode === 'weekly' ? LAPORAN_WEEKLY : periode === 'monthly' ? LAPORAN_MONTHLY : LAPORAN;

/** Timelapse: satu hari dalam tiga babak (detik = lama tiap babak di video). */
export const BABAK = [
  { dari: '07:28', sampai: '08:44', detik: 12, judul: 'Pagi · radar & email' },
  { dari: '15:36', sampai: '16:10', detik: 9, judul: 'Sore · laporan harian' },
  { dari: '19:52', sampai: '20:26', detik: 9, judul: 'Malam · belajar' },
];
