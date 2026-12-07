"""SmartyClub Picture-Book Vector Illustration Kit (SVG) for 5-6 year olds.
Charming, print-sharp, pastel-coordinated illustrations so a non-reading 5-6yo
understands every page visually in 2 seconds.
"""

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
SKIN = "#FFE0C2"
SKIN_STROKE = "#D49B6A"
INK = "#2C2847"
MUTED = "#6E6885"


def hand_svg(fingers: int, size: int = 44) -> str:
    """Cute illustrated hand showing 0..5 raised fingers."""
    f = max(0, min(5, fingers))
    parts = [f'<svg viewBox="0 0 64 68" width="{size}" height="{int(size*1.06)}" style="display:block; margin:0 auto;">']
    # Palm
    parts.append(f'<rect x="16" y="34" width="32" height="26" rx="11" fill="{SKIN}" stroke="{SKIN_STROKE}" stroke-width="1.8"/>')
    # 4 top fingers (index, middle, ring, pinky) + thumb
    finger_specs = [
        (19, 13, 6.8, 25),   # index (1)
        (27, 8,  6.8, 30),   # middle (2)
        (35, 11, 6.8, 27),   # ring (3)
        (43, 17, 6.2, 21),   # pinky (4)
    ]
    # Raised fingers
    for i, (x, y, w, h) in enumerate(finger_specs):
        if i < f:
            parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3.4" fill="{SKIN}" stroke="{SKIN_STROKE}" stroke-width="1.6"/>')
        else:
            # Folded knuckle bump
            parts.append(f'<rect x="{x}" y="31" width="{w}" height="8" rx="3.2" fill="#F5CFA8" stroke="{SKIN_STROKE}" stroke-width="1.2"/>')
    # Thumb (5th finger)
    if f == 5:
        parts.append(f'<path d="M 16 44 L 7 34 A 4 4 0 0 1 13 29 L 19 37 Z" fill="{SKIN}" stroke="{SKIN_STROKE}" stroke-width="1.6"/>')
    else:
        parts.append(f'<rect x="13" y="40" width="12" height="7" rx="3.5" fill="#F5CFA8" stroke="{SKIN_STROKE}" stroke-width="1.2"/>')
    # Cute smiley on palm if 0
    if f == 0:
        parts.append(f'<circle cx="28" cy="48" r="1.4" fill="{INK}"/><circle cx="36" cy="48" r="1.4" fill="{INK}"/>')
        parts.append(f'<path d="M 29 52 Q 32 55 35 52" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>')
    parts.append('</svg>')
    return "".join(parts)


def dice_svg(n: int, size: int = 48, col: str = CYAN) -> str:
    """Crisp rounded pastel dice face (1..6)."""
    dots_map = {
        1: [(30, 30)],
        2: [(18, 18), (42, 42)],
        3: [(18, 18), (30, 30), (42, 42)],
        4: [(18, 18), (42, 18), (18, 42), (42, 42)],
        5: [(18, 18), (42, 18), (30, 30), (18, 42), (42, 42)],
        6: [(18, 16), (42, 16), (18, 30), (42, 30), (18, 44), (42, 44)],
    }
    parts = [f'<svg viewBox="0 0 60 60" width="{size}" height="{size}" style="display:block; margin:0 auto;">']
    parts.append(f'<rect x="4" y="4" width="52" height="52" rx="11" fill="#FFFFFF" stroke="{col}" stroke-width="2.4"/>')
    parts.append(f'<rect x="7" y="7" width="46" height="46" rx="8" fill="#FAF9FC"/>')
    for dx, dy in dots_map.get(n, []):
        parts.append(f'<circle cx="{dx}" cy="{dy}" r="5.2" fill="{col}"/>')
    parts.append('</svg>')
    return "".join(parts)


