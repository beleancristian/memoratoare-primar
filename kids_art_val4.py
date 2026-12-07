"""Valul 4 vizual - Clasa Pregătitoare (7 dec 2026).
Desene noi pentru paginile care erau doar text: p. 18, 19, 30, 33, 36, 39, 40, 41, 46, 48.
Se aplică peste build_pregatitoare_ro.py prin add_val4(), fără să schimbe textul paginilor.
"""
from kids_art_svg import (icon_svg, hand_svg, CYAN, CYAN_PALE, CYAN_DARK, ROSE, ROSE_PALE, LAV, LAV_PALE,
                          HONEY, HONEY_PALE, MINT, MINT_PALE, SKIN, SKIN_STROKE, INK, MUTED)
from visuals_svg import sentence_train_svg

F_INTER = 'font-family="Inter,sans-serif"'
F_SERIF = 'font-family="Fraunces,serif"'


# ---------------------------------------------------------------- piese mici
def _kid(cx: float, cy: float, shirt: str, hair: str = "#7A4F2A", r: float = 11, mouth_open: bool = False) -> str:
    """Copil simplu: cap + păr + ochi + zâmbet + umeri. (cx, cy) = centrul capului."""
    mouth = (f'<ellipse cx="{cx}" cy="{cy+4.2}" rx="2.6" ry="2" fill="#A8325B"/>' if mouth_open
             else f'<path d="M {cx-3.5} {cy+3} Q {cx} {cy+6.5} {cx+3.5} {cy+3}" fill="none" stroke="{INK}" stroke-width="1.2" stroke-linecap="round"/>')
    return (
        f'<path d="M {cx-r*1.35} {cy+r*2.4} Q {cx-r*1.35} {cy+r*1.05} {cx} {cy+r*1.05} Q {cx+r*1.35} {cy+r*1.05} {cx+r*1.35} {cy+r*2.4} Z" fill="{shirt}"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SKIN}" stroke="{SKIN_STROKE}" stroke-width="1"/>'
        f'<path d="M {cx-r} {cy-1} Q {cx-r} {cy-r-2} {cx} {cy-r} Q {cx+r} {cy-r-2} {cx+r} {cy-1} Q {cx+3} {cy-r*0.55} {cx-r} {cy-1} Z" fill="{hair}"/>'
        f'<circle cx="{cx-3.8}" cy="{cy-0.5}" r="1.3" fill="{INK}"/><circle cx="{cx+3.8}" cy="{cy-0.5}" r="1.3" fill="{INK}"/>'
        + mouth
    )


def _bubble(x: float, y: float, w: float, h: float, text: str, col: str, pale: str, tail_left: bool = True, size: float = 8) -> str:
    tx = x + 10 if tail_left else x + w - 10
    tail = (f'<polygon points="{tx-3},{y+h-0.6} {tx+5},{y+h-0.6} {tx-6},{y+h+7}" fill="{pale}" stroke="{col}" stroke-width="1.2" stroke-linejoin="round"/>'
            f'<line x1="{tx-2.4}" y1="{y+h}" x2="{tx+4.4}" y2="{y+h}" stroke="{pale}" stroke-width="2"/>')
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{pale}" stroke="{col}" stroke-width="1.2"/>' + tail +
            f'<text x="{x+w/2}" y="{y+h/2+size*0.36}" text-anchor="middle" {F_SERIF} font-size="{size}" font-weight="700" fill="{INK}">{text}</text>')


def _svg_inline(viewbox: str, w: int, h: int, body: str) -> str:
    return f'<svg viewBox="{viewbox}" width="{w}" height="{h}" style="display:block; margin:0 auto;">{body}</svg>'


def ear_svg(size: int = 30) -> str:
    return _svg_inline("0 0 48 48", size, size,
        f'<path d="M 18 40 C 10 40 10 32 14 28 C 9 24 9 8 24 8 C 36 8 38 20 33 27 C 30 31 28 33 28 36 C 28 40 24 42 18 40 Z" fill="{SKIN}" stroke="{SKIN_STROKE}" stroke-width="1.6"/>'
        f'<path d="M 18 22 C 18 15 30 14 29 22 C 28 27 23 27 24 31" fill="none" stroke="{SKIN_STROKE}" stroke-width="1.6" stroke-linecap="round"/>'
        f'<path d="M 40 14 Q 44 20 40 26 M 43 10 Q 49 20 43 30" fill="none" stroke="{CYAN}" stroke-width="1.6" stroke-linecap="round"/>')


