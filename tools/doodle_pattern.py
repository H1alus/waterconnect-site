"""Generates the doodle ground: img/doodles-dark.svg and img/doodles-light.svg, the background tile of the site and
the Olympus playground. The Water Connect logo in outline (two sizes, gently turned) with water doodles (drops,
waves, sensor pings, pipes, rings), in thin cyan and green lines, so the glass cards have a drawing to frost.
Everything stays inside the 600px tile, so it repeats seamlessly. Run from the repo root: python3 tools/doodle_pattern.py"""
import re

logo = open('img/logo-mark.svg').read()
LINE = .9   # the line width in px: thin, so the doodles stay behind the text
sym = ''.join('<path d="%s"/>' % d for d in re.findall(r' d="([^"]+)"', logo))


def logo_at(x, y, h, rot, op):
    s = h / 1143   # the mark is 1143 units tall, centred near (469, 645); a LINE-wide line whatever the size
    return ('<use href="#wc" transform="translate(%g %g) rotate(%g) scale(%g) translate(-469 -645)" opacity="%g" '
            'stroke-width="%g"/>') % (x, y, rot, s, op, LINE / s)


def drop(x, y, s, op):
    return ('<path transform="translate(%g %g) scale(%g)" d="M0 0C6 9 10 14 10 19A10 10 0 1 1 -10 19C-10 14 -6 9 0 0Z" '
            'opacity="%g" stroke-width="%g"/>') % (x, y, s, op, LINE / s)


def wave(x, y, w, op):
    return '<path d="M%g %gq%g -7 %g 0t%g 0t%g 0" opacity="%g"/>' % (x, y, w / 6, w / 3, w / 3, w / 3, op)


def ping(x, y, op):
    arcs = ''.join('<path d="M%g %gA%d %d 0 0 1 %g %g"/>' % (x - r * .7, y - r * .7, r, r, x + r * .7, y - r * .7) for r in (9, 16, 23))
    return '<g opacity="%g"><circle cx="%g" cy="%g" r="2" fill="currentColor"/>%s</g>' % (op, x, y, arcs)


def plus(x, y, op):
    return '<path d="M%g %gh10M%g %gv10" opacity="%g"/>' % (x - 5, y, x, y - 5, op)


def ring(x, y, r, op):
    return '<circle cx="%g" cy="%g" r="%g" opacity="%g"/>' % (x, y, r, op)


def pipe(x, y, w, op):
    return '<g opacity="%g"><path d="M%g %gh%g"/><circle cx="%g" cy="%g" r="4"/><circle cx="%g" cy="%g" r="4"/></g>' % (op, x + 4, y, w - 8, x, y, x + w, y)


logos = [logo_at(150, 175, 190, -8, .5), logo_at(455, 440, 120, 10, .42), logo_at(475, 115, 64, 0, .34), logo_at(118, 468, 80, 14, .38)]
cyan = [drop(300, 50, 1.2, .45), drop(265, 490, 1.4, .45), wave(240, 300, 90, .4), wave(30, 60, 70, .32), wave(380, 380, 60, .28),
        ping(340, 160, .45), ping(565, 225, .38), plus(230, 420, .38), plus(400, 300, .32), ring(300, 400, 6, .32), pipe(160, 330, 70, .28)]
green = [drop(555, 285, 1, .4), drop(40, 290, .9, .36), wave(330, 230, 70, .32), wave(470, 560, 90, .36), ping(60, 385, .4),
         plus(560, 40, .32), plus(30, 560, .32), ring(520, 520, 4, .32), ring(80, 230, 5, .28), pipe(360, 560, 60, .28)]

def tile(CY, GR, op):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" viewBox="0 0 600 600">'
            '<defs><symbol id="wc" overflow="visible">%s</symbol></defs>'
            '<g fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="%g" opacity="%g">'
            '<g stroke="%s" color="%s">%s%s</g><g stroke="%s" color="%s">%s</g></g></svg>'
            ) % (sym, LINE, op, CY, CY, ''.join(logos), ''.join(cyan), GR, GR, ''.join(green))



# dark ground: the brand cyan and green; light ground: the light theme's deeper cyan and a deeper green
for name, cy, gr, op in (('doodles-dark', '#24aacc', '#34c496', .26), ('doodles-light', '#0f7f9e', '#1f9a72', .22)):
    svg = tile(cy, gr, op)
    open('img/%s.svg' % name, 'w').write(svg)
    print('img/%s.svg' % name, len(svg), 'bytes')
