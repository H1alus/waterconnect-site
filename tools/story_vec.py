"""Raster RGBA -> SVG of regions filled with fitted linear/radial gradients (no flat colour bands)."""
import sys, numpy as np
from PIL import Image

def srgb2lab(c):
    c = c / 255.0
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ M.T / np.array([0.9505, 1.0, 1.089])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)

def boxsum(a, r):
    s = np.pad(a, ((r + 1, r), (r + 1, r))).cumsum(0).cumsum(1)
    return s[2*r+1:, 2*r+1:] - s[:-2*r-1, 2*r+1:] - s[2*r+1:, :-2*r-1] + s[:-2*r-1, :-2*r-1]

def kmeans(X, K, it=20, seed=0):
    rng = np.random.default_rng(seed)
    S = X[rng.choice(len(X), min(60000, len(X)), replace=False)]
    C = S[rng.choice(len(S), K, replace=False)]
    for _ in range(it):
        d = ((S[:, None, :] - C[None]) ** 2).sum(-1); a = d.argmin(1)
        for k in range(K):
            if (a == k).any(): C[k] = S[a == k].mean(0)
    out = np.empty(len(X), np.int32)
    for i in range(0, len(X), 200000):
        out[i:i+200000] = ((X[i:i+200000, None, :] - C[None]) ** 2).sum(-1).argmin(1)
    return out

def cc(cls, valid):
    H, W = cls.shape
    ids = np.arange(H * W).reshape(H, W); ids[~valid] = -1
    big = H * W
    while True:
        old = ids.copy()
        for dy, dx in ((0, 1), (1, 0)):
            a = (slice(0, H - dy), slice(0, W - dx)); b = (slice(dy, H), slice(dx, W))
            same = valid[a] & valid[b] & (cls[a] == cls[b])
            m = np.minimum(ids[a], ids[b])
            ids[a] = np.where(same, m, ids[a]); ids[b] = np.where(same, m, ids[b])
        f = ids.ravel(); v = f >= 0
        for _ in range(4): f[v] = f[f[v]]
        if (ids == old).all(): break
    return ids

def fill_small(ids, valid, minsize):
    u, inv, cnt = np.unique(ids[valid], return_inverse=True, return_counts=True)
    small = np.zeros(ids.shape, bool); small[valid] = cnt[inv] < minsize
    ids = ids.copy(); ids[small] = -2
    H, W = ids.shape
    while (ids == -2).any():
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            sh = np.roll(ids, (dy, dx), (0, 1))
            m = (ids == -2) & (sh >= 0)
            ids[m] = sh[m]
    return ids

def fit(px, col, nstops):
    """best of linear / radial 1-D profile; returns (kind, params, stops, rmse)."""
    mu = px.mean(0); P = px - mu
    best = None
    def profile(t):
        lo, hi = np.percentile(t, 1), np.percentile(t, 99)
        if hi - lo < 1: return None
        n = int(np.clip((hi - lo) / 18, 2, nstops))
        edges = np.linspace(lo, hi, n + 1)
        b = np.clip(np.digitize(t, edges) - 1, 0, n - 1)
        cs = np.array([col[b == i].mean(0) if (b == i).any() else np.nan * np.ones(3) for i in range(n)])
        ok = ~np.isnan(cs[:, 0]); centers = (edges[:-1] + edges[1:]) / 2
        cs, centers = cs[ok], centers[ok]
        pred = np.stack([np.interp(t, centers, cs[:, j]) for j in range(3)], -1)
        return centers, cs, np.sqrt(((pred - col) ** 2).mean())
    # linear
    G, *_ = np.linalg.lstsq(P, col - col.mean(0), rcond=None)  # 2x3
    U, s, Vt = np.linalg.svd(G)
    for u in (U[:, 0], ):
        t = P @ u; r = profile(t)
        if r: best = ('lin', (mu, u), r[0], r[1], r[2])
    # radial: coarse search of centre
    lo, hi = px.min(0), px.max(0)
    span = np.maximum(hi - lo, 1)
    for gx in np.linspace(-0.2, 1.2, 8):
        for gy in np.linspace(-0.2, 1.2, 8):
            c = lo + span * np.array([gx, gy])
            t = np.sqrt(((px - c) ** 2).sum(1)); r = profile(t)
            if r and (best is None or r[2] < best[4] * 0.92):
                best = ('rad', c, r[0], r[1], r[2])
    flat = np.sqrt(((col - col.mean(0)) ** 2).mean())
    if best is None or flat < 3.0: return ('flat', None, None, col.mean(0)[None], flat)
    return best

