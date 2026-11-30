"""Shared helpers. Standard library only, plus yt-dlp on PATH."""
import base64, json, statistics, subprocess, sys, time

FORBIDDEN_TUBELAB = ("search_channels", "search_outliers", "search_related_channels",
                     "search_related_outliers", "search_trending_formats")

def _varint(n):
    out = bytearray()
    while True:
        b = n & 0x7F; n >>= 7
        out.append(b | (0x80 if n else 0))
        if not n: return bytes(out)

def search_sp(sort=None, date=None, kind="video", duration=None):
    """Build YouTube's search filter param (sp). sort: relevance|date|views.
    date: hour|today|week|month|year. duration: short(<4m)|medium(4-20m)|long(>20m)."""
    sorts = {"relevance": 0, "date": 2, "views": 3}
    dates = {"hour": 1, "today": 2, "week": 3, "month": 4, "year": 5}
    durs = {"short": 1, "long": 2, "medium": 3}
    f = b""
    if date: f += b"\x08" + _varint(dates[date])
    if kind == "video": f += b"\x10\x01"
    if duration: f += b"\x18" + _varint(durs[duration])
    msg = b""
    if sort and sorts[sort]: msg += b"\x08" + _varint(sorts[sort])
    if f: msg += b"\x12" + _varint(len(f)) + f
    return base64.urlsafe_b64encode(msg).decode() if msg else ""

def ytdlp_json(url, extra=(), timeout=180, retries=2):
    """Run yt-dlp in metadata-only mode. Never downloads media."""
    cmd = ["yt-dlp", "--skip-download", "--no-warnings", "-J", *extra, url]
    for i in range(retries + 1):
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
            if p.returncode == 0 and p.stdout.strip():
                return json.loads(p.stdout)
            err = p.stderr.strip().splitlines()[-1:] or ["no output"]
        except subprocess.TimeoutExpired:
            err = ["timeout"]
        if i < retries: time.sleep(3 * (i + 1))
    print(f"  yt-dlp failed on {url}: {err[0]}", file=sys.stderr)
    return None

def median(xs):
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else None

def load(path):
    with open(path) as f: return json.load(f)

def dump(obj, path):
    with open(path, "w") as f: json.dump(obj, f, indent=1, ensure_ascii=False)
