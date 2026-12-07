"""Valul 4 vizual - Clasa a IV-a (8 dec 2026), după regulile de desen din planul seriei:
noțiunea (nu pagina), fără repetări (desenul intră în cartonaș), desene întregi cu numerele paginii.
Se aplică din build_clasa4_ro.py prin add_val4(), fără să schimbe textul paginilor.
"""
from kids_art_svg import (icon_svg, hand_svg, CYAN, CYAN_PALE, CYAN_DARK, ROSE, ROSE_PALE,
                          LAV, LAV_PALE, HONEY, HONEY_PALE, MINT, MINT_PALE, INK, MUTED)
from kids_art_val4 import _kid, ear_svg
from clasa1_val4 import FI, FS, ROSE_D, HONEY_D, _card, _svg, ic, tile_icon
from clasa2_val4 import decision_svg, answer_in_text_svg, icons_into_cards, put_in_card


def _fmt(v: int) -> str:
    return f"{v:,}".replace(",", ".")


def round_line_svg(v: int, lo: int, hi: int) -> str:
    X = lambda x: 30 + (x - lo) / (hi - lo) * 270
    mid = (lo + hi) // 2
    near = lo if v < mid else hi
    p = [f'<line x1="20" y1="34" x2="310" y2="34" stroke="{INK}" stroke-width="1.4"/>']
    for k in range(11):
        x = lo + (hi - lo) * k // 10
        big = k in (0, 5, 10)
        p.append(f'<line x1="{X(x)}" y1="{28 if big else 31}" x2="{X(x)}" y2="{40 if big else 37}" stroke="{INK if big else MUTED}" stroke-width="{1.2 if big else 0.7}"/>')
    for x in (lo, hi):
        p.append(f'<text x="{X(x)}" y="52" text-anchor="middle" {FI} font-size="8.5" font-weight="800" fill="{INK}">{_fmt(x)}</text>')
    p.append(f'<text x="{X(mid)}" y="52" text-anchor="middle" {FI} font-size="7" font-weight="700" fill="{MUTED}">mijlocul: {_fmt(mid)}</text>')
    p.append(f'<circle cx="{X(v)}" cy="34" r="4.6" fill="{ROSE}"/>')
    p.append(f'<text x="{X(v)}" y="22" text-anchor="middle" {FI} font-size="8.5" font-weight="800" fill="{ROSE_D}">{_fmt(v)}</text>')
    p.append(f'<path d="M {X(v)+6} 28 Q {(X(v)+X(near))/2} 12 {X(near)-4} 28" fill="none" stroke="{MINT}" stroke-width="1.5"/>')
    p.append(f'<polygon points="{X(near)-2},31 {X(near)-9},25 {X(near)-1},24" fill="{MINT}"/>')
    anchor = "end" if X(near) > 230 else ("start" if X(near) < 100 else "middle")
    p.append(f'<text x="{X(near)}" y="12" text-anchor="{anchor}" {FI} font-size="7.4" font-weight="800" fill="{MINT}">mai aproape de {_fmt(near)}</text>')
    return _svg("0 0 330 58", "18mm", "".join(p))


def common_factor_svg() -> str:
    u = 1.5
    p = [f'<rect x="22" y="6" width="{17*u}" height="26" fill="{CYAN_PALE}" stroke="{INK}" stroke-width="1"/>',
         f'<rect x="{22+17*u}" y="6" width="{83*u}" height="26" fill="{LAV_PALE}" stroke="{INK}" stroke-width="1"/>',
         f'<text x="17" y="23" text-anchor="end" {FI} font-size="10" font-weight="800" fill="{ROSE_D}">25</text>',
         f'<text x="{22+8.5*u}" y="23" text-anchor="middle" {FI} font-size="9" font-weight="800" fill="{CYAN_DARK}">17</text>',
         f'<text x="{22+17*u+41.5*u}" y="23" text-anchor="middle" {FI} font-size="9" font-weight="800" fill="{LAV}">83</text>',
         f'<text x="{22+50*u}" y="46" text-anchor="middle" {FI} font-size="9" font-weight="800" fill="{MINT}">25 × 100 = 2.500</text>']
    return _svg("0 0 180 50", "15mm", "".join(p))


