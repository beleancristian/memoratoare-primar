"""Upgrade Clasa III and Clasa IV (plus Clasa II Order of Ops) with Valul 1 + Valul 2 SVG diagrams."""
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


# Fix Clasa II "Ordinea efectuării operațiilor" (check mate_1, mate_2, mate_3)
for fn in ("mate_1.py", "mate_2.py", "mate_3.py"):
    p = BASE / "clasa2_ro" / fn
    if "Ordinea efectuării operațiilor" in p.read_text(encoding="utf-8"):
        ensure_import(p, "from visuals_svg import order_of_ops_stairs_svg", "order_of_ops_stairs_svg")
        set_body(p, "Ordinea efectuării operațiilor", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Treptele priorității (de sus în jos!)</div>
          {order_of_ops_stairs_svg(with_brackets=False)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Fără paranteze</div><p class="desc">20 + <strong>3 × 4</strong> = 20 + 12 = <strong>32</strong><br>(întâi înmulțirea!)</p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Cu paranteze</div><p class="desc"><strong>(20 + 3)</strong> × 2 = 23 × 2 = <strong>46</strong><br>(întâi paranteza!)</p></div>
        </div>
        """''')

# =============================================================================
# CLASA A III-A
# =============================================================================
C3M = BASE / "clasa3_ro" / "mate.py"
ensure_import(
    C3M,
    "from visuals_svg import (order_of_ops_stairs_svg, figurative_sum_diff_svg, fraction_pie_svg, "
    "fraction_compare_bars_svg, coord_grid_svg, quadrilaterals_svg, unit_stairs_svg, "
    "balance_scale_svg, banknotes_svg, bar_chart_svg, CYAN, ROSE, LAV, MINT)",
    "order_of_ops_stairs_svg",
)
ensure_import(C3M, "from kids_art_svg import three_glasses_svg", "three_glasses_svg")

set_body(C3M, "Ordinea operațiilor fără paranteze", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Regula treptelor: întâi × și :, apoi + și -</div>
          {order_of_ops_stairs_svg(with_brackets=False)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.5mm 2mm;"><div class="tag">Exemplu: 40 - 6 × 5 + 12 : 3</div><p class="desc">= 40 - <strong>30</strong> + <strong>4</strong> = 10 + 4 = <strong>14</strong></p></div>
          <div class="box-card" style="padding:1.5mm 2mm;"><div class="tag">Același ordin (stânga → dreapta)</div><p class="desc">24 : 4 × 3 = <strong>6</strong> × 3 = <strong>18</strong></p></div>
        </div>
        """''')

set_body(C3M, "Ordinea operațiilor cu paranteze rotunde", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Paranteza rotundă ( ) are mereu PRIMUL loc!</div>
          {order_of_ops_stairs_svg(with_brackets=False)}
        </div>
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Exemplu pas cu pas: 100 - (12 + 8 × 4) : 2</div>
          <p class="desc">1. În paranteză, întâi ×: <strong>8 × 4 = 32</strong> → (12 + 32) = <strong>44</strong><br>
          2. Împărțirea: <strong>44 : 2 = 22</strong> → 3. Scăderea: 100 - 22 = <strong>78</strong></p>
        </div>
        """''')

set_body(C3M, "Metoda figurativă II: Suma și diferența", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Desenul cu segmente: Suma = 30, Diferența = 6</div>
          {figurative_sum_diff_svg("Nr. 1", "Nr. 2", "6", "30")}
        </div>
        <div class="grid-3">
          <div class="box-card" style="padding:1.5mm 1.8mm;"><div class="tag">1. Egalăm părțile</div><p class="desc">30 - 6 = <strong>24</strong><br>(2 segmente egale)</p></div>
          <div class="box-card" style="padding:1.5mm 1.8mm;"><div class="tag">2. Numărul mic</div><p class="desc">24 : 2 = <strong>12</strong></p></div>
          <div class="box-card" style="padding:1.5mm 1.8mm;"><div class="tag">3. Numărul mare</div><p class="desc">12 + 6 = <strong>18</strong><br>(12+18=30 ✓)</p></div>
        </div>
        """''')

set_body(C3M, "Fracții: numărător, numitor, citire", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.6mm;">{fraction_pie_svg(1, 2, 54, CYAN)}<div class="tag" style="margin-top:0.5mm;">1/2 · o doime</div><p class="desc">1 felie din 2 egale</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;">{fraction_pie_svg(1, 4, 54, ROSE)}<div class="tag" style="margin-top:0.5mm;">1/4 · un sfert</div><p class="desc">1 felie din 4 egale</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;">{fraction_pie_svg(3, 8, 54, LAV)}<div class="tag" style="margin-top:0.5mm;">3/8 · trei optimi</div><p class="desc">3 luate / 8 totale</p></div>
        </div>
        <div class="box-card" style="text-align:center; padding:1.4mm;">
          <p class="desc"><strong>Sus = NUMĂRĂTOR</strong> (câte felii ai luat) &nbsp;·&nbsp; <strong>Jos = NUMITOR</strong> (în câte felii egale ai tăiat întregul)</p>
        </div>
        """''')

set_body(C3M, "Fracții subunitare și echiunitare", '''f"""
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">Subunitară (mai mică decât 1)</div>
            <div style="display:flex; justify-content:center; gap:4mm; margin:1mm 0;">{fraction_pie_svg(3, 5, 56, CYAN)}{fraction_pie_svg(2, 6, 56, LAV)}</div>
            <p class="desc"><strong>3/5 &lt; 1</strong> · <strong>2/6 &lt; 1</strong><br>Sus &lt; Jos (ai luat doar o parte)</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">Echiunitară (egală cu 1 întreg)</div>
            <div style="display:flex; justify-content:center; gap:4mm; margin:1mm 0;">{fraction_pie_svg(4, 4, 56, ROSE)}{fraction_pie_svg(6, 6, 56, MINT)}</div>
            <p class="desc"><strong>4/4 = 1</strong> · <strong>6/6 = 1</strong><br>Sus = Jos (ai luat tot întregul!)</p>
          </div>
        </div>
        """''')

set_body(C3M, "Compararea fracțiilor", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Comparare vizuală pe benzi egale</div>
          {fraction_compare_bars_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">1. Același numitor (jos la fel)</div><p class="desc">Mai mare e cea cu sus mai mare: <strong>3/8 &lt; 5/8</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">2. Același numărător (sus la fel)</div><p class="desc">Jos mai mic = felii mai mari: <strong>1/2 &gt; 1/4</strong></p></div>
        </div>
        """''')

set_body(C3M, "Localizarea pe rețea (coordonate simple)", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Cum citești adresa unei căsuțe (întâi litera, apoi cifra!)</div>
          {coord_grid_svg()}
        </div>
        <div class="box-card" style="padding:1.4mm 2mm; text-align:center;">
          <p class="desc">Ca la șah sau „Avioane”: cobori pe coloana literei (A-D) și te oprești la rândul cifrei (1-3).</p>
        </div>
        """''')

set_body(C3M, "Poligoane, cercul și axa de simetrie", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Patrulaterele principale (4 laturi)</div>
          {quadrilaterals_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Pătrat / Dreptunghi</div><p class="desc">4 unghiuri drepte<br>Axe: 4 (pătrat), 2 (drept.)</p></div>
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Triunghi</div><p class="desc">3 laturi, 3 vârfuri<br>Axe: 0, 1 sau 3</p></div>
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Cerc (NU e poligon)</div><p class="desc">0 laturi drepte<br>Oricâte axe prin centru</p></div>
        </div>
        """''')

set_body(C3M, "Lungimea: metrul, multiplii și submultiplii", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Scara lungimii: ×10 la coborâre, :10 la urcare</div>
          {unit_stairs_svg(["km", "hm", "dam", "m", "dm", "cm", "mm"], 3)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Transformări uzuale</div><p class="desc"><strong>1 km = 1.000 m</strong> · <strong>1 m = 100 cm</strong> · <strong>1 cm = 10 mm</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Exemplu rapid</div><p class="desc">3 m = <strong>300 cm</strong> (2 trepte jos) · 500 cm = <strong>5 m</strong></p></div>
        </div>
        """''')

set_body(C3M, "Capacitatea (l, ml) și masa (kg, g, t)", '''f"""
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:1.6mm;">
            <div class="tag">Capacitatea (l, ml)</div>
            {three_glasses_svg()}
            <p class="desc"><strong>1 l = 1.000 ml</strong> · 1/2 l = 500 ml</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.6mm;">
            <div class="tag">Masa (t, kg, g)</div>
            {balance_scale_svg()}
            <p class="desc"><strong>1 t = 1.000 kg</strong> · <strong>1 kg = 1.000 g</strong></p>
          </div>
        </div>
        """''')

set_body(C3M, "Banii: leul, euro și probleme de buget", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Bancnotele și moneda din România</div>
          {banknotes_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.5mm 1.8mm;"><div class="tag">Relații de bază</div><p class="desc"><strong>1 leu = 100 bani</strong> (2 × 50 bani)<br>În Europa se folosește <strong>euro (€)</strong>.</p></div>
          <div class="box-card" style="padding:1.5mm 1.8mm;"><div class="tag">Restul la magazin</div><p class="desc">Ai 50 lei, cumperi de 34 lei:<br>Rest = 50 - 34 = <strong>16 lei</strong></p></div>
        </div>
        """''')

set_body(C3M, "Organizarea datelor: tabele și grafice", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Grafic cu bare: cărți citite pe zile (înalțimea = cantitatea)</div>
          {bar_chart_svg([("Luni", 4, CYAN), ("Marți", 7, ROSE), ("Miercuri", 5, LAV), ("Joi", 8, MINT)])}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Cel mai mult / puțin</div><p class="desc">Bara cea mai înaltă: <strong>Joi (8)</strong>. Cea mai mică: <strong>Luni (4)</strong>.</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Totalul din grafic</div><p class="desc">Aduni toate barele: 4 + 7 + 5 + 8 = <strong>24 cărți</strong>.</p></div>
        </div>
        """''')

C3R = BASE / "clasa3_ro" / "romana.py"
ensure_import(C3R, "from visuals_svg import communication_diagram_svg, verb_timeline_svg", "verb_timeline_svg")

set_body(C3R, "Comunicarea: emițător, receptor, mesaj", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Schema comunicării (cine transmite → ce → cui)</div>
          {communication_diagram_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Comunicare verbală</div><p class="desc">Prin <strong>cuvinte</strong> (orală = vorbită; scrisă = mesaje, cărți).</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Comunicare nonverbală</div><p class="desc">Prin <strong>gesturi, mimică, zâmbet</strong>, semne de circulație.</p></div>
        </div>
        """''')

set_body(C3R, "Verbul II: timpurile (trecut, prezent, viitor)", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Axa timpului (când se petrece acțiunea?)</div>
          {verb_timeline_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Trecut (ieri)</div><p class="desc">am scris, scriam, scrisei</p></div>
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Prezent (acum)</div><p class="desc">scriu, citești, aleargă</p></div>
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Viitor (mâine)</div><p class="desc">voi scrie, o să scriu</p></div>
        </div>
        """''')

# =============================================================================
# CLASA A IV-A
# =============================================================================
C4M = BASE / "clasa4_ro" / "mate.py"
ensure_import(
    C4M,
    "from visuals_svg import (order_of_ops_stairs_svg, figurative_sum_diff_svg, reverse_method_svg, "
    "fraction_pie_svg, fraction_compare_bars_svg, fraction_whole_minus_svg, quadrilaterals_svg, "
    "perimeter_vs_area_svg, unit_stairs_svg, bar_chart_svg, CYAN, ROSE, LAV, HONEY, MINT)",
    "order_of_ops_stairs_svg",
)

set_body(C4M, "Ordinea operațiilor cu paranteze ( ) și [ ]", '''f"""
        <div class="box-card" style="padding:1.5mm 2mm;">
          <div class="tag">Piramida priorității (de la paranteza interioară spre exterior!)</div>
          {order_of_ops_stairs_svg(with_brackets=True)}
        </div>
        <div class="box-card" style="padding:1.4mm 2mm;">
          <div class="tag">Exemplu: 50 - [20 - (6 + 4) : 2] × 2</div>
          <p class="desc">1. <strong>(6+4)=10</strong> → 2. <strong>[20 - 10:2] = [20 - 5] = 15</strong> → 3. 15×2 = 30 → 4. 50 - 30 = <strong>20</strong></p>
        </div>
        """''')

set_body(C4M, "Metoda figurativă II: Suma și diferența (3 numere)", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Principiul egalării segmentelor (scazi surplusurile, apoi împarți!)</div>
          {figurative_sum_diff_svg("Nr. 1", "Nr. 2", "6", "30")}
        </div>
        <div class="box-card" style="padding:1.4mm 2mm;">
          <div class="tag">La 3 numere (ex: S = 50, al 2-lea cu 4 mai mare, al 3-lea cu 10 mai mare decât primul)</div>
          <p class="desc">1. Scoatem ambele surplusuri: 50 - (4 + 10) = <strong>36</strong> (3 segmente egale).<br>
          2. Primul = 36 : 3 = <strong>12</strong> · Al 2-lea = 12+4 = <strong>16</strong> · Al 3-lea = 12+10 = <strong>22</strong> (12+16+22=50 ✓)</p>
        </div>
        """''')

set_body(C4M, "Metoda mersului invers", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Mergi pe săgeți ÎNAPOI, schimbând fiecare operație cu inversa ei!</div>
          {reverse_method_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Perechi inverse</div><p class="desc"><strong>+ ↔ -</strong> &nbsp;&nbsp;·&nbsp;&nbsp; <strong>× ↔ :</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Verificare rapidă</div><p class="desc">5 × 3 = 15 → 15 + 4 = <strong>19 ✓</strong></p></div>
        </div>
        """''')

set_body(C4M, "Fracții subunitare, echiunitare, supraunitare", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;">
            {fraction_pie_svg(3, 5, 52, CYAN)}
            <div class="tag" style="margin-top:0.5mm;">Subunitară (&lt; 1)</div>
            <p class="desc"><strong>3/5</strong> · Sus &lt; Jos</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">
            {fraction_pie_svg(4, 4, 52, MINT)}
            <div class="tag" style="margin-top:0.5mm;">Echiunitară (= 1)</div>
            <p class="desc"><strong>4/4 = 1</strong> · Sus = Jos</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">
            <div style="display:flex; justify-content:center; gap:1mm;">{fraction_pie_svg(4, 4, 44, ROSE)}{fraction_pie_svg(1, 4, 44, ROSE)}</div>
            <div class="tag" style="margin-top:0.5mm;">Supraunitară (&gt; 1)</div>
            <p class="desc"><strong>5/4 = 1 întreg și 1/4</strong></p>
          </div>
        </div>
        """''')

set_body(C4M, "Fracții echivalente și fracția dintr-un număr", '''f"""
        <div class="box-card" style="padding:1.5mm 2mm;">
          <div class="tag">Fracții echivalente (aceeași bucată din întreg: 1/2 = 2/4 = 4/8)</div>
          {fraction_compare_bars_svg()}
        </div>
        <div class="box-card" style="padding:1.4mm 2mm;">
          <div class="tag">Cum afli fracția dintr-un număr: 3/4 din 20</div>
          <p class="desc">1. Împarți la numitor (jos): <strong>20 : 4 = 5</strong> (un sfert) → 2. Înmulțești cu numărătorul (sus): <strong>5 × 3 = 15</strong>.</p>
        </div>
        """''')

set_body(C4M, "Compararea fracțiilor", '''f"""
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:1.6mm;">
            <div class="tag">1. Jos la fel (același numitor)</div>
            <div style="display:flex; align-items:center; justify-content:center; gap:2mm;">{fraction_pie_svg(5, 8, 50, CYAN)}<strong style="font-size:14pt; color:var(--mate);">&gt;</strong>{fraction_pie_svg(3, 8, 50, CYAN)}</div>
            <p class="desc"><strong>5/8 &gt; 3/8</strong> (mai multe felii)</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.6mm;">
            <div class="tag">2. Sus la fel (același numărător)</div>
            <div style="display:flex; align-items:center; justify-content:center; gap:2mm;">{fraction_pie_svg(1, 3, 50, ROSE)}<strong style="font-size:14pt; color:var(--ro);">&gt;</strong>{fraction_pie_svg(1, 6, 50, ROSE)}</div>
            <p class="desc"><strong>1/3 &gt; 1/6</strong> (felii mai mari!)</p>
          </div>
        </div>
        <div class="box-card" style="text-align:center; padding:1.3mm;"><p class="desc"><strong>3. Față de 1:</strong> supraunitară &gt; echiunitară (1) &gt; subunitară &nbsp;(ex: 7/6 &gt; 5/5 &gt; 4/5)</p></div>
        """''')

set_body(C4M, "Adunarea și scăderea fracțiilor (același numitor)", '''f"""
        <div class="box-card" style="text-align:center; padding:1.6mm 2mm;">
          <div class="tag">Aduni sau scazi DOAR numărătorii (sus) - numitorul (jos) rămâne la fel!</div>
          <div style="display:flex; align-items:center; justify-content:center; gap:2.5mm;">
            <div>{fraction_pie_svg(2, 7, 50, CYAN)}<div class="desc"><strong>2/7</strong></div></div>
            <span class="big" style="font-size:16pt; color:var(--mate);">+</span>
            <div>{fraction_pie_svg(4, 7, 50, ROSE)}<div class="desc"><strong>4/7</strong></div></div>
            <span class="big" style="font-size:16pt; color:var(--ink);">=</span>
            <div>{fraction_pie_svg(6, 7, 50, LAV)}<div class="desc"><strong>6/7</strong></div></div>
          </div>
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Adunare</div><p class="desc">3/5 + 2/5 = <strong>5/5 = 1 întreg</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Scădere</div><p class="desc">7/9 - 2/9 = <strong>5/9</strong></p></div>
        </div>
        """''')

set_body(C4M, "Întregul și fracțiile (scăderea din 1)", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Transformi 1 în fracție cu același numitor (8/8), apoi scazi!</div>
          {fraction_whole_minus_svg(3, 8)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Scădere din 1 întreg</div><p class="desc">1 - 2/5 = 5/5 - 2/5 = <strong>3/5</strong><br>1 - 7/12 = 12/12 - 7/12 = <strong>5/12</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Întregi din supraunitare</div><p class="desc">9/4 = 8/4 + 1/4 = <strong>2 întregi și 1/4</strong></p></div>
        </div>
        """''')

set_body(C4M, "Patrulatere: pătrat, dreptunghi, romb, paralelogram", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Cele 4 patrulatere din clasa a IV-a</div>
          {quadrilaterals_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Cu 4 unghiuri drepte (90°)</div><p class="desc"><strong>Pătrat:</strong> 4 laturi egale<br><strong>Dreptunghi:</strong> laturi opuse egale</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Fără unghiuri drepte obligatorii</div><p class="desc"><strong>Romb:</strong> 4 laturi egale („pătrat aplecat”)<br><strong>Paralelogram:</strong> opuse egale &amp; paralele</p></div>
        </div>
        """''')

set_body(C4M, "Perimetru vs. arie (cum să nu le încurci niciodată)", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Diferența vizuală: GARDUL (contur) vs. PODEAUA (interior)</div>
          {perimeter_vs_area_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Perimetru (L = 7 m, l = 4 m)</div><p class="desc">P = 2 × (7 + 4) = <strong>22 m</strong> (simplu)</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Arie (L = 7 m, l = 4 m)</div><p class="desc">A = 7 × 4 = <strong>28 m²</strong> (pătrați!)</p></div>
        </div>
        """''')

set_body(C4M, "Transformări de lungime (km → mm)", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Scara lungimii (1 treaptă = ×10 sau :10)</div>
          {unit_stairs_svg(["km", "hm", "dam", "m", "dm", "cm", "mm"], 3)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Din mare în mic (×)</div><p class="desc">3 km = <strong>3.000 m</strong> · 4 m = <strong>400 cm</strong> · 7 cm = <strong>70 mm</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Din mic în mare (:)</div><p class="desc">5.000 m = <strong>5 km</strong> · 600 cm = <strong>6 m</strong> · 2 m 35 cm = <strong>235 cm</strong></p></div>
        </div>
        """''')

set_body(C4M, "Transformări de capacitate (kl → ml)", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Scara capacității (cu litrul la mijloc)</div>
          {unit_stairs_svg(["kl", "hl", "dal", "l", "dl", "cl", "ml"], 3)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Exemple rapide</div><p class="desc">2 l = <strong>2.000 ml</strong> · 5 hl = <strong>500 l</strong> · 3 l 250 ml = <strong>3.250 ml</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Din mic în mare</div><p class="desc">4.000 ml = <strong>4 l</strong> · 800 l = <strong>8 hl</strong></p></div>
        </div>
        """''')

set_body(C4M, "Transformări de masă (t → mg)", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Scara masei (plus 1 tonă = 1.000 kg și 1 chintal = 100 kg)</div>
          {unit_stairs_svg(["kg", "hg", "dag", "g", "dg", "cg", "mg"], 3)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Unități mari</div><p class="desc"><strong>1 t = 1.000 kg</strong> · <strong>1 q = 100 kg</strong> · <strong>1 kg = 1.000 g</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Exemplu</div><p class="desc">2 t 400 kg = <strong>2.400 kg</strong> · 3.500 g = <strong>3 kg 500 g</strong></p></div>
        </div>
        """''')

set_body(C4M, "Tabele și grafice (cu bare și cu linii)", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Grafic cu bare (compară valori rapid dintr-o privire)</div>
          {bar_chart_svg([("Sep", 12, CYAN), ("Oct", 18, ROSE), ("Nov", 15, LAV), ("Dec", 22, MINT)])}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Grafic cu bare</div><p class="desc">Ideal să compari <strong>categorii</strong> (luni, clase, sporturi).</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Grafic cu linii</div><p class="desc">Ideal să vezi <strong>evoluția în timp</strong> (crește / scade).</p></div>
        </div>
        """''')

C4R = BASE / "clasa4_ro" / "romana.py"
ensure_import(
    C4R,
    "from visuals_svg import communication_diagram_svg, verb_timeline_svg, sentence_map_svg",
    "sentence_map_svg",
)

set_body(C4R, "Comunicarea, dialogul și exprimarea opiniei", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Circuitul comunicării eficiente</div>
          {communication_diagram_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Exprimarea opiniei (O-R-E)</div><p class="desc"><strong>Opinie</strong> („Cred că...”) + <strong>Motiv</strong> („pentru că...”) + <strong>Exemplu</strong>.</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Dialog politicos</div><p class="desc">Asculți fără să întrerupi, răspunzi la subiect și argumentezi calm.</p></div>
        </div>
        """''')

set_body(C4R, "Verbul II: timpurile și verbele-capcană (a fi, a lua)", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Axa celor 3 timpuri ale verbului</div>
          {verb_timeline_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Verbul „a fi” (ATENȚIE la „i”!)</div><p class="desc">eu <strong>sunt</strong> · tu <strong>ești</strong> · fii atent! · <strong>nu fi</strong> trist! (1 „i” la negativ!)</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Verbul „a lua”</div><p class="desc">eu <strong>iau</strong> · tu <strong>iei</strong> · el <strong>ia</strong> · noi <strong>luăm</strong> (nu „loăm”!)</p></div>
        </div>
        """''')

set_body(C4R, "Părțile secundare de propoziție", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Cum se leagă părțile secundare de Subiect și Predicat</div>
          {sentence_map_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Determină Substantivul (S)</div><p class="desc">Răspunde la <strong>Care? Ce fel de? Al cui?</strong> (ex: elevul <em>harnic</em>).</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Determină Verbul (P)</div><p class="desc">Răspunde la <strong>Ce? Unde? Când? Cum?</strong> (ex: rezolvă <em>la tablă</em>).</p></div>
        </div>
        """''')

C4MR = BASE / "clasa4_ro" / "minte.py"
ensure_import(C4MR, "from visuals_svg import sentence_map_svg", "sentence_map_svg")

set_body(C4MR, "Harta propoziției (Predicat + Subiect + Secundare)", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Ordinea de analiză: 1. Predicatul → 2. Subiectul → 3. Părțile secundare</div>
          {sentence_map_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Pasul 1: Predicatul</div><p class="desc">Găsești verbul (motorul propoziției!).</p></div>
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Pasul 2: Subiectul</div><p class="desc">Întrebi: <strong>Cine</strong> face acțiunea?</p></div>
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Pasul 3: Secundarele</div><p class="desc">Întrebi: <strong>Care? Ce? Unde? Când?</strong></p></div>
        </div>
        """''')

print("Done upgrading Clasa II (Order of Ops), Clasa III & Clasa IV!")