def check_svg(size: int = 30) -> str:
    return _svg_inline("0 0 48 48", size, size,
        f'<circle cx="24" cy="24" r="17" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="1.8"/>'
        f'<path d="M 15 24 L 21.5 30.5 L 33 17" fill="none" stroke="{MINT}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>')


def magnifier_svg(size: int = 30) -> str:
    return _svg_inline("0 0 48 48", size, size,
        f'<circle cx="20" cy="20" r="12" fill="{MINT_PALE}" stroke="{INK}" stroke-width="2.2"/>'
        f'<circle cx="16" cy="22" r="3" fill="{MINT}"/><circle cx="23" cy="16" r="2.5" fill="{MINT}"/>'
        f'<line x1="29" y1="29" x2="41" y2="41" stroke="{INK}" stroke-width="4.4" stroke-linecap="round"/>')


def hidden_object_svg(w: int = 86, h: int = 32) -> str:
    """4 obiecte pe masă, unul ascuns (contur punctat + semn de întrebare)."""
    body = (f'<rect x="2" y="25" width="82" height="4" rx="2" fill="#E2DCEC"/>'
            f'<circle cx="13" cy="17" r="7" fill="{ROSE}"/>'
            f'<rect x="26" y="9" width="13" height="15" rx="2" fill="{CYAN}"/>'
            f'<rect x="47" y="9" width="14" height="15" rx="3" fill="none" stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="2.4 2"/>'
            f'<text x="54" y="21" text-anchor="middle" {F_SERIF} font-size="11" font-weight="700" fill="{LAV}">?</text>'
            f'<polygon points="75,9 82,24 68,24" fill="{HONEY}"/>')
    return _svg_inline("0 0 86 32", w, h, body)


def mirror_hands_svg() -> str:
    return (f'<div style="display:flex; justify-content:center; align-items:center; gap:1.2mm;">'
            f'<span style="display:inline-block; transform:scaleX(-1);">{hand_svg(5, 38)}</span>'
            f'<span style="width:0; height:8mm; border-left:1pt dashed {LAV};"></span>'
            f'<span style="display:inline-block;">{hand_svg(5, 38)}</span></div>')


# ---------------------------------------------------------------- p. 18
def tens_units_add_svg() -> str:
    """12 + 5 = 17: un băț de zece rămâne la fel, se adună doar unitățile."""
    p = [f'<svg viewBox="0 0 330 64" width="100%" style="display:block; max-height:20mm;">']
    # bat de zece (12)
    for i in range(10):
        p.append(f'<rect x="{10+i*9}" y="14" width="8" height="14" rx="1.5" fill="{CYAN}" stroke="{CYAN_DARK}" stroke-width="0.7"/>')
    p.append(f'<rect x="8" y="12" width="94" height="18" rx="3" fill="none" stroke="{CYAN_DARK}" stroke-width="1.2"/>')
    p.append(f'<text x="55" y="42" text-anchor="middle" {F_INTER} font-size="7" font-weight="800" fill="{CYAN_DARK}">1 ZECE</text>')
    for i in range(2):
        p.append(f'<circle cx="{116+i*12}" cy="21" r="5" fill="{CYAN}" stroke="{CYAN_DARK}" stroke-width="0.7"/>')
    p.append(f'<text x="122" y="42" text-anchor="middle" {F_INTER} font-size="7" font-weight="800" fill="{CYAN_DARK}">2</text>')
    p.append(f'<text x="148" y="26" text-anchor="middle" {F_SERIF} font-size="14" font-weight="700" fill="{INK}">+</text>')
    for i in range(5):
        p.append(f'<circle cx="{164+i*12}" cy="21" r="5" fill="{ROSE}" stroke="#A8325B" stroke-width="0.7"/>')
    p.append(f'<text x="188" y="42" text-anchor="middle" {F_INTER} font-size="7" font-weight="800" fill="#A8325B">5</text>')
    p.append(f'<text x="232" y="26" text-anchor="middle" {F_SERIF} font-size="14" font-weight="700" fill="{INK}">=</text>')
    p.append(f'<rect x="248" y="8" width="74" height="26" rx="6" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="1.3"/>')
    p.append(f'<text x="285" y="27" text-anchor="middle" {F_SERIF} font-size="15" font-weight="700" fill="{MINT}">17</text>')
    p.append(f'<text x="285" y="45" text-anchor="middle" {F_INTER} font-size="6.6" font-weight="700" fill="{MUTED}">1 zece și 7 unități</text>')
    p.append(f'<text x="165" y="60" text-anchor="middle" {F_INTER} font-size="7" font-weight="700" fill="{MUTED}">Zecea stă pe loc. Aduni doar bulinele: 2 + 5 = 7.</text>')
    p.append('</svg>')
    return "".join(p)


