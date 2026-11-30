#!/usr/bin/env bash
# Installs the free research tools if missing and upgrades yt-dlp. Run it by hand at the start of
# a session: bash scripts/setup.sh
# Idempotent. Never touches credentials.
set -u
cd "$(dirname "$0")/.." || exit 1
PIP="python3 -m pip install -q --disable-pip-version-check"
$PIP -U -r requirements.txt || $PIP --user -U -r requirements.txt || {
  echo "setup: install failed - run: pip install -r requirements.txt"; exit 1; }
echo "yt-dlp $(yt-dlp --version)"
python3 -c 'import importlib.metadata as m; print("pytrends", m.version("pytrends")); print("pillow", m.version("pillow"))'
python3 .claude/skills/youtube-niche-finder-free/tests/test_gates.py
