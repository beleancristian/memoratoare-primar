"""Valul 4 vizual - Clasa I (7 dec 2026).
Desene pentru paginile care erau doar text. Se aplică peste build_clasa1_ro.py prin add_val4(),
fără să schimbe textul paginilor (desenul se adaugă sub exemplele existente).
"""
from kids_art_svg import (icon_svg, hand_svg, clap_svg, opposite_pair_svg, CYAN, CYAN_PALE, CYAN_DARK, ROSE, ROSE_PALE,
                          LAV, LAV_PALE, HONEY, HONEY_PALE, MINT, MINT_PALE, INK, MUTED)
from kids_art_val4 import _kid, _bubble, ear_svg, check_svg, icons_over_cards

FI = 'font-family="Inter,sans-serif"'
FS = 'font-family="Fraunces,serif"'
ROSE_D = "#A8325B"
HONEY_D = "#B56B14"


def _card(tag: str, inner: str, pad: str = "1.8mm 2.2mm") -> str:
    return f'<div class="box-card" style="margin-top:2.4mm; padding:{pad};"><div class="tag">{tag}</div>{inner}</div>'


def _svg(vb: str, maxh: str, body: str) -> str:
    return f'<svg viewBox="{vb}" width="100%" style="display:block; max-height:{maxh};">{body}</svg>'


