#!/usr/bin/env bash
# One-time setup: Python packages and the Kokoro voice model (~350 MB, not stored in git).
set -euo pipefail
cd "$(dirname "$0")"
pip install kokoro-onnx soundfile
mkdir -p models
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -f "models/$f" ] || curl -fL -o "models/$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
done
echo "Also needed: ffmpeg, Node.js with Playwright + Chromium, and the Inter / JetBrains Mono fonts."
