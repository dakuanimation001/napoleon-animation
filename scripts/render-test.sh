#!/usr/bin/env bash
# Narrate, check and render the 10-second test to napoleon/output/.
set -euo pipefail
cd "$(dirname "$0")/.."
. .venv/bin/activate
python tools/tts.py napoleon/script/test-narration.txt napoleon/audio/test-narration.wav bm_george 0.95
cd napoleon
../node_modules/.bin/hyperframes check
../node_modules/.bin/hyperframes render -o output/napoleon-test-10s.mp4 --fps 30 --quality delivery