def icon_svg(name: str, size: int = 34) -> str:
    """Charming flat-pastel picture-book icons for 5-6 year olds."""
    s = f'<svg viewBox="0 0 48 48" width="{size}" height="{size}" style="display:block; margin:0 auto;">'
    e = '</svg>'
    icons = {
        "apple": (
            f'<circle cx="24" cy="27" r="14" fill="{ROSE}" stroke="#A8325B" stroke-width="1.6"/>'
            f'<path d="M 24 13 Q 25 6 29 5" fill="none" stroke="#7A4F2A" stroke-width="2.4" stroke-linecap="round"/>'
            f'<ellipse cx="30" cy="11" rx="6" ry="3.2" transform="rotate(-22 30 11)" fill="{MINT}"/>'
            f'<ellipse cx="19" cy="22" rx="2.8" ry="5" transform="rotate(-18 19 22)" fill="#FFFFFF" opacity="0.45"/>'
        ),
        "pear": (
            f'<path d="M 24 11 C 29 11 31 19 34 25 C 37 31 34 41 24 41 C 14 41 11 31 14 25 C 17 19 19 11 24 11 Z" fill="#C4E89B" stroke="{MINT}" stroke-width="1.6"/>'
            f'<path d="M 24 11 L 26 5" stroke="#7A4F2A" stroke-width="2.2" stroke-linecap="round"/>'
        ),
        "banana": (
            f'<path d="M 10 31 C 16 40 34 38 39 16 C 33 27 20 31 10 31 Z" fill="#FFD966" stroke="{HONEY}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<circle cx="39" cy="15" r="2" fill="#7A4F2A"/>'
        ),
        "carrot": (
            f'<polygon points="14,38 35,19 26,11" fill="{HONEY}" stroke="#B56B14" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<path d="M 31 15 L 39 8 M 33 17 L 42 15 M 29 13 L 32 5" stroke="{MINT}" stroke-width="2.2" stroke-linecap="round"/>'
        ),
        "balloon": (
            f'<ellipse cx="24" cy="20" rx="12" ry="15" fill="{CYAN}" stroke="{CYAN_DARK}" stroke-width="1.6"/>'
            f'<polygon points="21,35 27,35 24,38" fill="{CYAN_DARK}"/>'
            f'<path d="M 24 38 Q 21 43 26 46" fill="none" stroke="{MUTED}" stroke-width="1.5"/>'
            f'<ellipse cx="19" cy="15" rx="2.5" ry="4.5" transform="rotate(-15 19 15)" fill="#FFFFFF" opacity="0.5"/>'
        ),
        "balloon_pop": (
            f'<ellipse cx="24" cy="20" rx="11" ry="14" fill="#EAE6F4" stroke="#B6AFCB" stroke-width="1.4" stroke-dasharray="3 2"/>'
            f'<line x1="15" y1="11" x2="33" y2="29" stroke="{ROSE}" stroke-width="2.2" stroke-linecap="round"/>'
            f'<line x1="33" y1="11" x2="15" y2="29" stroke="{ROSE}" stroke-width="2.2" stroke-linecap="round"/>'
        ),
        "star": (
            f'<polygon points="24,5 29,17 42,18 32,27 35,40 24,33 13,40 16,27 6,18 19,17" fill="#FFD966" stroke="{HONEY}" stroke-width="1.7" stroke-linejoin="round"/>'
        ),
        "sun": (
            f'<circle cx="24" cy="24" r="11" fill="#FFD966" stroke="{HONEY}" stroke-width="1.8"/>'
            + "".join(
                f'<line x1="24" y1="4" x2="24" y2="9" stroke="{HONEY}" stroke-width="2.2" stroke-linecap="round" transform="rotate({a} 24 24)"/>'
                for a in range(0, 360, 45)
            )
        ),
        "moon": (
            f'<path d="M 31 10 A 15 15 0 1 0 38 33 A 12 12 0 1 1 31 10 Z" fill="#FDE68A" stroke="{HONEY}" stroke-width="1.6"/>'
        ),
        "cloud": (
            f'<path d="M 13 34 H 36 A 7 7 0 0 0 37 20 A 10 10 0 0 0 18 17 A 8 8 0 0 0 13 34 Z" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.8"/>'
        ),
        "flower": (
            "".join(f'<circle cx="24" cy="12" r="6" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.3" transform="rotate({a} 24 24)"/>' for a in range(0, 360, 60))
            + f'<circle cx="24" cy="24" r="7" fill="#FFD966" stroke="{HONEY}" stroke-width="1.6"/>'
        ),
        "house": (
            f'<polygon points="24,7 41,22 7,22" fill="{ROSE}" stroke="#A8325B" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<rect x="11" y="22" width="26" height="19" rx="2" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="1.6"/>'
            f'<rect x="20" y="29" width="8" height="12" rx="1.5" fill="{CYAN}"/>'
        ),
        "cat": (
            f'<polygon points="12,18 14,7 22,14" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="1.6"/>'
            f'<polygon points="36,18 34,7 26,14" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="1.6"/>'
            f'<circle cx="24" cy="26" r="13" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="1.8"/>'
            f'<circle cx="19" cy="24" r="2" fill="{INK}"/><circle cx="29" cy="24" r="2" fill="{INK}"/>'
            f'<polygon points="22,27 26,27 24,30" fill="{ROSE}"/>'
        ),
        "dog": (
            f'<ellipse cx="11" cy="24" rx="5" ry="10" fill="#D4A373" stroke="#8C5E35" stroke-width="1.5"/>'
            f'<ellipse cx="37" cy="24" rx="5" ry="10" fill="#D4A373" stroke="#8C5E35" stroke-width="1.5"/>'
            f'<circle cx="24" cy="25" r="12" fill="#F3D5B5" stroke="#8C5E35" stroke-width="1.6"/>'
            f'<circle cx="19" cy="23" r="2" fill="{INK}"/><circle cx="29" cy="23" r="2" fill="{INK}"/>'
            f'<ellipse cx="24" cy="28" rx="3.2" ry="2.2" fill="{INK}"/>'
        ),
        "fish": (
            f'<polygon points="36,24 44,15 44,33" fill="{CYAN}" stroke="{CYAN_DARK}" stroke-width="1.5"/>'
            f'<ellipse cx="22" cy="24" rx="15" ry="10" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.8"/>'
            f'<circle cx="15" cy="22" r="2.2" fill="{INK}"/>'
        ),
        "bee": (
            f'<ellipse cx="20" cy="13" rx="6" ry="4" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.2"/>'
            f'<ellipse cx="28" cy="13" rx="6" ry="4" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.2"/>'
            f'<ellipse cx="24" cy="26" rx="14" ry="10" fill="#FFD966" stroke="{INK}" stroke-width="1.6"/>'
            f'<line x1="20" y1="16" x2="20" y2="36" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="28" y1="16" x2="28" y2="36" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="14" cy="24" r="1.8" fill="{INK}"/>'
        ),
        "elephant": (
            f'<ellipse cx="12" cy="24" rx="7" ry="10" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.6"/>'
            f'<ellipse cx="36" cy="24" rx="7" ry="10" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.6"/>'
            f'<circle cx="24" cy="23" r="11" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.7"/>'
            f'<path d="M 24 27 Q 24 40 31 39" fill="none" stroke="{LAV}" stroke-width="4.2" stroke-linecap="round"/>'
            f'<circle cx="20" cy="21" r="1.8" fill="{INK}"/><circle cx="28" cy="21" r="1.8" fill="{INK}"/>'
        ),
        "heart": (
            f'<path d="M 24 40 C 12 31 7 23 7 16 A 9 9 0 0 1 24 13 A 9 9 0 0 1 41 16 C 41 23 36 31 24 40 Z" fill="{ROSE}" stroke="#A8325B" stroke-width="1.6"/>'
        ),
        "glasses": (
            f'<circle cx="15" cy="25" r="8" fill="{CYAN_PALE}" stroke="{INK}" stroke-width="2"/>'
            f'<circle cx="33" cy="25" r="8" fill="{CYAN_PALE}" stroke="{INK}" stroke-width="2"/>'
            f'<line x1="23" y1="25" x2="25" y2="25" stroke="{INK}" stroke-width="2.2"/>'
        ),
        "bear": (
            f'<circle cx="13" cy="14" r="5.5" fill="#D4A373" stroke="#8C5E35" stroke-width="1.5"/>'
            f'<circle cx="35" cy="14" r="5.5" fill="#D4A373" stroke="#8C5E35" stroke-width="1.5"/>'
            f'<circle cx="24" cy="26" r="13" fill="#D4A373" stroke="#8C5E35" stroke-width="1.6"/>'
            f'<ellipse cx="24" cy="30" rx="6" ry="4.5" fill="#F3D5B5"/>'
            f'<circle cx="19" cy="23" r="2" fill="{INK}"/><circle cx="29" cy="23" r="2" fill="{INK}"/>'
            f'<circle cx="24" cy="28" r="2" fill="{INK}"/>'
        ),
        "car": (
            f'<path d="M 10 26 L 15 16 H 33 L 38 26 Z" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.6"/>'
            f'<rect x="6" y="25" width="36" height="10" rx="4" fill="{ROSE}" stroke="#A8325B" stroke-width="1.5"/>'
            f'<circle cx="14" cy="36" r="4.5" fill="{INK}"/><circle cx="34" cy="36" r="4.5" fill="{INK}"/>'
        ),
        "bus": (
            f'<rect x="6" y="14" width="36" height="20" rx="4" fill="#FFD966" stroke="{HONEY}" stroke-width="1.6"/>'
            f'<rect x="10" y="18" width="8" height="7" rx="1" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1"/>'
            f'<rect x="21" y="18" width="8" height="7" rx="1" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1"/>'
            f'<rect x="32" y="18" width="6" height="7" rx="1" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1"/>'
            f'<circle cx="14" cy="36" r="4" fill="{INK}"/><circle cx="34" cy="36" r="4" fill="{INK}"/>'
        ),
        "plane": (
            # Top & bottom wings
            f'<polygon points="18,22 25,6 30,6 27,22" fill="{LAV}" stroke="#593B99" stroke-width="1.2" stroke-linejoin="round"/>'
            f'<polygon points="18,28 25,42 30,42 27,28" fill="{LAV}" stroke="#593B99" stroke-width="1.2" stroke-linejoin="round"/>'
            # Tail fin
            f'<polygon points="7,24 4,13 10,13 13,22" fill="{ROSE}" stroke="#A8325B" stroke-width="1.2" stroke-linejoin="round"/>'
            # Fuselage
            f'<path d="M 7 22 H 35 C 42 22 44 25 44 25 C 44 25 42 28 35 28 H 7 Z" fill="{LAV_PALE}" stroke="#593B99" stroke-width="1.6" stroke-linejoin="round"/>'
            # Windows
            f'<circle cx="17" cy="25" r="1.5" fill="{CYAN_DARK}"/><circle cx="23" cy="25" r="1.5" fill="{CYAN_DARK}"/><circle cx="29" cy="25" r="1.5" fill="{CYAN_DARK}"/>'
            f'<path d="M 35 23.2 L 39 24.5 L 35 25.8 Z" fill="{CYAN}"/>'
        ),
        "bike": (
            f'<circle cx="13" cy="33" r="8" fill="none" stroke="{CYAN_DARK}" stroke-width="2.2"/>'
            f'<circle cx="35" cy="33" r="8" fill="none" stroke="{CYAN_DARK}" stroke-width="2.2"/>'
            f'<polyline points="13,33 22,20 35,33 25,20 19,20" fill="none" stroke="{ROSE}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<line x1="31" y1="16" x2="36" y2="16" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>'
            f'<line x1="33" y1="16" x2="35" y2="33" stroke="{ROSE}" stroke-width="1.8"/>'
        ),
        "candle": (
            f'<rect x="18" y="21" width="12" height="21" rx="2" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.6"/>'
            f'<path d="M 24 7 C 28 13 28 18 24 20 C 20 18 20 13 24 7 Z" fill="#FFD966" stroke="{HONEY}" stroke-width="1.5"/>'
        ),
        "butterfly": (
            f'<ellipse cx="15" cy="20" rx="9" ry="7" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.6"/>'
            f'<ellipse cx="33" cy="20" rx="9" ry="7" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.6"/>'
            f'<ellipse cx="16" cy="31" rx="7" ry="5.5" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.5"/>'
            f'<ellipse cx="32" cy="31" rx="7" ry="5.5" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.5"/>'
            f'<rect x="22" y="14" width="4" height="22" rx="2" fill="{INK}"/>'
        ),
        "leaf": (
            f'<path d="M 24 7 C 37 14 39 30 24 41 C 9 30 11 14 24 7 Z" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="1.8"/>'
            f'<line x1="24" y1="10" x2="24" y2="43" stroke="{MINT}" stroke-width="1.5"/>'
        ),
        "book": (
            f'<rect x="8" y="10" width="16" height="28" rx="2" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.6"/>'
            f'<rect x="24" y="10" width="16" height="28" rx="2" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.6"/>'
        ),
        "tree": (
            f'<rect x="21" y="28" width="6" height="14" rx="1.5" fill="#B57B4C"/>'
            f'<circle cx="24" cy="20" r="12" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="1.8"/>'
        ),
    }
    return s + icons.get(name, icons["star"]) + e