# ---------------------------------------------------------------- p. 19
def _bird(x: float, y: float, col: str, dashed: bool = False) -> str:
    st = f'stroke="{col}" stroke-width="1.2" stroke-dasharray="2 1.6"' if dashed else f'stroke="{INK}" stroke-width="0.6"'
    fill = "#FFFFFF" if dashed else col
    return (f'<ellipse cx="{x}" cy="{y}" rx="8" ry="6" fill="{fill}" {st}/>'
            f'<circle cx="{x+6}" cy="{y-5}" r="4" fill="{fill}" {st}/>'
            f'<circle cx="{x+7.2}" cy="{y-5.6}" r="0.9" fill="{INK}"/>'
            f'<polygon points="{x+10},{y-5} {x+13.5},{y-4} {x+10},{y-3}" fill="{HONEY}"/>')


def birds_problem_svg() -> str:
    p = ['<svg viewBox="0 0 150 70" width="100%" style="display:block; max-height:22mm;">']
    p.append(f'<path d="M 4 44 Q 50 38 92 44" fill="none" stroke="#7A4F2A" stroke-width="3.2" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="30" cy="49" rx="5" ry="2.4" fill="{MINT}"/>')
    for i in range(4):
        p.append(_bird(14 + i * 20, 34, CYAN))
    for i, (bx, by) in enumerate([(110, 14), (128, 26), (112, 38)]):
        p.append(_bird(bx, by, ROSE))
    p.append(f'<path d="M 104 22 Q 96 26 92 32" fill="none" stroke="{ROSE}" stroke-width="1.2" stroke-dasharray="2 2"/>')
    p.append(f'<polygon points="90,35 90,29 95,32" fill="{ROSE}"/>')
    p.append(f'<text x="44" y="64" text-anchor="middle" {F_INTER} font-size="7.4" font-weight="800" fill="{CYAN_DARK}">sunt 4</text>')
    p.append(f'<text x="120" y="64" text-anchor="middle" {F_INTER} font-size="7.4" font-weight="800" fill="#A8325B">mai vin 3</text>')
    p.append('</svg>')
    return "".join(p)


def nuts_problem_svg() -> str:
    p = ['<svg viewBox="0 0 150 70" width="100%" style="display:block; max-height:22mm;">']
    p.append(f'<path d="M 8 30 L 92 30 L 84 54 Q 50 60 16 54 Z" fill="{HONEY_PALE}" stroke="#B56B14" stroke-width="1.4"/>')
    p.append(f'<path d="M 16 30 Q 50 6 84 30" fill="none" stroke="#B56B14" stroke-width="1.6"/>')
    pos = [(22, 40), (36, 40), (50, 40), (64, 40), (78, 40), (29, 50), (43, 50), (57, 50), (71, 50)]
    for i, (x, y) in enumerate(pos):
        taken = i >= 5
        if taken:
            p.append(f'<circle cx="{x}" cy="{y}" r="5.2" fill="#FFFFFF" stroke="{MUTED}" stroke-width="1" stroke-dasharray="1.8 1.4"/>')
        else:
            p.append(f'<circle cx="{x}" cy="{y}" r="5.2" fill="#B07A45" stroke="#7A4F2A" stroke-width="0.8"/>')
    for i in range(4):
        p.append(f'<circle cx="{108+ (i%2)*14}" cy="{30 + (i//2)*14}" r="5.2" fill="#B07A45" stroke="#7A4F2A" stroke-width="0.8"/>')
    p.append(f'<path d="M 96 44 L 102 40" stroke="{ROSE}" stroke-width="1.4"/>')
    p.append(f'<text x="50" y="68" text-anchor="middle" {F_INTER} font-size="7.4" font-weight="800" fill="#7A4F2A">9 în coș</text>')
    p.append(f'<text x="116" y="68" text-anchor="middle" {F_INTER} font-size="7.4" font-weight="800" fill="#A8325B">veverița ia 4</text>')
    p.append('</svg>')
    return "".join(p)


