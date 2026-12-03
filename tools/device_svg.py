# generates img/device.svg: python3 tools/device_svg.py img/device.svg
import math, sys

# the logo mark (img/logo-mark.svg, viewBox 76 74 786 1143), inlaid in the button
LOGO = '''<path fill="#0b6892" d="m 440.30144,1048.9339 c -34.8169,-3.3701 -56.85903,-11.915 -104.30144,-40.4335 -36.45815,-21.91563 -48.57207,-27.40279 -72.15628,-32.68409 -15.05575,-3.37149 -42.65555,-3.36066 -57.84372,0.0227 -17.76411,3.95718 -33.15729,10.34139 -52.93095,21.95269 -9.83796,5.777 -17.69235,9.2083 -21.07794,9.2083 -2.62543,0 -6.28562,-5.8071 -15.44235,-24.5 -10.39522,-21.22125 -11.95432,-25.47707 -15.52035,-42.36543 -2.381482,-11.27849 -2.908739,-15.48966 -2.123158,-16.95753 2.282278,-4.26448 30.921348,-27.88956 41.874198,-34.54306 15.11135,-9.17966 31.9296,-15.51039 47.80693,-17.99549 25.82328,-4.04183 53.68305,-4.40689 80.74448,-1.05802 28.0563,3.47198 42.90213,9.54585 76.61989,31.34752 34.5191,22.3198 51.38618,30.76096 75.04925,37.55854 35.37326,10.16151 64.96976,9.37798 99.83171,-2.64293 21.13431,-7.28742 34.8539,-14.52222 64.5408,-34.0345 40.29123,-26.48219 67.09827,-34.3236 117.12749,-34.26135 42.83148,0.0533 71.24724,7.59591 99.05329,26.29245 12.25005,8.23683 35.31888,27.04935 37.29755,30.41599 3.59222,6.11199 -3.93928,30.815 -18.36725,60.24381 -4.584,9.35 -9.38057,18.2585 -10.65906,19.7966 -2.24936,2.7062 -2.48622,2.7618 -7.32453,1.7191 -2.75,-0.5926 -9.95,-3.7784 -16,-7.07955 -36.37805,-19.84946 -55.61394,-25.45783 -87,-25.36554 -35.33787,0.10391 -59.10979,8.52951 -105.5,37.39289 -42.51717,26.4536 -63.90308,34.3358 -103,37.9628 -12.939,1.2004 -38.33675,1.2042 -50.69856,0.01 z"/><path fill="#1588b2" d="m 434.5,905.90007 c -28.27777,-2.94759 -48.36242,-10.82629 -83.22062,-32.64535 -34.23262,-21.42748 -61.03008,-33.41548 -87.14213,-38.98354 -17.92523,-3.82232 -42.55948,-3.82153 -61.31332,0.002 -30.23092,6.16344 -54.18216,17.05914 -80.83853,36.77439 -15.22205,11.25834 -21.10311,14.18107 -27.685143,13.75876 L 89.526251,884.5 86.799921,872 c -2.572377,-11.79414 -2.728408,-13.97633 -2.763126,-38.64405 -0.02024,-14.37922 0.418815,-30.80422 0.975671,-36.5 L 86.024933,786.5 91.262466,781.58241 C 120.5661,754.06882 157.16013,735.44496 190.5,731.07729 c 16.09753,-2.10886 45.57928,-3.08927 62.02971,-2.0628 43.54393,2.71705 63.33751,9.46053 108.35603,36.91583 46.76438,28.52003 74.20219,37.14028 113.84171,35.7661 32.54736,-1.12831 55.09196,-9.40032 101.27255,-37.15866 32.15688,-19.32894 49.91796,-26.87738 75.3641,-32.02964 29.37232,-5.94722 76.72343,-5.43695 106.6359,1.14915 29.61531,6.52066 59.61952,23.33216 92.52599,51.84273 2.00189,1.73446 2.45816,3.51695 3.43658,13.42548 1.48386,15.02718 -0.34004,64.62009 -2.8346,77.07452 l -1.70251,8.5 -4.43309,0.31827 c -7.64467,0.54883 -12.60988,-1.71918 -31.87413,-14.5595 C 783.65204,850.61849 761.75956,840.81525 733,834.3826 c -17.48576,-3.91104 -44.44935,-4.13197 -62,-0.50801 -24.34414,5.02672 -46.34806,14.50202 -78.23094,33.68771 -56.16894,33.79996 -75.15049,39.62289 -128.12501,39.30468 C 452.46482,906.79383 438.9,906.35871 434.5,905.90007 Z"/><path fill="#37b788" d="m 833.7626,731.48625 c -2.05557,-0.75506 -5.75837,-2.7633 -8.22846,-4.46276 -6.92174,-4.76228 -33.97477,-18.50914 -44.13978,-22.4294 C 761.92453,697.08531 742.72555,693.37102 708.5,690.49173 698.05,689.61261 684.325,688.43771 678,687.88085 644.10105,684.89634 612.67158,673.38693 576.13533,650.57822 559.23037,640.02485 557.86615,639.03061 540.5,624.60709 495.75561,587.44448 459.27016,541.70106 430.59336,486.81227 415.09218,457.14225 399.99633,414.07038 394.55967,384 c -5.47959,-30.30787 -6.02547,-37.00035 -6.03585,-74 -0.0105,-37.51365 -0.0331,-37.23947 6.05473,-73.5 3.43318,-20.44873 11.75499,-48.14446 22.68569,-75.5 4.84382,-12.1223 7.38921,-16.52128 24.94219,-43.10541 20.10803,-30.453769 23.52192,-34.489415 30.07539,-35.552898 2.98246,-0.483986 4.03227,-0.05273 7.50167,3.081671 6.86965,6.206318 32.03213,46.817627 42.82288,69.114527 5.25519,10.85879 12.82015,25.64249 16.81104,32.85268 3.99089,7.21019 10.56168,19.18443 14.60175,26.60943 8.21867,15.1046 36.71432,61.41211 46.76713,76 13.15271,19.08623 51.22929,70.72951 72.62402,98.5 16.29489,21.15086 90.13954,136.00128 109.33604,170.05011 10.5786,18.76325 32.97424,63.21649 37.4138,74.26289 5.28184,13.14213 18.73976,54.03614 22.37214,67.98129 1.90457,7.31186 3.75428,17.08566 4.11047,21.71955 l 0.64761,8.42526 -2.71028,1.03045 c -3.50359,1.33206 -6.20375,1.21142 -10.81749,-0.4833 z"/><path fill="#24a7cb" d="m 439.58949,764.96372 c -27.89599,-3.16501 -48.44202,-11.12393 -87.41524,-33.86206 -51.8338,-30.24137 -78.9838,-38.16193 -126.14802,-36.8016 -35.33946,1.01928 -62.80618,9.7369 -101.53353,32.22555 C 111.48965,734.07637 106.47792,736 99.808532,736 c -8.088334,0 -9.112784,-1.02896 -8.296113,-8.3326 1.01026,-9.03497 3.936719,-22.82323 9.161971,-43.1674 12.66681,-49.31741 44.72549,-116.06755 86.68539,-180.48969 50.67286,-77.79935 125.46816,-190.2009 128.94852,-193.78238 7.34092,-7.55423 16.82439,-10.27916 23.59286,-6.77904 6.00933,3.10754 7.70369,8.34486 9.58033,29.61319 5.2968,60.0294 19.13867,107.85529 46.48375,160.60879 24.6383,47.53163 53.4922,87.3164 91.51435,126.18322 23.95162,24.48371 42.67816,39.87685 70.52041,57.96749 28.66682,18.62641 30.21097,20.00718 32.57761,29.13084 3.03265,11.69116 -3.08129,21.21544 -20.07761,31.27686 -21.18687,12.54212 -45.11437,21.7435 -66,25.38048 -10.63939,1.85272 -52.76909,2.7315 -64.91051,1.35396 z"/><path fill="#1a454e" d="m 425,1206.4644 c -51.79507,-6.5332 -87.20709,-17.5662 -138.24043,-43.0702 -30.53791,-15.2614 -48.58831,-27.6648 -79.25957,-54.4635 -22.06423,-19.2784 -55.5,-60.5995 -55.5,-68.5888 0,-5.8691 9.13068,-13.6884 24.4676,-20.9536 16.98819,-8.0474 32.22898,-10.7635 60.0324,-10.6984 40.09123,0.094 60.65323,6.7878 104,33.8576 46.37361,28.96 81.67937,41.2134 121.66324,42.225 43.75498,1.1071 80.82864,-10.6788 129.83676,-41.2757 32.44045,-20.2533 51.15777,-28.5388 73.511,-32.5409 20.9147,-3.7445 41.09928,-4.0305 63.489,-0.8998 23.75294,3.3214 49.32849,15.8542 55.41424,27.1548 l 1.839,3.4148 -5.68506,8.8126 c -10.72873,16.6309 -20.42049,28.0928 -40.72861,48.1675 -24.56534,24.2831 -30.97761,29.778 -48.11268,41.2293 -58.00866,38.7671 -115.50358,59.4919 -187.71144,67.6632 -29.044,3.2866 -52.77115,3.2765 -79.01545,-0.034 z"/>'''

