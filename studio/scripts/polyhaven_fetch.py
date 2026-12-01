#!/usr/bin/env python3
"""Download CC0 assets from Poly Haven (models as glTF, textures as PBR maps, HDRIs) into a cache.

All Poly Haven assets are CC0 (https://polyhaven.com/license): commercial use, no attribution required
(credit is appreciated). Files go to a cache outside the repo; the asset list used by a scene is
recorded in the episode/test manifest so it can be re-fetched.

Usage: polyhaven_fetch.py model <id> [--res 1k] | texture <id> [--res 2k] | hdri <id> [--res 2k]  [--dest DIR]
Prints the local path of the main file (.gltf, folder of maps, or .hdr).
"""
import argparse, json, os, urllib.request

def get(url): return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "studio-asset-fetch"}), timeout=60).read()

def save(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 0: return path
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "wb").write(get(url)); return path

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("kind", choices=["model", "texture", "hdri"]); ap.add_argument("id")
    ap.add_argument("--res", default=None); ap.add_argument("--dest", default="/opt/studio-tools/polyhaven")
    a = ap.parse_args()
    files = json.loads(get(f"https://api.polyhaven.com/files/{a.id}"))
    d = os.path.join(a.dest, a.kind, a.id)
    if a.kind == "model":
        g = files["gltf"][a.res or "1k"]["gltf"]
        main = save(g["url"], os.path.join(d, os.path.basename(g["url"])))
        for rel, inc in g.get("include", {}).items(): save(inc["url"], os.path.join(d, rel))
        print(main)
    elif a.kind == "texture":
        res = a.res or "2k"
        for m in ("Diffuse", "nor_gl", "Rough", "Displacement", "AO"):
            if m in files and res in files[m]:
                f = files[m][res].get("jpg") or files[m][res].get("png")
                save(f["url"], os.path.join(d, f"{m}.{f['url'].rsplit('.', 1)[1]}"))
        print(d)
    else:
        f = files["hdri"][a.res or "2k"]["hdr"]; print(save(f["url"], os.path.join(d, f"{a.id}.hdr")))

if __name__ == "__main__": main()
