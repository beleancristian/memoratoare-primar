"""Upgrade Clasa I and Clasa II with Valul 1 + Valul 2 pastel SVG diagrams."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent


def ensure_import(path: Path, import_line: str, check_token: str):
    txt = path.read_text(encoding="utf-8")
    if check_token not in txt:
        # Insert after first import or docstring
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
# CLASA I
# =============================================================================
C1 = BASE / "build_clasa1_ro.py"
ensure_import(
    C1,
    "from visuals_svg import (staircase_order_svg, part_whole_bar_svg, notebook_page_svg)",
    "notebook_page_svg",
)
ensure_import(
    C1,
    "from kids_art_svg import (ten_frame_svg, three_glasses_svg)",
    "three_glasses_svg",
)

set_body(C1, "Compararea și ordonarea (0-100)", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Scara ordonării: crescător (urci) și descrescător (cobori)</div>
          {staircase_order_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="tag">Zeci diferite</div><p class="desc"><strong>42 &lt; 61</strong><br>(4 zeci &lt; 6 zeci)</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="tag">Aceleași zeci</div><p class="desc"><strong>53 &lt; 58</strong><br>(3 u &lt; 8 u)</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="tag">1 cifră vs 2 cifre</div><p class="desc"><strong>9 &lt; 12</strong><br>(mereu!)</p></div>
        </div>
        """''')

set_body(C1, "Adunarea 0-10 (prietenii lui 10 și duble)", '''f"""
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:1.6mm;">
            <div class="tag">7 + 3 = 10</div>
            {ten_frame_svg(10, 7, CYAN, ROSE)}
          </div>
          <div class="box-card" style="text-align:center; padding:1.6mm;">
            <div class="tag">6 + 4 = 10</div>
            {ten_frame_svg(10, 6, CYAN, ROSE)}
          </div>
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Toți prietenii lui 10</div><p class="desc"><strong>1+9 · 2+8 · 3+7 · 4+6 · 5+5</strong></p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Duble rapide</div><p class="desc"><strong>2+2=4 · 3+3=6 · 4+4=8 · 5+5=10</strong></p></div>
        </div>
        """''')

set_body(C1, "Adunarea 0-20 cu trecere peste 10", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Săritura „Fă 10 întâi!”: 8 + 5 = 8 + 2 + 3 = 13</div>
          {number_line_hops_svg([8, 10, 13], "+2 · +3", CYAN)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Exemplul 1: 8 + 5</div><p class="desc">Îl spargem pe 5 în <strong>2 + 3</strong>.<br><strong>8 + 2 = 10 → 10 + 3 = 13</strong></p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Exemplul 2: 9 + 6</div><p class="desc">Îl spargem pe 6 în <strong>1 + 5</strong>.<br><strong>9 + 1 = 10 → 10 + 5 = 15</strong></p></div>
        </div>
        """''')

