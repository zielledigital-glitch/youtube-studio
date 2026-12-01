#!/usr/bin/env bash
# Studio production tools for a fresh cloud container (run after scripts/setup.sh).
# Free/open-source only. Installs into the container, never into the repo. Re-runnable.
# Usage: bash scripts/setup_studio.sh [--3d]   (--3d adds MPFB, MakeHuman CC0 assets, CMU clips, Poly Haven assets)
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

if [ "${1:-}" = "--3d" ]; then
  echo "== Pipeline A 3D assets (MPFB extension GPL-3 tool; MakeHuman system assets CC0; CMU mocap; Poly Haven CC0)"
  mkdir -p "$TOOLS/dl" "$TOOLS/mocap"
  MPFB_URL="https://extensions.blender.org/download/sha256:c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad/add-on-mpfb-v2.0.18.zip"
  [ -f "$TOOLS/dl/mpfb.zip" ] || curl -s -L -o "$TOOLS/dl/mpfb.zip" "$MPFB_URL"
  echo "c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad  $TOOLS/dl/mpfb.zip" | sha256sum -c --quiet && \
    blender -b --command extension install-file -r user_default -e "$TOOLS/dl/mpfb.zip" >/dev/null 2>&1 && echo "mpfb installed"
  [ -f "$TOOLS/dl/sys.zip" ] || curl -s -L -o "$TOOLS/dl/sys.zip" "https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip"
  U="$HOME/.config/blender/${BLENDER_VERSION%.*}/extensions/.user/user_default/mpfb/data"; mkdir -p "$U" && unzip -q -o "$TOOLS/dl/sys.zip" -d "$U" && echo "makehuman CC0 assets ready"
  for c in 07_01 02_01; do [ -f "$TOOLS/mocap/$c.fbx" ] || curl -s -L -o "$TOOLS/mocap/$c.fbx" "https://huggingface.co/datasets/gbionics/cmu-fbx/resolve/main/animations/$c.fbx"; done
  for t in brick_wall_001 cobblestone_floor_001; do python3 "$ROOT/studio/scripts/polyhaven_fetch.py" texture $t >/dev/null; done
  for m in Barrel_01 cardboard_box_01 industrial_caged_sconce exterior_aircon_unit can_rusted Lantern_01 WetFloorSign_01; do python3 "$ROOT/studio/scripts/polyhaven_fetch.py" model $m >/dev/null; done
  for h in moonless_golf studio_small_09 kloofendal_48d_partly_cloudy_puresky; do python3 "$ROOT/studio/scripts/polyhaven_fetch.py" hdri $h >/dev/null; done
  echo "3D assets ready"
fi

echo "== checks"
ffmpeg -version | head -1
python3 -c "import kokoro_onnx, faster_whisper, yaml; print('python libs ok')"
python3 "$ROOT/studio/scripts/validate_storyboard.py" "$ROOT/studio/tests/2026-11-30/fixtures/storyboard_ok.yaml" >/dev/null && echo "storyboard validator ok"
python3 "$ROOT/studio/tests/test_studio.py" && echo "studio tests ok"
