"""Hand-written SVG scenes, one per story. Flat shapes only: no photos, no logos.

Lead scenes use a 320x130 canvas, card scenes 200x84. Every function returns the inner
markup of an <svg>; build.py wraps it.
"""

import math

INK = "#1c1d21"
RED = "#c4262e"
NAVY = "#1f3557"
PAPER = "#f7f2e8"


def _rain(x0, x1, y0, y1, n, seed, color="#9fb4cc", slant=7, length=10, width=1.4):
    out = []
    s = seed
    for i in range(n):
        s = (s * 1103515245 + 12345) % 2147483648
        x = x0 + (s % 1000) / 1000 * (x1 - x0)
        s = (s * 1103515245 + 12345) % 2147483648
        y = y0 + (s % 1000) / 1000 * (y1 - y0)
        out.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x - slant:.1f}" y2="{y + length:.1f}" '
                   f'stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')
    return "".join(out)


def _windows(x, y, w, h, cols, rows, lit, seed):
    out = []
    s = seed
    cw = w / cols
    rh = h / rows
    for r in range(rows):
        for c in range(cols):
            s = (s * 69069 + 1) % 4294967296
            on = (s >> 16) % 100 < lit
            col = "#f4c95d" if on else "#2c3a52"
            out.append(f'<rect x="{x + c * cw + cw * 0.25:.1f}" y="{y + r * rh + rh * 0.25:.1f}" '
                       f'width="{cw * 0.5:.1f}" height="{rh * 0.45:.1f}" fill="{col}"/>')
    return "".join(out)


# ------------------------------------------------------------------ lead scenes 320x130