set_body(C1, "Scăderea 0-20 cu trecere peste 10", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Săritura „Coboară la 10!”: 14 - 6 = 14 - 4 - 2 = 8</div>
          {number_line_hops_svg([14, 10, 8], "-4 · -2", ROSE)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Exemplul 1: 14 - 6</div><p class="desc">Îl spargem pe 6 în <strong>4 + 2</strong>.<br><strong>14 - 4 = 10 → 10 - 2 = 8</strong></p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Exemplul 2: 13 - 8</div><p class="desc">Îl spargem pe 8 în <strong>3 + 5</strong>.<br><strong>13 - 3 = 10 → 10 - 5 = 5</strong></p></div>
        </div>
        """''')

set_body(C1, "Proba adunării și a scăderii", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Bara Întreg-Părți (legătura dintre + și -)</div>
          {part_whole_bar_svg("39 (SUMA / ÎNTREGUL)", "26 (parte)", "13 (parte)")}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Proba adunării: 26 + 13 = 39</div><p class="desc">Scazi o parte din sumă:<br><strong>39 - 13 = 26 ✓</strong> &nbsp;sau&nbsp; <strong>39 - 26 = 13 ✓</strong></p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Proba scăderii: 54 - 21 = 33</div><p class="desc">Aduni cele două părți:<br><strong>33 + 21 = 54 ✓</strong></p></div>
        </div>
        """''')

set_body(C1, "Aflarea numărului necunoscut", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Când cauți ÎNTREGUL → aduni! Când cauți o PARTE → scazi!</div>
          {part_whole_bar_svg("30 (ÎNTREGUL)", "a (parte)", "12 (parte)")}
        </div>
        <div class="grid-3">
          <div class="box-card" style="padding:1.5mm 1.8mm;"><div class="tag">1. a + 12 = 30</div><p class="desc">Cauți o parte → scazi.<br><strong>a = 30 - 12 = 18</strong></p></div>
          <div class="box-card" style="padding:1.5mm 1.8mm;"><div class="tag">2. a - 15 = 20</div><p class="desc">Cauți întregul → aduni.<br><strong>a = 20 + 15 = 35</strong></p></div>
          <div class="box-card" style="padding:1.5mm 1.8mm;"><div class="tag">3. 40 - a = 15</div><p class="desc">Cauți o parte → scazi.<br><strong>a = 40 - 15 = 25</strong></p></div>
        </div>
        """''')

set_body(C1, "Corpuri geometrice (3D)", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;">{solid_3d_svg("cub", 54)}<div class="tag" style="margin-top:0.5mm;">Cub</div><p class="desc">6 fețe pătrate (zar)</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{solid_3d_svg("cuboid", 54)}<div class="tag" style="margin-top:0.5mm;">Cuboid</div><p class="desc">Cutie de pantofi</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{solid_3d_svg("cilindru", 54)}<div class="tag" style="margin-top:0.5mm;">Cilindru</div><p class="desc">Doza, paharul</p></div>
        </div>
        <div class="grid-2" style="margin-top:1.5mm;">
          <div class="box-card" style="text-align:center; padding:1.5mm; display:flex; align-items:center; justify-content:center; gap:3mm;">{solid_3d_svg("con", 48)}<div style="text-align:left;"><div class="tag">Con</div><p class="desc">Cornet de înghețată</p></div></div>
          <div class="box-card" style="text-align:center; padding:1.5mm; display:flex; align-items:center; justify-content:center; gap:3mm;">{solid_3d_svg("sfera", 48)}<div style="text-align:left;"><div class="tag">Sferă</div><p class="desc">Mingea (se rostogolește)</p></div></div>
        </div>
        """''')

set_body(C1, "Capacitatea (litrul) și masa (kilogramul)", '''f"""
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">Capacitatea → Litrul (l)</div>
            {three_glasses_svg()}
            <p class="desc">Lichide: lapte, apă, suc.<br><strong>1 l = 2 jumătăți de litru</strong></p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">Masa → Kilogramul (kg)</div>
            {balance_scale_svg()}
            <p class="desc">Cântărim mere, făină, ghiozdan.<br>Talerul mai greu coboară!</p>
          </div>
        </div>
        """''')

set_body(C1, "Așezarea frumoasă în caiet", '''f"""
        <div class="box-card" style="padding:2mm;">
          <div class="tag">Cum arată o pagină curată de caiet</div>
          {notebook_page_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">La Română</div><p class="desc">Scrii pe linia subțire, lași <strong>1 deget</strong> spațiu între cuvinte.</p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">La Matematică</div><p class="desc"><strong>O cifră = o pătrățică!</strong> Nu înghesui două cifre în aceeași căsuță.</p></div>
        </div>
        """''')

set_body(C1, "Prietenii lui 10 - fără numărat pe degete", '''f"""
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="tag">8 + 2 = 10</div>{ten_frame_svg(10, 8, CYAN, ROSE)}</div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="tag">9 + 1 = 10</div>{ten_frame_svg(10, 9, CYAN, ROSE)}</div>
        </div>
        <div class="box-card" style="text-align:center; padding:1.6mm;">
          <div class="tag">Jocul fulger (spune perechea în 1 secundă!)</div>
          <p class="desc">Eu spun <strong>7</strong> → tu spui <strong>3</strong>! &nbsp;·&nbsp; Eu spun <strong>6</strong> → <strong>4</strong>! &nbsp;·&nbsp; Eu spun <strong>8</strong> → <strong>2</strong>! &nbsp;·&nbsp; Eu spun <strong>5</strong> → <strong>5</strong>!</p>
        </div>
        """''')

set_body(C1, "Scăderea rapidă: „Coboară la 10!”", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Drumul în 2 pași: 15 - 7 → cobori la 10 (-5), apoi încă -2 = 8</div>
          {number_line_hops_svg([15, 10, 8], "-5 · -2", LAV)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">13 - 5</div><p class="desc">13 - 3 = 10 → 10 - 2 = <strong>8</strong></p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">16 - 9</div><p class="desc">16 - 6 = 10 → 10 - 3 = <strong>7</strong></p></div>
        </div>
        """''')

# =============================================================================
# CLASA A II-A
# =============================================================================
C2_M3 = BASE / "clasa2_ro" / "mate_3.py"
ensure_import(C2_M3, "from visuals_svg import order_of_ops_stairs_svg", "order_of_ops_stairs_svg")
set_body(C2_M3, "Ordinea efectuării operațiilor", '''f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Treptele priorității (de sus în jos!)</div>
          {order_of_ops_stairs_svg(with_brackets=False)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Fără paranteze</div><p class="desc">20 + <strong>3 × 4</strong> = 20 + 12 = <strong>32</strong><br>(întâi înmulțirea!)</p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Cu paranteze</div><p class="desc"><strong>(20 + 3)</strong> × 2 = 23 × 2 = <strong>46</strong><br>(întâi paranteza!)</p></div>
        </div>
        """''')

C2_RO = BASE / "clasa2_ro" / "romana.py"
ensure_import(C2_RO, "from visuals_svg import notebook_page_svg", "notebook_page_svg")
set_body(C2_RO, "Așezarea corectă a textului în pagină", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Model vizual de pagină așezată corect</div>
          {notebook_page_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.5mm 2mm;"><div class="tag">Alineatul</div><p class="desc">Lași <strong>2 degete</strong> la început de text și la fiecare idee nouă.</p></div>
          <div class="box-card" style="padding:1.5mm 2mm;"><div class="tag">Dialogul</div><p class="desc">Fiecare replică începe pe <strong>rând nou</strong> cu linie de dialog (—).</p></div>
        </div>
        """''')

C2_MR = BASE / "clasa2_ro" / "minte_rapida.py"
ensure_import(C2_MR, "from visuals_svg import number_line_hops_svg, CYAN", "number_line_hops_svg")
set_body(C2_MR, "Adunarea rapidă: „Fă întâi 10!”", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Săritura spre zecea rotundă: 28 + 7 = 28 + 2 + 5 = 35</div>
          {number_line_hops_svg([28, 30, 35], "+2 · +5", CYAN)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">49 + 6</div><p class="desc">49 + <strong>1</strong> = 50 → 50 + <strong>5</strong> = <strong>55</strong></p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">37 + 8</div><p class="desc">37 + <strong>3</strong> = 40 → 40 + <strong>5</strong> = <strong>45</strong></p></div>
        </div>
        """''')

print("Done upgrading Clasa I & Clasa II!")
