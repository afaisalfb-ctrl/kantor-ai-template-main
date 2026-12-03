# Kantor AI 3D - IT Dashboard Live (Sync 5173-5174)

Kantor isometrik 3D untuk agen AI + dashboard IT live yang nyambung ke Jira.

Tiap agen duduk di mejanya, ngetik pas jam tugas, nulis laporan sore, belajar malem, dan pas santai ngopi / liat Mission Board / ngobrol di sofa. Ada gelembung ringkasan, tanda "!" buat yang nunggu keputusan, meja berkedip buat yang mendesak, dan timelapse 1 hari kerja yang bisa direkam jadi video reels.

Dibuat dengan React + Three.js (bentuk sederhana, tanpa model 3D, jadi ringan di HP).

Fork dari template Kantor AI by Maliki Saputra. Versi ini ditambah IT Kanban Live + sync Jira 2 arah port 5173-5174.

## Demo Cepat

Butuh Node.js 20+.

    npm install
    npm run dev

Buka http://localhost:5173

- / = Kantor dengan jam sekarang
- /?jam=08.10 = Kantor di jam tertentu
- /?timelapse=1 = 1 hari kerja dalam 30 detik
- /?libur=1 = Ikuti akhir pekan sungguhan
- /?gaya=clay = Ganti gaya 3D sekali buka

## IT Dashboard Live (5173 + 5174)

- Port 5173 = index.html + it-kanban-live.js = Kantor 3D + Kanban IT Live
- Port 5174 = it-v2.html = Versi IT v2
- sync-5174-to-5173.py = Script sync Jira 5174 ke 5173

Jalankan bareng di 2 terminal:

    Terminal 1: npm run dev
    Terminal 2: npm run dev -- --port 5174

Data live dibaca dari laporan.json dan public/laporan.json. Jangan commit data rahasia / nominal uang kalau repo-nya public.

## Ubah Jadi Kantormu

Semua ada di src/config.ts:

- KANTOR: nama dan subjudul di pojok kiri atas
- RUANGAN: 3 ruangan, label, warna lantai dan karpet
- AGEN: nama, tugas, ruangan, warna baju, posisi meja
- JADWAL: jam tugas tiap agen (WIB)
- LAPORAN: ringkasan, butir menunggu, butir mendesak, angka hari ini
- BABAK: 3 babak timelapse

## Ganti Gaya 3D

17 gaya di src/gaya/. Cara pilih:
- Default: GAYA di src/config.ts
- Sekali buka: /?gaya=menara&timelapse=1
- Di layar: tombol Gaya pojok kanan bawah
- Rekam: npm run rekam -- out.mp4 --gaya toko

## Sambungkan Agen Asli

Laporan agen dibaca dari src/laporan.json. Kuncinya sama dengan key di AGEN, isinya ringkasan, menunggu, mendesak, dan angka. Suruh agenmu nulis laporannya ke file ini tiap sore.

## Perintah Lain

    npm test
    npm run build
    npm run rekam -- kantor-ai.mp4

## Struktur Folder

- src/ = React + Three.js, config.ts, gaya/
- public/ = avatar, laporan.json buat web
- it-kanban-live.js = kanban IT live
- it-v2.html = dashboard IT v2
- scripts/ = rekam.mjs, test.mjs
- sync-5174-to-5173.py = sync Jira
- skill/ = skill kantor-ai-3-agen buat Claude Code

## Lisensi

MIT. Bebas dipakai, diubah, dibagikan.

Kredit: Template oleh Maliki Saputra (@malikisaputra) - https://malikisaputra.biz.id
