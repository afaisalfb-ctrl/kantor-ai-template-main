# INFO BUAT LAPOR ERROR - COPY PASTE INI AJA

## 1. PROJECT
- Project: kantor-ai-template-main
- File Kesimpulan: KESIMPULAN-SYNC.md (udah LOCKED 2026-12-03 12:30 WIB)
- Port: 5173 = Kantor Virtual, 5174 = Dashboard IT

## 2. ALUR YANG SEHARUSNYA JALAN
Jira Live
  ↓ 5 menit - board_sync.py
5174/laporan.json (100 issue, 61 Done)
  ↓ 15 menit - sync-5174-to-5173.py
5173/src/laporan.json + laporan-weekly.json + laporan-monthly.json

## 3. CRON YANG SEHARUSNYA JALAN
- */5 * * * * board_sync.py -> 5174
- */15 * * * * sync-5174-to-5173.py -> 5173

## 4. DATA TERAKHIR YANG BENAR (2026-12-03 12:30)
- laporan.json: 100 issue, 61 Done (61.0%)
- laporan-weekly.json: 96 issue, 59 Done (61.5%)
- laporan-monthly.json: 100 issue, 61 Done (61.0%)

## 5. YANG ERROR (ISI PAS ERROR)
- Tanggal/Jam Error:
- Di Port Mana: 5173 / 5174 / Keduanya
- Apa Yang Dilakukan Terakhir:
- Pesan Error (copy dari terminal/browser):

PAsTE ERROR DISINI

- Screenshot (kalau ada):

## 6. CEK CEPAT (HASILNYA COPY JUGA)
Jalankan ini & paste hasilnya bareng laporan error:
```bash
ls -lh 5174/laporan.json src/laporan.json src/laporan-weekly.json src/laporan-monthly.json
cat src/laporan.json | head -20
crontab -l
ps aux | grep -E "board_sync|sync-5174" | grep -v grep
```