def storm():
    """New York in a nor'easter: skyline, sideways rain, the parade balloon tied down."""
    sky = ('<defs><linearGradient id="stsky" x1="0" y1="0" x2="0" y2="1">'
           '<stop offset="0" stop-color="#3c4b63"/><stop offset="1" stop-color="#6d7d94"/></linearGradient></defs>'
           '<rect width="320" height="130" fill="url(#stsky)"/>')
    clouds = ('<g fill="#2b3547">'
              '<ellipse cx="40" cy="10" rx="70" ry="22"/><ellipse cx="150" cy="4" rx="90" ry="20"/>'
              '<ellipse cx="270" cy="8" rx="80" ry="22"/></g>')
    towers = []
    xs = [(0, 26, 70), (24, 20, 50), (42, 30, 88), (70, 18, 60), (212, 22, 66), (232, 30, 98),
          (260, 18, 58), (276, 26, 80), (300, 22, 62)]
    for i, (x, w, h) in enumerate(xs):
        towers.append(f'<rect x="{x}" y="{118 - h}" width="{w}" height="{h}" fill="#1f2a3c"/>')
        towers.append(_windows(x + 2, 122 - h, w - 4, h - 12, max(2, w // 7), max(3, h // 10), 35, 7 + i))
    # spire tower
    towers.append('<rect x="244" y="22" width="4" height="12" fill="#1f2a3c"/>'
                  '<polygon points="236,34 256,34 252,40 240,40" fill="#1f2a3c"/>')
    street = '<rect x="0" y="116" width="320" height="14" fill="#2a2f38"/>' \
             '<rect x="0" y="116" width="320" height="2" fill="#56606f"/>'
    # empty parade route: barriers
    barriers = "".join(f'<rect x="{x}" y="110" width="16" height="6" fill="#e9e3d6"/>'
                       f'<rect x="{x}" y="112" width="16" height="2" fill="{RED}"/>'
                       for x in (100, 122, 144, 166, 188))
    # grounded balloon (a plain round turkey shape of our own), lying under a net
    balloon = ('<g transform="translate(150 86) scale(1.35)">'
               '<ellipse cx="0" cy="8" rx="46" ry="18" fill="#c8712f"/>'
               '<ellipse cx="-30" cy="0" rx="14" ry="14" fill="#a85822"/>'
               '<circle cx="-34" cy="-3" r="2.6" fill="#fff"/><circle cx="-34" cy="-3" r="1.2" fill="#111"/>'
               '<polygon points="-44,1 -52,4 -44,6" fill="#f2b632"/>'
               '<path d="M20 -6 q14 -16 26 -2 q-10 2 -14 10 z" fill="#e0a13a"/>'
               '<path d="M26 -10 q16 -14 24 2" stroke="#b5392d" stroke-width="4" fill="none"/>'
               '<path d="M-46 8 Q0 -16 46 8" stroke="#2a2a2a" stroke-width="1" fill="none" stroke-dasharray="3 3"/>'
               '<path d="M-40 18 L-46 26 M-10 25 L-12 28 M20 24 L22 28 M40 16 L46 26" stroke="#2a2a2a" stroke-width="1.4"/>'
               '</g>')
    # wind
    wind = ('<g stroke="#e8eef6" stroke-width="2.2" fill="none" stroke-linecap="round" opacity=".85">'
            '<path d="M96 40 q30 -8 52 0 t48 -2"/><path d="M110 56 q26 -6 44 0 t40 0"/>'
            '<path d="M120 26 q20 -4 34 2"/></g>')
    return sky + clouds + "".join(towers) + _rain(0, 330, 10, 116, 70, 11) + street + barriers + balloon + wind


def summit():
    """A round EU summit table under the circle of twelve stars; Ukraine's colours on the agenda."""
    bg = '<rect width="320" height="130" fill="#1d3768"/>'
    stars = []
    for i in range(12):
        a = -math.pi / 2 + i * math.pi / 6
        cx, cy = 160 + 40 * math.cos(a), 44 + 30 * math.sin(a)
        pts = []
        for k in range(10):
            r = 5 if k % 2 == 0 else 2.1
            b = -math.pi / 2 + k * math.pi / 5
            pts.append(f"{cx + r * math.cos(b):.1f},{cy + r * math.sin(b):.1f}")
        stars.append(f'<polygon points="{" ".join(pts)}" fill="#f6c935"/>')
    table = ('<ellipse cx="160" cy="108" rx="140" ry="20" fill="#7a4e2d"/>'
             '<ellipse cx="160" cy="104" rx="136" ry="17" fill="#a26a3f"/>'
             '<ellipse cx="160" cy="104" rx="70" ry="8" fill="#8b5a34"/>')
    seats = []
    for i in range(13):
        x = 30 + i * 21.7
        dy = abs(i - 6) * 1.6
        seats.append(f'<circle cx="{x:.1f}" cy="{84 + dy:.1f}" r="6" fill="#1a2238"/>'
                     f'<rect x="{x - 8:.1f}" y="{89 + dy:.1f}" width="16" height="10" rx="4" fill="#26314d"/>')
    flag = ('<rect x="136" y="96" width="22" height="7" fill="#1f5fbf"/><rect x="136" y="103" width="22" height="7" fill="#f5cf1d"/>'
            '<rect x="134" y="94" width="1.6" height="18" fill="#ddd"/>')
    papers = ('<rect x="170" y="96" width="26" height="13" fill="#f6f1e6" transform="rotate(-6 183 102)"/>'
              '<rect x="174" y="100" width="16" height="1.6" fill="#999" transform="rotate(-6 183 102)"/>'
              '<rect x="174" y="104" width="12" height="1.6" fill="#999" transform="rotate(-6 183 102)"/>')
    # crossed-out handshake sign: two arrows pulling apart
    tug = ('<g stroke="#f6c935" stroke-width="3" fill="none" stroke-linecap="round">'
           '<path d="M70 40 h40"/><path d="M78 32 l-10 8 l10 8"/>'
           '<path d="M250 40 h-40"/><path d="M242 32 l10 8 l-10 8"/></g>')
    return bg + "".join(stars) + tug + table + "".join(seats) + flag + papers


def _arabia(lon, lat):
    """Schematic projection of the Arabian Peninsula onto the 320x130 lead canvas."""
    return (lon - 32.5) * 11.6, 12 + (31.2 - lat) * 5.9


def _poly(pts):
    return " ".join("%.1f,%.1f" % _arabia(lo, la) for lo, la in pts)


def gulf():
    """Map-sketch of Arabia: the drone strike in Kuwait, Jazan refinery on the Red Sea, Saudi strikes in Yemen."""
    sea = '<rect width="320" height="130" fill="#a9cfe0"/>'
    arabia = [(35.0, 29.6), (35.2, 31.6), (47.6, 31.6), (47.9, 30.0), (48.1, 29.3), (48.6, 28.0), (50.1, 26.5), (50.8, 24.8),
              (51.2, 26.1), (51.6, 25.2), (52.6, 24.2), (54.5, 24.2), (55.4, 25.3), (56.3, 26.3), (56.4, 24.9), (57.6, 23.7),
              (59.8, 22.5), (58.6, 20.5), (57.7, 19.0), (55.0, 17.4), (52.2, 15.6), (49.1, 14.5), (45.0, 12.8), (43.4, 12.6),
              (42.7, 15.6), (42.6, 16.9), (40.8, 19.6), (39.2, 21.5), (38.1, 24.1), (36.6, 25.9)]
    iran = [(48.4, 31.6), (48.6, 30.2), (50.3, 29.2), (51.4, 27.9), (54.0, 26.6), (56.2, 27.1), (57.3, 25.8), (61.0, 25.2), (61.0, 31.6)]
    africa = [(31.5, 31.6), (32.5, 31.0), (32.6, 29.9), (33.6, 27.6), (35.6, 23.9), (37.3, 21.0), (37.4, 18.6), (38.6, 17.4),
              (39.7, 15.1), (41.5, 13.6), (43.2, 12.4), (43.4, 11.0), (31.5, 11.0)]
    land = (f'<polygon points="{_poly(africa)}" fill="#e7dcc2" stroke="#b9a67e" stroke-width="1"/>'
            f'<polygon points="{_poly(iran)}" fill="#e7dcc2" stroke="#b9a67e" stroke-width="1"/>'
            f'<polygon points="{_poly(arabia)}" fill="#ecd39a" stroke="#b08f4f" stroke-width="1.2"/>')
    kx, ky = _arabia(47.95, 29.35)
    jx, jy = _arabia(42.6, 16.9)
    sx, sy = _arabia(44.2, 15.35)
    rx, ry = _arabia(46.7, 24.7)
    burst = "".join(f'<line x1="{kx + 6 * math.cos(a):.1f}" y1="{ky + 6 * math.sin(a):.1f}" '
                    f'x2="{kx + 12 * math.cos(a):.1f}" y2="{ky + 12 * math.sin(a):.1f}" stroke="{RED}" stroke-width="2.2" stroke-linecap="round"/>'
                    for a in [k * math.pi / 5 for k in range(10)])
    kuwait = f'<circle cx="{kx:.1f}" cy="{ky:.1f}" r="5" fill="{RED}"/>' + burst
    # drone track from across the Gulf
    track = (f'<path d="M{kx + 70:.1f} {ky + 12:.1f} Q{kx + 40:.1f} {ky - 8:.1f} {kx + 14:.1f} {ky:.1f}" stroke="{INK}" '
             f'stroke-width="1.5" stroke-dasharray="4 3" fill="none"/>'
             f'<g transform="translate({kx + 72:.1f} {ky + 13:.1f}) rotate(200)"><path d="M0 0 l-10 -4 l3 4 l-3 4 z" fill="{INK}"/></g>')
    refinery = (f'<g transform="translate({jx - 22:.1f} {jy - 14:.1f})">'
                '<rect x="10" y="4" width="6" height="16" fill="#5f6268"/><rect x="18" y="0" width="5" height="20" fill="#6f7279"/>'
                '<ellipse cx="30" cy="16" rx="8" ry="4" fill="#7f838a"/><rect x="22" y="16" width="16" height="4" fill="#7f838a"/>'
                '<path d="M18 0 q3 -12 9 -16 q-1 7 4 10 q3 -10 -1 -17 q11 6 9 23 z" fill="#f0821f"/>'
                '<path d="M21 0 q2 -6 5 -8 q0 4 3 5 z" fill="#ffd34d"/>'
                '<path d="M28 -18 q16 -8 30 -4" stroke="#444" stroke-width="7" fill="none" opacity=".45" stroke-linecap="round"/></g>')
    strikes = "".join(f'<g transform="translate({sx + dx:.1f} {sy + dy:.1f})"><circle r="4.2" fill="none" stroke="{RED}" stroke-width="1.6"/>'
                      f'<line x1="-6" y1="0" x2="6" y2="0" stroke="{RED}" stroke-width="1.2"/><line x1="0" y1="-6" x2="0" y2="6" stroke="{RED}" stroke-width="1.2"/></g>'
                      for dx, dy in ((0, 0), (-9, -11), (10, -6)))
    riyadh = (f'<circle cx="{rx:.1f}" cy="{ry:.1f}" r="2.6" fill="{INK}"/>')
    lab = ('font-family="Segoe UI, Arial" font-weight="800"')
    labels = (f'<text x="{kx - 8:.1f}" y="{ky + 4:.1f}" text-anchor="end" {lab} font-size="10" fill="{RED}">KUWAIT</text>'
              f'<text x="{jx - 26:.1f}" y="{jy + 3:.1f}" text-anchor="end" {lab} font-size="9" fill="#5a3a12">JAZAN</text>'
              f'<text x="{sx + 18:.1f}" y="{sy + 4:.1f}" {lab} font-size="9" fill="#5a3a12">YEMEN</text>'
              f'<text x="{rx + 5:.1f}" y="{ry + 3:.1f}" {lab} font-size="8" fill="#3a3a3a">RIYADH</text>'
              f'<text x="{_arabia(36.6, 22.6)[0]:.1f}" y="{_arabia(36.6, 22.6)[1]:.1f}" {lab} font-size="7.5" fill="#3e7390" '
              'transform="rotate(52 %.1f %.1f)">RED SEA</text>' % _arabia(36.6, 22.6)
              + f'<text x="{_arabia(52.8, 27.6)[0]:.1f}" y="{_arabia(52.8, 27.6)[1]:.1f}" {lab} font-size="7.5" fill="#3e7390">GULF</text>'
              f'<text x="{_arabia(49.5, 21.5)[0]:.1f}" y="{_arabia(49.5, 21.5)[1]:.1f}" {lab} font-size="10" fill="#9b7b3f" letter-spacing="1">SAUDI ARABIA</text>'
              f'<text x="{_arabia(56.5, 29.6)[0]:.1f}" y="{_arabia(56.5, 29.6)[1]:.1f}" {lab} font-size="8" fill="#8a7a5a">IRAN</text>')
    # no drone track is drawn: who launched the Kuwait drone is disputed (Iran denies it)
    del track
    return sea + land + kuwait + refinery + strikes + riyadh + labels


# ------------------------------------------------------------------ card scenes 200x84

def ecb():
    bg = '<rect width="200" height="84" fill="#dfe8f2"/>'
    tower = ('<rect x="64" y="10" width="34" height="74" fill="#2c4a73"/>'
             '<rect x="100" y="18" width="30" height="66" fill="#3a5d8c"/>'
             + _windows(66, 14, 30, 66, 4, 9, 55, 3) + _windows(102, 22, 26, 58, 3, 8, 55, 5))
    euro = ('<g transform="translate(160 40)"><circle r="22" fill="#f4c430"/>'
            '<text x="0" y="9" text-anchor="middle" font-family="Georgia" font-weight="700" font-size="28" fill="#5a4300">€</text></g>')
    flag = ('<rect x="12" y="20" width="36" height="24" fill="#c60b1e"/><rect x="12" y="26" width="36" height="12" fill="#ffc400"/>'
            '<rect x="10" y="18" width="2" height="60" fill="#666"/>')
    ground = '<rect x="0" y="80" width="200" height="4" fill="#9aa7b6"/>'
    return bg + tower + euro + flag + ground


def bok():
    bg = '<rect width="200" height="84" fill="#eef1f6"/>'
    grid = "".join(f'<line x1="14" y1="{y}" x2="190" y2="{y}" stroke="#cfd6e2" stroke-width="1"/>' for y in (20, 40, 60))
    bars = ""
    vals = [44, 40, 36, 36, 30, 22]
    for i, v in enumerate(vals):
        col = RED if i == len(vals) - 1 else "#2b4b78"
        bars += f'<rect x="{22 + i * 26}" y="{v}" width="16" height="{76 - v}" fill="{col}"/>'
    arrow = (f'<path d="M150 20 l10 -10 l10 10 z" fill="{RED}"/>'
             '<path d="M160 14 v8" stroke="#c4262e" stroke-width="3"/>')
    # taeguk circle (simple yin-yang of red and blue)
    tg = ('<g transform="translate(176 56)"><circle r="12" fill="#fff" stroke="#999" stroke-width=".6"/>'
          '<path d="M-9 0 a9 9 0 0 1 18 0 a4.5 4.5 0 0 1 -9 0 a4.5 4.5 0 0 0 -9 0 z" fill="#cd2e3a"/>'
          '<path d="M9 0 a9 9 0 0 1 -18 0 a4.5 4.5 0 0 1 9 0 a4.5 4.5 0 0 0 9 0 z" fill="#0047a0"/></g>')
    base = '<rect x="14" y="76" width="176" height="2" fill="#555"/>'
    return bg + grid + bars + base + arrow + tg


def sats():
    bg = '<rect width="200" height="84" fill="#0d1630"/>'
    stars = "".join(f'<circle cx="{(i * 37) % 200}" cy="{(i * 53) % 84}" r=".8" fill="#fff" opacity=".7"/>' for i in range(40))
    earth = ('<circle cx="100" cy="120" r="72" fill="#2e6fb5"/>'
             '<path d="M40 86 q20 -14 40 -6 q10 10 30 2 q16 -10 34 0 q10 8 20 6" fill="#3e9a5a"/>')
    swarm = ""
    for ring, (rx, ry, n) in enumerate(((92, 54, 26), (80, 42, 22), (68, 32, 18))):
        swarm += f'<ellipse cx="100" cy="100" rx="{rx}" ry="{ry}" fill="none" stroke="#7ea2d6" stroke-width=".6" opacity=".6"/>'
        for k in range(n):
            a = math.pi + k * math.pi / (n - 1)
            x, y = 100 + rx * math.cos(a), 100 + ry * math.sin(a)
            swarm += f'<rect x="{x - 1.6:.1f}" y="{y - 1:.1f}" width="3.2" height="2" fill="#f3d36b"/>'
    big = ('<g transform="translate(150 24)"><rect x="-4" y="-3" width="8" height="6" fill="#d9dde5"/>'
           '<rect x="-20" y="-2.5" width="14" height="5" fill="#3b6fd6"/><rect x="6" y="-2.5" width="14" height="5" fill="#3b6fd6"/></g>')
    return bg + stars + earth + swarm + big


def cairo():
    bg = '<rect width="200" height="84" fill="#e8d9bf"/>'
    smoke = '<path d="M60 40 q-10 -20 10 -30 q20 -10 40 0 q24 -6 30 12" fill="#5b5552" opacity=".8"/>'
    road = ('<polygon points="0,58 200,50 200,84 0,84" fill="#4a4a4d"/>'
            '<polyline points="0,70 200,64" stroke="#e8e2d0" stroke-width="2" stroke-dasharray="10 8"/>'
            '<polygon points="0,56 200,48 200,51 0,59" fill="#9a9690"/>')
    truck = ('<g transform="translate(70 42)"><rect x="0" y="4" width="52" height="16" rx="7" fill="#2f2b28"/>'
             '<rect x="54" y="8" width="14" height="12" fill="#3a3430"/>'
             '<circle cx="10" cy="22" r="4" fill="#111"/><circle cx="44" cy="22" r="4" fill="#111"/><circle cx="60" cy="22" r="4" fill="#111"/>'
             '<path d="M6 4 q6 -18 14 -10 q4 -12 12 -4 q8 -14 14 4" fill="#f08a24"/></g>')
    car = ('<g transform="translate(140 56)"><rect x="0" y="4" width="26" height="9" rx="3" fill="#3a3a3a"/>'
           '<circle cx="6" cy="14" r="3" fill="#111"/><circle cx="20" cy="14" r="3" fill="#111"/></g>')
    return bg + smoke + road + truck + car


def bangkok():
    bg = '<rect width="200" height="84" fill="#f0d7b8"/>'
    smoke = ('<path d="M70 44 q-14 -18 4 -30 q14 -12 34 -4 q22 -10 40 4 q14 12 6 26" fill="#3f3a38" opacity=".85"/>')
    tanks = ('<rect x="20" y="50" width="44" height="30" fill="#d6d8dc"/><ellipse cx="42" cy="50" rx="22" ry="5" fill="#eceef1"/>'
             '<rect x="120" y="54" width="40" height="26" fill="#d6d8dc"/><ellipse cx="140" cy="54" rx="20" ry="4.5" fill="#eceef1"/>'
             '<rect x="70" y="40" width="10" height="40" fill="#8b8f96"/><rect x="84" y="48" width="30" height="32" fill="#a3a7ae"/>')
    fire = ('<path d="M84 48 q4 -22 14 -26 q-2 10 6 14 q4 -16 0 -22 q16 10 10 34 z" fill="#f3792b"/>'
            '<path d="M92 48 q3 -10 7 -12 q0 5 4 6 z" fill="#ffd34d"/>')
    ground = '<rect x="0" y="80" width="200" height="4" fill="#7b6a55"/>'
    return bg + smoke + tanks + fire + ground


def ibiza():
    bg = '<rect width="200" height="84" fill="#bfe0ee"/>'
    island = '<path d="M0 42 q30 -14 60 -4 q20 -8 40 2 L100 46 H0 Z" fill="#7aa36b"/>'
    sea = '<rect x="0" y="46" width="200" height="38" fill="#2f78a8"/>'
    ship = ('<g transform="translate(118 46) rotate(-18)"><path d="M-40 0 h70 l-10 14 h-52 z" fill="#3a3d44"/>'
            '<rect x="14" y="-10" width="12" height="10" fill="#e8e3d8"/><rect x="18" y="-16" width="3" height="6" fill="#c4262e"/></g>')
    slick = '<ellipse cx="120" cy="66" rx="58" ry="7" fill="#1b2a35" opacity=".55"/>'
    waves = "".join(f'<path d="M{x} 74 q6 -4 12 0" stroke="#d7eef8" stroke-width="1.4" fill="none"/>' for x in range(4, 200, 22))
    boat = ('<g transform="translate(40 56)"><path d="M0 0 h22 l-4 6 h-14 z" fill="#f05a28"/>'
            '<rect x="6" y="-6" width="8" height="6" fill="#fff"/></g>')
    return bg + island + sea + slick + ship + waves + boat


def ballot():
    bg = '<rect width="200" height="84" fill="#f1e6d0"/>'
    box = ('<rect x="34" y="32" width="58" height="42" fill="#2f4a6e"/><rect x="34" y="32" width="58" height="8" fill="#22385a"/>'
           '<rect x="50" y="34" width="26" height="3" fill="#0d1a2c"/>'
           '<rect x="54" y="13" width="18" height="23" fill="#fff" stroke="#888" stroke-width=".6"/>'
           '<path d="M58 23 l4 4 l7 -9" stroke="#c4262e" stroke-width="2.4" fill="none"/>')
    lock = ('<g stroke="#c4262e" stroke-width="5" stroke-linecap="round"><line x1="38" y1="36" x2="88" y2="72"/></g>')
    cal = ('<g transform="translate(104 12)"><rect width="56" height="46" fill="#fff" stroke="#777" stroke-width=".8"/>'
           '<rect width="56" height="13" fill="#c4262e"/>'
           '<text x="28" y="10" text-anchor="middle" font-family="Segoe UI, Arial" font-weight="700" font-size="8.5" fill="#fff">NOV</text>'
           '<text x="28" y="37" text-anchor="middle" font-family="Georgia" font-weight="700" font-size="19" fill="#1c1d21">2028</text></g>')
    # Guinea-Bissau flag
    flag = ('<g transform="translate(166 14)"><rect width="10" height="16" fill="#ce1126"/><rect x="10" width="18" height="8" fill="#fcd116"/>'
            '<rect x="10" y="8" width="18" height="8" fill="#009e49"/><circle cx="5" cy="8" r="2.6" fill="#000"/>'
            '<rect x="-1.5" y="0" width="1.5" height="44" fill="#666"/></g>')
    return bg + box + lock + cal + flag


def factory():
    bg = '<rect width="200" height="84" fill="#e6ecef"/>'
    bldg = ('<polygon points="10,40 40,26 40,40 70,26 70,40 100,26 100,40 130,26 130,80 10,80" fill="#8b6f5a"/>'
            '<rect x="140" y="12" width="10" height="68" fill="#6b5546"/>')
    shutters = "".join(f'<rect x="{x}" y="52" width="22" height="28" fill="#b9bec4"/>'
                       + "".join(f'<line x1="{x}" y1="{y}" x2="{x + 22}" y2="{y}" stroke="#8f959c" stroke-width="1"/>' for y in range(55, 80, 4))
                       for x in (18, 54, 90))
    sign = ('<rect x="152" y="36" width="44" height="18" fill="#c4262e"/>'
            '<text x="174" y="49" text-anchor="middle" font-family="Segoe UI, Arial" font-weight="800" font-size="10" fill="#fff">CLOSED</text>')
    people = "".join(f'<circle cx="{x}" cy="68" r="3.4" fill="#2a2a2a"/><rect x="{x - 3}" y="71" width="6" height="9" fill="#2a2a2a"/>'
                     for x in (150, 160, 170, 180, 190))
    return bg + bldg + shutters + sign + people


def gaza():
    bg = '<rect width="200" height="84" fill="#e5dccd"/>'
    smoke = '<path d="M110 36 q-8 -18 8 -26 q18 -8 32 4 q16 -4 18 12" fill="#6c6560" opacity=".75"/>'
    ruins = ('<polygon points="10,80 10,40 34,40 34,54 46,54 46,30 70,30 70,80" fill="#bfb3a1"/>'
             '<polygon points="80,80 84,52 100,48 112,60 126,44 150,52 156,80" fill="#a89a85"/>'
             '<polygon points="160,80 160,46 190,46 190,80" fill="#c7bba9"/>'
             '<polygon points="96,80 108,66 124,72 140,64 156,80" fill="#8f826f"/>')
    holes = "".join(f'<rect x="{x}" y="{y}" width="6" height="6" fill="#3c3732"/>'
                    for x, y in ((16, 46), (24, 60), (52, 36), (60, 52), (166, 52), (178, 62)))
    return bg + smoke + ruins + holes


def tankers():
    sea = '<rect width="200" height="84" fill="#5a8fb0"/>'
    coast = '<path d="M120 0 H200 V30 Q176 40 160 26 Q140 12 120 0 Z" fill="#cdb98b"/>'
    t1 = ('<g transform="translate(30 50)"><path d="M0 0 h70 l-8 12 h-56 z" fill="#2f3239"/>'
          '<rect x="52" y="-9" width="10" height="9" fill="#e9e5dc"/></g>')
    splash = ('<path d="M46 50 q4 -24 10 -30 q2 14 8 6 q2 -14 -2 -22 q14 14 6 46 z" fill="#ffffff" opacity=".9"/>'
              '<path d="M50 50 q6 -14 12 -16 q2 8 6 10 z" fill="#f08a24"/>')
    t2 = ('<g transform="translate(126 58) scale(.7)"><path d="M0 0 h70 l-8 12 h-56 z" fill="#2f3239"/>'
          '<rect x="52" y="-9" width="10" height="9" fill="#e9e5dc"/></g>'
          '<path d="M134 58 q2 -12 6 -14 q1 6 4 4 q0 -8 -2 -12 q8 8 4 22 z" fill="#f3792b"/>')
    mine = ('<g transform="translate(100 74)"><circle r="6" fill="#222"/>'
            + "".join(f'<line x1="0" y1="0" x2="{9 * math.cos(a):.1f}" y2="{9 * math.sin(a):.1f}" stroke="#222" stroke-width="1.6"/>'
                      for a in [k * math.pi / 4 for k in range(8)]) + '</g>')
    return sea + coast + t1 + splash + t2 + mine


def ebola():
    """A field clinic in eastern Congo: tent with a red cross, a responder in protective gear, the virus."""
    bg = '<rect width="200" height="84" fill="#e9efe6"/><rect x="0" y="70" width="200" height="14" fill="#9b7d57"/>'
    hills = '<path d="M0 54 q30 -16 60 -4 q30 -14 64 0 q40 -16 76 2 V72 H0 Z" fill="#6f9a5a"/>'
    tent = ('<polygon points="96,72 124,30 152,72" fill="#f4f1ea" stroke="#9a9488" stroke-width="1"/>'
            '<polygon points="124,30 152,72 172,72 146,32" fill="#d9d4c8"/>'
            '<rect x="118" y="44" width="12" height="4" fill="#c4262e"/><rect x="122" y="40" width="4" height="12" fill="#c4262e"/>'
            '<polygon points="118,72 124,58 130,72" fill="#5c564c"/>')
    suit = ('<g transform="translate(72 34)"><rect x="-8" y="8" width="16" height="22" rx="5" fill="#fafafa" stroke="#aaa" stroke-width=".8"/>'
            '<circle cx="0" cy="3" r="7.5" fill="#fafafa" stroke="#aaa" stroke-width=".8"/>'
            '<rect x="-5" y="0" width="10" height="5" rx="2" fill="#5aa3d8"/>'
            '<rect x="-7" y="30" width="5" height="8" fill="#f1c232"/><rect x="2" y="30" width="5" height="8" fill="#f1c232"/>'
            '<rect x="-13" y="10" width="5" height="14" rx="2" fill="#fafafa" stroke="#aaa" stroke-width=".8"/>'
            '<rect x="8" y="10" width="5" height="14" rx="2" fill="#fafafa" stroke="#aaa" stroke-width=".8"/>'
            '<rect x="-10" y="22" width="4" height="4" fill="#2e7d4f"/><rect x="9" y="22" width="4" height="4" fill="#2e7d4f"/></g>')
    virus = ('<path d="M168 22 q-14 -2 -14 -12 q0 -8 8 -8 q8 0 8 7" stroke="#c4262e" stroke-width="3.2" fill="none" stroke-linecap="round"/>'
             '<path d="M30 30 q-10 4 -14 -4 q-3 -8 5 -10 q8 -1 8 6 q0 8 -10 12" stroke="#c4262e" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".85"/>')
    return bg + hills + tent + suit + virus


def kyiv():
    """Kyiv at night: missile trails over a shopping centre, drones overhead, smoke and fire."""
    bg = ('<defs><linearGradient id="kvsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101a33"/>'
          '<stop offset="1" stop-color="#2d3c5e"/></linearGradient></defs><rect width="200" height="84" fill="url(#kvsky)"/>')
    trails = ('<path d="M190 2 Q150 14 128 42" stroke="#f3c26b" stroke-width="1.6" fill="none" stroke-dasharray="3 2"/>'
              '<path d="M200 20 Q170 26 150 44" stroke="#f3c26b" stroke-width="1.2" fill="none" stroke-dasharray="3 2" opacity=".7"/>')
    drones = "".join(f'<g transform="translate({x} {y})"><path d="M0 0 l-8 -3 l2 3 l-2 3 z" fill="#c9d3e6"/></g>'
                     for x, y in ((40, 14), (62, 8), (84, 18)))
    city = ('<rect x="0" y="52" width="26" height="32" fill="#1a2238"/><rect x="28" y="44" width="20" height="40" fill="#1f2944"/>'
            '<rect x="160" y="48" width="18" height="36" fill="#1f2944"/><rect x="180" y="40" width="20" height="44" fill="#1a2238"/>'
            + _windows(2, 56, 22, 26, 3, 4, 30, 21) + _windows(30, 48, 16, 34, 2, 5, 30, 23)
            + _windows(162, 52, 14, 30, 2, 4, 30, 25) + _windows(182, 44, 16, 38, 2, 5, 30, 27))
    # shopping centre: low wide block with a glass front, hit at the right end
    mall = ('<rect x="60" y="54" width="94" height="30" fill="#4a5470"/><rect x="60" y="54" width="94" height="5" fill="#363e55"/>'
            + "".join(f'<rect x="{64 + i * 12}" y="62" width="9" height="14" fill="#7fa3c9" opacity=".75"/>' for i in range(7))
            + '<polygon points="128,54 154,54 154,84 140,84 136,64" fill="#2a2a30"/>')
    fire = ('<path d="M128 56 q4 -16 12 -20 q-1 8 5 10 q4 -12 0 -18 q14 8 10 28 z" fill="#f0701f"/>'
            '<path d="M134 56 q3 -8 7 -10 q0 5 4 6 z" fill="#ffd34d"/>'
            '<path d="M138 34 q-6 -16 8 -24 q14 -6 24 4" fill="#5d5a62" opacity=".7"/>')
    ground = '<rect x="0" y="82" width="200" height="2" fill="#0c1222"/>'
    return bg + trails + drones + city + mall + fire + ground


SCENES = {f.__name__: f for f in (storm, summit, gulf, ecb, bok, sats, cairo, bangkok, ebola, ibiza, kyiv, ballot,
                                   factory, gaza, tankers)}


def scene(name, w, h):
    return (f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" '
            f'xmlns="http://www.w3.org/2000/svg">{SCENES[name]()}</svg>')
