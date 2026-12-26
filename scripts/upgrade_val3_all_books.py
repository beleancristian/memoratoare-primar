"""Apply Valul 3 visual upgrades across all 5 books (Pregatitoare -> Clasa a IV-a)."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent


def ensure_import(path: Path, import_line: str, check_token: str):
    txt = path.read_text(encoding="utf-8")
    if check_token not in txt:
        lines = txt.splitlines()
        ins = 0
        for i, l in enumerate(lines):
            if l.startswith("from ") or l.startswith("import "):
                ins = i + 1
        lines.insert(ins, import_line)
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def set_body(path: Path, title_substr: str, body_expr: str):
    cur = path.read_text(encoding="utf-8")
    idx = cur.find(title_substr)
    if idx == -1:
        print(f"  MISS title in {path.name}: {title_substr}")
        return
    m = re.search(r'"body_html":\s*f?"""[\s\S]*?"""', cur[idx:])
    if not m:
        print(f"  MISS body in {path.name}: {title_substr}")
        return
    s, e = idx + m.start(), idx + m.end()
    path.write_text(cur[:s] + f'"body_html": {body_expr}' + cur[e:], encoding="utf-8")
    print(f"  [OK] {path.name}: {title_substr}")


# =============================================================================
# 1. CLASA PREGATITOARE (+4 pagini Picture-Book -> ~72% SVG)
# =============================================================================
CP = BASE / "build_pregatitoare_ro.py"
ensure_import(
    CP,
    "from visuals_svg import (sound_position_train_svg, punctuation_bubbles_svg, pencil_grip_svg)",
    "pencil_grip_svg",
)

set_body(CP, "Vocalele: sunetele pe care le poți cânta", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:18pt; color:var(--ro);">A</span>{icon_svg("bee", 26)}</div><p class="desc">Albină</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:18pt; color:var(--ro);">Ă</span>{icon_svg("apple", 26)}</div><p class="desc">Măr</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:18pt; color:var(--ro);">E</span>{icon_svg("elephant", 26)}</div><p class="desc">Elefant</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:18pt; color:var(--mate);">I</span>{icon_svg("heart", 26)}</div><p class="desc">Inimă</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:18pt; color:var(--mate);">O</span>{icon_svg("glasses", 26)}</div><p class="desc">Ochelari</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:18pt; color:var(--minte);">U</span>{icon_svg("bear", 26)}</div><p class="desc">Urs · și <strong>Î / Â</strong></p></div>
        </div>
        """''')

set_body(CP, "Sunetul la început, mijloc și sfârșit", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;">
            <div class="tag">La început</div>
            {icon_svg("apple", 28)}
            <p class="desc"><strong><span style="color:var(--ro);">M</span>ăr</strong></p>
            {sound_position_train_svg(("M", "ă", "r"), 0)}
          </div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">
            <div class="tag">În mijloc</div>
            {icon_svg("house", 28)}
            <p class="desc"><strong>cǎ<span style="color:var(--ro);">m</span>ilă</strong></p>
            {sound_position_train_svg(("că", "m", "ilă"), 1)}
          </div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">
            <div class="tag">La sfârșit</div>
            {icon_svg("tree", 28)}
            <p class="desc"><strong>po<span style="color:var(--ro);">m</span></strong></p>
            {sound_position_train_svg(("p", "o", "m"), 2)}
          </div>
        </div>
        """''')

set_body(CP, "Semnele din povești: .  ?  !", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Fiecare semn îți spune CU CE VOCE să citești propoziția!</div>
          {punctuation_bubbles_svg()}
        </div>
        """''')

set_body(CP, "Cum ții creionul și cum stai la birou", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Verificare rapidă în 3 secunde înainte de scris</div>
          {pencil_grip_svg()}
        </div>
        """''')

# =============================================================================
# 2. CLASA I (+3 pagini: Semne .?!, Biletul, Invitatia)
# =============================================================================
C1 = BASE / "build_clasa1_ro.py"
ensure_import(C1, "from visuals_svg import (punctuation_bubbles_svg, functional_card_svg)", "punctuation_bubbles_svg")

set_body(C1, "Semnele de punctuație: .  ?  !", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Cele 3 semne de la sfârșitul propoziției</div>
          {punctuation_bubbles_svg()}
        </div>
        <div class="box-card" style="padding:1.4mm 2mm; text-align:center;">
          <p class="desc">După <strong>.</strong> , <strong>?</strong> sau <strong>!</strong>, următoarea propoziție începe ÎNTOTDEAUNA cu <strong>literă mare</strong>!</p>
        </div>
        """''')

