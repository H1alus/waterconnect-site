"""Story layer PNG -> flat Material-style SVG: materials by hue, three tones each, white highlights, elevation shadow.
Usage: python3 tools/story_material.py <layer.png> <out.svg>"""
import sys, re, colorsys, numpy as np
from PIL import Image
from story_vec import srgb2lab, boxsum, kmeans, cc, fill_small, trace, smooth_simplify, pathd
src, out = sys.argv[1:3]
flat_water = 'water' in src  # water sits on the land: no elevation shadow
F = {'grass':['#689f38','#8bc34a','#aed581'], 'sand':['#ff8a65','#ffab91','#ffccbc'],
     'cliff':['#795548','#a1887f','#bcaaa4'], 'rock':['#78909c','#b0bec5','#eceff1'],
     'water':['#0288d1','#29b6f6','#81d4fa'], 'leaf':['#388e3c','#4caf50','#81c784'],
     'trunk':['#5d4037','#795548','#a1887f'], 'red':['#d32f2f','#f44336','#e57373'],
     'yellow':['#fbc02d','#ffeb3b','#fff59d'], 'pink':['#c2185b','#e91e63','#f48fb1'], 'white':['#e0e0e0','#f5f5f5','#ffffff']}
def fam(rgb):
    h,l,s = colorsys.rgb_to_hls(*(rgb/255)); d=h*360
    if s < .2: return 'white' if l > .75 else 'rock'
    if 190 < d < 250: return 'water'
    if 300 < d or d < 12: return 'pink' if l > .6 else 'red'
    if 90 <= d <= 190: return 'leaf'
    if 33 <= d < 90: return 'yellow' if s > .7 and l > .55 else 'grass'
    return 'sand' if l > .55 else 'cliff'
def mode(c, v, K, r):
    cnt = np.stack([boxsum((c == k).astype(np.float32), r) for k in range(K)], -1); return np.where(v, cnt.argmax(-1), -1)
im = np.asarray(Image.open(src).convert('RGBA')).astype(float); H, W = im.shape[:2]
rgb = im[..., :3]; v = im[..., 3] > 127; vf = v.astype(float)
bl = lambda r: np.stack([boxsum(rgb[..., j] * vf, r) for j in range(3)], -1) / np.maximum(boxsum(vf, r), 1)[..., None]
names = ['sand', 'cliff', 'grass', 'leaf', 'water', 'rock', 'red', 'pink', 'yellow', 'white']
B = bl(7); flat_ = B[v]
r_, g_, b_ = [B[..., i] / 255 for i in range(3)]
mx, mn = np.maximum(np.maximum(r_, g_), b_), np.minimum(np.minimum(r_, g_), b_)
l_ = (mx + mn) / 2; dd = np.maximum(mx - mn, 1e-6); s_ = np.where(l_ > .5, dd / np.maximum(2 - mx - mn, 1e-6), dd / np.maximum(mx + mn, 1e-6))
hh = np.where(mx == r_, ((g_ - b_) / dd) % 6, np.where(mx == g_, (b_ - r_) / dd + 2, (r_ - g_) / dd + 4)) * 60
cl = np.full((H, W), 2, np.int32)                                   # grass
cl[(hh < 33) & (l_ > .5)] = 0                                       # sand
cl[(hh < 33) & (l_ <= .5)] = 1                                      # cliff
cl[(hh >= 90) & (hh <= 190)] = 3; cl[(hh > 190) & (hh < 250)] = 4
cl[s_ < .2] = 5; cl[(s_ < .2) & (l_ > .8)] = 9
cl[(hh >= 300) | (hh < 12) & (s_ > .45)] = 6
cl[((hh >= 300) | (hh < 12)) & (s_ > .45) & (l_ > .6)] = 7
cl[(hh >= 40) & (hh < 70) & (s_ > .7) & (l_ > .55)] = 8
cl[~v] = -1; K = 10
c = mode(cl, v, K, 5); c = mode(c, v, K, 9); c = mode(c, v, K, 5)
L = srgb2lab(bl(9))[..., 0]
paths = []
famof = {k: names[k] for k in range(K) if (c == k).sum() > 50}
order = ['sand', 'cliff', 'grass', 'leaf', 'water', 'rock', 'red', 'pink', 'yellow', 'white']
def tone(rgb0, dl, ds=0.08):
    h, l, s_ = colorsys.rgb_to_hls(*(rgb0 / 255)); l = min(max(l + dl, 0), 1); s_ = min(s_ + ds, 1)
    return '#%02x%02x%02x' % tuple(int(round(x * 255)) for x in colorsys.hls_to_rgb(h, l, s_))
for fname in sorted(set(famof.values()), key=lambda f: -sum((c == k).sum() for k, ff in famof.items() if ff == f)):
    M = np.isin(c, [k for k, ff in famof.items() if ff == fname])
    M = mode(M.astype(np.int32), v, 2, 4) == 1
    base = rgb[M].mean(0); f = [tone(base, -.09), tone(base, 0), tone(base, .1)]
    if fname == 'rock': f = ['#9e9e9e', '#bdbdbd', '#e0e0e0']
    print(fname, base.round(), f)
    q = np.percentile(L[M], [35, 80]); band = np.digitize(L, q)
    for b in range(3):
        mask = M & (band >= b)
        if b: mask = mode(mask.astype(np.int32), M, 2, 6) == 1
        if mask.sum() < 40: continue
        d = pathd([smooth_simplify(l, 3.0, 0.6) for l in trace(np.pad(mask, 1), -1, -1) if len(l) > 12])
        paths.append('<path d="%s" fill="%s"%s/>' % (d, f[b], ' stroke="%s" stroke-width="3"' % f[b] if b == 0 else ''))
clip = '<clipPath id="sil"><path d="%s"/></clipPath>' % pathd([smooth_simplify(l, 1.6, .4) for l in trace(np.pad(v, 1), -1, -1) if len(l) > 12])
# glossy Material highlights: the brightest spots of the original as soft white blobs
Lr = srgb2lab(rgb)[..., 0]; Ls = srgb2lab(bl(14))[..., 0]
spot = v & (Lr - Ls > 10) & (Lr > 72); spot = mode(spot.astype(np.int32), v, 2, 1) == 1
hd = pathd([smooth_simplify(l, 1.5, .4) for l in trace(np.pad(spot, 1), -1, -1) if len(l) > 20])
sh = '<filter id="el" x="-5%" y="-5%" width="110%" height="115%"><feGaussianBlur in="SourceAlpha" stdDeviation="8"/><feOffset dy="6" result="o"/><feComponentTransfer in="o" result="s"><feFuncA type="linear" slope=".25"/></feComponentTransfer><feMerge><feMergeNode in="s"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d"><defs>%s%s</defs><g%s><g clip-path="url(#sil)">%s<path d="%s" fill="#fff" opacity=".7"/></g></g></svg>' % (W, H, W, H, clip, sh, '' if flat_water else ' filter="url(#el)"', ''.join(paths), hd)
open(out, 'w').write(svg); print(out, len(svg))