def split2(px, col):
    X = np.concatenate([px / 6.0, srgb2lab(col[None])[0] * np.array([1.0, .5, .5])], 1)
    a = kmeans(X.astype(np.float64), 2, it=12)
    return a

def trace(mask, ox, oy):
    """crack-following outline loops of a bool mask (region on the left), in image coords."""
    m = np.pad(mask, 1)
    nxt = {}
    # horizontal edges: between rows y-1,y ; vertical edges between cols
    d = m[1:, :] != m[:-1, :]  # (H+1, W+2) edge at y between row y-1 and y
    ys, xs = np.nonzero(d)
    for y, x in zip(ys, xs):
        if m[y, x]:  nxt.setdefault((x, y + 1), []).append((x + 1, y + 1))  # region above -> go right
        else:        nxt.setdefault((x + 1, y + 1), []).append((x, y + 1))  # region below -> go left
    d = m[:, 1:] != m[:, :-1]
    ys, xs = np.nonzero(d)
    for y, x in zip(ys, xs):
        if m[y, x + 1]: nxt.setdefault((x + 1, y), []).append((x + 1, y + 1))  # region right -> go down
        else:           nxt.setdefault((x + 1, y + 1), []).append((x + 1, y))
    loops = []
    while nxt:
        start = next(iter(nxt)); p = start; loop = [p]; prev = None
        while True:
            outs = nxt[p]
            if len(outs) == 1: q = outs.pop()
            else:
                # choose the one turning left relative to incoming direction
                dx, dy = (p[0] - prev[0], p[1] - prev[1]) if prev else (1, 0)
                def ang(o): return np.arctan2(-(dx*(o[1]-p[1]) - dy*(o[0]-p[0])), dx*(o[0]-p[0]) + dy*(o[1]-p[1]))
                outs.sort(key=ang); q = outs.pop(0)
            if not outs: del nxt[p]
            prev, p = p, q
            if p == start: break
            loop.append(p)
        loops.append(np.array(loop, float) + np.array([ox - 1, oy - 1]))
    return loops

def smooth_simplify(L, sigma=1.4, tol=0.55):
    n = len(L)
    if n < 6: return L
    mid = (L + np.roll(L, -1, 0)) / 2
    k = np.arange(-4, 5); w = np.exp(-k**2 / (2*sigma**2)); w /= w.sum()
    S = sum(w[i] * np.roll(mid, -k[i], 0) for i in range(len(k)))
    # Douglas-Peucker on closed loop: split at farthest pair
    def dp(P):
        if len(P) < 3: return P
        a, b = P[0], P[-1]; ab = b - a; nn = np.hypot(*ab)
        if nn < 1e-9: dd = np.hypot(*(P - a).T)
        else: dd = np.abs(ab[0]*(P[:,1]-a[1]) - ab[1]*(P[:,0]-a[0])) / nn
        i = dd.argmax()
        if dd[i] > tol: return np.vstack([dp(P[:i+1])[:-1], dp(P[i:])])
        return np.vstack([a, b])
    j = np.hypot(*(S - S[0]).T).argmax()
    out = np.vstack([dp(S[:j+1])[:-1], dp(np.vstack([S[j:], S[:1]]))[:-1]])
    return out

def pathd(loops):
    parts = []
    for L in loops:
        if len(L) < 3: continue
        q = np.round(L * 10).astype(int)
        s = 'M%s %s' % (q[0, 0] / 10, q[0, 1] / 10)
        dq = np.diff(q, axis=0)
        s += 'l' + ' '.join('%g %g' % (a / 10, b / 10) for a, b in dq) + 'z'
        parts.append(s)
    return ''.join(parts)

def hexc(c): c = np.clip(np.round(c), 0, 255).astype(int); return '#%02x%02x%02x' % tuple(c)