set_body(C1, "Biletul și felicitarea scurtă", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Model vizual de bilet / felicitare (4 părți esențiale)</div>
          {functional_card_svg("bilet")}
        </div>
        <div class="box-card" style="padding:1.4mm 2mm; text-align:center;">
          <p class="desc"><strong>Biletul</strong> anunță scurt ceva („Am plecat la parc”). <strong>Felicitarea</strong> urează ceva frumos de ziua cuiva sau de sărbători.</p>
        </div>
        """''')

set_body(C1, "Invitația (cum inviți pe cineva la un eveniment)", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Ce nu trebuie să lipsească niciodată dintr-o invitație</div>
          {functional_card_svg("bilet")}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div class="tag">CE?</div><p class="desc">Evenimentul (ziua mea, serbare)</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div class="tag">CÂND?</div><p class="desc">Ziua, data și ora exactă</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div class="tag">UNDE?</div><p class="desc">Locul + cine invită</p></div>
        </div>
        """''')

# =============================================================================
# 3. CLASA A II-A (+12 pagini: toate 9 tablele x2..x10 + narativ + liric + afis)
# =============================================================================
C2M2 = BASE / "clasa2_ro" / "mate_2.py"
ensure_import(C2M2, "from visuals_svg import mult_table_visual_svg", "mult_table_visual_svg")
c2m2_txt = C2M2.read_text(encoding="utf-8")
if "mult_table_visual_svg(n)" not in c2m2_txt:
    c2m2_txt = c2m2_txt.replace(
        '<div class="mult-layout">',
        '<div class="box-card" style="padding:1.2mm 1.8mm; margin-bottom:1.2mm;">{mult_table_visual_svg(n)}</div>\n        <div class="mult-layout">',
        1,
    )
    C2M2.write_text(c2m2_txt, encoding="utf-8")
    print("  [OK] clasa2_ro/mate_2.py: upgraded ALL 9 multiplication tables (x2..x10)!")

C2RO = BASE / "clasa2_ro" / "romana.py"
ensure_import(
    C2RO,
    "from visuals_svg import (story_mountain_svg, poem_anatomy_svg, functional_card_svg)",
    "story_mountain_svg",
)

set_body(C2RO, "Textul narativ (povestirea)", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Muntele poveștii (firul oricărei povestiri)</div>
          {story_mountain_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Elementele textului</div><p class="desc"><strong>Titlu · Autor · Personaje</strong> (cine participă) · <strong>Loc &amp; Timp</strong>.</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Cum povestești</div><p class="desc">Respectă ordinea întâmplărilor: <strong>început → cuprins → încheiere</strong>.</p></div>
        </div>
        """''')

set_body(C2RO, "Textul liric (poezia): vers, strofă, rimă", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Anatomia unei strofe (exemplu: Mihai Eminescu)</div>
          {poem_anatomy_svg()}
        </div>
        <div class="box-card" style="padding:1.3mm 2mm; text-align:center;">
          <p class="desc">Poezia exprimă <strong>emoții, sentimente și tablouri din natură</strong>, cu muzicalitate și ritm.</p>
        </div>
        """''')

set_body(C2RO, "Biletul, felicitarea și afișul", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Model vizual de afiș (informează publicul dintr-o privire)</div>
          {functional_card_svg("afis")}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Biletul</div><p class="desc">Dată + adresare + mesaj scurt + semnătură.</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Felicitarea</div><p class="desc">Urare caldă de ziua cuiva sau de sărbători + semnătură.</p></div>
        </div>
        """''')

# =============================================================================
# 4. CLASA A III-A (+7 pagini: cifre romane, reducere unitate, perimetru triunghi, narativ, compunere, scrisoare, afis)
# =============================================================================
C3M = BASE / "clasa3_ro" / "mate.py"
ensure_import(
    C3M,
    "from visuals_svg import (roman_numerals_svg, unit_reduction_svg, triangle_perimeter_svg)",
    "roman_numerals_svg",
)

set_body(C3M, "Cifrele romane: I, V, X, L, C", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Cele 5 cifre romane din clasa a III-a și regula stânga / dreapta</div>
          {roman_numerals_svg(full=False)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Exemple frecvente</div><p class="desc"><strong>IV</strong>=4 · <strong>IX</strong>=9 · <strong>XIV</strong>=14 · <strong>XIX</strong>=19 · <strong>XL</strong>=40 · <strong>XC</strong>=90</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Regula de 3</div><p class="desc">I, X, C se pot repeta de cel mult <strong>3 ori la rând</strong> (XXX = 30).</p></div>
        </div>
        """''')

