"""Inject reusable SmartyClub SVG diagrams cleanly into the 5 other RO books."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent


def ensure_import(path: Path, import_line: str):
    txt = path.read_text(encoding="utf-8")
    if "from visuals_svg import" in txt:
        return
    lines = txt.splitlines()
    # Insert after docstring / first import
    ins = 1
    for i, ln in enumerate(lines[:10]):
        if ln.startswith("from ") or ln.startswith("import "):
            ins = i + 1
    lines.insert(ins, import_line)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def replace_body_for_title(path: Path, title_substr: str, new_body_expr: str) -> bool:
    txt = path.read_text(encoding="utf-8")
    idx = txt.find(title_substr)
    if idx == -1:
        print(f"  [MISS title] {path.name}: {title_substr}")
        return False
    # Find next "body_html": f?""" ... """
    m = re.search(r'"body_html":\s*f?"""[\s\S]*?"""', txt[idx:])
    if not m:
        print(f"  [MISS body] {path.name}: {title_substr}")
        return False
    start = idx + m.start()
    end = idx + m.end()
    new_txt = txt[:start] + f'"body_html": {new_body_expr}' + txt[end:]
    path.write_text(new_txt, encoding="utf-8")
    print(f"  [OK] {path.name}: {title_substr}")
    return True


IMPORT_ALL = (
    "from visuals_svg import ("
    "base10_overview_svg, base10_two_digit_svg, abacus_svg, even_odd_pairs_svg, "
    "fraction_pie_svg, friendly_2d_svg, solid_3d_svg, ruler_cm_svg, "
    "perimeter_unrolled_svg, area_grid_svg, balance_scale_svg, seasons_wheel_svg, "
    "banknotes_svg, number_line_hops_svg, sentence_train_svg, word_family_tree_svg, "
    "CYAN, ROSE, LAV, HONEY, MINT)"
)

# 1) 5-6 ani
p56 = BASE / "build_5_6_ani_ro.py"
ensure_import(p56, IMPORT_ALL)
replace_body_for_title(p56, "Zilele săptămânii și cele 4 anotimpuri", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          {seasons_wheel_svg()}
        </div>
        <div class="box-card" style="padding:1.6mm 2.4mm; text-align:center;">
          <p class="desc"><strong>Grădiniță:</strong> luni, marți, miercuri, joi, vineri &nbsp;·&nbsp; <strong>Weekend:</strong> sâmbătă, duminică</p>
        </div>
        """''')
replace_body_for_title(p56, "Forme plane: cerc, pătrat, triunghi, dreptunghi", '''f"""
        <div class="grid-4">
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Cerc</div>{friendly_2d_svg("cerc", 54)}<p class="desc">rotund (0 colțuri)</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Pătrat</div>{friendly_2d_svg("patrat", 54)}<p class="desc">4 laturi egale</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Triunghi</div>{friendly_2d_svg("triunghi", 54)}<p class="desc">3 colțuri</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Dreptunghi</div>{friendly_2d_svg("dreptunghi", 54)}<p class="desc">alungit (4 colțuri)</p></div>
        </div>
        """''')
replace_body_for_title(p56, "Corpuri 3D prin joacă", '''f"""
        <div class="grid-4">
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Cub</div>{solid_3d_svg("cub", 64)}<p class="desc">Zarul</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Sferă</div>{solid_3d_svg("sfera", 64)}<p class="desc">Mingea</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Cilindru</div>{solid_3d_svg("cilindru", 64)}<p class="desc">Paharul</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Paralelipiped</div>{solid_3d_svg("cuboid", 64)}<p class="desc">Cutia</p></div>
        </div>
        """''')
replace_body_for_title(p56, "De-a magazinul: primele bancnote", '''f"""
        <div class="box-card" style="padding:2mm 2.2mm;">
          <div class="tag">Bancnote și monede pe care le vezi la magazin</div>
          {banknotes_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center;"><div class="tag">1 leu</div><p class="desc">Cea mai mică bancnotă</p></div>
          <div class="box-card" style="text-align:center;"><div class="tag">5 lei</div><p class="desc">Cât 5 bancnote de 1 leu</p></div>
          <div class="box-card" style="text-align:center;"><div class="tag">10 lei</div><p class="desc">5 lei + 5 lei = 10 lei</p></div>
        </div>
        """''')

# 2) Pregatitoare
pp = BASE / "build_pregatitoare_ro.py"
ensure_import(pp, IMPORT_ALL)
replace_body_for_title(pp, "Forme geometrice plane (2D)", '''f"""
        <div class="grid-4">
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Pătrat</div>{friendly_2d_svg("patrat", 54)}<p class="desc">4 laturi egale</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Dreptunghi</div>{friendly_2d_svg("dreptunghi", 54)}<p class="desc">2 lungi, 2 scurte</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Triunghi</div>{friendly_2d_svg("triunghi", 54)}<p class="desc">3 laturi, 3 colțuri</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Cerc</div>{friendly_2d_svg("cerc", 54)}<p class="desc">rotund, 0 colțuri</p></div>
        </div>
        """''')
replace_body_for_title(pp, "Corpuri geometrice (3D)", '''f"""
        <div class="grid-4">
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Cub</div>{solid_3d_svg("cub", 64)}<p class="desc">Zarul (fețe pătrate)</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Paralelipiped</div>{solid_3d_svg("cuboid", 64)}<p class="desc">Cutia (fețe dreptunghi)</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Sferă</div>{solid_3d_svg("sfera", 64)}<p class="desc">Mingea (se rostogolește)</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Cilindru</div>{solid_3d_svg("cilindru", 64)}<p class="desc">Paharul (2 cercuri)</p></div>
        </div>
        """''')
replace_body_for_title(pp, "Cele 4 anotimpuri", '''f"""
        <div class="box-card" style="padding:2mm;">
          {seasons_wheel_svg()}
        </div>
        """''')
replace_body_for_title(pp, "Banii: leul și banul", '''f"""
        <div class="box-card" style="padding:2mm 2.2mm;">
          <div class="tag">Bancnote și monede din România</div>
          {banknotes_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card"><div class="tag">Bancnote uzuale</div><p class="desc">1 leu · 5 lei · 10 lei · 20 lei · 50 lei · 100 lei</p></div>
          <div class="box-card"><div class="tag">Monede (bani)</div><p class="desc">1 ban · 5 bani · 10 bani · 50 bani (50 + 50 = 1 leu)</p></div>
        </div>
        """''')

# 3) Clasa I
p1 = BASE / "build_clasa1_ro.py"
ensure_import(p1, IMPORT_ALL)
replace_body_for_title(p1, "Numerele 0-100: zeci și unități", '''f"""
        <div class="box-card" style="padding:1.8mm 2.4mm; text-align:center;">
          <div class="tag">Cum arată vizual 47 (4 zeci + 7 unități)</div>
          {base10_two_digit_svg(4, 7)}
        </div>
        <table class="info-table" style="text-align:center;">
          <tr><th style="text-align:center;">Număr</th><th style="text-align:center;">Zeci (Z)</th><th style="text-align:center;">Unități (U)</th><th>Descompunere</th></tr>
          <tr><td><strong>47</strong></td><td>4</td><td>7</td><td style="text-align:left;">40 + 7</td></tr>
          <tr><td><strong>80</strong></td><td>8</td><td>0</td><td style="text-align:left;">80 + 0</td></tr>
          <tr><td><strong>100</strong></td><td colspan="2">10 zeci (1 sută)</td><td style="text-align:left;">Cel mai mic număr de 3 cifre</td></tr>
        </table>
        """''')
replace_body_for_title(p1, "Numere pare și numere impare", '''f"""
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:2mm;">
            <div class="tag">Numere PARE (cu soț)</div>
            {even_odd_pairs_svg(8, CYAN)}
            <p class="desc">Se termină în <strong>0, 2, 4, 6, 8</strong></p>
            <div class="ex">12 · 24 · 50 · 86 · 100</div>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm;">
            <div class="tag">Numere IMPARE (fără soț)</div>
            {even_odd_pairs_svg(7, ROSE)}
            <p class="desc">Se termină în <strong>1, 3, 5, 7, 9</strong></p>
            <div class="ex">11 · 23 · 45 · 77 · 99</div>
          </div>
        </div>
        """''')
replace_body_for_title(p1, "Numărarea cu pas dat (2, 5, 10)", '''f"""
        <div class="box-card" style="padding:1.8mm 2.4mm;">
          <div class="tag">Sărituri pe axa numerelor (din 5 în 5)</div>
          {number_line_hops_svg([10, 15, 20, 25, 30, 35], "+5", CYAN)}
        </div>
        <div class="grid-3">
          <div class="box-card"><div class="tag">Din 2 în 2</div><div class="ex">2, 4, 6, 8, 10...</div></div>
          <div class="box-card"><div class="tag">Din 5 în 5</div><div class="ex">5, 10, 15, 20, 25...</div></div>
          <div class="box-card"><div class="tag">Din 10 în 10</div><div class="ex">10, 20, 30... 100</div></div>
        </div>
        """''')
replace_body_for_title(p1, "Lungimea: centimetrul (cm) și metrul (m)", '''f"""
        <div class="box-card" style="padding:1.8mm 2.4mm;">
          <div class="tag">Regula de aur a riglei: aliniezi exact la 0!</div>
          {ruler_cm_svg(6)}
        </div>
        <div class="box-card" style="text-align:center; padding:1.6mm 2.4mm;">
          <p class="desc"><strong>1 m = 100 cm</strong> · Lățimea unui deget ≈ 1 cm · Ușa camerei ≈ 2 m</p>
        </div>
        """''')
replace_body_for_title(p1, "Calendarul: zile, luni și anotimpuri", '''f"""
        <div class="box-card" style="padding:2mm;">
          {seasons_wheel_svg()}
        </div>
        """''')
replace_body_for_title(p1, "Banii (leul, banul) și tabele simple", '''f"""
        <div class="box-card" style="padding:1.8mm 2.2mm;">
          <div class="tag">Bancnote și monede uzuale (1 leu = 100 de bani)</div>
          {banknotes_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card"><div class="tag">Echivalență</div><div class="ex">50 de bani + 50 de bani = 1 leu</div></div>
          <div class="box-card"><div class="tag">Exemplu de rest</div><div class="ex">Plătești 14 lei cu 20 de lei → Rest: 6 lei</div></div>
        </div>
        """''')

# 4) Clasa III
p3m = BASE / "clasa3_ro" / "mate.py"
p3r = BASE / "clasa3_ro" / "romana.py"
ensure_import(p3m, IMPORT_ALL)
ensure_import(p3r, IMPORT_ALL)
replace_body_for_title(p3m, "Numerele 0-10.000: M | S | Z | U", '''f"""
        <div class="box-card" style="padding:1.8mm 2.4mm;">
          {base10_overview_svg()}
        </div>
        <div style="display:grid; grid-template-columns: 1fr 1.25fr; gap:2.5mm; align-items:center;">
          <div class="box-card" style="padding:1.6mm 2mm; text-align:center;">
            <div class="tag">Abacul: 4.536</div>
            {abacus_svg([4, 5, 3, 6], ["M", "S", "Z", "U"], width=130)}
          </div>
          <table class="info-table" style="text-align:center; font-size:7.3pt;">
            <tr><th>Număr</th><th>M</th><th>S</th><th>Z</th><th>U</th></tr>
            <tr><td><strong>4.536</strong></td><td>4</td><td>5</td><td>3</td><td>6</td></tr>
            <tr><td><strong>7.040</strong></td><td>7</td><td>0</td><td>4</td><td>0</td></tr>
            <tr><td><strong>10.000</strong></td><td colspan="4">10 mii (cel mai mic de 5 cifre)</td></tr>
          </table>
        </div>
        """''')
replace_body_for_title(p3m, "Perimetrul pătratului și al dreptunghiului", '''f"""
        <div class="box-card" style="padding:1.8mm 2.2mm;">
          {perimeter_unrolled_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.8mm 2.4mm;"><div class="tag">Pătratul (latura l)</div><div class="ex">P = 4 × l &nbsp;(ex.: l = 5 cm → P = 20 cm)</div></div>
          <div class="box-card" style="padding:1.8mm 2.4mm;"><div class="tag">Dreptunghiul (L, l)</div><div class="ex">P = 2 × (L + l) = 2 × L + 2 × l</div></div>
        </div>
        """''')
replace_body_for_title(p3m, "Corpuri geometrice (3D)", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.8mm;"><div class="tag">Cub</div>{solid_3d_svg("cub", 74, labeled=True)}<p class="desc">6 fețe · 12 muchii · 8 vârfuri</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;"><div class="tag">Paralelipiped</div>{solid_3d_svg("cuboid", 74)}<p class="desc">6 fețe dreptunghiulare</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;"><div class="tag">Cilindru</div>{solid_3d_svg("cilindru", 74)}<p class="desc">2 baze cerc + față curbată</p></div>
        </div>
        <div class="grid-2">
          <div class="box-card" style="display:flex; align-items:center; gap:2.5mm; padding:1.6mm 2.2mm;">{solid_3d_svg("con", 46)}<div><div class="tag">Con</div><p class="desc">1 bază cerc, 1 vârf</p></div></div>
          <div class="box-card" style="display:flex; align-items:center; gap:2.5mm; padding:1.6mm 2.2mm;">{solid_3d_svg("sfera", 46)}<div><div class="tag">Sferă</div><p class="desc">0 fețe plane, 0 vârfuri</p></div></div>
        </div>
        """''')