def problems_pictures_html() -> str:
    return (f'<div class="grid-2" style="margin-top:2.4mm;">'
            f'<div class="box-card" style="padding:1.6mm 2mm; text-align:center;">{birds_problem_svg()}'
            f'<div class="ex" style="margin-top:0.6mm;">4 + 3 = <strong>7</strong></div></div>'
            f'<div class="box-card" style="padding:1.6mm 2mm; text-align:center;">{nuts_problem_svg()}'
            f'<div class="ex" style="margin-top:0.6mm;">9 - 4 = <strong>5</strong></div></div></div>')


# ---------------------------------------------------------------- p. 30, 33
def letter_icon_row_html(items: list[tuple[str, str, str]], tag: str) -> str:
    cells = "".join(
        f'<div style="text-align:center;"><div style="font-family:Fraunces,serif; font-size:14pt; font-weight:700; color:var(--ro); line-height:1;">{L}</div>'
        f'{icon_svg(ic, 24)}<div style="font-size:6.6pt; font-weight:700; color:var(--ink-soft);">{word}</div></div>'
        for L, ic, word in items)
    return (f'<div class="box-card" style="margin-top:2.4mm; padding:1.8mm 2mm;"><div class="tag">{tag}</div>'
            f'<div style="display:grid; grid-template-columns:repeat({len(items)}, 1fr); gap:1mm;">{cells}</div></div>')


def word_train_svg() -> str:
    """Copilul aleargă afară. = 3 vagoane = 3 cuvinte (pentru Pregătitoare)."""
    cars = [("Copilul", ROSE_PALE, ROSE), ("aleargă", CYAN_PALE, CYAN_DARK), ("afară.", LAV_PALE, LAV)]
    p = ['<svg viewBox="0 0 330 66" width="100%" style="display:block; max-height:21mm;">']
    # locomotiva
    p.append(f'<rect x="6" y="18" width="44" height="30" rx="5" fill="{HONEY_PALE}" stroke="#B56B14" stroke-width="1.4"/>')
    p.append(f'<rect x="12" y="6" width="14" height="14" rx="2" fill="#B56B14"/>')
    p.append(f'<circle cx="18" cy="52" r="4.5" fill="{INK}"/><circle cx="40" cy="52" r="4.5" fill="{INK}"/>')
    x = 62
    for i, (w, bg, col) in enumerate(cars):
        p.append(f'<line x1="{x-12}" y1="33" x2="{x}" y2="33" stroke="{INK}" stroke-width="2"/>')
        p.append(f'<rect x="{x}" y="14" width="80" height="34" rx="6" fill="{bg}" stroke="{col}" stroke-width="1.4"/>')
        p.append(f'<text x="{x+40}" y="36" text-anchor="middle" {F_SERIF} font-size="12" font-weight="700" fill="{INK}">{w}</text>')
        p.append(f'<circle cx="{x+16}" cy="52" r="4.5" fill="{INK}"/><circle cx="{x+64}" cy="52" r="4.5" fill="{INK}"/>')
        p.append(f'<text x="{x+40}" y="10" text-anchor="middle" {F_INTER} font-size="7" font-weight="800" fill="{col}">{i+1}</text>')
        x += 92
    p.append(f'<text x="200" y="65" text-anchor="middle" {F_INTER} font-size="7" font-weight="800" fill="{MUTED}">3 vagoane = 3 cuvinte = o propoziție</text>')
    p.append('</svg>')
    return "".join(p)