set_body(C3M, "Metoda reducerii la unitate", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Drumul obligatoriu în 2 pași: întâi afli pentru 1 BUCATĂ!</div>
          {unit_reduction_svg(with_motion=False)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Pasul 1 (Împărțire)</div><p class="desc">28 : 4 = <strong>7 lei</strong> (cât costă 1 singur caiet).</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Pasul 2 (Înmulțire)</div><p class="desc">7 × 7 = <strong>49 lei</strong> (cât costă 7 caiete).</p></div>
        </div>
        """''')

set_body(C3M, "Perimetrul triunghiului și aflarea unei laturi", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Perimetrul triunghiului = suma celor 3 laturi</div>
          {triangle_perimeter_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Află latura pătratului (P = 36 m)</div><p class="desc">l = 36 : 4 = <strong>9 m</strong> (toate 4 laturile sunt egale!)</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Află o latură la dreptunghi</div><p class="desc">Calculezi <strong>P : 2 = L + l</strong>, apoi scazi latura cunoscută.</p></div>
        </div>
        """''')

C3R = BASE / "clasa3_ro" / "romana.py"
ensure_import(
    C3R,
    "from visuals_svg import (story_mountain_svg, poem_anatomy_svg, functional_card_svg)",
    "story_mountain_svg",
)

set_body(C3R, "Textul narativ: momentele și elementele", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Muntele acțiunii în textul narativ</div>
          {story_mountain_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Întrebări-cheie</div><p class="desc"><strong>Cine?</strong> (personaje) · <strong>Unde? Când?</strong> (decor) · <strong>Ce s-a întâmplat?</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Firul logic</div><p class="desc">Fiecare fragment aduce o <strong>idee principală</strong> nouă.</p></div>
        </div>
        """''')

set_body(C3R, "Compunerea narativă (cele 3 părți)", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Structura unei compuneri reușite (3 părți = 3+ alineate!)</div>
          {story_mountain_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">1. Introducere</div><p class="desc">Timpul, locul, personajele (2-3 propoziții).</p></div>
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">2. Cuprins</div><p class="desc">Întâmplarea pas cu pas + un scurt dialog.</p></div>
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">3. Încheiere</div><p class="desc">Sfârșitul + ce ai simțit / învățat.</p></div>
        </div>
        """''')

set_body(C3R, "Scrisoarea, cartea poștală și invitația", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Machetă vizuală: data, formula de adresare, conținutul, semnătura</div>
          {functional_card_svg("bilet")}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Scrisoarea</div><p class="desc">Mai lungă, pusă în plic (cu <strong>expeditor</strong> și <strong>destinatar</strong>).</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Invitația</div><p class="desc">Spune clar <strong>ce, când, unde</strong> și cine te așteaptă.</p></div>
        </div>
        """''')

set_body(C3R, "Jurnalul și afișul", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Model vizual de afiș (structură clară, vizibilă de departe)</div>
          {functional_card_svg("afis")}
        </div>
        <div class="box-card" style="padding:1.4mm 2mm;">
          <div class="tag">Fila de jurnal</div>
          <p class="desc">Începe mereu cu <strong>data</strong> (<em>Dragă jurnalule,</em>), povestește la <strong>persoana I („eu”)</strong> fapte și emoții reale.</p>
        </div>
        """''')

# =============================================================================
# 5. CLASA A IV-A (+10 pagini: cifre romane, fig. I, comparatie, unitate+miscare, media, narativ, liric, compunere, scrisoare, afis, harta mentala)
# =============================================================================
C4M = BASE / "clasa4_ro" / "mate.py"
ensure_import(
    C4M,
    "from visuals_svg import (roman_numerals_svg, figurative_ratio_svg, comparison_method_svg, unit_reduction_svg, arithmetic_mean_svg)",
    "arithmetic_mean_svg",
)

set_body(C4M, "Toate cifrele romane (I, V, X, L, C, D, M)", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Toate cele 7 simboluri romane + regula scăderii / adunării</div>
          {roman_numerals_svg(full=True)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Scăderi permise</div><p class="desc"><strong>IV</strong>(4) · <strong>IX</strong>(9) · <strong>XL</strong>(40) · <strong>XC</strong>(90) · <strong>CD</strong>(400) · <strong>CM</strong>(900)</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Anul nostru</div><p class="desc"><strong>2026 = MMXXVI</strong> (2000 + 20 + 6)</p></div>
        </div>
        """''')

set_body(C4M, "Metoda figurativă I: Suma / Diferența și raportul", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Diferența = 27, unul e de 4 ori mai mare decât celălalt</div>
          {figurative_ratio_svg(mult=4, diff="27")}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">La SUMĂ (k + 1 segmente)</div><p class="desc">Împarți suma la <strong>k + 1</strong> (nu uita segmentul primului număr!).</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">La DIFERENȚĂ (k - 1 segmente)</div><p class="desc">27 : (4 - 1) = <strong>9</strong> (Nr. 1) → Nr. 2 = 9 × 4 = <strong>36</strong> (36-9=27 ✓)</p></div>
        </div>
        """''')

set_body(C4M, "Metoda comparației (eliminarea unei mărimi)", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Elimini mărimea identică și rămâi cu o singură necunoscută!</div>
          {comparison_method_svg()}
        </div>
        <div class="box-card" style="padding:1.3mm 2mm; text-align:center;">
          <p class="desc">Apoi înlocuiești 1 pară = 5 lei în rândul 1: 3 mere + 10 lei = 22 lei → 3 mere = 12 lei → <strong>1 măr = 4 lei ✓</strong></p>
        </div>
        """''')

set_body(C4M, "Reducerea la unitate și probleme de mișcare", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Reducerea la 1 unitate (stânga) + Triunghiul mișcării D = V × T (dreapta)</div>
          {unit_reduction_svg(with_motion=True)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Formule din triunghi</div><p class="desc"><strong>D = V × T</strong> &nbsp;·&nbsp; <strong>V = D : T</strong> &nbsp;·&nbsp; <strong>T = D : V</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Exemplu rapid</div><p class="desc">240 km în 4 ore → V = 240 : 4 = <strong>60 km/h</strong></p></div>
        </div>
        """''')

set_body(C4M, "Media aritmetică (intuitiv)", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Media = împarți suma în părți EGALE (nivelezi coloanele!)</div>
          {arithmetic_mean_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Formula</div><p class="desc"><strong>Media = (Suma numerelor) : (Câte numere sunt)</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Verificare de bun-simț</div><p class="desc">Media e mereu <strong>între cel mai mic și cel mai mare număr</strong>!</p></div>
        </div>
        """''')

C4R = BASE / "clasa4_ro" / "romana.py"
ensure_import(
    C4R,
    "from visuals_svg import (story_mountain_svg, poem_anatomy_svg, functional_card_svg)",
    "story_mountain_svg",
)

set_body(C4R, "Textul narativ: planul de idei și rezumatul", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Firul acțiunii → planul de idei → rezumatul</div>
          {story_mountain_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Planul de idei</div><p class="desc">1 propoziție scurtă pentru fiecare fragment important.</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Rezumatul</div><p class="desc">Doar faptele esențiale, <strong>la persoana a III-a, fără dialog copiat</strong>.</p></div>
        </div>
        """''')

set_body(C4R, "Textul liric: comparația și personificarea", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Elementele poeziei (vers, strofă, rimă)</div>
          {poem_anatomy_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Comparația (cu „ca / precum”)</div><p class="desc">Alătură 2 lucruri asemănătoare: <em>„albă <strong>ca</strong> zăpada”</em>.</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Personificarea</div><p class="desc">Dă însușiri omenești naturii: <em>„vântul <strong>șoptește</strong>”</em>.</p></div>
        </div>
        """''')

set_body(C4R, "Compunerea narativă (structură și expresivitate)", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Arhitectura compunerii de nota 10 (EN IV)</div>
          {story_mountain_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Checklist structură</div><p class="desc">Titlu sugestiv · 3 părți cu alineate · minim 1 dialog scurt.</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Expresivitate</div><p class="desc">Folosește <strong>2-3 expresii frumoase</strong> (comparații, adjective vii).</p></div>
        </div>
        """''')

set_body(C4R, "Scrisoarea, e-mailul și invitația", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Structura standard de mesaj adresat (scrisoare / invitație / e-mail)</div>
          {functional_card_svg("bilet")}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">E-mailul</div><p class="desc"><strong>Către</strong> (adresa) · <strong>Subiect</strong> scurt · Salut · Mesaj · Semnătură.</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Scrisoarea</div><p class="desc">Localitatea + data sus în dreapta, formulă de adresare cu virgulă.</p></div>
        </div>
        """''')

set_body(C4R, "Jurnalul, afișul și fluturașul informativ", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Machetă vizuală de afiș / fluturaș informativ</div>
          {functional_card_svg("afis")}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Jurnalul</div><p class="desc">Dată + relatare sinceră la pers. I (fapte + gânduri proprii).</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Fluturașul</div><p class="desc">Afiș mic de mână: informații clare (Ce, Când, Unde, Contact).</p></div>
        </div>
        """''')

C4MR = BASE / "clasa4_ro" / "minte.py"
ensure_import(C4MR, "from visuals_svg import mind_map_svg", "mind_map_svg")

set_body(C4MR, "Harta mentală pentru Istorie și Geografie", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">O lecție întreagă pe o singură pagină (4 ramuri colorate!)</div>
          {mind_map_svg()}
        </div>
        <div class="box-card" style="padding:1.3mm 2mm; text-align:center;">
          <p class="desc"><strong>Regula de aur:</strong> pui doar <strong>cuvinte-cheie</strong> pe ramuri (nu propoziții lungi) și 4 culori diferite - creierul reține poza!</p>
        </div>
        """''')

print("Done applying Valul 3 across ALL 5 books!")
