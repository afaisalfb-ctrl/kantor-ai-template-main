#!/bin/bash
echo "=== 5173 VIRTUAL OFFICE ==="
ls -lh src/laporan.json | awk '{print "File:", $9, "| Update:", $6, $7, $8}'
python3 -c "import json; d=json.load(open('src/laporan.json')); print('\n'.join([f\"{k}: {v['ringkasan']}\" for k,v in d.items()]))"
echo ""
echo "=== 5174 IT-V2 HERMES ==="
ls -lh /Users/a.faisal/.hermes/team-office-web/it-dashboard-public/laporan.json | awk '{print "File: 5174 laporan.json | Update:", $6, $7, $8}'
python3 -c "import json; d=json.load(open('/Users/a.faisal/.hermes/team-office-web/it-dashboard-public/laporan.json')); print(f\"Updated: {d.get('updated_at')} | Total: {d['dashboard']['total']} | Done: {d['dashboard']['done']} | Source: {d.get('source')}\")"
echo ""
echo "=== 9130 JIRA LIVE ==="
curl -s --max-time 3 http://127.0.0.1:9130/api/team-status | python3 -c "import json,sys; d=json.load(sys.stdin); print(f\"9130 HIDUP - {len(d.get('teams',[]))} tim\")" || echo "9130 MATI"
echo ""
echo "=== AUTO-SYNC 5173 ==="
launchctl list | grep kantor.sync-laporan || echo "Auto-sync BELUM jalan"
