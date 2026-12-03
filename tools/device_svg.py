# generates img/device.svg: python3 tools/device_svg.py img/device.svg
import math, sys

# planes: the front is skewed by +6deg (y' = y + K_F*x), the side by -18.7deg (y' = y - K_S*x + C_S)
K_F, K_S = .105, .339
X0, X1, X2 = 8, 336, 488          # front left edge, front/side edge, side right edge
Y0, Y1 = 74, 616                   # local top and bottom of both faces
C_S = Y0 + K_F * X1 + K_S * X1 - Y0  # makes the side meet the front on x = X1
FRONT = f"matrix(1 {K_F} 0 1 0 0)"
SIDE = f"matrix(1 {-K_S} 0 1 0 {C_S:.2f})"

def f(x, y): return (x, y + K_F * x)
def s(x, y): return (x, y - K_S * x + C_S)

A, B = f(X0, Y0), f(X1, Y0)
C = s(X2, Y0)
D = (A[0] + C[0] - B[0], A[1] + C[1] - B[1])
E, F_ = s(X2, Y1), f(X1, Y1)
G = f(X0, Y1)

def rounded(pts, radii):
    n, out = len(pts), []
    for i in range(n):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % n]
        r = radii[i]
        def toward(a, b, d):
            l = math.dist(a, b); return (a[0] + (b[0] - a[0]) * d / l, a[1] + (b[1] - a[1]) * d / l)
        a, b = toward(p1, p0, r), toward(p1, p2, r)
        out.append((a, p1, b))
    d = f"M{out[0][2][0]:.1f} {out[0][2][1]:.1f} "
    for i in range(1, n + 1):
        a, c, b = out[i % n]
        d += f"L{a[0]:.1f} {a[1]:.1f} Q{c[0]:.1f} {c[1]:.1f} {b[0]:.1f} {b[1]:.1f} "
    return d + "Z"

SIL = rounded([A, D, C, E, F_, G], [60, 54, 50, 36, 30, 40])
P = lambda *pts: " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)

