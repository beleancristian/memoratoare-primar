"""Clasa a III-a RO - Partea I Matematica (38 pagini, p. 4-41), OMEN 5003/2014."""
from visuals_svg import (base10_overview_svg, base10_two_digit_svg, abacus_svg, even_odd_pairs_svg, fraction_pie_svg, friendly_2d_svg, solid_3d_svg, ruler_cm_svg, perimeter_unrolled_svg, area_grid_svg, balance_scale_svg, seasons_wheel_svg, banknotes_svg, number_line_hops_svg, sentence_train_svg, word_family_tree_svg, CYAN, ROSE, LAV, HONEY, MINT)
from visuals_svg import (order_of_ops_stairs_svg, figurative_sum_diff_svg, fraction_pie_svg, fraction_compare_bars_svg, coord_grid_svg, quadrilaterals_svg, unit_stairs_svg, balance_scale_svg, banknotes_svg, bar_chart_svg, CYAN, ROSE, LAV, MINT)
from kids_art_svg import three_glasses_svg
from visuals_svg import (roman_numerals_svg, unit_reduction_svg, triangle_perimeter_svg)

PAGES = [
    # p. 4
    {
        "subject": "mate", "tag": "Matematică · Numere",
        "title": "Numerele 0-10.000: M | S | Z | U",
        "rule": "Numerele de 4 cifre au <strong>mii (M)</strong>, <strong>sute (S)</strong>, <strong>zeci (Z)</strong> și <strong>unități (U)</strong>. <strong>10 sute = 1000</strong>; <strong>10 mii = 10.000</strong>.",
        "tip": "Poți pune un punct discret după mii (<strong>4.520</strong>) ca să citești numărul imediat!",
        "work_kicker": "Tabelul pozițiilor: M | S | Z | U", "work_class": "Clasa a III-a · 0-10.000",
        "body_html": f"""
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
        """,
        "trap": {"no": "„cinci mii opt” = 508", "yes": "„cinci mii opt” = 5.008 (are 4 cifre: 0 la sute și 0 la zeci!)", "note": "Orice număr de ordinul miilor are obligatoriu 4 cifre."},
    },
    # p. 5
    {
        "subject": "mate", "tag": "Matematică · Numere",
        "title": "Citirea, scrierea și descompunerea (0-10.000)",
        "rule": "Citești întâi <strong>miile</strong>, apoi <strong>sutele, zecile și unitățile</strong>. Descompunerea ca sumă de produse arată valoarea fiecărei cifre.",
        "tip": "Exemplu: <strong>4.207 = 4 × 1000 + 2 × 100 + 0 × 10 + 7 × 1</strong>.",
        "work_kicker": "Scriere cu litere și descompunere", "work_class": "Clasa a III-a · 0-10.000",
        "body_html": """
        <table class="info-table">
          <tr><th>Număr</th><th>Cu litere</th><th>Descompunere</th></tr>
          <tr><td><strong>2.315</strong></td><td>două mii trei sute cincisprezece</td><td>2000 + 300 + 10 + 5</td></tr>
          <tr><td><strong>7.060</strong></td><td>șapte mii șaizeci</td><td>7000 + 60</td></tr>
          <tr><td><strong>8.904</strong></td><td>opt mii nouă sute patru</td><td>8000 + 900 + 4</td></tr>
        </table>
        """,
        "trap": {"no": "„două mii” scris legat: douămii", "yes": "două mii · trei sute (se scriu separat; doar „zeci” se leagă!)", "note": "Scriem douăzeci, treizeci (legat), dar două sute, două mii (separat)."},
    },
    # p. 6
    {
        "subject": "mate", "tag": "Matematică · Numere",
        "title": "Compararea, ordonarea și rotunjirea",
        "rule": "La comparare numeri întâi cifrele; dacă au același număr de cifre, compari din stânga: <strong>M → S → Z → U</strong>. La rotunjire: cifra din dreapta <strong>0-4 → în jos</strong>; <strong>5-9 → în sus</strong>.",
        "tip": "Când rotunjești <strong>3.648</strong> la sute, te uiți la cifra zecilor (4 → în jos → <strong>3.600</strong>).",
        "work_kicker": "Rotunjirea la zeci, sute și mii", "work_class": "Clasa a III-a · 0-10.000",
        "body_html": """
        <table class="info-table" style="text-align:center;">
          <tr><th style="text-align:center;">Număr</th><th style="text-align:center;">La ZECI</th><th style="text-align:center;">La SUTE</th><th style="text-align:center;">La MII</th></tr>
          <tr><td><strong>3.428</strong></td><td>3.430</td><td>3.400</td><td>3.000</td></tr>
          <tr><td><strong>5.672</strong></td><td>5.670</td><td>5.700</td><td>6.000</td></tr>
          <tr><td><strong>4.500</strong></td><td>4.500</td><td>4.500</td><td>5.000 (5 urcă!)</td></tr>
        </table>
        """,
        "trap": {"no": "4.500 rotunjit la mii = 4.000", "yes": "4.500 rotunjit la mii = 5.000 (cifra 5 rotunjește mereu în sus!)", "note": "Toate cifrele de după ordinul la care rotunjești devin 0."},
    },
    # p. 7
    {
        "subject": "mate", "tag": "Matematică · Numere",
        "title": "Cifrele romane: I, V, X, L, C",
        "rule": "<strong>I = 1, V = 5, X = 10, L = 50, C = 100</strong>. Cifra mai mică la <strong>dreapta</strong> se <strong>adună</strong> (VI = 6); la <strong>stânga</strong> se <strong>scade</strong> (IV = 4).",
        "tip": "<strong>Regula de aur:</strong> I, X și C se pot repeta de <strong>cel mult 3 ori</strong> (III = 3, XXX = 30). V și L nu se repetă niciodată!",
        "work_kicker": "Tabelul cifrelor romane uzuale", "work_class": "Clasa a III-a · Cifre romane",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Cele 5 cifre romane din clasa a III-a și regula stânga / dreapta</div>
          {roman_numerals_svg(full=False)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Exemple frecvente</div><p class="desc"><strong>IV</strong>=4 · <strong>IX</strong>=9 · <strong>XIV</strong>=14 · <strong>XIX</strong>=19 · <strong>XL</strong>=40 · <strong>XC</strong>=90</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Regula de 3</div><p class="desc">I, X, C se pot repeta de cel mult <strong>3 ori la rând</strong> (XXX = 30).</p></div>
        </div>
        """,
        "trap": {"no": "4 = IIII · 9 = VIIII · 40 = XXXX", "yes": "4 = IV · 9 = IX · 40 = XL (niciodată 4 simboluri identice la rând!)", "note": "Scăderile permise sunt: IV (4), IX (9), XL (40), XC (90)."},
    },
    # p. 8
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Adunarea 0-10.000 (cu trecere peste ordin)",
        "rule": "Aliniezi la dreapta (U sub U, Z sub Z, S sub S, M sub M) și aduni de la dreapta la stânga. Când suma e <strong>≥ 10</strong>, treci <strong>+1 din minte</strong> la coloana din stânga.",
        "tip": "Proprietăți utile: <strong>comutativitatea</strong> (a+b = b+a) și <strong>asociativitatea</strong> - grupează numerele care fac zeci/sute rotunde!",
        "work_kicker": "Exemplu pe coloane: 3.685 + 2.457", "work_class": "Clasa a III-a · 0-10.000",
        "body_html": """
        <div class="calc-layout">
          <div class="col-math">
            <table>
              <thead><tr><th></th><th>M</th><th>S</th><th>Z</th><th>U</th></tr></thead>
              <tbody>
                <tr class="borrow-row"><td></td><td>+1</td><td>+1</td><td>+1</td><td></td></tr>
                <tr><td class="op-cell"></td><td>3</td><td>6</td><td>8</td><td>5</td></tr>
                <tr><td class="op-cell">+</td><td>2</td><td>4</td><td>5</td><td>7</td></tr>
                <tr class="res-row"><td class="op-cell">=</td><td>6</td><td>1</td><td>4</td><td>2</td></tr>
              </tbody>
            </table>
          </div>
          <div class="step-list">
            <div class="step-item"><div class="step-dot">1</div><p>U: 5 + 7 = 12 (scriem <strong>2</strong>, +1 la Z).</p></div>
            <div class="step-item"><div class="step-dot">2</div><p>Z: 8 + 5 + 1 = 14 (scriem <strong>4</strong>, +1 la S).</p></div>
            <div class="step-item"><div class="step-dot">3</div><p>S: 6 + 4 + 1 = 11 (<strong>1</strong>, +1 la M). M: 3 + 2 + 1 = <strong>6</strong>.</p></div>
          </div>
        </div>
        """,
        "trap": {"no": "Scrii 3.685 + 457 cu 4 sub mii (3)", "yes": "Aliniezi mereu ultima cifră (7 sub 5)!", "note": "Estimează din ochi: 3.700 + 2.500 ≈ 6.200 → 6.142 e corect!"},
    },
    # p. 9
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Scăderea 0-10.000 (împrumut peste zerouri)",
        "rule": "Când împrumuți peste mai multe zerouri la rând (ex: <strong>4.002 - 1.568</strong>), fiecare <strong>0</strong> peste care treci devine <strong>9</strong>, iar ultima cifră primește <strong>+10</strong>!",
        "tip": "Fă proba imediat prin adunare: <strong>2.434 + 1.568 = 4.002 ✓</strong>!",
        "work_kicker": "Exemplu-capcană: 4.002 - 1.568", "work_class": "Clasa a III-a · 0-10.000",
        "body_html": """
        <div class="calc-layout">
          <div class="col-math">
            <table>
              <thead><tr><th></th><th>M</th><th>S</th><th>Z</th><th>U</th></tr></thead>
              <tbody>
                <tr class="borrow-row"><td></td><td>3</td><td>9</td><td>9</td><td>12</td></tr>
                <tr><td class="op-cell"></td><td><span class="strike">4</span></td><td><span class="strike">0</span></td><td><span class="strike">0</span></td><td><span class="strike">2</span></td></tr>
                <tr><td class="op-cell">-</td><td>1</td><td>5</td><td>6</td><td>8</td></tr>
                <tr class="res-row"><td class="op-cell">=</td><td>2</td><td>4</td><td>3</td><td>4</td></tr>
              </tbody>
            </table>
          </div>
          <div class="step-list">
            <div class="step-item"><div class="step-dot">1</div><p>Împrumuți o mie de la 4 (rămâne <strong>3</strong>).</p></div>
            <div class="step-item"><div class="step-dot">2</div><p>Cele două zerouri din mijloc devin <strong>9</strong> și <strong>9</strong>; 2 devine <strong>12</strong>.</p></div>
            <div class="step-item"><div class="step-dot">3</div><p>Scazi pe coloane: 12-8=<strong>4</strong>, 9-6=<strong>3</strong>, 9-5=<strong>4</strong>, 3-1=<strong>2</strong>.</p></div>
          </div>
        </div>
        """,
        "trap": {"no": "4.002 - 1.568 = 3.544 (ai lăsat zerourile 10 sau n-ai scăzut din 4)", "yes": "4.002 - 1.568 = 2.434 (fiecare 0 traversat devine 9!)", "note": "Când scazi dintr-un număr rotund (ex: 5.000 - 1.234), poți face și 4.999 - 1.234 + 1!"},
    },
    # p. 10
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Proba și numărul necunoscut (+ și -)",
        "rule": "<strong>a + b = c → a = c - b</strong> · <strong>a - b = c → a = c + b</strong> · <strong>b - a = c → a = b - c</strong>.",
        "tip": "Întreabă-te mereu: <em>caut întregul (cel mai mare → adun) sau o parte (→ scad)?</em>",
        "work_kicker": "Cele 3 cazuri în concentrul 0-10.000", "work_class": "Clasa a III-a · 0-10.000",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">Termen lipsă</div><div class="ex">a + 1.250 = 3.000<br>a = 3.000 - 1.250<br>a = <strong>1.750</strong></div></div>
          <div class="box-card"><div class="tag">Descăzut lipsă</div><div class="ex">a - 840 = 2.160<br>a = 2.160 + 840<br>a = <strong>3.000</strong></div></div>
          <div class="box-card"><div class="tag">Scăzător lipsă</div><div class="ex">5.000 - a = 1.800<br>a = 5.000 - 1.800<br>a = <strong>3.200</strong></div></div>
        </div>
        """,
        "trap": {"no": "La 5.000 - a = 1.800 faci a = 5.000 + 1.800", "yes": "Scăzătorul e mai mic decât 5.000 → scazi: 5.000 - 1.800 = 3.200", "note": "Pune numărul aflat la locul lui și verifică egalitatea!"},
    },
    # p. 11
    {
        "subject": "mate", "tag": "Matematică · Înmulțire",
        "title": "Tabla înmulțirii completă (2-10)",
        "rule": "În clasa a III-a, tabla înmulțirii trebuie știută <strong>pe loc</strong> - pe ea se bazează toate înmulțirile mari și împărțirile!",
        "tip": "Când cauți <strong>7 × 8</strong>, mergi pe rândul lui 7 până la coloana lui 8 → <strong>56</strong>!",
        "work_kicker": "Grila completă a tablei înmulțirii (2-10)", "work_class": "Clasa a III-a · Recapitulare",
        "body_html": """
        <table class="info-table" style="text-align:center; font-size:7pt; font-variant-numeric:tabular-nums;">
          <tr><th>×</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th><th>9</th><th>10</th></tr>
          <tr><th>2</th><td>4</td><td>6</td><td>8</td><td>10</td><td>12</td><td>14</td><td>16</td><td>18</td><td>20</td></tr>
          <tr><th>3</th><td>6</td><td>9</td><td>12</td><td>15</td><td>18</td><td>21</td><td>24</td><td>27</td><td>30</td></tr>
          <tr><th>4</th><td>8</td><td>12</td><td>16</td><td>20</td><td>24</td><td>28</td><td>32</td><td>36</td><td>40</td></tr>
          <tr><th>5</th><td>10</td><td>15</td><td>20</td><td>25</td><td>30</td><td>35</td><td>40</td><td>45</td><td>50</td></tr>
          <tr><th>6</th><td>12</td><td>18</td><td>24</td><td>30</td><td>36</td><td>42</td><td>48</td><td>54</td><td>60</td></tr>
          <tr><th>7</th><td>14</td><td>21</td><td>28</td><td>35</td><td>42</td><td>49</td><td>56</td><td>63</td><td>70</td></tr>
          <tr><th>8</th><td>16</td><td>24</td><td>32</td><td>40</td><td>48</td><td>56</td><td>64</td><td>72</td><td>80</td></tr>
          <tr><th>9</th><td>18</td><td>27</td><td>36</td><td>45</td><td>54</td><td>63</td><td>72</td><td>81</td><td>90</td></tr>
        </table>
        """,
        "trap": {"no": "7 × 8 = 54 · 6 × 9 = 56", "yes": "7 × 8 = 56 (5-6-7-8!) · 6 × 9 = 54 (5 + 4 = 9!)", "note": "Cele 4 produse care se uită cel mai des: 6×7=42, 7×8=56, 6×9=54, 8×9=72."},
    },
    # p. 12
    {
        "subject": "mate", "tag": "Matematică · Înmulțire",
        "title": "Înmulțirea cu 10, 100, 1000 și proprietăți",
        "rule": "La <strong>×10</strong> adaugi un 0; la <strong>×100</strong> adaugi două zerouri; la <strong>×1000</strong> adaugi trei zerouri! <strong>Distributivitatea:</strong> a × (b + c) = a × b + a × c.",
        "tip": "Când înmulțești <strong>40 × 6</strong>, faci 4 × 6 = 24 și adaugi zeroul → <strong>240</strong>!",
        "work_kicker": "Scurtături cu zerouri și proprietăți", "work_class": "Clasa a III-a · Înmulțire",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">Înmulțirea cu 10, 100, 1000</div>
            <div class="ex">24 × 10 = <strong>240</strong><br>24 × 100 = <strong>2.400</strong><br>7 × 1000 = <strong>7.000</strong></div>
          </div>
          <div class="box-card">
            <div class="tag">Distributivitatea (descompunere)</div>
            <p class="desc">Înmulțești fiecare termen din paranteză:</p>
            <div class="ex">4 × (20 + 3) = 4×20 + 4×3 = 80 + 12 = <strong>92</strong></div>
          </div>
        </div>
        """,
        "trap": {"no": "20 × 30 = 60 (ai pus un singur zero)", "yes": "20 × 30 = 600 (numeri TOATE zerourile: 1 + 1 = 2 zerouri!)", "note": "La 50 × 20: 5 × 2 = 10 + 2 zerouri = 1.000!"},
    },
    # p. 13
    {
        "subject": "mate", "tag": "Matematică · Înmulțire",
        "title": "Înmulțirea ZU × U fără trecere",
        "rule": "Înmulțești cifra de jos cu <strong>unitățile</strong>, apoi cu <strong>zecile</strong>, de la dreapta spre stânga.",
        "tip": "Poți calcula și prin descompunere: <strong>23 × 3 = (20 × 3) + (3 × 3) = 60 + 9 = 69</strong>.",
        "work_kicker": "Pe coloane: 32 × 3", "work_class": "Clasa a III-a · Înmulțire",
        "body_html": """
        <div class="calc-layout">
          <div class="col-math">
            <table>
              <thead><tr><th></th><th>Z</th><th>U</th></tr></thead>
              <tbody>
                <tr><td class="op-cell"></td><td>3</td><td>2</td></tr>
                <tr><td class="op-cell">×</td><td></td><td>3</td></tr>
                <tr class="res-row"><td class="op-cell">=</td><td>9</td><td>6</td></tr>
              </tbody>
            </table>
          </div>
          <div class="step-list">
            <div class="step-item"><div class="step-dot">1</div><p><strong>Unități:</strong> 3 × 2 = <strong>6</strong> (scriem 6 sub U).</p></div>
            <div class="step-item"><div class="step-dot">2</div><p><strong>Zeci:</strong> 3 × 3 = <strong>9</strong> (scriem 9 sub Z). Produs: <strong>96</strong>.</p></div>
          </div>
        </div>
        """,
        "trap": {"no": "Înmulțești doar unitățile și copiezi zecile (32 × 3 = 36)", "yes": "Cifra de jos înmulțește FIECARE cifră de sus (3×2 și 3×3)!", "note": "Verifică din ochi: 30 × 3 = 90, deci 96 e corect!"},
    },
    # p. 14
    {
        "subject": "mate", "tag": "Matematică · Înmulțire",
        "title": "Înmulțirea ZU × U cu trecere peste ordin",
        "rule": "Înmulțești cifra de jos cu unitățile; dacă trece de 10, scrii ultima cifră și <strong>ții zecile în minte</strong>. Apoi înmulțești cu zecile și <strong>aduni ce ai ținut în minte</strong>!",
        "tip": "<strong>Atenție la ordine:</strong> ÎNTÂI înmulțești zecile, APOI aduni ce ai ținut în minte!",
        "work_kicker": "Pas cu pas: 47 × 6", "work_class": "Clasa a III-a · Înmulțire",
        "body_html": """
        <div class="calc-layout">
          <div class="col-math">
            <table>
              <thead><tr><th></th><th>S</th><th>Z</th><th>U</th></tr></thead>
              <tbody>
                <tr class="borrow-row"><td></td><td></td><td>+4</td><td></td></tr>
                <tr><td class="op-cell"></td><td></td><td>4</td><td>7</td></tr>
                <tr><td class="op-cell">×</td><td></td><td></td><td>6</td></tr>
                <tr class="res-row"><td class="op-cell">=</td><td>2</td><td>8</td><td>2</td></tr>
              </tbody>
            </table>
          </div>
          <div class="step-list">
            <div class="step-item"><div class="step-dot">1</div><p><strong>Unități:</strong> 6 × 7 = <strong>42</strong>. Scriem <strong>2</strong> și ținem <strong>4</strong> în minte.</p></div>
            <div class="step-item"><div class="step-dot">2</div><p><strong>Zeci:</strong> 6 × 4 = 24, apoi adunăm 4 → 24 + 4 = <strong>28</strong>. Rezultat: <strong>282</strong>.</p></div>
          </div>
        </div>
        """,
        "trap": {"no": "Aduni 4 înainte de înmulțire: (4 + 4) × 6 = 48 → 482", "yes": "Întâi înmulțești (6 × 4 = 24), apoi aduni +4 din minte = 28 → 282!", "note": "Cifra din minte se ADUNĂ după înmulțire, nu se înmulțește!"},
    },
    # p. 15
    {
        "subject": "mate", "tag": "Matematică · Înmulțire",
        "title": "Înmulțirea unui număr de 3 cifre cu 1 cifră",
        "rule": "Același principiu ca la 2 cifre: înmulțești pe rând <strong>U → Z → S</strong> și aduni de fiecare dată ce ai ținut în minte.",
        "tip": "Când apare <strong>0 la mijloc</strong> (ex: 306 × 4): 4 × 6 = 24 (scrii 4, ții 2); 4 × 0 + 2 = <strong>2</strong>; 4 × 3 = 12 → <strong>1.224</strong>!",
        "work_kicker": "Pas cu pas: 328 × 4", "work_class": "Clasa a III-a · Înmulțire",
        "body_html": """
        <div class="calc-layout">
          <div class="col-math">
            <table>
              <thead><tr><th></th><th>M</th><th>S</th><th>Z</th><th>U</th></tr></thead>
              <tbody>
                <tr class="borrow-row"><td></td><td></td><td>+1</td><td>+3</td><td></td></tr>
                <tr><td class="op-cell"></td><td></td><td>3</td><td>2</td><td>8</td></tr>
                <tr><td class="op-cell">×</td><td></td><td></td><td></td><td>4</td></tr>
                <tr class="res-row"><td class="op-cell">=</td><td>1</td><td>3</td><td>1</td><td>2</td></tr>
              </tbody>
            </table>
          </div>
          <div class="step-list">
            <div class="step-item"><div class="step-dot">1</div><p>U: 4 × 8 = 32 (scriem <strong>2</strong>, ținem +3).</p></div>
            <div class="step-item"><div class="step-dot">2</div><p>Z: 4 × 2 + 3 = 11 (scriem <strong>1</strong>, ținem +1).</p></div>
            <div class="step-item"><div class="step-dot">3</div><p>S: 4 × 3 + 1 = <strong>13</strong> → Rezultat: <strong>1.312</strong>.</p></div>
          </div>
        </div>
        """,
        "trap": {"no": "306 × 4 = 1.204 (ai uitat să aduni 2 peste zero!)", "yes": "306 × 4 = 1.224 (4 × 0 = 0, dar + 2 din minte = 2!)", "note": "Zero înmulțit cu orice dă 0, dar ce ai ținut în minte tot se adună!"},
    },
    # p. 16
    {
        "subject": "mate", "tag": "Matematică · Înmulțire",
        "title": "Înmulțirea a două numere de 2 cifre",
        "rule": "Înmulțești numărul de sus întâi cu <strong>unitățile</strong> de jos, apoi cu <strong>zecile</strong> de jos (mutând rândul cu o coloană spre stânga!), apoi <strong>aduni</strong> cele două rânduri.",
        "tip": "De ce muți al doilea rând la stânga? Pentru că înmulțești cu <strong>zeci</strong> (ex: 10, nu 1) - poți pune un <strong>0</strong> la finalul rândului 2!",
        "work_kicker": "Pas cu pas: 24 × 13", "work_class": "Clasa a III-a · Înmulțire",
        "body_html": """
        <div class="calc-layout">
          <div class="col-math">
            <table>
              <tbody>
                <tr><td class="op-cell"></td><td></td><td>2</td><td>4</td></tr>
                <tr><td class="op-cell">×</td><td></td><td>1</td><td>3</td></tr>
                <tr style="border-top:1pt solid var(--line);"><td class="op-cell"></td><td></td><td>7</td><td>2</td></tr>
                <tr><td class="op-cell">+</td><td>2</td><td>4</td><td style="color:var(--muted);">0</td></tr>
                <tr class="res-row"><td class="op-cell">=</td><td>3</td><td>1</td><td>2</td></tr>
              </tbody>
            </table>
          </div>
          <div class="step-list">
            <div class="step-item"><div class="step-dot">1</div><p>Rândul 1 (×3): 24 × 3 = <strong>72</strong>.</p></div>
            <div class="step-item"><div class="step-dot">2</div><p>Rândul 2 (×10): 24 × 1 = 24, mutat la stânga → <strong>240</strong>.</p></div>
            <div class="step-item"><div class="step-dot">3</div><p>Adunăm: 72 + 240 = <strong>312</strong>.</p></div>
          </div>
        </div>
        """,
        "trap": {"no": "Nu muți al doilea rând la stânga: 72 + 24 = 96", "yes": "Pui un 0 la finalul rândului 2 (240): 72 + 240 = 312!", "note": "Verificare rapidă: 20 × 10 = 200, deci rezultatul trebuie să fie peste 200!"},
    },
    # p. 17
    {
        "subject": "mate", "tag": "Matematică · Împărțire",
        "title": "Împărțirea 0-100 și cazuri speciale",
        "rule": "<strong>Deîmpărțit (D) : Împărțitor (Î) = Cât (C)</strong>. Cazuri speciale: <strong>a : 1 = a</strong> · <strong>a : a = 1</strong> · <strong>0 : a = 0</strong> · <strong>Împărțirea la 0 nu are sens!</strong>",
        "tip": "Proba împărțirii exacte: <strong>C × Î = D</strong> (ex: 56 : 7 = 8, pentru că 8 × 7 = 56).",
        "work_kicker": "Legătura cu înmulțirea și cele 4 reguli", "work_class": "Clasa a III-a · Împărțire",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">a : 1 = a &nbsp;·&nbsp; a : a = 1</div><div class="ex">45 : 1 = 45 &nbsp;·&nbsp; 45 : 45 = 1</div></div>
          <div class="box-card"><div class="tag">0 : a = 0 &nbsp;·&nbsp; a : 0 = interzis</div><div class="ex">0 : 8 = 0 &nbsp;·&nbsp; 8 : 0 = nu se poate</div></div>
        </div>
        <div class="box-card">
          <div class="tag">Împărțirea numerelor cu zerouri la final</div>
          <p class="desc">Dacă <strong>42 : 6 = 7</strong>, atunci <strong>420 : 6 = 70</strong> și <strong>4.200 : 6 = 700</strong>!</p>
        </div>
        """,
        "trap": {"no": "0 : 9 = 9 · 9 : 9 = 0", "yes": "0 : 9 = 0 · 9 : 9 = 1", "note": "Un număr împărțit la el însuși dă 1 (de câte ori intră 9 în 9? O dată!)."},
    },
    # p. 18
    {
        "subject": "mate", "tag": "Matematică · Împărțire",
        "title": "Împărțirea cu rest",
        "rule": "Când un număr nu se împarte exact, rămâne un <strong>rest (R)</strong>. <strong>Regula de aur:</strong> restul este ÎNTOTDEAUNA <strong>mai mic decât împărțitorul (R &lt; Î)</strong>!",
        "tip": "Caută cel mai mare număr din tabla împărțitorului care e <strong>mai mic</strong> decât deîmpărțitul!",
        "work_kicker": "Pas cu pas: 29 : 4", "work_class": "Clasa a III-a · Împărțire",
        "body_html": """
        <div class="step-list">
          <div class="step-item"><div class="step-dot">1</div><p>Ce număr cât mai aproape de 29 găsim în tabla lui 4? <strong>4 × 7 = 28</strong> (4 × 8 = 32 e prea mare!).</p></div>
          <div class="step-item"><div class="step-dot">2</div><p>Aflăm restul: <strong>29 - 28 = 1</strong>. Deci <strong>29 : 4 = 7, rest 1</strong>.</p></div>
          <div class="step-item"><div class="step-dot">3</div><p>Verificăm 2 lucruri: <strong>1 &lt; 4</strong> ✓ și <strong>7 × 4 + 1 = 29</strong> ✓!</p></div>
        </div>
        """,
        "trap": {"no": "29 : 4 = 6, rest 5 (restul 5 > 4!)", "yes": "29 : 4 = 7, rest 1 (restul trebuie să fie mai mic decât 4!)", "note": "Dacă restul e mai mare sau egal cu împărțitorul, înseamnă că mai încape cel puțin o dată!"},
    },
    # p. 19
    {
        "subject": "mate", "tag": "Matematică · Împărțire",
        "title": "Împărțirea unui număr de 2 cifre la 1 cifră",
        "rule": "Spre deosebire de adunare și înmulțire, la împărțire începi din <strong>STÂNGA</strong> (de la zeci), apoi cobori unitățile!",
        "tip": "Exemplu: <strong>75 : 3</strong> → 7 : 3 = 2 (rămâne 1 zece); cobori 5 → 15 : 3 = 5 → <strong>25</strong>!",
        "work_kicker": "Două exemple lucrate: 84 : 4 și 75 : 3", "work_class": "Clasa a III-a · Împărțire",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">Fără rest la zeci: 84 : 4</div>
            <p class="desc">1) Zeci: 8 : 4 = <strong>2</strong><br>2) Unități: 4 : 4 = <strong>1</strong></p>
            <div class="ex">84 : 4 = <strong>21</strong> (probă: 21 × 4 = 84)</div>
          </div>
          <div class="box-card">
            <div class="tag">Cu rest la zeci: 75 : 3</div>
            <p class="desc">1) 7 : 3 = <strong>2</strong>, rest 1<br>2) Coborâm 5 → 15 : 3 = <strong>5</strong></p>
            <div class="ex">75 : 3 = <strong>25</strong> (probă: 25 × 3 = 75)</div>
          </div>
        </div>
        """,
        "trap": {"no": "Începi împărțirea de la dreapta (de la unități)", "yes": "Împărțirea se face MEREU de la STÂNGA la dreapta!", "note": "Poți calcula și prin descompunere: 75 = 60 + 15 → 60:3 + 15:3 = 20 + 5 = 25."},
    },
    # p. 20
    {
        "subject": "mate", "tag": "Matematică · Împărțire",
        "title": "Teorema împărțirii cu rest și 0 la cât",
        "rule": "Formula de aur a împărțirii cu rest: <strong>D = Î × C + R</strong> (cu <strong>R &lt; Î</strong>). Dacă o cifră coborâtă nu se împarte, pui <strong>0 la cât</strong>!",
        "tip": "La <strong>62 : 3</strong>: 6 : 3 = 2; cobori 2; 2 : 3 = <strong>0</strong>, rest 2 → <strong>20, rest 2</strong>!",
        "work_kicker": "Cum folosești formula D = Î × C + R", "work_class": "Clasa a III-a · Împărțire",
        "body_html": """
        <div class="box-card" style="text-align:center; background:var(--mate-pale); border-color:var(--mate-badge);">
          <div class="tag">Formula de verificare și de aflare a deîmpărțitului</div>
          <div class="big" style="color:var(--mate-dark); font-size:15pt;">D = Î × C + R &nbsp;&nbsp;(R &lt; Î)</div>
        </div>
        <div class="box-card">
          <div class="tag">Exemplu: Află numărul care, împărțit la 6, dă câtul 8 și restul 4</div>
          <div class="ex">D = 6 × 8 + 4 = 48 + 4 = <strong>52</strong></div>
        </div>
        """,
        "trap": {"no": "La 62 : 3 scrii câtul 2, rest 2 (ai uitat 0 la cât!)", "yes": "62 : 3 = 20, rest 2 (probă: 3 × 20 + 2 = 62 ✓)", "note": "Pentru fiecare cifră coborâtă trebuie să pui o cifră la cât (chiar dacă e 0!)."},
    },
    # p. 21
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Ordinea operațiilor fără paranteze",
        "rule": "Într-un exercițiu fără paranteze: întâi faci operațiile de <strong>ordinul II (× și :)</strong> în ordinea în care apar, apoi pe cele de <strong>ordinul I (+ și -)</strong> de la stânga la dreapta!",
        "tip": "Subliniază întâi toate înmulțirile și împărțirile ca să le rezolvi primele!",
        "work_kicker": "Exemplu lucrat pas cu pas", "work_class": "Clasa a III-a · Ordinea operațiilor",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Regula treptelor: întâi × și :, apoi + și -</div>
          {order_of_ops_stairs_svg(with_brackets=False)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.5mm 2mm;"><div class="tag">Exemplu: 40 - 6 × 5 + 12 : 3</div><p class="desc">= 40 - <strong>30</strong> + <strong>4</strong> = 10 + 4 = <strong>14</strong></p></div>
          <div class="box-card" style="padding:1.5mm 2mm;"><div class="tag">Același ordin (stânga → dreapta)</div><p class="desc">24 : 4 × 3 = <strong>6</strong> × 3 = <strong>18</strong></p></div>
        </div>
        """,
        "trap": {"no": "100 - 48 + 9 = 100 - 57 = 43", "yes": "100 - 48 + 9 = 52 + 9 = 61 (de la stânga la dreapta!)", "note": "Adunarea nu are prioritate față de scădere - le faci exact în ordinea în care apar."},
    },
    # p. 22
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Ordinea operațiilor cu paranteze rotunde",
        "rule": "<strong>Parantezele rotunde ( )</strong> schimbă ordinea: rezolvi ÎNTÂI ce e în interiorul parantezei (păstrând acolo regula × și : înainte de + și -), apoi restul!",
        "tip": "Când mai rămâne un singur număr în paranteză, paranteza dispare!",
        "work_kicker": "Exemplu: 50 + (42 - 6 × 5) : 3", "work_class": "Clasa a III-a · Paranteze",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Paranteza rotundă ( ) are mereu PRIMUL loc!</div>
          {order_of_ops_stairs_svg(with_brackets=False)}
        </div>
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Exemplu pas cu pas: 100 - (12 + 8 × 4) : 2</div>
          <p class="desc">1. În paranteză, întâi ×: <strong>8 × 4 = 32</strong> → (12 + 32) = <strong>44</strong><br>
          2. Împărțirea: <strong>44 : 2 = 22</strong> → 3. Scăderea: 100 - 22 = <strong>78</strong></p>
        </div>
        """,
        "trap": {"no": "La 50 + 12 : 3 faci întâi 50 + 12 = 62", "yes": "După ce dispare paranteza, tot × și : au prioritate: 12 : 3 = 4 → 54!", "note": "Copiază pe rândul următor tot ce n-ai calculat încă - așa nu pierzi niciun număr."},
    },
    # p. 23
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Necunoscuta în exerciții cu 2 operații",
        "rule": "Încercuiește <strong>blocul care conține litera a</strong> și tratează-l ca pe o singură necunoscută. Afli întâi blocul, apoi pe <strong>a</strong>!",
        "tip": "Gândește-te că desfaci un cadou: scoți întâi stratul de afară (+5), apoi pe cel dinăuntru (×3)!",
        "work_kicker": "Pas cu pas: 3 × a + 5 = 26", "work_class": "Clasa a III-a · Ecuații",
        "body_html": """
        <div class="step-list">
          <div class="step-item"><div class="step-dot">1</div><p>Încercuim blocul <strong>(3 × a)</strong>: ce + 5 dă 26? → <strong>3 × a = 26 - 5</strong>.</p></div>
          <div class="step-item"><div class="step-dot">2</div><p>Calculăm: <strong>3 × a = 21</strong>.</p></div>
          <div class="step-item"><div class="step-dot">3</div><p>Îl aflăm pe a: <strong>a = 21 : 3 → a = 7</strong>. Probă: 3 × 7 + 5 = 26 ✓!</p></div>
        </div>
        """,
        "trap": {"no": "Scazi 5 din 3 sau împarți 26 la 3 din prima", "yes": "Desfaci MEREU în ordine inversă operațiilor: întâi + / -, apoi × / :", "note": "Proba finală (3 × 7 + 5 = 26) îți confirmă pe loc dacă ai rezolvat corect."},
    },
    # p. 24
    {
        "subject": "mate", "tag": "Matematică · Probleme",
        "title": "„Cu ... mai mult” vs „De ... ori mai mult”",
        "rule": "<strong>CU</strong> → adunare (+) sau scădere (-). <strong>DE ... ORI</strong> → înmulțire (×) sau împărțire (:). Citește atent cuvântul din față!",
        "tip": "Atenție la expresii: <strong>dublul</strong> = ×2, <strong>triplul</strong> = ×3, <strong>jumătatea</strong> = :2, <strong>sfertul</strong> = :4, <strong>treimea</strong> = :3.",
        "work_kicker": "Dicționar rapid de probleme", "work_class": "Clasa a III-a · Probleme",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Adunare / Scădere</div><p class="desc">• cu 15 mai mult → <strong>+ 15</strong><br>• cu 15 mai puțin → <strong>- 15</strong><br>• mărește cu 15 → <strong>+ 15</strong><br>• micșorează cu 15 → <strong>- 15</strong></p></div>
          <div class="box-card"><div class="tag">Înmulțire / Împărțire</div><p class="desc">• de 4 ori mai mult → <strong>× 4</strong><br>• de 4 ori mai puțin → <strong>: 4</strong><br>• de câte ori mai mare? → <strong>împărțire (:)</strong><br>• dublu (×2) · sfert (:4)</p></div>
        </div>
        """,
        "trap": {"no": "„De câte ori e mai mare 24 decât 6?” → 24 - 6", "yes": "„De câte ori?” cere ÎMPĂRȚIRE: 24 : 6 = de 4 ori!", "note": "„Cu cât?” → scădere (-). „De câte ori?” → împărțire (:)."},
    },
    # p. 25
    {
        "subject": "mate", "tag": "Matematică · Probleme",
        "title": "Metoda figurativă I: Suma și raportul",
        "rule": "Când știi <strong>suma</strong> a două numere și că unul e <strong>de 3 ori mai mare</strong> decât celălalt, desenezi <strong>segmente egale</strong>: 1 segment + 3 segmente = 4 segmente egale!",
        "tip": "Împarți suma la <strong>numărul total de segmente</strong> ca să afli valoarea unui singur segment (numărul mic)!",
        "work_kicker": "Exemplu: Suma e 36, al doilea e de 3 ori mai mare", "work_class": "Clasa a III-a · Segmente",
        "body_html": """
        <div class="box-card">
          <svg viewBox="0 0 340 48" width="100%" height="44" xmlns="http://www.w3.org/2000/svg">
            <text x="4" y="16" font-family="Inter,sans-serif" font-size="10" font-weight="600" fill="#2C2847">Nr. 1:</text>
            <rect x="46" y="4" width="60" height="16" rx="3" fill="#D2EEFA" stroke="#2B9FD6" stroke-width="1.4"/>
            <text x="4" y="40" font-family="Inter,sans-serif" font-size="10" font-weight="600" fill="#2C2847">Nr. 2:</text>
            <rect x="46" y="28" width="60" height="16" rx="3" fill="#E2D6F7" stroke="#7F5AC9" stroke-width="1.4"/>
            <rect x="110" y="28" width="60" height="16" rx="3" fill="#E2D6F7" stroke="#7F5AC9" stroke-width="1.4"/>
            <rect x="174" y="28" width="60" height="16" rx="3" fill="#E2D6F7" stroke="#7F5AC9" stroke-width="1.4"/>
            <text x="250" y="28" font-family="Inter,sans-serif" font-size="10" font-weight="700" fill="#1B6F99">Total = 36 (4 segm.)</text>
          </svg>
        </div>
        <div class="step-list">
          <div class="step-item"><div class="step-dot">1</div><p>Câte segmente egale sunt? 1 + 3 = <strong>4 segmente</strong>.</p></div>
          <div class="step-item"><div class="step-dot">2</div><p>Primul număr (1 segment): 36 : 4 = <strong>9</strong>. Al doilea: 9 × 3 = <strong>27</strong>. (9 + 27 = 36 ✓)</p></div>
        </div>
        """,
        "trap": {"no": "Împarți 36 la 3 (uiți segmentul primului număr!)", "yes": "Împarți 36 la 4 (1 segment + 3 segmente = 4 segmente egale!)", "note": "Desenul cu segmente te ajută să nu uiți primul segment."},
    },
    # p. 26
    {
        "subject": "mate", "tag": "Matematică · Probleme",
        "title": "Metoda figurativă II: Suma și diferența",
        "rule": "Când știi <strong>suma</strong> a două numere (ex: 30) și că unul e <strong>cu 6 mai mare</strong> decât celălalt, <strong>scazi diferența (6)</strong> ca să rămână 2 segmente egale!",
        "tip": "Pașii de aur: <strong>1) Egalăm părțile</strong> (scădem surplusul) → <strong>2) Împărțim la 2</strong> → <strong>3) Adunăm surplusul</strong> la numărul mare!",
        "work_kicker": "Exemplu: Suma e 30, diferența e 6", "work_class": "Clasa a III-a · Segmente",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Desenul cu segmente: Suma = 30, Diferența = 6</div>
          {figurative_sum_diff_svg("Nr. 1", "Nr. 2", "6", "30")}
        </div>
        <div class="grid-3">
          <div class="box-card" style="padding:1.5mm 1.8mm;"><div class="tag">1. Egalăm părțile</div><p class="desc">30 - 6 = <strong>24</strong><br>(2 segmente egale)</p></div>
          <div class="box-card" style="padding:1.5mm 1.8mm;"><div class="tag">2. Numărul mic</div><p class="desc">24 : 2 = <strong>12</strong></p></div>
          <div class="box-card" style="padding:1.5mm 1.8mm;"><div class="tag">3. Numărul mare</div><p class="desc">12 + 6 = <strong>18</strong><br>(12+18=30 ✓)</p></div>
        </div>
        """,
        "trap": {"no": "Împarți direct 30 : 2 = 15 și apoi aduni 6 (15 + 21 = 36 ≠ 30!)", "yes": "Întâi SCĂDEM diferența (30 - 6 = 24), apoi împărțim la 2!", "note": "Fă mereu proba la final: verifică atât suma, cât și diferența."},
    },
    # p. 27
    {
        "subject": "mate", "tag": "Matematică · Probleme",
        "title": "Metoda reducerii la unitate",
        "rule": "Când știi prețul (sau cantitatea) pentru <strong>mai multe obiecte egale</strong> și vrei să afli pentru alt număr de obiecte, afli ÎNTÂI <strong>pentru 1 singur obiect</strong>!",
        "tip": "Planul în 2 pași: <strong>Pasul 1 (împărțire)</strong> = cât costă 1 bucată; <strong>Pasul 2 (înmulțire)</strong> = cât costă toate bucățile cerute!",
        "work_kicker": "Exemplu: 4 caiete costă 28 de lei. Cât costă 7 caiete?", "work_class": "Clasa a III-a · Probleme",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Drumul obligatoriu în 2 pași: întâi afli pentru 1 BUCATĂ!</div>
          {unit_reduction_svg(with_motion=False)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Pasul 1 (Împărțire)</div><p class="desc">28 : 4 = <strong>7 lei</strong> (cât costă 1 singur caiet).</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Pasul 2 (Înmulțire)</div><p class="desc">7 × 7 = <strong>49 lei</strong> (cât costă 7 caiete).</p></div>
        </div>
        """,
        "trap": {"no": "Încerci să înmulțești 28 × 7 direct", "yes": "Întâi afli mereu cât costă UN SINGUR obiect (28 : 4 = 7 lei)!", "note": "Schema scurtă: 4 caiete ... 28 de lei / 1 caiet ... ? / 7 caiete ... ?"},
    },
    # p. 28
    {
        "subject": "mate", "tag": "Matematică · Fracții",
        "title": "Fracții: numărător, numitor, citire",
        "rule": "O fracție <strong>a/b</strong> are: <strong>numărătorul</strong> (sus = câte părți egale luăm), <strong>linia de fracție</strong> (împărțire) și <strong>numitorul</strong> (jos = în câte părți egale am împărțit întregul).",
        "tip": "Ca să nu le încurci: <strong>numitorul</strong> stă jos (dă numele fracției: <em>treimi, pătrimi, șesimi</em>); <strong>numărătorul</strong> stă sus (numără feliile!).",
        "work_kicker": "Cum citești și scrii fracții (numitor ≤ 10)", "work_class": "Clasa a III-a · Fracții",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.6mm;">{fraction_pie_svg(1, 2, 54, CYAN)}<div class="tag" style="margin-top:0.5mm;">1/2 · o doime</div><p class="desc">1 felie din 2 egale</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;">{fraction_pie_svg(1, 4, 54, ROSE)}<div class="tag" style="margin-top:0.5mm;">1/4 · un sfert</div><p class="desc">1 felie din 4 egale</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;">{fraction_pie_svg(3, 8, 54, LAV)}<div class="tag" style="margin-top:0.5mm;">3/8 · trei optimi</div><p class="desc">3 luate / 8 totale</p></div>
        </div>
        <div class="box-card" style="text-align:center; padding:1.4mm;">
          <p class="desc"><strong>Sus = NUMĂRĂTOR</strong> (câte felii ai luat) &nbsp;·&nbsp; <strong>Jos = NUMITOR</strong> (în câte felii egale ai tăiat întregul)</p>
        </div>
        """,
        "trap": {"no": "Confunzi numărătorul (sus) cu numitorul (jos)", "yes": "Numărătorul e sus (numără); numitorul e jos (numește)", "note": "Părțile întregului trebuie să fie obligatoriu EGALE."},
    },
    # p. 29
    {
        "subject": "mate", "tag": "Matematică · Fracții",
        "title": "Fracții subunitare și echiunitare",
        "rule": "O fracție este <strong>subunitară</strong> (mai mică decât 1) când <strong>numărătorul &lt; numitorul</strong> (ex: 3/5). Este <strong>echiunitară</strong> (egală cu 1 întreg) când <strong>numărătorul = numitorul</strong> (ex: 5/5 = 1).",
        "tip": "<strong>3/3 = 4/4 = 8/8 = 1 întreg!</strong> Dacă ai tăiat pizza în 6 felii și le-ai luat pe toate 6, ai luat 1 pizza întreagă.",
        "work_kicker": "Subunitare (< 1) vs Echiunitare (= 1)", "work_class": "Clasa a III-a · Fracții",
        "body_html": f"""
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
        """,
        "trap": {"no": "8/8 este mai mare decât 4/4", "yes": "8/8 = 1 și 4/4 = 1 → sunt EGALE (ambele fac 1 întreg)!", "note": "Orice fracție cu același număr sus și jos este egală cu 1."},
    },
    # p. 30
    {
        "subject": "mate", "tag": "Matematică · Fracții",
        "title": "Compararea fracțiilor",
        "rule": "<strong>Același numitor (jos la fel):</strong> e mai mare fracția cu <strong>numărătorul mai mare</strong> (5/8 &gt; 3/8). <strong>Același numărător (sus la fel):</strong> e mai mare fracția cu <strong>numitorul mai mic</strong> (1/3 &gt; 1/6)!",
        "tip": "Gândește-te la pizza: 5 felii din 8 sunt mai multe decât 3 felii din 8, dar 1 felie din 3 e mai mare decât 1 felie din 6!",
        "work_kicker": "Cele 2 reguli de comparare", "work_class": "Clasa a III-a · Fracții",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Comparare vizuală pe benzi egale</div>
          {fraction_compare_bars_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">1. Același numitor (jos la fel)</div><p class="desc">Mai mare e cea cu sus mai mare: <strong>3/8 &lt; 5/8</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">2. Același numărător (sus la fel)</div><p class="desc">Jos mai mic = felii mai mari: <strong>1/2 &gt; 1/4</strong></p></div>
        </div>
        """,
        "trap": {"no": "1/8 > 1/3 (pentru că 8 > 3)", "yes": "1/8 < 1/3 (cu cât împarți la mai mulți copii, cu atât felia e mai mică!)", "note": "Verifică mereu ce e la fel: numitorul (jos) sau numărătorul (sus)?"},
    },
    # p. 31 (OMEN 5003/2014: Localizarea pe retea / coordonate)
    {
        "subject": "mate", "tag": "Matematică · Geometrie",
        "title": "Localizarea pe rețea (coordonate simple)",
        "rule": "Pe o <strong>rețea (grilă)</strong>, fiecare căsuță are o adresă formată din <strong>coloană (literă: A, B, C, D)</strong> și <strong>rând (cifră: 1, 2, 3)</strong> - exact ca la șah sau la jocul „Avioane”!",
        "tip": "Citești întotdeauna <strong>întâi litera de pe coloană</strong> (orizontal) și <strong>apoi cifra de pe rând</strong> (vertical): <em>B2, D3</em>!",
        "work_kicker": "Cum citești adresa unei căsuțe pe rețea", "work_class": "Clasa a III-a · Geometrie",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Cum citești adresa unei căsuțe (întâi litera, apoi cifra!)</div>
          {coord_grid_svg()}
        </div>
        <div class="box-card" style="padding:1.4mm 2mm; text-align:center;">
          <p class="desc">Ca la șah sau „Avioane”: cobori pe coloana literei (A-D) și te oprești la rândul cifrei (1-3).</p>
        </div>
        """,
        "trap": {"no": "Încurci coloana cu rândul (spui 2C în loc de C2)", "yes": "Spui mereu întâi litera coloanei, apoi cifra rândului: B1, C2, D3!", "note": "Când dai indicații de drum pe rețea, numeri pașii: „2 pătrățele la dreapta, 1 în jos”."},
    },
    # p. 32
    {
        "subject": "mate", "tag": "Matematică · Geometrie",
        "title": "Punct, dreaptă, segment, linii",
        "rule": "<strong>Punctul</strong> se notează cu literă mare (A). <strong>Dreapta</strong> e nemărginită la ambele capete. <strong>Segmentul (AB)</strong> are două capete și se poate măsura cu rigla!",
        "tip": "Linia poate fi: <strong>dreaptă</strong>, <strong>frântă</strong> (din segmente unite) sau <strong>curbă</strong> (deschisă ori închisă).",
        "work_kicker": "Elementele de bază ale geometriei", "work_class": "Clasa a III-a · Geometrie",
        "body_html": """
        <div class="grid-3">
          <div class="box-card" style="text-align:center;">
            <div class="tag">Segmentul AB</div>
            <svg viewBox="0 0 100 36" width="90" height="32" style="margin:1mm auto; display:block;">
              <line x1="16" y1="18" x2="84" y2="18" stroke="#2B9FD6" stroke-width="2.2"/>
              <circle cx="16" cy="18" r="3.5" fill="#2C2847"/><circle cx="84" cy="18" r="3.5" fill="#2C2847"/>
              <text x="16" y="33" text-anchor="middle" font-size="9" font-weight="700" fill="#2C2847">A</text>
              <text x="84" y="33" text-anchor="middle" font-size="9" font-weight="700" fill="#2C2847">B</text>
            </svg>
            <p class="desc">Are lungime fixă</p>
          </div>
          <div class="box-card" style="text-align:center;">
            <div class="tag">Linie frântă</div>
            <svg viewBox="0 0 100 36" width="90" height="32" style="margin:1mm auto; display:block;">
              <polyline points="10,28 36,8 64,26 90,10" fill="none" stroke="#D94C7A" stroke-width="2.2"/>
            </svg>
            <p class="desc">Segmente legate</p>
          </div>
          <div class="box-card" style="text-align:center;">
            <div class="tag">Linie curbă</div>
            <svg viewBox="0 0 100 36" width="90" height="32" style="margin:1mm auto; display:block;">
              <path d="M10,26 Q35,2 55,20 T92,12" fill="none" stroke="#7F5AC9" stroke-width="2.2"/>
            </svg>
            <p class="desc">Fără colțuri</p>
          </div>
        </div>
        """,
        "trap": {"no": "Notezi punctele cu litere mici (a, b)", "yes": "Punctele se notează ÎNTOTDEAUNA cu litere mari de tipar (A, B, C)!", "note": "Dreptele se notează cu literă mică (d) sau prin două puncte (AB)."},
    },
    # p. 32
    {
        "subject": "mate", "tag": "Matematică · Geometrie",
        "title": "Unghiul: drept, ascuțit și obtuz",
        "rule": "<strong>Unghiul</strong> este format din două semidrepte care pornesc din același <strong>vârf</strong>. Îl compari ușor cu <strong>colțul unui echer</strong> (sau colțul unei foi A4)!",
        "tip": "<strong>Drept</strong> = exact cât colțul foii; <strong>Ascuțit</strong> = mai mic (mai închis); <strong>Obtuz</strong> = mai mare (mai deschis)!",
        "work_kicker": "Cele 3 tipuri de unghiuri", "work_class": "Clasa a III-a · Geometrie",
        "body_html": """
        <div class="grid-3">
          <div class="box-card" style="text-align:center;">
            <div class="tag">Unghi ascuțit</div>
            <svg viewBox="0 0 90 64" width="76" height="54" style="margin:1mm auto; display:block;">
              <line x1="18" y1="52" x2="76" y2="52" stroke="#2B9FD6" stroke-width="2.2"/>
              <line x1="18" y1="52" x2="54" y2="14" stroke="#2B9FD6" stroke-width="2.2"/>
            </svg>
            <p class="desc">Mai mic decât cel drept</p>
          </div>
          <div class="box-card" style="text-align:center;">
            <div class="tag">Unghi drept</div>
            <svg viewBox="0 0 90 64" width="76" height="54" style="margin:1mm auto; display:block;">
              <line x1="22" y1="52" x2="76" y2="52" stroke="#D94C7A" stroke-width="2.2"/>
              <line x1="22" y1="52" x2="22" y2="12" stroke="#D94C7A" stroke-width="2.2"/>
              <rect x="22" y="40" width="12" height="12" fill="none" stroke="#D94C7A" stroke-width="1.4"/>
            </svg>
            <p class="desc">Exact cât colțul foii</p>
          </div>
          <div class="box-card" style="text-align:center;">
            <div class="tag">Unghi obtuz</div>
            <svg viewBox="0 0 90 64" width="76" height="54" style="margin:1mm auto; display:block;">
              <line x1="36" y1="52" x2="82" y2="52" stroke="#7F5AC9" stroke-width="2.2"/>
              <line x1="36" y1="52" x2="10" y2="18" stroke="#7F5AC9" stroke-width="2.2"/>
            </svg>
            <p class="desc">Mai mare decât cel drept</p>
          </div>
        </div>
        """,
        "trap": {"no": "Crezi că un unghi cu laturi mai lungi e mai mare", "yes": "Mărimea unghiului depinde DOAR de deschidere, nu de lungimea laturilor!", "note": "Pune colțul echerului în vârful unghiului ca să fii sigur."},
    },
    # p. 33
    {
        "subject": "mate", "tag": "Matematică · Geometrie",
        "title": "Poligoane, cercul și axa de simetrie",
        "rule": "<strong>Poligoanele</strong> sunt figuri plane închise formate din segmente (<strong>laturi</strong>). <strong>Cercul</strong> nu este poligon (are linie curbă).",
        "tip": "Pătratul și dreptunghiul au toate cele <strong>4 unghiuri drepte</strong>!",
        "work_kicker": "Proprietăți esențiale ale figurilor 2D", "work_class": "Clasa a III-a · Geometrie",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Patrulaterele principale (4 laturi)</div>
          {quadrilaterals_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Pătrat / Dreptunghi</div><p class="desc">4 unghiuri drepte<br>Axe: 4 (pătrat), 2 (drept.)</p></div>
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Triunghi</div><p class="desc">3 laturi, 3 vârfuri<br>Axe: 0, 1 sau 3</p></div>
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Cerc (NU e poligon)</div><p class="desc">0 laturi drepte<br>Oricâte axe prin centru</p></div>
        </div>
        """,
        "trap": {"no": "Spui că cercul este un poligon cu 1 latură", "yes": "Cercul NU este poligon (poligoanele au doar laturi drepte!)", "note": "Orice pătrat este și un dreptunghi special (are 4 unghiuri drepte)."},
    },
    # p. 34
    {
        "subject": "mate", "tag": "Matematică · Geometrie",
        "title": "Perimetrul pătratului și al dreptunghiului",
        "rule": "<strong>Perimetrul (P)</strong> este <strong>suma lungimilor tuturor laturilor</strong> unei figuri (ca lungimea gardului din jurul unei grădini!).",
        "tip": "<strong>Pătrat:</strong> P = 4 × l (și latura l = P : 4!).<br><strong>Dreptunghi:</strong> P = 2 × L + 2 × l = 2 × (L + l).",
        "work_kicker": "Formule și exemple calculate", "work_class": "Clasa a III-a · Perimetrul",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2.2mm;">
          {perimeter_unrolled_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.8mm 2.4mm;"><div class="tag">Pătratul (latura l)</div><div class="ex">P = 4 × l &nbsp;(ex.: l = 5 cm → P = 20 cm)</div></div>
          <div class="box-card" style="padding:1.8mm 2.4mm;"><div class="tag">Dreptunghiul (L, l)</div><div class="ex">P = 2 × (L + l) = 2 × L + 2 × l</div></div>
        </div>
        """,
        "trap": {"no": "La dreptunghi aduni doar L + l (9 + 5 = 14 cm)", "yes": "Dreptunghiul are 4 laturi: 2 lungimi + 2 lățimi → 2 × (9 + 5) = 28 cm!", "note": "L + l este doar semiperimetrul (jumătate din perimetru)."},
    },
    # p. 35
    {
        "subject": "mate", "tag": "Matematică · Geometrie",
        "title": "Perimetrul triunghiului și aflarea unei laturi",
        "rule": "<strong>Perimetrul triunghiului</strong> = suma celor 3 laturi (<strong>P = a + b + c</strong>). Dacă știi perimetrul pătratului, afli latura împărțind la <strong>4</strong>!",
        "tip": "La un dreptunghi, dacă știi <strong>P</strong> și <strong>L</strong>: calculează întâi <strong>P : 2 = L + l</strong>, apoi scade pe L ca să afli <strong>l</strong>!",
        "work_kicker": "Exemple inverse (aflarea laturii)", "work_class": "Clasa a III-a · Perimetrul",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Perimetrul triunghiului = suma celor 3 laturi</div>
          {triangle_perimeter_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Află latura pătratului (P = 36 m)</div><p class="desc">l = 36 : 4 = <strong>9 m</strong> (toate 4 laturile sunt egale!)</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Află o latură la dreptunghi</div><p class="desc">Calculezi <strong>P : 2 = L + l</strong>, apoi scazi latura cunoscută.</p></div>
        </div>
        """,
        "trap": {"no": "Uiți unitatea de măsură (cm, m) la finalul rezultatului", "yes": "Scrie mereu unitatea: P = 24 cm (sau 9 m)!", "note": "Toate laturile trebuie să fie în aceeași unitate înainte să le aduni."},
    },
    # p. 36
    {
        "subject": "mate", "tag": "Matematică · Geometrie",
        "title": "Corpuri geometrice (3D)",
        "rule": "Corpurile geometrice au <strong>fețe</strong>, <strong>muchii</strong> (liniile unde se întâlnesc 2 fețe) și <strong>vârfuri</strong> (colțurile). În clasa a III-a se adaugă și <strong>piramida</strong>!",
        "tip": "<strong>Cubul</strong> și <strong>cuboidul</strong> au exact același număr de elemente: <strong>6 fețe, 12 muchii, 8 vârfuri</strong>.",
        "work_kicker": "Tabelul elementelor pentru corpurile 3D", "work_class": "Clasa a III-a · Geometrie 3D",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.8mm;"><div class="tag">Cub</div>{solid_3d_svg("cub", 74, labeled=True)}<p class="desc">6 fețe · 12 muchii · 8 vârfuri</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;"><div class="tag">Paralelipiped</div>{solid_3d_svg("cuboid", 74)}<p class="desc">6 fețe dreptunghiulare</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;"><div class="tag">Cilindru</div>{solid_3d_svg("cilindru", 74)}<p class="desc">2 baze cerc + față curbată</p></div>
        </div>
        <div class="grid-2">
          <div class="box-card" style="display:flex; align-items:center; gap:2.5mm; padding:1.6mm 2.2mm;">{solid_3d_svg("con", 46)}<div><div class="tag">Con</div><p class="desc">1 bază cerc, 1 vârf</p></div></div>
          <div class="box-card" style="display:flex; align-items:center; gap:2.5mm; padding:1.6mm 2.2mm;">{solid_3d_svg("sfera", 46)}<div><div class="tag">Sferă</div><p class="desc">0 fețe plane, 0 vârfuri</p></div></div>
        </div>
        """,
        "trap": {"no": "Piramida e același lucru cu triunghiul", "yes": "Triunghiul e plat (2D); piramida e un corp 3D cu fețe triunghiulare!", "note": "Muchia este o linie dreaptă, vârful este un punct (colț)."},
    },
    # p. 37
    {
        "subject": "mate", "tag": "Matematică · Măsurări",
        "title": "Lungimea: metrul, multiplii și submultiplii",
        "rule": "Unitatea principală este <strong>metrul (m)</strong>. Pentru distanțe mari folosim <strong>multipli (km)</strong>, iar pentru obiecte mici <strong>submultipli (dm, cm, mm)</strong>.",
        "tip": "<strong>1 km = 1.000 m</strong> · <strong>1 m = 10 dm = 100 cm = 1.000 mm</strong> · <strong>1 cm = 10 mm</strong>.",
        "work_kicker": "Scara unităților de lungime", "work_class": "Clasa a III-a · Măsurări",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Scara lungimii: ×10 la coborâre, :10 la urcare</div>
          {unit_stairs_svg(["km", "hm", "dam", "m", "dm", "cm", "mm"], 3)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Transformări uzuale</div><p class="desc"><strong>1 km = 1.000 m</strong> · <strong>1 m = 100 cm</strong> · <strong>1 cm = 10 mm</strong></p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Exemplu rapid</div><p class="desc">3 m = <strong>300 cm</strong> (2 trepte jos) · 500 cm = <strong>5 m</strong></p></div>
        </div>
        """,
        "trap": {"no": "1 m = 10 cm", "yes": "1 m = 100 cm (1 dm = 10 cm)!", "note": "Centi- înseamnă „o sutime” (100 cm într-un metru); mili- înseamnă „o miime” (1.000 mm într-un metru)."},
    },
    # p. 38
    {
        "subject": "mate", "tag": "Matematică · Măsurări",
        "title": "Capacitatea (l, ml) și masa (kg, g, t)",
        "rule": "<strong>Capacitatea:</strong> litrul (l) și mililitrul (<strong>1 l = 1.000 ml</strong>). <strong>Masa:</strong> kilogramul (kg), gramul (<strong>1 kg = 1.000 g</strong>) și tona (<strong>1 t = 1.000 kg</strong>).",
        "tip": "Jumătate = <strong>500</strong> (500 ml = jumătate de litru; 500 g = jumătate de kg); Sfert = <strong>250</strong>!",
        "work_kicker": "Echivalențe rapide", "work_class": "Clasa a III-a · Măsurări",
        "body_html": f"""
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
        """,
        "trap": {"no": "1 kg = 100 g", "yes": "1 kg = 1.000 g (kilo- înseamnă întotdeauna 1.000!)", "note": "La fel: 1 km = 1.000 m, 1 kg = 1.000 g."},
    },
    # p. 39
    {
        "subject": "mate", "tag": "Matematică · Timpul",
        "title": "Timpul: secundă, minut, oră, deceniu, secol",
        "rule": "<strong>1 minut = 60 de secunde</strong> · <strong>1 oră = 60 de minute</strong> · <strong>1 zi = 24 de ore</strong> · <strong>1 deceniu = 10 ani</strong> · <strong>1 secol = 100 de ani</strong>.",
        "tip": "Ca să afli cât a durat un film (de la 14:20 la 15:50): 1 oră (14:20→15:20) + 30 min = <strong>1 oră și 30 de minute</strong>!",
        "work_kicker": "Unitățile de timp de la mic la mare", "work_class": "Clasa a III-a · Timpul",
        "body_html": """
        <table class="info-table">
          <tr><th>Unitate</th><th>Echivalență</th><th>Exemplu</th></tr>
          <tr><td><strong>Minut / Oră</strong></td><td>1 min = 60 s · 1 h = 60 min</td><td>O lecție are 45-50 min</td></tr>
          <tr><td><strong>Zi / Săptămână / An</strong></td><td>1 zi = 24 h · 1 an = 365/366 de zile</td><td>12 luni = 52 de săptămâni</td></tr>
          <tr><td><strong>Deceniu / Secol / Mileniu</strong></td><td>10 ani / 100 de ani / 1.000 de ani</td><td>Suntem în secolul XXI</td></tr>
        </table>
        """,
        "trap": {"no": "1 oră = 100 de minute", "yes": "1 oră = 60 de minute (timpul merge din 60 în 60, nu din 100 în 100!)", "note": "14:45 + 30 min = 15:15 (nu 14:75!)."},
    },
    # p. 40
    {
        "subject": "mate", "tag": "Matematică · Banii",
        "title": "Banii: leul, euro și probleme de buget",
        "rule": "<strong>1 leu = 100 de bani</strong> · <strong>1 euro = 100 de cenți</strong>. În problemele cu cumpărături calculezi întâi <strong>costul total</strong>, apoi <strong>restul</strong> (sau suma lipsă).",
        "tip": "Costul mai multor obiecte identice = <strong>număr de bucăți × prețul unei bucăți</strong>!",
        "work_kicker": "Exemplu de buget la librărie", "work_class": "Clasa a III-a · Banii",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Bancnotele și moneda din România</div>
          {banknotes_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.5mm 1.8mm;"><div class="tag">Relații de bază</div><p class="desc"><strong>1 leu = 100 bani</strong> (2 × 50 bani)<br>În Europa se folosește <strong>euro (€)</strong>.</p></div>
          <div class="box-card" style="padding:1.5mm 1.8mm;"><div class="tag">Restul la magazin</div><p class="desc">Ai 50 lei, cumperi de 34 lei:<br>Rest = 50 - 34 = <strong>16 lei</strong></p></div>
        </div>
        """,
        "trap": {"no": "Aduni 24 + 18 fără să înmulțești 24 cu 3", "yes": "Când scrie „a câte 24 de lei”, înmulțești cu numărul de bucăți!", "note": "Cuvintele „a câte” / „fiecare” înseamnă înmulțire."},
    },
    # p. 41
    {
        "subject": "mate", "tag": "Matematică · Date",
        "title": "Organizarea datelor: tabele și grafice",
        "rule": "Datele dintr-o cercetare se strâng într-un <strong>tabel</strong> și se reprezintă vizual prin <strong>grafice cu bare</strong> (verticale sau orizontale) ca să le comparăm rapid.",
        "tip": "Verifică mereu <strong>scara graficului</strong> (din 1 în 1, din 5 în 5 sau din 10 în 10) înainte să citești valorile!",
        "work_kicker": "Cum citești corect un grafic cu bare", "work_class": "Clasa a III-a · Date",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Grafic cu bare: cărți citite pe zile (înalțimea = cantitatea)</div>
          {bar_chart_svg([("Luni", 4, CYAN), ("Marți", 7, ROSE), ("Miercuri", 5, LAV), ("Joi", 8, MINT)])}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Cel mai mult / puțin</div><p class="desc">Bara cea mai înaltă: <strong>Joi (8)</strong>. Cea mai mică: <strong>Luni (4)</strong>.</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Totalul din grafic</div><p class="desc">Aduni toate barele: 4 + 7 + 5 + 8 = <strong>24 cărți</strong>.</p></div>
        </div>
        """,
        "trap": {"no": "Crezi că o bară de 2 pătrățele înseamnă mereu 2", "yes": "Dacă scara merge din 5 în 5, 2 pătrățele înseamnă 10!", "note": "La orice grafic, primul lucru la care te uiți sunt numerele de pe axă."},
    },
]