def onion_svg() -> str:
    """2 × (a + 15) - 10 = 50: straturile se desfac din afară spre interior."""
    layers = [(4, 4, 232, 62, HONEY_PALE, HONEY_D, "… - 10 = 50", "1. + 10 → 60"),
              (24, 18, 192, 40, LAV_PALE, LAV, "2 × (…)", "2. : 2 → 30"),
              (46, 30, 148, 18, CYAN_PALE, CYAN_DARK, "a + 15", "3. - 15 → a = 15")]
    p = []
    for x, y, w, h, f, c, t, step in layers:
        p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2.4}" fill="{f}" stroke="{c}" stroke-width="1.3"/>')
        p.append(f'<text x="{x+8}" y="{y+11}" {FI} font-size="7.4" font-weight="800" fill="{c}">{t}</text>')
    p.append(f'<text x="120" y="43" text-anchor="middle" {FS} font-size="11" font-weight="700" fill="{INK}">a</text>')
    for k, (_, _, _, _, _, c, _, step) in enumerate(layers):
        p.append(f'<text x="250" y="{18+k*16}" {FI} font-size="8" font-weight="800" fill="{c}">{step}</text>')
    p.append(f'<text x="250" y="66" {FI} font-size="6.6" font-weight="700" fill="{MUTED}">din exterior spre interior</text>')
    return _svg("0 0 350 70", "21mm", "".join(p))


def time_bar_svg() -> str:
    X = lambda m: 10 + m / 300 * 180
    p = [f'<line x1="{X(0)}" y1="30" x2="{X(300)}" y2="30" stroke="{INK}" stroke-width="1.2"/>']
    for h in range(6):
        p.append(f'<line x1="{X(h*60)}" y1="26" x2="{X(h*60)}" y2="34" stroke="{INK}" stroke-width="1"/>')
        p.append(f'<text x="{X(h*60)}" y="45" text-anchor="middle" {FI} font-size="8.5" font-weight="700" fill="{MUTED}">{h} h</text>')
    p.append(f'<rect x="{X(0)}" y="17" width="{X(165)-X(0)}" height="9" rx="3" fill="{CYAN}"/>')
    p.append(f'<rect x="{X(165)}" y="17" width="{X(255)-X(165)}" height="9" rx="3" fill="{ROSE}"/>')
    p.append(f'<text x="{X(82)}" y="13" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{CYAN_DARK}">2 h 45</text>')
    p.append(f'<text x="{X(210)}" y="13" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{ROSE_D}">+1 h 30</text>')
    p.append(f'<line x1="{X(255)}" y1="16" x2="{X(255)}" y2="50" stroke="{MINT}" stroke-width="1.4" stroke-dasharray="2.5 2"/>')
    p.append(f'<text x="{X(255)}" y="60" text-anchor="middle" {FS} font-size="10" font-weight="700" fill="{MINT}">4 h 15 min</text>')
    return _svg("0 0 200 64", "19mm", "".join(p))