# front-side rounded edge: a band that straddles the corner
bw = 18
band = [f(X1 - bw, Y0), B, s(X1 + bw, Y0), s(X1 + bw, Y1), F_, f(X1 - bw, Y1)]
cx = (X0 + X1) / 2          # front centre
sx = (X1 + X2) / 2          # side centre
RC, LC, PC = 330, 474, 546   # ring, LED and port centres on the front plane
top_c = ((A[0] + B[0] + C[0] + D[0]) / 4, (A[1] + B[1] + C[1] + D[1]) / 4)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 494 669" width="494" height="669">
  <title>Water Connect sensor</title>
  <!-- drawn on two skewed planes (front +6deg, side -18.7deg) so every detail sits in its face's perspective;
       no filters: soft edges come from gradient bands, which stay smooth at any size -->
  <defs>
    <clipPath id="d-sil"><path d="{SIL}"/></clipPath>
    <linearGradient id="d-front" x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y1}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#606067"/><stop offset=".45" stop-color="#4b4b51"/><stop offset="1" stop-color="#36363b"/>
    </linearGradient>
    <linearGradient id="d-side" x1="{X1}" y1="{Y0}" x2="{X2}" y2="{Y1}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#3b3b41"/><stop offset="1" stop-color="#222226"/>
    </linearGradient>
    <linearGradient id="d-top" x1="0" y1="{D[1]:.1f}" x2="0" y2="{B[1]:.1f}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#606067"/><stop offset="1" stop-color="#7c7c84"/>
    </linearGradient>
    <!-- soft-touch sheen: light falls from the upper left -->
    <radialGradient id="d-sheen" cx="{X0 + 70}" cy="{Y0 + 60}" r="300" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#ffffff" stop-opacity=".10"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="d-edge" x1="{X1 - bw}" y1="0" x2="{X1 + bw}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#4a4a50" stop-opacity="0"/><stop offset=".4" stop-color="#76767e"/><stop offset=".58" stop-color="#55555b"/><stop offset="1" stop-color="#3b3b41" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="d-roll" x1="0" y1="{Y0 - 3}" x2="0" y2="{Y0 + 46}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#7c7c84"/><stop offset="1" stop-color="#7c7c84" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="d-rim" x1="{X0}" y1="0" x2="{X0 + 28}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#7e7e86" stop-opacity=".85"/><stop offset="1" stop-color="#7e7e86" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="d-foot" x1="0" y1="{Y1 - 56}" x2="0" y2="{Y1}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#121215" stop-opacity="0"/><stop offset="1" stop-color="#121215" stop-opacity=".7"/>
    </linearGradient>

    <!-- the ring button: raised, lit from above; its well and the disc inside are concave, lit from below -->
    <linearGradient id="d-ring" x1="0" y1="{RC - 96}" x2="0" y2="{RC + 96}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#77777f"/><stop offset=".5" stop-color="#53535a"/><stop offset="1" stop-color="#36363b"/>
    </linearGradient>
    <linearGradient id="d-ring-lip" x1="0" y1="{RC - 96}" x2="0" y2="{RC + 96}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#a2a2aa"/><stop offset=".45" stop-color="#a2a2aa" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="d-well" x1="0" y1="{RC - 70}" x2="0" y2="{RC + 70}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#1c1c20"/><stop offset="1" stop-color="#5a5a61"/>
    </linearGradient>
    <linearGradient id="d-disc" x1="0" y1="{RC - 64}" x2="0" y2="{RC + 64}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#303035"/><stop offset=".6" stop-color="#424248"/><stop offset="1" stop-color="#4f4f56"/>
    </linearGradient>
    <radialGradient id="d-disc-shade" cx="{cx}" cy="{RC - 40}" r="80" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#000" stop-opacity=".28"/><stop offset="1" stop-color="#000" stop-opacity="0"/>
    </radialGradient>

    <!-- the status LED: a recessed lens in a dark bezel, tinted in a muted brand cyan -->
    <linearGradient id="d-bezel" x1="0" y1="{LC - 15}" x2="0" y2="{LC + 15}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#18181c"/><stop offset="1" stop-color="#6a6a72"/>
    </linearGradient>
    <radialGradient id="d-lens" cx="{cx}" cy="{LC + 3}" r="11" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#5fb4c8"/><stop offset=".6" stop-color="#2c7487"/><stop offset="1" stop-color="#143c48"/>
    </radialGradient>

    <!-- the port and the vents: recessed, shadow on the upper edge, light on the lower lip -->
    <linearGradient id="d-port" x1="0" y1="{PC - 20}" x2="0" y2="{PC + 20}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#17171a"/><stop offset="1" stop-color="#6c6c74"/>
    </linearGradient>
    <linearGradient id="d-port-in" x1="0" y1="{PC - 9}" x2="0" y2="{PC + 9}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#0f0f12"/><stop offset="1" stop-color="#2e2e33"/>
    </linearGradient>
  </defs>

  <g clip-path="url(#d-sil)">
    <polygon fill="url(#d-top)" points="{P(A, D, C, B)}" stroke="#7c7c84" stroke-width="3" stroke-linejoin="round"/>
    <g transform="{SIDE}">
      <rect x="{X1 - 2}" y="{Y0 - 2}" width="{X2 - X1 + 2}" height="{Y1 - Y0 + 2}" fill="url(#d-side)"/>
      <rect x="{X1 - 2}" y="{Y0 - 3}" width="{X2 - X1 + 2}" height="49" fill="url(#d-roll)" opacity=".8"/>
      <rect x="{X1}" y="{Y1 - 56}" width="{X2 - X1}" height="56" fill="url(#d-foot)"/>
    </g>
    <g transform="{FRONT}">
      <rect x="{X0}" y="{Y0 - 2}" width="{X1 - X0 + 1}" height="{Y1 - Y0 + 2}" fill="url(#d-front)"/>
      <rect x="{X0}" y="{Y0 - 2}" width="{X1 - X0 + 1}" height="{Y1 - Y0 + 2}" fill="url(#d-sheen)"/>
      <rect x="{X0}" y="{Y0 - 3}" width="{X1 - X0 + 1}" height="49" fill="url(#d-roll)"/>
      <rect x="{X0}" y="{Y0}" width="28" height="{Y1 - Y0}" fill="url(#d-rim)"/>
      <rect x="{X0}" y="{Y1 - 56}" width="{X1 - X0}" height="56" fill="url(#d-foot)"/>
    </g>
    <polygon fill="url(#d-edge)" points="{P(*band)}"/>
  </g>

  <!-- pin hole, centred on the top: a dark pit with a lit lower rim -->
  <ellipse cx="{top_c[0]:.1f}" cy="{top_c[1] + 1:.1f}" rx="9" ry="5" fill="#8a8a92"/>
  <ellipse cx="{top_c[0]:.1f}" cy="{top_c[1]:.1f}" rx="8.5" ry="4.5" fill="#141417"/>

  <!-- front details on the front plane, on its centre line -->
  <g transform="{FRONT}">
    <ellipse cx="{cx + 3}" cy="{RC + 7}" rx="95" ry="100" fill="#141417" opacity=".55"/>
    <ellipse cx="{cx}" cy="{RC}" rx="91" ry="96" fill="url(#d-ring)"/>
    <ellipse cx="{cx}" cy="{RC}" rx="89.5" ry="94.5" fill="none" stroke="url(#d-ring-lip)" stroke-width="3"/>
    <ellipse cx="{cx}" cy="{RC}" rx="67" ry="71" fill="url(#d-well)"/>
    <ellipse cx="{cx}" cy="{RC + 2}" rx="62" ry="66" fill="url(#d-disc)"/>
    <ellipse cx="{cx}" cy="{RC + 2}" rx="62" ry="66" fill="url(#d-disc-shade)"/>

    <circle cx="{cx}" cy="{LC}" r="15" fill="url(#d-bezel)"/>
    <circle cx="{cx}" cy="{LC}" r="11" fill="url(#d-lens)"/>
    <ellipse cx="{cx - 3.5}" cy="{LC - 4.5}" rx="4.5" ry="2.6" fill="#ffffff" opacity=".55"/>

    <rect x="{cx - 50}" y="{PC - 20}" width="100" height="40" rx="20" fill="url(#d-port)"/>
    <rect x="{cx - 46}" y="{PC - 16}" width="92" height="31" rx="15.5" fill="#3a3a40"/>
    <rect x="{cx - 38}" y="{PC - 9}" width="76" height="17" rx="8.5" fill="url(#d-port-in)"/>
    <rect x="{cx - 26}" y="{PC - 2}" width="52" height="4" rx="2" fill="#4a4a51"/>
  </g>

  <!-- vents on the side plane, on its centre line -->
  <g transform="{SIDE}">
    {"".join(f'<rect x="{sx - 39}" y="{y - 1}" width="78" height="21" rx="10.5" fill="#5e5e66"/><rect x="{sx - 38}" y="{y - 2}" width="76" height="19" rx="9.5" fill="#0f0f12"/><rect x="{sx - 34}" y="{y + 9}" width="68" height="6" rx="3" fill="#2a2a2f"/>' for y in (262, 302, 342))}
  </g>
</svg>
'''
open(sys.argv[1], "w").write(svg)
