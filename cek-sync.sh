#!/bin/bash
echo "=== 5173 VIRTUAL OFFICE ==="
ls -lh src/laporan.json | awk '{print "File:", $9, "| Update:", $6, $7, $8}'
python3 -c "import json; d=json.load(open('src/laporan.json')); print('\n'.join([f\"{k}: {v['ringkasan']}\" for k,v in d.items()]))"
echo ""
echo "=== 5174 IT-V2 HERMES (SUMBER REAL) ==="
ls -lh /Users/a.faisal/.hermes/team-office-web/it-dashboard-public/laporan.json | awk '{print "File: 5174 laporan.json | Update:", $6, $7, $8}'
python3 -c "import json; d=json.load(open('/Users/a.faisal/.hermes/team-office-web/it-dashboard-public/laporan.json')); print(f\"Updated: {d.get('updated_at')} | Total: {d['dashboard']['total']} | Done: {d['dashboard']['done']} | Source: {d.get('source')}\")"
echo ""
echo "=== AUTO-SYNC 5174 -> 5173 (CRON 15 MENIT) ==="
crontab -l | grep sync-5174-to-5173 && echo "Auto-sync JALAN via cron" || echo "Auto-sync BELUM jalan"
tail -n 3 /tmp/sync-5173.log 2>/dev/null || echo "log sync belum ada"
