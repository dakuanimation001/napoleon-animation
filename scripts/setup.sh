#!/usr/bin/env bash
# One-shot setup for the cloud workspace. Models are downloaded, never committed.
set -euo pipefail
cd "$(dirname "$0")/.."

npm install
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt

mkdir -p models
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -f "models/$f" ] || curl -sL --fail -o "models/$f" "$B/$f"
done
# GSAP is vendored in napoleon/vendor because the cloud network blocks CDNs.
echo "Setup complete."