# ======================================================== iconițe noi (cuvinte din pagini)
def ic(name: str, size: int = 28) -> str:
    s = f'<svg viewBox="0 0 48 48" width="{size}" height="{size}" style="display:block; margin:0 auto;">'
    d = {
        "clock": f'<circle cx="24" cy="25" r="16" fill="#FFFFFF" stroke="{CYAN_DARK}" stroke-width="2.4"/>'
                 f'<circle cx="13" cy="9" r="4" fill="{CYAN}"/><circle cx="35" cy="9" r="4" fill="{CYAN}"/>'
                 f'<line x1="24" y1="25" x2="24" y2="15" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>'
                 f'<line x1="24" y1="25" x2="31" y2="29" stroke="{ROSE}" stroke-width="2.2" stroke-linecap="round"/>'
                 f'<circle cx="24" cy="25" r="1.8" fill="{INK}"/>',
        "cherry": f'<path d="M 17 30 Q 20 14 30 7 Q 31 18 33 29" fill="none" stroke="#3B7A1A" stroke-width="2"/>'
                  f'<ellipse cx="33" cy="8" rx="6" ry="3" transform="rotate(-25 33 8)" fill="{MINT}"/>'
                  f'<circle cx="16" cy="34" r="8" fill="{ROSE}" stroke="{ROSE_D}" stroke-width="1.4"/>'
                  f'<circle cx="33" cy="34" r="8" fill="{ROSE}" stroke="{ROSE_D}" stroke-width="1.4"/>'
                  f'<circle cx="13" cy="31" r="2" fill="#FFF" opacity="0.6"/><circle cx="30" cy="31" r="2" fill="#FFF" opacity="0.6"/>',
        "bag": f'<path d="M 17 18 Q 17 8 24 8 Q 31 8 31 18" fill="none" stroke="{LAV}" stroke-width="2.6"/>'
               f'<rect x="9" y="17" width="30" height="24" rx="4" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.8"/>'
               f'<rect x="21" y="24" width="6" height="5" rx="1" fill="{LAV}"/>',
        "ball": f'<circle cx="24" cy="24" r="16" fill="#FFFFFF" stroke="{INK}" stroke-width="1.6"/>'
                f'<path d="M 8 24 Q 24 14 40 24" fill="none" stroke="{ROSE}" stroke-width="3"/>'
                f'<path d="M 9 30 Q 24 22 39 30" fill="none" stroke="{CYAN}" stroke-width="3"/>',
        "snowflake": "".join(f'<line x1="24" y1="7" x2="24" y2="41" stroke="{CYAN}" stroke-width="2.4" stroke-linecap="round" transform="rotate({a} 24 24)"/>'
                             f'<path d="M 19 12 L 24 16 L 29 12" fill="none" stroke="{CYAN}" stroke-width="2" stroke-linecap="round" transform="rotate({a} 24 24)"/>'
                             for a in (0, 60, 120)),
        "key": f'<circle cx="15" cy="24" r="9" fill="#FFD966" stroke="{HONEY_D}" stroke-width="1.8"/>'
               f'<circle cx="15" cy="24" r="3.4" fill="#FFFFFF" stroke="{HONEY_D}" stroke-width="1.2"/>'
               f'<rect x="23" y="21.5" width="20" height="5" rx="1.5" fill="#FFD966" stroke="{HONEY_D}" stroke-width="1.4"/>'
               f'<rect x="35" y="26" width="3.5" height="6" fill="#FFD966" stroke="{HONEY_D}" stroke-width="1.2"/>'
               f'<rect x="40" y="26" width="3" height="4" fill="#FFD966" stroke="{HONEY_D}" stroke-width="1.2"/>',
        "eye": f'<path d="M 5 24 Q 24 6 43 24 Q 24 42 5 24 Z" fill="#FFFFFF" stroke="{INK}" stroke-width="1.8"/>'
               f'<circle cx="24" cy="24" r="8" fill="{CYAN}"/><circle cx="24" cy="24" r="3.6" fill="{INK}"/>'
               f'<circle cx="26.5" cy="21.5" r="1.6" fill="#FFF"/>',
        "boot": f'<path d="M 14 6 L 28 6 L 28 28 L 40 32 Q 43 34 42 40 L 10 40 L 10 33 Q 14 30 14 24 Z" fill="#B07A45" stroke="#7A4F2A" stroke-width="1.6" stroke-linejoin="round"/>'
                f'<rect x="10" y="38" width="32" height="4" rx="1.5" fill="#7A4F2A"/>'
                f'<path d="M 17 12 L 25 12 M 17 17 L 25 17 M 17 22 L 25 22" stroke="#FFE7C4" stroke-width="1.4"/>',
        "snowdrop": f'<path d="M 24 44 Q 24 26 30 14" fill="none" stroke="{MINT}" stroke-width="2.2"/>'
                    f'<path d="M 22 44 Q 15 32 16 22" fill="none" stroke="{MINT}" stroke-width="3" stroke-linecap="round"/>'
                    f'<path d="M 30 14 Q 22 16 23 26 Q 27 22 30 26 Q 33 22 37 26 Q 38 16 30 14 Z" fill="#FFFFFF" stroke="{MUTED}" stroke-width="1.3" stroke-linejoin="round"/>'
                    f'<circle cx="30" cy="13" r="2.4" fill="{MINT}"/>',
        "acorn": f'<path d="M 12 21 Q 24 12 36 21 Q 36 26 24 26 Q 12 26 12 21 Z" fill="#7A4F2A"/>'
                 f'<path d="M 14 25 Q 14 42 24 44 Q 34 42 34 25 Z" fill="#D9A15F" stroke="#7A4F2A" stroke-width="1.5"/>'
                 f'<line x1="24" y1="13" x2="26" y2="7" stroke="#7A4F2A" stroke-width="2.4" stroke-linecap="round"/>',
        "backpack": f'<rect x="10" y="12" width="28" height="31" rx="7" fill="{CYAN}" stroke="{CYAN_DARK}" stroke-width="1.8"/>'
                    f'<path d="M 18 12 Q 18 5 24 5 Q 30 5 30 12" fill="none" stroke="{CYAN_DARK}" stroke-width="2.4"/>'
                    f'<rect x="15" y="27" width="18" height="11" rx="3" fill="{CYAN_PALE}" stroke="{CYAN_DARK}" stroke-width="1.4"/>',
        "rabbit": f'<ellipse cx="18" cy="12" rx="4" ry="10" fill="#FFFFFF" stroke="{MUTED}" stroke-width="1.4"/>'
                  f'<ellipse cx="30" cy="12" rx="4" ry="10" fill="#FFFFFF" stroke="{MUTED}" stroke-width="1.4"/>'
                  f'<ellipse cx="18" cy="13" rx="1.6" ry="6" fill="{ROSE_PALE}"/><ellipse cx="30" cy="13" rx="1.6" ry="6" fill="{ROSE_PALE}"/>'
                  f'<circle cx="24" cy="31" r="12" fill="#FFFFFF" stroke="{MUTED}" stroke-width="1.4"/>'
                  f'<circle cx="20" cy="29" r="1.5" fill="{INK}"/><circle cx="28" cy="29" r="1.5" fill="{INK}"/>'
                  f'<circle cx="24" cy="34" r="1.8" fill="{ROSE}"/>',
        "bread": f'<path d="M 6 26 Q 6 12 24 12 Q 42 12 42 26 Q 42 36 24 36 Q 6 36 6 26 Z" fill="#E2A65E" stroke="{HONEY_D}" stroke-width="1.6"/>'
                 f'<path d="M 16 17 L 13 23 M 24 16 L 21 23 M 32 17 L 29 23" stroke="#FFE7C4" stroke-width="2" stroke-linecap="round"/>',
        "umbrella": f'<path d="M 4 24 Q 24 0 44 24 Q 39 20 34 24 Q 29 20 24 24 Q 19 20 14 24 Q 9 20 4 24 Z" fill="{ROSE}" stroke="{ROSE_D}" stroke-width="1.4" stroke-linejoin="round"/>'
                    f'<path d="M 24 24 L 24 38 Q 24 43 19 43 Q 15 43 15 39" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>',
        "candy": f'<ellipse cx="24" cy="24" rx="10" ry="8" fill="{LAV}" stroke="#5A399E" stroke-width="1.4"/>'
                 f'<polygon points="14,24 4,16 6,24 4,32" fill="{LAV_PALE}" stroke="#5A399E" stroke-width="1.2" stroke-linejoin="round"/>'
                 f'<polygon points="34,24 44,16 42,24 44,32" fill="{LAV_PALE}" stroke="#5A399E" stroke-width="1.2" stroke-linejoin="round"/>'
                 f'<path d="M 19 18 Q 24 24 21 30 M 26 17 Q 30 24 27 31" fill="none" stroke="#FFFFFF" stroke-width="1.4"/>',
        "taxi": f'<rect x="4" y="20" width="40" height="14" rx="4" fill="#FFD966" stroke="{HONEY_D}" stroke-width="1.6"/>'
                f'<path d="M 12 20 L 16 11 L 32 11 L 36 20 Z" fill="#FFD966" stroke="{HONEY_D}" stroke-width="1.6" stroke-linejoin="round"/>'
                f'<rect x="18" y="13" width="12" height="6" rx="1" fill="{CYAN_PALE}"/>'
                f'<rect x="19" y="5" width="10" height="5" rx="1" fill="{INK}"/><text x="24" y="9.2" text-anchor="middle" {FI} font-size="3.6" font-weight="800" fill="#FFD966">TAXI</text>'
                f'<circle cx="14" cy="35" r="4.5" fill="{INK}"/><circle cx="34" cy="35" r="4.5" fill="{INK}"/>',
    }
    return s + d[name] + "</svg>"


def any_icon(name: str, size: int = 28) -> str:
    try:
        return ic(name, size)
    except KeyError:
        return icon_svg(name, size)


def icon_row_html(items: list[tuple[str, str]], tag: str, size: int = 28) -> str:
    """items: (iconiță, cuvânt cu grupul marcat în <b>)."""
    cells = "".join(
        f'<div style="text-align:center;">{(any_icon(n, size) if not n.startswith("<") else n)}'
        f'<div style="font-size:7.4pt; font-weight:600; color:var(--ink); margin-top:0.6mm;">{w}</div></div>'
        for n, w in items)
    return (f'<div class="box-card" style="margin-top:2.4mm; padding:1.8mm 2.2mm;"><div class="tag">{tag}</div>'
            f'<div style="display:grid; grid-template-columns:repeat({len(items)}, 1fr); gap:1.2mm;">{cells}</div></div>')


def _hl(word: str, part: str) -> str:
    return word.replace(part, f'<b style="color:var(--ro);">{part}</b>', 1)


