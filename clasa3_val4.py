"""Valul 4 vizual - Clasa a III-a (7 dec 2026), cu criteriul nou al lui Cristian:
orice noțiune care se poate desena primește desen, chiar dacă pagina are deja unul mic.
Se aplică din build_clasa3_ro.py prin add_val4(), fără să schimbe textul paginilor.
"""
from kids_art_svg import (icon_svg, hand_svg, opposite_pair_svg, CYAN, CYAN_PALE, CYAN_DARK, ROSE, ROSE_PALE,
                          LAV, LAV_PALE, HONEY, HONEY_PALE, MINT, MINT_PALE, INK, MUTED)
from visuals_svg import part_whole_bar_svg
from kids_art_val4 import _kid, _bubble, ear_svg, check_svg, icons_over_cards
from clasa1_val4 import (FI, FS, ROSE_D, HONEY_D, _card, _svg, ic, icon_row_html, chain_svg, tile_icon)
from clasa2_val4 import decision_svg, division_case_svg, insert_after_each, icons_into_cards, put_in_card, opposites_row


# ======================================================== matematică
def round_line_svg() -> str:
    X = lambda v: 30 + (v - 3400) / 100 * 270
    p = [f'<line x1="20" y1="34" x2="310" y2="34" stroke="{INK}" stroke-width="1.4"/>']
    for v in range(3400, 3501, 10):
        big = v in (3400, 3450, 3500)
        p.append(f'<line x1="{X(v)}" y1="{28 if big else 31}" x2="{X(v)}" y2="{40 if big else 37}" stroke="{MUTED if not big else INK}" stroke-width="{1.2 if big else 0.7}"/>')
    for v in (3400, 3500):
        p.append(f'<text x="{X(v)}" y="52" text-anchor="middle" {FI} font-size="8.5" font-weight="800" fill="{INK}">{v//1000}.{v%1000:03d}</text>')
    p.append(f'<text x="{X(3450)}" y="52" text-anchor="middle" {FI} font-size="7" font-weight="700" fill="{MUTED}">mijlocul: 3.450</text>')
    p.append(f'<circle cx="{X(3428)}" cy="34" r="4.6" fill="{ROSE}"/>')
    p.append(f'<text x="{X(3428)}" y="20" text-anchor="middle" {FI} font-size="8.5" font-weight="800" fill="{ROSE_D}">3.428</text>')
    p.append(f'<path d="M {X(3428)-6} 26 Q {(X(3428)+X(3400))/2} 10 {X(3400)+4} 26" fill="none" stroke="{MINT}" stroke-width="1.5"/>')
    p.append(f'<polygon points="{X(3400)+2},29 {X(3400)+1},21 {X(3400)+8},25" fill="{MINT}"/>')
    p.append(f'<text x="{X(3400)+8}" y="12" {FI} font-size="7.4" font-weight="800" fill="{MINT}">mai aproape de 3.400</text>')
    return _svg("0 0 330 58", "18mm", "".join(p))


def area_model_svg() -> str:
    u = 5.2
    x0, y0 = 40, 14
    w20, w4, h10, h3 = 20 * u, 4 * u, 10 * u * 0.62, 3 * u * 0.62
    p = [f'<text x="{x0+w20/2}" y="10" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{CYAN_DARK}">20</text>',
         f'<text x="{x0+w20+w4/2}" y="10" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{CYAN_DARK}">4</text>',
         f'<text x="{x0-6}" y="{y0+h10/2+3}" text-anchor="end" {FI} font-size="8" font-weight="800" fill="{ROSE_D}">10</text>',
         f'<text x="{x0-6}" y="{y0+h10+h3/2+3}" text-anchor="end" {FI} font-size="8" font-weight="800" fill="{ROSE_D}">3</text>']
    cells = [(x0, y0, w20, h10, "20 × 10 = 200", CYAN_PALE), (x0 + w20, y0, w4, h10, "40", LAV_PALE),
             (x0, y0 + h10, w20, h3, "20 × 3 = 60", HONEY_PALE), (x0 + w20, y0 + h10, w4, h3, "12", MINT_PALE)]
    for x, y, w, h, t, f in cells:
        p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{INK}" stroke-width="1"/>')
        p.append(f'<text x="{x+w/2}" y="{y+h/2+3}" text-anchor="middle" {FI} font-size="7.4" font-weight="800" fill="{INK}">{t}</text>')
    p.append(f'<text x="{x0+w20+w4+16}" y="{y0+20}" {FS} font-size="11" font-weight="700" fill="{INK}">24 × 13 =</text>')
    p.append(f'<text x="{x0+w20+w4+16}" y="{y0+36}" {FS} font-size="11" font-weight="700" fill="{MINT}">200 + 40 + 60 + 12 = 312</text>')
    return _svg("0 0 330 62", "19mm", "".join(p))


