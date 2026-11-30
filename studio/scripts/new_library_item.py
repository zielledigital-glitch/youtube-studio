#!/usr/bin/env python3
"""Create a library entry from its template: character, environment, voice, style, reference.
Usage: new_library_item.py <kind> <id> [--title "..."]
Ids are kebab-case and never reuse another creator's names or characters.
"""
import argparse, os, re, sys, datetime as dt
ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "library")
KIND = {"character": "characters", "environment": "environments", "voice": "voices", "style": "styles", "reference": "references"}
ap = argparse.ArgumentParser(); ap.add_argument("kind", choices=KIND); ap.add_argument("id"); ap.add_argument("--title", default="")
a = ap.parse_args()
if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a.id): sys.exit("id must be kebab-case")
d = os.path.join(ROOT, KIND[a.kind], a.id)
if os.path.exists(d): sys.exit(f"{d} exists")
os.makedirs(d)
tpl = open(os.path.join(ROOT, KIND[a.kind], "TEMPLATE.md"), encoding="utf-8").read()
name = {"character": "sheet.md", "environment": "sheet.md", "voice": "voice.md", "style": "style.md", "reference": "notes.md"}[a.kind]
open(os.path.join(d, name), "w", encoding="utf-8").write(
    tpl.replace("{{id}}", a.id).replace("{{title}}", a.title or a.id).replace("{{date}}", dt.date.today().isoformat()))
print(f"created {os.path.join(d, name)}")
