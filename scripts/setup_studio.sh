#!/usr/bin/env bash
# Studio production tools for a fresh cloud container (run after scripts/setup.sh).
# Free/open-source only. Installs into the container, never into the repo. Re-runnable.
# Measured on 2026-11-30: about 3-4 minutes on a fresh container, most of it torch-free pip + Blender download.
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TOOLS=/opt/studio-tools
BLENDER_VERSION=5.3.0
mkdir -p "$TOOLS"

echo "== apt: espeak-ng (Kokoro phonemes), Mesa EGL"
(apt-get install -y -q espeak-ng libegl1 libgl1-mesa-dri >/dev/null 2>&1 || (apt-get update -q >/dev/null 2>&1 && apt-get install -y -q espeak-ng libegl1 libgl1-mesa-dri >/dev/null 2>&1)) && echo ok || echo "apt failed (Kokoro may still work through espeakng-loader)"

echo "== pip: kokoro-onnx (TTS), faster-whisper (timings), gradio_client (HF Spaces), pyyaml, soundfile"
# Note: the 'kokoro' torch package fails to build on Python 3.13 here; kokoro-onnx is what hyperframes tts uses.
pip install -q kokoro-onnx soundfile faster-whisper gradio_client pyyaml 2>&1 | grep -v -i "warning" | tail -3

echo "== Blender $BLENDER_VERSION (portable, CPU/Cycles)"
if [ ! -x "$TOOLS/blender-$BLENDER_VERSION-linux-x64/blender" ]; then
  (cd "$TOOLS" && curl -s -O "https://download.blender.org/release/Blender${BLENDER_VERSION%.*}/blender-$BLENDER_VERSION-linux-x64.tar.xz" \
     && tar xf "blender-$BLENDER_VERSION-linux-x64.tar.xz" && rm -f "blender-$BLENDER_VERSION-linux-x64.tar.xz")
fi
ln -sf "$TOOLS/blender-$BLENDER_VERSION-linux-x64/blender" /usr/local/bin/blender 2>/dev/null
blender --version 2>/dev/null | head -1 || echo "blender missing"

echo "== HyperFrames CLI (fetched by the skill launcher on first use)"
node "$ROOT/.claude/skills/hyperframes/scripts/plugin-cli.mjs" --cli-version latest --version 2>/dev/null | tail -1 || echo "hyperframes launcher failed"

echo "== checks"
ffmpeg -version | head -1
python3 -c "import kokoro_onnx, faster_whisper, yaml; print('python libs ok')"
python3 "$ROOT/studio/scripts/validate_storyboard.py" "$ROOT/studio/tests/2026-11-30/fixtures/storyboard_ok.yaml" >/dev/null && echo "storyboard validator ok"
python3 "$ROOT/studio/tests/test_studio.py" && echo "studio tests ok"