# planes: the front is skewed by +6deg (y' = y + K_F*x), the side by -14deg (y' = y - K_S*x + C_S)
K_F, K_S = .105, .25
X0, X1, X2 = 8, 336, 488          # front left edge, front/side edge, side right edge
Y0, Y1 = 64, 624                   # local top and bottom of both faces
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

SIL = rounded([A, D, C, E, F_, G], [30, 26, 24, 20, 16, 20])
P = lambda *pts: " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)

# front-side rounded edge: a band that straddles the corner
bw = 9
band = [f(X1 - bw, Y0), B, s(X1 + bw, Y0), s(X1 + bw, Y1), F_, f(X1 - bw, Y1)]
cx = (X0 + X1) / 2          # front centre
sx = (X1 + X2) / 2          # side centre
RC, LC, PC = 330, 474, 546
# the logo's colours, a touch brighter and more saturated so they stay vivid inside the dark dish
VIVID = {'#0b6892': '#017fb8', '#1588b2': '#0ba7e0', '#1a454e': '#1a5461', '#24a7cb': '#31c1e9', '#37b788': '#46d39f'}
LOGO_V = LOGO
for k, v in VIVID.items(): LOGO_V = LOGO_V.replace(k, v)
LS = 0.08                     # logo scale: about 63 x 91 inside the 124 x 132 disc
LOGO_T = f"translate({cx - LS * 469:.2f} {RC + 2 - LS * 645.5:.2f}) scale({LS})"
top_c = ((A[0] + B[0] + C[0] + D[0]) / 4, (A[1] + B[1] + C[1] + D[1]) / 4)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 494 669" width="494" height="669">
  <title>Water Connect sensor</title>
  <!-- drawn on two skewed planes (front +6deg, side -14deg) so every detail sits in its face's perspective;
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
      <stop offset="0" stop-color="#5e5e66"/><stop offset=".8" stop-color="#7a7a82"/><stop offset="1" stop-color="#8a8a92"/>
    </linearGradient>
    <!-- soft-touch sheen: light falls from the upper left -->
    <radialGradient id="d-sheen" cx="{X0 + 70}" cy="{Y0 + 60}" r="300" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#ffffff" stop-opacity=".10"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="d-edge" x1="{X1 - bw}" y1="0" x2="{X1 + bw}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#4a4a50" stop-opacity="0"/><stop offset=".4" stop-color="#76767e"/><stop offset=".58" stop-color="#55555b"/><stop offset="1" stop-color="#3b3b41" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="d-roll" x1="0" y1="{Y0 - 3}" x2="0" y2="{Y0 + 12}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#6e6e76"/><stop offset="1" stop-color="#6e6e76" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="d-rim" x1="{X0}" y1="0" x2="{X0 + 14}" y2="0" gradientUnits="userSpaceOnUse">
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
    <clipPath id="d-logo-clip" clipPathUnits="userSpaceOnUse">{LOGO.replace('<path ', '<path transform="' + LOGO_T + '" ')}</clipPath>
    <linearGradient id="d-logo-shade" x1="0" y1="{RC - 46}" x2="0" y2="{RC + 50}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#000" stop-opacity=".1"/><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".08"/>
    </linearGradient>
    <!-- the ring's cast shadow: a short offset (the ring stands only a few mm proud), a soft fading edge,
         and the body's own dark grey rather than black -->
    <radialGradient id="d-ring-shadow">
      <stop offset=".93" stop-color="#1c1c21" stop-opacity=".75"/><stop offset="1" stop-color="#202025" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <g clip-path="url(#d-sil)">
    <polygon fill="url(#d-top)" points="{P(A, D, C, B)}" stroke="#8a8a92" stroke-width="3" stroke-linejoin="round"/>
    <g transform="{SIDE}">
      <rect x="{X1 - 2}" y="{Y0 - 2}" width="{X2 - X1 + 2}" height="{Y1 - Y0 + 2}" fill="url(#d-side)"/>
      <rect x="{X1 - 2}" y="{Y0 - 3}" width="{X2 - X1 + 2}" height="15" fill="url(#d-roll)" opacity=".8"/>
      <rect x="{X1}" y="{Y1 - 56}" width="{X2 - X1}" height="56" fill="url(#d-foot)"/>
    </g>
    <g transform="{FRONT}">
      <rect x="{X0}" y="{Y0 - 2}" width="{X1 - X0 + 1}" height="{Y1 - Y0 + 2}" fill="url(#d-front)"/>
      <rect x="{X0}" y="{Y0 - 2}" width="{X1 - X0 + 1}" height="{Y1 - Y0 + 2}" fill="url(#d-sheen)"/>
      <rect x="{X0}" y="{Y0 - 3}" width="{X1 - X0 + 1}" height="15" fill="url(#d-roll)"/>
      <rect x="{X0}" y="{Y0}" width="14" height="{Y1 - Y0}" fill="url(#d-rim)"/>
      <rect x="{X0}" y="{Y1 - 56}" width="{X1 - X0}" height="56" fill="url(#d-foot)"/>
    </g>
    <polygon fill="url(#d-edge)" points="{P(*band)}"/>
    <!-- the top's rim: a crisp specular line on the roll-over, then a thin crease into the faces -->
    <polyline fill="none" stroke="#c4c4cc" stroke-opacity=".7" stroke-width="2.5" stroke-linejoin="round" points="{P((A[0], A[1] - 3), (B[0], B[1] - 3), (C[0], C[1] - 3))}"/>
    <polyline fill="none" stroke="#2a2a2f" stroke-opacity=".5" stroke-width="1.5" stroke-linejoin="round" points="{P((A[0], A[1] + 1), (B[0], B[1] + 1), (C[0], C[1] + 1))}"/>
  </g>

  <!-- pin hole, centred on the top: a dark pit with a lit lower rim -->
  <ellipse cx="{top_c[0]:.1f}" cy="{top_c[1] + 1:.1f}" rx="9" ry="5" fill="#8a8a92"/>
  <ellipse cx="{top_c[0]:.1f}" cy="{top_c[1]:.1f}" rx="8.5" ry="4.5" fill="#141417"/>

  <!-- front details on the front plane, on its centre line -->
  <g transform="{FRONT}">
    <ellipse cx="{cx + 1}" cy="{RC + 3}" rx="93.5" ry="98.5" fill="url(#d-ring-shadow)"/>
    <ellipse cx="{cx}" cy="{RC}" rx="91" ry="96" fill="url(#d-ring)"/>
    <ellipse cx="{cx}" cy="{RC}" rx="89.5" ry="94.5" fill="none" stroke="url(#d-ring-lip)" stroke-width="3"/>
    <ellipse cx="{cx}" cy="{RC}" rx="67" ry="71" fill="url(#d-well)"/>
    <ellipse cx="{cx}" cy="{RC + 2}" rx="62" ry="66" fill="url(#d-disc)"/>
    <ellipse cx="{cx}" cy="{RC + 2}" rx="62" ry="66" fill="url(#d-disc-shade)"/>
    <!-- the logo, debossed into the dish: light lip below, dark edge above, then the dish's own tint and shading
         laid over it (clipped to the logo) so it curves and darkens with the concave surface -->
    <g transform="{LOGO_T}">
      <g transform="translate(0 14)" opacity=".3">{LOGO.replace('fill="#', 'data-f="#').replace('<path ', '<path fill="#8c8c94" ')}</g>
      <g transform="translate(0 -12)" opacity=".5">{LOGO.replace('fill="#', 'data-f="#').replace('<path ', '<path fill="#121215" ')}</g>
      <g>{LOGO_V}</g>
    </g>
    <g clip-path="url(#d-logo-clip)">
      <ellipse cx="{cx}" cy="{RC + 2}" rx="62" ry="66" fill="url(#d-disc-shade)" opacity=".5"/>
      <ellipse cx="{cx}" cy="{RC + 2}" rx="62" ry="66" fill="url(#d-logo-shade)"/>
    </g>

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