def price_tag_svg() -> str:
    def tag(x, txt, col, pale, strike=False):
        s = (f'<path d="M {x} 14 L {x+70} 14 L {x+84} 30 L {x+70} 46 L {x} 46 Z" fill="{pale}" stroke="{col}" stroke-width="1.4" stroke-linejoin="round"/>'
             f'<circle cx="{x+72}" cy="30" r="3" fill="#FFFFFF" stroke="{col}"/>'
             f'<text x="{x+34}" y="35" text-anchor="middle" {FS} font-size="13" font-weight="700" fill="{INK}">{txt}</text>')
        if strike:
            s += f'<line x1="{x+6}" y1="40" x2="{x+64}" y2="20" stroke="{ROSE}" stroke-width="2.2"/>'
        return s
    p = [tag(8, "600 lei", MUTED, "#FFFFFF", True),
         f'<line x1="100" y1="30" x2="150" y2="30" stroke="{ROSE}" stroke-width="1.6"/><polygon points="155,30 147,25 147,35" fill="{ROSE}"/>',
         f'<text x="127" y="22" text-anchor="middle" {FI} font-size="7.4" font-weight="800" fill="{ROSE_D}">- 1/5 = - 120</text>',
         tag(162, "480 lei", MINT, MINT_PALE)]
    return _svg("0 0 260 56", "17mm", "".join(p))


