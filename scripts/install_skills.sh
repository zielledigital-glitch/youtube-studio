#!/usr/bin/env bash
# Install (or re-install) the third-party production skills into .claude/skills/.
# Pinned commits so every session gets the same files. Bump a pin on purpose, never silently.
# Skills are plain files: this copies them, it does not run anything from them.
# Licenses: hyperframes Apache-2.0; remotion-dev/skills has no LICENSE file (it mirrors packages/skills of
# the Remotion monorepo, Remotion License; see studio/docs/SKILLS.md); generative-media-skills MIT.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DEST="$ROOT/.claude/skills"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

HF_REPO=heygen-com/hyperframes;              HF_SHA=0ccc108ce30717ff36e1ec2ec925a71de3112bc2
RM_REPO=remotion-dev/skills;                 RM_SHA=10b5cd071dbddba63e0cf14f651a0dea529eae53
GM_REPO=calesthio/generative-media-skills;   GM_SHA=8c85352d5d75d4dcbe58480bd138e37b9742bab1

fetch() { # repo sha dir
  git init -q "$3" && git -C "$3" remote add origin "https://github.com/$1.git"
  git -C "$3" fetch -q --depth 1 origin "$2" && git -C "$3" checkout -q FETCH_HEAD
}
fetch $HF_REPO $HF_SHA "$TMP/hf"
fetch $RM_REPO $RM_SHA "$TMP/rm"
fetch $GM_REPO $GM_SHA "$TMP/gm"

copy() { # src_dir name license_file origin
  rm -rf "$DEST/$2"; cp -r "$1" "$DEST/$2"
  cp "$3" "$DEST/$2/LICENSE.upstream"
  printf 'origin: %s\ninstalled_by: scripts/install_skills.sh\n' "$4" > "$DEST/$2/UPSTREAM.txt"
}

# HyperFrames: HTML -> video renderer, motion, captions, registry blocks, reverse-engineering.
for s in hyperframes hyperframes-cli hyperframes-registry media-use reverse-any-video style-sampling remotion-to-hyperframes; do
  copy "$TMP/hf/skills/$s" "$s" "$TMP/hf/LICENSE" "$HF_REPO@$HF_SHA skills/$s"
done
# HyperFrames repo-internal motion/transition/caption doctrine (not in their default set).
for s in motion-doctrine seam-craft cut-the-curve captions-overlay; do
  copy "$TMP/hf/.claude/skills/$s" "$s" "$TMP/hf/LICENSE" "$HF_REPO@$HF_SHA .claude/skills/$s"
done

# Remotion: React -> video. Router + the parts we use.
RM_LIC="$TMP/rm/LICENSE"; [ -f "$RM_LIC" ] || { RM_LIC="$TMP/rm/LICENSE.note"; echo "remotion-dev/skills had no LICENSE file at $RM_SHA; see https://www.remotion.dev/docs/license" > "$RM_LIC"; }
for s in remotion-best-practices remotion-markup remotion-captions remotion-create remotion-render remotion-docs remotion-elements remotion-maps remotion-studio remotion-multimedia remotion-interactivity remotion-license; do
  copy "$TMP/rm/skills/$s" "$s" "$RM_LIC" "$RM_REPO@$RM_SHA skills/$s"
done

# generative-media-skills: craft + open-model providers. Published form only (no EVAL.md / tests),
# as their repository contract says.
GM_SKILLS="2d-character-rig-animation character-design-continuity cinematic-shot-direction lighting-direction
performance-direction precise-video-description production-design-direction storyboard-previsualization
visual-style-direction asset-continuity-management generated-media-qa media-provenance-rights media-qc-delivery
reference-media-analysis color-grading-finishing editing-montage motion-graphics-direction title-kinetic-typography
vfx-compositing comfyui-media-workflows ffmpeg-media-finishing hyperframes-video-composition
remotion-video-composition threejs-scene-composition audio-mixing-mastering captions-media-accessibility
sound-design-foley music-supervision-scoring video-to-audio-foley 3d-asset-production anime-animation-production
cinematic-trailer-production social-short-production documentary-montage-production alibaba-wan-video ltx-2-video
tencent-hunyuanvideo kokoro-tts ace-step qwen3-tts resemble-chatterbox tencent-hunyuan3d black-forest-labs-flux
video-generation-gateways image-generation-gateways"
for s in $GM_SKILLS; do
  src="$(find "$TMP/gm/skills" -type d -name "$s" | head -1)"
  [ -n "$src" ] || { echo "missing $s" >&2; exit 1; }
  rm -rf "$DEST/$s"
  python3 "$TMP/gm/tools/package_skill.py" "$src" "$DEST/$s" >/dev/null
  cp "$TMP/gm/LICENSE" "$DEST/$s/LICENSE.upstream"
  printf 'origin: %s\ninstalled_by: scripts/install_skills.sh\n' "$GM_REPO@$GM_SHA ${src#$TMP/gm/}" > "$DEST/$s/UPSTREAM.txt"
done
echo "installed into $DEST: $(ls "$DEST" | wc -l) skill folders in total"