# ======================================================== matematică
def sticks_svg(groups: list[tuple[int, int, str]], caption: str) -> str:
    """groups: (mănunchiuri de 10, bețișoare libere, culoare). Mănunchiurile tăiate: culoare 'x'."""
    p = []
    x = 8
    for tens, ones, col in groups:
        crossed = col == "x"
        c = MUTED if crossed else col
        for _ in range(tens):
            for k in range(10):
                p.append(f'<line x1="{x+k*1.7}" y1="10" x2="{x+k*1.7}" y2="40" stroke="{c}" stroke-width="1.2" stroke-linecap="round" opacity="{0.45 if crossed else 1}"/>')
            p.append(f'<rect x="{x-1.5}" y="22" width="{9*1.7+3}" height="5" rx="1" fill="{ROSE if not crossed else MUTED}" opacity="{0.45 if crossed else 1}"/>')
            if crossed:
                p.append(f'<line x1="{x-3}" y1="8" x2="{x+18}" y2="42" stroke="{ROSE}" stroke-width="1.8"/>')
            x += 24
        for _ in range(ones):
            p.append(f'<line x1="{x}" y1="10" x2="{x}" y2="40" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>')
            x += 6
        x += 12
    p.append(f'<text x="{x+4}" y="30" {FS} font-size="12" font-weight="700" fill="{INK}">{caption}</text>')
    w = x + 8 + len(caption) * 7
    return _svg(f"0 0 {max(w, 200)} 48", "15mm", "".join(p))


def hops_svg(vals: list[int], labels: list[str], color: str) -> str:
    lo, hi = min(vals), max(vals)
    span = max(hi - lo, 1)
    X = lambda v: 24 + (v - lo) / span * 282
    p = [f'<line x1="10" y1="38" x2="320" y2="38" stroke="{INK}" stroke-width="1.4"/>']
    for a, b, lab in zip(vals, vals[1:], labels):
        xa, xb = X(a), X(b)
        mid = (xa + xb) / 2
        p.append(f'<path d="M {xa} 35 Q {mid} {8} {xb} 35" fill="none" stroke="{color}" stroke-width="1.6"/>')
        p.append(f'<polygon points="{xb},36 {xb-4 if xb > xa else xb+4},29 {xb+3 if xb > xa else xb-3},31" fill="{color}"/>')
        p.append(f'<text x="{mid}" y="15" text-anchor="middle" {FI} font-size="8.5" font-weight="800" fill="{color}">{lab}</text>')
    for v in vals:
        p.append(f'<circle cx="{X(v)}" cy="38" r="3.4" fill="{color}"/>')
        p.append(f'<text x="{X(v)}" y="52" text-anchor="middle" {FI} font-size="9.5" font-weight="800" fill="{INK}">{v}</text>')
    return _svg("0 0 330 56", "17mm", "".join(p))


def number_family_svg(a: int, b: int, whole: int) -> str:
    p = [f'<polygon points="70,6 120,46 20,46" fill="{CYAN_PALE}" stroke="{CYAN_DARK}" stroke-width="1.6" stroke-linejoin="round"/>',
         f'<line x1="40" y1="30" x2="100" y2="30" stroke="{CYAN_DARK}" stroke-width="1" stroke-dasharray="2.5 2"/>',
         f'<text x="70" y="25" text-anchor="middle" {FS} font-size="13" font-weight="700" fill="{ROSE}">{whole}</text>',
         f'<text x="48" y="42" text-anchor="middle" {FS} font-size="12" font-weight="700" fill="{INK}">{a}</text>',
         f'<text x="92" y="42" text-anchor="middle" {FS} font-size="12" font-weight="700" fill="{INK}">{b}</text>',
         f'<text x="70" y="58" text-anchor="middle" {FI} font-size="7" font-weight="700" fill="{MUTED}">sus: întregul · jos: părțile</text>']
    p.append(f'<text x="140" y="24" {FI} font-size="7.6" font-weight="700" fill="{INK}">Aduni cele două părți → afli întregul.</text>')
    p.append(f'<text x="140" y="38" {FI} font-size="7.6" font-weight="700" fill="{INK}">Din întreg scazi o parte → afli cealaltă parte.</text>')
    return _svg("0 0 330 62", "19mm", "".join(p))


def chain_svg(start: int, steps: list[tuple[str, int]]) -> str:
    p = []
    x = 10
    vals = [(str(start), None)] + [(str(v), op) for op, v in steps]
    for i, (v, op) in enumerate(vals):
        if op:
            col = CYAN_DARK if op.startswith("+") else ROSE_D
            p.append(f'<line x1="{x-44}" y1="24" x2="{x-6}" y2="24" stroke="{col}" stroke-width="1.6"/>')
            p.append(f'<polygon points="{x-4},24 {x-10},20 {x-10},28" fill="{col}"/>')
            p.append(f'<text x="{x-25}" y="17" text-anchor="middle" {FI} font-size="9" font-weight="800" fill="{col}">{op}</text>')
            p.append(f'<text x="{x-25}" y="38" text-anchor="middle" {FI} font-size="6.6" font-weight="700" fill="{MUTED}">pasul {i}</text>')
        last = i == len(vals) - 1
        p.append(f'<rect x="{x}" y="12" width="40" height="24" rx="6" fill="{MINT_PALE if last else "#FFFFFF"}" stroke="{MINT if last else INK}" stroke-width="1.3"/>')
        p.append(f'<text x="{x+20}" y="29" text-anchor="middle" {FS} font-size="12" font-weight="700" fill="{MINT if last else INK}">{v}</text>')
        x += 92
    p.append(f'<text x="{x-40}" y="29" {FI} font-size="7" font-weight="800" fill="{MUTED}">→ de la stânga</text>')
    p.append(f'<text x="{x-40}" y="38" {FI} font-size="7" font-weight="800" fill="{MUTED}">la dreapta</text>')
    return _svg("0 0 340 44", "14mm", "".join(p))


