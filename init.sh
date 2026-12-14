#!/usr/bin/env bash
# Check every channel, rebuild liste.m3u and RAPOR.md, and publish if anything changed.
set -euo pipefail
cd "$(dirname "$0")"
git pull -q --rebase --autostash
python3 kontrol.py
git add liste.m3u RAPOR.md
git diff --cached --quiet || { git commit -qm "Kontrol: $(sed -n 3p RAPOR.md)"; git push -q; echo "Yüklendi."; }