replace_body_for_title(p3r, "Sens propriu, sens figurat și familia de cuvinte", '''f"""
        <div class="box-card" style="padding:1.6mm 2.2mm;">
          <div class="tag">Copacul familiei de cuvinte (aceeași rădăcină + legătură de sens)</div>
          {word_family_tree_svg("lemn-", ["lemn", "lemnar", "lemnărie", "a înlemni"])}
        </div>
        <table class="info-table">
          <tr><th>Cuvânt</th><th>Sens propriu</th><th>Sens figurat (poetic)</th></tr>
          <tr><td><strong>aur</strong></td><td>Inel din <strong>aur</strong>.</td><td>Inimă de <strong>aur</strong>.</td></tr>
          <tr><td><strong>covor</strong></td><td><strong>Covor</strong> în cameră.</td><td><strong>Covor</strong> de frunze.</td></tr>
        </table>
        """''')
replace_body_for_title(p3r, "Propoziția simplă și cea dezvoltată", '''f"""
        <div class="box-card" style="padding:2mm 2.2mm;">
          <div class="tag">Trenulețul propoziției (simplă → dezvoltată)</div>
          {sentence_train_svg()}
        </div>
        <div class="box-card" style="padding:1.8mm 2.4mm; background:var(--ro-pale); border-color:var(--ro-badge);">
          <p class="desc"><strong>Simplă (S + P):</strong> Copilul citește. &nbsp;→&nbsp; <strong>Dezvoltată:</strong> Copilul <em>harnic</em> citește <em>o carte</em> <em>în parc</em>.</p>
        </div>
        """''')