def two_bars_svg() -> str:
    u = 13.5
    p = [f'<text x="4" y="17" {FI} font-size="8" font-weight="800" fill="{CYAN_DARK}">Ana</text>',
         f'<rect x="38" y="8" width="{14*u}" height="13" rx="3" fill="{CYAN_PALE}" stroke="{CYAN_DARK}" stroke-width="1.2"/>',
         f'<text x="{38+7*u}" y="18" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{CYAN_DARK}">14</text>',
         f'<text x="4" y="40" {FI} font-size="8" font-weight="800" fill="{ROSE_D}">Radu</text>',
         f'<rect x="38" y="31" width="{9*u}" height="13" rx="3" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.2"/>',
         f'<text x="{38+4.5*u}" y="41" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{ROSE_D}">14 - 5 = 9</text>',
         f'<rect x="{38+9*u}" y="31" width="{5*u}" height="13" rx="3" fill="none" stroke="{MUTED}" stroke-width="1" stroke-dasharray="2.5 2"/>',
         f'<text x="{38+11.5*u}" y="41" text-anchor="middle" {FI} font-size="7.4" font-weight="800" fill="{MUTED}">cu 5 mai puține</text>',
         f'<path d="M {44+14*u} 8 Q {54+14*u} 8 {54+14*u} 26 Q {54+14*u} 44 {44+14*u} 44" fill="none" stroke="{MINT}" stroke-width="1.4"/>',
         f'<text x="{60+14*u}" y="24" {FI} font-size="7.4" font-weight="800" fill="{MINT}">împreună:</text>',
         f'<text x="{60+14*u}" y="36" {FS} font-size="11" font-weight="700" fill="{MINT}">14 + 9 = 23</text>']
    return _svg("0 0 330 50", "16mm", "".join(p))


# ======================================================== română
def letter_tiles_svg(words: list[str], vowels: str = "aăâeiîou") -> str:
    p = []
    x = 8
    for w in words:
        for ch in w:
            v = ch in vowels
            p.append(f'<rect x="{x}" y="8" width="22" height="26" rx="5" fill="{ROSE_PALE if v else CYAN_PALE}" stroke="{ROSE if v else CYAN_DARK}" stroke-width="1.2"/>')
            p.append(f'<text x="{x+11}" y="26" text-anchor="middle" {FS} font-size="14" font-weight="700" fill="{ROSE_D if v else CYAN_DARK}">{ch}</text>')
            x += 25
        x += 18
    p.append(f'<rect x="{x}" y="12" width="9" height="9" rx="2" fill="{ROSE_PALE}" stroke="{ROSE}"/><text x="{x+13}" y="20" {FI} font-size="7.4" font-weight="800" fill="{ROSE_D}">vocală</text>')
    p.append(f'<rect x="{x}" y="25" width="9" height="9" rx="2" fill="{CYAN_PALE}" stroke="{CYAN_DARK}"/><text x="{x+13}" y="33" {FI} font-size="7.4" font-weight="800" fill="{CYAN_DARK}">consoană</text>')
    return _svg("0 0 340 42", "13mm", "".join(p))


def syllable_claps_html(items: list[tuple[str, list[str]]]) -> str:
    cells = ""
    for icon, sylls in items:
        claps = "".join(f'<span style="display:inline-block; text-align:center; margin:0 0.6mm;">{clap_svg(20)}'
                        f'<div style="font-family:Fraunces,serif; font-size:9.5pt; font-weight:700; color:var(--ro-dark);">{s}</div></span>' for s in sylls)
        cells += (f'<div style="display:flex; align-items:center; justify-content:center; gap:1.4mm;">{any_icon(icon, 26)}'
                  f'<div>{claps}</div></div>')
    return (f'<div class="box-card" style="margin-top:2.4mm; padding:1.8mm 2.2mm;"><div class="tag">O bătaie din palme = o silabă</div>'
            f'<div style="display:grid; grid-template-columns:repeat({len(items)}, 1fr); gap:1.2mm;">{cells}</div></div>')


def word_train_svg(words: list[str]) -> str:
    cols = [(ROSE_PALE, ROSE), (CYAN_PALE, CYAN_DARK), (LAV_PALE, LAV), (HONEY_PALE, HONEY_D)]
    p = [f'<rect x="6" y="18" width="40" height="28" rx="5" fill="{HONEY_PALE}" stroke="{HONEY_D}" stroke-width="1.4"/>',
         f'<rect x="12" y="7" width="12" height="13" rx="2" fill="{HONEY_D}"/>',
         f'<circle cx="16" cy="50" r="4.3" fill="{INK}"/><circle cx="36" cy="50" r="4.3" fill="{INK}"/>']
    x = 58
    for i, w in enumerate(words):
        bg, col = cols[i % 4]
        width = max(60, len(w) * 8 + 14)
        p.append(f'<line x1="{x-12}" y1="32" x2="{x}" y2="32" stroke="{INK}" stroke-width="2"/>')
        p.append(f'<rect x="{x}" y="14" width="{width}" height="32" rx="6" fill="{bg}" stroke="{col}" stroke-width="1.4"/>')
        txt = w if i else f'<tspan fill="{ROSE}">{w[0]}</tspan>{w[1:]}'
        p.append(f'<text x="{x+width/2}" y="35" text-anchor="middle" {FS} font-size="12" font-weight="700" fill="{INK}">{txt}</text>')
        p.append(f'<circle cx="{x+14}" cy="50" r="4.3" fill="{INK}"/><circle cx="{x+width-14}" cy="50" r="4.3" fill="{INK}"/>')
        x += width + 12
    p.append(f'<text x="{x-8}" y="35" {FI} font-size="7" font-weight="800" fill="{MUTED}"></text>')
    return _svg(f"0 0 {x} 60", "19mm", "".join(p))