# ---------------------------------------------------------------- p. 39
def story_questions_icons_html() -> str:
    cards = [("1. Cine?", "bear", "Ursul"), ("2. Unde?", "tree", "În pădure"), ("3. Ce s-a întâmplat?", "star", "A găsit o stea")]
    cells = "".join(f'<div class="box-card" style="text-align:center; padding:1.6mm;"><div class="tag">{t}</div>{icon_svg(ic, 30)}'
                    f'<p class="desc" style="font-weight:700;">{w}</p></div>' for t, ic, w in cards)
    return (f'<div class="tag" style="margin-top:2.4mm; font-size:6.3pt; font-weight:700; letter-spacing:0.1em; color:var(--ro-dark);">'
            f'EXEMPLU: O POVESTE ÎN 3 DESENE</div><div class="grid-3" style="margin-top:0.8mm;">{cells}</div>')


# ---------------------------------------------------------------- p. 40
def polite_bubbles_svg() -> str:
    scenes = [("Bună ziua!", CYAN, CYAN_PALE, "#F2C14E"), ("Te rog!", LAV, LAV_PALE, "#7A4F2A"),
              ("Mulțumesc!", MINT, MINT_PALE, "#3A2A1E"), ("Îmi pare rău!", ROSE, ROSE_PALE, "#C46A2B")]
    p = ['<svg viewBox="0 0 340 62" width="100%" style="display:block; max-height:20mm;">']
    for i, (txt, col, pale, hair) in enumerate(scenes):
        x0 = 6 + i * 84
        p.append(_bubble(x0 + 18, 4, 62, 18, txt, col, pale, tail_left=True, size=7.6))
        p.append(_kid(x0 + 16, 38, col, hair=hair, r=9, mouth_open=True))
    p.append('</svg>')
    return "".join(p)


# ---------------------------------------------------------------- p. 41
def dialogue_scene_svg() -> str:
    p = ['<svg viewBox="0 0 330 84" width="100%" style="display:block; max-height:26mm;">']
    p.append(_bubble(36, 2, 118, 20, "Ieri am văzut un arici!", CYAN, CYAN_PALE, tail_left=True, size=7.8))
    p.append(_kid(62, 42, CYAN, hair="#7A4F2A", r=12, mouth_open=True))
    p.append(f'<line x1="86" y1="40" x2="170" y2="40" stroke="{LAV}" stroke-width="1.1" stroke-dasharray="3 3"/>')
    p.append(f'<text x="128" y="35" text-anchor="middle" {F_INTER} font-size="6.4" font-weight="800" fill="{LAV}">ne uităm unul la altul</text>')
    p.append(f'<path d="M 176 32 Q 171 42 176 52" fill="none" stroke="{ROSE}" stroke-width="1.4" stroke-linecap="round"/>')
    p.append(_kid(198, 42, ROSE, hair="#3A2A1E", r=12))
    # al treilea copil ridica mana si asteapta
    p.append(f'<line x1="292" y1="44" x2="296" y2="14" stroke="{SKIN_STROKE}" stroke-width="3.4" stroke-linecap="round"/>')
    p.append(f'<circle cx="296" cy="12" r="3.6" fill="{SKIN}" stroke="{SKIN_STROKE}" stroke-width="0.8"/>')
    p.append(_kid(278, 46, HONEY, hair="#7A4F2A", r=10))
    p.append(f'<text x="62" y="82" text-anchor="middle" {F_INTER} font-size="6.8" font-weight="800" fill="{CYAN_DARK}">vorbim clar</text>')
    p.append(f'<text x="198" y="82" text-anchor="middle" {F_INTER} font-size="6.8" font-weight="800" fill="#A8325B">ascultăm până la capăt</text>')
    p.append(f'<text x="282" y="82" text-anchor="middle" {F_INTER} font-size="6.8" font-weight="800" fill="#B56B14">ridicăm mâna</text>')
    p.append('</svg>')
    return "".join(p)


