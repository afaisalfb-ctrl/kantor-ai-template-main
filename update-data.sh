#!/bin/bash
BR="data-$(date +%Y%m%d-%H%M%S)"
git checkout -b $BR
open -a TextEdit data/issues.json
read -p "Sudah disimpan? (y) " y
git add data/
git commit -m "data: update issues $(date +%Y-%m-%d)"
git push origin $BR
gh pr create --title "data: update issues" --body "update via update-data.sh" --base main --head $BR
gh pr merge --merge
git checkout main
git pull origin main
echo "Data ter-update + ter-push via PR!"
