"""SmartyClub Pastel Visual Diagram Library (SVG) for Primary School Memorators.
Reusable vector illustrations: Base-10 blocks, vertical abacus, even/odd pairs,
fraction pies, friendly 2D shapes, symmetry axes, labeled 3D solids, unrolled perimeter,
centimeter ruler, and bar charts.
"""
import math

# Pastel SmartyClub palette
CYAN = "#2B9FD6"
CYAN_PALE = "#EAF7FD"
CYAN_DARK = "#176B96"
ROSE = "#D94C7A"
ROSE_PALE = "#FCEEF3"
LAV = "#7F5AC9"
LAV_PALE = "#F1ECFA"
HONEY = "#E59535"
HONEY_PALE = "#FEF3E2"
MINT = "#3B7A1A"
MINT_PALE = "#E5F5DA"
INK = "#2C2847"
MUTED = "#6E6885"


def base10_overview_svg() -> str:
    """Visual Base-10 blocks: 10 units -> 1 ten rod, 10 tens -> 1 hundred flat, plus 1000 cube."""
    parts = ['<svg viewBox="0 0 360 118" width="100%" style="display:block; max-height:36mm;">']

    # 1) 10 unit cubes (2x5) in Rose
    for r in range(2):
        for c in range(5):
            x, y = 6 + c * 11, 14 + r * 11
            parts.append(f'<rect x="{x}" y="{y}" width="8.5" height="8.5" rx="1.5" fill="{ROSE}" stroke="#FFFFFF" stroke-width="0.6"/>')
    parts.append(f'<text x="33" y="47" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="700" fill="{ROSE}">10 unități</text>')
    # Arrow -> 1 ten rod
    parts.append(f'<line x1="65" y1="24" x2="82" y2="24" stroke="{INK}" stroke-width="1.4"/>')
    parts.append(f'<polygon points="82,21 88,24 82,27" fill="{INK}"/>')
    # 1 ten rod (10 stacked segments in Cyan)
    rx = 94
    for i in range(10):
        parts.append(f'<rect x="{rx}" y="{6 + i*4.2}" width="9" height="4.2" fill="{CYAN}" stroke="#FFFFFF" stroke-width="0.5"/>')
    parts.append(f'<text x="98.5" y="59" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="700" fill="{CYAN_DARK}">1 zece</text>')

    # 2) 10 ten rods -> 1 hundred flat (Mint)
    for c in range(5):
        x = 128 + c * 9
        for i in range(10):
            parts.append(f'<rect x="{x}" y="{6 + i*4.2}" width="6.5" height="4.2" fill="{CYAN}" stroke="#FFFFFF" stroke-width="0.4"/>')
    parts.append(f'<text x="150" y="59" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="700" fill="{CYAN_DARK}">10 zeci =</text>')
    parts.append(f'<line x1="176" y1="27" x2="190" y2="27" stroke="{INK}" stroke-width="1.4"/>')
    parts.append(f'<polygon points="190,24 196,27 190,30" fill="{INK}"/>')
    # 10x10 Hundred flat (Mint)
    hx, hy = 202, 7
    parts.append(f'<rect x="{hx}" y="{hy}" width="42" height="42" rx="1.5" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="1.3"/>')
    for k in range(1, 10):
        parts.append(f'<line x1="{hx + k*4.2:.1f}" y1="{hy}" x2="{hx + k*4.2:.1f}" y2="{hy+42}" stroke="{MINT}" stroke-width="0.45" opacity="0.65"/>')
        parts.append(f'<line x1="{hx}" y1="{hy + k*4.2:.1f}" x2="{hx+42}" y2="{hy + k*4.2:.1f}" stroke="{MINT}" stroke-width="0.45" opacity="0.65"/>')
    parts.append(f'<text x="223" y="60" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="700" fill="{MINT}">1 sută (100)</text>')

    # 3) Arrow -> 1000 cube (Honey isometric)
    parts.append(f'<line x1="250" y1="27" x2="266" y2="27" stroke="{INK}" stroke-width="1.4"/>')
    parts.append(f'<polygon points="266,24 272,27 266,30" fill="{INK}"/>')
    parts.append(f'<text x="260" y="21" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.5" font-weight="700" fill="{MUTED}">×10</text>')

    # Isometric 1000 cube
    cx, cy, s, dx, dy = 282, 18, 38, 13, -10
    # Top face
    parts.append(f'<polygon points="{cx},{cy} {cx+dx},{cy+dy} {cx+s+dx},{cy+dy} {cx+s},{cy}" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="1.2"/>')
    # Right face
    parts.append(f'<polygon points="{cx+s},{cy} {cx+s+dx},{cy+dy} {cx+s+dx},{cy+s+dy} {cx+s},{cy+s}" fill="#F6C57D" stroke="{HONEY}" stroke-width="1.2"/>')
    # Front face
    parts.append(f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" fill="{HONEY}" stroke="#FFFFFF" stroke-width="0.6" opacity="0.9"/>')
    for k in range(1, 5):
        off = k * (s / 5)
        parts.append(f'<line x1="{cx+off:.1f}" y1="{cy}" x2="{cx+off:.1f}" y2="{cy+s}" stroke="#FFFFFF" stroke-width="0.55" opacity="0.7"/>')
        parts.append(f'<line x1="{cx}" y1="{cy+off:.1f}" x2="{cx+s}" y2="{cy+off:.1f}" stroke="#FFFFFF" stroke-width="0.55" opacity="0.7"/>')
    parts.append(f'<text x="307" y="68" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="#B56B14">1 mie (1.000)</text>')

    # Bottom summary strip
    parts.append(f'<rect x="6" y="79" width="348" height="30" rx="5" fill="#F6F4FB" stroke="#E2DCF0" stroke-width="0.9"/>')
    parts.append(f'<text x="180" y="92" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.2" font-weight="700" fill="{INK}">10 unități = 1 zece   ·   10 zeci = 1 sută   ·   10 sute = 1 mie</text>')
    parts.append(f'<text x="180" y="103" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" fill="{MUTED}">Fiecare ordin din stânga este de 10 ori mai mare decât cel din dreapta!</text>')
    parts.append('</svg>')
    return "".join(parts)


def abacus_svg(digits: list[int], labels: list[str] | None = None, width: int = 136) -> str:
    """Vertical color-coded abacus (e.g. [4, 2, 5] for S | Z | U)."""
    n = len(digits)
    labels = labels or (["M", "S", "Z", "U"][-n:])
    colors = [HONEY, MINT, CYAN, ROSE][-n:]
    col_w = 34
    vw = n * col_w + 16
    vh = 104
    parts = [f'<svg viewBox="0 0 {vw} {vh}" width="{width}" style="display:block; margin:0 auto;">']
    # Base bar
    parts.append(f'<rect x="6" y="72" width="{vw-12}" height="24" rx="4" fill="#F4F2FA" stroke="#D9D3EA" stroke-width="1"/>')
    for idx, (d, lbl, col) in enumerate(zip(digits, labels, colors)):
        x = 8 + idx * col_w + col_w / 2
        # Rod
        parts.append(f'<line x1="{x}" y1="10" x2="{x}" y2="72" stroke="#C5BDD9" stroke-width="2.2" stroke-linecap="round"/>')
        # Beads (bottom up)
        for b in range(min(d, 9)):
            by = 66 - b * 6.2
            parts.append(f'<rect x="{x-9}" y="{by-2.6}" width="18" height="5.2" rx="2.6" fill="{col}" stroke="#FFFFFF" stroke-width="0.6"/>')
        # Header badge + digit
        parts.append(f'<rect x="{x-12}" y="74.5" width="24" height="9.5" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{x}" y="81.6" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="800" fill="#FFFFFF">{lbl}</text>')
        parts.append(f'<text x="{x}" y="93.5" text-anchor="middle" font-family="Fraunces,serif" font-size="10.5" font-weight="700" fill="{INK}">{d}</text>')
    parts.append('</svg>')
    return "".join(parts)


def even_odd_pairs_svg(n: int, color: str = CYAN) -> str:
    """Visual 2-by-2 bead pairing to show Even (fără rest) vs Odd (1 fără pereche)."""
    pairs = n // 2
    rem = n % 2
    cols = pairs + rem
    vw = max(110, cols * 24 + 14)
    parts = [f'<svg viewBox="0 0 {vw} 46" width="{min(130, vw)}" height="42" style="display:block; margin:1mm auto;">']
    for c in range(pairs):
        x = 12 + c * 24
        parts.append(f'<rect x="{x-7}" y="5" width="14" height="34" rx="7" fill="{CYAN_PALE if color==CYAN else ROSE_PALE}" stroke="{color}" stroke-width="0.9"/>')
        parts.append(f'<circle cx="{x}" cy="14" r="4.3" fill="{color}"/>')
        parts.append(f'<circle cx="{x}" cy="30" r="4.3" fill="{color}"/>')
    if rem:
        x = 12 + pairs * 24
        parts.append(f'<rect x="{x-7}" y="5" width="14" height="34" rx="7" fill="none" stroke="{ROSE}" stroke-width="1" stroke-dasharray="2.5 2"/>')
        parts.append(f'<circle cx="{x}" cy="14" r="4.3" fill="{ROSE}"/>')
        parts.append(f'<text x="{x}" y="33" text-anchor="middle" font-family="Inter,sans-serif" font-size="9" font-weight="800" fill="{ROSE}">?</text>')
    parts.append('</svg>')
    return "".join(parts)


def fraction_pie_svg(num: int, den: int, size: int = 62, fill: str = ROSE, empty: str = "#FFFFFF") -> str:
    """Clean pizza/pie circle split into `den` equal slices with `num` slices shaded."""
    cx, cy, r = 40.0, 40.0, 32.0
    parts = [f'<svg viewBox="0 0 80 80" width="{size}" height="{size}" style="display:block; margin:0 auto;">']
    if den <= 1:
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill if num >= 1 else empty}" stroke="{INK}" stroke-width="1.8"/>')
    else:
        for i in range(den):
            a0 = math.radians(i * (360.0 / den) - 90.0)
            a1 = math.radians((i + 1) * (360.0 / den) - 90.0)
            x1, y1 = cx + r * math.cos(a0), cy + r * math.sin(a0)
            x2, y2 = cx + r * math.cos(a1), cy + r * math.sin(a1)
            large = 1 if (360.0 / den) > 180 else 0
            c = fill if i < num else empty
            parts.append(
                f'<path d="M {cx} {cy} L {x1:.2f} {y1:.2f} A {r} {r} 0 {large} 1 {x2:.2f} {y2:.2f} Z" '
                f'fill="{c}" stroke="{INK}" stroke-width="1.5"/>'
            )
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    parts.append('</svg>')
    return "".join(parts)


def friendly_2d_svg(kind: str, size: int = 62) -> str:
    """Friendly smiling 2D shapes for lower grades (patrat, dreptunghi, triunghi, cerc)."""
    parts = [f'<svg viewBox="0 0 84 68" width="{size+12}" height="{size}" style="display:block; margin:0 auto;">']
    if kind == "patrat":
        parts.append(f'<rect x="17" y="8" width="50" height="50" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="2.4"/>')
        ey, my = 29, 39
    elif kind == "dreptunghi":
        parts.append(f'<rect x="7" y="14" width="70" height="40" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="2.4"/>')
        ey, my = 31, 41
    elif kind == "triunghi":
        parts.append(f'<polygon points="42,7 75,58 9,58" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="2.4" stroke-linejoin="miter"/>')
        ey, my = 39, 47
    else:  # cerc
        parts.append(f'<circle cx="42" cy="34" r="25" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="2.4"/>')
        ey, my = 30, 40
    # Cute face
    parts.append(f'<circle cx="34" cy="{ey}" r="2.6" fill="{INK}"/><circle cx="50" cy="{ey}" r="2.6" fill="{INK}"/>')
    parts.append(f'<circle cx="34.9" cy="{ey-0.8}" r="0.9" fill="#FFFFFF"/><circle cx="50.9" cy="{ey-0.8}" r="0.9" fill="#FFFFFF"/>')
    parts.append(f'<path d="M 36 {my} Q 42 {my+5.5} 48 {my}" fill="none" stroke="{INK}" stroke-width="1.9" stroke-linecap="round"/>')
    parts.append('</svg>')
    return "".join(parts)


