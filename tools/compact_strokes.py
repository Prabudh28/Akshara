import json, sys, math
raw = json.load(open(sys.argv[1], encoding="utf-8"))
def rdp(pts, eps):
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]
    dx, dy = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx, dy) or 1e-9
    dmax, idx = 0, 0
    for i in range(1, len(pts)-1):
        p = pts[i]
        d = abs(dy*p[0] - dx*p[1] + b[0]*a[1] - b[1]*a[0]) / L if math.hypot(dx,dy) else math.hypot(p[0]-a[0], p[1]-a[1])
        if d > dmax: dmax, idx = d, i
    if dmax > eps: return rdp(pts[:idx+1], eps)[:-1] + rdp(pts[idx:], eps)
    return [a, b]
order = [k for s in ("svara","vyanjana","ankigalu") for k in sorted((k for k in raw if k.startswith(s+"-")), key=lambda k:int(k.split("-")[1]))]
out, dropped, npts = {}, [], 0
for k in order:
    d = raw[k]; strokes = []
    for st in json.loads(d["strokesJson"]):
        xy = [[p[0], p[1]] for p in st]
        # collapse repeated points
        xy = [p for i,p in enumerate(xy) if i==0 or p != xy[i-1]]
        if len(xy) < 2: dropped.append(d["ch"]); continue
        s = rdp(xy, 3); npts += len(s); strokes.append(s)
    out[d["ch"]] = strokes
txt = json.dumps(out, ensure_ascii=False, separators=(",",":"))
open(sys.argv[2], "w", encoding="utf-8").write(txt)
print(len(out), "letters", npts, "points", len(txt.encode()), "bytes; dropped single-point strokes in:", dropped)
print({ch: len(s) for ch, s in out.items()})
