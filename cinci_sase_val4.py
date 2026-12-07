"""Valul 4 vizual - caietul de 5-6 ani (8 dec 2026). Copilul încă nu citește: desenul spune pagina.
Regulile din planul seriei: noțiunea, fără repetări (desenul intră în cartonaș), desene întregi, fără degete pe obiecte.
Se aplică din build_5_6_ani_ro.py prin add_val4(), fără să schimbe textul paginilor.
"""
import re
from kids_art_svg import (icon_svg, hand_svg, clap_svg, CYAN, CYAN_PALE, CYAN_DARK, ROSE, ROSE_PALE,
                          LAV, LAV_PALE, HONEY, HONEY_PALE, MINT, MINT_PALE, INK, MUTED)
from visuals_svg import pencil_grip_svg, friendly_2d_svg
from kids_art_val4 import _kid, _svg_inline, ear_svg, check_svg, magnifier_svg, hidden_object_svg, icons_over_cards
from clasa1_val4 import FI, FS, ROSE_D, HONEY_D, _card, _svg, ic, tile_icon
from clasa2_val4 import put_in_card, insert_after_each


def teen_svg() -> str:
    p = [f'<rect x="6" y="6" width="96" height="40" rx="4" fill="#FFFFFF" stroke="{CYAN_DARK}" stroke-width="1.4"/>',
         f'<line x1="6" y1="26" x2="102" y2="26" stroke="{CYAN_DARK}" stroke-width="0.8"/>']
    for k in range(1, 5):
        p.append(f'<line x1="{6+k*19.2}" y1="6" x2="{6+k*19.2}" y2="46" stroke="{CYAN_DARK}" stroke-width="0.8"/>')
    for k in range(10):
        p.append(f'<circle cx="{15.6+(k%5)*19.2}" cy="{16+(k//5)*20}" r="6.4" fill="{CYAN}"/>')
    for k in range(3):
        p.append(f'<circle cx="{126+k*18}" cy="26" r="6.4" fill="{ROSE}"/>')
    p.append(f'<text x="54" y="60" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{CYAN_DARK}">10</text>')
    p.append(f'<text x="144" y="60" text-anchor="middle" {FI} font-size="8" font-weight="800" fill="{ROSE_D}">3</text>')
    p.append(f'<text x="190" y="32" {FS} font-size="16" font-weight="700" fill="{INK}">= 13</text>')
    return _svg("0 0 250 64", "17mm", "".join(p))


def mini_pencil(size: int = 18) -> str:
    return (f'<svg viewBox="0 0 48 48" width="{size}" height="{size}" style="display:block; margin:0 auto;">'
            f'<g transform="rotate(-40 24 24)"><rect x="8" y="19" width="26" height="10" fill="{HONEY}" stroke="{HONEY_D}" stroke-width="1.2"/>'
            f'<polygon points="34,19 44,24 34,29" fill="#F3D9B1" stroke="#B9895A" stroke-width="1"/><polygon points="41,22.5 44,24 41,25.5" fill="{INK}"/>'
            f'<rect x="4" y="19" width="5" height="10" rx="1.5" fill="#F4A6BF"/></g></svg>')


def _icon_cell(svg: str) -> str:
    return f'<span style="display:inline-block; width:9mm; flex:0 0 9mm; margin:0 1mm;">{svg}</span>'


def icons_in_checklist(body: str, icons: list[str]) -> str:
    return insert_after_each(body, r'<div class="chk-box"[^>]*></div>', [_icon_cell(i) for i in icons])