# ---------------------------------------------------------------- p. 46, 48
def icons_over_cards(body: str, icons: list[str]) -> str:
    """Pune câte o iconiță deasupra fiecărui .box-card dintr-un grid-3, în ordine."""
    parts = body.split('<div class="box-card">')
    if len(parts) - 1 != len(icons):
        raise ValueError("Numărul de cartonașe nu se potrivește cu iconițele")
    out = parts[0]
    for ic, rest in zip(icons, parts[1:]):
        out += f'<div class="box-card" style="text-align:center;"><div style="margin-bottom:1mm;">{ic}</div>' + rest
    return out


# ---------------------------------------------------------------- aplicare
def _by_title(pages: list, needle: str) -> dict:
    hits = [p for p in pages if needle in p["title"]]
    if len(hits) != 1:
        raise KeyError(f"Titlu negăsit sau dublu: {needle}")
    return hits[0]


def add_val4(mate_pages: list, ro_pages: list, minte_pages: list) -> None:
    allp = mate_pages + ro_pages + minte_pages

    p = _by_title(allp, "Adunarea și scăderea 0-31")
    p["body_html"] += (f'<div class="box-card" style="margin-top:2.4mm; padding:1.8mm 2.2mm;">'
                       f'<div class="tag">Cum arată 12 + 5 cu bețișoare și buline</div>{tens_units_add_svg()}</div>')

    p = _by_title(allp, "Probleme simple (cu o singură operație)")
    p["body_html"] += problems_pictures_html()

    p = _by_title(allp, "Alfabetul cu litere mari de tipar")
    p["body_html"] += letter_icon_row_html(
        [("A", "bee", "Albină"), ("B", "banana", "Banană"), ("C", "house", "Casă"), ("F", "flower", "Floare"),
         ("L", "moon", "Lună"), ("P", "cat", "Pisică"), ("S", "sun", "Soare"), ("U", "bear", "Urs")],
        "Fiecare literă are un prieten")

    p = _by_title(allp, "Primele consoane ușoare")
    p["body_html"] += letter_icon_row_html(
        [("M", "car", "Mașină"), ("N", "cloud", "Nor"), ("L", "moon", "Lună"), ("S", "sun", "Soare"),
         ("P", "cat", "Pisică"), ("C", "book", "Carte")],
        "Sunetul de la începutul cuvântului")

    p = _by_title(allp, "Cuvântul și propoziția")
    p["body_html"] += (f'<div class="box-card" style="margin-top:2.4mm; padding:1.8mm 2.2mm;">'
                       f'<div class="tag">Trenulețul propoziției: fiecare vagon e un cuvânt</div>{word_train_svg()}</div>')

    p = _by_title(allp, "Cum ascult și repovestesc o poveste")
    p["body_html"] = icons_over_cards(p["body_html"], [
        f'{icon_svg(ic, 30)}<div style="font-size:7pt; font-weight:800; color:var(--ro-dark);">{w}</div>'
        for ic, w in (("bear", "Ursul"), ("tree", "În pădure"), ("star", "A găsit o stea"))])

    p = _by_title(allp, "Formule de politețe")
    faces = [(CYAN, "#F2C14E"), (LAV, "#7A4F2A"), (MINT, "#3A2A1E"), (ROSE, "#C46A2B")]
    p["body_html"] = icons_over_cards(p["body_html"], [_svg_inline("0 0 30 36", 26, 30, _kid(15, 12, c, hair=h, r=8, mouth_open=True)) for c, h in faces])

    p = _by_title(allp, "Regulile unui dialog frumos")
    p["body_html"] += (f'<div class="box-card" style="margin-top:2.4mm; padding:1.6mm 2mm;">'
                       f'<div class="tag">Așa arată un dialog frumos</div>{dialogue_scene_svg()}</div>')

    p = _by_title(allp, "3 jocuri de 1 minut pentru atenția vizuală")
    p["body_html"] = icons_over_cards(p["body_html"], [magnifier_svg(42), hidden_object_svg(120, 44), mirror_hands_svg()])

    p = _by_title(allp, "3 pași înainte să începi o fișă")
    p["body_html"] = icons_over_cards(p["body_html"], [
        f'<div style="display:flex; justify-content:center; gap:1mm;">{icon_svg("flower", 40)}{icon_svg("candle", 40)}</div>',
        ear_svg(42), check_svg(42)])
