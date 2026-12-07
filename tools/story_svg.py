"""Trace the landscape story's layers (the client's clay diorama PNGs) into img/story/*.svg with Inkscape.

    python3 tools/story_svg.py <folder with the client's PNGs> [work dir]

Each layer is a faithful 96-colour stacked trace:
  1. the edge colours are bled outward and the rest filled with a backdrop colour the image doesn't use,
     so semi-transparent edges never pick up the backdrop;
  2. Inkscape's multicolour Trace Bitmap (object-trace), then the backdrop-coloured paths are dropped;
  3. the result is clipped to the traced alpha silhouette (keeps the highlights solid: remove_bg would punch them out);
  4. a small blur (1.5 px, 0.7 px on the small layers) melts the colour steps without moving the shapes;
  5. path coordinates are rounded to 0.1, which more than halves the size.
Small layers (trees, flowers) are traced at 2x for detail. flowers.png is split into its three clusters first.
Needs inkscape on PATH, numpy and Pillow.
"""
import sys, re, subprocess, os
import numpy as np
from PIL import Image

N = 96
LAYERS = {  # name: (blur, upscale)
    'landscape-dry': (1.5, 1), 'landscape-green': (1.5, 1), 'water-dirty': (1.5, 1), 'water-clean': (1.5, 1),
    'tree-1': (0.7, 2), 'tree-2': (0.7, 2), 'flowers-1': (0.7, 2), 'flowers-2': (0.7, 2), 'flowers-3': (0.7, 2),
}
FLOWERS = {'flowers-1': (1100, 300, 1460, 520), 'flowers-2': (80, 570, 500, 850), 'flowers-3': (860, 30, 1060, 170)}


def inkscape_trace(png, act, svg):
    for attempt in range(3):  # inkscape's CLI aborts now and then; a retry goes through
        r = subprocess.run(['inkscape', png, '--actions=select-all;%s;export-plain-svg;export-filename:%s;export-do' % (act, svg)], capture_output=True)
        if r.returncode == 0: return
    subprocess.run(['inkscape', png, '--actions=select-all;%s;export-plain-svg;export-filename:%s;export-do' % (act, svg)],
                   check=True, capture_output=True)


def paths(f):
    return [re.sub(r'\s+', ' ', p) for p in re.findall(r'<path\b[^>]*/>', open(f).read(), re.S)]


def fill(p):
    m = re.search(r'fill:#([0-9a-f]{6})', p)
    return np.array([int(m.group(1)[i:i + 2], 16) for i in (0, 2, 4)], float)


def round_d(d):
    def r(m):
        t = ('%.1f' % round(float(m.group(0)), 1)).rstrip('0').rstrip('.')
        return '0' if t in ('-0', '') else t
    return re.sub(r'-?\d+\.\d+', r, d)


def layer(im0, work, name, blur, up):
    W, H = im0.size
    im = im0.resize((W * up, H * up), Image.LANCZOS) if up > 1 else im0
    A = np.asarray(im).astype(float)
    px = A[A[..., 3] > 20][:, :3]
    px = px[np.random.default_rng(0).choice(len(px), min(40000, len(px)), replace=False)]
    cands = [(255, 0, 255), (0, 255, 0), (0, 0, 255), (0, 255, 255), (255, 0, 0), (255, 255, 0)]
    dmin = [np.sqrt(((px - c) ** 2).sum(1)).min() for c in cands]
    bk = np.array(cands[int(np.argmax(dmin))], float); gap = max(dmin)
    rgb = A[..., :3].copy(); known = A[..., 3] > 200
    for _ in range(10 * up):
        acc = np.zeros_like(rgb); cnt = np.zeros(known.shape)
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            acc += np.roll(rgb * known[..., None], (dy, dx), (0, 1)); cnt += np.roll(known, (dy, dx), (0, 1))
        new = ~known & (cnt > 0); rgb[new] = acc[new] / cnt[new][:, None]; known |= new
    rgb[~known] = bk
    base = os.path.join(work, name)
    Image.fromarray(rgb.astype(np.uint8)).save(base + '-m.png')
    im.getchannel('A').point(lambda v: 0 if v > 127 else 255).convert('RGB').save(base + '-a.png')
    inkscape_trace(base + '-m.png', 'object-trace:%d,true,true,false,4,1.0,0.2' % N, base + '-t.svg')
    inkscape_trace(base + '-a.png', 'object-trace:2,true,false,true,4,1.0,0.2', base + '-c.svg')
    keep = [p for p in paths(base + '-t.svg') if np.sqrt(((fill(p) - bk) ** 2).sum()) > gap * 0.5]
    out = []
    for p in keep:
        d = round_d(re.search(r' d="([^"]+)"', p).group(1))
        out.append('<path fill="#%02x%02x%02x" d="%s"/>' % (*fill(p).astype(int), d))
    clip = min(paths(base + '-c.svg'), key=lambda p: fill(p).sum())
    clip = round_d(re.search(r' d="([^"]+)"', clip).group(1))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d"><defs><clipPath id="sil"><path d="%s"/></clipPath>'
            '<filter id="soft" x="0" y="0" width="1" height="1" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="%g"/></filter></defs>'
            '<g transform="scale(%g)"><g clip-path="url(#sil)"><g filter="url(#soft)">%s</g></g></g></svg>'
            ) % (W, H, W, H, clip, blur * up, 1 / up, ''.join(out))


def main(src, work='story-trace'):
    os.makedirs(work, exist_ok=True)
    dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'img', 'story')
    flowers = Image.open(os.path.join(src, 'flowers.png')).convert('RGBA')
    for name, (blur, up) in LAYERS.items():
        if name in FLOWERS:
            x0, y0, x1, y1 = FLOWERS[name]
            im = Image.new('RGBA', flowers.size, (0, 0, 0, 0)); im.paste(flowers.crop((x0, y0, x1, y1)), (x0, y0))
        else:
            im = Image.open(os.path.join(src, name + '.png')).convert('RGBA')
        svg = layer(im, work, name, blur, up)
        open(os.path.join(dst, name + '.svg'), 'w').write(svg)
        print(name, len(svg) // 1024, 'KB')


if __name__ == '__main__':
    main(*sys.argv[1:])