# 5) Clasa IV
p4m = BASE / "clasa4_ro" / "mate.py"
ensure_import(p4m, IMPORT_ALL)
replace_body_for_title(p4m, "Perimetrul (formule și aplicații)", '''f"""
        <div class="box-card" style="padding:1.8mm 2.2mm;">
          {perimeter_unrolled_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Pătrat / Romb</div><div class="ex">P = 4 × l · l = P : 4</div></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Dreptunghi</div><div class="ex">P = 2×(L+l) · L+l = P:2</div></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Triunghi</div><div class="ex">P = a + b + c</div></div>
        </div>
        """''')
replace_body_for_title(p4m, "Aria pătratului și a dreptunghiului", '''f"""
        <div class="box-card" style="padding:1.8mm 2.4mm;">
          <div class="tag">Cum acoperi suprafața cu pătrățele de 1 cm²</div>
          {area_grid_svg(5, 3)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.8mm 2.4mm;"><div class="tag">Aria pătratului</div><div class="ex">A = l × l &nbsp;(l = 6 cm → A = <strong>36 cm²</strong>)</div></div>
          <div class="box-card" style="padding:1.8mm 2.4mm;"><div class="tag">Aria dreptunghiului</div><div class="ex">A = L × l &nbsp;(8 × 3 → A = <strong>24 cm²</strong>)</div></div>
        </div>
        """''')
replace_body_for_title(p4m, "Corpuri geometrice (3D) și desfășurarea cubului", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.8mm;"><div class="tag">Cub</div>{solid_3d_svg("cub", 74, labeled=True)}<p class="desc">6 fețe pătrate · 12 muchii · 8 vârfuri</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;"><div class="tag">Paralelipiped</div>{solid_3d_svg("cuboid", 74)}<p class="desc">6 fețe dreptunghiulare · 12 muchii</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;"><div class="tag">Cilindru</div>{solid_3d_svg("cilindru", 74)}<p class="desc">2 baze cerc + față curbată</p></div>
        </div>
        <div class="grid-2">
          <div class="box-card" style="display:flex; align-items:center; gap:2.5mm; padding:1.6mm 2.2mm;">{solid_3d_svg("con", 46)}<div><div class="tag">Con</div><p class="desc">1 bază cerc, 1 vârf</p></div></div>
          <div class="box-card" style="display:flex; align-items:center; gap:2.5mm; padding:1.6mm 2.2mm;">{solid_3d_svg("sfera", 46)}<div><div class="tag">Sferă</div><p class="desc">Toate punctele egal depărtate de centru</p></div></div>
        </div>
        """''')

print("PROPAGATION_DONE")