def egg_boxes_svg() -> str:
    p = []
    left = 20
    for b in range(4):
        x = 6 + b * 74
        p.append(f'<rect x="{x}" y="10" width="66" height="30" rx="5" fill="{HONEY_PALE}" stroke="{HONEY_D}" stroke-width="1.2"/>')
        for k in range(6):
            cx, cy = x + 11 + (k % 3) * 22, 18 + (k // 3) * 14
            filled = left > 0
            p.append(f'<ellipse cx="{cx}" cy="{cy}" rx="7" ry="5.5" fill="{"#FFFFFF" if filled else "none"}" stroke="{INK if filled else "#D9CFB8"}" stroke-width="{0.9 if filled else 0.8}" {"" if filled else "stroke-dasharray=\"2 1.6\""}/>')
            left -= 1 if filled else 0
    p.append(f'<text x="117" y="54" text-anchor="middle" {FI} font-size="7.4" font-weight="800" fill="{INK}">3 cutii pline (18 ouă)</text>')
    p.append(f'<text x="261" y="54" text-anchor="middle" {FI} font-size="7.4" font-weight="800" fill="{ROSE_D}">+ 1 cutie pentru 2 ouă</text>')
    return _svg("0 0 304 58", "18mm", "".join(p))


def formula_shapes_svg() -> str:
    p = [f'<rect x="8" y="6" width="28" height="28" fill="{CYAN_PALE}" stroke="{CYAN_DARK}" stroke-width="1.4"/>',
         f'<text x="22" y="46" text-anchor="middle" {FI} font-size="9" font-weight="800" fill="{CYAN_DARK}">l</text>',
         f'<rect x="54" y="12" width="56" height="22" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.4"/>',
         f'<text x="82" y="46" text-anchor="middle" {FI} font-size="9" font-weight="800" fill="{ROSE_D}">L</text>',
         f'<text x="116" y="27" {FI} font-size="9" font-weight="800" fill="{ROSE_D}">l</text>']
    return _svg("0 0 130 50", "13mm", "".join(p))


def letters_sounds_svg() -> str:
    letters = ["c", "e", "a", "s"]
    p = []
    for k, ch in enumerate(letters):
        x = 20 + k * 30
        p.append(f'<rect x="{x}" y="8" width="26" height="28" rx="5" fill="#FFFFFF" stroke="{INK}" stroke-width="1"/>')
        p.append(f'<text x="{x+13}" y="28" text-anchor="middle" {FS} font-size="15" font-weight="700" fill="{INK}">{ch}</text>')
    p.append(f'<text x="2" y="27" {FI} font-size="6.6" font-weight="800" fill="{MUTED}">4</text>')
    sounds = [(20, 56, "[ce]"), (80, 26, "[a]"), (110, 26, "[s]")]
    for x, w, t in sounds:
        p.append(f'<path d="M {x+1} 40 L {x+1} 44 L {x+w-1} 44 L {x+w-1} 40" fill="none" stroke="{ROSE}" stroke-width="1.4"/>')
        p.append(f'<text x="{x+w/2}" y="55" text-anchor="middle" {FI} font-size="7.6" font-weight="800" fill="{ROSE_D}">{t}</text>')
    p.append(f'<text x="150" y="24" {FI} font-size="8" font-weight="800" fill="{INK}">4 litere</text>')
    p.append(f'<text x="150" y="52" {FI} font-size="8" font-weight="800" fill="{ROSE_D}">3 sunete</text>')
    return _svg("0 0 200 60", "18mm", "".join(p))


def podium_svg() -> str:
    p = []
    for place, x, h, c in [(2, 8, 22, CYAN), (1, 40, 32, HONEY), (3, 72, 14, ROSE)]:
        p.append(f'<rect x="{x}" y="{44-h}" width="30" height="{h}" fill="{c}" opacity="0.85"/>')
        p.append(f'<text x="{x+15}" y="{44-h+12}" text-anchor="middle" {FS} font-size="10" font-weight="700" fill="#FFFFFF">{place}</text>')
        p.append(_kid(x + 15, 44 - h - 9, c, r=6))
    p.append(f'<text x="51" y="56" text-anchor="middle" {FI} font-size="6.8" font-weight="800" fill="{INK}">primul · al doilea · al treilea</text>')
    return _svg("0 0 110 60", "17mm", "".join(p))


def three_apples_svg() -> str:
    p = "".join(f'<g transform="translate({6+k*30},6) scale(0.55)">{icon_svg("apple", 48).replace("display:block; margin:0 auto;", "")}</g>' for k in range(3))
    p += f'<text x="48" y="44" text-anchor="middle" {FI} font-size="6.8" font-weight="800" fill="{INK}">trei mere</text>'
    return _svg("0 0 100 48", "14mm", p)


def locomotive_svg() -> str:
    p = [f'<rect x="10" y="12" width="96" height="32" rx="6" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.4"/>',
         f'<rect x="18" y="2" width="16" height="12" rx="2" fill="{ROSE}"/>',
         f'<text x="58" y="26" text-anchor="middle" {FI} font-size="6.6" font-weight="800" fill="{ROSE_D}">PREDICATUL</text>',
         f'<text x="58" y="38" text-anchor="middle" {FS} font-size="10" font-weight="700" fill="{INK}">au plecat</text>',
         f'<circle cx="28" cy="48" r="4.5" fill="{INK}"/><circle cx="88" cy="48" r="4.5" fill="{INK}"/>',
         f'<line x1="106" y1="30" x2="122" y2="30" stroke="{INK}" stroke-width="2"/>',
         f'<rect x="122" y="14" width="90" height="30" rx="6" fill="{CYAN_PALE}" stroke="{CYAN_DARK}" stroke-width="1.2"/>',
         f'<text x="167" y="27" text-anchor="middle" {FI} font-size="6.6" font-weight="800" fill="{CYAN_DARK}">SUBIECTUL</text>',
         f'<text x="167" y="39" text-anchor="middle" {FS} font-size="10" font-weight="700" fill="{INK}">Copiii</text>',
         f'<circle cx="138" cy="48" r="4.5" fill="{INK}"/><circle cx="196" cy="48" r="4.5" fill="{INK}"/>',
         f'<line x1="212" y1="30" x2="228" y2="30" stroke="{INK}" stroke-width="2"/>',
         f'<rect x="228" y="14" width="100" height="30" rx="6" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.2"/>',
         f'<text x="278" y="27" text-anchor="middle" {FI} font-size="6.6" font-weight="800" fill="{LAV}">PĂRȚILE SECUNDARE</text>',
         f'<text x="278" y="39" text-anchor="middle" {FS} font-size="10" font-weight="700" fill="{INK}">în excursie</text>',
         f'<circle cx="244" cy="48" r="4.5" fill="{INK}"/><circle cx="312" cy="48" r="4.5" fill="{INK}"/>',
         f'<text x="170" y="62" text-anchor="middle" {FI} font-size="7" font-weight="700" fill="{MUTED}">fără predicat, trenul nu pleacă: îl cauți întâi</text>']
    return _svg("0 0 340 66", "20mm", "".join(p))


def kids_row_svg(n: int, label: str) -> str:
    cols = [CYAN, ROSE, HONEY]
    hair = ["#3A2A1E", "#7A4F2A", "#C46A2B"]
    p = "".join(_kid(16 + k * 26, 13, cols[k % 3], hair=hair[k % 3], r=8) for k in range(n))
    p += f'<text x="{8 + n*26 + 6}" y="20" {FI} font-size="7" font-weight="800" fill="{INK}">{label}</text>'
    return _svg(f"0 0 {n*26+90} 36", "11mm", p)


def time_segments_svg(active: int) -> str:
    segs = [(0, 35, CYAN), (35, 50, LAV), (50, 60, MINT)]
    X = lambda m: 4 + m / 60 * 112
    p = []
    for k, (a, b, c) in enumerate(segs):
        on = k == active
        p.append(f'<rect x="{X(a)}" y="6" width="{X(b)-X(a)-1}" height="10" rx="2" fill="{c if on else "#E9E5F1"}"/>')
    for m in (0, 35, 50, 60):
        p.append(f'<text x="{X(m)}" y="26" text-anchor="middle" {FI} font-size="6" font-weight="700" fill="{MUTED}">{m}</text>')
    return f'<svg viewBox="0 0 120 30" width="100%" style="display:block; max-height:9mm;">{"".join(p)}</svg>'


def phone_off_svg(size: int = 30) -> str:
    return (f'<svg viewBox="0 0 48 48" width="{size}" height="{size}" style="display:block; margin:0 auto;">'
            f'<rect x="15" y="5" width="18" height="34" rx="3" fill="{CYAN_PALE}" stroke="{INK}" stroke-width="1.8"/>'
            f'<circle cx="24" cy="34" r="1.6" fill="{INK}"/>'
            f'<line x1="8" y1="40" x2="40" y2="8" stroke="{ROSE}" stroke-width="3" stroke-linecap="round"/></svg>')


def _by_title(pages: list, needle: str) -> dict:
    hits = [p for p in pages if needle in p["title"]]
    if len(hits) != 1:
        raise KeyError(f"Titlu negăsit sau dublu: {needle}")
    return hits[0]


def add_val4(allp: list) -> None:
    def add(title: str, html: str):
        _by_title(allp, title)["body_html"] += html

    def card_in(title: str, tag: str, html: str):
        p = _by_title(allp, title)
        p["body_html"] = put_in_card(p["body_html"], tag, html)

    def into(title: str, icons: list):
        p = _by_title(allp, title)
        p["body_html"] = icons_into_cards(p["body_html"], icons)

    # --- matematică
    add("Compararea, ordonarea și rotunjirea (0-1.000.000)", _card("346.820 rotunjit la mii: de care mie e mai aproape?", round_line_svg(346820, 346000, 347000)))
    card_in("Factorul comun", ">Cu adunare<", common_factor_svg())
    add("Ecuații complexe", _card("Ecuația ca o ceapă: desfaci straturile pe rând", onion_svg()))
    card_in("Calcule cu timp", "Adunare: 2 h 45 min + 1 h 30 min", time_bar_svg())
    card_in("Banii, bugetul și reducerile", "Problemă: O bicicletă costă 600 de lei", price_tag_svg())
    add("Probleme de logică și estimare", _card("20 de ouă în cutii de câte 6: câte cutii trebuie?", egg_boxes_svg()))
    card_in("Toate formulele clasei a IV-a", "Geometrie & Măsurări", formula_shapes_svg())

    # --- română
    add("Fonetică, silabe și accent", _card("„ceas”: 4 litere, dar 3 sunete", letters_sounds_svg()))
    add("Ortograme I: s-a/sa", _card("Testul pentru s-a, l-a, i-a", decision_svg("Urmează un verb?", ("s-a · l-a · i-a", "s-a mirat · l-a chemat"), ("sa · la · ia", "cartea sa · merg la film"))))
    add("Ortograme II: v-a/va", _card("Testul pentru v-a / va", decision_svg("Se întâmplă în viitor?", ("va", "Mâine va veni vacanța."), ("v-a", "Cine v-a ajutat?"))))
    add("Ortograme III: m-ai/mai", _card("Testul pentru m-ai / mai", decision_svg("Pot pune „pe mine” în loc?", ("m-ai", "Tu m-ai sunat ieri."), ("mai", "În luna mai e mai cald."))))
    add("Ortograme IV: s-ar/sar", _card("Testul pentru s-ar, i-ar", decision_svg("Urmează un verb?", ("s-ar · i-ar", "El s-ar bucura să vii."), ("sar · iar", "A nins iar (din nou)."))))
    card_in("Numeralul (cardinal și ordinal)", "Numeral CARDINAL", three_apples_svg())
    card_in("Numeralul (cardinal și ordinal)", "Numeral ORDINAL", podium_svg())
    add("Predicatul (motorul propoziției)", _card("Predicatul este locomotiva propoziției", locomotive_svg()))
    card_in("Subiectul (simplu și multiplu)", "Subiect SIMPLU", kids_row_svg(1, "un singur „cine?”"))
    card_in("Subiectul (simplu și multiplu)", "Subiect MULTIPLU", kids_row_svg(3, "Ana, Dan și Mara"))
    card_in("Acordul Subiect-Predicat", "Acord corect S - P", kids_row_svg(1, "Elevul citește.") + kids_row_svg(3, "Elevii citesc."))
    add("Textul informativ și nonliterar", _card("Răspunsul se află în text: îl subliniezi", answer_in_text_svg()))
    into("Compunerea descriptivă", [
        f'<div style="display:flex; justify-content:center; gap:1mm;">{ic("eye", 26)}{ear_svg(26)}</div>',
        f'<div style="display:flex; justify-content:center; gap:1mm;">{icon_svg("flower", 26)}{icon_svg("heart", 26)}</div>'])

    # --- minte rapidă
    into("Strategia de test la Evaluarea Națională", [time_segments_svg(0), time_segments_svg(1), time_segments_svg(2)])
    into("3 tehnici de 60 s pentru concentrare și memorie", [tile_icon("greu", ROSE_D, ROSE_PALE, 26), phone_off_svg(30), tile_icon("25 + 5", MINT, MINT_PALE, 26)])


def stage_svg() -> str:
    p = [f'<rect x="4" y="4" width="150" height="50" rx="3" fill="#FFF8EC" stroke="{HONEY_D}" stroke-width="1.2"/>',
         f'<path d="M 4 4 Q 26 20 14 54 L 4 54 Z" fill="{ROSE}" opacity="0.85"/>',
         f'<path d="M 154 4 Q 132 20 144 54 L 154 54 Z" fill="{ROSE}" opacity="0.85"/>',
         f'<rect x="4" y="50" width="150" height="6" fill="{HONEY_D}"/>',
         _kid(56, 24, LAV, hair="#7A4F2A", r=10, mouth_open=True), _kid(102, 24, CYAN, hair="#3A2A1E", r=10),
         f'<text x="56" y="68" text-anchor="middle" {FI} font-size="9" font-weight="800" fill="{LAV}">MARA</text>',
         f'<text x="102" y="68" text-anchor="middle" {FI} font-size="9" font-weight="800" fill="{CYAN_DARK}">VLAD</text>']
    return _svg("0 0 158 72", "20mm", "".join(p))


def add_extra(allp: list) -> None:
    p = _by_title(allp, "Textul dramatic")
    p["body_html"] = put_in_card(p["body_html"], "Fragment de scenetă", stage_svg())