def remainder_svg(total: int, size: int, color: str = CYAN) -> str:
    groups, rest = divmod(total, size)
    p = []
    x = 6
    for g in range(groups):
        cols = 2 if size <= 4 else 3
        rows = -(-size // cols)
        w = cols * 8 + 6
        p.append(f'<rect x="{x}" y="8" width="{w}" height="{rows*8+8}" rx="5" fill="{CYAN_PALE}" stroke="{CYAN_DARK}" stroke-width="0.9"/>')
        for k in range(size):
            p.append(f'<circle cx="{x+7+(k%cols)*8}" cy="{16+(k//cols)*8}" r="3" fill="{color}"/>')
        x += w + 5
    x += 8
    for k in range(rest):
        p.append(f'<circle cx="{x+k*9}" cy="18" r="3.4" fill="{ROSE}"/>')
    p.append(f'<text x="{x+rest*4.5-4}" y="36" text-anchor="middle" {FI} font-size="7" font-weight="800" fill="{ROSE_D}">rest {rest}</text>')
    p.append(f'<text x="{(x-8)/2}" y="48" text-anchor="middle" {FI} font-size="7.4" font-weight="800" fill="{CYAN_DARK}">{groups} grupe de câte {size}</text>')
    p.append(f'<text x="{x+rest*9+14}" y="24" {FS} font-size="11" font-weight="700" fill="{INK}">{total} : {size} = {groups}, rest {rest}</text>')
    return _svg(f"0 0 {x+rest*9+150} 52", "16mm", "".join(p))


def cu_de_ori_svg() -> str:
    u = 14
    p = [f'<text x="4" y="16" {FI} font-size="7.6" font-weight="800" fill="{INK}">Ana</text>',
         f'<rect x="96" y="7" width="{6*u}" height="12" rx="3" fill="{CYAN_PALE}" stroke="{CYAN_DARK}"/>',
         f'<text x="{96+3*u}" y="16" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{CYAN_DARK}">6</text>',
         f'<text x="4" y="36" {FI} font-size="7.6" font-weight="800" fill="{INK}">cu 3 mai mult</text>',
         f'<rect x="96" y="27" width="{6*u}" height="12" rx="3" fill="{CYAN_PALE}" stroke="{CYAN_DARK}"/>',
         f'<rect x="{96+6*u}" y="27" width="{3*u}" height="12" rx="3" fill="{MINT_PALE}" stroke="{MINT}"/>',
         f'<text x="{96+3*u}" y="36" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{CYAN_DARK}">6</text>',
         f'<text x="{96+7.5*u}" y="36" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{MINT}">+3</text>',
         f'<text x="{96+9*u+8}" y="36" {FI} font-size="8" font-weight="800" fill="{MINT}">6 + 3 = 9</text>',
         f'<text x="4" y="56" {FI} font-size="7.6" font-weight="800" fill="{INK}">de 3 ori mai mult</text>']
    for k in range(3):
        p.append(f'<rect x="{96+k*6*u}" y="47" width="{6*u}" height="12" rx="3" fill="{ROSE_PALE}" stroke="{ROSE}"/>')
        p.append(f'<text x="{96+k*6*u+3*u}" y="56" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{ROSE_D}">6</text>')
    p.append(f'<text x="{96+18*u+8}" y="56" {FI} font-size="8" font-weight="800" fill="{ROSE_D}">6 × 3 = 18</text>')
    return _svg("0 0 420 62", "19mm", "".join(p))


def time_units_svg() -> str:
    units = [("secundă", None), ("minut", "× 60"), ("oră", "× 60"), ("zi", "× 24"), ("an", "× 365")]
    p = []
    x = 6
    for i, (u, op) in enumerate(units):
        if op:
            p.append(f'<line x1="{x-30}" y1="24" x2="{x-5}" y2="24" stroke="{LAV}" stroke-width="1.4"/><polygon points="{x-2},24 {x-8},20 {x-8},28" fill="{LAV}"/>')
            p.append(f'<text x="{x-17}" y="16" text-anchor="middle" {FI} font-size="7.4" font-weight="800" fill="{LAV}">{op}</text>')
        p.append(f'<rect x="{x}" y="12" width="44" height="24" rx="6" fill="{CYAN_PALE if i % 2 == 0 else HONEY_PALE}" stroke="{CYAN_DARK if i % 2 == 0 else HONEY_D}" stroke-width="1.1"/>')
        p.append(f'<text x="{x+22}" y="28" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{INK}">{u}</text>')
        x += 76
    p.append(f'<text x="{x-40}" y="48" text-anchor="end" {FI} font-size="7" font-weight="700" fill="{MUTED}">10 ani = un deceniu · 100 de ani = un secol</text>')
    return _svg(f"0 0 {x-24} 52", "16mm", "".join(p))


# ======================================================== română
def accent_svg() -> str:
    def word(x, y, sylls, stress, col, pale):
        out = ""
        for k, s in enumerate(sylls):
            on = k == stress
            w = len(s) * 9 + 14
            out += f'<rect x="{x}" y="{y}" width="{w}" height="22" rx="5" fill="{pale if on else "#FFFFFF"}" stroke="{col if on else "#C9C4D6"}" stroke-width="{1.4 if on else 1}"/>'
            out += f'<text x="{x+w/2}" y="{y+15.5}" text-anchor="middle" {FS} font-size="12" font-weight="700" fill="{INK}">{s}</text>'
            if on:
                out += f'<line x1="{x+w/2-2}" y1="{y-3}" x2="{x+w/2+4}" y2="{y-9}" stroke="{col}" stroke-width="2.2" stroke-linecap="round"/>'
            x += w + 4
        return out, x
    p = []
    a, xe = word(10, 14, ["co", "pii"], 0, ROSE, ROSE_PALE)
    p.append(a)
    p.append(f'<g transform="translate({xe+8},8) scale(0.6)">{icon_svg("book", 48).replace("display:block; margin:0 auto;", "")}</g>')
    p.append(f'<text x="{xe+46}" y="28" {FI} font-size="7.4" font-weight="700" fill="{MUTED}">foi copiate</text>')
    b, xe2 = word(180, 14, ["co", "pii"], 1, CYAN_DARK, CYAN_PALE)
    p.append(b)
    p.append(_kid(xe2 + 18, 22, ROSE, r=7) + _kid(xe2 + 38, 22, CYAN, hair="#3A2A1E", r=7))
    p.append(f'<text x="{xe2+28}" y="52" text-anchor="middle" {FI} font-size="7.4" font-weight="700" fill="{MUTED}">băieți și fete</text>')
    p.append(f'<text x="170" y="58" text-anchor="middle" {FI} font-size="7" font-weight="700" fill="{MUTED}">aceleași litere, alt accent, alt înțeles</text>')
    return _svg("0 0 350 62", "19mm", "".join(p))


def adjective_tags_svg() -> str:
    p = [f'<g transform="translate(132,4) scale(1.3)">{icon_svg("flower", 48).replace("display:block; margin:0 auto;", "")}</g>',
         f'<text x="163" y="76" text-anchor="middle" {FS} font-size="10" font-weight="700" fill="{INK}">floarea</text>']
    tags = [(40, 14, "roșie", "culoare", ROSE, ROSE_PALE), (40, 48, "mică", "mărime", CYAN_DARK, CYAN_PALE), (226, 30, "frumoasă", "aspect", LAV, LAV_PALE)]
    for x, y, t, q, c, f in tags:
        p.append(f'<rect x="{x}" y="{y}" width="64" height="22" rx="11" fill="{f}" stroke="{c}" stroke-width="1.2"/>')
        p.append(f'<text x="{x+32}" y="{y+11}" text-anchor="middle" {FS} font-size="9.5" font-weight="700" fill="{INK}">{t}</text>')
        p.append(f'<text x="{x+32}" y="{y+19}" text-anchor="middle" {FI} font-size="5.6" font-weight="700" fill="{c}">{q}</text>')
        x2 = x + 64 if x < 150 else x
        p.append(f'<line x1="{x2}" y1="{y+11}" x2="{150 if x < 150 else 186}" y2="38" stroke="{c}" stroke-width="0.9" stroke-dasharray="2 1.6"/>')
    return _svg("0 0 330 80", "24mm", "".join(p))


def persons_svg() -> str:
    p = [_bubble(8, 2, 70, 18, "Eu citesc.", ROSE, ROSE_PALE, tail_left=True, size=8),
         _kid(36, 38, ROSE, r=10, mouth_open=True),
         _kid(150, 38, CYAN, hair="#3A2A1E", r=10),
         _kid(264, 38, HONEY, r=10)]
    labs = [(36, "eu · persoana I", "cel care vorbește", ROSE_D), (150, "tu · persoana a II-a", "cel cu care vorbim", CYAN_DARK),
            (264, "el / ea · persoana a III-a", "cel despre care vorbim", HONEY_D)]
    for x, a, b, c in labs:
        p.append(f'<text x="{x}" y="74" text-anchor="middle" {FI} font-size="7.4" font-weight="800" fill="{c}">{a}</text>')
        p.append(f'<text x="{x}" y="83" text-anchor="middle" {FI} font-size="6.6" font-weight="600" fill="{MUTED}">{b}</text>')
    p.append(f'<path d="M 54 34 L 126 34" stroke="{MUTED}" stroke-width="0.9" stroke-dasharray="2.5 2"/>')
    return _svg("0 0 320 86", "26mm", "".join(p))


def portrait_svg() -> str:
    p = [_kid(160, 30, LAV, hair="#7A4F2A", r=17)]
    left = ["ochi senini", "păr castaniu", "zâmbet cald"]
    right = ["harnic", "curajos", "sincer"]
    p.append(f'<text x="70" y="10" text-anchor="middle" {FI} font-size="7.4" font-weight="800" fill="{CYAN_DARK}">FIZIC (ce vezi)</text>')
    p.append(f'<text x="252" y="10" text-anchor="middle" {FI} font-size="7.4" font-weight="800" fill="{ROSE_D}">MORAL (cum este)</text>')
    for k, t in enumerate(left):
        y = 18 + k * 17
        p.append(f'<rect x="30" y="{y}" width="80" height="14" rx="7" fill="{CYAN_PALE}" stroke="{CYAN_DARK}" stroke-width="0.9"/>')
        p.append(f'<text x="70" y="{y+10}" text-anchor="middle" {FI} font-size="7.4" font-weight="700" fill="{INK}">{t}</text>')
        p.append(f'<line x1="110" y1="{y+7}" x2="138" y2="{24+k*6}" stroke="{CYAN_DARK}" stroke-width="0.8" stroke-dasharray="2 1.6"/>')
    for k, t in enumerate(right):
        y = 18 + k * 17
        p.append(f'<rect x="212" y="{y}" width="80" height="14" rx="7" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="0.9"/>')
        p.append(f'<text x="252" y="{y+10}" text-anchor="middle" {FI} font-size="7.4" font-weight="700" fill="{INK}">{t}</text>')
        p.append(f'<line x1="212" y1="{y+7}" x2="184" y2="{30+k*8}" stroke="{ROSE}" stroke-width="0.8" stroke-dasharray="2 1.6"/>')
    p.append(f'<text x="160" y="84" text-anchor="middle" {FI} font-size="6.8" font-weight="700" fill="{MUTED}">dovedești fiecare însușire cu o faptă din text</text>')
    return _svg("0 0 320 88", "26mm", "".join(p))


def fragments_svg() -> str:
    p = []
    ideas = ["1. Dan pleacă la bunici.", "2. Se rătăcește în pădure.", "3. Bunicul îl găsește."]
    for k, idea in enumerate(ideas):
        y = 4 + k * 22
        for j, w in enumerate([120, 112, 80]):
            p.append(f'<line x1="{10 + (8 if j == 0 else 0)}" y1="{y+4+j*6}" x2="{10+w}" y2="{y+4+j*6}" stroke="#C9C4D6" stroke-width="2.2" stroke-linecap="round"/>')
        p.append(f'<rect x="4" y="{y-2}" width="136" height="20" rx="3" fill="none" stroke="{[CYAN, ROSE, LAV][k]}" stroke-width="1" stroke-dasharray="3 2"/>')
        p.append(f'<line x1="144" y1="{y+8}" x2="176" y2="{y+8}" stroke="{[CYAN, ROSE, LAV][k]}" stroke-width="1.3"/><polygon points="180,{y+8} 173,{y+4} 173,{y+12}" fill="{[CYAN, ROSE, LAV][k]}"/>')
        p.append(f'<text x="186" y="{y+11}" {FS} font-size="9.5" font-weight="700" fill="{INK}">{idea}</text>')
    p.append(f'<text x="72" y="74" text-anchor="middle" {FI} font-size="6.8" font-weight="700" fill="{MUTED}">fragmentele textului</text>')
    p.append(f'<text x="250" y="74" text-anchor="middle" {FI} font-size="6.8" font-weight="700" fill="{MUTED}">planul simplu de idei</text>')
    return _svg("0 0 340 78", "24mm", "".join(p))


def dialog_to_story_svg() -> str:
    p = [_bubble(6, 6, 128, 20, "- Unde mergi, bunicule?", CYAN, CYAN_PALE, tail_left=True, size=7.8),
         _kid(22, 46, CYAN, hair="#3A2A1E", r=8, mouth_open=True),
         f'<text x="70" y="62" text-anchor="middle" {FI} font-size="7" font-weight="700" fill="{MUTED}">în text (dialog)</text>',
         f'<line x1="142" y1="30" x2="182" y2="30" stroke="{HONEY_D}" stroke-width="1.6"/><polygon points="188,30 180,25 180,35" fill="{HONEY_D}"/>',
         f'<rect x="194" y="12" width="140" height="36" rx="6" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="1.2"/>',
         f'<text x="264" y="27" text-anchor="middle" {FI} font-size="7.4" font-weight="700" fill="{INK}">Dan l-a întrebat pe bunic</text>',
         f'<text x="264" y="39" text-anchor="middle" {FI} font-size="7.4" font-weight="700" fill="{INK}">unde merge.</text>',
         f'<text x="264" y="62" text-anchor="middle" {FI} font-size="7" font-weight="700" fill="{MUTED}">în povestire (fără linie de dialog)</text>']
    return _svg("0 0 340 66", "20mm", "".join(p))


# ======================================================== minte rapidă
def times11_svg() -> str:
    p = [f'<text x="10" y="30" {FS} font-size="14" font-weight="700" fill="{INK}">24 × 11</text>',
         f'<line x1="78" y1="25" x2="98" y2="25" stroke="{MUTED}" stroke-width="1.2"/><polygon points="102,25 95,21 95,29" fill="{MUTED}"/>',
         f'<rect x="110" y="10" width="26" height="28" rx="5" fill="{CYAN_PALE}" stroke="{CYAN_DARK}"/><text x="123" y="30" text-anchor="middle" {FS} font-size="15" font-weight="700" fill="{CYAN_DARK}">2</text>',
         f'<rect x="140" y="10" width="26" height="28" rx="5" fill="{MINT_PALE}" stroke="{MINT}" stroke-dasharray="3 2"/><text x="153" y="30" text-anchor="middle" {FS} font-size="15" font-weight="700" fill="{MINT}">6</text>',
         f'<rect x="170" y="10" width="26" height="28" rx="5" fill="{CYAN_PALE}" stroke="{CYAN_DARK}"/><text x="183" y="30" text-anchor="middle" {FS} font-size="15" font-weight="700" fill="{CYAN_DARK}">4</text>',
         f'<text x="153" y="52" text-anchor="middle" {FI} font-size="7.4" font-weight="800" fill="{MINT}">2 + 4 = 6, la mijloc</text>',
         f'<text x="214" y="30" {FS} font-size="14" font-weight="700" fill="{INK}">= 264</text>']
    return _svg("0 0 300 56", "17mm", "".join(p))


def funnel_svg() -> str:
    p = []
    for k in range(4):
        p.append(f'<line x1="10" y1="{8+k*8}" x2="{110 - (k % 2) * 16}" y2="{8+k*8}" stroke="#C9C4D6" stroke-width="2.2" stroke-linecap="round"/>')
    for x, w in ((24, 22), (64, 30)):
        p.append(f'<rect x="{x}" y="5" width="{w}" height="6" rx="2" fill="#FFE98A" opacity="0.9"/>')
    p.append(f'<path d="M 124 4 L 204 4 L 176 26 L 176 40 L 152 40 L 152 26 Z" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.2" stroke-linejoin="round"/>')
    p.append(f'<text x="164" y="18" text-anchor="middle" {FI} font-size="6.4" font-weight="800" fill="{LAV}">cuvinte-cheie</text>')
    p.append(f'<line x1="164" y1="42" x2="164" y2="50" stroke="{LAV}" stroke-width="1.2"/>')
    p.append(f'<rect x="212" y="12" width="120" height="24" rx="6" fill="{MINT_PALE}" stroke="{MINT}" stroke-width="1.2"/>')
    p.append(f'<text x="272" y="27" text-anchor="middle" {FI} font-size="7.4" font-weight="800" fill="{INK}">1 propoziție scurtă</text>')
    p.append(f'<path d="M 178 33 Q 196 34 208 26" fill="none" stroke="{MINT}" stroke-width="1.2"/><polygon points="211,24 204,24 207,30" fill="{MINT}"/>')
    p.append(f'<text x="60" y="50" text-anchor="middle" {FI} font-size="6.8" font-weight="700" fill="{MUTED}">fragmentul</text>')
    return _svg("0 0 340 54", "17mm", "".join(p))


def _by_title(pages: list, needle: str) -> dict:
    hits = [p for p in pages if needle in p["title"]]
    if len(hits) != 1:
        raise KeyError(f"Titlu negăsit sau dublu: {needle}")
    return hits[0]


def add_val4(allp: list) -> None:
    def add(title: str, html: str):
        _by_title(allp, title)["body_html"] += html

    def over(title: str, icons: list):
        p = _by_title(allp, title)
        p["body_html"] = icons_over_cards(p["body_html"], icons)

    # --- matematică
    add("Compararea, ordonarea și rotunjirea", _card("3.428 rotunjit la sute: de care sută e mai aproape?", round_line_svg()))
    add("Proba și numărul necunoscut (+ și -)", _card("Întregul și părțile: a + 1.250 = 3.000", part_whole_bar_svg("3.000 (întregul)", "a (parte)", "1.250 (parte)")))
    add("Înmulțirea cu 10, 100, 1000", _card("Fiecare × 10 mai adaugă un zero", chain_svg(24, [("× 10", 240), ("× 10", "2.400")])))
    add("Înmulțirea a două numere de 2 cifre", _card("24 × 13 ca dreptunghi tăiat în 4 bucăți", area_model_svg()))
    p = _by_title(allp, "Împărțirea 0-100 și cazuri speciale")
    pair = lambda a, b: f'<div style="margin-top:1mm;">{division_case_svg(a, 8)}{division_case_svg(b, 8)}</div>'
    p["body_html"] = insert_after_each(p["body_html"], r'<div class="ex">[^<]*(?:<[^/][^>]*>[^<]*</[^>]+>)*[^<]*</div>(?=</div>)', [pair(0, 1), pair(2, 3)])
    add("Împărțirea cu rest", _card("29 : 4 cu buline: 7 grupe pline și 1 bulină rămasă", remainder_svg(29, 4)))
    add("Teorema împărțirii cu rest", _card("D = Î × C + R în desen: 8 grupe de 6 și restul 4", remainder_svg(52, 6, LAV)))
    add("Necunoscuta în exerciții cu 2 operații", _card("3 × a + 5 = 26: mergem invers, de la final spre început", chain_svg(26, [("- 5", 21), (": 3", 7)])))
    add("„Cu ... mai mult” vs „De ... ori mai mult”", _card("Aceeași Ana, două întrebări diferite", cu_de_ori_svg()))
    add("Timpul: secundă, minut, oră", _card("Scara timpului: din unitate în unitate", time_units_svg()))

    # --- română
    add("Silaba, accentul și despărțirea", _card("Accentul schimbă înțelesul: co-pii", accent_svg()))
    add("Ortograme I: s-a/sa", _card("Testul pentru sa / s-a", decision_svg("Pot pune „ei” în loc?", ("sa", "prietena sa = prietena ei"), ("s-a", "s-a oprit (e o acțiune)"))))
    add("Ortograme II: l-a/la", _card("Testul pentru l-a / la", decision_svg("Urmează o acțiune (a făcut ceva)?", ("l-a", "Tata l-a ajutat pe Vlad."), ("la", "Mergem la bunici."))))
    add("Ortograme III: ne-a/nea", _card("Testul pentru ne-a / nea", decision_svg("Urmează o acțiune (a făcut ceva)?", ("ne-a", "Ne-a dat o carte."), ("nea", "nea = zăpadă"))))
    add("Ortograme IV: cea/ce-a", _card("Testul pentru ce-a / cea", decision_svg("Pot spune „ce a”?", ("ce-a", "Uite ce-a desenat!"), ("cea", "Cea mai bună carte."))))
    p = _by_title(allp, "Sinonime și antonime")
    p["body_html"] = put_in_card(p["body_html"], "Antonime (sens opus)", opposites_row([("mare_mic", "mare ≠ mic"), ("plin_gol", "plin ≠ gol"), ("vesel_trist", "vesel ≠ trist")]))
    p = _by_title(allp, "Substantivul I: comun și propriu")
    p["body_html"] = put_in_card(p["body_html"], "Substantive COMUNE", '<div style="display:grid; grid-template-columns:repeat(3, 1fr); gap:1mm; margin-top:1.2mm; text-align:center;">'
        + "".join(f'<div>{a}<div style="font-size:6.6pt; font-weight:700;">{b}</div></div>' for a, b in ((icon_svg("cat", 24), "ființă"), (icon_svg("book", 24), "lucru"), (ic("snowflake", 24), "fenomen"))) + '</div>')
    add("Adjectivul (însușirea)", _card("Adjectivele spun cum este floarea", adjective_tags_svg()))
    add("Pronumele personal", _card("Cine vorbește, cu cine și despre cine", persons_svg()))
    p = _by_title(allp, "Verbul I: acțiunea, starea, existența")
    p["body_html"] = icons_into_cards(p["body_html"], [icon_svg("book", 28), icon_svg("moon", 28), icon_svg("house", 28)])
    add("Portretul fizic și moral", _card("Portretul unui personaj", portrait_svg()))
    add("Ideile principale și planul simplu", _card("Un fragment = o idee principală", fragments_svg()))
    p = _by_title(allp, "Textul liric (poezia) și textul informativ")
    p["body_html"] = icons_into_cards(p["body_html"], [icon_svg("heart", 28), icon_svg("book", 28)])

    # --- minte rapidă
    add("Calcul rapid cu sute și mii", _card("345 + 199: aduni 200, apoi scazi 1", chain_svg(345, [("+ 200", 545), ("- 1", 544)])))
    add("Trucuri rapide: ×11", _card("Trucul cu 11: suma cifrelor la mijloc", times11_svg()))
    over("Radarul de greșeli la × și :", [tile_icon("…2", CYAN_DARK, CYAN_PALE), tile_icon("≈ 900", LAV, LAV_PALE), tile_icon("R < Î", ROSE_D, ROSE_PALE)])
    add("Cum scoți ideea principală în 60 de secunde", _card("De la fragment la o singură propoziție", funnel_svg()))
    over("Cum înveți o lecție la Științe", [icon_svg("book", 30), tile_icon("A → B", LAV, LAV_PALE), ear_svg(30), ic("clock", 30)])
    over("Planul unei compuneri reușite", [tile_icon("1 2 3", CYAN_DARK, CYAN_PALE), icon_svg("star", 30), check_svg(30)])
    over("3 exerciții de 60 s pentru concentrare", [
        f'<div style="display:flex; justify-content:center; gap:0.6mm;">{icon_svg("flower", 26)}{icon_svg("candle", 26)}</div>',
        tile_icon("40 → 0", HONEY_D, HONEY_PALE), hand_svg(5, 30)])
