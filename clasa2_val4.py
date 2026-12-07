"""Valul 4 vizual - Clasa a II-a (7 dec 2026).
Desene pentru paginile care erau doar text. Se aplică din build_clasa2_ro.py prin add_val4(),
fără să schimbe textul paginilor. Refolosește piesele din clasa1_val4.py.
"""
import re
from kids_art_svg import (icon_svg, hand_svg, opposite_pair_svg, CYAN, CYAN_PALE, CYAN_DARK, ROSE, ROSE_PALE,
                          LAV, LAV_PALE, HONEY, HONEY_PALE, MINT, MINT_PALE, INK, MUTED)
from visuals_svg import sharing_groups_svg
from clasa1_val4 import (FI, FS, ROSE_D, HONEY_D, _card, _svg, ic, icon_row_html, _hl, letter_tiles_svg,
                         syllable_claps_html, dialog_kids_svg, chain_svg, finger_under_line_svg, tile_icon)


def mul_family_svg(a: int, b: int, whole: int) -> str:
    p = [f'<polygon points="70,6 120,46 20,46" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.6" stroke-linejoin="round"/>',
         f'<line x1="40" y1="30" x2="100" y2="30" stroke="{LAV}" stroke-width="1" stroke-dasharray="2.5 2"/>',
         f'<text x="70" y="25" text-anchor="middle" {FS} font-size="13" font-weight="700" fill="{ROSE}">{whole}</text>',
         f'<text x="48" y="42" text-anchor="middle" {FS} font-size="12" font-weight="700" fill="{INK}">{a}</text>',
         f'<text x="92" y="42" text-anchor="middle" {FS} font-size="12" font-weight="700" fill="{INK}">{b}</text>',
         f'<text x="70" y="58" text-anchor="middle" {FI} font-size="7" font-weight="700" fill="{MUTED}">sus: produsul · jos: factorii</text>']
    ops = [(f"{a} × {b} = {whole}", CYAN_DARK), (f"{b} × {a} = {whole}", CYAN_DARK), (f"{whole} : {b} = {a}", ROSE_D), (f"{whole} : {a} = {b}", ROSE_D)]
    for i, (t, c) in enumerate(ops):
        p.append(f'<rect x="150" y="{4+i*13}" width="96" height="11" rx="3" fill="#FFFFFF" stroke="#E2DCEC" stroke-width="0.8"/>')
        p.append(f'<text x="198" y="{12.4+i*13}" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{c}">{t}</text>')
    for k, line in enumerate(["dacă știi o", "înmulțire, știi", "și 2 împărțiri"]):
        p.append(f'<text x="258" y="{28+k*10}" {FI} font-size="7.2" font-weight="700" fill="{MUTED}">{line}</text>')
    return _svg("0 0 330 62", "19mm", "".join(p))


def shelves_svg() -> str:
    u = 7.2
    p = [f'<text x="4" y="17" {FI} font-size="7.6" font-weight="800" fill="{CYAN_DARK}">Raftul 1</text>',
         f'<rect x="48" y="8" width="{8*u}" height="13" rx="3" fill="{CYAN_PALE}" stroke="{CYAN_DARK}" stroke-width="1.2"/>',
         f'<text x="{48+4*u}" y="18" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{CYAN_DARK}">8</text>',
         f'<text x="4" y="40" {FI} font-size="7.6" font-weight="800" fill="{ROSE_D}">Raftul 2</text>']
    for k in range(3):
        x = 48 + k * 8 * u
        p.append(f'<rect x="{x}" y="31" width="{8*u}" height="13" rx="3" fill="{ROSE_PALE}" stroke="{ROSE}" stroke-width="1.2"/>')
        p.append(f'<text x="{x+4*u}" y="41" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{ROSE_D}">8</text>')
    p.append(f'<text x="{48+12*u}" y="56" text-anchor="middle" {FI} font-size="7.2" font-weight="800" fill="{ROSE_D}">de 3 ori mai multe: 8 × 3 = 24</text>')
    x2 = 48 + 24 * u + 10
    p.append(f'<path d="M {x2} 8 Q {x2+10} 8 {x2+10} 26 Q {x2+10} 44 {x2} 44" fill="none" stroke="{MINT}" stroke-width="1.4"/>')
    p.append(f'<text x="{x2+16}" y="24" {FI} font-size="7.4" font-weight="800" fill="{MINT}">în total:</text>')
    p.append(f'<text x="{x2+16}" y="36" {FS} font-size="11" font-weight="700" fill="{MINT}">8 + 24 = 32</text>')
    return _svg("0 0 340 60", "19mm", "".join(p))