def dialog_kids_svg() -> str:
    p = [_bubble(20, 2, 84, 20, "- Mergem în parc?", CYAN, CYAN_PALE, tail_left=True, size=8.2),
         _kid(40, 40, CYAN, hair="#3A2A1E", r=11, mouth_open=True),
         _bubble(196, 2, 84, 20, "- Da, vin imediat!", ROSE, ROSE_PALE, tail_left=False, size=8.2),
         _kid(262, 40, ROSE, hair="#7A4F2A", r=11, mouth_open=True),
         f'<text x="150" y="40" text-anchor="middle" {FI} font-size="7.2" font-weight="800" fill="{MUTED}">fiecare vorbitor</text>',
         f'<text x="150" y="50" text-anchor="middle" {FI} font-size="7.2" font-weight="800" fill="{MUTED}">pe rând nou, cu linie de dialog</text>',
         f'<text x="40" y="74" text-anchor="middle" {FI} font-size="7" font-weight="800" fill="{CYAN_DARK}">Mara</text>',
         f'<text x="262" y="74" text-anchor="middle" {FI} font-size="7" font-weight="800" fill="{ROSE_D}">Vlad</text>']
    return _svg("0 0 310 78", "24mm", "".join(p))


def text_page_svg() -> str:
    p = [f'<rect x="80" y="2" width="160" height="74" rx="4" fill="#FFFFFF" stroke="{INK}" stroke-width="1"/>',
         f'<text x="160" y="15" text-anchor="middle" {FS} font-size="9.5" font-weight="700" fill="{INK}">Ursul și mierea</text>',
         f'<text x="160" y="24" text-anchor="middle" {FI} font-size="6" font-weight="600" fill="{MUTED}">autor: ..................</text>']
    # alineat 1 (prima linie retrasa) si alineat 2
    for x0, x1, y in [(102, 230, 34), (90, 230, 41), (90, 180, 48), (102, 200, 58), (90, 200, 65)]:
        p.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#C9C4D6" stroke-width="2" stroke-linecap="round"/>')
    p.append(f'<g transform="translate(206,50) scale(0.52)">{icon_svg("bear", 48).replace("display:block; margin:0 auto;", "")}</g>')
    lab = [(12, "TITLU", ROSE_D, 116), (24, "AUTOR", LAV, 128), (34, "ALINEAT", CYAN_DARK, 100), (58, "ALINEAT NOU", CYAN_DARK, 100)]
    for y, txt, c, tx in lab:
        p.append(f'<text x="2" y="{y+2.5}" {FI} font-size="6.8" font-weight="800" fill="{c}">{txt}</text>')
        p.append(f'<line x1="{8 + len(txt)*4.6}" y1="{y}" x2="{tx}" y2="{y}" stroke="{c}" stroke-width="0.8"/>')
        p.append(f'<circle cx="{tx}" cy="{y}" r="1.4" fill="{c}"/>')
    p.append(f'<text x="252" y="64" {FI} font-size="6.8" font-weight="800" fill="{HONEY_D}">PERSONAJ</text>')
    p.append(f'<line x1="250" y1="62" x2="232" y2="62" stroke="{HONEY_D}" stroke-width="0.8"/>')
    return _svg("0 0 300 80", "25mm", "".join(p))


# ======================================================== minte rapidă
def near_double_svg() -> str:
    p = []
    for i in range(6):
        p.append(f'<circle cx="{20+i*16}" cy="14" r="6" fill="{CYAN}"/>')
    for i in range(6):
        p.append(f'<circle cx="{20+i*16}" cy="34" r="6" fill="{CYAN}"/>')
    p.append(f'<circle cx="{20+6*16}" cy="34" r="6" fill="{ROSE}"/>')
    p.append(f'<text x="140" y="18" {FI} font-size="8" font-weight="800" fill="{CYAN_DARK}">6</text>')
    p.append(f'<text x="140" y="38" {FI} font-size="8" font-weight="800" fill="{CYAN_DARK}">7 = 6 + <tspan fill="{ROSE}">1</tspan></text>')
    p.append(f'<rect x="196" y="10" width="128" height="28" rx="6" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="1.2"/>')
    p.append(f'<text x="260" y="28" text-anchor="middle" {FS} font-size="11" font-weight="700" fill="{MINT}">6 + 6 + 1 = 13</text>')
    return _svg("0 0 330 46", "14mm", "".join(p))


def finger_under_line_svg() -> str:
    p = []
    rows = [12, 26, 40]
    for i, y in enumerate(rows):
        x = 10
        for w in [34, 22, 46, 28, 38, 18, 30]:
            col = INK if i == 1 else "#C9C4D6"
            p.append(f'<rect x="{x}" y="{y-5}" width="{w}" height="6" rx="3" fill="{col}" opacity="{0.85 if i == 1 else 1}"/>')
            x += w + 8
    p.append(f'<rect x="6" y="{rows[1]+4}" width="270" height="4" rx="2" fill="{HONEY}"/>')
    p.append(f'<line x1="150" y1="{rows[1]+18}" x2="230" y2="{rows[1]+18}" stroke="{HONEY_D}" stroke-width="1.4"/>')
    p.append(f'<polygon points="236,{rows[1]+18} 229,{rows[1]+14} 229,{rows[1]+22}" fill="{HONEY_D}"/>')
    p.append(f'<text x="290" y="{rows[1]+2}" {FI} font-size="7" font-weight="800" fill="{HONEY_D}">degetul sau</text>')
    p.append(f'<text x="290" y="{rows[1]+11}" {FI} font-size="7" font-weight="800" fill="{HONEY_D}">rigla, sub rând</text>')
    return _svg("0 0 350 60", "18mm", "".join(p))


def tile_icon(text: str, col: str, pale: str, size: int = 34) -> str:
    return (f'<svg viewBox="0 0 60 36" width="{int(size*1.6)}" height="{size}" style="display:block; margin:0 auto;">'
            f'<rect x="2" y="2" width="56" height="32" rx="7" fill="{pale}" stroke="{col}" stroke-width="1.6"/>'
            f'<text x="30" y="24.5" text-anchor="middle" {FS} font-size="15" font-weight="700" fill="{col}">{text}</text></svg>')


# ======================================================== aplicare
def _by_title(pages: list, needle: str) -> dict:
    hits = [p for p in pages if needle in p["title"]]
    if len(hits) != 1:
        raise KeyError(f"Titlu negăsit sau dublu: {needle}")
    return hits[0]