def perimeter_unrolled_svg() -> str:
    """Visual unrolled perimeter: rectangle (3cm x 2cm) + triangle (2cm) unfolded onto straight segments!"""
    parts = ['<svg viewBox="0 0 360 112" width="100%" style="display:block; max-height:35mm;">']
    # Left: Rectangle 3cm x 2cm
    rx, ry, rw, rh = 24, 14, 78, 46
    parts.append(f'<line x1="{rx}" y1="{ry}" x2="{rx+rw}" y2="{ry}" stroke="{CYAN}" stroke-width="3.2" stroke-linecap="round"/>')
    parts.append(f'<line x1="{rx+rw}" y1="{ry}" x2="{rx+rw}" y2="{ry+rh}" stroke="{ROSE}" stroke-width="3.2" stroke-linecap="round"/>')
    parts.append(f'<line x1="{rx+rw}" y1="{ry+rh}" x2="{rx}" y2="{ry+rh}" stroke="{CYAN}" stroke-width="3.2" stroke-linecap="round"/>')
    parts.append(f'<line x1="{rx}" y1="{ry+rh}" x2="{rx}" y2="{ry}" stroke="{ROSE}" stroke-width="3.2" stroke-linecap="round"/>')
    parts.append(f'<text x="{rx+rw/2}" y="10" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="700" fill="{CYAN_DARK}">3 cm</text>')
    parts.append(f'<text x="{rx+rw+14}" y="{ry+rh/2+3}" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="700" fill="{ROSE}">2 cm</text>')
    parts.append(f'<text x="{rx+rw/2}" y="{ry+rh+11}" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="700" fill="{CYAN_DARK}">3 cm</text>')
    parts.append(f'<text x="{rx-12}" y="{ry+rh/2+3}" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="700" fill="{ROSE}">2 cm</text>')

    # Unrolled straight line for rectangle on the right!
    ux, uy = 148, 34
    segs = [(48, CYAN, "3 cm"), (32, ROSE, "2 cm"), (48, CYAN, "3 cm"), (32, ROSE, "2 cm")]
    parts.append(f'<text x="{ux}" y="14" font-family="Inter,sans-serif" font-size="7.8" font-weight="700" fill="{MUTED}">DESFĂȘURAT PE O LINIE DREAPTĂ:</text>')
    cur = ux
    for w, col, lbl in segs:
        parts.append(f'<line x1="{cur}" y1="{uy}" x2="{cur+w}" y2="{uy}" stroke="{col}" stroke-width="4" stroke-linecap="round"/>')
        parts.append(f'<circle cx="{cur}" cy="{uy}" r="2.3" fill="{INK}"/>')
        parts.append(f'<text x="{cur+w/2}" y="{uy-7}" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="700" fill="{col}">{lbl}</text>')
        cur += w + 3
    parts.append(f'<circle cx="{cur-3}" cy="{uy}" r="2.3" fill="{INK}"/>')
    parts.append(f'<text x="{ux}" y="53" font-family="Fraunces,serif" font-size="10.5" font-weight="700" fill="{INK}">P = 3 + 2 + 3 + 2 = <tspan fill="{CYAN_DARK}">10 cm</tspan></text>')

    # Bottom row: Triangle 3+3+3 = 9 cm unrolled
    parts.append(f'<line x1="10" y1="68" x2="350" y2="68" stroke="#E5E0F0" stroke-width="0.9"/>')
    tx, ty = 34, 102
    parts.append(f'<line x1="{tx}" y1="{ty}" x2="{tx+48}" y2="{ty}" stroke="{LAV}" stroke-width="2.8" stroke-linecap="round"/>')
    parts.append(f'<line x1="{tx}" y1="{ty}" x2="{tx+24}" y2="{ty-26}" stroke="{HONEY}" stroke-width="2.8" stroke-linecap="round"/>')
    parts.append(f'<line x1="{tx+48}" y1="{ty}" x2="{tx+24}" y2="{ty-26}" stroke="{MINT}" stroke-width="2.8" stroke-linecap="round"/>')
    parts.append(f'<text x="{tx+24}" y="{ty+9}" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="700" fill="{LAV}">3 cm</text>')
    parts.append(f'<text x="{tx+2}" y="{ty-13}" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="700" fill="{HONEY}">3 cm</text>')
    parts.append(f'<text x="{tx+47}" y="{ty-13}" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="700" fill="{MINT}">3 cm</text>')

    cur = ux
    uy2 = 90
    for w, col, lbl in [(46, HONEY, "3 cm"), (46, MINT, "3 cm"), (46, LAV, "3 cm")]:
        parts.append(f'<line x1="{cur}" y1="{uy2}" x2="{cur+w}" y2="{uy2}" stroke="{col}" stroke-width="4" stroke-linecap="round"/>')
        parts.append(f'<circle cx="{cur}" cy="{uy2}" r="2.2" fill="{INK}"/>')
        parts.append(f'<text x="{cur+w/2}" y="{uy2-6}" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.4" font-weight="700" fill="{col}">{lbl}</text>')
        cur += w + 3
    parts.append(f'<circle cx="{cur-3}" cy="{uy2}" r="2.2" fill="{INK}"/>')
    parts.append(f'<text x="{cur+8}" y="{uy2+3}" font-family="Fraunces,serif" font-size="10" font-weight="700" fill="{INK}">= <tspan fill="{LAV}">9 cm</tspan></text>')
    parts.append('</svg>')
    return "".join(parts)


def solid_3d_svg(kind: str, size: int = 72, labeled: bool = False) -> str:
    """Isometric 3D solids with dashed hidden edges: cub, cuboid, cilindru, con, sfera."""
    parts = [f'<svg viewBox="0 0 100 82" width="{size}" height="{int(size*0.82)}" style="display:block; margin:0 auto;">']
    if kind == "cub":
        # Back dashed
        parts.append(f'<rect x="34" y="10" width="40" height="40" fill="{CYAN_PALE}" fill-opacity="0.5" stroke="{CYAN}" stroke-width="1.2" stroke-dasharray="3 2"/>')
        parts.append(f'<line x1="20" y1="64" x2="34" y2="50" stroke="{CYAN}" stroke-width="1.2" stroke-dasharray="3 2"/>')
        # Front solid
        parts.append(f'<rect x="20" y="24" width="40" height="40" fill="{CYAN_PALE}" fill-opacity="0.7" stroke="{CYAN_DARK}" stroke-width="1.8"/>')
        parts.append(f'<line x1="20" y1="24" x2="34" y2="10" stroke="{CYAN_DARK}" stroke-width="1.8"/>')
        parts.append(f'<line x1="60" y1="24" x2="74" y2="10" stroke="{CYAN_DARK}" stroke-width="1.8"/>')
        parts.append(f'<line x1="60" y1="64" x2="74" y2="50" stroke="{CYAN_DARK}" stroke-width="1.8"/>')
        parts.append(f'<line x1="34" y1="10" x2="74" y2="10" stroke="{CYAN_DARK}" stroke-width="1.8"/>')
        parts.append(f'<line x1="74" y1="10" x2="74" y2="50" stroke="{CYAN_DARK}" stroke-width="1.8"/>')
        if labeled:
            parts.append(f'<circle cx="20" cy="64" r="3" fill="{ROSE}"/>')
            parts.append(f'<text x="10" y="76" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{ROSE}">Vârf</text>')
            parts.append(f'<text x="40" y="47" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{CYAN_DARK}">Față</text>')
            parts.append(f'<text x="86" y="34" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="800" fill="{LAV}">Muchie</text>')
    elif kind == "cuboid":
        parts.append(f'<rect x="26" y="14" width="58" height="32" fill="{LAV_PALE}" fill-opacity="0.5" stroke="{LAV}" stroke-width="1.2" stroke-dasharray="3 2"/>')
        parts.append(f'<line x1="12" y1="60" x2="26" y2="46" stroke="{LAV}" stroke-width="1.2" stroke-dasharray="3 2"/>')
        parts.append(f'<rect x="12" y="28" width="58" height="32" fill="{LAV_PALE}" fill-opacity="0.72" stroke="{LAV}" stroke-width="1.8"/>')
        parts.append(f'<line x1="12" y1="28" x2="26" y2="14" stroke="{LAV}" stroke-width="1.8"/>')
        parts.append(f'<line x1="70" y1="28" x2="84" y2="14" stroke="{LAV}" stroke-width="1.8"/>')
        parts.append(f'<line x1="70" y1="60" x2="84" y2="46" stroke="{LAV}" stroke-width="1.8"/>')
        parts.append(f'<line x1="26" y1="14" x2="84" y2="14" stroke="{LAV}" stroke-width="1.8"/>')
        parts.append(f'<line x1="84" y1="14" x2="84" y2="46" stroke="{LAV}" stroke-width="1.8"/>')
    elif kind == "cilindru":
        parts.append(f'<path d="M 26 20 L 26 60 A 24 9 0 0 0 74 60 L 74 20 Z" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.8"/>')
        parts.append(f'<ellipse cx="50" cy="20" rx="24" ry="9" fill="#FFFFFF" stroke="{ROSE}" stroke-width="1.8"/>')
        parts.append(f'<path d="M 26 60 A 24 9 0 0 1 74 60" fill="none" stroke="{ROSE}" stroke-width="1.1" stroke-dasharray="3 2"/>')
    elif kind == "con":
        parts.append(f'<path d="M 50 10 L 24 62 A 26 9 0 0 0 76 62 Z" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="1.8" stroke-linejoin="round"/>')
        parts.append(f'<path d="M 24 62 A 26 9 0 0 1 76 62" fill="none" stroke="{MINT}" stroke-width="1.1" stroke-dasharray="3 2"/>')
        parts.append(f'<circle cx="50" cy="10" r="2.4" fill="{MINT}"/>')
    else:  # sfera
        parts.append(f'<circle cx="50" cy="41" r="28" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="1.9"/>')
        parts.append(f'<path d="M 22 41 A 28 10 0 0 0 78 41" fill="none" stroke="{HONEY}" stroke-width="1.3"/>')
        parts.append(f'<path d="M 22 41 A 28 10 0 0 1 78 41" fill="none" stroke="{HONEY}" stroke-width="1.1" stroke-dasharray="3 2"/>')
    parts.append('</svg>')
    return "".join(parts)


def ruler_cm_svg(measure_cm: int = 6) -> str:
    """Crisp centimeter ruler (0..8 cm) with a pencil aligned accurately at 0!"""
    parts = ['<svg viewBox="0 0 340 76" width="100%" style="display:block; max-height:24mm;">']
    # Pencil above ruler from 0 (x=28) to measure_cm (x=28 + measure_cm*36)
    x0 = 28
    px_end = x0 + measure_cm * 36
    # Pencil body
    parts.append(f'<rect x="{x0}" y="8" width="{px_end - x0 - 16}" height="12" rx="2" fill="{HONEY}" stroke="#B56B14" stroke-width="1"/>')
    # Eraser cap
    parts.append(f'<rect x="{x0}" y="8" width="12" height="12" rx="2" fill="{ROSE}" stroke="#A8325B" stroke-width="1"/>')
    # Pencil tip
    parts.append(f'<polygon points="{px_end-16},8 {px_end},14 {px_end-16},20" fill="#FDE6C4" stroke="#B56B14" stroke-width="1"/>')
    parts.append(f'<polygon points="{px_end-5},12 {px_end},14 {px_end-5},16" fill="{INK}"/>')
    # Dashed alignment guides
    parts.append(f'<line x1="{x0}" y1="20" x2="{x0}" y2="34" stroke="{MINT}" stroke-width="1.5" stroke-dasharray="2.5 2"/>')
    parts.append(f'<line x1="{px_end}" y1="14" x2="{px_end}" y2="34" stroke="{ROSE}" stroke-width="1.5" stroke-dasharray="2.5 2"/>')
    parts.append(f'<text x="{(x0+px_end)/2}" y="29" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{ROSE}">{measure_cm} cm</text>')

    # Ruler body
    parts.append(f'<rect x="14" y="34" width="312" height="34" rx="4" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.5"/>')
    for mm in range(81):
        x = x0 + mm * 3.6
        if mm % 10 == 0:
            h, sw, col = 15, 1.5, INK
            cm = mm // 10
            lbl_col = MINT if cm == 0 else (ROSE if cm == measure_cm else INK)
            parts.append(f'<text x="{x:.1f}" y="61" text-anchor="middle" font-family="Inter,sans-serif" font-size="9" font-weight="800" fill="{lbl_col}">{cm}</text>')
        elif mm % 5 == 0:
            h, sw, col = 10, 1.0, MUTED
        else:
            h, sw, col = 6, 0.65, "#9A93B2"
        parts.append(f'<line x1="{x:.1f}" y1="34" x2="{x:.1f}" y2="{34+h}" stroke="{col}" stroke-width="{sw}"/>')
    parts.append('</svg>')
    return "".join(parts)


def mult_array_svg(rows: int = 3, cols: int = 4) -> str:
    """Visual multiplication array (e.g. 3 rows × 4 dots = 12) showing repeated addition."""
    vw = cols * 22 + 90
    vh = rows * 20 + 18
    colors = [CYAN, ROSE, LAV, HONEY]
    parts = [f'<svg viewBox="0 0 {vw} {vh}" width="{min(190, vw)}" style="display:block; margin:0 auto;">']
    for r in range(rows):
        y = 14 + r * 20
        col = colors[r % len(colors)]
        parts.append(f'<rect x="6" y="{y-8}" width="{cols*22+4}" height="16" rx="8" fill="#F8F7FC" stroke="{col}" stroke-width="0.9"/>')
        for c in range(cols):
            parts.append(f'<circle cx="{18 + c*22}" cy="{y}" r="4.8" fill="{col}"/>')
        parts.append(f'<text x="{cols*22 + 20}" y="{y+3}" font-family="Inter,sans-serif" font-size="8.5" font-weight="700" fill="{col}">= {cols}</text>')
    parts.append('</svg>')
    return "".join(parts)


def base10_two_digit_svg(tens: int = 4, ones: int = 7) -> str:
    """Visual Base-10 representation of a 2-digit number (e.g. 47 = 4 ten-rods + 7 unit cubes)."""
    parts = ['<svg viewBox="0 0 210 66" width="195" height="62" style="display:block; margin:0 auto;">']
    # Ten rods on left
    for t in range(tens):
        x = 10 + t * 14
        for seg in range(10):
            parts.append(f'<rect x="{x}" y="{6 + seg*4.4}" width="10" height="4.4" fill="{CYAN}" stroke="#FFFFFF" stroke-width="0.45"/>')
    parts.append(f'<text x="{10 + tens*7 - 2}" y="61" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{CYAN_DARK}">{tens} zeci ({tens*10})</text>')
    # Plus sign
    px = 16 + tens * 14 + 10
    parts.append(f'<text x="{px}" y="33" text-anchor="middle" font-family="Fraunces,serif" font-size="14" font-weight="700" fill="{MUTED}">+</text>')
    # Unit cubes in 2 columns of up to 5
    ux = px + 18
    for i in range(ones):
        col = i // 5
        row = i % 5
        parts.append(f'<rect x="{ux + col*13}" y="{9 + row*8.8}" width="9.5" height="7.2" rx="1.4" fill="{ROSE}" stroke="#FFFFFF" stroke-width="0.5"/>')
    parts.append(f'<text x="{ux + 12}" y="61" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{ROSE}">{ones} unități</text>')
    # Equals result badge
    ex = ux + 44
    parts.append(f'<rect x="{ex}" y="14" width="44" height="30" rx="6" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.3"/>')
    parts.append(f'<text x="{ex+22}" y="34" text-anchor="middle" font-family="Fraunces,serif" font-size="15" font-weight="700" fill="{INK}">{tens*10+ones}</text>')
    parts.append('</svg>')
    return "".join(parts)