def decision_svg(question: str, yes: tuple[str, str], no: tuple[str, str]) -> str:
    """Testul înlocuirii: o întrebare, două drumuri (DA / NU)."""
    p = [f'<rect x="96" y="4" width="148" height="22" rx="11" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.2"/>',
         f'<text x="170" y="18.5" text-anchor="middle" {FI} font-size="7.2" font-weight="800" fill="{INK}">{question}</text>',
         f'<path d="M 140 26 L 90 44" stroke="{MINT}" stroke-width="1.4"/><path d="M 200 26 L 250 44" stroke="{ROSE}" stroke-width="1.4"/>',
         f'<text x="92" y="32" {FI} font-size="7.4" font-weight="800" fill="{MINT}">DA</text>',
         f'<text x="236" y="32" {FI} font-size="7.4" font-weight="800" fill="{ROSE_D}">NU</text>']
    for x, (form, ex), col, pale in [(20, yes, MINT, MINT_PALE), (180, no, ROSE, ROSE_PALE)]:
        p.append(f'<rect x="{x}" y="44" width="140" height="30" rx="7" fill="{pale}" stroke="{col}" stroke-width="1.2"/>')
        p.append(f'<text x="{x+70}" y="57" text-anchor="middle" {FS} font-size="11" font-weight="700" fill="{INK}">{form}</text>')
        p.append(f'<text x="{x+70}" y="69" text-anchor="middle" {FI} font-size="7" font-weight="600" fill="{MUTED}">{ex}</text>')
    return _svg("0 0 340 78", "24mm", "".join(p))


def in_out_box_svg() -> str:
    p = [f'<rect x="30" y="20" width="60" height="40" rx="4" fill="{HONEY_PALE}" stroke="{HONEY_D}" stroke-width="1.4"/>',
         f'<path d="M 30 20 L 44 8 L 104 8 L 90 20" fill="#FBE3BE" stroke="{HONEY_D}" stroke-width="1.2" stroke-linejoin="round"/>',
         f'<circle cx="60" cy="44" r="9" fill="{CYAN}"/>',
         f'<text x="60" y="74" text-anchor="middle" {FS} font-size="10" font-weight="700" fill="{INK}">într-o cutie</text>',
         f'<rect x="190" y="20" width="60" height="40" rx="4" fill="{HONEY_PALE}" stroke="{HONEY_D}" stroke-width="1.4"/>',
         f'<path d="M 190 20 L 204 8 L 264 8 L 250 20" fill="#FBE3BE" stroke="{HONEY_D}" stroke-width="1.2" stroke-linejoin="round"/>',
         f'<circle cx="292" cy="22" r="9" fill="{ROSE}"/>',
         f'<path d="M 232 36 Q 262 30 280 26" fill="none" stroke="{ROSE}" stroke-width="1.4" stroke-dasharray="3 2"/>',
         f'<polygon points="283,25 276,22 277,30" fill="{ROSE}"/>',
         f'<text x="236" y="74" text-anchor="middle" {FS} font-size="10" font-weight="700" fill="{INK}">dintr-o cutie</text>']
    return _svg("0 0 330 80", "24mm", "".join(p))


def answer_in_text_svg() -> str:
    p = [f'<rect x="4" y="4" width="96" height="22" rx="6" fill="{LAV_PALE}" stroke="{LAV}" stroke-width="1.1"/>',
         f'<text x="52" y="13" text-anchor="middle" {FI} font-size="6.4" font-weight="800" fill="{LAV}">ÎNTREBAREA</text>',
         f'<text x="52" y="22" text-anchor="middle" {FI} font-size="7" font-weight="700" fill="{INK}">Unde trăiește ursul?</text>',
         f'<rect x="120" y="2" width="210" height="58" rx="4" fill="#FFFFFF" stroke="{INK}" stroke-width="0.9"/>',
         f'<text x="128" y="15" {FI} font-size="7" fill="{INK}">Ursul brun este un animal mare.</text>',
         f'<rect x="126" y="21" width="196" height="11" rx="2" fill="#FFE98A"/>',
         f'<text x="128" y="29" {FI} font-size="7" font-weight="700" fill="{INK}">Ursul brun trăiește în pădurile de munte.</text>',
         f'<text x="128" y="43" {FI} font-size="7" fill="{INK}">Iarna doarme în bârlog.</text>',
         f'<text x="128" y="55" {FI} font-size="7" fill="{INK}">Primăvara iese după hrană.</text>',
         f'<path d="M 100 15 Q 112 18 122 26" fill="none" stroke="{HONEY_D}" stroke-width="1.2"/>',
         f'<polygon points="124,28 117,25 121,21" fill="{HONEY_D}"/>',
         f'<text x="52" y="44" text-anchor="middle" {FI} font-size="6.8" font-weight="800" fill="{HONEY_D}">cuvântul-cheie</text>',
         f'<text x="52" y="53" text-anchor="middle" {FI} font-size="6.8" font-weight="800" fill="{HONEY_D}">„trăiește” e în text</text>']
    return _svg("0 0 334 62", "19mm", "".join(p))


