"""Clasa a IV-a RO - Partea I Matematica (40 pagini, p. 4-43), OMEN 5003/2014."""
from visuals_svg import (base10_overview_svg, base10_two_digit_svg, abacus_svg, even_odd_pairs_svg, fraction_pie_svg, friendly_2d_svg, solid_3d_svg, ruler_cm_svg, perimeter_unrolled_svg, area_grid_svg, balance_scale_svg, seasons_wheel_svg, banknotes_svg, number_line_hops_svg, sentence_train_svg, word_family_tree_svg, CYAN, ROSE, LAV, HONEY, MINT)
from visuals_svg import (order_of_ops_stairs_svg, figurative_sum_diff_svg, reverse_method_svg, fraction_pie_svg, fraction_compare_bars_svg, fraction_whole_minus_svg, quadrilaterals_svg, perimeter_vs_area_svg, unit_stairs_svg, bar_chart_svg, CYAN, ROSE, LAV, HONEY, MINT)
from visuals_svg import (roman_numerals_svg, figurative_ratio_svg, comparison_method_svg, unit_reduction_svg, arithmetic_mean_svg)

PAGES = [
    # p. 4
    {
        "subject": "mate", "tag": "Matematică · Numere",
        "title": "Numerele 0-1.000.000: clasa unităților și a miilor",
        "rule": "Numerele mari se grupează câte <strong>3 cifre de la dreapta la stânga</strong>: <strong>clasa unităților</strong> (S, Z, U) și <strong>clasa miilor</strong> (SM, ZM, M). <strong>1.000 de mii = 1.000.000</strong> (un milion).",
        "tip": "Pune un punct discret la fiecare 3 cifre de la dreapta (<strong>458.209</strong>) - citești imediat „458 de mii 209”!",
        "work_kicker": "Tabelul claselor și ordinelor", "work_class": "Clasa a IV-a · 0-1.000.000",
        "body_html": """
        <table class="info-table" style="text-align:center;">
          <tr><th colspan="3" style="text-align:center;">CLASA MIILOR</th><th colspan="3" style="text-align:center;">CLASA UNITĂȚILOR</th></tr>
          <tr><th style="text-align:center;">SM</th><th style="text-align:center;">ZM</th><th style="text-align:center;">M</th><th style="text-align:center;">S</th><th style="text-align:center;">Z</th><th style="text-align:center;">U</th></tr>
          <tr><td><strong>4</strong></td><td><strong>5</strong></td><td><strong>8</strong></td><td><strong>2</strong></td><td><strong>0</strong></td><td><strong>9</strong></td></tr>
          <tr><td><strong>7</strong></td><td><strong>0</strong></td><td><strong>0</strong></td><td><strong>0</strong></td><td><strong>4</strong></td><td><strong>5</strong></td></tr>
        </table>
        <div class="box-card"><p class="desc"><strong>458.209</strong> = patru sute cincizeci și opt de mii două sute nouă<br><strong>700.045</strong> = șapte sute de mii patruzeci și cinci</p></div>
        """,
        "trap": {"no": "„două sute de mii cinci” = 2005", "yes": "„două sute de mii cinci” = 200.005 (clasa unităților are MEREU 3 cifre: 005!)", "note": "După punctul miilor trebuie să fie obligatoriu 3 cifre."},
    },
    # p. 5
    {
        "subject": "mate", "tag": "Matematică · Numere",
        "title": "Compararea, ordonarea și rotunjirea (0-1.000.000)",
        "rule": "Compari întâi numărul de cifre; la același număr de cifre compari de la stânga la dreapta. La rotunjire: cifra din dreapta <strong>0-4 → în jos</strong>; <strong>5-9 → în sus</strong>.",
        "tip": "Toate cifrele din dreapta ordinului la care rotunjești devin <strong>0</strong>!",
        "work_kicker": "Rotunjirea la zeci, sute, mii, zeci de mii, sute de mii", "work_class": "Clasa a IV-a · 0-1.000.000",
        "body_html": """
        <table class="info-table" style="text-align:center;">
          <tr><th>Număr</th><th>La mii</th><th>La zeci de mii</th><th>La sute de mii</th></tr>
          <tr><td><strong>346.820</strong></td><td>347.000</td><td>350.000</td><td>300.000</td></tr>
          <tr><td><strong>652.190</strong></td><td>652.000</td><td>650.000</td><td>700.000 (5 urcă!)</td></tr>
        </table>
        """,
        "trap": {"no": "346.820 rotunjit la mii = 347", "yes": "346.820 rotunjit la mii = 347.000 (nu uita cele 3 zerouri!)", "note": "Numărul rotunjit trebuie să rămână de același ordin de mărime ca numărul inițial."},
    },
    # p. 6
    {
        "subject": "mate", "tag": "Matematică · Numere",
        "title": "Toate cifrele romane (I, V, X, L, C, D, M)",
        "rule": "<strong>I = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1.000</strong>. Mai mic la dreapta → <strong>+</strong>; mai mic la stânga → <strong>-</strong>.",
        "tip": "Scăderile permise sunt exact 6: <strong>IV (4), IX (9), XL (40), XC (90), CD (400), CM (900)</strong>!",
        "work_kicker": "Cum citești și scrii ani cu cifre romane", "work_class": "Clasa a IV-a · Cifre romane",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Toate cele 7 simboluri romane + regula scăderii / adunării</div>
          {roman_numerals_svg(full=True)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Scăderi permise</div><p class="desc"><strong>IV</strong>(4) · <strong>IX</strong>(9) · <strong>XL</strong>(40) · <strong>XC</strong>(90) · <strong>CD</strong>(400) · <strong>CM</strong>(900)</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Anul nostru</div><p class="desc"><strong>2026 = MMXXVI</strong> (2000 + 20 + 6)</p></div>
        </div>
        """,
        "trap": {"no": "99 = IC · 400 = CCCC", "yes": "99 = XCIX (90 + 9) · 400 = CD (500 - 100)!", "note": "I se scade doar din V și X; X doar din L și C; C doar din D și M."},
    },
    # p. 7
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Adunarea și scăderea în concentrul 0-1.000.000",
        "rule": "Aliniezi mereu <strong>la dreapta</strong> (U sub U) și lucrezi coloană cu coloană de la dreapta spre stânga. La împrumut peste mai multe zerouri, fiecare 0 devine <strong>9</strong>.",
        "tip": "Fă o <strong>estimare rapidă prin rotunjire</strong> la final ca să verifici ordinul de mărime!",
        "work_kicker": "Exemple lucrate cu numere mari", "work_class": "Clasa a IV-a · 0-1.000.000",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Adunare: 245.680 + 178.540</div><p class="desc">Aduni pe coloane cu +1 din minte:</p><div class="ex">= <strong>424.220</strong> (estimare: 250.000 + 180.000 = 430.000 ✓)</div></div>
          <div class="box-card"><div class="tag">Scădere peste zerouri: 500.000 - 142.365</div><p class="desc">499.999 - 142.365 + 1 = 357.634 + 1:</p><div class="ex">= <strong>357.635</strong> (probă: 357.635 + 142.365 = 500.000 ✓)</div></div>
        </div>
        """,
        "trap": {"no": "Împrumuți peste 5 zerouri și greșești o coloană", "yes": "Trucul „-1 la ambele” (500.000 - 142.365 = 499.999 - 142.364) elimină TOATE împrumuturile!", "note": "Scăzând 1 din ambele numere, diferența rămâne exact aceeași și nu mai ai niciun 0!"},
    },
    # p. 8
    {
        "subject": "mate", "tag": "Matematică · Înmulțire",
        "title": "Factorul comun și proprietățile înmulțirii",
        "rule": "<strong>Distributivitatea (factorul comun):</strong> <strong>a × b + a × c = a × (b + c)</strong> și <strong>a × b - a × c = a × (b - c)</strong>! Îți scurtează calculele grele și le rezolvi în 3 secunde.",
        "tip": "Când vezi același număr înmulțit în doi termeni (ex. <strong>37 × 64 + 37 × 36</strong>), scoate-l în față: <strong>37 × (64 + 36) = 37 × 100 = 3.700</strong>!",
        "work_kicker": "Cum folosești factorul comun", "work_class": "Clasa a IV-a · Înmulțire",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Cu adunare</div><div class="ex">25 × 17 + 25 × 83 =<br>25 × (17 + 83) = 25 × 100 = <strong>2.500</strong></div></div>
          <div class="box-card"><div class="tag">Cu scădere</div><div class="ex">48 × 125 - 48 × 25 =<br>48 × (125 - 25) = 48 × 100 = <strong>4.800</strong></div></div>
        </div>
        """,
        "trap": {"no": "La 15 × 99 + 15 uiți că al doilea 15 înseamnă 15 × 1", "yes": "15 × 99 + 15 × 1 = 15 × (99 + 1) = 15 × 100 = 1.500!", "note": "Orice număr singur „a” se poate scrie ca „a × 1” când scoți factor comun."},
    },
    # p. 9
    {
        "subject": "mate", "tag": "Matematică · Înmulțire",
        "title": "Înmulțirea cu 1 cifră (numere mari)",
        "rule": "Înmulțești cifra de jos pe rând cu fiecare cifră de sus (de la dreapta la stânga: U → Z → S → M) și aduni de fiecare dată ce ai ținut în minte.",
        "tip": "Scrie mărunt cifrele din minte deasupra coloanei următoare și taie-le după ce le-ai adunat!",
        "work_kicker": "Pas cu pas: 2.438 × 6", "work_class": "Clasa a IV-a · Înmulțire",
        "body_html": """
        <div class="calc-layout">
          <div class="col-math">
            <table>
              <tbody>
                <tr class="borrow-row"><td></td><td>+2</td><td>+2</td><td>+4</td><td></td></tr>
                <tr><td class="op-cell"></td><td>2</td><td>4</td><td>3</td><td>8</td></tr>
                <tr><td class="op-cell">×</td><td></td><td></td><td></td><td>6</td></tr>
                <tr class="res-row"><td class="op-cell">=</td><td>14</td><td>6</td><td>2</td><td>8</td></tr>
              </tbody>
            </table>
          </div>
          <div class="step-list">
            <div class="step-item"><div class="step-dot">1</div><p>6×8 = 48 (<strong>8</strong>, +4) · 6×3+4 = 22 (<strong>2</strong>, +2).</p></div>
            <div class="step-item"><div class="step-dot">2</div><p>6×4+2 = 26 (<strong>6</strong>, +2) · 6×2+2 = <strong>14</strong> → <strong>14.628</strong>.</p></div>
          </div>
        </div>
        """,
        "trap": {"no": "Aduni cifra din minte ÎNAINTE să înmulțești", "yes": "Întâi ÎNMULȚEȘTI, apoi ADUNI cifra din minte!", "note": "Estimare rapidă: 2.400 × 6 = 14.400 → 14.628 e corect!"},
    },
    # p. 10
    {
        "subject": "mate", "tag": "Matematică · Înmulțire",
        "title": "Înmulțirea cu un număr de 2 cifre",
        "rule": "Înmulțești numărul de sus întâi cu <strong>unitățile</strong>, apoi cu <strong>zecile</strong> (pus cu un 0 la final / mutat o coloană la stânga), apoi <strong>aduni</strong> cele două produse parțiale!",
        "tip": "Pune un <strong>0</strong> (sau un punct) pe prima poziție a rândului 2 ca să nu aliniezi greșit niciodată!",
        "work_kicker": "Pas cu pas: 345 × 26", "work_class": "Clasa a IV-a · Înmulțire",
        "body_html": """
        <div class="calc-layout">
          <div class="col-math">
            <table style="font-size:12pt;">
              <tbody>
                <tr><td class="op-cell"></td><td></td><td>3</td><td>4</td><td>5</td></tr>
                <tr><td class="op-cell">×</td><td></td><td></td><td>2</td><td>6</td></tr>
                <tr style="border-top:1pt solid var(--line);"><td class="op-cell"></td><td>2</td><td>0</td><td>7</td><td>0</td></tr>
                <tr><td class="op-cell">+</td><td>6</td><td>9</td><td>0</td><td style="color:var(--muted);">0</td></tr>
                <tr class="res-row"><td class="op-cell">=</td><td>8</td><td>9</td><td>7</td><td>0</td></tr>
              </tbody>
            </table>
          </div>
          <div class="step-list">
            <div class="step-item"><div class="step-dot">1</div><p>Rândul 1: 345 × 6 = <strong>2.070</strong>.</p></div>
            <div class="step-item"><div class="step-dot">2</div><p>Rândul 2: 345 × 2 = 690, mutat la stânga → <strong>6.900</strong>.</p></div>
            <div class="step-item"><div class="step-dot">3</div><p>Adunăm: 2.070 + 6.900 = <strong>8.970</strong>.</p></div>
          </div>
        </div>
        """,
        "trap": {"no": "Aduni 2.070 + 690 fără să muți rândul 2", "yes": "2.070 + 6.900 = 8.970 (estimare: 350 × 25 ≈ 8.750 ✓)", "note": "Verifică mereu ordinul de mărime prin rotunjire!"},
    },
    # p. 11
    {
        "subject": "mate", "tag": "Matematică · Înmulțire",
        "title": "Înmulțirea cu zerouri la mijloc și la final",
        "rule": "<strong>Zerourile de la final</strong> le lași deoparte, înmulțești restul și <strong>pui toate zerourile la final</strong> (340 × 20 → 34×2 = 68 → <strong>6.800</strong>)!",
        "tip": "Când al doilea număr are <strong>0 la mijloc</strong> (ex. <strong>235 × 104</strong>), rândul lui 0 se sare, deci rândul sutelor se mută cu <strong>2 coloane la stânga</strong> (pui „00”)!",
        "work_kicker": "Cele 2 cazuri speciale cu zero", "work_class": "Clasa a IV-a · Înmulțire",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Zerouri la final</div><div class="ex">340 × 20 = (34×2) + 00 = <strong>6.800</strong><br>450 × 300 = (45×3) + 000 = <strong>135.000</strong></div></div>
          <div class="box-card"><div class="tag">Zero la mijloc: 235 × 104</div><div class="ex">235 × 4 = 940<br>235 × 100 = 23.500<br>Total = <strong>24.440</strong></div></div>
        </div>
        """,
        "trap": {"no": "La 235 × 104 muți al doilea rând cu doar o coloană (2.350 + 940 = 3.290)", "yes": "1 este la SUTE → muți cu 2 coloane (23.500 + 940 = 24.440)!", "note": "Verifică din ochi: 235 × 100 = 23.500, deci rezultatul trece sigur de 23.500."},
    },
    # p. 12
    {
        "subject": "mate", "tag": "Matematică · Împărțire",
        "title": "Împărțirea la 1 cifră (cu 0 la cât)",
        "rule": "Împarți de la <strong>STÂNGA la dreapta</strong>. De fiecare dată când cobori o cifră și numărul format e <strong>mai mic decât împărțitorul</strong>, pui <strong>0 la cât</strong> și cobori cifra următoare!",
        "tip": "Fă proba rapidă <strong>Cât × Împărțitor = Deîmpărțit</strong> ca să fii sigur că n-ai uitat un 0 la cât!",
        "work_kicker": "Exemplu-capcană: 824 : 4 și 1.525 : 5", "work_class": "Clasa a IV-a · Împărțire",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">824 : 4 = 206</div><p class="desc">1) 8 : 4 = <strong>2</strong><br>2) Coborâm 2: 2 : 4 = <strong>0</strong>!<br>3) Coborâm 4 → 24 : 4 = <strong>6</strong></p><div class="ex">Probă: 206 × 4 = 824 ✓</div></div>
          <div class="box-card"><div class="tag">1.525 : 5 = 305</div><p class="desc">1) 15 : 5 = <strong>3</strong><br>2) Coborâm 2: 2 : 5 = <strong>0</strong>!<br>3) Coborâm 5 → 25 : 5 = <strong>5</strong></p><div class="ex">Probă: 305 × 5 = 1.525 ✓</div></div>
        </div>
        """,
        "trap": {"no": "824 : 4 = 26 (ai uitat 0 la cât!)", "yes": "824 : 4 = 206 (800 : 4 = 200, nu 20!)", "note": "Estimarea (800 : 4 = 200) prinde imediat un 0 lipsă din cât!"},
    },
    # p. 13
    {
        "subject": "mate", "tag": "Matematică · Împărțire",
        "title": "Teorema împărțirii cu rest (D = Î × C + R)",
        "rule": "În orice împărțire cu rest: <strong>D = Î × C + R</strong> și obligatoriu <strong>0 ≤ R &lt; Î</strong>! Cel mai mare rest posibil este <strong>Î - 1</strong>.",
        "tip": "Exemplu clasic de test: <em>„La împărțirea la 7, care sunt toate resturile posibile?”</em> → <strong>0, 1, 2, 3, 4, 5, 6</strong> (cel mai mare rest nenul e 6)!",
        "work_kicker": "Cum aplici teorema la probleme", "work_class": "Clasa a IV-a · Împărțire",
        "body_html": """
        <div class="box-card" style="text-align:center; background:var(--mate-pale); border-color:var(--mate-badge);">
          <div class="big" style="color:var(--mate-dark); font-size:15pt;">D = Î × C + R &nbsp;&nbsp;(R &lt; Î)</div>
        </div>
        <div class="box-card">
          <div class="tag">Problemă tip EN IV: Suma resturilor posibile la împărțirea la 5</div>
          <p class="desc">Resturile mai mici decât 5 sunt <strong>0, 1, 2, 3, 4</strong> → Suma = 0+1+2+3+4 = <strong>10</strong>.</p>
        </div>
        """,
        "trap": {"no": "Spui că restul maxim la împărțirea la 8 este 8", "yes": "Restul maxim la împărțirea la 8 este 7 (8 - 1)!", "note": "Dacă ar rămâne rest 8, s-ar mai împărți o dată la 8 și restul ar fi 0."},
    },
    # p. 14
    {
        "subject": "mate", "tag": "Matematică · Împărțire",
        "title": "Împărțirea la 10, 100, 1000 și la 2 cifre",
        "rule": "La <strong>:10, :100, :1000</strong> tai același număr de zerouri din ambele numere. La <strong>împărțirea la 2 cifre</strong>, estimezi cifra câtului rotunjind împărțitorul!",
        "tip": "Exemplu <strong>768 : 24</strong>: 24 e aproape de 25 → de câte ori intră 24 în 76? De <strong>3 ori</strong> (3×24 = 72)!",
        "work_kicker": "Pas cu pas: 768 : 24", "work_class": "Clasa a IV-a · Împărțire",
        "body_html": """
        <div class="step-list">
          <div class="step-item"><div class="step-dot">1</div><p>Luăm primele 2 cifre (<strong>76</strong>): 76 : 24 ≈ <strong>3</strong>. Verificăm: 3 × 24 = 72. Rest: 76 - 72 = <strong>4</strong>.</p></div>
          <div class="step-item"><div class="step-dot">2</div><p>Îl coborâm pe 8 → <strong>48</strong>: 48 : 24 = <strong>2</strong> (2 × 24 = 48, rest 0).</p></div>
          <div class="step-item"><div class="step-dot">3</div><p>Rezultat: <strong>768 : 24 = 32</strong>. Probă: 32 × 24 = 768 ✓!</p></div>
        </div>
        """,
        "trap": {"no": "La 76 : 24 pui 4 (4×24 = 96 > 76) sau 2 (rest 28 > 24)", "yes": "Dacă produsul e prea mare, scazi 1 din cât; dacă restul ≥ împărțitorul, aduni 1 la cât!", "note": "La 4.500 : 100 tai 2 zerouri → 45!"},
    },
    # p. 15
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Aflarea necunoscutei (toate cele 4 operații)",
        "rule": "Verifică mereu ce operație leagă necunoscuta <strong>a</strong> și aplică <strong>operația inversă</strong> (excepție: când <strong>a</strong> e scăzător sau împărțitor, rămâne scădere / împărțire!).",
        "tip": "Cele 2 capcane clasice: <strong>b - a = c → a = b - c</strong> și <strong>b : a = c → a = b : c</strong>!",
        "work_kicker": "Tabelul celor 6 cazuri de bază", "work_class": "Clasa a IV-a · Ecuații",
        "body_html": """
        <table class="info-table">
          <tr><th>Ecuație</th><th>Cum îl afli pe a</th><th>Exemplu</th></tr>
          <tr><td><strong>a + b = c</strong></td><td>a = c - b</td><td>a + 120 = 500 → a = 380</td></tr>
          <tr><td><strong>a - b = c</strong> / <strong>b - a = c</strong></td><td>a = c + b &nbsp;/&nbsp; a = b - c</td><td>a - 40 = 60 → 100 · 90 - a = 30 → 60</td></tr>
          <tr><td><strong>a × b = c</strong></td><td>a = c : b</td><td>a × 15 = 90 → a = 6</td></tr>
          <tr><td><strong>a : b = c</strong> / <strong>b : a = c</strong></td><td>a = c × b &nbsp;/&nbsp; a = b : c</td><td>a : 8 = 12 → 96 · 96 : a = 8 → 12</td></tr>
        </table>
        """,
        "trap": {"no": "La 96 : a = 8 faci a = 96 × 8", "yes": "96 : a = 8 → a = 96 : 8 = 12 (96 : 12 = 8 ✓)", "note": "Înlocuiește mereu rezultatul găsit în ecuația de la început!"},
    },
    # p. 16
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Ordinea operațiilor cu paranteze ( ) și [ ]",
        "rule": "Ordinea strictă: <strong>1) Paranteze rotunde ( )</strong> → <strong>2) Paranteze pătrate [ ]</strong> → <strong>3) × și :</strong> → <strong>4) + și -</strong> (de la stânga la dreapta)!",
        "tip": "Când dispar parantezele rotunde ( ), parantezele pătrate [ ] se pot transforma în paranteze rotunde ( )!",
        "work_kicker": "Exemplu: 100 - [48 : (12 - 4) + 14] × 2", "work_class": "Clasa a IV-a · Paranteze",
        "body_html": f"""
        <div class="box-card" style="padding:1.5mm 2mm;">
          <div class="tag">Piramida priorității (de la paranteza interioară spre exterior!)</div>
          {order_of_ops_stairs_svg(with_brackets=True)}
        </div>
        <div class="box-card" style="padding:1.4mm 2mm;">
          <div class="tag">Exemplu: 50 - [20 - (6 + 4) : 2] × 2</div>
          <p class="desc">1. <strong>(6+4)=10</strong> → 2. <strong>[20 - 10:2] = [20 - 5] = 15</strong> → 3. 15×2 = 30 → 4. 50 - 30 = <strong>20</strong></p>
        </div>
        """,
        "trap": {"no": "La 100 - 20 × 2 faci întâi 100 - 20 = 80 → 160", "yes": "× are prioritate față de - : 100 - 40 = 60!", "note": "Nu sări etape - scrie fiecare pas dedesubt cu semnul „=” aliniat."},
    },
    # p. 17
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Ecuații complexe (desfacerea pas cu pas)",
        "rule": "Încercuiește <strong>cel mai mare bloc</strong> care îl conține pe <strong>a</strong> și desfă operațiile din <strong>exterior spre interior</strong>, exact invers față de ordinea operațiilor!",
        "tip": "Gândește-te la o ceapă: cureți întâi foaia de afară, apoi următoarea, până ajungi la <strong>a</strong>!",
        "work_kicker": "Pas cu pas: 2 × (a + 15) - 10 = 50", "work_class": "Clasa a IV-a · Ecuații",
        "body_html": """
        <div class="step-list">
          <div class="step-item"><div class="step-dot">1</div><p>Desfacem „- 10”: 2 × (a + 15) = 50 + 10 = <strong>60</strong>.</p></div>
          <div class="step-item"><div class="step-dot">2</div><p>Desfacem „2 ×”: a + 15 = 60 : 2 = <strong>30</strong>.</p></div>
          <div class="step-item"><div class="step-dot">3</div><p>Desfacem „+ 15”: a = 30 - 15 → <strong>a = 15</strong>. Probă: 2×(15+15)-10 = 50 ✓!</p></div>
        </div>
        """,
        "trap": {"no": "Împarți 50 la 2 înainte să scapi de „- 10”", "yes": "Scapi întâi de ultima operație din afară (- 10), apoi de × 2, apoi de + 15!", "note": "Verificarea finală prin înlocuire îți garantează punctajul maxim."},
    },
    # p. 18
    {
        "subject": "mate", "tag": "Metode de probleme · 1/4",
        "title": "Metoda figurativă I: Suma / Diferența și raportul",
        "rule": "Desenezi <strong>1 segment</strong> pentru numărul mic și <strong>k segmente egale</strong> pentru numărul mare (de k ori mai mare). La <strong>sumă</strong>, împarți la <strong>k + 1</strong>; la <strong>diferență</strong>, împarți la <strong>k - 1</strong>!",
        "tip": "Exemplu cu diferență: <em>al doilea e de 4 ori mai mare și diferența lor e 27</em> → 4 - 1 = <strong>3 segmente = 27</strong> → 1 segment = <strong>9</strong>!",
        "work_kicker": "Diferența a două numere e 27; unul e de 4 ori mai mare", "work_class": "Clasa a IV-a · Metode",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Diferența = 27, unul e de 4 ori mai mare decât celălalt</div>
          {figurative_ratio_svg(mult=4, diff="27")}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">La SUMĂ (k + 1 segmente)</div><p class="desc">Împarți suma la <strong>k + 1</strong> (nu uita segmentul primului număr!).</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">La DIFERENȚĂ (k - 1 segmente)</div><p class="desc">27 : (4 - 1) = <strong>9</strong> (Nr. 1) → Nr. 2 = 9 × 4 = <strong>36</strong> (36-9=27 ✓)</p></div>
        </div>
        """,
        "trap": {"no": "La diferență împarți 27 la 4 (sau la 5)", "yes": "La DIFERENȚĂ scazi segmentele: 4 - 1 = 3 segmente → 27 : 3 = 9!", "note": "Sumă → aduni segmentele; Diferență → scazi segmentele!"},
    },
    # p. 19
    {
        "subject": "mate", "tag": "Metode de probleme · 1/4",
        "title": "Metoda figurativă II: Suma și diferența (3 numere)",
        "rule": "Când ai 3 numere cu suma cunoscută și diferențe între ele, <strong>egalezi toate segmentele</strong> scăzând surplusurile din sumă, apoi împarți la <strong>3</strong>!",
        "tip": "Atenție la al treilea număr: dacă al doilea e cu 5 mai mare decât primul, iar al treilea cu 4 mai mare decât al doilea, atunci al treilea are surplus <strong>5 + 4 = 9</strong>!",
        "work_kicker": "Exemplu: a+b+c = 44; b = a+5; c = b+4", "work_class": "Clasa a IV-a · Metode",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Principiul egalării segmentelor (scazi surplusurile, apoi împarți!)</div>
          {figurative_sum_diff_svg("Nr. 1", "Nr. 2", "6", "30")}
        </div>
        <div class="box-card" style="padding:1.4mm 2mm;">
          <div class="tag">La 3 numere (ex: S = 50, al 2-lea cu 4 mai mare, al 3-lea cu 10 mai mare decât primul)</div>
          <p class="desc">1. Scoatem ambele surplusuri: 50 - (4 + 10) = <strong>36</strong> (3 segmente egale).<br>
          2. Primul = 36 : 3 = <strong>12</strong> · Al 2-lea = 12+4 = <strong>16</strong> · Al 3-lea = 12+10 = <strong>22</strong> (12+16+22=50 ✓)</p>
        </div>
        """,
        "trap": {"no": "Scazi doar 5 + 4 = 9 din 44 (uiți că și c are +5 de la b!)", "yes": "c este cu 5 + 4 = 9 mai mare decât a → total surplus = 5 + 9 = 14!", "note": "Desenul cu segmente îți arată imediat ambele bucăți (+5 și +4) pe al treilea rând!"},
    },
    # p. 20
    {
        "subject": "mate", "tag": "Metode de probleme · 2/4",
        "title": "Metoda mersului invers",
        "rule": "O folosești când știi <strong>rezultatul de la final</strong> și vrei să afli <strong>cu cât ai plecat la început</strong>. Mergi din spate în față, făcând <strong>operația inversă</strong> la fiecare pas!",
        "tip": "Cheltuit (-) devine <strong>+</strong>; jumătate (:2) devine <strong>×2</strong>; dublat (×2) devine <strong>:2</strong>!",
        "work_kicker": "Exemplu: A cheltuit jumătate și încă 8 lei; i-au rămas 12 lei", "work_class": "Clasa a IV-a · Mersul invers",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Mergi pe săgeți ÎNAPOI, schimbând fiecare operație cu inversa ei!</div>
          {reverse_method_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Perechi inverse</div><p class="desc"><strong>+ ↔ -</strong> &nbsp;&nbsp;·&nbsp;&nbsp; <strong>× ↔ :</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Verificare rapidă</div><p class="desc">5 × 3 = 15 → 15 + 4 = <strong>19 ✓</strong></p></div>
        </div>
        """,
        "trap": {"no": "Înmulțești 12 cu 2 și apoi aduni 8 (12×2+8 = 32 → greșit!)", "yes": "Întâi desfaci ULTIMA acțiune (+8 → 20), apoi pe prima (×2 → 40)!", "note": "Proba de la început spre final îți arată imediat dacă ordinea inversă a fost corectă."},
    },
    # p. 21
    {
        "subject": "mate", "tag": "Metode de probleme · 3/4",
        "title": "Metoda comparației (eliminarea unei mărimi)",
        "rule": "Scrii cele două relații <strong>una sub alta</strong>. Dacă o mărime are <strong>același număr</strong> în ambele rânduri, scazi rândul mic din rândul mare și dispare o necunoscută!",
        "tip": "Dacă nicio mărime nu e la fel, <strong>înmulțești un rând întreg</strong> ca să egalezi una dintre mărimi!",
        "work_kicker": "Exemplu: 3 mere + 2 pere = 22 de lei · 3 mere + 5 pere = 37 de lei", "work_class": "Clasa a IV-a · Comparația",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Elimini mărimea identică și rămâi cu o singură necunoscută!</div>
          {comparison_method_svg()}
        </div>
        <div class="box-card" style="padding:1.3mm 2mm; text-align:center;">
          <p class="desc">Apoi înlocuiești 1 pară = 5 lei în rândul 1: 3 mere + 10 lei = 22 lei → 3 mere = 12 lei → <strong>1 măr = 4 lei ✓</strong></p>
        </div>
        """,
        "trap": {"no": "Înmulțești doar un produs dintr-un rând, uitând prețul total", "yes": "Când dublezi un rând, dublezi TOATE numerele din acel rând (și totalul)!", "note": "Metoda comparației apare foarte des la olimpiade și EN IV."},
    },
    # p. 22
    {
        "subject": "mate", "tag": "Metode de probleme · 4/4",
        "title": "Reducerea la unitate și probleme de mișcare",
        "rule": "La reducerea la unitate afli întâi pentru <strong>1 obiect / 1 oră / 1 muncitor</strong>. La mișcare: <strong>Distanța = Viteza × Timpul</strong>!",
        "tip": "Exemplu: dacă o mașină merge cu <strong>60 km pe oră</strong> timp de <strong>3 ore</strong>, parcurge 60 × 3 = <strong>180 km</strong>!",
        "work_kicker": "Două tipuri clasice de probleme", "work_class": "Clasa a IV-a · Probleme",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Reducerea la 1 unitate (stânga) + Triunghiul mișcării D = V × T (dreapta)</div>
          {unit_reduction_svg(with_motion=True)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Formule din triunghi</div><p class="desc"><strong>D = V × T</strong> &nbsp;·&nbsp; <strong>V = D : T</strong> &nbsp;·&nbsp; <strong>T = D : V</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Exemplu rapid</div><p class="desc">240 km în 4 ore → V = 240 : 4 = <strong>60 km/h</strong></p></div>
        </div>
        """,
        "trap": {"no": "Aduni viteza cu timpul (60 + 3)", "yes": "Distanța = Viteza × Timpul (60 × 3 = 180 km)!", "note": "Verifică unitățile: dacă viteza e în km/h, timpul trebuie să fie în ore!"},
    },
    # p. 23
    {
        "subject": "mate", "tag": "Matematică · Fracții",
        "title": "Fracții subunitare, echiunitare, supraunitare",
        "rule": "<strong>Subunitară (&lt; 1):</strong> sus &lt; jos (3/5). <strong>Echiunitară (= 1):</strong> sus = jos (5/5). <strong>Supraunitară (&gt; 1):</strong> sus &gt; jos (7/5 - mai mult decât un întreg)!",
        "tip": "<strong>7/5</strong> înseamnă o pizza întreagă (5/5) + încă 2 felii (2/5) = <strong>1 întreg și 2/5</strong>!",
        "work_kicker": "Cele 3 tipuri de fracții", "work_class": "Clasa a IV-a · Fracții",
        "body_html": f"""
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
        """,
        "trap": {"no": "Crezi că nu există fracție cu numărul de sus mai mare", "yes": "Există! 7/5 înseamnă 1 întreg și încă 2 cincimi (1 2/5).", "note": "O fracție supraunitară este întotdeauna mai mare decât orice fracție subunitară."},
    },
    # p. 24
    {
        "subject": "mate", "tag": "Matematică · Fracții",
        "title": "Fracții echivalente și fracția dintr-un număr",
        "rule": "<strong>Fracțiile echivalente</strong> au aceeași valoare (<strong>1/2 = 2/4 = 3/6</strong> - înmulțești sau împarți și sus, și jos cu același număr). Ca să afli <strong>3/5 din 40</strong>: <strong>împarți la numitor (5)</strong> și <strong>înmulțești cu numărătorul (3)</strong>!",
        "tip": "<strong>3/5 din 40</strong> → 40 : 5 = 8 (atât face 1/5) → 8 × 3 = <strong>24</strong>!",
        "work_kicker": "Cum calculezi o fracție dintr-un număr", "work_class": "Clasa a IV-a · Fracții",
        "body_html": f"""
        <div class="box-card" style="padding:1.5mm 2mm;">
          <div class="tag">Fracții echivalente (aceeași bucată din întreg: 1/2 = 2/4 = 4/8)</div>
          {fraction_compare_bars_svg()}
        </div>
        <div class="box-card" style="padding:1.4mm 2mm;">
          <div class="tag">Cum afli fracția dintr-un număr: 3/4 din 20</div>
          <p class="desc">1. Împarți la numitor (jos): <strong>20 : 4 = 5</strong> (un sfert) → 2. Înmulțești cu numărătorul (sus): <strong>5 × 3 = 15</strong>.</p>
        </div>
        """,
        "trap": {"no": "La 3/5 din 40 împarți la 3 și înmulțești cu 5", "yes": "Întâi ÎMPARȚI la numărul de jos (numitor), apoi ÎNMULȚEȘTI cu numărul de sus (numărător)!", "note": "Formula scurtă: a/b din N = (N : b) × a."},
    },
    # p. 25
    {
        "subject": "mate", "tag": "Matematică · Fracții",
        "title": "Compararea fracțiilor",
        "rule": "<strong>1) Același numitor:</strong> mai mare e cea cu numărătorul mai mare (7/9 &gt; 4/9). <strong>2) Același numărător:</strong> mai mare e cea cu numitorul mai mic (3/4 &gt; 3/8). <strong>3) Față de 1:</strong> supraunitară &gt; 1 &gt; subunitară!",
        "tip": "Poți compara rapid și față de <strong>jumătate (1/2)</strong>: 5/8 e mai mare decât jumătate (4/8), iar 2/6 e mai mică decât jumătate (3/6) → <strong>5/8 &gt; 2/6</strong>!",
        "work_kicker": "Cele 3 reguli de comparare", "work_class": "Clasa a IV-a · Fracții",
        "body_html": f"""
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
        """,
        "trap": {"no": "5/10 > 5/6 (pentru că 10 > 6)", "yes": "5/10 < 5/6 (la același numărător, numitorul mai mic face felii mai mari!)", "note": "Verifică: 5/10 = jumătate, dar 5/6 e aproape un întreg!"},
    },
    # p. 26
    {
        "subject": "mate", "tag": "Matematică · Fracții",
        "title": "Adunarea și scăderea fracțiilor (același numitor)",
        "rule": "Când fracțiile au <strong>același numitor</strong>, aduni sau scazi <strong>DOAR numărătorii (sus)</strong>, iar <strong>numitorul (jos) rămâne neschimbat</strong>!",
        "tip": "<strong>3/8 + 2/8 = 5/8</strong> (3 optimi + 2 optimi = 5 optimi - niciodată 5/16!).",
        "work_kicker": "Exemple lucrate", "work_class": "Clasa a IV-a · Fracții",
        "body_html": f"""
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
        """,
        "trap": {"no": "2/7 + 4/7 = 6/14 (ai adunat și numitorii!)", "yes": "2/7 + 4/7 = 6/7 (numitorul NU se adună și NU se scade niciodată!)", "note": "Numitorul e ca unitatea de măsură: 2 mere + 4 mere = 6 mere (nu 6 „mere-mere”!)."},
    },
    # p. 27
    {
        "subject": "mate", "tag": "Matematică · Fracții",
        "title": "Întregul și fracțiile (scăderea din 1)",
        "rule": "Întregul <strong>1</strong> se poate scrie ca o fracție cu același număr sus și jos, ales după numitorul de care ai nevoie: <strong>1 = 4/4 = 7/7 = 10/10</strong>!",
        "tip": "Exemplu: <em>„Radu a citit 3/8 din carte. Ce fracție mai are de citit?”</em> → <strong>1 - 3/8 = 8/8 - 3/8 = 5/8</strong>!",
        "work_kicker": "Cum transformi întregul în fracție", "work_class": "Clasa a IV-a · Fracții",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Transformi 1 în fracție cu același numitor (8/8), apoi scazi!</div>
          {fraction_whole_minus_svg(3, 8)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Scădere din 1 întreg</div><p class="desc">1 - 2/5 = 5/5 - 2/5 = <strong>3/5</strong><br>1 - 7/12 = 12/12 - 7/12 = <strong>5/12</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Întregi din supraunitare</div><p class="desc">9/4 = 8/4 + 1/4 = <strong>2 întregi și 1/4</strong></p></div>
        </div>
        """,
        "trap": {"no": "1 - 3/8 = 2/8", "yes": "1 = 8/8 → 8/8 - 3/8 = 5/8!", "note": "Alege pentru „1” exact numitorul celeilalte fracții."},
    },
    # p. 28 (OMEN 5003/2014: Unghiuri, cercul si axa de simetrie)
    {
        "subject": "mate", "tag": "Matematică · Geometrie",
        "title": "Unghiuri, cercul și axa de simetrie",
        "rule": "<strong>Unghiul</strong> poate fi <strong>drept</strong> (exact cât colțul echerului), <strong>ascuțit</strong> (mai mic decât cel drept) sau <strong>obtuz</strong> (mai mare). <strong>Axa de simetrie</strong> împarte o figură în două jumătăți care se suprapun perfect prin îndoire!",
        "tip": "<strong>Cercul</strong> are un <strong>centru (O)</strong> și o <strong>rază (r)</strong> - distanța de la centru la margine. Diametrul = <strong>2 × raza</strong>!",
        "work_kicker": "Recapitulare vizuală de geometrie", "work_class": "Clasa a IV-a · Geometrie",
        "body_html": """
        <div class="grid-3">
          <div class="box-card" style="text-align:center;">
            <div class="tag">Cele 3 unghiuri</div>
            <svg viewBox="0 0 112 48" width="104" height="44" style="margin:0.8mm auto; display:block;">
              <polyline points="8,12 8,38 32,38" fill="none" stroke="#2B9FD6" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
              <rect x="8" y="30" width="8" height="8" fill="none" stroke="#2B9FD6" stroke-width="1.3"/>
              <polyline points="56,14 42,38 66,38" fill="none" stroke="#D94C7A" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
              <polyline points="74,22 88,38 106,38" fill="none" stroke="#7F5AC9" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
            <p class="desc">Drept · Ascuțit · Obtuz</p>
          </div>
          <div class="box-card" style="text-align:center;">
            <div class="tag">Cercul (O, rază)</div>
            <svg viewBox="0 0 70 48" width="66" height="44" style="margin:0.8mm auto; display:block;">
              <circle cx="35" cy="24" r="19" fill="#EAF7FD" stroke="#2B9FD6" stroke-width="2"/>
              <line x1="35" y1="24" x2="54" y2="24" stroke="#D94C7A" stroke-width="2"/>
              <circle cx="35" cy="24" r="2.5" fill="#2C2847"/>
              <text x="44" y="20" font-size="8" font-weight="700" fill="#D94C7A">r</text>
            </svg>
            <p class="desc">Centru O · Raza r</p>
          </div>
          <div class="box-card" style="text-align:center;">
            <div class="tag">Axe de simetrie</div>
            <p class="desc" style="line-height:1.55; margin-top:1.5mm;"><strong>Pătrat:</strong> 4 axe<br><strong>Dreptunghi:</strong> 2 axe<br><strong>Cerc:</strong> o infinitate!</p>
          </div>
        </div>
        """,
        "trap": {"no": "Crezi că diagonala dreptunghiului este axă de simetrie", "yes": "La dreptunghi, DOAR liniile prin mijlocul laturilor sunt axe de simetrie (2 axe)!", "note": "Dacă îndoi o foaie A4 pe diagonală, colțurile NU se suprapun - doar la pătrat se suprapun!"},
    },
    # p. 29
    {
        "subject": "mate", "tag": "Matematică · Geometrie",
        "title": "Drepte paralele (∥) și perpendiculare (⊥)",
        "rule": "<strong>Dreptele paralele (a ∥ b)</strong> nu se întâlnesc niciodată (ca șinele de tren!). <strong>Dreptele perpendiculare (a ⊥ b)</strong> se taie formând <strong>4 unghiuri drepte</strong> (ca un plus +)!",
        "tip": "Verifici perpendicularitatea imediat cu <strong>colțul drept al echerului</strong>!",
        "work_kicker": "Reprezentare vizuală", "work_class": "Clasa a IV-a · Geometrie",
        "body_html": """
        <div class="grid-2">
          <div class="box-card" style="text-align:center;">
            <div class="tag">Drepte paralele (a ∥ b)</div>
            <svg viewBox="0 0 140 54" width="126" height="48" style="margin:1mm auto; display:block;">
              <line x1="12" y1="16" x2="128" y2="16" stroke="#2B9FD6" stroke-width="2.2"/>
              <line x1="12" y1="38" x2="128" y2="38" stroke="#2B9FD6" stroke-width="2.2"/>
            </svg>
            <p class="desc">Păstrează mereu aceeași distanță.</p>
          </div>
          <div class="box-card" style="text-align:center;">
            <div class="tag">Drepte perpendiculare (a ⊥ b)</div>
            <svg viewBox="0 0 140 54" width="126" height="48" style="margin:1mm auto; display:block;">
              <line x1="18" y1="34" x2="122" y2="34" stroke="#D94C7A" stroke-width="2.2"/>
              <line x1="70" y1="6" x2="70" y2="50" stroke="#D94C7A" stroke-width="2.2"/>
              <rect x="70" y="24" width="10" height="10" fill="none" stroke="#2C2847" stroke-width="1.2"/>
            </svg>
            <p class="desc">Formează unghi drept (90°).</p>
          </div>
        </div>
        """,
        "trap": {"no": "Orice două drepte care se taie sunt perpendiculare", "yes": "Sunt perpendiculare DOAR dacă formează unghi DREPT!", "note": "Laturile opuse ale unui dreptunghi sunt paralele; laturile vecine sunt perpendiculare."},
    },
    # p. 29
    {
        "subject": "mate", "tag": "Matematică · Geometrie",
        "title": "Patrulatere: pătrat, dreptunghi, romb, paralelogram",
        "rule": "<strong>Patrulaterul</strong> este un poligon cu <strong>4 laturi</strong>. Le deosebim după <strong>laturi egale</strong>, <strong>laturi paralele</strong> și <strong>unghiuri drepte</strong>.",
        "tip": "<strong>Rombul</strong> are toate cele 4 laturi egale (ca un pătrat „aplecat”), dar unghiurile lui nu sunt neapărat drepte!",
        "work_kicker": "Comparația celor 4 patrulatere", "work_class": "Clasa a IV-a · Geometrie",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Cele 4 patrulatere din clasa a IV-a</div>
          {quadrilaterals_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Cu 4 unghiuri drepte (90°)</div><p class="desc"><strong>Pătrat:</strong> 4 laturi egale<br><strong>Dreptunghi:</strong> laturi opuse egale</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Fără unghiuri drepte obligatorii</div><p class="desc"><strong>Romb:</strong> 4 laturi egale („pătrat aplecat”)<br><strong>Paralelogram:</strong> opuse egale &amp; paralele</p></div>
        </div>
        """,
        "trap": {"no": "Orice romb este pătrat", "yes": "Orice pătrat este romb, dar un romb fără unghiuri drepte NU e pătrat!", "note": "Pătratul este „campionul”: e și dreptunghi, și romb, și paralelogram!"},
    },
    # p. 30
    {
        "subject": "mate", "tag": "Matematică · Geometrie",
        "title": "Perimetrul (formule și aplicații)",
        "rule": "<strong>Perimetrul (P)</strong> = suma tuturor laturilor (conturul figurii). <strong>Pătrat/Romb:</strong> P = 4 × l. <strong>Dreptunghi/Paralelogram:</strong> P = 2 × (L + l).",
        "tip": "Dacă știi perimetrul dreptunghiului, <strong>semiperimetrul P : 2 = L + l</strong>! Așa rezolvi ușor problemele cu segmente!",
        "work_kicker": "Aflarea dimensiunilor din perimetru", "work_class": "Clasa a IV-a · Perimetrul",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2.2mm;">
          {perimeter_unrolled_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Pătrat / Romb</div><div class="ex">P = 4 × l · l = P : 4</div></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Dreptunghi</div><div class="ex">P = 2×(L+l) · L+l = P:2</div></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Triunghi</div><div class="ex">P = a + b + c</div></div>
        </div>
        """,
        "trap": {"no": "Împarți direct P = 48 la 4 segmente (uiți să împarți întâi la 2!)", "yes": "La dreptunghi, P are 2 lungimi + 2 lățimi → împarte ÎNTÂI P la 2 ca să obții L + l!", "note": "Verifică mereu: 2 × (18 + 6) = 2 × 24 = 48 cm ✓."},
    },
    # p. 31
    {
        "subject": "mate", "tag": "Matematică · Geometrie",
        "title": "Aria pătratului și a dreptunghiului",
        "rule": "<strong>Aria (A)</strong> măsoară <strong>suprafața din interior</strong> (câte pătrățele de 1×1 încap înăuntru!). <strong>Pătrat:</strong> A = l × l. <strong>Dreptunghi:</strong> A = L × l.",
        "tip": "Unitățile de arie au un mic „2” sus (pătrat): <strong>cm²</strong> (centimetri pătrați), <strong>m²</strong> (metri pătrați)!",
        "work_kicker": "Formule și exemple calculate", "work_class": "Clasa a IV-a · Aria",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2.4mm;">
          <div class="tag">Cum acoperi suprafața cu pătrățele de 1 cm²</div>
          {area_grid_svg(5, 3)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.8mm 2.4mm;"><div class="tag">Aria pătratului</div><div class="ex">A = l × l &nbsp;(l = 6 cm → A = <strong>36 cm²</strong>)</div></div>
          <div class="box-card" style="padding:1.8mm 2.4mm;"><div class="tag">Aria dreptunghiului</div><div class="ex">A = L × l &nbsp;(8 × 3 → A = <strong>24 cm²</strong>)</div></div>
        </div>
        """,
        "trap": {"no": "Aria pătratului cu l = 6 cm este 4 × 6 = 24 cm", "yes": "4 × 6 = 24 cm este PERIMETRUL; ARIA este 6 × 6 = 36 cm²!", "note": "Dacă știi aria dreptunghiului (40 m²) și L (8 m), afli lățimea: l = 40 : 8 = 5 m!"},
    },
    # p. 32
    {
        "subject": "mate", "tag": "Matematică · Geometrie",
        "title": "Perimetru vs. arie (cum să nu le încurci niciodată)",
        "rule": "<strong>Perimetrul</strong> = <strong>gardul</strong> din jurul curții (aduni laturile → cm, m). <strong>Aria</strong> = <strong>iarba / gresia</strong> din interior (înmulțești L × l → cm², m²).",
        "tip": "Când problema întreabă <em>„câți metri de gard / ramă”</em> → <strong>Perimetru</strong>. Când întreabă <em>„câți m² de covor / gresie / perete de vopsit”</em> → <strong>Arie</strong>!",
        "work_kicker": "Comparație pe același dreptunghi (L = 7 m, l = 4 m)", "work_class": "Clasa a IV-a · Sinteză",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Diferența vizuală: GARDUL (contur) vs. PODEAUA (interior)</div>
          {perimeter_vs_area_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Perimetru (L = 7 m, l = 4 m)</div><p class="desc">P = 2 × (7 + 4) = <strong>22 m</strong> (simplu)</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Arie (L = 7 m, l = 4 m)</div><p class="desc">A = 7 × 4 = <strong>28 m²</strong> (pătrați!)</p></div>
        </div>
        """,
        "trap": {"no": "Crezi că două figuri cu același perimetru au și aceeași arie", "yes": "Pătrat 5×5 (P=20, A=25) vs Dreptunghi 8×2 (P=20, A=16) - același perimetru, arii diferite!", "note": "Citește atent cuvântul-cheie: gard/contur = P; suprafață/acoperire = A."},
    },
    # p. 33
    {
        "subject": "mate", "tag": "Matematică · Geometrie",
        "title": "Corpuri geometrice (3D) și desfășurarea cubului",
        "rule": "Corpurile 3D din clasa a IV-a: <strong>cub, cuboid, piramidă, cilindru, con, sferă</strong>. Dacă tai un cub pe muchii și îl întinzi pe masă, obții <strong>desfășurarea cubului</strong> (6 pătrate legate).",
        "tip": "Cea mai cunoscută desfășurare a cubului are forma unei <strong>cruci</strong> (4 pătrate pe verticală + 1 stânga + 1 dreapta).",
        "work_kicker": "Desfășurarea cubului și volumul intuitiv", "work_class": "Clasa a IV-a · Geometrie 3D",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.8mm;"><div class="tag">Cub</div>{solid_3d_svg("cub", 74, labeled=True)}<p class="desc">6 fețe pătrate · 12 muchii · 8 vârfuri</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;"><div class="tag">Paralelipiped</div>{solid_3d_svg("cuboid", 74)}<p class="desc">6 fețe dreptunghiulare · 12 muchii</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;"><div class="tag">Cilindru</div>{solid_3d_svg("cilindru", 74)}<p class="desc">2 baze cerc + față curbată</p></div>
        </div>
        <div class="grid-2">
          <div class="box-card" style="display:flex; align-items:center; gap:2.5mm; padding:1.6mm 2.2mm;">{solid_3d_svg("con", 46)}<div><div class="tag">Con</div><p class="desc">1 bază cerc, 1 vârf</p></div></div>
          <div class="box-card" style="display:flex; align-items:center; gap:2.5mm; padding:1.6mm 2.2mm;">{solid_3d_svg("sfera", 46)}<div><div class="tag">Sferă</div><p class="desc">Toate punctele egal depărtate de centru</p></div></div>
        </div>
        """,
        "trap": {"no": "Înmulțești muchia cu 6 ca să afli lungimea tuturor muchiilor cubului", "yes": "Cubul are 6 fețe, dar 12 MUCHII (12 × muchia)!", "note": "Nu confunda fețele (6), muchiile (12) și vârfurile (8)."},
    },
    # p. 34
    {
        "subject": "mate", "tag": "Matematică · Transformări",
        "title": "Transformări de lungime (km → mm)",
        "rule": "Pe scara lungimii, <strong>fiecare treaptă coborâtă = ×10</strong> (adaugi un 0), iar <strong>fiecare treaptă urcată = :10</strong> (tai un 0)!",
        "tip": "<strong>Scara:</strong> km → hm → dam → <strong>m</strong> → dm → cm → mm (7 trepte, câte ×10 între ele!).",
        "work_kicker": "Cum transformi fără greșeală", "work_class": "Clasa a IV-a · Măsurări",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Scara lungimii (1 treaptă = ×10 sau :10)</div>
          {unit_stairs_svg(["km", "hm", "dam", "m", "dm", "cm", "mm"], 3)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Din mare în mic (×)</div><p class="desc">3 km = <strong>3.000 m</strong> · 4 m = <strong>400 cm</strong> · 7 cm = <strong>70 mm</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Din mic în mare (:)</div><p class="desc">5.000 m = <strong>5 km</strong> · 600 cm = <strong>6 m</strong> · 2 m 35 cm = <strong>235 cm</strong></p></div>
        </div>
        """,
        "trap": {"no": "3 m + 40 cm = 43 cm", "yes": "Transformi ÎNTÂI în aceeași unitate: 300 cm + 40 cm = 340 cm!", "note": "Nu aduna niciodată numere cu unități diferite fără să le transformi mai întâi."},
    },
    # p. 35
    {
        "subject": "mate", "tag": "Matematică · Transformări",
        "title": "Transformări de capacitate (kl → ml)",
        "rule": "Exact aceeași scară ca la metru, cu <strong>litrul (l)</strong> în mijloc: fiecare treaptă în jos = <strong>×10</strong>, fiecare treaptă în sus = <strong>:10</strong>!",
        "tip": "Cele mai folosite în probleme: <strong>1 l = 1.000 ml</strong> · <strong>1 hl = 100 l</strong> · <strong>1 kl = 1.000 l</strong>.",
        "work_kicker": "Scara capacității și exemple", "work_class": "Clasa a IV-a · Măsurări",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Scara capacității (cu litrul la mijloc)</div>
          {unit_stairs_svg(["kl", "hl", "dal", "l", "dl", "cl", "ml"], 3)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Exemple rapide</div><p class="desc">2 l = <strong>2.000 ml</strong> · 5 hl = <strong>500 l</strong> · 3 l 250 ml = <strong>3.250 ml</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Din mic în mare</div><p class="desc">4.000 ml = <strong>4 l</strong> · 800 l = <strong>8 hl</strong></p></div>
        </div>
        """,
        "trap": {"no": "1 l = 100 ml", "yes": "1 l = 1.000 ml (3 trepte: dl, cl, ml → trei zerouri!)", "note": "O sticlă mică de apă are 500 ml = jumătate de litru."},
    },
    # p. 36
    {
        "subject": "mate", "tag": "Matematică · Transformări",
        "title": "Transformări de masă (t → mg)",
        "rule": "Scara de la <strong>kg</strong> la <strong>g</strong> merge din 10 în 10 (<strong>1 kg = 1.000 g</strong>). Peste kg avem: <strong>chintalul (1 q = 100 kg)</strong> și <strong>tona (1 t = 1.000 kg = 10 q)</strong>!",
        "tip": "Reține cele 3 salturi mari: <strong>1 t = 1.000 kg</strong> · <strong>1 q = 100 kg</strong> · <strong>1 kg = 1.000 g</strong>!",
        "work_kicker": "Scara masei și transformări uzuale", "work_class": "Clasa a IV-a · Măsurări",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Scara masei (plus 1 tonă = 1.000 kg și 1 chintal = 100 kg)</div>
          {unit_stairs_svg(["kg", "hg", "dag", "g", "dg", "cg", "mg"], 3)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Unități mari</div><p class="desc"><strong>1 t = 1.000 kg</strong> · <strong>1 q = 100 kg</strong> · <strong>1 kg = 1.000 g</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Exemplu</div><p class="desc">2 t 400 kg = <strong>2.400 kg</strong> · 3.500 g = <strong>3 kg 500 g</strong></p></div>
        </div>
        """,
        "trap": {"no": "1 t = 100 kg", "yes": "1 t = 1.000 kg (chintalul are 100 kg, tona are 1.000 kg!)", "note": "Când compari 2 t cu 1.800 kg, transformi 2 t = 2.000 kg → 2 t > 1.800 kg."},
    },
    # p. 37
    {
        "subject": "mate", "tag": "Matematică · Timpul",
        "title": "Calcule cu timp (ore și minute)",
        "rule": "<strong>1 oră = 60 de minute</strong>, <strong>1 minut = 60 de secunde</strong>. Când aduni minutele și trec de <strong>60</strong>, transformi fiecare 60 de minute în <strong>+1 oră</strong>!",
        "tip": "La scădere (ex. <strong>4 h 15 min - 1 h 40 min</strong>), împrumuți <strong>1 oră = 60 min</strong> → devine <strong>3 h 75 min - 1 h 40 min = 2 h 35 min</strong>!",
        "work_kicker": "Adunarea și scăderea timpului", "work_class": "Clasa a IV-a · Timpul",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Adunare: 2 h 45 min + 1 h 30 min</div><p class="desc">Ore: 2+1 = 3 h · Minute: 45+30 = <strong>75 min</strong><br>75 min = 1 h 15 min →</p><div class="ex">Total: <strong>4 h 15 min</strong></div></div>
          <div class="box-card"><div class="tag">Scădere: 4 h 15 min - 1 h 40 min</div><p class="desc">Împrumutăm 1 h (60 min) → 3 h 75 min:</p><div class="ex">3-1 = 2 h · 75-40 = 35 min → <strong>2 h 35 min</strong></div></div>
        </div>
        """,
        "trap": {"no": "2 h 45 min + 1 h 30 min = 3 h 75 min (și lași așa)", "yes": "Transformi 75 min în 1 h 15 min → 4 h 15 min!", "note": "Nu uita: la timp împrumuți 60, nu 100!"},
    },
    # p. 38
    {
        "subject": "mate", "tag": "Matematică · Banii",
        "title": "Banii, bugetul și reducerile simple",
        "rule": "În problemele cu bani de clasa a IV-a calculezi <strong>cost total</strong>, <strong>rest</strong>, <strong>economii</strong> sau <strong>reduceri simple</strong> (jumătate de preț = :2; cu 1/4 mai ieftin = scazi sfertul!).",
        "tip": "„Preț redus cu 1/4 din 80 de lei” → reducerea = 80 : 4 = 20 de lei → noul preț = 80 - 20 = <strong>60 de lei</strong>!",
        "work_kicker": "Exemplu practic de reducere", "work_class": "Clasa a IV-a · Banii",
        "body_html": """
        <div class="box-card">
          <div class="tag">Problemă: O bicicletă costă 600 de lei și se ieftinește cu 1/5 din preț. Cât costă acum?</div>
          <div class="step-list" style="margin-top:1.2mm;">
            <div class="step-item"><div class="step-dot">1</div><p>Reducerea (1/5 din 600): 600 : 5 = <strong>120 de lei</strong>.</p></div>
            <div class="step-item"><div class="step-dot">2</div><p>Prețul nou: 600 - 120 = <strong>480 de lei</strong>.</p></div>
          </div>
        </div>
        """,
        "trap": {"no": "Spui că prețul nou este 120 de lei (ai aflat doar reducerea!)", "yes": "120 de lei e cât SCADE; prețul nou este 600 - 120 = 480 de lei!", "note": "Citește atent dacă întrebarea cere reducerea sau prețul final."},
    },
    # p. 39
    {
        "subject": "mate", "tag": "Matematică · Date",
        "title": "Tabele și grafice (cu bare și cu linii)",
        "rule": "<strong>Graficul cu bare</strong> compară categorii diferite (fructe, sporturi). <strong>Graficul cu linii</strong> arată <strong>cum se schimbă</strong> o mărime în timp (temperatura pe zile, numărul de pagini citite pe luni).",
        "tip": "La Evaluarea Națională, cel puțin 1-2 subiecte pornesc de la un tabel sau un grafic - verifică întotdeauna titlul și unitățile de pe axe!",
        "work_kicker": "Ce urmărești într-un tabel sau pe un grafic", "work_class": "Clasa a IV-a · Date",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Grafic cu bare (compară valori rapid dintr-o privire)</div>
          {bar_chart_svg([("Sep", 12, CYAN), ("Oct", 18, ROSE), ("Nov", 15, LAV), ("Dec", 22, MINT)])}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Grafic cu bare</div><p class="desc">Ideal să compari <strong>categorii</strong> (luni, clase, sporturi).</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Grafic cu linii</div><p class="desc">Ideal să vezi <strong>evoluția în timp</strong> (crește / scade).</p></div>
        </div>
        """,
        "trap": {"no": "Citești rândul greșit într-un tabel cu 4-5 coloane", "yes": "Pune rigla sau degetul pe rândul căutat ca să ajungi exact în coloana potrivită!", "note": "Un tabel bine citit îți aduce cele mai ușoare puncte la test."},
    },
    # p. 40
    {
        "subject": "mate", "tag": "Matematică · Pregătire V",
        "title": "Media aritmetică (intuitiv)",
        "rule": "<strong>Media</strong> mai multor numere înseamnă să le <strong>aduni pe toate</strong> și să împarți suma la <strong>câte numere sunt</strong>!",
        "tip": "Exemplu: ai citit 12, 18 și 15 pagini în 3 zile → <strong>(12 + 18 + 15) : 3 = 45 : 3 = 15 pagini/zi</strong> în medie!",
        "work_kicker": "Formula simplă a mediei", "work_class": "Clasa a IV-a · Pregătire V",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Media = împarți suma în părți EGALE (nivelezi coloanele!)</div>
          {arithmetic_mean_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Formula</div><p class="desc"><strong>Media = (Suma numerelor) : (Câte numere sunt)</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Verificare de bun-simț</div><p class="desc">Media e mereu <strong>între cel mai mic și cel mai mare număr</strong>!</p></div>
        </div>
        """,
        "trap": {"no": "Aduni numerele și împarți mereu la 2", "yes": "Împarți la CÂTE numere ai adunat (la 3 numere → :3; la 4 numere → :4)!", "note": "Media este mereu între cel mai mic și cel mai mare număr din listă."},
    },
    # p. 41
    {
        "subject": "mate", "tag": "Matematică · Logică",
        "title": "Probleme de logică și estimare (model EN IV)",
        "rule": "În problemele de tip EN IV, răspunsul vine din <strong>citirea atentă a condițiilor</strong> („cel mult”, „cel puțin”, „exact”) și din <strong>eliminarea variantelor imposibile</strong>!",
        "tip": "<strong>„Cel puțin 5”</strong> = 5 sau mai mult (5, 6, 7...). <strong>„Cel mult 5”</strong> = 5 sau mai puțin (0, 1, 2, 3, 4, 5).",
        "work_kicker": "Cuvinte-capcană la teste", "work_class": "Clasa a IV-a · EN IV",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">„Cel puțin” vs „Cel mult”</div><p class="desc">• <strong>cel puțin 3</strong> → 3, 4, 5... (minimum 3)<br>• <strong>cel mult 3</strong> → 0, 1, 2, 3 (maximum 3)<br>• <strong>mai mare decât 3</strong> → 4, 5... (fără 3!)</p></div>
          <div class="box-card"><div class="tag">Numere consecutive</div><p class="desc">Sunt numere unul după altul: <strong>14, 15, 16</strong> (diferă cu 1).<br>Pare consecutive: <strong>14, 16, 18</strong> (diferă cu 2).</p></div>
        </div>
        """,
        "trap": {"no": "Într-o problemă cu „câte cutii de 6 ouă trebuie pentru 20 de ouă?” răspunzi 3", "yes": "20 : 6 = 3 cutii, rest 2 ouă → trebuie 4 cutii (nu lași 2 ouă pe jos!)", "note": "Gândește-te la viața reală: restul cere încă o cutie / încă un microbuz!"},
    },
    # p. 42
    {
        "subject": "mate", "tag": "Matematică · EN IV",
        "title": "Cum rezolvi o problemă de EN IV în 4 pași",
        "rule": "Nu te speria de un enunț mai lung! Problemele de EN IV au date simple așezate într-o poveste din viața reală (o excursie, un magazin, un concurs).",
        "tip": "Subliniază cu creionul <strong>numerele</strong>, <strong>unitățile</strong> și <strong>întrebarea exactă</strong> înainte să scrii primul calcul!",
        "work_kicker": "Metoda în 4 pași", "work_class": "Clasa a IV-a · EN IV",
        "body_html": """
        <div class="step-list">
          <div class="step-item"><div class="step-dot">1</div><p><strong>Citește tot enunțul o dată</strong> și subliniază datele + întrebarea finală.</p></div>
          <div class="step-item"><div class="step-dot">2</div><p><strong>Verifică unitățile</strong> (lei/bani, m/cm, ore/minute) - transformă-le înainte să calculezi!</p></div>
          <div class="step-item"><div class="step-dot">3</div><p><strong>Alege metoda</strong> (operații directe, segmente, mers invers sau comparație) și scrie pașii clar.</p></div>
          <div class="step-item"><div class="step-dot">4</div><p><strong>Verifică dacă rezultatul are sens</strong> în viața reală (un elev nu poate avea 400 kg!).</p></div>
        </div>
        """,
        "trap": {"no": "Sari peste cerința de „justificare” și scrii doar rezultatul final", "yes": "Scrie mereu calculele complete - la EN IV se punctează și pașii intermediari!", "note": "Chiar dacă greșești un calcul la final, metoda corectă îți aduce puncte."},
    },
    # p. 43
    {
        "subject": "mate", "tag": "Matematică · Sinteză",
        "title": "Toate formulele clasei a IV-a pe o pagină",
        "rule": "Pagina asta strânge toate formulele de aur pe care trebuie să le știi pe de rost la finalul ciclului primar.",
        "tip": "Recitește pagina asta cu o seară înainte de orice test mare sau de EN IV!",
        "work_kicker": "Fișa de buzunar a formulelor", "work_class": "Clasa a IV-a · Sinteză",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Operații & Fracții</div><p class="desc" style="line-height:1.6;">• <strong>D = Î × C + R</strong> (R &lt; Î)<br>• <strong>a×b + a×c = a × (b + c)</strong><br>• <strong>a/b din N = (N : b) × a</strong><br>• <strong>Distanța = Viteza × Timpul</strong></p></div>
          <div class="box-card"><div class="tag">Geometrie & Măsurări</div><p class="desc" style="line-height:1.6;">• <strong>Pătrat:</strong> P = 4×l · A = l×l<br>• <strong>Dreptunghi:</strong> P = 2×(L+l) · A = L×l<br>• <strong>1 km = 1.000 m</strong> · <strong>1 m = 100 cm</strong><br>• <strong>1 t = 1.000 kg</strong> · <strong>1 kg = 1.000 g</strong> · <strong>1 h = 60 min</strong></p></div>
        </div>
        """,
        "trap": {"no": "Încerci să memorezi formule fără să știi ce înseamnă literele", "yes": "L = lungime, l = lățime/latură, P = perimetru (gard), A = arie (suprafață)!", "note": "Toate aceste formule te vor ajuta direct și în clasa a V-a!"},
    },
]