def letter_friends_html() -> str:
    items = [("A", "bee", "albină"), ("B", "banana", "banană"), ("C", "house", "casă"), ("F", "flower", "floare"),
             ("L", "moon", "lună"), ("P", "cat", "pisică"), ("S", "sun", "soare"), ("U", "bear", "urs")]
    cells = "".join(f'<div style="text-align:center;"><div style="font-family:Fraunces,serif; font-size:12pt; font-weight:700; color:var(--ro);">{L}</div>'
                    f'{icon_svg(n, 24)}<div style="font-size:6.6pt; font-weight:700; color:var(--ink-soft);">{w}</div></div>' for L, n, w in items)
    return (f'<div style="border-top:0.6pt dashed var(--line); margin-top:2mm; padding-top:1.6mm;">'
            f'<div style="font-size:6.3pt; font-weight:700; letter-spacing:0.1em; text-transform:uppercase; color:var(--ro-dark); margin-bottom:0.8mm;">Fiecare literă are un prieten</div>'
            f'<div style="display:grid; grid-template-columns:repeat(8, 1fr); gap:1mm;">{cells}</div></div>')


def _by_title(pages: list, needle: str) -> dict:
    hits = [p for p in pages if needle in p["title"]]
    if len(hits) != 1:
        raise KeyError(f"Titlu negăsit sau dublu: {needle}")
    return hits[0]


def add_val4(allp: list) -> None:
    def pg(t):
        return _by_title(allp, t)

    p = pg("Primele numere mari: 11-20")
    p["body_html"] = put_in_card(p["body_html"], "De la 11 la 20", f'<div style="margin-top:2mm;">{teen_svg()}</div>')

    p = pg("Literele mari de tipar")
    p["body_html"] = put_in_card(p["body_html"], 'class="v">Ă Â', letter_friends_html())

    p = pg("Povestirea în 3 pași")
    p["body_html"] = icons_over_cards(p["body_html"], [
        f'<div style="display:flex; justify-content:center; gap:1mm;">{icon_svg("bear", 28)}{icon_svg("tree", 28)}</div>',
        ic("key", 30), f'<div style="display:flex; justify-content:center; gap:1mm;">{icon_svg("house", 28)}{icon_svg("heart", 28)}</div>'])

    p = pg("Cuvintele magice și ascultatul")
    faces = [(CYAN, "#F2C14E"), (LAV, "#7A4F2A"), (MINT, "#3A2A1E"), (ROSE, "#C46A2B")]
    p["body_html"] = icons_over_cards(p["body_html"], [_svg_inline("0 0 30 36", 26, 30, _kid(15, 12, c, hair=h, r=8, mouth_open=True)) for c, h in faces])

    p = pg("Ritualul de seară")
    p["body_html"] = icons_over_cards(p["body_html"], [icon_svg("heart", 30), _svg_inline("0 0 30 36", 26, 30, _kid(15, 12, HONEY, r=8)),
                                                       tile_icon("?", LAV, LAV_PALE, 26)])

    p = pg("Jocuri de 1 minut pentru memoria vizuală")
    p["body_html"] = icons_over_cards(p["body_html"], [hidden_object_svg(110, 40), ic("bag", 30), icon_svg("book", 30)])

    p = pg("Jocuri de atenție și răbdare")
    p["body_html"] = icons_over_cards(p["body_html"], [tile_icon("STOP", ROSE_D, ROSE_PALE, 26), magnifier_svg(32), tile_icon("↑ ↓", CYAN_DARK, CYAN_PALE, 26)])

    pg("Priza creionului și postura la masă")["body_html"] += _card("Cum ține creionul și cum stă la masă", pencil_grip_svg())

    p = pg("Micul independent")
    p["body_html"] = icons_in_checklist(p["body_html"], [mini_pencil(28), ic("backpack", 28), ear_svg(28), icon_svg("star", 28),
                                                         icon_svg("heart", 28), hand_svg(5, 28)])

    p = pg("Harta micului explorator")
    p["body_html"] = icons_in_checklist(p["body_html"], [
        tile_icon("10", CYAN_DARK, CYAN_PALE, 20), tile_icon("A", ROSE_D, ROSE_PALE, 20), hand_svg(5, 28), clap_svg(28),
        ic("clock", 28), icon_svg("moon", 28), friendly_2d_svg("triunghi", 24), mini_pencil(28)])