def estimate_line_svg() -> str:
    X = lambda v: 20 + (v - 300) / 300 * 290
    p = [f'<line x1="14" y1="34" x2="318" y2="34" stroke="{INK}" stroke-width="1.4"/>']
    for v in (300, 400, 500, 600):
        p.append(f'<line x1="{X(v)}" y1="30" x2="{X(v)}" y2="38" stroke="{MUTED}" stroke-width="1"/>')
        p.append(f'<text x="{X(v)}" y="50" text-anchor="middle" {FI} font-size="7.6" font-weight="700" fill="{MUTED}">{v}</text>')
    p.append(f'<rect x="{X(500)-24}" y="6" width="48" height="14" rx="7" fill="{LAV_PALE}" stroke="{LAV}"/>')
    p.append(f'<text x="{X(500)}" y="16" text-anchor="middle" {FI} font-size="7" font-weight="800" fill="{LAV}">cam 500</text>')
    p.append(f'<line x1="{X(500)}" y1="20" x2="{X(500)}" y2="31" stroke="{LAV}" stroke-width="1" stroke-dasharray="2 1.6"/>')
    p.append(f'<circle cx="{X(393)}" cy="34" r="4.4" fill="{ROSE}"/>')
    p.append(f'<text x="{X(393)}" y="24" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{ROSE_D}">393 ✗ e prea departe</text>')
    p.append(f'<circle cx="{X(493)}" cy="34" r="4.4" fill="{MINT}"/>')
    p.append(f'<text x="{X(493)}" y="60" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{MINT}">493 ✓</text>')
    return _svg("0 0 330 64", "19mm", "".join(p))


def poem_film_html() -> str:
    frames = [("snowflake", "un fulg uriaș"), ("house", "un sat"), ("tree", "derdelușul"), ("star", "seara cu stele")]
    cells = "".join(
        f'<div style="text-align:center; border:1.4pt solid var(--ink); border-radius:1.6mm; padding:1mm 0.6mm; background:#FFFFFF;">'
        f'<div style="font-size:6pt; font-weight:800; color:var(--minte-dark);">versul {i}</div>'
        f'{ic(n, 28) if n == "snowflake" else icon_svg(n, 28)}<div style="font-size:6.8pt; font-weight:600;">{t}</div></div>'
        for i, (n, t) in enumerate(frames, 1))
    return (f'<div class="box-card" style="margin-top:2.4mm; padding:1.8mm 2.2mm;"><div class="tag">Filmul poeziei: un desen în minte pentru fiecare vers</div>'
            f'<div style="display:grid; grid-template-columns:repeat(4, 1fr); gap:1.6mm;">{cells}</div></div>')


def _by_title(pages: list, needle: str) -> dict:
    hits = [p for p in pages if needle in p["title"]]
    if len(hits) != 1:
        raise KeyError(f"Titlu negăsit sau dublu: {needle}")
    return hits[0]


