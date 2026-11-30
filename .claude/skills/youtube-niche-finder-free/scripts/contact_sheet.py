#!/usr/bin/env python3
"""contact_sheet.py - download video thumbnails (public i.ytimg.com) and tile them, so they can be
SEEN before judging format, faceless-ness, AI look or kid appeal.

    python3 contact_sheet.py ID1 ID2 ID3 ... -o sheet.png
    python3 contact_sheet.py --profiles profiles.json -o sheet.png   # top outlier of each channel

Needs Pillow. A thumbnail that fails to download is listed, never described unseen.
"""
import argparse, io, json, sys, urllib.request

def fetch(vid):
    try:
        with urllib.request.urlopen(f"https://i.ytimg.com/vi/{vid}/mqdefault.jpg", timeout=20) as r:
            return r.read()
    except Exception as e:
        print(f"  thumbnail failed: {vid} ({e})", file=sys.stderr)
        return None

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--profiles")
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("-o", "--out", default="sheet.png")
    a = ap.parse_args()
    from PIL import Image
    ids = list(a.ids)
    if a.profiles:
        ids += [p["outliers"][0]["id"] for p in json.load(open(a.profiles)) if p.get("outliers")]
    imgs = [(i, b) for i in ids if (b := fetch(i))]
    if not imgs:
        sys.exit("no thumbnails downloaded")
    rows = (len(imgs) + a.cols - 1) // a.cols
    sheet = Image.new("RGB", (320 * a.cols, 180 * rows), "white")
    for k, (_, b) in enumerate(imgs):
        im = Image.open(io.BytesIO(b)).convert("RGB").resize((320, 180))
        sheet.paste(im, (320 * (k % a.cols), 180 * (k // a.cols)))
    sheet.save(a.out)
    print(f"  {len(imgs)}/{len(ids)} thumbnails -> {a.out} (order: {', '.join(i for i, _ in imgs)})")

if __name__ == "__main__":
    main()
