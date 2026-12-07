"""Draws the landscape story's sun (Athena's act) in the story layers' flat Material style: three flat tones of a warm
amber (a little more orange than the story's yellow) in stacked bands, a soft white highlight, rays as thin rounded-end
bars in two tones, the same elevation shadow. Its place on the 1536x1024 canvas is the largest spot top left that
clears every other layer by 16px (found by measuring them); it rises there from behind the hills (START, where the
land hides it whole), so it never touches anything once up. It goes under the landscape layers.
Usage: python3 tools/story_sun.py   (writes img/story/sun.svg; render the PNGs with inkscape, see CLAUDE.md)"""
import math

CX, CY = 112, 112                    # final centre (total radius 106 clears the land, trees and flowers by 16px)
R, RAY_IN, RAY_LONG, RAY_SHORT, RAY_W = 66, 10, 38, 28, 9
START = (230, 380)                   # where it starts, hidden behind the hills (the rise: +118, +268 on the canvas)
DARK, BASE, LIGHT = '#fb8c00', '#ffb300', '#ffe082'
RAY_A, RAY_B = '#fb8c00', '#ffa000'


def bar(angle, r0, r1, colour):
    """a thin bar from r0 to r1 along the angle, its short ends rounded"""
    a = math.radians(angle)
    x0, y0, x1, y1 = CX + math.cos(a) * r0, CY + math.sin(a) * r0, CX + math.cos(a) * r1, CY + math.sin(a) * r1
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%d" stroke-linecap="round"/>' % (x0, y0, x1, y1, colour, RAY_W)


rays = ''.join(bar(i * 30 - 90, R + RAY_IN, R + (RAY_LONG if i % 2 == 0 else RAY_SHORT), RAY_A if i % 2 == 0 else RAY_B) for i in range(12))
# the disc: the darker tone whole, the base band over its upper left, the light band over that (like the story's bands)
disc = ('<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (CX, CY, R, DARK) +
        '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (CX - R * .09, CY - R * .1, R * .87, BASE) +
        '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (CX - R * .24, CY - R * .26, R * .56, LIGHT))
hx, hy = CX - R * .46, CY - R * .5
highlight = '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" transform="rotate(-35 %.1f %.1f)" fill="#fff" opacity=".7"/>' % (hx, hy, R * .26, R * .15, hx, hy)
shadow = ('<filter id="el" x="-30%" y="-30%" width="160%" height="170%"><feGaussianBlur in="SourceAlpha" stdDeviation="8"/>'
          '<feOffset dy="6" result="o"/><feComponentTransfer in="o" result="s"><feFuncA type="linear" slope=".25"/></feComponentTransfer>'
          '<feMerge><feMergeNode in="s"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1536 1024" width="1536" height="1024"><defs>%s</defs>'
       '<g filter="url(#el)">%s%s%s</g></svg>') % (shadow, rays, disc, highlight)
open('img/story/sun.svg', 'w').write(svg)
print('img/story/sun.svg', len(svg), 'bytes; rise from', START, 'to', (CX, CY))
