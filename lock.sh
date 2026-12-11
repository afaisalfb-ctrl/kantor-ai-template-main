#!/bin/bash
chmod 444 *.html
chmod 644 data/*
git add .
git commit -m "feat: update script $(date +%Y-%m-%d)" || echo "Tidak ada perubahan"
echo "Script TERKUNCI lagi"
