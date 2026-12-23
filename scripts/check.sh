#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy
python -m pytest -q
node --test tests/site/*.test.mjs
bash tools/build-web.sh