def add_val4(mate_pages: list, ro_pages: list, minte_pages: list) -> None:
    allp = mate_pages + ro_pages + minte_pages

    def add(title: str, html: str):
        _by_title(allp, title)["body_html"] += html

    # --- matematică
    add("Numerele 0-31: formare și vecini", _card("16 cu bețișoare: un mănunchi de 10 și 6 bețișoare", sticks_svg([(1, 6, CYAN_DARK)], "= 16")))
    add("Scăderea 0-10 și legătura cu adunarea", _card("Familia de numere (3, 6, 9)", number_family_svg(3, 6, 9)))
    add("Adunarea zecilor întregi și ZU + U", _card("20 + 30: adunăm mănunchiuri de câte 10", sticks_svg([(2, 0, CYAN_DARK), (3, 0, ROSE)], "= 50")))
    add("Adunarea ZU + U cu trecere peste ordin", _card("27 + 6 pe axă: întâi până la 30, apoi restul", hops_svg([27, 30, 33], ["+3", "+3"], CYAN)))
    add("Scăderea zecilor întregi și ZU - U", _card("70 - 20: din 7 mănunchiuri luăm 2", sticks_svg([(2, 0, "x"), (5, 0, CYAN_DARK)], "= 50")))
    add("Scăderea ZU - U cu împrumut", _card("42 - 7 pe axă: întâi coborâm la 40, apoi restul", hops_svg([42, 40, 35], ["-2", "-5"], ROSE)))
    add("Ordinea operațiilor (adunări și scăderi în lanț)", _card("15 - 6 + 4: pas cu pas, de la stânga la dreapta", chain_svg(15, [("- 6", 9), ("+ 4", 13)])))
    add("Probleme cu două operații", _card("Desenează problema: două segmente", two_bars_svg()))

    # --- română
    add("Alfabetul (litere mari și mici)", icon_row_html(
        [("bee", "<b>A</b>lbină"), ("banana", "<b>B</b>anană"), ("house", "<b>C</b>asă"), ("flower", "<b>F</b>loare"),
         ("moon", "<b>L</b>ună"), ("cat", "<b>P</b>isică"), ("sun", "<b>S</b>oare"), ("bear", "<b>U</b>rs")], "Fiecare literă are un prieten", 24))
    add("Vocale și consoane", _card("Vocalele (roz) și consoanele (albastru) în cuvinte", letter_tiles_svg(["măr", "casă"])))
    add("Grupurile de litere: ce și ci", icon_row_html([("clock", _hl("ceas", "ce")), ("cherry", _hl("cireșe", "ci")), ("<span>" + hand_svg(5, 28) + "</span>", _hl("cinci", "ci"))], "Grupul de litere, în desen"))
    add("Grupurile de litere: ge și gi", icon_row_html([("bag", _hl("geantă", "ge")), ("ball", _hl("minge", "ge")), ("snowflake", _hl("fulgi", "gi"))], "Grupul de litere, în desen"))
    add("Grupurile de litere: che și chi", icon_row_html([("key", _hl("cheie", "che")), ("glasses", _hl("ochelari", "che")), ("eye", _hl("ochi", "chi"))], "Grupul de litere, în desen"))
    add("Grupurile de litere: ghe și ghi", icon_row_html([("boot", _hl("ghete", "ghe")), ("snowdrop", _hl("ghiocel", "ghi")), ("backpack", _hl("ghiozdan", "ghi")), ("acorn", _hl("ghindă", "ghi"))], "Grupul de litere, în desen"))
    add("Grupuri de sunete: oa, ea, ia, ie, ua, uă", icon_row_html([("sun", _hl("soare", "oa")), ("flower", _hl("floare", "oa")), ("star", _hl("stea", "ea")), ("rabbit", _hl("iepure", "ie"))], "Grupul de sunete, în desen"))
    add("Despărțirea cuvintelor în silabe", syllable_claps_html([("house", ["ca", "să"]), ("tree", ["pom"]), ("book", ["car", "te"])]))
    add("Scrierea cu î și â", icon_row_html([("bread", _hl("pâine", "â")), ("dog", _hl("câine", "â")), ("<span>" + hand_svg(5, 28) + "</span>", _hl("mână", "â"))], "Â în interiorul cuvântului"))
    add("Scrierea cu m înainte de p și b", icon_row_html([("umbrella", _hl("umbrelă", "mb")), ("candy", _hl("bomboană", "mb")), ("clock", _hl("timp", "mp"))], "M înainte de p și b"))
    add("Litera x (se aude cs sau gz)", icon_row_html([("taxi", _hl("taxi", "x")), ("bus", _hl("excursie", "x"))], "Se aude „cs”"))
    add("Cuvântul, propoziția și litera mare", _card("Trenulețul propoziției: primul vagon începe cu literă mare", word_train_svg(["Afară", "strălucește", "soarele."])))
    add("Linia de dialog (-) și virgula (,)", _card("Cum arată dialogul", dialog_kids_svg()))
    from clasa2_val4 import put_in_card, opposites_row
    p = _by_title(allp, "Același sens și sens opus")
    p["body_html"] = put_in_card(p["body_html"], ">Sens opus<", opposites_row([("mare_mic", "mare ≠ mic"), ("zi_noapte", "zi ≠ noapte"), ("cald_rece", "cald ≠ rece")]))
    add("Textul: titlu, autor, alineat, personaje", _card("Pagina unui text, cu părțile ei", text_page_svg()))

    # --- minte rapidă
    add("Trucul „Aproape dublu”", _card("6 + 7 cu buline: dublul lui 6, plus 1", near_double_svg()))
    add("Cum citești cursiv", _card("Degetul merge pe sub rândul pe care îl citești", finger_under_line_svg()))
    p = _by_title(allp, "Cum scrii o dictare fără litere mâncate")
    p["body_html"] = icons_over_cards(p["body_html"], [tile_icon("A", ROSE, ROSE_PALE), tile_icon("ă ș ț", LAV, LAV_PALE), tile_icon(". ? !", CYAN_DARK, CYAN_PALE)])
    p = _by_title(allp, "3 jocuri de 60 de secunde pentru concentrare")
    p["body_html"] = icons_over_cards(p["body_html"], [
        f'<div style="display:flex; justify-content:center; gap:1mm;">{icon_svg("flower", 30)}{icon_svg("candle", 30)}</div>',
        tile_icon("20 → 0", HONEY_D, HONEY_PALE), ic("ball", 34)])