def add_val4(allp: list) -> None:
    def add(title: str, html: str):
        _by_title(allp, title)["body_html"] += html

    # --- matematică
    add("Împărțirea la 2, 3, 4 și 5", _card("12 : 3 = 4: împarți 12 bile în 3 grupe egale", sharing_groups_svg(3, 4)))
    add("Proba și numărul necunoscut (× și :)", _card("Familia de operații (6, 7, 42)", mul_family_svg(6, 7, 42)))
    add("Probleme cu două operații (planul în 3 pași)", _card("Desenează problema: rafturile ca segmente", shelves_svg()))

    # --- română
    add("Alfabetul și ordinea alfabetică", icon_row_html(
        [("bee", "<b>A</b>lbină"), ("banana", "<b>B</b>anană"), ("house", "<b>C</b>asă"), ("flower", "<b>F</b>loare"),
         ("moon", "<b>L</b>ună"), ("cat", "<b>P</b>isică"), ("sun", "<b>S</b>oare"), ("bear", "<b>U</b>rs")], "Fiecare literă are un prieten", 22))
    add("Vocale și consoane", _card("Vocalele (roz) și consoanele (albastru) în „școală”", letter_tiles_svg(["școală"])))
    add("Grupurile de litere (ce, ci, ge, gi, che, chi, ghe, ghi)", icon_row_html(
        [("clock", _hl("ceas", "ce")), ("cherry", _hl("cireșe", "ci")), ("bag", _hl("geantă", "ge")), ("key", _hl("cheie", "che")),
         ("boot", _hl("ghete", "ghe")), ("snowdrop", _hl("ghiocel", "ghi"))], "Grupul de litere, în desen", 24))
    add("Grupuri de sunete uzuale", icon_row_html(
        [("sun", _hl("soare", "oa")), ("flower", _hl("floare", "oa")), ("star", _hl("stea", "ea")), ("rabbit", _hl("iepure", "ie"))], "Grupul de sunete, în desen", 24))
    add("Despărțirea cuvintelor în silabe", syllable_claps_html([("house", ["ca", "să"]), ("car", ["ma", "și", "nă"]), ("book", ["car", "te"])]))
    add("Scrierea corectă cu î și â", icon_row_html([("bread", _hl("pâine", "â")), ("dog", _hl("câine", "â")), ("<span>" + hand_svg(5, 26) + "</span>", _hl("mână", "â"))], "Â în interiorul cuvântului", 26))
    add("Scrierea cu m înainte de p și b", icon_row_html([("umbrella", _hl("umbrelă", "mb")), ("candy", _hl("bomboană", "mb")), ("clock", _hl("timp", "mp"))], "M înainte de p și b", 26))
    add("Scrierea cuvintelor cu litera x", icon_row_html([("taxi", _hl("taxi", "x")), ("bus", _hl("excursie", "x"))], "Se aude „cs”", 26))
    p = _by_title(allp, "Semnele de punctuație II")
    p["body_html"] = put_in_card(p["body_html"], "Linia de dialog", dialog_kids_svg())
    add("Ortograme I: s-a / sa", _card("Testul înlocuirii în 3 secunde", decision_svg("Pot pune „ei” în loc?", ("sa", "cartea sa = cartea ei"), ("s-a", "s-a dus (e o acțiune)"))))
    add("Ortograme II: într-un, dintr-un", _card("Într-o cutie sau dintr-o cutie", in_out_box_svg()))
    p = _by_title(allp, "Cuvinte cu același sens și cu sens opus")
    p["body_html"] = put_in_card(p["body_html"], "Sens opus (Antonime)", opposites_row([("mare_mic", "mare ≠ mic"), ("zi_noapte", "zi ≠ noapte"), ("cald_rece", "cald ≠ rece")]))
    add("Textul informativ: cum găsești răspunsul", _card("Răspunsul se află în text: îl subliniezi", answer_in_text_svg()))

    # --- minte rapidă
    add("Trucuri rapide la tabla înmulțirii", _card("4 × 9: dublezi 9 de două ori", chain_svg(9, [("× 2", 18), ("× 2", 36)])))
    add("Verifică un calcul în 5 secunde", _card("298 + 195: estimarea arată imediat greșeala", estimate_line_svg()))
    add("Cum înveți o poezie de 3 ori mai repede", poem_film_html())
    add("Cum citești fără să pierzi rândul", _card("Degetul merge pe sub rândul pe care îl citești", finger_under_line_svg()))
    p = _by_title(allp, "3 exerciții de 60 de secunde înainte de teme")
    p["body_html"] = icons_into_cards(p["body_html"], [
        f'<div style="display:flex; justify-content:center; gap:0.6mm;">{icon_svg("flower", 24)}{icon_svg("candle", 24)}</div>',
        tile_icon("30 → 0", HONEY_D, HONEY_PALE, 26), ic("eye", 28)])