def croc_compare_svg() -> str:
    """Cute hungry green crocodile opening mouth toward the bigger group of apples (3 < 6)."""
    parts = ['<svg viewBox="0 0 340 74" width="100%" style="display:block; max-height:24mm;">']
    # Left pile: 3 apples
    for x, y in [(28, 32), (50, 32), (39, 50)]:
        parts.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{ROSE}"/><ellipse cx="{x+3}" cy="{y-9}" rx="3.5" ry="1.8" fill="{MINT}"/>')
    parts.append(f'<text x="39" y="70" text-anchor="middle" font-family="Fraunces,serif" font-size="11" font-weight="700" fill="{INK}">3 mere</text>')
    # Center: Cute Crocodile mouth (<)
    parts.append(f'<path d="M 196 14 L 136 37 L 196 60" fill="none" stroke="{MINT}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    # Crocodile teeth
    parts.append(f'<polygon points="172,22 178,30 183,18" fill="#FFFFFF" stroke="{MINT}" stroke-width="0.9"/>')
    parts.append(f'<polygon points="172,52 178,44 183,56" fill="#FFFFFF" stroke="{MINT}" stroke-width="0.9"/>')
    # Cute eye on top jaw
    parts.append(f'<circle cx="158" cy="21" r="6" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="1.5"/>')
    parts.append(f'<circle cx="160" cy="21" r="2.5" fill="{INK}"/>')
    parts.append(f'<text x="166" y="71" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{MINT}">3 &lt; 6 (mănâncă pe cel MARE!)</text>')
    # Right pile: 6 apples
    for r in range(2):
        for c in range(3):
            x, y = 256 + c * 24, 26 + r * 22
            parts.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{ROSE}"/><ellipse cx="{x+3}" cy="{y-9}" rx="3.5" ry="1.8" fill="{MINT}"/>')
    parts.append(f'<text x="280" y="70" text-anchor="middle" font-family="Fraunces,serif" font-size="11" font-weight="700" fill="{INK}">6 mere</text>')
    parts.append('</svg>')
    return "".join(parts)


def train_numbers_svg(items: list[tuple[str, str]], highlight: int = -1) -> str:
    """Colorful train with locomotive + wagons for neighbors or ordinal numbers."""
    n = len(items)
    w = 54
    gap = 8
    vw = 54 + n * (w + gap) + 12
    cols = [CYAN, ROSE, LAV, HONEY, MINT]
    parts = [f'<svg viewBox="0 0 {vw} 68" width="100%" style="display:block; max-height:22mm;">']
    # Track
    parts.append(f'<line x1="6" y1="60" x2="{vw-6}" y2="60" stroke="#D3CEE3" stroke-width="2"/>')
    # Locomotive
    parts.append(f'<rect x="10" y="18" width="38" height="32" rx="6" fill="{ROSE}" stroke="#A8325B" stroke-width="1.5"/>')
    parts.append(f'<rect x="14" y="9" width="10" height="10" rx="2" fill="{INK}"/>')
    parts.append(f'<circle cx="16" cy="5" r="3" fill="{CYAN_PALE}"/><circle cx="24" cy="4" r="2.2" fill="{CYAN_PALE}"/>')
    parts.append(f'<rect x="26" y="23" width="16" height="11" rx="2" fill="#FFFFFF"/>')
    parts.append(f'<circle cx="19" cy="54" r="5" fill="{INK}"/><circle cx="39" cy="54" r="5" fill="{INK}"/>')
    # Wagons
    for i, (big_txt, sub_txt) in enumerate(items):
        x = 56 + i * (w + gap)
        col = cols[i % len(cols)]
        bg = "#FEF3E2" if i == highlight else "#FFFFFF"
        sw = "2.4" if i == highlight else "1.5"
        parts.append(f'<line x1="{x-gap}" y1="38" x2="{x}" y2="38" stroke="{INK}" stroke-width="2"/>')
        parts.append(f'<rect x="{x}" y="18" width="{w}" height="32" rx="6" fill="{bg}" stroke="{col}" stroke-width="{sw}"/>')
        parts.append(f'<text x="{x+w/2}" y="35" text-anchor="middle" font-family="Fraunces,serif" font-size="13" font-weight="700" fill="{col}">{big_txt}</text>')
        parts.append(f'<text x="{x+w/2}" y="46" text-anchor="middle" font-family="Inter,sans-serif" font-size="6.8" font-weight="700" fill="{MUTED}">{sub_txt}</text>')
        parts.append(f'<circle cx="{x+13}" cy="54" r="4.5" fill="{INK}"/><circle cx="{x+w-13}" cy="54" r="4.5" fill="{INK}"/>')
    parts.append('</svg>')
    return "".join(parts)


def ten_frame_svg(total: int, first: int, col1: str = CYAN, col2: str = ROSE) -> str:
    """Visual 5-frame or 10-frame showing number bonds (e.g. 2+3=5 or 7+3=10)."""
    cols = 5
    rows = 1 if total <= 5 else 2
    cell = 26
    vw = cols * cell + 16
    vh = rows * cell + 16
    parts = [f'<svg viewBox="0 0 {vw} {vh}" width="{vw}" height="{vh}" style="display:block; margin:0 auto;">']
    idx = 0
    for r in range(rows):
        for c in range(cols):
            x, y = 8 + c * cell, 8 + r * cell
            parts.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="#FFFFFF" stroke="#C5BDD9" stroke-width="1.3"/>')
            if idx < total:
                dot_c = col1 if idx < first else col2
                parts.append(f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="8.2" fill="{dot_c}"/>')
            idx += 1
    parts.append(f'<rect x="8" y="8" width="{cols*cell}" height="{rows*cell}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    parts.append('</svg>')
    return "".join(parts)


def spatial_scene_svg(kind: str) -> str:
    """4 unmistakable illustrated scenes: Sus/Jos, Stanga/Dreapta (real hands), Inauntru/Afara, Fata/Spate (vertical depth)."""
    parts = ['<svg viewBox="0 0 156 76" width="144" height="70" style="display:block; margin:0 auto;">']
    if kind == "sus_jos":
        parts.append(f'<rect x="4" y="4" width="148" height="68" rx="7" fill="{CYAN_PALE}"/>')
        parts.append(f'<rect x="4" y="50" width="148" height="22" rx="4" fill="{MINT_PALE}"/>')
        parts.append(f'<circle cx="28" cy="22" r="9" fill="#FFD966" stroke="{HONEY}" stroke-width="1.5"/>')
        parts.append(f'<path d="M 58 29 H 96 A 7 7 0 0 0 96 15 A 9 9 0 0 0 77 12 A 7 7 0 0 0 58 29 Z" fill="#FFFFFF" stroke="{CYAN}" stroke-width="1.5"/>')
        parts.append(f'<text x="124" y="25" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.5" font-weight="800" fill="{CYAN_DARK}">SUS ↑</text>')
        parts.append(f'<text x="78" y="64" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.5" font-weight="800" fill="{MINT}">JOS ↓ (iarba)</text>')
    elif kind == "stanga_dreapta":
        # Real left hand (thumb on right) & right hand (thumb on left + golden star!)
        # Left hand centered at x=42
        parts.append(f'<rect x="28" y="29" width="26" height="22" rx="8" fill="{SKIN}" stroke="{SKIN_STROKE}" stroke-width="1.5"/>')
        for fx, fy, fh in [(30, 14, 17), (36, 9, 22), (42, 11, 20), (48, 16, 15)]:
            parts.append(f'<rect x="{fx}" y="{fy}" width="5" height="{fh}" rx="2.5" fill="{SKIN}" stroke="{SKIN_STROKE}" stroke-width="1.2"/>')
        parts.append(f'<path d="M 54 37 L 61 29 A 3 3 0 0 1 65 33 L 57 42 Z" fill="{SKIN}" stroke="{SKIN_STROKE}" stroke-width="1.2"/>')
        parts.append(f'<text x="42" y="65" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.2" font-weight="800" fill="{CYAN_DARK}">← STÂNGA</text>')
        # Right hand centered at x=114
        parts.append(f'<rect x="102" y="29" width="26" height="22" rx="8" fill="{SKIN}" stroke="{SKIN_STROKE}" stroke-width="1.5"/>')
        for fx, fy, fh in [(104, 16, 15), (110, 11, 20), (116, 9, 22), (122, 14, 17)]:
            parts.append(f'<rect x="{fx}" y="{fy}" width="5" height="{fh}" rx="2.5" fill="{SKIN}" stroke="{SKIN_STROKE}" stroke-width="1.2"/>')
        parts.append(f'<path d="M 102 37 L 95 29 A 3 3 0 0 0 91 33 L 99 42 Z" fill="{SKIN}" stroke="{SKIN_STROKE}" stroke-width="1.2"/>')
        # Star on right hand palm
        parts.append(f'<polygon points="115,33 117,38 122,38 118,41 119,46 115,43 111,46 112,41 108,38 113,38" fill="#FFD966" stroke="{HONEY}" stroke-width="1"/>')
        parts.append(f'<text x="114" y="65" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.2" font-weight="800" fill="{ROSE}">DREAPTA ★ →</text>')
    elif kind == "inauntru_afara":
        # Big open box with ball + word ÎNĂUNTRU inside, and ball + word AFARĂ outside!
        parts.append(f'<rect x="10" y="14" width="84" height="52" rx="6" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="2"/>')
        parts.append(f'<circle cx="52" cy="33" r="10" fill="{LAV}"/><circle cx="49" cy="30" r="2.5" fill="#FFFFFF" opacity="0.5"/>')
        parts.append(f'<text x="52" y="57" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.2" font-weight="800" fill="{LAV}">ÎNĂUNTRU</text>')
        # Outside ball + label
        parts.append(f'<circle cx="128" cy="33" r="10" fill="{ROSE}"/><circle cx="125" cy="30" r="2.5" fill="#FFFFFF" opacity="0.5"/>')
        parts.append(f'<text x="128" y="57" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.2" font-weight="800" fill="{ROSE}">AFARĂ</text>')
    else:  # fata_spate (vertical depth: peeking BEHIND top of box vs standing IN FRONT of bottom!)
        # Character peeking behind top of box (ÎN SPATE)
        parts.append(f'<circle cx="78" cy="21" r="11" fill="{ROSE}" stroke="#A8325B" stroke-width="1.4"/>')
        parts.append(f'<circle cx="74" cy="19" r="1.6" fill="#FFFFFF"/><circle cx="82" cy="19" r="1.6" fill="#FFFFFF"/>')
        parts.append(f'<text x="124" y="21" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{ROSE}">ÎN SPATE ↑</text>')
        # Box in middle (hides lower half of back character!)
        parts.append(f'<rect x="46" y="23" width="64" height="30" rx="5" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="2"/>')
        # Character standing IN FRONT of bottom of box (overlapping box!)
        parts.append(f'<circle cx="78" cy="54" r="12" fill="{CYAN}" stroke="{CYAN_DARK}" stroke-width="1.5"/>')
        parts.append(f'<circle cx="74" cy="52" r="1.7" fill="#FFFFFF"/><circle cx="82" cy="52" r="1.7" fill="#FFFFFF"/>')
        parts.append(f'<path d="M 74 57 Q 78 60 82 57" fill="none" stroke="#FFFFFF" stroke-width="1.3" stroke-linecap="round"/>')
        parts.append(f'<text x="124" y="61" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="800" fill="{CYAN_DARK}">ÎN FAȚĂ ↓</text>')
    parts.append('</svg>')
    return "".join(parts)


def symmetry_art_svg(kind: str) -> str:
    """Real illustrated Butterfly, Heart, or Leaf with dashed mirror axis down the center."""
    base = icon_svg(kind, size=62)
    # Inject vertical dashed axis before </svg>
    axis = f'<line x1="24" y1="3" x2="24" y2="45" stroke="{INK}" stroke-width="1.6" stroke-dasharray="3 2"/></svg>'
    return base.replace("</svg>", axis)


def tracing_card_svg(kind: str) -> str:
    """Big visual pre-writing tracing paths (rain from clouds, mountains, waves, balloons)."""
    parts = ['<svg viewBox="0 0 150 48" width="100%" style="display:block; max-height:15mm;">']
    if kind == "rain":
        parts.append(f'<path d="M 12 16 H 138" stroke="{CYAN_PALE}" stroke-width="10" stroke-linecap="round"/>')
        for x in range(20, 140, 22):
            parts.append(f'<line x1="{x}" y1="16" x2="{x-4}" y2="42" stroke="{CYAN}" stroke-width="2.4" stroke-dasharray="4 3" stroke-linecap="round"/>')
    elif kind == "mountains":
        parts.append(f'<polyline points="10,40 32,12 54,40 76,12 98,40 120,12 142,40" fill="none" stroke="{ROSE}" stroke-width="2.6" stroke-dasharray="4 3" stroke-linecap="round" stroke-linejoin="round"/>')
    elif kind == "waves":
        parts.append(f'<path d="M 8 28 Q 24 8 40 28 T 72 28 T 104 28 T 136 28" fill="none" stroke="{LAV}" stroke-width="2.6" stroke-dasharray="4 3" stroke-linecap="round"/>')
    else:  # balloons
        for x, col in [(24, HONEY), (58, CYAN), (92, ROSE), (126, MINT)]:
            parts.append(f'<circle cx="{x}" cy="24" r="14" fill="none" stroke="{col}" stroke-width="2.4" stroke-dasharray="4 3"/>')
    parts.append('</svg>')
    return "".join(parts)


def pairing_svg(apples: int, stars: int) -> str:
    """Exact center-to-center 1-to-1 pairing of apples (top) and stars (bottom)."""
    n = max(apples, stars)
    step = 26
    vw = n * step + 12
    parts = [f'<svg viewBox="0 0 {vw} 72" width="{min(116, vw)}" height="68" style="display:block; margin:0 auto;">']
    # Pairing lines for matched indices
    for i in range(min(apples, stars)):
        cx = 6 + i * step + step / 2
        parts.append(f'<line x1="{cx:.1f}" y1="24" x2="{cx:.1f}" y2="46" stroke="{CYAN}" stroke-width="1.6" stroke-dasharray="3 2"/>')
    # Top row: apples
    for i in range(apples):
        cx = 6 + i * step + step / 2
        parts.append(f'<circle cx="{cx:.1f}" cy="15" r="8" fill="{ROSE}" stroke="#A8325B" stroke-width="1.2"/>')
        parts.append(f'<ellipse cx="{cx+3:.1f}" cy="6.5" rx="3.4" ry="1.8" transform="rotate(-20 {cx+3:.1f} 6.5)" fill="{MINT}"/>')
    # Bottom row: stars
    for i in range(stars):
        cx = 6 + i * step + step / 2
        cy = 56
        pts = f"{cx},{cy-9} {cx+2.6},{cy-2.8} {cx+9},{cy-2.2} {cx+4},{cy+2} {cx+5.6},{cy+8.4} {cx},{cy+5} {cx-5.6},{cy+8.4} {cx-4},{cy+2} {cx-9},{cy-2.2} {cx-2.6},{cy-2.8}"
        parts.append(f'<polygon points="{pts}" fill="#FFD966" stroke="{HONEY}" stroke-width="1.2" stroke-linejoin="round"/>')
    parts.append('</svg>')
    return "".join(parts)


def compare_lengths_svg() -> str:
    """3 colored rulers aligned at the left edge: scurt, mijlociu, lung."""
    parts = ['<svg viewBox="0 0 130 68" width="120" height="62" style="display:block; margin:0 auto;">']
    bars = [
        (8,  42, ROSE_PALE, ROSE, "scurt"),
        (28, 76, HONEY_PALE, HONEY, "mijlociu"),
        (48, 114, CYAN_PALE, CYAN, "lung"),
    ]
    for y, w, bg, col, lbl in bars:
        parts.append(f'<rect x="8" y="{y}" width="{w}" height="14" rx="2" fill="{bg}" stroke="{col}" stroke-width="1.4"/>')
        for tx in range(16, 8 + w - 4, 10):
            parts.append(f'<line x1="{tx}" y1="{y}" x2="{tx}" y2="{y+4.5}" stroke="{col}" stroke-width="0.9"/>')
        parts.append(f'<text x="{8 + w/2}" y="{y+10.5}" text-anchor="middle" font-family="Inter,sans-serif" font-size="7" font-weight="800" fill="{INK}">{lbl}</text>')
    parts.append('</svg>')
    return "".join(parts)


def feather_stone_scale_svg() -> str:
    """Tilted balance scale: light feather UP on left vs heavy stone DOWN on right."""
    parts = ['<svg viewBox="0 0 136 68" width="126" height="62" style="display:block; margin:0 auto;">']
    # Base triangle
    parts.append(f'<polygon points="56,62 80,62 68,36" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.4"/>')
    # Tilted beam (left high, right low)
    parts.append(f'<line x1="18" y1="28" x2="118" y2="44" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>')
    # Left pan (feather - UP!)
    parts.append(f'<line x1="12" y1="28" x2="40" y2="28" stroke="{CYAN}" stroke-width="2" stroke-linecap="round"/>')
    parts.append(f'<path d="M 18 24 Q 26 10 38 14 Q 32 23 18 24 Z" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.3"/>')
    parts.append(f'<text x="26" y="42" text-anchor="middle" font-family="Inter,sans-serif" font-size="7" font-weight="800" fill="{CYAN_DARK}">ușor (pană) ↑</text>')
    # Right pan (stone - DOWN!)
    parts.append(f'<line x1="94" y1="44" x2="124" y2="44" stroke="{ROSE}" stroke-width="2" stroke-linecap="round"/>')
    parts.append(f'<ellipse cx="109" cy="36" rx="12" ry="7.5" fill="#9E98B3" stroke="{INK}" stroke-width="1.3"/>')
    parts.append(f'<text x="108" y="57" text-anchor="middle" font-family="Inter,sans-serif" font-size="7" font-weight="800" fill="{ROSE}">greu (piatră) ↓</text>')
    parts.append('</svg>')
    return "".join(parts)


def three_glasses_svg() -> str:
    """3 clear glasses: gol, pe jumatate, plin."""
    parts = ['<svg viewBox="0 0 136 68" width="126" height="62" style="display:block; margin:0 auto;">']
    specs = [(10, 0.0, "gol"), (52, 0.5, "jumătate"), (94, 0.9, "plin")]
    for x, fill_ratio, lbl in specs:
        # Water fill
        if fill_ratio > 0:
            wh = int(34 * fill_ratio)
            wy = 46 - wh
            parts.append(f'<rect x="{x+3}" y="{wy}" width="26" height="{wh}" rx="2" fill="{CYAN}" opacity="0.55"/>')
        # Glass outline
        parts.append(f'<path d="M {x+2} 10 L {x+4} 46 Q {x+16} 49 {x+28} 46 L {x+30} 10 Z" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>')
        parts.append(f'<ellipse cx="{x+16}" cy="10" rx="14" ry="3" fill="#FFFFFF" stroke="{INK}" stroke-width="1.2"/>')
        parts.append(f'<text x="{x+16}" y="61" text-anchor="middle" font-family="Inter,sans-serif" font-size="7.2" font-weight="800" fill="{CYAN_DARK}">{lbl}</text>')
    parts.append('</svg>')
    return "".join(parts)


def clap_svg(size: int = 24) -> str:
    """Cute clapping hands icon with sound sparks for syllable clapping."""
    return (
        f'<svg viewBox="0 0 36 32" width="{size}" height="{int(size*0.89)}" style="display:inline-block; vertical-align:middle;">'
        f'<line x1="18" y1="2" x2="18" y2="7" stroke="{HONEY}" stroke-width="1.8" stroke-linecap="round"/>'
        f'<line x1="10" y1="5" x2="13" y2="9" stroke="{ROSE}" stroke-width="1.6" stroke-linecap="round"/>'
        f'<line x1="26" y1="5" x2="23" y2="9" stroke="{ROSE}" stroke-width="1.6" stroke-linecap="round"/>'
        f'<ellipse cx="14" cy="20" rx="6" ry="9" transform="rotate(-24 14 20)" fill="{SKIN}" stroke="{SKIN_STROKE}" stroke-width="1.4"/>'
        f'<ellipse cx="22" cy="20" rx="6" ry="9" transform="rotate(24 22 20)" fill="{SKIN}" stroke="{SKIN_STROKE}" stroke-width="1.4"/>'
        f'</svg>'
    )


def opposite_pair_svg(kind: str) -> str:
    """Visual opposite pairs for 5-6 year olds (mare/mic, zi/noapte, vesel/trist, plin/gol, cald/rece, sus/jos)."""
    parts = ['<svg viewBox="0 0 112 40" width="104" height="37" style="display:block; margin:0 auto;">']
    parts.append(f'<text x="56" y="24" text-anchor="middle" font-family="Inter,sans-serif" font-size="11" font-weight="800" fill="{MUTED}">↔</text>')
    if kind == "mare_mic":
        parts.append(f'<circle cx="24" cy="20" r="15" fill="{CYAN_PALE}" stroke="{CYAN}" stroke-width="1.8"/>')
        parts.append(f'<circle cx="88" cy="26" r="6" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.6"/>')
    elif kind == "zi_noapte":
        parts.append(f'<circle cx="24" cy="20" r="9" fill="#FFD966" stroke="{HONEY}" stroke-width="1.6"/>')
        for a in range(0, 360, 45):
            parts.append(f'<line x1="24" y1="5" x2="24" y2="9" stroke="{HONEY}" stroke-width="1.6" stroke-linecap="round" transform="rotate({a} 24 20)"/>')
        parts.append(f'<path d="M 92 10 A 11 11 0 1 0 97 29 A 8.5 8.5 0 1 1 92 10 Z" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.6"/>')
    elif kind == "vesel_trist":
        # Happy
        parts.append(f'<circle cx="24" cy="20" r="13" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="1.7"/>')
        parts.append(f'<circle cx="20" cy="17" r="1.6" fill="{INK}"/><circle cx="28" cy="17" r="1.6" fill="{INK}"/>')
        parts.append(f'<path d="M 18 23 Q 24 29 30 23" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>')
        # Sad
        parts.append(f'<circle cx="88" cy="20" r="13" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.7"/>')
        parts.append(f'<circle cx="84" cy="17" r="1.6" fill="{INK}"/><circle cx="92" cy="17" r="1.6" fill="{INK}"/>')
        parts.append(f'<path d="M 82 27 Q 88 21 94 27" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>')
    elif kind == "plin_gol":
        # Full glass
        parts.append(f'<rect x="15" y="10" width="18" height="23" rx="2" fill="{CYAN}" opacity="0.6"/>')
        parts.append(f'<rect x="14" y="7" width="20" height="27" rx="2" fill="none" stroke="{INK}" stroke-width="1.6"/>')
        # Empty glass
        parts.append(f'<rect x="78" y="7" width="20" height="27" rx="2" fill="#FFFFFF" stroke="{INK}" stroke-width="1.6"/>')
    elif kind == "cald_rece":
        # Flame / warm
        parts.append(f'<path d="M 24 6 C 32 14 34 26 24 33 C 14 26 16 14 24 6 Z" fill="#FFD966" stroke="{HONEY}" stroke-width="1.7"/>')
        parts.append(f'<path d="M 24 15 C 28 20 28 27 24 31 C 20 27 20 20 24 15 Z" fill="{ROSE}"/>')
        # Snowflake / cold
        for a in (0, 60, 120):
            parts.append(f'<line x1="88" y1="8" x2="88" y2="32" stroke="{CYAN}" stroke-width="2" stroke-linecap="round" transform="rotate({a} 88 20)"/>')
        parts.append(f'<circle cx="88" cy="20" r="3" fill="#FFFFFF" stroke="{CYAN_DARK}" stroke-width="1.2"/>')
    else:  # repede_incet (rabbit vs snail/turtle!)
        # Fast arrow / rocket
        parts.append(f'<path d="M 10 20 H 34 M 26 13 L 35 20 L 26 27" fill="none" stroke="{ROSE}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
        parts.append(f'<line x1="8" y1="14" x2="18" y2="14" stroke="{HONEY}" stroke-width="1.6" stroke-linecap="round"/>')
        parts.append(f'<line x1="8" y1="26" x2="18" y2="26" stroke="{HONEY}" stroke-width="1.6" stroke-linecap="round"/>')
        # Snail shell (slow!)
        parts.append(f'<ellipse cx="88" cy="27" rx="14" ry="5" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="1.4"/>')
        parts.append(f'<circle cx="85" cy="19" r="8" fill="{HONEY_PALE}" stroke="{HONEY}" stroke-width="1.6"/>')
        parts.append(f'<circle cx="85" cy="19" r="3.5" fill="none" stroke="{HONEY}" stroke-width="1.2"/>')
    parts.append('</svg>')
    return "".join(parts)