def main(src, dst, K=14, lw=0.35, minsize=60, thr=7.0, maxdepth=4):
    im = np.asarray(Image.open(src).convert('RGBA')).astype(np.float64)
    H, W = im.shape[:2]
    rgb, al = im[..., :3], im[..., 3]
    valid = al > 127
    # denoise for segmentation
    blur = np.stack([boxsum(rgb[..., j] * valid, 2) for j in range(3)], -1) / np.maximum(boxsum(valid.astype(float), 2), 1)[..., None]
    lab = srgb2lab(blur)
    X = (lab * np.array([lw, 1, 1]))[valid]
    lab_cls = np.full((H, W), -1, np.int32); lab_cls[valid] = kmeans(X, K)
    # mode filter
    cnt = np.stack([boxsum((lab_cls == k).astype(np.float32), 3) for k in range(K)], -1)
    cls = np.where(valid, cnt.argmax(-1), -1)
    ids = cc(cls, valid)
    ids = fill_small(ids, valid, minsize)
    yy, xx = np.mgrid[0:H, 0:W]
    regions = []  # (mask indices, depth)
    order = np.argsort(ids.ravel(), kind='stable'); sids = ids.ravel()[order]
    starts = np.flatnonzero(np.r_[True, sids[1:] != sids[:-1]])
    stack = []
    for i, s in enumerate(starts):
        e = starts[i + 1] if i + 1 < len(starts) else len(sids)
        if sids[s] < 0: continue
        stack.append((order[s:e], 0))
    final = []
    while stack:
        idx, dep = stack.pop()
        px = np.stack([xx.ravel()[idx], yy.ravel()[idx]], 1).astype(float) + 0.5
        col = rgb.reshape(-1, 3)[idx]
        sub = np.random.default_rng(0).choice(len(idx), min(len(idx), 6000), replace=False)
        f = fit(px[sub], col[sub], 9)
        if f[4] > thr and dep < maxdepth and len(idx) > 800:
            a = split2(px, col)
            for k in (0, 1):
                part = idx[a == k]
                if len(part): stack.append((part, dep + 1))
            continue
        final.append((idx, f))
    # relabel by final regions
    lab2 = np.full(H * W, -1, np.int64)
    for r, (idx, f) in enumerate(final): lab2[idx] = r
    lab2 = lab2.reshape(H, W)
    # re-run connectivity on splits (k-means split may be disconnected)
    ids2 = cc(lab2, valid); ids2 = fill_small(ids2, valid, minsize // 2)
    order = np.argsort(ids2.ravel(), kind='stable'); sids = ids2.ravel()[order]
    starts = np.flatnonzero(np.r_[True, sids[1:] != sids[:-1]])
    out = []; defs = []; errs = []
    for i, s in enumerate(starts):
        e = starts[i + 1] if i + 1 < len(starts) else len(sids)
        if sids[s] < 0: continue
        idx = order[s:e]
        px = np.stack([xx.ravel()[idx], yy.ravel()[idx]], 1).astype(float) + 0.5
        col = rgb.reshape(-1, 3)[idx]
        sub = np.random.default_rng(1).choice(len(idx), min(len(idx), 6000), replace=False)
        kind, par, cen, cs, err = fit(px[sub], col[sub], 9)
        errs.append((err, len(idx)))
        y0, y1 = yy.ravel()[idx].min(), yy.ravel()[idx].max(); x0, x1 = xx.ravel()[idx].min(), xx.ravel()[idx].max()
        m = np.zeros((y1 - y0 + 1, x1 - x0 + 1), bool); m[yy.ravel()[idx] - y0, xx.ravel()[idx] - x0] = True
        loops = [smooth_simplify(L) for L in trace(m, x0, y0)]
        d = pathd(loops)
        if not d: continue
        gid = 'g%d' % len(out)
        if kind == 'flat':
            paint = hexc(cs[0])
        else:
            if kind == 'lin':
                mu, u = par; a = mu + u * cen[0]; b = mu + u * cen[-1]
                off = (cen - cen[0]) / max(cen[-1] - cen[0], 1e-6)
                g = '<linearGradient id="%s" gradientUnits="userSpaceOnUse" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f">' % (gid, *a, *b)
            else:
                c = par; R = max(cen[-1], 1)
                off = np.clip(cen / R, 0, 1)
                g = '<radialGradient id="%s" gradientUnits="userSpaceOnUse" cx="%.1f" cy="%.1f" r="%.1f">' % (gid, c[0], c[1], R)
            g += ''.join('<stop offset="%.3f" stop-color="%s"/>' % (o, hexc(cc_)) for o, cc_ in zip(off, cs))
            g += '</%s>' % ('linearGradient' if kind == 'lin' else 'radialGradient')
            defs.append(g); paint = 'url(#%s)' % gid
        out.append((len(idx), '<path d="%s" fill="%s" stroke="%s"/>' % (d, paint, paint)))
    out.sort(key=lambda t: -t[0])
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d"><defs>%s</defs>'
           '<g fill-rule="evenodd" stroke-width="1.1" stroke-linejoin="round">%s</g></svg>') % (W, H, W, H, ''.join(defs), ''.join(p for _, p in out))
    open(dst, 'w').write(svg)
    e = np.array(errs); print(dst, 'regions', len(out), 'weighted rmse %.2f' % ((e[:, 0] * e[:, 1]).sum() / e[:, 1].sum()), 'bytes', len(svg))

if __name__ == '__main__':
    a = sys.argv
    main(a[1], a[2], **{k: float(v) if '.' in v else int(v) for k, v in (x.split('=') for x in a[3:])})