# ======================================================== a doua trecere (Cristian, 7 dec)
def division_cases_svg() -> str:
    from kids_art_val4 import _kid
    def apples(x, y, n, cols=5):
        return "".join(f'<circle cx="{x+(i%cols)*8}" cy="{y+(i//cols)*8}" r="3.3" fill="{ROSE}" stroke="{ROSE_D}" stroke-width="0.5"/>' for i in range(n))
    p = []
    boxes = [(4, "9 : 1 = 9", "1 copil le ia pe toate"), (88, "9 : 9 = 1", "fiecare ia câte 1"), (172, "0 : 9 = 0", "nimic de împărțit"), (256, "9 : 0", "nu se poate")]
    for x, t, sub in boxes:
        bad = t == "9 : 0"
        p.append(f'<rect x="{x}" y="2" width="80" height="74" rx="6" fill="{ROSE_PALE if bad else "#FFFFFF"}" stroke="{ROSE if bad else "#E2DCEC"}" stroke-width="1"/>')
        p.append(f'<text x="{x+40}" y="14" text-anchor="middle" {FS} font-size="9.5" font-weight="700" fill="{ROSE_D if bad else INK}">{t}</text>')
        p.append(f'<text x="{x+40}" y="72" text-anchor="middle" {FI} font-size="6.4" font-weight="700" fill="{MUTED}">{sub}</text>')
    # 9 : 1
    p.append(apples(16, 22, 9, 5)); p.append(_kid(44, 48, CYAN, r=7))
    # 9 : 9 -> 9 copii mici cu cate un mar
    for i in range(9):
        cx = 96 + (i % 5) * 15; cy = 26 + (i // 5) * 22
        p.append(f'<circle cx="{cx}" cy="{cy}" r="4.6" fill="#FFE0C2" stroke="#D49B6A" stroke-width="0.6"/>')
        p.append(f'<circle cx="{cx}" cy="{cy+9}" r="3" fill="{ROSE}"/>')
    # 0 : 9 -> farfurii goale
    for i in range(9):
        cx = 182 + (i % 5) * 14; cy = 28 + (i // 5) * 20
        p.append(f'<ellipse cx="{cx}" cy="{cy}" rx="5.6" ry="3" fill="#FFFFFF" stroke="{MUTED}" stroke-width="0.9"/>')
    # 9 : 0 -> mere fara copii, X
    p.append(apples(268, 24, 9, 5))
    p.append(f'<line x1="276" y1="44" x2="316" y2="62" stroke="{ROSE}" stroke-width="2.2"/><line x1="316" y1="44" x2="276" y2="62" stroke="{ROSE}" stroke-width="2.2"/>')
    p.append(f'<text x="296" y="66" text-anchor="middle" {FI} font-size="5.6" font-weight="800" fill="{ROSE_D}">0 copii</text>')
    return _svg("0 0 340 78", "24mm", "".join(p))


def division_case_svg(i: int, n: int = 9, formula: bool = False) -> str:
    """Un caz din cele 4, desenat întreg (9 mere / 9 copii se pot număra)."""
    def apple(x, y, r=4.2):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ROSE}" stroke="{ROSE_D}" stroke-width="0.6"/><line x1="{x}" y1="{y-r}" x2="{x+1.2}" y2="{y-r-2.4}" stroke="#7A4F2A" stroke-width="1"/>'
    def head(x, y, r=5.4):
        return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFE0C2" stroke="#D49B6A" stroke-width="0.7"/>'
                f'<circle cx="{x-1.8}" cy="{y-0.4}" r="0.7" fill="{INK}"/><circle cx="{x+1.8}" cy="{y-0.4}" r="0.7" fill="{INK}"/>')
    p = []
    if i == 0:      # 9 : 1 = 9  -> 9 mere merg toate la 1 copil
        for k in range(n):
            p.append(apple(10 + (k % 5) * 11, 10 + (k // 5) * 11))
        p.append(f'<line x1="66" y1="16" x2="92" y2="16" stroke="{MUTED}" stroke-width="1.2"/><polygon points="96,16 89,12 89,20" fill="{MUTED}"/>')
        p.append(head(112, 14, 7))
        p.append(f'<text x="112" y="34" text-anchor="middle" {FI} font-size="6.6" font-weight="800" fill="{INK}">1 copil: {n} mere</text>')
    elif i == 1:    # 9 : 9 = 1  -> 9 copii, fiecare cu 1 mar
        for k in range(n):
            x = 9 + k * (130 / n)
            p.append(head(x, 9))
            p.append(apple(x, 24, 3.4))
        p.append(f'<text x="67" y="38" text-anchor="middle" {FI} font-size="6.6" font-weight="800" fill="{INK}">{n} copii: fiecare 1 măr</text>')
    elif i == 2:    # 0 : 9 = 0  -> 9 copii, farfurii goale
        for k in range(n):
            x = 9 + k * (130 / n)
            p.append(head(x, 9))
            p.append(f'<ellipse cx="{x}" cy="24" rx="5.6" ry="2.6" fill="#FFFFFF" stroke="{MUTED}" stroke-width="0.9"/>')
        p.append(f'<text x="67" y="38" text-anchor="middle" {FI} font-size="6.6" font-weight="800" fill="{INK}">0 mere: fiecare primește 0</text>')
    else:           # 9 : 0  -> 9 mere, niciun copil
        for k in range(n):
            p.append(apple(10 + (k % 5) * 11, 10 + (k // 5) * 11))
        p.append(f'<rect x="78" y="2" width="50" height="26" rx="4" fill="none" stroke="{ROSE}" stroke-width="1" stroke-dasharray="3 2"/>')
        p.append(f'<line x1="84" y1="6" x2="122" y2="24" stroke="{ROSE}" stroke-width="2"/><line x1="122" y1="6" x2="84" y2="24" stroke="{ROSE}" stroke-width="2"/>')
        p.append(f'<text x="103" y="38" text-anchor="middle" {FI} font-size="6.6" font-weight="800" fill="{ROSE_D}">0 copii: nu se poate</text>')
    return f'<svg viewBox="0 0 134 42" width="100%" style="display:block; max-height:12mm; margin:0.8mm 0;">{"".join(p)}</svg>'


def insert_after_each(body: str, marker_regex: str, items: list[str]) -> str:
    ms = list(re.finditer(marker_regex, body))
    if len(ms) != len(items):
        raise ValueError(f"Am găsit {len(ms)} locuri, aștept {len(items)}")
    for m, it in reversed(list(zip(ms, items))):
        body = body[:m.end()] + it + body[m.end():]
    return body


def icons_into_cards(body: str, icons: list[str]) -> str:
    """Pune câte o iconiță sus în fiecare cartonaș existent, în loc să facă un cartonaș nou care repetă aceleași noțiuni."""
    return insert_after_each(body, r'<div class="box-card"[^>]*>', [f'<div style="text-align:center; margin-bottom:1mm;">{i}</div>' for i in icons])


def put_in_card(body: str, tag_text: str, inner: str) -> str:
    """Pune desenul la finalul cartonașului care are titlul tag_text (în loc de un cartonaș nou)."""
    i = body.find(tag_text)
    if i == -1:
        raise ValueError(f"Nu găsesc cartonașul „{tag_text}”")
    start = body.rfind('<div class="box-card"', 0, i)
    depth, j = 0, start
    while True:
        o = body.find("<div", j)
        c = body.find("</div>", j)
        if o != -1 and o < c:
            depth += 1
            j = o + 4
        else:
            depth -= 1
            if depth == 0:
                return body[:c] + inner + body[c:]
            j = c + 6


def opposites_row(pairs) -> str:
    from kids_art_svg import opposite_pair_svg
    return ('<div style="display:grid; grid-template-columns:repeat(3, 1fr); gap:1mm; margin-top:1.2mm;">'
            + "".join(f'<div style="text-align:center;">{opposite_pair_svg(k).replace(chr(119)+"idth=\"104\" height=\"37\"", "width=\"100%\" height=\"30\"")}<div style="font-size:6.8pt; font-weight:700;">{t}</div></div>' for k, t in pairs)
            + '</div>')


def add_pass2(allp: list) -> None:
    from clasa1_val4 import keywords_basket_svg
    def add(title, html):
        _by_title(allp, title)["body_html"] += html
    add("Cuvinte-cheie la adunare și scădere", _card("Ce intră în coș se adună, ce iese se scade", keywords_basket_svg()))
    p = _by_title(allp, "Cazuri speciale la împărțire")
    p["body_html"] = insert_after_each(p["body_html"], r'<div class="big"[^>]*>[^<]*(?:<[^/][^>]*>[^<]*</[^>]+>)*[^<]*</div>', [division_case_svg(i) for i in range(4)])
    add("Ortograme III: ne-a / nea", _card("Testul pentru i-a / ia", decision_svg("Înseamnă „a lua” sau „uite”?", ("ia", "Ia ghiozdanul! · Ia privește!"), ("i-a", "Elena i-a oferit o floare."))))
