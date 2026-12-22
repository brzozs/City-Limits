#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python -m pygbag --build --ume_block 0 --width 800 --height 600 --title "City Limits" src/main.py
python tools/patch_pygbag_html.py src/build/web/index.html --width 800 --height 600
test -s src/build/web/index.html
test -s src/build/web/src.apk