# ======================================================== a doua trecere (Cristian, 7 dec: „de ce aici nu e reprezentare grafică?”)
def shapes_four_html() -> str:
    from visuals_svg import friendly_2d_svg
    items = [("patrat", "Pătrat", "4 laturi egale, 4 vârfuri"), ("dreptunghi", "Dreptunghi", "4 laturi (2 câte 2 egale)"),
             ("triunghi", "Triunghi", "3 laturi, 3 vârfuri"), ("cerc", "Cerc", "linie curbă închisă")]
    cells = "".join(f'<div style="text-align:center;">{friendly_2d_svg(k, 40)}<div style="font-size:7.6pt; font-weight:800;">{t}</div>'
                    f'<div style="font-size:6.8pt; color:var(--ink-soft); line-height:1.25;">{d}</div></div>' for k, t, d in items)
    return f'<div style="display:grid; grid-template-columns:repeat(4, 1fr); gap:1mm;">{cells}</div>'


def in_on_out_svg() -> str:
    p = [f'<rect x="90" y="8" width="120" height="58" rx="2" fill="{CYAN_PALE}" stroke="{CYAN_DARK}" stroke-width="2.4"/>',
         f'<circle cx="130" cy="38" r="5.5" fill="{MINT}"/>',
         f'<text x="130" y="54" text-anchor="middle" {FI} font-size="7.6" font-weight="800" fill="{MINT}">în interior</text>',
         f'<circle cx="210" cy="30" r="5.5" fill="{HONEY}" stroke="#FFFFFF" stroke-width="1.2"/>',
         f'<line x1="216" y1="30" x2="236" y2="30" stroke="{HONEY_D}" stroke-width="0.9"/>',
         f'<text x="240" y="33" {FI} font-size="7.6" font-weight="800" fill="{HONEY_D}">pe contur (pe linie)</text>',
         f'<circle cx="50" cy="38" r="5.5" fill="{ROSE}"/>',
         f'<text x="50" y="54" text-anchor="middle" {FI} font-size="7.6" font-weight="800" fill="{ROSE_D}">în exterior</text>']
    return _svg("0 0 330 72", "21mm", "".join(p))


def keywords_basket_svg() -> str:
    p = [f'<path d="M 130 22 L 200 22 L 192 52 Q 165 58 138 52 Z" fill="{HONEY_PALE}" stroke="{HONEY_D}" stroke-width="1.4"/>',
         f'<path d="M 138 22 Q 165 0 192 22" fill="none" stroke="{HONEY_D}" stroke-width="1.6"/>']
    for x in (148, 162, 176):
        p.append(f'<circle cx="{x}" cy="36" r="5" fill="{ROSE}" stroke="{ROSE_D}" stroke-width="0.8"/>')
    p.append(f'<line x1="70" y1="36" x2="124" y2="36" stroke="{MINT}" stroke-width="2"/><polygon points="128,36 120,31 120,41" fill="{MINT}"/>')
    p.append(f'<text x="8" y="22" {FI} font-size="9" font-weight="800" fill="{MINT}">+ ADUNI</text>')
    p.append(f'<text x="8" y="36" {FI} font-size="7.4" font-weight="700" fill="{INK}">intră în coș</text>')
    p.append(f'<line x1="206" y1="36" x2="256" y2="36" stroke="{ROSE}" stroke-width="2"/><polygon points="260,36 252,31 252,41" fill="{ROSE}"/>')
    p.append(f'<text x="266" y="22" {FI} font-size="9" font-weight="800" fill="{ROSE_D}">- SCAZI</text>')
    p.append(f'<text x="266" y="36" {FI} font-size="7.4" font-weight="700" fill="{INK}">iese din coș</text>')
    return _svg("0 0 340 62", "19mm", "".join(p))


def add_pass2(allp: list) -> None:
    def pg(t):
        return _by_title(allp, t)
    # pagina se reface: figurile desenate cu descrierea sub ele + un singur desen pentru interior / contur / exterior
    p = pg("Figuri plane (2D) și interior / exterior")
    p["body_html"] = (_card("Cele 4 figuri plane", shapes_four_html(), pad="1.8mm 2.2mm").replace("margin-top:2.4mm; ", "")
                      + _card("În interior, pe contur sau în exterior", in_on_out_svg()))
    pg("Cuvinte-cheie în probleme")["body_html"] += _card("Ce intră în coș se adună, ce iese se scade", keywords_basket_svg())


# ======================================================== bilet, felicitare, invitație (Cristian, 8 dec: „sunt la fel, au aceleași componente”)
def _badge(x, y, n, col):
    return (f'<circle cx="{x}" cy="{y}" r="5.4" fill="{col}"/>'
            f'<text x="{x}" y="{y+2.6}" text-anchor="middle" {FI} font-size="7" font-weight="800" fill="#FFFFFF">{n}</text>')