def staircase_order_svg(nums: list[int] | None = None) -> str:
    """Visual staircase showing Crescator (climbing up) vs Descrescator (going down)."""
    parts = ['<svg viewBox="0 0 340 62" width="100%" style="display:block; max-height:19mm;">']
    # Left: Climbing up (89 < 215 < 251 < 400)
    up_vals = ["89", "215", "251", "400"]
    for i, v in enumerate(up_vals):
        x = 12 + i * 36
        h = 14 + i * 10
        y = 54 - h
        parts.append(f'<rect x="{x}" y="{y}" width="32" height="{h}" rx="3" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.2"/>')
        parts.append(f'<text x="{x+16}" y="{y+11}" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{CYAN_DARK}">{v}</text>')
    parts.append(f'<path d="M 16 32 L 138 6" stroke="{CYAN_DARK}" stroke-width="1.4" stroke-dasharray="3 2"/>')
    parts.append(f'<text x="46" y="13" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{CYAN_DARK}">CRESCĂTOR ↗</text>')

    # Right: Going down (400 > 251 > 215 > 89)
    dn_vals = ["400", "251", "215", "89"]
    for i, v in enumerate(dn_vals):
        x = 184 + i * 36
        h = 44 - i * 10
        y = 54 - h
        parts.append(f'<rect x="{x}" y="{y}" width="32" height="{h}" rx="3" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.2"/>')
        parts.append(f'<text x="{x+16}" y="{y+11}" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{ROSE}">{v}</text>')
    parts.append(f'<path d="M 192 6 L 318 32" stroke="{ROSE}" stroke-width="1.4" stroke-dasharray="3 2"/>')
    parts.append(f'<text x="242" y="13" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{ROSE}">↘ DESCRESCĂTOR</text>')
    parts.append('</svg>')
    return "".join(parts)


def number_line_hops_svg(vals: list[int], step_label: str = "+5", color: str = CYAN) -> str:
    """Number line with curved frog-hop arcs showing counting by steps."""
    n = len(vals)
    vw = 330
    parts = [f'<svg viewBox="0 0 {vw} 52" width="100%" style="display:block; max-height:17mm;">']
    parts.append(f'<line x1="16" y1="34" x2="{vw-16}" y2="34" stroke="{INK}" stroke-width="1.5"/>')
    parts.append(f'<polygon points="{vw-16},31 {vw-10},34 {vw-16},37" fill="{INK}"/>')
    xs = [28 + i * ((vw - 64) / max(1, n - 1)) for i in range(n)]
    for i in range(n - 1):
        xm = (xs[i] + xs[i + 1]) / 2
        parts.append(f'<path d="M {xs[i]:.1f} 31 Q {xm:.1f} 6 {xs[i+1]:.1f} 31" fill="none" stroke="{color}" stroke-width="1.5"/>')
        parts.append(f'<text x="{xm:.1f}" y="13" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{color}">{step_label}</text>')
    for x, v in zip(xs, vals):
        parts.append(f'<circle cx="{x:.1f}" cy="34" r="3.4" fill="{color}"/>')
        parts.append(f'<text x="{x:.1f}" y="47" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.5" font-weight="800" fill="{INK}">{v}</text>')
    parts.append('</svg>')
    return "".join(parts)


def part_whole_bar_svg(whole: str = "60 (ÎNTREGUL)", p1: str = "a (parte)", p2: str = "25 (parte)") -> str:
    """Singapore bar model: Whole on top, two parts below - makes finding unknowns intuitive."""
    parts = ['<svg viewBox="0 0 320 56" width="100%" style="display:block; max-height:18mm;">']
    parts.append(f'<rect x="10" y="4" width="300" height="22" rx="4" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.4"/>')
    parts.append(f'<text x="160" y="18.5" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.5" font-weight="800" fill="{LAV}">{whole}</text>')
    parts.append(f'<rect x="10" y="30" width="166" height="22" rx="4" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.4"/>')
    parts.append(f'<text x="93" y="44.5" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.5" font-weight="800" fill="{CYAN_DARK}">{p1}</text>')
    parts.append(f'<rect x="180" y="30" width="130" height="22" rx="4" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.4"/>')
    parts.append(f'<text x="245" y="44.5" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.5" font-weight="800" fill="{ROSE}">{p2}</text>')
    parts.append('</svg>')
    return "".join(parts)


