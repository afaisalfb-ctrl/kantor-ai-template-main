#!/bin/bash
echo "Edit data/issues.json lalu Enter..."
open -a TextEdit data/issues.json
read -p "Sudah disimpan? (y) " y
git add data/
git commit -m "data: update issues $(date +%Y-%m-%d)"
git push origin main
echo "Data ter-update + ter-push!"