def note_and_card_svg() -> str:
    """Biletul (mesaj scurt acasă) lângă felicitare (o urare) - aceleași 4 părți, conținut diferit."""
    p = []
    # biletul: foaie mica lipita cu banda
    p.append(f'<rect x="16" y="10" width="138" height="78" rx="3" fill="#FFFDF2" stroke="{HONEY_D}" stroke-width="1.2"/>')
    p.append(f'<rect x="70" y="4" width="30" height="10" rx="2" fill="{HONEY}" opacity="0.55"/>')
    p.append(f'<text x="146" y="24" text-anchor="end" {FI} font-size="7" font-weight="700" fill="{MUTED}">luni, 14 mai</text>')
    p.append(f'<text x="26" y="38" {FS} font-size="9" font-weight="700" fill="{ROSE}">Mamă,</text>')
    p.append(f'<text x="26" y="52" {FI} font-size="7.6" fill="{INK}">Am plecat în parc cu Ana.</text>')
    p.append(f'<text x="26" y="63" {FI} font-size="7.6" fill="{INK}">Vin acasă la ora 6.</text>')
    p.append(f'<text x="146" y="80" text-anchor="end" {FS} font-size="8.6" font-weight="700" fill="{CYAN_DARK}">Vlad</text>')
    p.append(f'<text x="85" y="100" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{HONEY_D}">BILETUL: anunță ceva</text>')
    # felicitarea: carte cu flori
    p.append(f'<rect x="184" y="10" width="138" height="78" rx="6" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.3"/>')
    for x, y in ((194, 20), (194, 78)):
        p.append(f'<circle cx="{x}" cy="{y}" r="3.2" fill="{ROSE}" opacity="0.55"/>')
    p.append(f'<text x="314" y="24" text-anchor="end" {FI} font-size="7" font-weight="700" fill="{MUTED}">3 iunie</text>')
    p.append(f'<text x="194" y="38" {FS} font-size="9" font-weight="700" fill="{ROSE}">Dragă bunico,</text>')
    p.append(f'<text x="253" y="56" text-anchor="middle" {FS} font-size="12" font-weight="700" fill="{ROSE_D}">La mulți ani!</text>')
    p.append(f'<text x="253" y="67" text-anchor="middle" {FI} font-size="7" fill="{INK}">Te iubesc mult!</text>')
    p.append(f'<text x="314" y="80" text-anchor="end" {FS} font-size="8.6" font-weight="700" fill="{CYAN_DARK}">Nepoata ta, Mara</text>')
    p.append(f'<text x="253" y="100" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{ROSE_D}">FELICITAREA: transmite o urare</text>')
    # cele 4 parti, numerotate pe ambele
    for x0 in (16, 184):   # bulinele stau în afara cartonașului, nu peste text
        p.append(_badge(x0 + 146, 22, 1, LAV))
        p.append(_badge(x0 - 8, 36, 2, LAV))
        p.append(_badge(x0 - 8, 56, 3, LAV))
        p.append(_badge(x0 + 146, 78, 4, LAV))
    p.append(f'<text x="342" y="30" {FI} font-size="7.6" font-weight="800" fill="{INK}">1. data</text>')
    p.append(f'<text x="342" y="46" {FI} font-size="7.6" font-weight="800" fill="{INK}">2. cui îi scrii</text>')
    p.append(f'<text x="342" y="62" {FI} font-size="7.6" font-weight="800" fill="{INK}">3. mesajul</text>')
    p.append(f'<text x="342" y="78" {FI} font-size="7.6" font-weight="800" fill="{INK}">4. semnătura</text>')
    return _svg("0 0 412 106", "31mm", "".join(p))


def invitation_svg() -> str:
    """Invitația: Cine invită, Ce, Când, Unde - fiecare marcat cu culoarea lui."""
    p = [f'<rect x="10" y="4" width="200" height="96" rx="8" fill="#FFFFFF" stroke="{LAV}" stroke-width="1.6"/>']
    for x, c in ((24, ROSE), (40, CYAN), (196, HONEY), (180, MINT)):
        p.append(f'<ellipse cx="{x}" cy="18" rx="6" ry="7.5" fill="{c}" opacity="0.8"/>')
        p.append(f'<path d="M {x} 25.5 Q {x-2} 31 {x+1} 35" fill="none" stroke="{MUTED}" stroke-width="0.7"/>')
    p.append(f'<text x="110" y="24" text-anchor="middle" {FS} font-size="12" font-weight="700" fill="{LAV}">Te invit!</text>')
    rows = [(42, "CE?", "ziua mea de naștere", ROSE, ROSE_PALE), (58, "CÂND?", "sâmbătă, 20 mai, ora 15", CYAN_DARK, CYAN_PALE),
            (74, "UNDE?", "la mine acasă, str. Florilor nr. 3", HONEY_D, HONEY_PALE)]
    for y, q, t, c, f in rows:
        p.append(f'<rect x="20" y="{y-9}" width="180" height="13" rx="4" fill="{f}"/>')
        p.append(f'<text x="26" y="{y}" {FI} font-size="7.2" font-weight="800" fill="{c}">{q}</text>')
        p.append(f'<text x="64" y="{y}" {FI} font-size="7.6" font-weight="600" fill="{INK}">{t}</text>')
    p.append(f'<rect x="120" y="81" width="80" height="13" rx="4" fill="{MINT_PALE}"/>')
    p.append(f'<text x="196" y="91" text-anchor="end" {FS} font-size="9" font-weight="700" fill="{MINT}">Mara</text>')
    p.append(f'<text x="126" y="91" {FI} font-size="7.2" font-weight="800" fill="{MINT}">CINE?</text>')
    expl = [(40, "CE? evenimentul", ROSE_D), (56, "CÂND? ziua, data și ora", CYAN_DARK), (72, "UNDE? locul exact", HONEY_D), (90, "CINE? cel care invită", MINT)]
    for y, t, c in expl:
        p.append(f'<text x="226" y="{y}" {FI} font-size="8.2" font-weight="800" fill="{c}">{t}</text>')
    p.append(f'<text x="226" y="20" {FI} font-size="7.4" font-weight="700" fill="{MUTED}">4 întrebări, 4 răspunsuri:</text>')
    return _svg("0 0 360 104", "31mm", "".join(p))


def add_pass3(allp: list) -> None:
    p = _by_title(allp, "Biletul și felicitarea scurtă")
    p["body_html"] = _card("Biletul și felicitarea: aceleași 4 părți, mesaj diferit", note_and_card_svg(), pad="1.8mm 2mm").replace("margin-top:2.4mm; ", "")
    p = _by_title(allp, "Invitația (cum inviți pe cineva la un eveniment)")
    p["body_html"] = _card("Invitația răspunde la 4 întrebări", invitation_svg(), pad="1.8mm 2mm").replace("margin-top:2.4mm; ", "")