def sharing_groups_svg(groups: int = 4, per_group: int = 6) -> str:
    """Visual division: sharing items equally into colored baskets (e.g. 24 : 4 = 6)."""
    vw = 330
    gw = (vw - 24 - (groups - 1) * 8) / groups
    cols = [CYAN, ROSE, LAV, HONEY]
    parts = [f'<svg viewBox="0 0 {vw} 58" width="100%" style="display:block; max-height:19mm;">']
    for g in range(groups):
        x = 12 + g * (gw + 8)
        col = cols[g % len(cols)]
        parts.append(f'<rect x="{x:.1f}" y="6" width="{gw:.1f}" height="38" rx="6" fill="#FFFFFF" stroke="{col}" stroke-width="1.4"/>')
        # Draw dots inside in 2 rows of 3
        for idx in range(per_group):
            r = idx // 3
            c = idx % 3
            dx = x + 16 + c * ((gw - 32) / 2)
            dy = 17 + r * 14
            parts.append(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="4.2" fill="{col}"/>')
        parts.append(f'<text x="{x+gw/2:.1f}" y="54" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{col}">Copilul {g+1}: {per_group}</text>')
    parts.append('</svg>')
    return "".join(parts)


def balance_scale_svg() -> str:
    """Visual balance scale showing 1 kg = 1000 g (balanced) and heavier pan tilting down."""
    parts = ['<svg viewBox="0 0 340 76" width="100%" style="display:block; max-height:24mm;">']
    # Left: Balanced scale (1 kg = 500g + 500g)
    cx = 86
    parts.append(f'<polygon points="{cx-16},68 {cx+16},68 {cx},40" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.5"/>')
    parts.append(f'<line x1="{cx-54}" y1="40" x2="{cx+54}" y2="40" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>')
    # Pans
    parts.append(f'<rect x="{cx-68}" y="30" width="32" height="10" rx="3" fill="{CYAN}"/><text x="{cx-52}" y="25" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{CYAN_DARK}">1 kg</text>')
    parts.append(f'<rect x="{cx+36}" y="30" width="32" height="10" rx="3" fill="{ROSE}"/><text x="{cx+52}" y="25" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{ROSE}">1000 g</text>')
    parts.append(f'<text x="{cx}" y="13" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{MINT}">ECHILIBRU (=)</text>')

    # Right: Tilted scale (Heavier goes DOWN!)
    cx2 = 252
    parts.append(f'<polygon points="{cx2-16},68 {cx2+16},68 {cx2},42" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.5"/>')
    parts.append(f'<line x1="{cx2-54}" y1="50" x2="{cx2+54}" y2="32" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>')
    parts.append(f'<rect x="{cx2-68}" y="38" width="30" height="12" rx="3" fill="{HONEY}"/><text x="{cx2-53}" y="34" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="#B56B14">MAI GREU ↓</text>')
    parts.append(f'<rect x="{cx2+38}" y="22" width="26" height="9" rx="3" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="1.1"/><text x="{cx2+51}" y="17" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{MINT}">MAI UȘOR ↑</text>')
    parts.append('</svg>')
    return "".join(parts)


def seasons_wheel_svg() -> str:
    """4-Seasons pastel wheel with representative icons inside each quadrant + all 12 months."""
    cx, cy, r = 170.0, 52.0, 46.0
    parts = ['<svg viewBox="0 0 340 104" width="100%" style="display:block; max-height:31mm;">']
    quads = [
        (-90, 0, MINT_PALE, MINT, "PRIMĂVARA", "martie · aprilie · mai", 244, 28),
        (0, 90, HONEY_PALE, "#B56B14", "VARA", "iunie · iulie · august", 244, 80),
        (90, 180, ROSE_PALE, ROSE, "TOAMNA", "septembrie · oct. · nov.", 96, 80),
        (180, 270, CYAN_PALE, CYAN_DARK, "IARNA", "dec. · ianuarie · februarie", 96, 28),
    ]
    for a0, a1, fill, col, title, months, lx, ly in quads:
        r0, r1 = math.radians(a0), math.radians(a1)
        x1, y1 = cx + r * math.cos(r0), cy + r * math.sin(r0)
        x2, y2 = cx + r * math.cos(r1), cy + r * math.sin(r1)
        parts.append(f'<path d="M {cx} {cy} L {x1:.1f} {y1:.1f} A {r} {r} 0 0 1 {x2:.1f} {y2:.1f} Z" fill="{fill}" stroke="#FFFFFF" stroke-width="2"/>')
        bx = 4 if lx < cx else 226
        by = 12 if ly < cy else 58
        parts.append(f'<rect x="{bx}" y="{by}" width="110" height="32" rx="5" fill="{fill}" stroke="{col}" stroke-width="1"/>')
        parts.append(f'<text x="{bx+55}" y="{by+13}" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.8" font-weight="800" fill="{col}">{title}</text>')
        parts.append(f'<text x="{bx+55}" y="{by+25}" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.8" fill="{INK}">{months}</text>')
    # Representative icons inside the 4 quadrants!
    # Top-Right (Primavara): cute flower at (190, 32)
    fx, fy = 191, 31
    for a in range(0, 360, 60):
        parts.append(f'<circle cx="{fx}" cy="{fy-6}" r="3.4" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="0.9" transform="rotate({a} {fx} {fy})"/>')
    parts.append(f'<circle cx="{fx}" cy="{fy}" r="3.6" fill="#FFD966" stroke="{HONEY}" stroke-width="1"/>')
    # Bottom-Right (Vara): bright sun at (191, 72)
    sx, sy = 191, 72
    parts.append(f'<circle cx="{sx}" cy="{sy}" r="6.5" fill="#FFD966" stroke="{HONEY}" stroke-width="1.3"/>')
    for a in range(0, 360, 45):
        parts.append(f'<line x1="{sx}" y1="{sy-11}" x2="{sx}" y2="{sy-8.5}" stroke="{HONEY}" stroke-width="1.3" stroke-linecap="round" transform="rotate({a} {sx} {sy})"/>')
    # Bottom-Left (Toamna): autumn leaf at (149, 72)
    lx0, ly0 = 149, 72
    parts.append(f'<path d="M {lx0} {ly0-9} C {lx0+8} {ly0-4} {lx0+8} {ly0+5} {lx0} {ly0+9} C {lx0-8} {ly0+5} {lx0-8} {ly0-4} {lx0} {ly0-9} Z" fill="#F8B464" stroke="#B56B14" stroke-width="1.1"/>')
    parts.append(f'<line x1="{lx0}" y1="{ly0-7}" x2="{lx0}" y2="{ly0+11}" stroke="#B56B14" stroke-width="1"/>')
    # Top-Left (Iarna): snowflake at (149, 31)
    wx, wy = 149, 31
    for a in (0, 60, 120):
        parts.append(f'<line x1="{wx}" y1="{wy-9}" x2="{wx}" y2="{wy+9}" stroke="{CYAN_DARK}" stroke-width="1.5" stroke-linecap="round" transform="rotate({a} {wx} {wy})"/>')
    parts.append(f'<circle cx="{wx}" cy="{wy}" r="2.2" fill="#FFFFFF" stroke="{CYAN_DARK}" stroke-width="1"/>')
    # Center badge
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="13.5" fill="#FFFFFF" stroke="#D8D2E8" stroke-width="1.3"/>')
    parts.append(f'<text x="{cx}" y="{cy+3}" text-anchor="middle" font-family="Fraunces,serif" font-size="8.2" font-weight="700" fill="{INK}">1 AN</text>')
    parts.append('</svg>')
    return "".join(parts)


def banknotes_svg() -> str:
    """Color-coded stylized Romanian banknotes (1, 5, 10, 50, 100 lei) + 50 bani coin."""
    notes = [
        ("1 LEU", MINT_PALE, MINT),
        ("5 LEI", LAV_PALE, LAV),
        ("10 LEI", ROSE_PALE, ROSE),
        ("50 LEI", HONEY_PALE, "#B56B14"),
        ("100 LEI", CYAN_PALE, CYAN_DARK),
    ]
    parts = ['<svg viewBox="0 0 350 48" width="100%" style="display:block; max-height:16mm;">']
    for i, (lbl, bg, col) in enumerate(notes):
        x = 4 + i * 58
        parts.append(f'<rect x="{x}" y="6" width="52" height="34" rx="4" fill="{bg}" stroke="{col}" stroke-width="1.4"/>')
        parts.append(f'<rect x="{x+4}" y="10" width="44" height="26" rx="2" fill="none" stroke="{col}" stroke-width="0.6" stroke-dasharray="2 1.5"/>')
        parts.append(f'<text x="{x+26}" y="26.5" text-anchor="middle" font-family="Fraunces,serif" font-size="9.5" font-weight="700" fill="{col}">{lbl}</text>')
    # 50 bani coin
    parts.append(f'<circle cx="322" cy="23" r="18" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="1.6"/>')
    parts.append(f'<text x="322" y="21" text-anchor="middle" font-family="Fraunces,serif" font-size="8.5" font-weight="800" fill="#B56B14">50</text>')
    parts.append(f'<text x="322" y="30" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.5" font-weight="700" fill="#B56B14">BANI</text>')
    parts.append('</svg>')
    return "".join(parts)


def sentence_train_svg() -> str:
    """Sentence train: Simple sentence (Subject + Predicate) + Extra wagons (Developed sentence)."""
    parts = ['<svg viewBox="0 0 350 66" width="100%" style="display:block; max-height:21mm;">']
    cars = [
        (8, 76, ROSE_PALE, ROSE, "CINE?", "Copilul"),
        (92, 76, CYAN_PALE, CYAN_DARK, "CE FACE?", "citește"),
        (178, 76, LAV_PALE, LAV, "CE?", "o carte"),
        (262, 80, HONEY_PALE, "#B56B14", "UNDE?", "în parc."),
    ]
    for idx, (x, w, bg, col, q, word) in enumerate(cars):
        parts.append(f'<rect x="{x}" y="10" width="{w}" height="38" rx="6" fill="{bg}" stroke="{col}" stroke-width="1.4"/>')
        parts.append(f'<text x="{x+w/2}" y="23" text-anchor="middle" font-family="Inter,sans-serif" font-size="7" font-weight="800" fill="{col}">{q}</text>')
        parts.append(f'<text x="{x+w/2}" y="38" text-anchor="middle" font-family="Fraunces,serif" font-size="10.5" font-weight="700" fill="{INK}">{word}</text>')
        # Wheels
        parts.append(f'<circle cx="{x+16}" cy="52" r="4.5" fill="{INK}"/><circle cx="{x+w-16}" cy="52" r="4.5" fill="{INK}"/>')
        if idx < len(cars) - 1:
            nx = cars[idx + 1][0]
            parts.append(f'<line x1="{x+w}" y1="32" x2="{nx}" y2="32" stroke="{INK}" stroke-width="2"/>')
    # Bracket labels
    parts.append(f'<text x="88" y="64" text-anchor="middle" font-family="Inter,sans-serif" font-size="7" font-weight="800" fill="{ROSE}">Propoziție SIMPLĂ</text>')
    parts.append(f'<text x="260" y="64" text-anchor="middle" font-family="Inter,sans-serif" font-size="7" font-weight="800" fill="{LAV}">+ cuvinte extra = DEZVOLTATĂ</text>')
    parts.append('</svg>')
    return "".join(parts)


def word_family_tree_svg(root: str = "pădur-", words: list[str] | None = None) -> str:
    """Visual Word-Family Tree: root in trunk, derived words in leafy bubbles."""
    words = words or ["pădure", "pădurar", "pădurice", "împădurit"]
    parts = ['<svg viewBox="0 0 340 82" width="100%" style="display:block; max-height:25mm;">']
    # Trunk
    parts.append(f'<rect x="148" y="48" width="44" height="28" rx="5" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="1.5"/>')
    parts.append(f'<text x="170" y="60" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.8" font-weight="700" fill="#B56B14">RĂDĂCINA</text>')
    parts.append(f'<text x="170" y="71" text-anchor="middle" font-family="Fraunces,serif" font-size="9.5" font-weight="800" fill="{INK}">{root}</text>')
    # Branches & leafy pills
    pos = [(48, 22), (128, 16), (212, 16), (292, 22)]
    for (bx, by), w in zip(pos, words):
        parts.append(f'<line x1="170" y1="48" x2="{bx}" y2="{by+12}" stroke="{MINT}" stroke-width="1.4"/>')
        parts.append(f'<rect x="{bx-36}" y="{by-8}" width="72" height="22" rx="11" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="1.3"/>')
        parts.append(f'<text x="{bx}" y="{by+6}" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.2" font-weight="700" fill="{MINT}">{w}</text>')
    parts.append('</svg>')
    return "".join(parts)


def area_grid_svg(cols: int = 5, rows: int = 3) -> str:
    """Visual 1 cm² unit square grid for Area of a rectangle (e.g. 5 × 3 = 15 cm²)."""
    cell = 20
    vw = cols * cell + 140
    vh = rows * cell + 34
    parts = [f'<svg viewBox="0 0 {vw} {vh}" width="100%" style="display:block; max-height:26mm;">']
    ox, oy = 32, 16
    for r in range(rows):
        for c in range(cols):
            x, y = ox + c * cell, oy + r * cell
            fill = ROSE_PALE if (r == 0 and c == 0) else CYAN_PALE
            parts.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{fill}" stroke="{CYAN}" stroke-width="1"/>')
            if r == 0 and c == 0:
                parts.append(f'<text x="{x+cell/2}" y="{y+cell/2+2.5}" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.5" font-weight="800" fill="{ROSE}">1 cm²</text>')
    parts.append(f'<rect x="{ox}" y="{oy}" width="{cols*cell}" height="{rows*cell}" fill="none" stroke="{CYAN_DARK}" stroke-width="2"/>')
    parts.append(f'<text x="{ox + cols*cell/2}" y="11" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.2" font-weight="800" fill="{CYAN_DARK}">L = {cols} cm</text>')
    parts.append(f'<text x="15" y="{oy + rows*cell/2 + 3}" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.2" font-weight="800" fill="{ROSE}">l = {rows}</text>')
    # Formula on right
    fx = ox + cols * cell + 16
    parts.append(f'<text x="{fx}" y="{oy+22}" font-family="Inter,sans-serif" font-size="8" font-weight="700" fill="{MUTED}">Numărăm pătrățelele:</text>')
    parts.append(f'<text x="{fx}" y="{oy+38}" font-family="Fraunces,serif" font-size="11.5" font-weight="700" fill="{INK}">A = {cols} × {rows} = <tspan fill="{CYAN_DARK}">{cols*rows} cm²</tspan></text>')
    parts.append('</svg>')
    return "".join(parts)


# =============================================================================
# VALUL 2 - 16 DIAGRAME REUTILIZABILE (Pregatitoare -> Clasa a IV-a)
# =============================================================================

def unit_stairs_svg(units: list[str] | None = None, highlight_idx: int = 3, factor: str = "10") -> str:
    """Visual metric staircase: step down = x10 (add 0), step up = :10 (remove 0)."""
    units = units or ["km", "hm", "dam", "m", "dm", "cm", "mm"]
    n = len(units)
    step_w, step_h = 44, 10
    vw = n * step_w + 52
    vh = n * step_h + 44
    parts = [f'<svg viewBox="0 0 {vw} {vh}" width="100%" style="display:block; max-height:30mm;">']
    # Down arrow label (top-right)
    parts.append(f'<rect x="{vw-134}" y="4" width="128" height="17" rx="8" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1"/>')
    parts.append(f'<text x="{vw-70}" y="15.5" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="800" fill="{CYAN_DARK}">Cobori trepte → ×{factor} (pui 0)</text>')
    # Up arrow label (bottom-left)
    parts.append(f'<rect x="6" y="{vh-21}" width="126" height="17" rx="8" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1"/>')
    parts.append(f'<text x="69" y="{vh-9.5}" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="800" fill="{ROSE}">Urci trepte ← :{factor} (tai 0)</text>')

    for i, u in enumerate(units):
        x = 18 + i * step_w
        y = 14 + i * step_h
        is_hl = (i == highlight_idx)
        bg = HONEY_PALE if is_hl else (CYAN_PALE if i < highlight_idx else LAV_PALE)
        col = "#B56B14" if is_hl else (CYAN_DARK if i < highlight_idx else LAV)
        parts.append(f'<rect x="{x}" y="{y}" width="38" height="18" rx="4" fill="{bg}" stroke="{col}" stroke-width="{1.8 if is_hl else 1.2}"/>')
        parts.append(f'<text x="{x+19}" y="{y+12.5}" text-anchor="middle" font-family="Fraunces,serif" font-size="9.5" font-weight="700" fill="{col}">{u}</text>')
        if i < n - 1:
            nx, ny = 18 + (i + 1) * step_w, 14 + (i + 1) * step_h
            parts.append(f'<path d="M {x+38} {y+9} L {nx+6} {y+9} L {nx+6} {ny}" fill="none" stroke="{CYAN}" stroke-width="1.3" stroke-dasharray="2 1.5"/>')
    parts.append('</svg>')
    return "".join(parts)


def fraction_compare_bars_svg() -> str:
    """Visual equal-length fraction bars showing 1/2 = 2/4 = 4/8 and 1/2 > 1/4 > 1/8."""
    rows = [
        ("1/2", 2, 1, CYAN, CYAN_PALE),
        ("2/4", 4, 2, ROSE, ROSE_PALE),
        ("4/8", 8, 4, LAV, LAV_PALE),
        ("1/4", 4, 1, HONEY, HONEY_PALE),
    ]
    parts = ['<svg viewBox="0 0 350 96" width="100%" style="display:block; max-height:28mm;">']
    ox, bar_w, bar_h = 46, 236, 16
    for idx, (lbl, den, num, col, pale) in enumerate(rows):
        y = 6 + idx * 22
        parts.append(f'<text x="38" y="{y+12}" text-anchor="end" font-family="Fraunces,serif" font-size="10" font-weight="700" fill="{col}">{lbl}</text>')
        sw = bar_w / den
        for k in range(den):
            fill = col if k < num else "#FFFFFF"
            parts.append(f'<rect x="{ox + k*sw:.1f}" y="{y}" width="{sw:.1f}" height="{bar_h}" fill="{fill}" stroke="{INK}" stroke-width="1"/>')
        if idx < 3:
            note = "= jumătate" if idx == 0 else ("= la fel!" if idx == 1 else "= tot jumătate")
            parts.append(f'<text x="{ox+bar_w+8}" y="{y+11.5}" font-family="Inter,sans-serif" font-size="7.5" font-weight="700" fill="{MUTED}">{note}</text>')
        else:
            parts.append(f'<text x="{ox+bar_w+8}" y="{y+11.5}" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="#B56B14">mai mic!</text>')
    # Vertical dashed guide at 1/2
    parts.append(f'<line x1="{ox+bar_w/2:.1f}" y1="3" x2="{ox+bar_w/2:.1f}" y2="70" stroke="{INK}" stroke-width="1.2" stroke-dasharray="3 2"/>')
    parts.append('</svg>')
    return "".join(parts)


def fraction_whole_minus_svg(num: int = 3, den: int = 8) -> str:
    """Visual bar for 1 - num/den = (den-num)/den."""
    rem = den - num
    parts = ['<svg viewBox="0 0 350 64" width="100%" style="display:block; max-height:21mm;">']
    ox, oy, bw, bh = 12, 16, 220, 24
    sw = bw / den
    for i in range(den):
        x = ox + i * sw
        if i < num:
            parts.append(f'<rect x="{x:.1f}" y="{oy}" width="{sw:.1f}" height="{bh}" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.1"/>')
            parts.append(f'<line x1="{x+3:.1f}" y1="{oy+3}" x2="{x+sw-3:.1f}" y2="{oy+bh-3}" stroke="{ROSE}" stroke-width="1.3"/>')
        else:
            parts.append(f'<rect x="{x:.1f}" y="{oy}" width="{sw:.1f}" height="{bh}" fill="{CYAN_PALE}" stroke="{CYAN_DARK}" stroke-width="1.1"/>')
    parts.append(f'<rect x="{ox}" y="{oy}" width="{bw}" height="{bh}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<text x="{ox + (num*sw)/2:.1f}" y="11" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{ROSE}">luăm {num}/{den}</text>')
    parts.append(f'<text x="{ox + num*sw + (rem*sw)/2:.1f}" y="53" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{CYAN_DARK}">rămân {rem}/{den}</text>')
    parts.append(f'<text x="244" y="27" font-family="Inter,sans-serif" font-size="7.8" font-weight="700" fill="{MUTED}">1 întreg = {den}/{den}</text>')
    parts.append(f'<text x="244" y="42" font-family="Fraunces,serif" font-size="11" font-weight="700" fill="{INK}">{den}/{den} - {num}/{den} = <tspan fill="{CYAN_DARK}">{rem}/{den}</tspan></text>')
    parts.append('</svg>')
    return "".join(parts)


def figurative_sum_diff_svg(label_a: str = "Nr. 1", label_b: str = "Nr. 2", diff: str = "6", total: str = "30") -> str:
    """Segment diagram for Sum & Difference (Metoda figurativa II)."""
    parts = ['<svg viewBox="0 0 350 68" width="100%" style="display:block; max-height:22mm;">']
    # Row 1: 1 equal segment
    parts.append(f'<text x="8" y="23" font-family="Inter,sans-serif" font-size="8.5" font-weight="700" fill="{INK}">{label_a}:</text>')
    parts.append(f'<rect x="52" y="10" width="110" height="18" rx="4" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.6"/>')
    parts.append(f'<text x="107" y="22.5" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{CYAN_DARK}">1 segment egal</text>')
    # Row 2: 1 equal segment + surplus
    parts.append(f'<text x="8" y="49" font-family="Inter,sans-serif" font-size="8.5" font-weight="700" fill="{INK}">{label_b}:</text>')
    parts.append(f'<rect x="52" y="36" width="110" height="18" rx="4" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.6"/>')
    parts.append(f'<text x="107" y="48.5" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{CYAN_DARK}">1 segment egal</text>')
    parts.append(f'<rect x="165" y="36" width="66" height="18" rx="4" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.5" stroke-dasharray="3 2"/>')
    parts.append(f'<text x="198" y="48.5" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{ROSE}">+ {diff} (surplus)</text>')
    # Brace & Total
    parts.append(f'<path d="M 240 12 Q 248 12 248 22 L 248 28 Q 248 33 254 33 Q 248 33 248 38 L 248 44 Q 248 54 240 54" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    parts.append(f'<text x="260" y="31" font-family="Fraunces,serif" font-size="10.5" font-weight="700" fill="{INK}">Total = {total}</text>')
    parts.append(f'<text x="260" y="44" font-family="Inter,sans-serif" font-size="7.3" font-weight="700" fill="{ROSE}">Scoatem +{diff}!</text>')
    parts.append('</svg>')
    return "".join(parts)


def reverse_method_svg() -> str:
    """Visual flowchart for Metoda mersului invers (forward on top, reverse on bottom)."""
    parts = ['<svg viewBox="0 0 350 76" width="100%" style="display:block; max-height:24mm;">']
    # Boxes
    boxes = [(12, "?", ROSE_PALE, ROSE), (126, "15", LAV_PALE, LAV), (242, "19", CYAN_PALE, CYAN_DARK)]
    for x, txt, bg, col in boxes:
        parts.append(f'<rect x="{x}" y="22" width="54" height="30" rx="7" fill="{bg}" stroke="{col}" stroke-width="1.6"/>')
        parts.append(f'<text x="{x+27}" y="41.5" text-anchor="middle" font-family="Fraunces,serif" font-size="13" font-weight="700" fill="{col}">{txt}</text>')
    # Top forward arrows
    parts.append(f'<path d="M 68 28 Q 96 10 124 28" fill="none" stroke="{CYAN_DARK}" stroke-width="1.6"/>')
    parts.append(f'<polygon points="122,23 127,29 119,29" fill="{CYAN_DARK}"/>')
    parts.append(f'<text x="96" y="14" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.2" font-weight="800" fill="{CYAN_DARK}">× 3</text>')
    parts.append(f'<path d="M 182 28 Q 211 10 240 28" fill="none" stroke="{CYAN_DARK}" stroke-width="1.6"/>')
    parts.append(f'<polygon points="238,23 243,29 235,29" fill="{CYAN_DARK}"/>')
    parts.append(f'<text x="211" y="14" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.2" font-weight="800" fill="{CYAN_DARK}">+ 4</text>')
    # Bottom reverse arrows
    parts.append(f'<path d="M 240 48 Q 211 66 182 48" fill="none" stroke="{ROSE}" stroke-width="1.6"/>')
    parts.append(f'<polygon points="184,53 179,47 187,47" fill="{ROSE}"/>')
    parts.append(f'<text x="211" y="70" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.2" font-weight="800" fill="{ROSE}">- 4 (invers)</text>')
    parts.append(f'<path d="M 124 48 Q 96 66 68 48" fill="none" stroke="{ROSE}" stroke-width="1.6"/>')
    parts.append(f'<polygon points="70,53 65,47 73,47" fill="{ROSE}"/>')
    parts.append(f'<text x="96" y="70" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.2" font-weight="800" fill="{ROSE}">: 3 → 5</text>')
    # Answer callout
    parts.append(f'<text x="322" y="34" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="700" fill="{MUTED}">Mergi</text>')
    parts.append(f'<text x="322" y="45" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="800" fill="{ROSE}">← ÎNAPOI</text>')
    parts.append('</svg>')
    return "".join(parts)


def quadrilaterals_svg() -> str:
    """Visual comparison of the 4 quadrilaterals: Patrat, Dreptunghi, Romb, Paralelogram."""
    parts = ['<svg viewBox="0 0 360 72" width="100%" style="display:block; max-height:23mm;">']
    # 1. Patrat
    parts.append(f'<rect x="18" y="10" width="40" height="40" fill="{CYAN_PALE}" stroke="{CYAN_DARK}" stroke-width="1.8"/>')
    parts.append(f'<rect x="18" y="42" width="8" height="8" fill="none" stroke="{ROSE}" stroke-width="1.2"/>')
    parts.append(f'<line x1="36" y1="7" x2="40" y2="13" stroke="{CYAN_DARK}" stroke-width="1.3"/>')
    parts.append(f'<line x1="36" y1="47" x2="40" y2="53" stroke="{CYAN_DARK}" stroke-width="1.3"/>')
    parts.append(f'<text x="38" y="64" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{CYAN_DARK}">Pătrat</text>')
    # 2. Dreptunghi
    parts.append(f'<rect x="92" y="14" width="60" height="32" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.8"/>')
    parts.append(f'<rect x="92" y="38" width="8" height="8" fill="none" stroke="{CYAN_DARK}" stroke-width="1.2"/>')
    parts.append(f'<text x="122" y="64" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{ROSE}">Dreptunghi</text>')
    # 3. Romb
    parts.append(f'<polygon points="212,8 238,30 212,52 186,30" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.8"/>')
    parts.append(f'<text x="212" y="64" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{LAV}">Romb</text>')
    # 4. Paralelogram
    parts.append(f'<polygon points="282,14 344,14 330,46 268,46" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="1.8"/>')
    parts.append(f'<text x="306" y="64" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="#B56B14">Paralelogram</text>')
    parts.append('</svg>')
    return "".join(parts)


def perimeter_vs_area_svg() -> str:
    """Side-by-side visual contrast: Perimeter (highlighted fence) vs Area (filled unit squares)."""
    parts = ['<svg viewBox="0 0 356 78" width="100%" style="display:block; max-height:25mm;">']
    # Left: Perimeter (thick rose border, empty inside)
    parts.append(f'<rect x="28" y="16" width="100" height="44" fill="#FFFFFF" stroke="{ROSE}" stroke-width="4"/>')
    parts.append(f'<text x="78" y="11" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{ROSE}">PERIMETRU = GARDUL</text>')
    parts.append(f'<text x="78" y="41" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="700" fill="{MUTED}">doar conturul!</text>')
    parts.append(f'<text x="78" y="73" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{ROSE}">Unitate: m, cm (simplu)</text>')
    # VS badge
    parts.append(f'<circle cx="176" cy="38" r="13" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.4"/>')
    parts.append(f'<text x="176" y="41.5" text-anchor="middle" font-family="Fraunces,serif" font-size="9.5" font-weight="700" fill="{LAV}">VS</text>')
    # Right: Area (filled cyan grid inside)
    ox, oy = 224, 16
    for r in range(2):
        for c in range(5):
            parts.append(f'<rect x="{ox+c*20}" y="{oy+r*22}" width="20" height="22" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.1"/>')
    parts.append(f'<rect x="{ox}" y="{oy}" width="100" height="44" fill="none" stroke="{CYAN_DARK}" stroke-width="1.6"/>')
    parts.append(f'<text x="274" y="11" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{CYAN_DARK}">ARIA = INTERIORUL</text>')
    parts.append(f'<text x="274" y="73" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{CYAN_DARK}">Unitate: m², cm² (pătrățele)</text>')
    parts.append('</svg>')
    return "".join(parts)


def order_of_ops_stairs_svg(with_brackets: bool = True) -> str:
    """Priority ladder for Order of Operations: ( ) -> [ ] -> x : -> + -."""
    tiers = (
        [
            ("1. ( ) paranteze rotunde", ROSE_PALE, ROSE, 160),
            ("2. [ ] paranteze pătrate", HONEY_PALE, "#B56B14", 210),
            ("3. × și :  (stânga → dreapta)", LAV_PALE, LAV, 266),
            ("4. + și -  (stânga → dreapta)", CYAN_PALE, CYAN_DARK, 324),
        ]
        if with_brackets
        else [
            ("1. ( ) paranteze rotunde", ROSE_PALE, ROSE, 190),
            ("2. × și :  (stânga → dreapta)", LAV_PALE, LAV, 256),
            ("3. + și -  (stânga → dreapta)", CYAN_PALE, CYAN_DARK, 324),
        ]
    )
    h_each = 18
    vh = len(tiers) * (h_each + 4) + 6
    parts = [f'<svg viewBox="0 0 350 {vh}" width="100%" style="display:block; max-height:26mm;">']
    for i, (txt, bg, col, w) in enumerate(tiers):
        x = (350 - w) / 2
        y = 4 + i * (h_each + 4)
        parts.append(f'<rect x="{x:.1f}" y="{y}" width="{w}" height="{h_each}" rx="5" fill="{bg}" stroke="{col}" stroke-width="1.4"/>')
        parts.append(f'<text x="175" y="{y+12.2}" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.3" font-weight="800" fill="{col}">{txt}</text>')
    parts.append('</svg>')
    return "".join(parts)


def bar_chart_svg(items: list[tuple[str, int, str]] | None = None) -> str:
    """Clean pastel vertical bar chart for Data & Graphs."""
    items = items or [("Luni", 4, CYAN), ("Marți", 7, ROSE), ("Miercuri", 5, LAV), ("Joi", 8, MINT)]
    max_v = max(v for _, v, _ in items) or 1
    parts = ['<svg viewBox="0 0 340 82" width="100%" style="display:block; max-height:25mm;">']
    # Axes
    parts.append(f'<line x1="34" y1="10" x2="34" y2="62" stroke="{INK}" stroke-width="1.4"/>')
    parts.append(f'<line x1="34" y1="62" x2="328" y2="62" stroke="{INK}" stroke-width="1.4"/>')
    for g in (0.5, 1.0):
        gy = 62 - g * 46
        parts.append(f'<line x1="34" y1="{gy:.1f}" x2="328" y2="{gy:.1f}" stroke="#E3DEEF" stroke-width="0.9" stroke-dasharray="3 2"/>')
        parts.append(f'<text x="28" y="{gy+3:.1f}" text-anchor="end" font-family="Inter,sans-serif" font-size="7" fill="{MUTED}">{int(round(max_v*g))}</text>')
    slot = 280 / len(items)
    for i, (lbl, val, col) in enumerate(items):
        bh = (val / max_v) * 46
        bx = 48 + i * slot
        bw = min(38, slot - 16)
        by = 62 - bh
        parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="3" fill="{col}" opacity="0.88"/>')
        parts.append(f'<text x="{bx+bw/2:.1f}" y="{by-3:.1f}" text-anchor="middle" font-family="Fraunces,serif" font-size="8.8" font-weight="700" fill="{col}">{val}</text>')
        parts.append(f'<text x="{bx+bw/2:.1f}" y="74" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.8" font-weight="700" fill="{INK}">{lbl}</text>')
    parts.append('</svg>')
    return "".join(parts)


def coord_grid_svg() -> str:
    """Color-coded 4x3 coordinate grid (A-D x 1-3) for Clasa III."""
    parts = ['<svg viewBox="0 0 340 86" width="100%" style="display:block; max-height:26mm;">']
    ox, oy, cw, ch = 36, 18, 36, 20
    cols = ["A", "B", "C", "D"]
    for c, ch_lbl in enumerate(cols):
        parts.append(f'<text x="{ox+c*cw+cw/2}" y="12" text-anchor="middle" font-family="Fraunces,serif" font-size="9.5" font-weight="700" fill="{CYAN_DARK}">{ch_lbl}</text>')
    for r in range(3):
        parts.append(f'<text x="22" y="{oy+r*ch+13}" text-anchor="middle" font-family="Fraunces,serif" font-size="9.5" font-weight="700" fill="{ROSE}">{r+1}</text>')
        for c in range(4):
            parts.append(f'<rect x="{ox+c*cw}" y="{oy+r*ch}" width="{cw}" height="{ch}" fill="#FFFFFF" stroke="#D5CEE8" stroke-width="1"/>')
    # Colored tokens: Star at B1, Circle at C2, Triangle at A3, Square at D3
    parts.append(f'<circle cx="{ox+1*cw+cw/2}" cy="{oy+0*ch+ch/2}" r="6.5" fill="{HONEY}"/>')
    parts.append(f'<rect x="{ox+2*cw+cw/2-6}" y="{oy+1*ch+ch/2-6}" width="12" height="12" rx="2" fill="{CYAN}"/>')
    parts.append(f'<polygon points="{ox+0*cw+cw/2},{oy+2*ch+4} {ox+0*cw+cw/2-7},{oy+2*ch+16} {ox+0*cw+cw/2+7},{oy+2*ch+16}" fill="{ROSE}"/>')
    parts.append(f'<polygon points="{ox+3*cw+cw/2},{oy+2*ch+3} {ox+3*cw+cw/2+7},{oy+2*ch+10} {ox+3*cw+cw/2},{oy+2*ch+17} {ox+3*cw+cw/2-7},{oy+2*ch+10}" fill="{LAV}"/>')
    # Legend on right
    lx = 198
    parts.append(f'<circle cx="{lx}" cy="28" r="5" fill="{HONEY}"/><text x="{lx+12}" y="31" font-family="Inter,sans-serif" font-size="8.2" font-weight="700" fill="{INK}">Bulina = <tspan fill="{CYAN_DARK}">B1</tspan></text>')
    parts.append(f'<rect x="{lx-5}" y="40" width="10" height="10" rx="2" fill="{CYAN}"/><text x="{lx+12}" y="48" font-family="Inter,sans-serif" font-size="8.2" font-weight="700" fill="{INK}">Pătratul = <tspan fill="{CYAN_DARK}">C2</tspan></text>')
    parts.append(f'<polygon points="{lx},56 {lx-5},66 {lx+5},66" fill="{ROSE}"/><text x="{lx+12}" y="64" font-family="Inter,sans-serif" font-size="8.2" font-weight="700" fill="{INK}">Triunghiul = <tspan fill="{ROSE}">A3</tspan></text>')
    parts.append(f'<text x="{lx-5}" y="79" font-family="Inter,sans-serif" font-size="7.2" fill="{MUTED}">Întâi coloana (A-D), apoi rândul (1-3)!</text>')
    parts.append('</svg>')
    return "".join(parts)


def verb_timeline_svg() -> str:
    """Horizontal time arrow for Verb tenses: Trecut <- Prezent -> Viitor."""
    parts = ['<svg viewBox="0 0 350 70" width="100%" style="display:block; max-height:22mm;">']
    parts.append(f'<line x1="18" y1="32" x2="332" y2="32" stroke="{INK}" stroke-width="2"/>')
    parts.append(f'<polygon points="12,32 22,27 22,37" fill="{INK}"/>')
    parts.append(f'<polygon points="338,32 328,27 328,37" fill="{INK}"/>')
    nodes = [
        (68, "TRECUT", "ieri · am citit", LAV_PALE, LAV),
        (175, "PREZENT", "acum · citesc", ROSE_PALE, ROSE),
        (282, "VIITOR", "mâine · voi citi", CYAN_PALE, CYAN_DARK),
    ]
    for x, lbl, ex, bg, col in nodes:
        parts.append(f'<circle cx="{x}" cy="32" r="6" fill="{col}" stroke="#FFFFFF" stroke-width="1.5"/>')
        parts.append(f'<rect x="{x-46}" y="4" width="92" height="18" rx="9" fill="{bg}" stroke="{col}" stroke-width="1.2"/>')
        parts.append(f'<text x="{x}" y="16" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.8" font-weight="800" fill="{col}">{lbl}</text>')
        parts.append(f'<text x="{x}" y="53" text-anchor="middle" font-family="Fraunces,serif" font-size="9" font-weight="700" fill="{INK}">{ex}</text>')
    parts.append('</svg>')
    return "".join(parts)


def communication_diagram_svg() -> str:
    """Visual Communication diagram: Emitator -> Mesaj -> Receptor (+ raspuns)."""
    parts = ['<svg viewBox="0 0 350 64" width="100%" style="display:block; max-height:20mm;">']
    parts.append(f'<rect x="10" y="10" width="92" height="32" rx="8" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.5"/>')
    parts.append(f'<text x="56" y="24" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{ROSE}">EMIȚĂTOR</text>')
    parts.append(f'<text x="56" y="35" text-anchor="middle" font-family="Inter,sans-serif" font-size="7" fill="{MUTED}">vorbește / scrie</text>')

    parts.append(f'<rect x="128" y="12" width="94" height="28" rx="14" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="1.5"/>')
    parts.append(f'<text x="175" y="29" text-anchor="middle" font-family="Fraunces,serif" font-size="9.5" font-weight="700" fill="#B56B14">MESAJUL</text>')

    parts.append(f'<rect x="248" y="10" width="92" height="32" rx="8" fill="{CYAN_PALE}" stroke="{CYAN_DARK}" stroke-width="1.5"/>')
    parts.append(f'<text x="294" y="24" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{CYAN_DARK}">RECEPTOR</text>')
    parts.append(f'<text x="294" y="35" text-anchor="middle" font-family="Inter,sans-serif" font-size="7" fill="{MUTED}">ascultă / citește</text>')

    parts.append(f'<line x1="103" y1="26" x2="124" y2="26" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<polygon points="122,22 128,26 122,30" fill="{INK}"/>')
    parts.append(f'<line x1="223" y1="26" x2="244" y2="26" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<polygon points="242,22 248,26 242,30" fill="{INK}"/>')
    # Feedback arc underneath
    parts.append(f'<path d="M 294 44 Q 175 62 56 44" fill="none" stroke="{LAV}" stroke-width="1.4" stroke-dasharray="3 2"/>')
    parts.append(f'<text x="175" y="59" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="700" fill="{LAV}">← Răspuns (în dialog, rolurile se schimbă!)</text>')
    parts.append('</svg>')
    return "".join(parts)


def sentence_map_svg() -> str:
    """Syntactic map of a sentence: Subiect <-> Predicat -> Parti secundare."""
    parts = ['<svg viewBox="0 0 350 78" width="100%" style="display:block; max-height:25mm;">']
    # Main nodes
    parts.append(f'<rect x="34" y="6" width="118" height="28" rx="7" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.6"/>')
    parts.append(f'<text x="93" y="18" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.8" font-weight="800" fill="{ROSE}">SUBIECT (Cine?)</text>')
    parts.append(f'<text x="93" y="29" text-anchor="middle" font-family="Fraunces,serif" font-size="9" font-weight="700" fill="{INK}">Elevul</text>')

    parts.append(f'<rect x="198" y="6" width="118" height="28" rx="7" fill="{CYAN_PALE}" stroke="{CYAN_DARK}" stroke-width="1.6"/>')
    parts.append(f'<text x="257" y="18" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.8" font-weight="800" fill="{CYAN_DARK}">PREDICAT (Ce face?)</text>')
    parts.append(f'<text x="257" y="29" text-anchor="middle" font-family="Fraunces,serif" font-size="9" font-weight="700" fill="{INK}">rezolvă</text>')

    # Agreement arrow between S and P
    parts.append(f'<line x1="154" y1="20" x2="196" y2="20" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<text x="175" y="15" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.8" font-weight="800" fill="{MUTED}">ACORD</text>')

    # Secondary parts underneath
    secs = [
        (16, 98, "Care? (lângă S)", "harnic", LAV_PALE, LAV, 93),
        (126, 98, "Ce? (lângă P)", "problema", HONEY_PALE, "#B56B14", 257),
        (236, 98, "Unde? (lângă P)", "la tablă.", MINT_PALE, MINT, 257),
    ]
    for x, w, q, word, bg, col, parent_x in secs:
        parts.append(f'<line x1="{parent_x}" y1="34" x2="{x+w/2}" y2="48" stroke="{col}" stroke-width="1.2" stroke-dasharray="2.5 1.5"/>')
        parts.append(f'<rect x="{x}" y="48" width="{w}" height="24" rx="6" fill="{bg}" stroke="{col}" stroke-width="1.3"/>')
        parts.append(f'<text x="{x+w/2}" y="58" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.8" font-weight="800" fill="{col}">{q}</text>')
        parts.append(f'<text x="{x+w/2}" y="68.5" text-anchor="middle" font-family="Fraunces,serif" font-size="8.5" font-weight="700" fill="{INK}">{word}</text>')
    parts.append('</svg>')
    return "".join(parts)


def notebook_page_svg() -> str:
    """Mini notebook page showing proper layout: date, centered title, paragraph indent, red margin."""
    parts = ['<svg viewBox="0 0 340 82" width="100%" style="display:block; max-height:26mm;">']
    # Paper
    parts.append(f'<rect x="16" y="4" width="166" height="74" rx="5" fill="#FFFFFF" stroke="#D5CEE8" stroke-width="1.4"/>')
    # Ruled lines
    for ly in (18, 30, 42, 54, 66):
        parts.append(f'<line x1="18" y1="{ly}" x2="180" y2="{ly}" stroke="#ECE8F6" stroke-width="0.9"/>')
    # Red margin
    parts.append(f'<line x1="34" y1="4" x2="34" y2="78" stroke="{ROSE}" stroke-width="1.2" opacity="0.7"/>')
    # Date top right
    parts.append(f'<text x="172" y="15" text-anchor="end" font-family="Inter,sans-serif" font-size="6.8" font-weight="700" fill="{MUTED}">12 mai 2026</text>')
    # Centered title
    parts.append(f'<text x="108" y="27" text-anchor="middle" font-family="Fraunces,serif" font-size="8.2" font-weight="700" fill="{CYAN_DARK}">Toamna în parc</text>')
    # Indent marker
    parts.append(f'<rect x="35" y="34" width="16" height="7" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="0.9"/>')
    parts.append(f'<text x="54" y="40" font-family="Inter,sans-serif" font-size="6.8" fill="{INK}">Frunzele galbene cad...</text>')
    parts.append(f'<text x="38" y="52" font-family="Inter,sans-serif" font-size="6.8" fill="{INK}">Copiii adună castane.</text>')
    parts.append(f'<rect x="35" y="58" width="16" height="7" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="0.9"/>')
    parts.append(f'<text x="54" y="64" font-family="Inter,sans-serif" font-size="6.8" fill="{INK}">Idee nouă = alineat nou!</text>')
    # Callouts on right
    lx = 196
    callouts = [
        (16, MUTED, "1. Data în dreapta sus"),
        (31, CYAN_DARK, "2. Titlul la mijloc (rând liber sub el)"),
        (48, "#B56B14", "3. Alineat (2 degete) la idee nouă"),
        (65, ROSE, "4. Nu treci de linia roșie!"),
    ]
    for cy, col, txt in callouts:
        parts.append(f'<circle cx="{lx}" cy="{cy-2.5}" r="3" fill="{col}"/>')
        parts.append(f'<text x="{lx+8}" y="{cy}" font-family="Inter,sans-serif" font-size="7.8" font-weight="700" fill="{col}">{txt}</text>')
    parts.append('</svg>')
    return "".join(parts)


def week_wheel_svg() -> str:
    """7-day pastel wheel for Pregatitoare (5 school days + 2 weekend days)."""
    days = [
        ("Luni", CYAN_PALE, CYAN_DARK),
        ("Marți", CYAN_PALE, CYAN_DARK),
        ("Miercuri", LAV_PALE, LAV),
        ("Joi", LAV_PALE, LAV),
        ("Vineri", MINT_PALE, MINT),
        ("Sâmbătă", HONEY_PALE, "#B56B14"),
        ("Duminică", ROSE_PALE, ROSE),
    ]
    parts = ['<svg viewBox="0 0 340 80" width="100%" style="display:block; max-height:25mm;">']
    for i, (d, bg, col) in enumerate(days):
        x = 6 + i * 47
        is_wknd = i >= 5
        parts.append(f'<rect x="{x}" y="12" width="43" height="40" rx="7" fill="{bg}" stroke="{col}" stroke-width="{1.7 if is_wknd else 1.2}"/>')
        parts.append(f'<text x="{x+21.5}" y="27" text-anchor="middle" font-family="Fraunces,serif" font-size="9.5" font-weight="700" fill="{col}">{i+1}</text>')
        parts.append(f'<text x="{x+21.5}" y="42" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.8" font-weight="800" fill="{INK}">{d}</text>')
        if i < 6:
            parts.append(f'<text x="{x+45}" y="34" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{MUTED}">→</text>')
    # Bottom braces
    parts.append(f'<rect x="6" y="58" width="231" height="16" rx="8" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="0.9"/>')
    parts.append(f'<text x="121" y="69" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="800" fill="{CYAN_DARK}">5 zile de școală (Luni - Vineri)</text>')
    parts.append(f'<rect x="241" y="58" width="93" height="16" rx="8" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="0.9"/>')
    parts.append(f'<text x="287" y="69" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="800" fill="{ROSE}">2 zile weekend!</text>')
    parts.append('</svg>')
    return "".join(parts)


def book_anatomy_svg() -> str:
    """Mini illustrated open/closed book showing Coperta, Cotor, Titlu, Autor, Pagini."""
    parts = ['<svg viewBox="0 0 340 82" width="100%" style="display:block; max-height:26mm;">']
    # Closed book on left
    parts.append(f'<rect x="18" y="10" width="12" height="62" rx="2" fill="{LAV}" stroke="{INK}" stroke-width="1.2"/>')
    parts.append(f'<rect x="30" y="10" width="66" height="62" rx="3" fill="{CYAN_PALE}" stroke="{CYAN_DARK}" stroke-width="1.5"/>')
    parts.append(f'<text x="63" y="30" text-anchor="middle" font-family="Fraunces,serif" font-size="8.5" font-weight="700" fill="{CYAN_DARK}">POVESTEA</text>')
    parts.append(f'<text x="63" y="42" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.8" fill="{MUTED}">de Ion Creangă</text>')
    parts.append(f'<circle cx="63" cy="56" r="7" fill="{HONEY}"/>')
    # Open book on right
    parts.append(f'<rect x="130" y="14" width="56" height="54" rx="2" fill="#FFFFFF" stroke="{INK}" stroke-width="1.2"/>')
    parts.append(f'<rect x="186" y="14" width="56" height="54" rx="2" fill="#FFFFFF" stroke="{INK}" stroke-width="1.2"/>')
    parts.append(f'<rect x="138" y="22" width="40" height="20" rx="3" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1"/>')
    parts.append(f'<text x="158" y="34" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.5" font-weight="700" fill="{ROSE}">Ilustrație</text>')
    for ly in (24, 32, 40, 48):
        parts.append(f'<line x1="194" y1="{ly}" x2="234" y2="{ly}" stroke="#C6BFE0" stroke-width="1.5"/>')
    parts.append(f'<text x="138" y="63" font-family="Inter,sans-serif" font-size="6.8" font-weight="700" fill="{MUTED}">p. 4</text>')
    parts.append(f'<text x="234" y="63" text-anchor="end" font-family="Inter,sans-serif" font-size="6.8" font-weight="700" fill="{MUTED}">p. 5</text>')
    # Legend on far right
    parts.append(f'<text x="256" y="24" font-family="Inter,sans-serif" font-size="7.8" font-weight="800" fill="{LAV}">● Cotorul</text>')
    parts.append(f'<text x="256" y="38" font-family="Inter,sans-serif" font-size="7.8" font-weight="800" fill="{CYAN_DARK}">● Coperta &amp; Titlul</text>')
    parts.append(f'<text x="256" y="52" font-family="Inter,sans-serif" font-size="7.8" font-weight="800" fill="{ROSE}">● Pagini &amp; Desene</text>')
    parts.append(f'<text x="256" y="66" font-family="Inter,sans-serif" font-size="7.8" font-weight="800" fill="{MUTED}">● Număr de pagină</text>')
    parts.append('</svg>')
    return "".join(parts)


# =============================================================================
# VALUL 3 - 14 DIAGRAME REUTILIZABILE (Pregatitoare -> Clasa a IV-a)
# =============================================================================

def sound_position_train_svg(word_parts: tuple[str, str, str], highlight: int = 0) -> str:
    """3-wagon pastel train showing where a sound hides: Inceput (0), Mijloc (1), Sfarsit (2)."""
    labels = ["ÎNCEPUT", "MIJLOC", "SFÂRȘIT"]
    parts = ['<svg viewBox="0 0 116 44" width="106" height="40" style="display:block; margin:1mm auto;">']
    for i in range(3):
        x = 4 + i * 37
        is_hl = (i == highlight)
        bg = ROSE_PALE if is_hl else "#F6F4FB"
        col = ROSE if is_hl else "#C5BDD9"
        parts.append(f'<rect x="{x}" y="8" width="32" height="22" rx="5" fill="{bg}" stroke="{col}" stroke-width="{1.8 if is_hl else 1.1}"/>')
        if is_hl:
            parts.append(f'<circle cx="{x+16}" cy="19" r="5" fill="{ROSE}"/>')
        else:
            parts.append(f'<circle cx="{x+16}" cy="19" r="3" fill="#D5CEE8"/>')
        parts.append(f'<circle cx="{x+8}" cy="33" r="3" fill="{INK}"/><circle cx="{x+24}" cy="33" r="3" fill="{INK}"/>')
        if i < 2:
            parts.append(f'<line x1="{x+32}" y1="20" x2="{x+37}" y2="20" stroke="{INK}" stroke-width="1.5"/>')
    parts.append(f'<text x="58" y="42.5" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.5" font-weight="800" fill="{ROSE}">{labels[highlight]}</text>')
    parts.append('</svg>')
    return "".join(parts)


def punctuation_bubbles_svg() -> str:
    """3 expressive speech bubbles for . (calm), ? (question), ! (exclamation)."""
    parts = ['<svg viewBox="0 0 350 76" width="100%" style="display:block; max-height:24mm;">']
    items = [
        (8, 106, CYAN_PALE, CYAN_DARK, ".", "PUNCT", "Spune liniștit:", "„Afară ninge.”"),
        (122, 106, ROSE_PALE, ROSE, "?", "ÎNTREBARE", "Cere răspuns:", "„Vii la joacă?”"),
        (236, 106, HONEY_PALE, "#B56B14", "!", "MIRARE", "Emoție / strigăt:", "„Ce frumos e!”"),
    ]
    for x, w, bg, col, sym, lbl, sub, ex in items:
        parts.append(f'<rect x="{x}" y="4" width="{w}" height="56" rx="10" fill="{bg}" stroke="{col}" stroke-width="1.5"/>')
        parts.append(f'<polygon points="{x+20},60 {x+28},60 {x+16},70" fill="{bg}" stroke="{col}" stroke-width="1.3"/>')
        parts.append(f'<text x="{x+18}" y="31" text-anchor="middle" font-family="Fraunces,serif" font-size="22" font-weight="800" fill="{col}">{sym}</text>')
        parts.append(f'<text x="{x+64}" y="20" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{col}">{lbl}</text>')
        parts.append(f'<text x="{x+64}" y="33" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.8" fill="{MUTED}">{sub}</text>')
        parts.append(f'<text x="{x+64}" y="48" text-anchor="middle" font-family="Fraunces,serif" font-size="8" font-weight="700" fill="{INK}">{ex}</text>')
    parts.append('</svg>')
    return "".join(parts)


def pencil_grip_svg() -> str:
    """Visual checklist card for tripod pencil grip & healthy desk posture."""
    parts = ['<svg viewBox="0 0 350 74" width="100%" style="display:block; max-height:23mm;">']
    # Left: Pencil + 3 finger dots
    parts.append(f'<rect x="6" y="4" width="164" height="66" rx="8" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.3"/>')
    parts.append(f'<text x="88" y="17" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.6" font-weight="800" fill="{CYAN_DARK}">PRINDEREA ÎN 3 DEGETE</text>')
    # Creion inclinat, tinut in 3 degete (desenat orizontal, apoi rotit)
    g = []
    g.append(f'<polygon points="0,0 9,-3 9,3" fill="{INK}"/>')  # mina
    g.append(f'<polygon points="9,-3 24,-7.5 24,7.5 9,3" fill="#F3D9B1" stroke="#B9895A" stroke-width="0.8" stroke-linejoin="round"/>')  # lemnul ascutit
    g.append(f'<path d="M 24 -7.5 L 24 7.5" stroke="#B9895A" stroke-width="0.8"/>')
    g.append(f'<rect x="24" y="-7.5" width="86" height="15" fill="{HONEY}" stroke="#B56B14" stroke-width="0.9"/>')  # corp
    g.append(f'<rect x="24" y="-7.5" width="86" height="5" fill="#F2B661"/>')  # fateta luminata
    g.append(f'<rect x="110" y="-7.8" width="9" height="15.6" fill="#C9C4D6" stroke="{MUTED}" stroke-width="0.8"/>')  # inel metalic
    g.append(f'<line x1="113" y1="-7.8" x2="113" y2="7.8" stroke="{MUTED}" stroke-width="0.6"/><line x1="116" y1="-7.8" x2="116" y2="7.8" stroke="{MUTED}" stroke-width="0.6"/>')
    g.append(f'<path d="M 119 -7.5 L 128 -7.5 Q 133 -7.5 133 0 Q 133 7.5 128 7.5 L 119 7.5 Z" fill="#F4A6BF" stroke="{ROSE}" stroke-width="0.9"/>')  # guma
    # locurile degetelor: puncte colorate pe creion, aproape de varf
    g.append(f'<circle cx="40" cy="-7.5" r="4.6" fill="{CYAN_DARK}" stroke="#FFF" stroke-width="1.4"/>')
    g.append(f'<circle cx="34" cy="0" r="4.6" fill="{ROSE}" stroke="#FFF" stroke-width="1.4"/>')
    g.append(f'<circle cx="40" cy="7.5" r="4.6" fill="{LAV}" stroke="#FFF" stroke-width="1.4"/>')
    parts.append(f'<g transform="translate(18,56) rotate(-22) scale(0.62)">' + "".join(g) + '</g>')
    # zona de prindere
    legend = [(ROSE, "Degetul mare", 31), (CYAN_DARK, "Arătătorul", 42), (LAV, "Mijlociul (sprijin)", 53)]
    for col, txt, y in legend:
        parts.append(f'<circle cx="103" cy="{y-2.4}" r="3.6" fill="{col}"/>')
        parts.append(f'<text x="110" y="{y}" font-family="Inter,sans-serif" font-size="6.8" font-weight="700" fill="{INK}">{txt}</text>')
    parts.append(f'<text x="103" y="64" font-family="Inter,sans-serif" font-size="6" font-weight="600" fill="{MUTED}">aproape de vârf</text>')
    # Right: Posture icons
    parts.append(f'<rect x="180" y="4" width="164" height="66" rx="8" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.3"/>')
    parts.append(f'<text x="262" y="17" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.6" font-weight="800" fill="{LAV}">POSTURA LA BIROU</text>')
    checks = ["✓ Spatele drept, lipit de spătar", "✓ Picioarele sprijinite jos", "✓ Mâna liberă ține caietul", "✓ Lumină din stânga (pt. dreptaci)"]
    for i, c in enumerate(checks):
        parts.append(f'<text x="192" y="{31 + i*11}" font-family="Inter,sans-serif" font-size="7.2" font-weight="700" fill="{INK}">{c}</text>')
    parts.append('</svg>')
    return "".join(parts)


def mult_table_visual_svg(n: int) -> str:
    """Compact visual strip for Multiplication Table xN: skip-counting jumps + mini dot array (3 x N)."""
    col = [CYAN, ROSE, LAV, HONEY, MINT][n % 5]
    pale = {CYAN: CYAN_PALE, ROSE: ROSE_PALE, LAV: LAV_PALE, HONEY: HONEY_PALE, MINT: MINT_PALE}[col]
    parts = ['<svg viewBox="0 0 350 48" width="100%" style="display:block; max-height:15mm;">']
    # Left: Skip-counting jumps (0 -> n -> 2n -> 3n -> 4n -> 5n)
    parts.append(f'<line x1="12" y1="32" x2="224" y2="32" stroke="{INK}" stroke-width="1.4"/>')
    xs = [16 + i * 40 for i in range(6)]
    for i, x in enumerate(xs):
        parts.append(f'<circle cx="{x}" cy="32" r="3" fill="{col}"/>')
        parts.append(f'<text x="{x}" y="44" text-anchor="middle" font-family="Fraunces,serif" font-size="8.2" font-weight="700" fill="{INK}">{i*n}</text>')
        if i < 5:
            nx = xs[i + 1]
            parts.append(f'<path d="M {x} 30 Q {(x+nx)/2} 10 {nx} 30" fill="none" stroke="{col}" stroke-width="1.3"/>')
            if i == 0 or i == 1:
                parts.append(f'<text x="{(x+nx)/2}" y="14" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.8" font-weight="800" fill="{col}">+{n}</text>')
    # Right: Mini dot array for 3 x n
    parts.append(f'<rect x="238" y="4" width="106" height="40" rx="6" fill="{pale}" stroke="{col}" stroke-width="1.2"/>')
    dots_cols = min(n, 10)
    dx = min(9.0, 86.0 / max(dots_cols, 1))
    start_x = 291 - (dots_cols - 1) * dx / 2
    for r in range(3):
        for c in range(dots_cols):
            parts.append(f'<circle cx="{start_x + c*dx:.1f}" cy="{12 + r*8}" r="2.4" fill="{col}"/>')
    parts.append(f'<text x="291" y="40" text-anchor="middle" font-family="Inter,sans-serif" font-size="7" font-weight="800" fill="{INK}">3 rânduri × {n} = {3*n}</text>')
    parts.append('</svg>')
    return "".join(parts)


def figurative_ratio_svg(mult: int = 4, diff: str = "27") -> str:
    """Segment diagram for Difference & Ratio (1 seg vs 4 segs, diff = 3 segs = 27)."""
    parts = ['<svg viewBox="0 0 350 68" width="100%" style="display:block; max-height:22mm;">']
    sw = 46
    # Row 1: 1 segment
    parts.append(f'<text x="8" y="23" font-family="Inter,sans-serif" font-size="8.5" font-weight="700" fill="{INK}">Nr. 1:</text>')
    parts.append(f'<rect x="50" y="10" width="{sw}" height="18" rx="4" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.6"/>')
    parts.append(f'<text x="{50+sw/2}" y="22" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{CYAN_DARK}">1 seg.</text>')
    # Row 2: mult segments
    parts.append(f'<text x="8" y="49" font-family="Inter,sans-serif" font-size="8.5" font-weight="700" fill="{INK}">Nr. 2:</text>')
    for i in range(mult):
        x = 50 + i * (sw + 3)
        bg = CYAN_PALE if i == 0 else ROSE_PALE
        col = CYAN if i == 0 else ROSE
        parts.append(f'<rect x="{x}" y="36" width="{sw}" height="18" rx="4" fill="{bg}" stroke="{col}" stroke-width="1.5"/>')
        parts.append(f'<text x="{x+sw/2}" y="48" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="800" fill="{col}">1 seg.</text>')
    # Bracket over the extra (mult-1) segments
    bx1 = 50 + (sw + 3)
    bx2 = 50 + mult * (sw + 3) - 3
    parts.append(f'<path d="M {bx1} 57 L {bx1} 61 L {bx2} 61 L {bx2} 57" fill="none" stroke="{ROSE}" stroke-width="1.4"/>')
    parts.append(f'<text x="{(bx1+bx2)/2}" y="67.5" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{ROSE}">Diferența = {mult-1} segmente = {diff}</text>')
    # Right callout
    parts.append(f'<text x="260" y="26" font-family="Inter,sans-serif" font-size="7.8" font-weight="700" fill="{MUTED}">1 segment =</text>')
    parts.append(f'<text x="260" y="42" font-family="Fraunces,serif" font-size="11.5" font-weight="700" fill="{CYAN_DARK}">{diff} : {mult-1} = 9</text>')
    parts.append('</svg>')
    return "".join(parts)


def comparison_method_svg() -> str:
    """Visual equation for Metoda comparatiei: 3M + 2P = 22 vs 3M + 5P = 37 -> 3P = 15."""
    parts = ['<svg viewBox="0 0 350 74" width="100%" style="display:block; max-height:24mm;">']
    # Row 1
    parts.append(f'<rect x="6" y="4" width="212" height="28" rx="6" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.2"/>')
    for i in range(3):
        parts.append(f'<circle cx="{20+i*16}" cy="18" r="6" fill="{ROSE}"/><line x1="{15+i*16}" y1="13" x2="{25+i*16}" y2="23" stroke="#FFF" stroke-width="1.4"/>')
    parts.append(f'<text x="68" y="21" font-family="Inter,sans-serif" font-size="9" font-weight="800" fill="{INK}">+</text>')
    for i in range(2):
        parts.append(f'<circle cx="{86+i*16}" cy="18" r="6" fill="{MINT}"/>')
    parts.append(f'<text x="166" y="22" text-anchor="middle" font-family="Fraunces,serif" font-size="10" font-weight="700" fill="{INK}">= 22 lei</text>')
    # Row 2
    parts.append(f'<rect x="6" y="38" width="212" height="28" rx="6" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.2"/>')
    for i in range(3):
        parts.append(f'<circle cx="{20+i*16}" cy="52" r="6" fill="{ROSE}"/><line x1="{15+i*16}" y1="47" x2="{25+i*16}" y2="57" stroke="#FFF" stroke-width="1.4"/>')
    parts.append(f'<text x="68" y="55" font-family="Inter,sans-serif" font-size="9" font-weight="800" fill="{INK}">+</text>')
    for i in range(5):
        parts.append(f'<circle cx="{86+i*15}" cy="52" r="6" fill="{MINT}"/>')
    parts.append(f'<text x="190" y="56" text-anchor="middle" font-family="Fraunces,serif" font-size="10" font-weight="700" fill="{INK}">= 37 lei</text>')
    # Right result card
    parts.append(f'<rect x="228" y="8" width="116" height="54" rx="8" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="1.5"/>')
    parts.append(f'<text x="286" y="22" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="800" fill="{ROSE}">Merele egale se taie!</text>')
    parts.append(f'<text x="286" y="37" text-anchor="middle" font-family="Fraunces,serif" font-size="10" font-weight="700" fill="{MINT}">3 pere = 15 lei</text>')
    parts.append(f'<text x="286" y="52" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{INK}">1 pară = 5 lei ✓</text>')
    parts.append('</svg>')
    return "".join(parts)


def unit_reduction_svg(with_motion: bool = False) -> str:
    """Visual 2-step reduction to 1 unit (+ optional D = V x T triangle for Clasa IV)."""
    parts = ['<svg viewBox="0 0 350 70" width="100%" style="display:block; max-height:23mm;">']
    # 3 boxes for unit reduction
    bw = 70 if with_motion else 86
    xs = [6, 94, 182] if with_motion else [10, 132, 254]
    data = [
        ("4 caiete", "28 lei", CYAN_PALE, CYAN_DARK),
        ("1 CAIET", "7 lei", ROSE_PALE, ROSE),
        ("7 caiete", "49 lei", MINT_PALE, MINT),
    ]
    for x, (t1, t2, bg, col) in zip(xs, data):
        parts.append(f'<rect x="{x}" y="16" width="{bw}" height="38" rx="7" fill="{bg}" stroke="{col}" stroke-width="1.5"/>')
        parts.append(f'<text x="{x+bw/2}" y="31" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.8" font-weight="800" fill="{col}">{t1}</text>')
        parts.append(f'<text x="{x+bw/2}" y="45" text-anchor="middle" font-family="Fraunces,serif" font-size="10" font-weight="700" fill="{INK}">{t2}</text>')
    # Arrows
    for i, lbl in enumerate([": 4", "× 7"]):
        ax1 = xs[i] + bw + 2
        ax2 = xs[i + 1] - 3
        parts.append(f'<line x1="{ax1}" y1="35" x2="{ax2}" y2="35" stroke="{INK}" stroke-width="1.5"/>')
        parts.append(f'<polygon points="{ax2-3},32 {ax2+1},35 {ax2-3},38" fill="{INK}"/>')
        parts.append(f'<text x="{(ax1+ax2)/2}" y="27" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{ROSE if i==0 else MINT}">{lbl}</text>')
    if with_motion:
        # D = V x T triangle on far right
        parts.append(f'<polygon points="304,6 266,62 342,62" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="1.6"/>')
        parts.append(f'<line x1="283" y1="36" x2="325" y2="36" stroke="{HONEY}" stroke-width="1.2"/>')
        parts.append(f'<line x1="304" y1="36" x2="304" y2="62" stroke="{HONEY}" stroke-width="1.2"/>')
        parts.append(f'<text x="304" y="30" text-anchor="middle" font-family="Fraunces,serif" font-size="11" font-weight="800" fill="#B56B14">D</text>')
        parts.append(f'<text x="288" y="54" text-anchor="middle" font-family="Fraunces,serif" font-size="10" font-weight="800" fill="{INK}">V</text>')
        parts.append(f'<text x="320" y="54" text-anchor="middle" font-family="Fraunces,serif" font-size="10" font-weight="800" fill="{INK}">T</text>')
    parts.append('</svg>')
    return "".join(parts)


def roman_numerals_svg(full: bool = True) -> str:
    """Visual strip of Roman numerals + Left-subtract vs Right-add rule."""
    syms = [("I", "1"), ("V", "5"), ("X", "10"), ("L", "50"), ("C", "100")]
    if full:
        syms += [("D", "500"), ("M", "1000")]
    parts = ['<svg viewBox="0 0 350 76" width="100%" style="display:block; max-height:24mm;">']
    n = len(syms)
    bw = 42
    gap = (340 - n * bw) / max(n - 1, 1)
    for i, (r, v) in enumerate(syms):
        x = 5 + i * (bw + gap)
        bg = CYAN_PALE if i % 2 == 0 else LAV_PALE
        col = CYAN_DARK if i % 2 == 0 else LAV
        parts.append(f'<rect x="{x:.1f}" y="4" width="{bw}" height="34" rx="6" fill="{bg}" stroke="{col}" stroke-width="1.4"/>')
        parts.append(f'<text x="{x+bw/2:.1f}" y="20" text-anchor="middle" font-family="Fraunces,serif" font-size="12" font-weight="800" fill="{col}">{r}</text>')
        parts.append(f'<text x="{x+bw/2:.1f}" y="33" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="700" fill="{INK}">{v}</text>')
    # Bottom rule pills
    parts.append(f'<rect x="6" y="46" width="164" height="24" rx="6" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.2"/>')
    parts.append(f'<text x="88" y="61" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.8" font-weight="800" fill="{ROSE}">La STÂNGA = SCAZI: IV = 5-1 = 4</text>')
    parts.append(f'<rect x="180" y="46" width="164" height="24" rx="6" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="1.2"/>')
    parts.append(f'<text x="262" y="61" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.8" font-weight="800" fill="{MINT}">La DREAPTA = ADUNI: VI = 5+1 = 6</text>')
    parts.append('</svg>')
    return "".join(parts)


def arithmetic_mean_svg() -> str:
    """Intuitive visual leveling for Arithmetic Mean: bars (4, 8, 6) level out to dashed line at 6."""
    parts = ['<svg viewBox="0 0 350 76" width="100%" style="display:block; max-height:24mm;">']
    # Left bars: 4, 8, 6
    base_y = 60
    scale = 5.5
    bars = [(22, 4, CYAN), (62, 8, ROSE), (102, 6, LAV)]
    for x, val, col in bars:
        h = val * scale
        parts.append(f'<rect x="{x}" y="{base_y-h:.1f}" width="26" height="{h:.1f}" rx="3" fill="{col}" opacity="0.85"/>')
        parts.append(f'<text x="{x+13}" y="{base_y-h-3:.1f}" text-anchor="middle" font-family="Fraunces,serif" font-size="9" font-weight="700" fill="{col}">{val}</text>')
    # Mean line at 6
    my = base_y - 6 * scale
    parts.append(f'<line x1="14" y1="{my:.1f}" x2="138" y2="{my:.1f}" stroke="{INK}" stroke-width="1.4" stroke-dasharray="3 2"/>')
    # Arrow -> leveled
    parts.append(f'<line x1="152" y1="38" x2="178" y2="38" stroke="{INK}" stroke-width="1.6"/>')
    parts.append(f'<polygon points="176,34 182,38 176,42" fill="{INK}"/>')
    parts.append(f'<text x="166" y="31" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.8" font-weight="800" fill="{MUTED}">egale!</text>')
    # Right leveled bars: 6, 6, 6
    for i in range(3):
        x = 194 + i * 36
        h = 6 * scale
        parts.append(f'<rect x="{x}" y="{base_y-h:.1f}" width="26" height="{h:.1f}" rx="3" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="1.4"/>')
        parts.append(f'<text x="{x+13}" y="{base_y-h/2+3:.1f}" text-anchor="middle" font-family="Fraunces,serif" font-size="9.5" font-weight="800" fill="{MINT}">6</text>')
    parts.append(f'<text x="326" y="34" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="800" fill="{MINT}">MEDIA</text>')
    parts.append(f'<text x="326" y="48" text-anchor="middle" font-family="Fraunces,serif" font-size="11" font-weight="800" fill="{INK}">= 6</text>')
    parts.append(f'<text x="175" y="72" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.5" font-weight="700" fill="{MUTED}">(4 + 8 + 6) : 3 = 18 : 3 = 6 · Nivelezi toate coloanele la aceeași înălțime!</text>')
    parts.append('</svg>')
    return "".join(parts)


def triangle_perimeter_svg() -> str:
    """Labeled triangle with sides 5 cm, 7 cm, 9 cm and P = 21 cm."""
    parts = ['<svg viewBox="0 0 340 72" width="100%" style="display:block; max-height:23mm;">']
    parts.append(f'<polygon points="40,58 148,58 84,12" fill="{CYAN_PALE}" stroke="{CYAN_DARK}" stroke-width="2" stroke-linejoin="round"/>')
    parts.append(f'<text x="52" y="34" text-anchor="end" font-family="Inter,sans-serif" font-size="8.5" font-weight="800" fill="{ROSE}">a = 5 cm</text>')
    parts.append(f'<text x="122" y="34" font-family="Inter,sans-serif" font-size="8.5" font-weight="800" fill="{LAV}">b = 7 cm</text>')
    parts.append(f'<text x="94" y="69" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.5" font-weight="800" fill="{CYAN_DARK}">c = 9 cm</text>')
    # Formula card on right
    parts.append(f'<rect x="186" y="10" width="148" height="52" rx="8" fill="#F6F4FB" stroke="#D9D3EA" stroke-width="1.2"/>')
    parts.append(f'<text x="260" y="26" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.6" font-weight="800" fill="{MUTED}">ADUNI TOATE CELE 3 LATURI</text>')
    parts.append(f'<text x="260" y="42" text-anchor="middle" font-family="Fraunces,serif" font-size="10.5" font-weight="700" fill="{INK}">P = 5 + 7 + 9 = <tspan fill="{CYAN_DARK}">21 cm</tspan></text>')
    parts.append(f'<text x="260" y="55" text-anchor="middle" font-family="Inter,sans-serif" font-size="7" fill="{MUTED}">Laturi egale? Împarți P la 3!</text>')
    parts.append('</svg>')
    return "".join(parts)


def story_mountain_svg() -> str:
    """Visual Story Mountain for Narrative Text / Compunere: Inceput -> Intriga -> Punct culminant -> Incheiere."""
    parts = ['<svg viewBox="0 0 350 76" width="100%" style="display:block; max-height:24mm;">']
    # Mountain path
    parts.append(f'<path d="M 18 60 L 106 42 L 194 14 L 274 44 L 332 60" fill="none" stroke="{ROSE}" stroke-width="2.4" stroke-linejoin="round"/>')
    parts.append(f'<path d="M 18 60 L 106 42 L 194 14 L 274 44 L 332 60 L 332 66 L 18 66 Z" fill="{ROSE_PALE}" opacity="0.65"/>')
    pts = [
        (36, 56, "1. ÎNCEPUT", "Cine? Unde? Când?", CYAN_DARK),
        (114, 38, "2. INTRIGĂ", "Apare problema", LAV),
        (194, 14, "3. PUNCT CULMINANT", "Momentul maxim!", ROSE),
        (294, 50, "4. ÎNCHEIERE", "Cum s-a rezolvat", MINT),
    ]
    for x, y, lbl, sub, col in pts:
        parts.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{col}" stroke="#FFF" stroke-width="1.4"/>')
        ty = y - 8 if lbl.startswith("3") else (y - 12 if lbl.startswith("2") else y + 14)
        parts.append(f'<text x="{x}" y="{ty}" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="800" fill="{col}">{lbl}</text>')
    parts.append('</svg>')
    return "".join(parts)


def poem_anatomy_svg() -> str:
    """Annotated 4-line stanza showing Vers, Strofa, and color-coded Rima."""
    parts = ['<svg viewBox="0 0 350 78" width="100%" style="display:block; max-height:25mm;">']
    parts.append(f'<rect x="10" y="6" width="196" height="66" rx="7" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.3"/>')
    lines = [
        ("Somnoroase păsărele", "ele", ROSE),
        ("Pe la cuiburi se adună,", "ună", CYAN_DARK),
        ("Se ascund în rămurele —", "ele", ROSE),
        ("Noapte bună!", "ună", CYAN_DARK),
    ]
    for i, (txt, rima, col) in enumerate(lines):
        y = 21 + i * 14
        parts.append(f'<text x="20" y="{y}" font-family="Fraunces,serif" font-size="8.6" fill="{INK}">{txt}</text>')
        parts.append(f'<rect x="164" y="{y-8.5}" width="34" height="11" rx="4" fill="#FFFFFF" stroke="{col}" stroke-width="1"/>')
        parts.append(f'<text x="181" y="{y-0.5}" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.8" font-weight="800" fill="{col}">-{rima}</text>')
    # Brace & callouts on right
    parts.append(f'<path d="M 212 10 Q 218 10 218 20 L 218 34 Q 218 39 224 39 Q 218 39 218 44 L 218 58 Q 218 68 212 68" fill="none" stroke="{INK}" stroke-width="1.4"/>')
    parts.append(f'<text x="230" y="22" font-family="Inter,sans-serif" font-size="7.8" font-weight="800" fill="{CYAN_DARK}">● 1 rând = 1 VERS</text>')
    parts.append(f'<text x="230" y="42" font-family="Inter,sans-serif" font-size="7.8" font-weight="800" fill="{INK}">● 4 versuri = 1 STROFĂ</text>')
    parts.append(f'<text x="230" y="62" font-family="Inter,sans-serif" font-size="7.8" font-weight="800" fill="{ROSE}">● Final sonor = RIMĂ</text>')
    parts.append('</svg>')
    return "".join(parts)


def functional_card_svg(kind: str = "bilet") -> str:
    """Mini visual template for Bilet, Scrisoare/Invitatie, or Afis."""
    parts = ['<svg viewBox="0 0 350 78" width="100%" style="display:block; max-height:25mm;">']
    if kind == "afis":
        parts.append(f'<rect x="18" y="4" width="144" height="70" rx="6" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="1.6"/>')
        parts.append(f'<rect x="28" y="11" width="124" height="16" rx="4" fill="{ROSE}"/>')
        parts.append(f'<text x="90" y="22" text-anchor="middle" font-family="Fraunces,serif" font-size="8.5" font-weight="800" fill="#FFF">SERBAREA PRIMĂVERII</text>')
        parts.append(f'<text x="90" y="38" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="700" fill="{INK}">Când? Vineri, ora 10:00</text>')
        parts.append(f'<text x="90" y="50" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="700" fill="{INK}">Unde? Sala festivă</text>')
        parts.append(f'<text x="90" y="64" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.8" fill="{MUTED}">Organizator: Clasa a III-a</text>')
        notes = ["1. Titlu mare, vizibil de departe", "2. Când? (data și ora exactă)", "3. Unde? (locul evenimentului)", "4. Cine organizează / invită"]
    else:
        parts.append(f'<rect x="18" y="4" width="144" height="70" rx="6" fill="#FFFFFF" stroke="{CYAN}" stroke-width="1.5"/>')
        parts.append(f'<text x="154" y="15" text-anchor="end" font-family="Inter,sans-serif" font-size="6.8" font-weight="700" fill="{MUTED}">14 mai 2026</text>')
        parts.append(f'<text x="28" y="27" font-family="Fraunces,serif" font-size="8" font-weight="700" fill="{ROSE}">Dragă Andrei,</text>')
        parts.append(f'<text x="28" y="41" font-family="Inter,sans-serif" font-size="7" fill="{INK}">Te invit sâmbătă la ora 15</text>')
        parts.append(f'<text x="28" y="51" font-family="Inter,sans-serif" font-size="7" fill="{INK}">la ziua mea de naștere!</text>')
        parts.append(f'<text x="154" y="66" text-anchor="end" font-family="Fraunces,serif" font-size="7.8" font-weight="700" fill="{CYAN_DARK}">Cu drag, Mara</text>')
        notes = ["1. Data (în dreapta sus)", "2. Formula de adresare (+ virgulă!)", "3. Mesajul scurt și clar (ce, când, unde)", "4. Formula de încheiere & semnătura"]
    for i, n in enumerate(notes):
        parts.append(f'<text x="178" y="{19 + i*15}" font-family="Inter,sans-serif" font-size="7.8" font-weight="700" fill="{INK}">{n}</text>')
    parts.append('</svg>')
    return "".join(parts)


def mind_map_svg() -> str:
    """Radial pastel Mind Map for Istorie & Geografie (Clasa IV)."""
    parts = ['<svg viewBox="0 0 350 82" width="100%" style="display:block; max-height:26mm;">']
    branches = [
        (64, 18, CYAN_PALE, CYAN_DARK, "1. UNDE?", "Hartă · Vecini · Relief"),
        (286, 18, ROSE_PALE, ROSE, "2. CÂND?", "Ani-cheie · Epocă"),
        (64, 64, LAV_PALE, LAV, "3. CINE?", "Domnitori · Popoare"),
        (286, 64, MINT_PALE, MINT, "4. DE CE?", "Cauze → Urmări"),
    ]
    for bx, by, bg, col, t1, t2 in branches:
        parts.append(f'<line x1="175" y1="41" x2="{bx}" y2="{by}" stroke="{col}" stroke-width="1.8"/>')
        parts.append(f'<rect x="{bx-58}" y="{by-14}" width="116" height="28" rx="8" fill="{bg}" stroke="{col}" stroke-width="1.4"/>')
        parts.append(f'<text x="{bx}" y="{by-2}" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.6" font-weight="800" fill="{col}">{t1}</text>')
        parts.append(f'<text x="{bx}" y="{by+9}" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.8" fill="{INK}">{t2}</text>')
    # Center bubble
    parts.append(f'<ellipse cx="175" cy="41" rx="44" ry="20" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="2"/>')
    parts.append(f'<text x="175" y="39" text-anchor="middle" font-family="Fraunces,serif" font-size="9.5" font-weight="800" fill="#B56B14">TEMA</text>')
    parts.append(f'<text x="175" y="50" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.8" font-weight="700" fill="{INK}">lecției</text>')
    parts.append('</svg>')
    return "".join(parts)


