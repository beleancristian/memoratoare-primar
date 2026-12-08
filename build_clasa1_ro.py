"""Clasa I RO - 62 pagini (31 foi fata-verso), aliniat OMEN 3418/2013."""
from book_builder import build_grade
from clock_svg import clock_svg, digital_pill
from visuals_svg import (base10_overview_svg, base10_two_digit_svg, abacus_svg, even_odd_pairs_svg, fraction_pie_svg, friendly_2d_svg, solid_3d_svg, ruler_cm_svg, perimeter_unrolled_svg, area_grid_svg, balance_scale_svg, seasons_wheel_svg, banknotes_svg, number_line_hops_svg, sentence_train_svg, word_family_tree_svg, CYAN, ROSE, LAV, HONEY, MINT)
from visuals_svg import (staircase_order_svg, part_whole_bar_svg, notebook_page_svg)
from kids_art_svg import (ten_frame_svg, three_glasses_svg)
from visuals_svg import (punctuation_bubbles_svg, functional_card_svg)

MATE_PAGES = [
    # p. 4
    {
        "subject": "mate", "tag": "Matematică · Numere",
        "title": "Numerele 0-31: formare și vecini",
        "rule": "Numerele de la <strong>0 la 9</strong> au o singură cifră (unități). De la <strong>10 la 31</strong> au <strong>zeci (Z)</strong> în stânga și <strong>unități (U)</strong> în dreapta.",
        "tip": "Vecinul din stânga e <strong>cu 1 mai mic</strong> (predecesor); vecinul din dreapta e <strong>cu 1 mai mare</strong> (succesor).",
        "work_kicker": "Descompunere și vecini (0-31)", "work_class": "Clasa I · 0-31",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">Zeci și unități</div>
            <div class="ex">16 = 1 Z + 6 U = 10 + 6</div>
            <div class="ex">28 = 2 Z + 8 U = 20 + 8</div>
            <div class="ex">30 = 3 Z + 0 U = 30 + 0</div>
          </div>
          <div class="box-card">
            <div class="tag">Vecinii numerelor</div>
            <div class="ex" style="text-align:center;">18 ← <strong>19</strong> → 20</div>
            <div class="ex" style="text-align:center;">19 ← <strong>20</strong> → 21</div>
            <div class="ex" style="text-align:center;">29 ← <strong>30</strong> → 31</div>
          </div>
        </div>
        """,
        "trap": {"no": "Scrii „17” invers: 71", "yes": "Întâi zecile (1), apoi unitățile (7) → 17", "note": "Când auzi „-sprezece”, prima cifră este mereu 1."},
    },
    # p. 5
    {
        "subject": "mate", "tag": "Matematică · Numere",
        "title": "Numerele 0-100: zeci și unități",
        "rule": "Orice număr de 2 cifre are <strong>zeci (Z)</strong> și <strong>unități (U)</strong>. <strong>10 zeci fac 100</strong> (cel mai mic număr de 3 cifre).",
        "tip": "Zecile întregi sunt: <strong>10, 20, 30, 40, 50, 60, 70, 80, 90, 100</strong>.",
        "work_kicker": "Tabelul pozițiilor Z | U", "work_class": "Clasa I · 0-100",
        "body_html": f"""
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
        """,
        "trap": {"no": "În 64 sunt 60 de zeci", "yes": "În 64 sunt 6 zeci (care fac 60 de unități) și 4 unități", "note": "Cifra din stânga îți arată câte pachete de 10 ai."},
    },
    # p. 6
    {
        "subject": "mate", "tag": "Matematică · Numere",
        "title": "Citirea și scrierea numerelor 0-100",
        "rule": "Citești de la stânga la dreapta: întâi <strong>zecile</strong>, apoi cuvântul <strong>„și”</strong>, apoi <strong>unitățile</strong> (de ex.: 47 = <em>patruzeci și șapte</em>).",
        "tip": "Atenție la formele scurte din română: <strong>paisprezece</strong> (14), <strong>șaisprezece</strong> (16), <strong>șaizeci</strong> (60).",
        "work_kicker": "Scrierea corectă în litere", "work_class": "Clasa I · 0-100",
        "body_html": """
        <table class="info-table">
          <tr><th>Număr</th><th>Corect în litere</th><th>Atenție la</th></tr>
          <tr><td><strong>14</strong></td><td>paisprezece</td><td>nu „patrusprezece”</td></tr>
          <tr><td><strong>16</strong></td><td>șaisprezece</td><td>fără „e” după „i”</td></tr>
          <tr><td><strong>18</strong></td><td>optsprezece</td><td>se scrie cu „pt”</td></tr>
          <tr><td><strong>60</strong></td><td>șaizeci</td><td>nu „șasezeci”</td></tr>
          <tr><td><strong>83</strong></td><td>optzeci și trei</td><td>„zeci” se leagă de cifră</td></tr>
        </table>
        """,
        "trap": {"no": "patru zeci · șasezeci · doisprezece → 21", "yes": "patruzeci · șaizeci · doisprezece = 12", "note": "De la 20 la 90, cuvântul „zeci” se scrie legat: douăzeci, treizeci, nouăzeci."},
    },
    # p. 7
    {
        "subject": "mate", "tag": "Matematică · Numere",
        "title": "Compararea și ordonarea (0-100)",
        "rule": "Un număr cu <strong>mai multe cifre</strong> e mereu mai mare. Dacă ambele au 2 cifre, compari întâi <strong>zecile</strong>; dacă zecile sunt egale, compari <strong>unitățile</strong>.",
        "tip": "Gura semnului (<strong>&lt;</strong> sau <strong>&gt;</strong>) se deschide mereu spre numărul <strong>mai mare</strong>.",
        "work_kicker": "Comparare și ordonare", "work_class": "Clasa I · 0-100",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Scara ordonării: crescător (urci) și descrescător (cobori)</div>
          {staircase_order_svg([12, 34, 58, 89])}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="tag">Zeci diferite</div><p class="desc"><strong>42 &lt; 61</strong><br>(4 zeci &lt; 6 zeci)</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="tag">Aceleași zeci</div><p class="desc"><strong>53 &lt; 58</strong><br>(3 u &lt; 8 u)</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="tag">1 cifră vs 2 cifre</div><p class="desc"><strong>9 &lt; 12</strong><br>(mereu!)</p></div>
        </div>
        """,
        "trap": {"no": "29 > 31 (pentru că 9 > 1)", "yes": "29 < 31 (compari ZECILE întâi: 2 < 3!)", "note": "Cifra unităților contează doar când zecile sunt egale (de ex.: 34 < 39)."},
    },
    # p. 8
    {
        "subject": "mate", "tag": "Matematică · Numere",
        "title": "Numere pare și numere impare",
        "rule": "Te uiți DOAR la <strong>ultima cifră</strong>: <strong>0, 2, 4, 6, 8</strong> = număr <strong>par</strong> (cu soț); <strong>1, 3, 5, 7, 9</strong> = număr <strong>impar</strong> (fără soț).",
        "tip": "Numerele pare se pot împărți <strong>exact pe din două</strong> (în perechi, fără să rămână nimic pe dinafară).",
        "work_kicker": "Cum le recunoști într-o secundă", "work_class": "Clasa I · 0-100",
        "body_html": f"""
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
        """,
        "trap": {"no": "34 este impar pentru că începe cu 3", "yes": "34 este PAR pentru că ultima cifră este 4!", "note": "Prima cifră nu contează - doar ULTIMA cifră decide dacă e par sau impar."},
    },
    # p. 9
    {
        "subject": "mate", "tag": "Matematică · Numere",
        "title": "Numărarea cu pas dat (2, 5, 10)",
        "rule": "A număra cu pas dat înseamnă să sari mereu <strong>cu același număr</strong> înainte (aduni) sau înapoi (scazi).",
        "tip": "Când numeri din <strong>10 în 10</strong>, unitățile rămân neschimbate și cresc doar zecile (14, 24, 34, 44...).",
        "work_kicker": "Cele 3 șiruri de bază", "work_class": "Clasa I · 0-100",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2.4mm;">
          <div class="tag">Sărituri pe axa numerelor (din 5 în 5)</div>
          {number_line_hops_svg([10, 15, 20, 25, 30, 35], "+5", CYAN)}
        </div>
        <div class="grid-3">
          <div class="box-card"><div class="tag">Din 2 în 2</div><div class="ex">2, 4, 6, 8, 10...</div></div>
          <div class="box-card"><div class="tag">Din 5 în 5</div><div class="ex">5, 10, 15, 20, 25...</div></div>
          <div class="box-card"><div class="tag">Din 10 în 10</div><div class="ex">10, 20, 30... 100</div></div>
        </div>
        """,
        "trap": {"no": "De la 13, din 10 în 10, spui: 13, 20, 30", "yes": "13, 23, 33, 43 (păstrezi cifra 3 la unități!)", "note": "Când aduni 10, cifra unităților nu se schimbă niciodată."},
    },
    # p. 10
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Adunarea 0-10 (prietenii lui 10 și duble)",
        "rule": "Numerele care se adună se numesc <strong>termeni</strong>, iar rezultatul este <strong>suma</strong>. Ordinea termenilor nu schimbă suma: <strong>3 + 6 = 6 + 3</strong>.",
        "tip": "Știind <strong>prietenii lui 10</strong> și <strong>dublele</strong> pe de rost, nu mai trebuie să numeri pe degete!",
        "work_kicker": "Cele 2 tabele care te fac rapid", "work_class": "Clasa I · 0-10",
        "body_html": f"""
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
        """,
        "trap": {"no": "La 2 + 7 pornești numărătoarea de la 2", "yes": "Pornești de la numărul mai mare (7) și adaugi doar 2: 8, 9!", "note": "Pentru că 2 + 7 = 7 + 2, alegi mereu varianta mai scurtă."},
    },
    # p. 11
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Scăderea 0-10 și legătura cu adunarea",
        "rule": "Termenii scăderii: <strong>descăzut - scăzător = diferență (rest)</strong>. Fiecare adunare îți dă automat <strong>2 scăderi</strong>!",
        "tip": "Dacă știi că <strong>3 + 6 = 9</strong>, știi pe loc că <strong>9 - 6 = 3</strong> și <strong>9 - 3 = 6</strong>!",
        "work_kicker": "Familia de numere (3, 6, 9)", "work_class": "Clasa I · 0-10",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">2 adunări din (3, 6, 9)</div>
            <div class="ex">3 + 6 = <strong>9</strong><br>6 + 3 = <strong>9</strong></div>
          </div>
          <div class="box-card">
            <div class="tag">2 scăderi din (3, 6, 9)</div>
            <div class="ex">9 - 6 = <strong>3</strong><br>9 - 3 = <strong>6</strong></div>
          </div>
        </div>
        """,
        "trap": {"no": "6 - 9 = 3", "yes": "9 - 6 = 3 (la scădere, cel mai mare stă primul!)", "note": "La scădere nu poți schimba ordinea numerelor."},
    },
    # p. 12
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Adunarea 0-20 cu trecere peste 10",
        "rule": "Când suma trece de 10, aplici metoda <strong>„Fă întâi 10!”</strong>: spargi al doilea număr ca să completezi până la 10, apoi aduni ce a mai rămas.",
        "tip": "Exemplu: <strong>8 + 5</strong> → lui 8 îi trebuie <strong>2</strong> până la 10 → spargi 5 în <strong>2 + 3</strong> → 10 + 3 = <strong>13</strong>!",
        "work_kicker": "Pas cu pas: 8 + 5 și 7 + 6", "work_class": "Clasa I · 0-20",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Săritura „Fă 10 întâi!”: 8 + 5 = 8 + 2 + 3 = 13</div>
          {number_line_hops_svg([8, 10, 13], "+2 · +3", CYAN)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Exemplul 1: 8 + 5</div><p class="desc">Îl spargem pe 5 în <strong>2 + 3</strong>.<br><strong>8 + 2 = 10 → 10 + 3 = 13</strong></p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Exemplul 2: 9 + 6</div><p class="desc">Îl spargem pe 6 în <strong>1 + 5</strong>.<br><strong>9 + 1 = 10 → 10 + 5 = 15</strong></p></div>
        </div>
        """,
        "trap": {"no": "9 + 6 = 16", "yes": "9 + 6 = 9 + 1 + 5 = 15 (la +9, scazi 1 din al doilea număr și pui 1 în față!)", "note": "Truc pentru +9: 9 + 6 = 15, 9 + 7 = 16, 9 + 8 = 17!"},
    },
    # p. 13
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Scăderea 0-20 cu trecere peste 10",
        "rule": "Aplici metoda <strong>„Coboară întâi la 10!”</strong>: scazi întâi unitățile ca să ajungi la 10, apoi scazi restul din 10.",
        "tip": "Exemplu: <strong>14 - 6</strong> → scazi întâi <strong>4</strong> (ajungi la 10), apoi mai scazi <strong>2</strong> → 10 - 2 = <strong>8</strong>!",
        "work_kicker": "Pas cu pas: 14 - 6 și 13 - 8", "work_class": "Clasa I · 0-20",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Săritura „Coboară la 10!”: 14 - 6 = 14 - 4 - 2 = 8</div>
          {number_line_hops_svg([14, 10, 8], "-4 · -2", ROSE)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Exemplul 1: 14 - 6</div><p class="desc">Îl spargem pe 6 în <strong>4 + 2</strong>.<br><strong>14 - 4 = 10 → 10 - 2 = 8</strong></p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Exemplul 2: 13 - 8</div><p class="desc">Îl spargem pe 8 în <strong>3 + 5</strong>.<br><strong>13 - 3 = 10 → 10 - 5 = 5</strong></p></div>
        </div>
        """,
        "trap": {"no": "14 - 6 = 12 (ai făcut 6 - 4 = 2 și ai pus 1 în față!)", "yes": "14 - 6 = 8 (verifică: 8 + 6 = 14 ✓)", "note": "Nu scădea niciodată cifra de sus din cifra de jos (6 - 4)!"},
    },
    # p. 14
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Adunarea zecilor întregi și ZU + U",
        "rule": "Zecile întregi se adună ca cifrele mici, cu un <strong>0 la final</strong> (30 + 40 = 70). La <strong>ZU + U</strong> fără trecere, aduni doar unitățile.",
        "tip": "Dacă <strong>3 + 4 = 7</strong>, atunci <strong>30 + 40 = 70</strong>!",
        "work_kicker": "Adunări rapide fără trecere peste ordin", "work_class": "Clasa I · 0-100",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">Zeci + Zeci</div>
            <div class="ex">20 + 30 = <strong>50</strong> (2 Z + 3 Z)</div>
            <div class="ex">40 + 50 = <strong>90</strong> (4 Z + 5 Z)</div>
          </div>
          <div class="box-card">
            <div class="tag">ZU + U (fără trecere)</div>
            <div class="ex">42 + 6 = <strong>48</strong> (2 + 6 = 8)</div>
            <div class="ex">71 + 8 = <strong>79</strong> (1 + 8 = 9)</div>
          </div>
        </div>
        """,
        "trap": {"no": "42 + 5 = 92 (ai adunat 5 la zeci)", "yes": "42 + 5 = 47 (5 e la unități, se adună la 2!)", "note": "Numărul de o singură cifră se adună mereu la unități."},
    },
    # p. 15
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Adunarea ZU + ZU fără trecere peste ordin",
        "rule": "Așezi numerele <strong>unul sub altul</strong>: unități sub unități (U) și zeci sub zeci (Z). Aduni întâi <strong>unitățile</strong>, apoi <strong>zecile</strong>.",
        "tip": "Poți calcula și în minte: zeci + zeci, unități + unități, apoi le lipești!",
        "work_kicker": "Pe coloane: 34 + 25", "work_class": "Clasa I · 0-100",
        "body_html": """
        <div class="calc-layout">
          <div class="col-math">
            <table>
              <thead><tr><th></th><th>Z</th><th>U</th></tr></thead>
              <tbody>
                <tr><td class="op-cell"></td><td>3</td><td>4</td></tr>
                <tr><td class="op-cell">+</td><td>2</td><td>5</td></tr>
                <tr class="res-row"><td class="op-cell">=</td><td>5</td><td>9</td></tr>
              </tbody>
            </table>
          </div>
          <div class="step-list">
            <div class="step-item"><div class="step-dot">1</div><p><strong>Unități:</strong> 4 + 5 = <strong>9</strong>.</p></div>
            <div class="step-item"><div class="step-dot">2</div><p><strong>Zeci:</strong> 3 + 2 = <strong>5</strong>. Rezultat: <strong>59</strong>.</p></div>
          </div>
        </div>
        """,
        "trap": {"no": "Aduni zecile cu unitățile (3 + 5)", "yes": "Mereu pe coloane: U sub U, Z sub Z", "note": "Scrie cifrele ordonat una sub alta în pătrățelele caietului."},
    },
    # p. 16
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Adunarea ZU + U cu trecere peste ordin",
        "rule": "Când unitățile trec de 10 (de ex.: <strong>27 + 6</strong>), completezi întâi la următoarea zece întreagă (30), apoi aduni ce a mai rămas!",
        "tip": "<strong>27 + 6:</strong> 27 + 3 = 30, apoi 30 + 3 = <strong>33</strong>!",
        "work_kicker": "Două metode (în minte și pe coloane)", "work_class": "Clasa I · 0-100",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">În minte: 27 + 6</div>
            <p class="desc">Lui 27 îi trebuie <strong>3</strong> până la 30.<br>Îl spargem pe 6 în <strong>3 + 3</strong>:</p>
            <div class="ex">27 + 3 = 30 → 30 + 3 = <strong>33</strong></div>
          </div>
          <div class="box-card">
            <div class="tag">Pe coloane: 48 + 7</div>
            <p class="desc">8 + 7 = 15 (scriem 5, <strong>+1</strong> la zeci)<br>4 + 1 = 5 → rezultat:</p>
            <div class="ex">48 + 7 = <strong>55</strong></div>
          </div>
        </div>
        """,
        "trap": {"no": "48 + 7 = 45 (ai uitat +1 din minte!)", "yes": "48 + 7 = 55 (zecile urcă de la 4 la 5)", "note": "Când unitățile trec de 10, cifra zecilor crește întotdeauna cu 1."},
    },
    # p. 17
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Adunarea ZU + ZU cu trecere peste ordin",
        "rule": "Aduni unitățile. Când suma unităților e <strong>10 sau mai mult</strong>, scrii ultima cifră jos și treci <strong>+1 în minte</strong> sus, la zeci!",
        "tip": "Scrie mic, cu creionul, acel <strong>+1</strong> deasupra zecilor, ca să nu-l uiți.",
        "work_kicker": "Exemplu pe coloane: 38 + 25", "work_class": "Clasa I · 0-100",
        "body_html": """
        <div class="calc-layout">
          <div class="col-math">
            <table>
              <thead><tr><th></th><th>Z</th><th>U</th></tr></thead>
              <tbody>
                <tr class="borrow-row"><td></td><td>+1</td><td></td></tr>
                <tr><td class="op-cell"></td><td>3</td><td>8</td></tr>
                <tr><td class="op-cell">+</td><td>2</td><td>5</td></tr>
                <tr class="res-row"><td class="op-cell">=</td><td>6</td><td>3</td></tr>
              </tbody>
            </table>
          </div>
          <div class="step-list">
            <div class="step-item"><div class="step-dot">1</div><p><strong>Unități:</strong> 8 + 5 = <strong>13</strong>. Scriem <strong>3</strong>, trecem <strong>+1</strong> la zeci.</p></div>
            <div class="step-item"><div class="step-dot">2</div><p><strong>Zeci:</strong> 3 + 2 + <strong>1</strong> = <strong>6</strong>. Rezultat: <strong>63</strong>.</p></div>
          </div>
        </div>
        """,
        "trap": {"no": "38 + 25 = 53 (ai uitat +1 din minte)", "yes": "38 + 25 = 63", "note": "Începe adunarea zecilor chiar cu acel +1 de sus."},
    },
    # p. 18
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Scăderea zecilor întregi și ZU - U",
        "rule": "Zecile întregi se scad ca cifrele mici, cu un <strong>0 la final</strong> (80 - 30 = 50). La <strong>ZU - U</strong> fără împrumut, scazi doar din unități.",
        "tip": "Dacă <strong>8 - 3 = 5</strong>, atunci <strong>80 - 30 = 50</strong>!",
        "work_kicker": "Scăderi rapide fără împrumut", "work_class": "Clasa I · 0-100",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">Zeci - Zeci</div>
            <div class="ex">70 - 20 = <strong>50</strong> (7 Z - 2 Z)</div>
            <div class="ex">90 - 40 = <strong>50</strong> (9 Z - 4 Z)</div>
          </div>
          <div class="box-card">
            <div class="tag">ZU - U (fără împrumut)</div>
            <div class="ex">58 - 5 = <strong>53</strong> (8 - 5 = 3)</div>
            <div class="ex">89 - 7 = <strong>82</strong> (9 - 7 = 2)</div>
          </div>
        </div>
        """,
        "trap": {"no": "58 - 5 = 8 (ai scăzut 5 din zeci!)", "yes": "58 - 5 = 53 (5 se scade doar din unități: 8 - 5 = 3)", "note": "5 înseamnă 5 unități, nu 50!"},
    },
    # p. 19
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Scăderea ZU - ZU fără trecere peste ordin",
        "rule": "Așezi numărul mai mare sus, aliniat pe coloane (U sub U, Z sub Z). Scazi întâi <strong>unitățile</strong>, apoi <strong>zecile</strong>.",
        "tip": "Verifică mereu prin operația inversă (adunare): <strong>rezultat + scăzător = descăzut</strong>!",
        "work_kicker": "Exemplu pe coloane: 68 - 25", "work_class": "Clasa I · 0-100",
        "body_html": """
        <div class="calc-layout">
          <div class="col-math">
            <table>
              <thead><tr><th></th><th>Z</th><th>U</th></tr></thead>
              <tbody>
                <tr><td class="op-cell"></td><td>6</td><td>8</td></tr>
                <tr><td class="op-cell">-</td><td>2</td><td>5</td></tr>
                <tr class="res-row"><td class="op-cell">=</td><td>4</td><td>3</td></tr>
              </tbody>
            </table>
          </div>
          <div class="step-list">
            <div class="step-item"><div class="step-dot">1</div><p><strong>Unități:</strong> 8 - 5 = <strong>3</strong>.</p></div>
            <div class="step-item"><div class="step-dot">2</div><p><strong>Zeci:</strong> 6 - 2 = <strong>4</strong>. Diferența: <strong>43</strong>.</p></div>
          </div>
        </div>
        """,
        "trap": {"no": "Uiți să verifici și greșești o cifră din grabă", "yes": "Proba rapidă: 43 + 25 = 68 ✓", "note": "Proba prin adunare durează 3 secunde și îți garantează rezultatul corect."},
    },
    # p. 20
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Scăderea ZU - U cu împrumut",
        "rule": "Când unitatea de sus e prea mică (de ex.: <strong>42 - 7</strong>), cobori întâi la zecea întreagă (40), apoi scazi restul din 40!",
        "tip": "<strong>42 - 7:</strong> 42 - 2 = 40, apoi 40 - 5 = <strong>35</strong>!",
        "work_kicker": "Cum scazi fără blocaj: 42 - 7", "work_class": "Clasa I · 0-100",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">În minte: 42 - 7</div>
            <p class="desc">Îl spargem pe 7 în <strong>2 + 5</strong>:</p>
            <div class="ex">42 - 2 = 40 → 40 - 5 = <strong>35</strong></div>
          </div>
          <div class="box-card">
            <div class="tag">Pe coloane: 53 - 8</div>
            <p class="desc">Împrumutăm 1 zece de la 5 (rămâne 4).<br>13 - 8 = 5 → rezultat:</p>
            <div class="ex">53 - 8 = <strong>45</strong></div>
          </div>
        </div>
        """,
        "trap": {"no": "42 - 7 = 45 (ai făcut 7 - 2 = 5)", "yes": "42 - 7 = 35 (zecile coboară de la 4 la 3!)", "note": "La scădere, rezultatul trebuie să fie MAI MIC decât 42!"},
    },
    # p. 21
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Scăderea ZU - ZU cu împrumut",
        "rule": "Când unitatea de sus e mai mică decât cea de jos, <strong>împrumuți 1 zece</strong> (care face 10 unități) și tai cifra zecilor ca să scrii cu 1 mai puțin!",
        "tip": "Taie cifra zecilor cu o linie ușoară și scrie deasupra noua cifră - așa nu uiți că ai împrumutat!",
        "work_kicker": "Exemplu pe coloane: 63 - 28", "work_class": "Clasa I · 0-100",
        "body_html": """
        <div class="calc-layout">
          <div class="col-math">
            <table>
              <thead><tr><th></th><th>Z</th><th>U</th></tr></thead>
              <tbody>
                <tr class="borrow-row"><td></td><td>5</td><td>13</td></tr>
                <tr><td class="op-cell"></td><td><span class="strike">6</span></td><td><span class="strike">3</span></td></tr>
                <tr><td class="op-cell">-</td><td>2</td><td>8</td></tr>
                <tr class="res-row"><td class="op-cell">=</td><td>3</td><td>5</td></tr>
              </tbody>
            </table>
          </div>
          <div class="step-list">
            <div class="step-item"><div class="step-dot">1</div><p><strong>Unități:</strong> 3 - 8 nu se poate. Împrumutăm 1 zece de la 6 (rămâne <strong>5</strong>). 13 - 8 = <strong>5</strong>.</p></div>
            <div class="step-item"><div class="step-dot">2</div><p><strong>Zeci:</strong> 5 - 2 = <strong>3</strong>. Rezultat: <strong>35</strong>.</p></div>
          </div>
        </div>
        """,
        "trap": {"no": "63 - 28 = 45 (ai uitat să scazi 1 din 6)", "yes": "63 - 28 = 35 (verifică: 35 + 28 = 63 ✓)", "note": "După împrumut, zecile scad întotdeauna cu 1."},
    },
    # p. 22
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Proba adunării și a scăderii",
        "rule": "<strong>Proba</strong> înseamnă verificarea rezultatului. Adunarea se verifică prin <strong>scădere</strong> (sau inversând termenii), iar scăderea se verifică prin <strong>adunare</strong>.",
        "tip": "Fă proba la fiecare calcul mai greu - devii propriul tău profesor!",
        "work_kicker": "Cum verifici un calcul în 5 secunde", "work_class": "Clasa I · Verificare",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Bara Întreg-Părți (legătura dintre + și -)</div>
          {part_whole_bar_svg("39 (SUMA / ÎNTREGUL)", "26 (parte)", "13 (parte)")}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Proba adunării: 26 + 13 = 39</div><p class="desc">Scazi o parte din sumă:<br><strong>39 - 13 = 26 ✓</strong> &nbsp;sau&nbsp; <strong>39 - 26 = 13 ✓</strong></p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Proba scăderii: 54 - 21 = 33</div><p class="desc">Aduni cele două părți:<br><strong>33 + 21 = 54 ✓</strong></p></div>
        </div>
        """,
        "trap": {"no": "Faci proba scăderii printr-o scădere greșită (33 - 21)", "yes": "Proba scăderii se face prin ADUNARE (33 + 21 = 54)", "note": "Adunarea și scăderea sunt operații inverse - se verifică una pe alta."},
    },
    # p. 23
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Aflarea numărului necunoscut",
        "rule": "Când lipsește un număr (<strong>a</strong>), întreabă-te: <strong>„Caut numărul cel mai MARE (întregul) sau o PARTE?”</strong> Pentru cel mai mare <strong>aduni</strong>; pentru o parte <strong>scazi</strong>!",
        "tip": "După ce afli numărul, pune-l la locul lui și citește exercițiul cap-coadă!",
        "work_kicker": "Cele 3 cazuri din clasa I", "work_class": "Clasa I · 0-100",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Când cauți ÎNTREGUL → aduni! Când cauți o PARTE → scazi!</div>
          {part_whole_bar_svg("30 (ÎNTREGUL)", "a (parte)", "12 (parte)")}
        </div>
        <div class="grid-3">
          <div class="box-card" style="padding:1.5mm 1.8mm;"><div class="tag">1. a + 12 = 30</div><p class="desc">Cauți o parte → scazi.<br><strong>a = 30 - 12 = 18</strong></p></div>
          <div class="box-card" style="padding:1.5mm 1.8mm;"><div class="tag">2. a - 15 = 20</div><p class="desc">Cauți întregul → aduni.<br><strong>a = 20 + 15 = 35</strong></p></div>
          <div class="box-card" style="padding:1.5mm 1.8mm;"><div class="tag">3. 40 - a = 15</div><p class="desc">Cauți o parte → scazi.<br><strong>a = 40 - 15 = 25</strong></p></div>
        </div>
        """,
        "trap": {"no": "La 40 - a = 15 faci a = 40 + 15 = 55", "yes": "La 40 - a = 15 faci a = 40 - 15 = 25 (40 - 25 = 15 ✓)", "note": "Aduni DOAR când lipsește primul număr de la scădere (a - 15 = 20)!"},
    },
    # p. 24 (OMEN 3418/2013: Ordinea operatiilor fara paranteze)
    {
        "subject": "mate", "tag": "Matematică · Operații",
        "title": "Ordinea operațiilor (adunări și scăderi în lanț)",
        "rule": "Când într-un exercițiu ai mai multe <strong>adunări (+) și scăderi (-)</strong> fără paranteze, le rezolvi <strong>în ordinea în care sunt scrise, de la stânga la dreapta</strong>!",
        "tip": "Subliniază prima operație din stânga, scrie rezultatul ei dedesubt și copiază restul exercițiului!",
        "work_kicker": "Cum calculezi pas cu pas, de la stânga la dreapta", "work_class": "Clasa I · Operații",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">Exemplul 1: 15 - 6 + 4</div>
            <p class="desc" style="font-size:9pt; line-height:1.65;">Pasul 1: <strong>15 - 6 = 9</strong><br>Pasul 2: <strong>9 + 4 = 13</strong> ✓</p>
          </div>
          <div class="box-card" style="background:var(--mate-pale); border-color:var(--mate-badge);">
            <div class="tag">Exemplul 2: 24 + 10 - 8</div>
            <p class="desc" style="font-size:9pt; line-height:1.65;">Pasul 1: <strong>24 + 10 = 34</strong><br>Pasul 2: <strong>34 - 8 = 26</strong> ✓</p>
          </div>
        </div>
        """,
        "trap": {"no": "La 15 - 6 + 4 faci întâi 6 + 4 = 10, apoi 15 - 10 = 5", "yes": "Calculezi ÎNTÂI din stânga: 15 - 6 = 9, apoi 9 + 4 = 13!", "note": "Semnul minus ține doar de numărul din dreapta lui (-6), nu de tot ce urmează."},
    },
    # p. 24
    {
        "subject": "mate", "tag": "Matematică · Probleme",
        "title": "Cuvinte-cheie în probleme",
        "rule": "<strong>„cu ... mai mult”, „în total”, „împreună”</strong> → <strong>adunare (+)</strong>. <strong>„cu ... mai puțin”, „au rămas”, „cu cât mai mult”</strong> → <strong>scădere (-)</strong>.",
        "tip": "Citește problema de două ori: prima dată ca să înțelegi povestea, a doua oară ca să scoți numerele.",
        "work_kicker": "Semnul potrivit după poveste", "work_class": "Clasa I · Probleme",
        "body_html": """
        <div class="grid-2">
          <div class="box-card" style="border-top:2pt solid var(--mate);">
            <div class="tag">Când ADUNI (+)</div>
            <p class="desc">• cu 5 mai mult / mai mare<br>• în total / împreună<br>• a mai primit / au mai venit</p>
            <div class="ex">12 + 5 = <strong>17 creioane</strong></div>
          </div>
          <div class="box-card" style="border-top:2pt solid var(--ro);">
            <div class="tag">Când SCAZI (-)</div>
            <p class="desc">• cu 5 mai puțin / mai mic<br>• au rămas / a dat / a pierdut<br>• cu cât mai mare / mai mult?</p>
            <div class="ex">12 - 5 = <strong>7 creioane</strong></div>
          </div>
        </div>
        """,
        "trap": {"no": "„Cu cât are Ana mai mult decât Radu?” → adunare", "yes": "„Cu cât mai mult?” cere DIFERENȚA → scădere!", "note": "Când compari două cantități (cu cât mai mult/puțin), scazi mereu numărul mai mic din cel mai mare."},
    },
    # p. 25
    {
        "subject": "mate", "tag": "Matematică · Probleme",
        "title": "Probleme cu două operații",
        "rule": "Când o problemă are <strong>două operații</strong>, afli întâi <strong>ce nu știi</strong> (pasul 1), apoi răspunzi la <strong>întrebarea finală</strong> (pasul 2).",
        "tip": "Scrie mereu răspunsul complet cu unitatea (<em>mere, lei, cărți</em>) la final!",
        "work_kicker": "Exemplu rezolvat pas cu pas", "work_class": "Clasa I · Probleme",
        "body_html": """
        <div class="box-card" style="background:var(--mate-pale); border-color:var(--mate-badge);">
          <p class="desc" style="color:var(--ink);">Ana are <strong>14 nuci</strong>, iar Radu are <strong>cu 5 nuci mai puține</strong>. Câte nuci au <strong>împreună</strong>?</p>
        </div>
        <div class="step-list">
          <div class="step-item"><div class="step-dot">1</div><p><strong>Câte nuci are Radu?</strong> → 14 - 5 = <strong>9 nuci</strong></p></div>
          <div class="step-item"><div class="step-dot">2</div><p><strong>Câte nuci au împreună?</strong> → 14 + 9 = <strong>23 de nuci</strong></p></div>
        </div>
        """,
        "trap": {"no": "Te oprești după prima operație (9 nuci)", "yes": "Recitești întrebarea finală („împreună”) → 14 + 9 = 23 de nuci!", "note": "Verifică întotdeauna dacă rezultatul tău chiar răspunde la ultima propoziție a problemei."},
    },
    # p. 26
    {
        "subject": "mate", "tag": "Matematică · Geometrie",
        "title": "Figuri plane (2D) și interior / exterior",
        "rule": "Recunoaștem <strong>pătratul, dreptunghiul, triunghiul și cercul</strong>. Punctele pot fi <strong>în interiorul</strong> figurii, <strong>pe margine (contur)</strong> sau <strong>în exterior</strong>.",
        "tip": "Gândește-te la o curte cu gard: <strong>interior</strong> = în curte, <strong>exterior</strong> = afară din curte!",
        "work_kicker": "Figuri 2D și poziția față de contur", "work_class": "Clasa I · Geometrie",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">Cele 4 figuri plane</div>
            <p class="desc" style="line-height:1.6;">• <strong>Pătrat:</strong> 4 laturi egale, 4 vârfuri<br>• <strong>Dreptunghi:</strong> 4 laturi (2 câte 2 egale)<br>• <strong>Triunghi:</strong> 3 laturi, 3 vârfuri<br>• <strong>Cerc:</strong> linie curbă închisă</p>
          </div>
          <div class="box-card" style="text-align:center;">
            <div class="tag">Interior / Exterior</div>
            <svg viewBox="0 0 140 70" width="128" height="64" style="margin:1mm auto; display:block;">
              <rect x="28" y="12" width="76" height="46" rx="4" fill="#EAF7FD" stroke="#2B9FD6" stroke-width="2"/>
              <circle cx="66" cy="35" r="5" fill="#3B7A1A"/>
              <text x="66" y="51" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.5" font-weight="600" fill="#3B7A1A">interior</text>
              <circle cx="122" cy="24" r="5" fill="#D94C7A"/>
              <text x="122" y="38" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.5" font-weight="600" fill="#A62B54">exterior</text>
            </svg>
          </div>
        </div>
        """,
        "trap": {"no": "Confunzi interiorul cu conturul", "yes": "Interior = înăuntru · Contur = exact pe linie · Exterior = afară", "note": "Un punct aflat exact pe linia figurii este pe contur, nu în exterior."},
    },
    # p. 27
    {
        "subject": "mate", "tag": "Matematică · Geometrie",
        "title": "Axa de simetrie (intuitiv)",
        "rule": "O figură este <strong>simetrică</strong> dacă o poți îndoi pe o linie dreaptă (<strong>axa de simetrie</strong>) astfel încât cele două jumătăți să se potrivească perfect.",
        "tip": "Frunza, fluturele, inima și litera <strong>A</strong> au o axă de simetrie chiar pe mijloc!",
        "work_kicker": "Cum verifici simetria prin îndoire", "work_class": "Clasa I · Geometrie",
        "body_html": """
        <div class="grid-3">
          <div class="box-card" style="text-align:center;">
            <div class="tag">Pătrat (4 axe)</div>
            <svg viewBox="0 0 80 64" width="60" height="50" style="margin:1mm auto; display:block;">
              <rect x="18" y="10" width="44" height="44" fill="#EAF7FD" stroke="#2B9FD6" stroke-width="1.8"/>
              <line x1="40" y1="4" x2="40" y2="60" stroke="#D94C7A" stroke-width="1.4" stroke-dasharray="3 2"/>
              <line x1="12" y1="32" x2="68" y2="32" stroke="#D94C7A" stroke-width="1.4" stroke-dasharray="3 2"/>
            </svg>
          </div>
          <div class="box-card" style="text-align:center;">
            <div class="tag">Dreptunghi (2 axe)</div>
            <svg viewBox="0 0 80 64" width="60" height="50" style="margin:1mm auto; display:block;">
              <rect x="8" y="16" width="64" height="32" fill="#FCEEF3" stroke="#D94C7A" stroke-width="1.8"/>
              <line x1="40" y1="9" x2="40" y2="55" stroke="#2B9FD6" stroke-width="1.4" stroke-dasharray="3 2"/>
              <line x1="2" y1="32" x2="78" y2="32" stroke="#2B9FD6" stroke-width="1.4" stroke-dasharray="3 2"/>
            </svg>
          </div>
          <div class="box-card" style="text-align:center;">
            <div class="tag">Litera A (1 axă)</div>
            <div style="font-family:Fraunces,serif; font-size:26pt; color:var(--minte-dark); line-height:1.1;">A</div>
            <p class="desc">Stânga = Dreapta</p>
          </div>
        </div>
        """,
        "trap": {"no": "Orice linie care taie o figură e axă de simetrie", "yes": "Cele două jumătăți trebuie să fie IDENTICE în oglindă", "note": "Testează cu o foaie de hârtie îndoită pe linie!"},
    },
    # p. 28
    {
        "subject": "mate", "tag": "Matematică · Geometrie",
        "title": "Corpuri geometrice (3D)",
        "rule": "Corpurile geometrice ocupă loc în spațiu (le poți ține în mână): <strong>cub, cuboid, cilindru, sferă, con</strong>.",
        "tip": "Compară cu obiecte reale: <strong>cub</strong> = zar, <strong>cuboid</strong> = cutie de lapte, <strong>cilindru</strong> = tub, <strong>sferă</strong> = minge, <strong>con</strong> = coif de petrecere.",
        "work_kicker": "Cele 5 corpuri geometrice", "work_class": "Clasa I · Geometrie",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;">{solid_3d_svg("cub", 54)}<div class="tag" style="margin-top:0.5mm;">Cub</div><p class="desc">6 fețe pătrate (zar)</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{solid_3d_svg("cuboid", 54)}<div class="tag" style="margin-top:0.5mm;">Cuboid</div><p class="desc">Cutie de pantofi</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{solid_3d_svg("cilindru", 54)}<div class="tag" style="margin-top:0.5mm;">Cilindru</div><p class="desc">Doza, paharul</p></div>
        </div>
        <div class="grid-2" style="margin-top:1.5mm;">
          <div class="box-card" style="text-align:center; padding:1.5mm; display:flex; align-items:center; justify-content:center; gap:3mm;">{solid_3d_svg("con", 48)}<div style="text-align:left;"><div class="tag">Con</div><p class="desc">Cornet de înghețată</p></div></div>
          <div class="box-card" style="text-align:center; padding:1.5mm; display:flex; align-items:center; justify-content:center; gap:3mm;">{solid_3d_svg("sfera", 48)}<div style="text-align:left;"><div class="tag">Sferă</div><p class="desc">Mingea (se rostogolește)</p></div></div>
        </div>
        """,
        "trap": {"no": "Cubul și pătratul sunt același lucru", "yes": "Pătratul e plat (pe foaie); cubul are 6 fețe pătrate (în 3D)", "note": "Când pui un cub pe foaie și îi conturezi baza, obții un pătrat."},
    },
    # p. 29
    {
        "subject": "mate", "tag": "Matematică · Măsurări",
        "title": "Lungimea: centimetrul (cm) și metrul (m)",
        "rule": "Lungimea ne arată <strong>cât de lung, lat sau înalt</strong> este un obiect. Măsurăm cu <strong>rigla</strong> (în <strong>cm</strong>) sau cu <strong>metrul</strong> (în <strong>m</strong>).",
        "tip": "<strong>1 metru = 100 de centimetri</strong> (1 m = 100 cm). Un creion are cam 15 cm; ușa camerei are cam 2 m.",
        "work_kicker": "Cum folosești corect rigla", "work_class": "Clasa I · Măsurări",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2.4mm;">
          <div class="tag">Regula de aur a riglei: aliniezi exact la 0!</div>
          {ruler_cm_svg(6)}
        </div>
        <div class="box-card" style="text-align:center; padding:1.6mm 2.4mm;">
          <p class="desc"><strong>1 m = 100 cm</strong> · Lățimea unui deget ≈ 1 cm · Ușa camerei ≈ 2 m</p>
        </div>
        """,
        "trap": {"no": "Începi măsurarea de la cifra 1 de pe riglă", "yes": "Începi ÎNTOTDEAUNA de la gradația 0!", "note": "Dacă începi de la 1, rezultatul va fi cu 1 cm mai mare."},
    },
    # p. 30
    {
        "subject": "mate", "tag": "Matematică · Măsurări",
        "title": "Capacitatea (litrul) și masa (kilogramul)",
        "rule": "Lichidele (apă, lapte, suc) se măsoară în <strong>litri (l)</strong> cu vasul gradat. Greutatea (masa) se măsoară în <strong>kilograme (kg)</strong> cu cântarul.",
        "tip": "Repere ușoare: o sticlă de lapte = <strong>1 litru</strong>; o pungă de zahăr = <strong>1 kilogram</strong>.",
        "work_kicker": "Unități și instrumente", "work_class": "Clasa I · Măsurări",
        "body_html": f"""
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
        """,
        "trap": {"no": "Măsori laptele în metri sau lungimea în litri", "yes": "Lungime → cm/m · Lichide → litri · Greutate → kg", "note": "Fiecare mărime are propria ei unitate de măsură."},
    },
    # p. 31
    {
        "subject": "mate", "tag": "Matematică · Timpul",
        "title": "Timpul: ceasul (ora fixă și jumătatea)",
        "rule": "Acul <strong>scurt</strong> arată <strong>ora</strong>. Acul <strong>lung</strong> pe <strong>12</strong> înseamnă <strong>ora fixă (:00)</strong>, iar pe <strong>6</strong> înseamnă <strong>și jumătate (:30)</strong>.",
        "tip": "<strong>1 zi = 24 de ore</strong> · <strong>1 oră = 60 de minute</strong> · O jumătate de oră = <strong>30 de minute</strong>.",
        "work_kicker": "Cum citești ora fixă și jumătatea (analogic + digital)", "work_class": "Clasa I · Timpul",
        "body_html": f"""
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:2.2mm;">
            <div class="tag">Ora fixă (acul lung pe 12)</div>
            {clock_svg(3, 0, size=100, highlight_nums=(3,), border_color="#2B9FD6")}
            <div style="margin-top:1.2mm;">{digital_pill("03:00", "#2B9FD6")}</div>
            <p class="desc" style="margin-top:0.8mm;"><strong>Ora 3 fix</strong> (acul scurt roz pe 3)</p>
          </div>
          <div class="box-card" style="text-align:center; padding:2.2mm;">
            <div class="tag">Și jumătate (acul lung pe 6)</div>
            {clock_svg(3, 30, size=100, sector=(0, 180, "#FCEEF3"), highlight_nums=(3,), border_color="#D94C7A")}
            <div style="margin-top:1.2mm;">{digital_pill("03:30", "#D94C7A")}</div>
            <p class="desc" style="margin-top:0.8mm;"><strong>Ora 3 și jumătate</strong> (între 3 și 4)</p>
          </div>
        </div>
        """,
        "trap": {"no": "La 3:30 spui „ora 4 și jumătate”", "yes": "Acul scurt e între 3 și 4 → încă e ora 3 și jumătate!", "note": "Când acul scurt e între două numere, citești mereu numărul de care ABIA a trecut."},
    },
    # p. 32
    {
        "subject": "mate", "tag": "Matematică · Timpul",
        "title": "Calendarul: zile, luni și anotimpuri",
        "rule": "<strong>1 săptămână = 7 zile</strong> · <strong>1 an = 12 luni = 4 anotimpuri</strong>.",
        "tip": "Fiecare anotimp are <strong>3 luni</strong>. Anul începe cu <strong>ianuarie</strong> și se termină cu <strong>decembrie</strong>.",
        "work_kicker": "Toate cele 12 luni grupate pe anotimpuri", "work_class": "Clasa I · Calendarul",
        "body_html": f"""
        <div class="box-card" style="padding:2mm;">
          {seasons_wheel_svg()}
        </div>
        """,
        "trap": {"no": "Încurci iunie cu iulie", "yes": "Iunie e a 6-a lună (se termină școala), iulie e a 7-a lună (mijlocul verii)", "note": "În ordine: iunie (6) → iulie (7) → august (8)."},
    },
    # p. 33
    {
        "subject": "mate", "tag": "Matematică · Banii & Date",
        "title": "Banii (leul, banul) și tabele simple",
        "rule": "În România plătim cu <strong>lei</strong> și <strong>bani</strong> (<strong>1 leu = 100 de bani</strong>). Datele culese le așezăm ordonat într-un <strong>tabel</strong>.",
        "tip": "Când plătești la magazin: <strong>Restul = Banii dați - Prețul produsului</strong>.",
        "work_kicker": "Bancnote uzuale și un calcul de rest", "work_class": "Clasa I · Banii & Date",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2.2mm;">
          <div class="tag">Bancnote și monede uzuale (1 leu = 100 de bani)</div>
          {banknotes_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card"><div class="tag">Echivalență</div><div class="ex">50 de bani + 50 de bani = 1 leu</div></div>
          <div class="box-card"><div class="tag">Exemplu de rest</div><div class="ex">Plătești 14 lei cu 20 de lei → Rest: 6 lei</div></div>
        </div>
        """,
        "trap": {"no": "50 de bani + 50 de bani = 100 de lei", "yes": "50 de bani + 50 de bani = 100 de bani = 1 leu", "note": "Fii atent mereu dacă scrie „bani” sau „lei”."},
    },
]

RO_PAGES = [
    # p. 34
    {
        "subject": "romana", "tag": "Limba română · Alfabet",
        "title": "Alfabetul (litere mari și mici)",
        "rule": "Alfabetul limbii române are <strong>31 de litere</strong>. Fiecare literă are formă <strong>mare</strong> (A) și formă <strong>mică</strong> (a), de tipar și de mână.",
        "tip": "Nu uita cele 5 litere cu semne speciale ale limbii române: <strong>ă, â, î, ș, ț</strong>!",
        "work_kicker": "Toate cele 31 de litere în ordine", "work_class": "Clasa I · Alfabet",
        "body_html": """
        <div class="box-card" style="text-align:center; padding:4mm;">
          <div style="font-family:Fraunces,serif; font-size:12.5pt; font-weight:600; line-height:1.8; letter-spacing:0.05em; color:var(--ink);">
            Aa <span class="v">Ăă Ââ</span> Bb Cc Dd Ee Ff Gg Hh Ii <span class="v">Îî</span><br>
            Jj Kk Ll Mm Nn Oo Pp Qq Rr Ss <span class="v">Șș</span><br>
            Tt <span class="v">Țț</span> Uu Vv Ww Xx Yy Zz
          </div>
        </div>
        """,
        "trap": {"no": "Confunzi literele mici b / d și p / q", "yes": "b are burtica la dreapta (ca la B mare), d are burtica la stânga!", "note": "Truc rapid: cuvântul „bed” (pat, în engleză) - pumnii cu degetele mari în sus formează b la stânga și d la dreapta."},
    },
    # p. 35
    {
        "subject": "romana", "tag": "Limba română · Fonetică",
        "title": "Vocale și consoane",
        "rule": "Vocalele sunt <strong>a, ă, â, e, i, î, o, u</strong> (le poți cânta prelung). Restul literelor sunt <strong>consoane</strong>.",
        "tip": "Fiecare silabă dintr-un cuvânt trebuie să aibă măcar <strong>o vocală</strong>!",
        "work_kicker": "Vocalele și consoanele", "work_class": "Clasa I · Fonetică",
        "body_html": """
        <div class="grid-2">
          <div class="box-card" style="background:var(--ro-pale); border-color:var(--ro-badge);">
            <div class="tag">Vocale</div>
            <div class="big" style="color:var(--ro);">a · ă · â · e · i · î · o · u</div>
            <p class="desc">Se rostesc ușor, cu gura deschisă.</p>
          </div>
          <div class="box-card">
            <div class="tag">Consoane</div>
            <p class="desc" style="font-weight:600; color:var(--ink); line-height:1.6;">b, c, d, f, g, h, j, k, l, m, n, p, q, r, s, ș, t, ț, v, w, x, z</p>
          </div>
        </div>
        """,
        "trap": {"no": "Uiți că ă, â, î sunt vocale", "yes": "ă, â și î sunt vocale la fel ca a, e, i, o, u!", "note": "Când subliniezi vocalele din „măr” sau „pâine”, subliniază-le și pe ă și â."},
    },
    # p. 36 - ce, ci
    {
        "subject": "romana", "tag": "Grupuri de litere · 1/4",
        "title": "Grupurile de litere: ce și ci",
        "rule": "Când litera <strong>c</strong> este urmată de <strong>e</strong> sau <strong>i</strong>, nu se mai citește „c” tare (ca în <em>casă</em>), ci se citește moale: <strong>ce, ci</strong>!",
        "tip": "Exemple de ținut minte: <strong>ce</strong> = <em>cer, cerc, ceas</em>; <strong>ci</strong> = <em>cireșe, cinema, arici</em>.",
        "work_kicker": "Cuvinte cu ce și ci", "work_class": "Clasa I · Grupuri de litere",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Grupul CE</div><div class="ex"><strong>ce</strong>r · <strong>ce</strong>as · <strong>ce</strong>apă<br>re<strong>ce</strong> · dul<strong>ce</strong> · ze<strong>ce</strong></div></div>
          <div class="box-card"><div class="tag">Grupul CI</div><div class="ex"><strong>ci</strong>reșe · <strong>ci</strong>rc · <strong>ci</strong>n<strong>ci</strong><br>ari<strong>ci</strong> · pi<strong>ci</strong>or · <strong>ci</strong>ne</div></div>
        </div>
        """,
        "trap": {"no": "Scrii „ce” ca „che” (de ex.: „cher” în loc de „cer”)", "yes": "Fără „h” se citește moale (cer); cu „h” se citește tare (cheie)!", "note": "Litera „h” din mijloc schimbă complet sunetul."},
    },
    # p. 37 - ge, gi
    {
        "subject": "romana", "tag": "Grupuri de litere · 2/4",
        "title": "Grupurile de litere: ge și gi",
        "rule": "Când litera <strong>g</strong> este urmată de <strong>e</strong> sau <strong>i</strong>, se citește moale: <strong>ge, gi</strong> (ca în <em>ger</em> și <em>girafă</em>)!",
        "tip": "Exemple ușoare: <strong>ge</strong> = <em>geam, deget, minge</em>; <strong>gi</strong> = <em>girafă, colegi, fulgi</em>.",
        "work_kicker": "Cuvinte cu ge și gi", "work_class": "Clasa I · Grupuri de litere",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Grupul GE</div><div class="ex"><strong>ge</strong>r · <strong>ge</strong>am · <strong>ge</strong>antă<br>de<strong>ge</strong>t · min<strong>ge</strong> · nin<strong>ge</strong></div></div>
          <div class="box-card"><div class="tag">Grupul GI</div><div class="ex"><strong>gi</strong>rafă · ma<strong>gi</strong>c · re<strong>gi</strong>nă<br>ful<strong>gi</strong> · cole<strong>gi</strong> · fra<strong>gi</strong></div></div>
        </div>
        """,
        "trap": {"no": "Scrii „minje” sau „ninje” (cu j)", "yes": "Se scriu cu G: min<strong>ge</strong>, nin<strong>ge</strong>, de<strong>ge</strong>t!", "note": "Sunetul din „ge/gi” e diferit de „j” (de ex.: jachetă, jucărie)."},
    },
    # p. 38 - che, chi
    {
        "subject": "romana", "tag": "Grupuri de litere · 3/4",
        "title": "Grupurile de litere: che și chi",
        "rule": "Când pui litera mută <strong>h</strong> între <strong>c</strong> și <strong>e/i</strong>, obții sunetul tare <strong>che, chi</strong> (ca în <em>cheie</em> și <em>chibrit</em>)!",
        "tip": "Litera <strong>h</strong> nu se aude separat - ea este doar „paznicul” care îl păstrează pe <strong>c</strong> tare!",
        "work_kicker": "Cuvinte cu che și chi", "work_class": "Clasa I · Grupuri de litere",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Grupul CHE</div><div class="ex"><strong>che</strong>ie · o<strong>che</strong>lari · bu<strong>che</strong>t<br>pa<strong>che</strong>t · <strong>che</strong>amă · ure<strong>che</strong></div></div>
          <div class="box-card"><div class="tag">Grupul CHI</div><div class="ex"><strong>chi</strong>brit · ro<strong>chi</strong>e · aș<strong>chi</strong>e<br>o<strong>chi</strong> · <strong>chi</strong>tară · ve<strong>chi</strong></div></div>
        </div>
        """,
        "trap": {"no": "Scrii „ceie” sau „ocelari” fără h", "yes": "<strong>che</strong>ie · o<strong>che</strong>lari · ure<strong>che</strong> (cu H în mijloc!)", "note": "Când auzi „k” urmat de e sau i, scrie mereu „che” sau „chi”."},
    },
    # p. 39 - ghe, ghi
    {
        "subject": "romana", "tag": "Grupuri de litere · 4/4",
        "title": "Grupurile de litere: ghe și ghi",
        "rule": "Litera mută <strong>h</strong> între <strong>g</strong> și <strong>e/i</strong> păstrează sunetul tare <strong>ghe, ghi</strong> (ca în <em>ghem</em> și <em>ghiocel</em>)!",
        "tip": "Compară: <strong>ge</strong>am (moale) și <strong>ghe</strong>ață (tare, cu h)!",
        "work_kicker": "Cuvinte cu ghe și ghi", "work_class": "Clasa I · Grupuri de litere",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Grupul GHE</div><div class="ex"><strong>ghe</strong>m · <strong>ghe</strong>ață · <strong>ghe</strong>te<br>în<strong>ghe</strong>țată · ba<strong>ghe</strong>tă · li<strong>ghe</strong>an</div></div>
          <div class="box-card"><div class="tag">Grupul GHI</div><div class="ex"><strong>ghi</strong>ocel · <strong>ghi</strong>ozdan · <strong>ghi</strong>ndă<br>un<strong>ghi</strong>e · tri<strong>unghi</strong> · <strong>ghi</strong>citoare</div></div>
        </div>
        """,
        "trap": {"no": "Scrii „giozdan” sau „gete” fără h", "yes": "<strong>ghi</strong>ozdan · <strong>ghe</strong>te · <strong>ghi</strong>ocel (cu H în mijloc!)", "note": "Dacă se aude „g” tare înainte de e/i, pune obligatoriu litera h."},
    },
    # p. 40 - Grupuri de sunete
    {
        "subject": "romana", "tag": "Limba română · Sunete",
        "title": "Grupuri de sunete: oa, ea, ia, ie, ua, uă",
        "rule": "Aceste perechi de vocale se rostesc <strong>împreună, într-o singură silabă,</strong> și <strong>NU se despart</strong>!",
        "tip": "Atenție la cuvintele care încep cu <strong>ie</strong>: scriem <em>iepure, ied, ieri</em> (cu <strong>i</strong> în față!).",
        "work_kicker": "Exemple ușoare pentru clasa I", "work_class": "Clasa I · Sunete",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">OA</div><div class="ex">s<strong>oa</strong>-re · fl<strong>oa</strong>-re</div></div>
          <div class="box-card"><div class="tag">EA</div><div class="ex">st<strong>ea</strong> · s<strong>ea</strong>-ră</div></div>
          <div class="box-card"><div class="tag">IA</div><div class="ex"><strong>ia</strong>r-nă · <strong>ia</strong>r-bă</div></div>
          <div class="box-card"><div class="tag">IE</div><div class="ex"><strong>ie</strong>-pu-re · p<strong>ie</strong>-tre</div></div>
          <div class="box-card"><div class="tag">UA</div><div class="ex">zi-<strong>ua</strong> · stea-<strong>ua</strong></div></div>
          <div class="box-card"><div class="tag">UĂ</div><div class="ex">do-<strong>uă</strong> · no-<strong>uă</strong></div></div>
        </div>
        """,
        "trap": {"no": "epure · so-a-re · do-u-ă", "yes": "ie-pu-re · soa-re · do-uă", "note": "Grupul „oa” din „soa-re” se citește legat, nu pe bucăți."},
    },
    # p. 41 - Silabe
    {
        "subject": "romana", "tag": "Limba română · Silabe",
        "title": "Despărțirea cuvintelor în silabe",
        "rule": "<strong>Fiecare silabă are o vocală.</strong> O consoană între vocale trece la silaba următoare (<strong>ca-să</strong>); două consoane se despart între ele (<strong>car-te</strong>).",
        "tip": "Verifică mereu cu palma sub bărbie sau bătând din palme!",
        "work_kicker": "Cele 3 cazuri din clasa I", "work_class": "Clasa I · Silabe",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">1 consoană (V-CV)</div><div class="ex">c<span class="v">a</span><span class="dash">-</span>s<span class="v">ă</span> · m<span class="v">a</span><span class="dash">-</span>m<span class="v">a</span></div></div>
          <div class="box-card"><div class="tag">2 consoane (VC-CV)</div><div class="ex">c<span class="v">a</span>r<span class="dash">-</span>t<span class="v">e</span> · m<span class="v">u</span>n<span class="dash">-</span>t<span class="v">e</span></div></div>
          <div class="box-card"><div class="tag">Cu L sau R</div><div class="ex">c<span class="v">a</span><span class="dash">-</span>pr<span class="v">ă</span> · t<span class="v">a</span><span class="dash">-</span>bl<span class="v">ă</span></div></div>
        </div>
        """,
        "trap": {"no": "La capăt de rând rupi cuvântul unde nu mai ai loc (de ex.: c-asă)", "yes": "Desparți DOAR în silabe și nu lași o singură literă pe rând!", "note": "Dacă nu încape toată silaba, treci cuvântul pe rândul următor."},
    },
    # p. 42 - î si â
    {
        "subject": "romana", "tag": "Limba română · Ortografie",
        "title": "Scrierea cu î și â",
        "rule": "<strong>î</strong> se scrie la <strong>începutul</strong> și la <strong>sfârșitul</strong> cuvântului (<em>înger, a coborî</em>). <strong>â</strong> se scrie <strong>în interior</strong> (<em>pâine, câine</em>).",
        "tip": "Dacă cuvântul începe cu acest sunet, e mereu <strong>î</strong> din i! Dacă e la mijloc, e <strong>â</strong> din a!",
        "work_kicker": "Exemple ușoare cu î și â", "work_class": "Clasa I · Ortografie",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">La început / sfârșit → Î</div><div class="ex"><strong>î</strong>n · <strong>î</strong>nger · <strong>î</strong>nvață · a cobor<strong>î</strong></div></div>
          <div class="box-card"><div class="tag">În interior → Â</div><div class="ex">p<strong>â</strong>ine · c<strong>â</strong>ine · r<strong>â</strong>u · m<strong>â</strong>nă · rom<strong>â</strong>n</div></div>
        </div>
        """,
        "trap": {"no": "âmpărat · pîine · cîine", "yes": "împărat · pâine · câine", "note": "Cuvântul „România” se scrie cu â în interior!"},
    },
    # p. 43 - m inainte de p si b
    {
        "subject": "romana", "tag": "Limba română · Ortografie",
        "title": "Scrierea cu m înainte de p și b",
        "rule": "Înainte de <strong>p</strong> și <strong>b</strong> scriem ÎNTOTDEAUNA <strong>m</strong>, niciodată <strong>n</strong>!",
        "tip": "Pentru <strong>m, p, b</strong> lipești ambele buze - de aceea merg mereu împreună!",
        "work_kicker": "Cuvinte uzuale cu mp și mb", "work_class": "Clasa I · Ortografie",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">MP</div><div class="ex">î<strong>mp</strong>ărat · câ<strong>mp</strong> · ti<strong>mp</strong> · co<strong>mp</strong>ot</div></div>
          <div class="box-card"><div class="tag">MB</div><div class="ex">u<strong>mb</strong>relă · zâ<strong>mb</strong>et · bo<strong>mb</strong>oană · li<strong>mb</strong>ă</div></div>
        </div>
        """,
        "trap": {"no": "unbrelă · bonboană · înpărat", "yes": "umbrelă · bomboană · împărat", "note": "Verifică mereu la dictare: ai scris cumva „np” sau „nb”? Transformă-le în „mp” / „mb”!"},
    },
    # p. 44 - Litera x
    {
        "subject": "romana", "tag": "Limba română · Ortografie",
        "title": "Litera x (se aude cs sau gz)",
        "rule": "<strong>X</strong> este o singură literă, dar se aude ca <strong>două sunete</strong>: <strong>cs</strong> (<em>pix, taxi</em>) sau <strong>gz</strong> (<em>examen, exemplu</em>).",
        "tip": "Când auzi „cs” sau „gz” într-un cuvânt, scrie litera <strong>x</strong> (excepție celebră: <em>rucsac</em>).",
        "work_kicker": "Primele cuvinte cu x", "work_class": "Clasa I · Ortografie",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Se aude „cs”</div><div class="ex">pi<strong>x</strong> · ta<strong>x</strong>i · bo<strong>x</strong> · te<strong>x</strong>t · e<strong>x</strong>cursie</div></div>
          <div class="box-card"><div class="tag">Se aude „gz”</div><div class="ex">e<strong>x</strong>amen · e<strong>x</strong>emplu · e<strong>x</strong>ercițiu · e<strong>x</strong>act</div></div>
        </div>
        """,
        "trap": {"no": "pics · tacsi · egzercițiu", "yes": "pix · taxi · exercițiu", "note": "Cuvântul „exercițiu” se scrie cu X, chiar dacă se aude „gz”."},
    },
    # p. 45 - Cuvantul si propozitia
    {
        "subject": "romana", "tag": "Limba română · Comunicare",
        "title": "Cuvântul, propoziția și litera mare",
        "rule": "Propoziția începe ÎNTOTDEAUNA cu <strong>literă mare</strong> și se termină cu <strong>., ?</strong> sau <strong>!</strong>. Scriem cu literă mare și <strong>numele de oameni, animale, orașe și țări</strong>.",
        "tip": "Între două cuvinte lăsăm mereu un <strong>spațiu clar</strong> (cât grosimea unui creion).",
        "work_kicker": "Când folosim litera mare", "work_class": "Clasa I · Scriere",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">1. Început de propoziție</div><div class="ex"><strong>A</strong>fară strălucește soarele.</div></div>
          <div class="box-card"><div class="tag">2. Nume proprii</div><div class="ex"><strong>M</strong>ara · <strong>G</strong>rigore · <strong>T</strong>ârgu <strong>M</strong>ureș · <strong>R</strong>omânia</div></div>
        </div>
        """,
        "trap": {"no": "ana merge la munte.", "yes": "Ana merge la munte.", "note": "Numele de oameni și începutul propoziției au mereu literă mare!"},
    },
    # p. 46 - Punctuatie . ? !
    {
        "subject": "romana", "tag": "Limba română · Punctuație",
        "title": "Semnele de punctuație: .  ?  !",
        "rule": "<strong>Punctul (.)</strong> încheie o propoziție care spune ceva. <strong>Semnul întrebării (?)</strong> pune o întrebare. <strong>Semnul exclamării (!)</strong> arată mirare, bucurie sau poruncă.",
        "tip": "După <strong>. ? !</strong>, următoarea propoziție începe cu <strong>literă mare</strong>!",
        "work_kicker": "Cele 3 semne de final", "work_class": "Clasa I · Punctuație",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Cele 3 semne de la sfârșitul propoziției</div>
          {punctuation_bubbles_svg()}
        </div>
        <div class="box-card" style="padding:1.4mm 2mm; text-align:center;">
          <p class="desc">După <strong>.</strong> , <strong>?</strong> sau <strong>!</strong>, următoarea propoziție începe ÎNTOTDEAUNA cu <strong>literă mare</strong>!</p>
        </div>
        """,
        "trap": {"no": "Uiți punctul la finalul propoziției", "yes": "Orice propoziție are un „capac” la final: . ? sau !", "note": "Fără semn de punctuație, propoziția pare neterminată."},
    },
    # p. 47 - Linia de dialog si virgula
    {
        "subject": "romana", "tag": "Limba română · Punctuație",
        "title": "Linia de dialog (-) și virgula (,)",
        "rule": "<strong>Linia de dialog (-)</strong> se pune la început de rând nou când vorbește un personaj. <strong>Virgula (,)</strong> separă lucrurile într-o enumerare.",
        "tip": "Înainte de <strong>„și”</strong> (la finalul unei enumerări) NU punem virgulă: <em>mere, pere și nuci</em>.",
        "work_kicker": "Exemple ușoare", "work_class": "Clasa I · Punctuație",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Linia de dialog (-)</div><div class="ex">- Bună, Vlad!<br>- Bună, Mara!</div></div>
          <div class="box-card"><div class="tag">Virgula (,) în enumerare</div><div class="ex">Am creioane<strong>,</strong> caiete și radieră.</div></div>
        </div>
        """,
        "trap": {"no": "Scrii dialogul pe același rând, fără linie", "yes": "Fiecare vorbitor începe pe rând nou, cu linie de dialog", "note": "Când vezi linia de dialog, citești cu vocea personajului!"},
    },
    # p. 48 - Cuvinte cu acelasi sens / opus
    {
        "subject": "romana", "tag": "Limba română · Vocabular",
        "title": "Același sens și sens opus",
        "rule": "Unele cuvinte diferite au <strong>același înțeles</strong> (<em>vesel = bucuros</em>), iar altele au <strong>înțeles opus</strong> (<em>vesel ≠ trist</em>).",
        "tip": "Când povestești, schimbă cuvintele care se repetă cu altele care au același sens!",
        "work_kicker": "Exemple pentru clasa I", "work_class": "Clasa I · Vocabular",
        "body_html": """
        <div class="grid-2">
          <div class="box-card" style="border-top:2pt solid var(--ok);"><div class="tag" style="color:var(--ok);">Același sens</div><p class="desc" style="line-height:1.65;">zăpadă = nea = omăt<br>prieten = amic<br>drum = cale · harnic = silitor</p></div>
          <div class="box-card" style="border-top:2pt solid var(--ro);"><div class="tag">Sens opus</div><p class="desc" style="line-height:1.65;">zi ≠ noapte · mare ≠ mic<br>cald ≠ rece · bun ≠ rău<br>aproape ≠ departe</p></div>
        </div>
        """,
        "trap": {"no": "Spui că opusul lui „bun” e „nu bun”", "yes": "Opusul lui „bun” este „rău”", "note": "Caută mereu un alt cuvânt cu sens contrar."},
    },
    # p. 49 - Textul scurt
    {
        "subject": "romana", "tag": "Limba română · Lectură",
        "title": "Textul: titlu, autor, alineat, personaje",
        "rule": "Un text este format din mai multe propoziții legate între ele prin înțeles. Are <strong>titlu</strong> (sus pe mijloc), <strong>autor</strong> și <strong>alineate</strong> (rânduri retrase spre dreapta).",
        "tip": "După ce citești un text scurt, răspunde la 3 întrebări: <strong>Cine? Unde? Ce s-a întâmplat?</strong>",
        "work_kicker": "Elementele unui text scurt", "work_class": "Clasa I · Lectură",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Titlu și autor</div><p class="desc">Titlul ne spune despre ce e textul; autorul este cel care l-a scris.</p></div>
          <div class="box-card"><div class="tag">Alineat și personaje</div><p class="desc">Alineatul marchează o idee nouă; personajele participă la acțiune.</p></div>
        </div>
        """,
        "trap": {"no": "Citești textul mecanic, fără să înțelegi cuvintele", "yes": "Dacă întâlnești un cuvânt necunoscut, întreabă ce înseamnă!", "note": "Citirea adevărată înseamnă să înțelegi povestea, nu doar să rostești literele."},
    },
    # p. 50 - Biletul si felicitarea
    {
        "subject": "romana", "tag": "Limba română · Scriere",
        "title": "Biletul și felicitarea scurtă",
        "rule": "<strong>Biletul</strong> transmite un mesaj scurt cuiva din familie. <strong>Felicitarea</strong> transmite o urare de ziua cuiva sau de sărbători.",
        "tip": "Nu uita să treci la început <strong>cui îi scrii</strong> și <strong>numele tău</strong> la sfârșit!",
        "work_kicker": "Două modele scurte", "work_class": "Clasa I · Scriere",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Model vizual de bilet / felicitare (4 părți esențiale)</div>
          {functional_card_svg("bilet")}
        </div>
        <div class="box-card" style="padding:1.4mm 2mm; text-align:center;">
          <p class="desc"><strong>Biletul</strong> anunță scurt ceva („Am plecat la parc”). <strong>Felicitarea</strong> urează ceva frumos de ziua cuiva sau de sărbători.</p>
        </div>
        """,
        "trap": {"no": "Uiți să te semnezi la final", "yes": "Semnătura stă mereu în dreapta jos!", "note": "Fără semnătură, cel care citește biletul nu știe de la cine e."},
    },
    # p. 52 (OMEN 3418/2013: Invitatia)
    {
        "subject": "romana", "tag": "Limba română · Redactare",
        "title": "Invitația (cum inviți pe cineva la un eveniment)",
        "rule": "<strong>Invitația</strong> este un mesaj scurt prin care chemi pe cineva la o zi de naștere, o serbare sau o expoziție. Ea trebuie să răspundă clar la <strong>4 întrebări</strong>: <em>Cine? Ce? Când? Unde?</em>",
        "tip": "Fără <strong>ziua, ora și locul</strong>, invitatul nu va ști când și unde să vină!",
        "work_kicker": "Model simplu de invitație pentru clasa I", "work_class": "Clasa I · Redactare",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Ce nu trebuie să lipsească niciodată dintr-o invitație</div>
          {functional_card_svg("bilet")}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div class="tag">CE?</div><p class="desc">Evenimentul (ziua mea, serbare)</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div class="tag">CÂND?</div><p class="desc">Ziua, data și ora exactă</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div class="tag">UNDE?</div><p class="desc">Locul + cine invită</p></div>
        </div>
        """,
        "trap": {"no": "Scrii „Te invit la ziua mea!” fără să treci ziua, ora sau locul", "yes": "Verifici cele 4 detalii: cui îi scrii, ce eveniment, când (zi + oră) și unde!", "note": "La final te semnezi clar, ca să știe cine a trimis invitația."},
    },
    # p. 51 - Asezarea in pagina
    {
        "subject": "romana", "tag": "Limba română · Scriere",
        "title": "Așezarea frumoasă în caiet",
        "rule": "Scriem <strong>data</strong> sus în dreapta, <strong>titlul</strong> pe mijloc, lăsăm un <strong>rând liber</strong> și începem textul cu <strong>alineat</strong> (2 degete spațiu).",
        "tip": "Literele de mână stau frumos pe linia de jos, cu aceeași înălțime și înclinare.",
        "work_kicker": "Model de pagină ordonată", "work_class": "Clasa I · Scriere",
        "body_html": f"""
        <div class="box-card" style="padding:2mm;">
          <div class="tag">Cum arată o pagină curată de caiet</div>
          {notebook_page_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">La Română</div><p class="desc">Scrii pe linia subțire, lași <strong>1 deget</strong> spațiu între cuvinte.</p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">La Matematică</div><p class="desc"><strong>O cifră = o pătrățică!</strong> Nu înghesui două cifre în aceeași căsuță.</p></div>
        </div>
        """,
        "trap": {"no": "Lipești titlul de primul rând de text", "yes": "Lași un rând liber sub titlu și pui alineat la text", "note": "Un caiet curat și aerisit se corectează și se citește cu drag."},
    },
]

MINTE_PAGES = [
    # p. 52
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Prietenii lui 10 - fără numărat pe degete",
        "rule_label": "Cheia vitezei la calcul",
        "rule": "Când știi imediat cât îi lipsește oricărei cifre până la 10, adunările și scăderile devin un joc de 2 secunde!",
        "tip": "Joacă zilnic, 1 minut, „Până la 10”: eu zic <strong>7</strong>, tu zici <strong>3</strong>!",
        "work_kicker": "Cele 5 perechi ale lui 10", "work_class": "Clasa I · Minte rapidă",
        "body_html": f"""
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="tag">8 + 2 = 10</div>{ten_frame_svg(10, 8, CYAN, ROSE)}</div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="tag">9 + 1 = 10</div>{ten_frame_svg(10, 9, CYAN, ROSE)}</div>
        </div>
        <div class="box-card" style="text-align:center; padding:1.6mm;">
          <div class="tag">Jocul fulger (spune perechea în 1 secundă!)</div>
          <p class="desc">Eu spun <strong>7</strong> → tu spui <strong>3</strong>! &nbsp;·&nbsp; Eu spun <strong>6</strong> → <strong>4</strong>! &nbsp;·&nbsp; Eu spun <strong>8</strong> → <strong>2</strong>! &nbsp;·&nbsp; Eu spun <strong>5</strong> → <strong>5</strong>!</p>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Provocare în 10 secunde", "custom_row": "<span>Spune prietenul până la 10 pentru: <strong>6 · 2 · 8 · 4 · 9</strong></span><span style='margin-left:auto; font-size:7pt; color:var(--ink-soft);'>4 · 8 · 2 · 6 · 1</span>"},
    },
    # p. 53
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Trucul „Aproape dublu” (6 + 7, 7 + 8)",
        "rule_label": "Scurtătură de calcul mental",
        "rule": "Când aduni două numere vecine (de ex.: <strong>6 + 7</strong>), faci <strong>dublul celui mic + 1</strong>!",
        "tip": "<strong>6 + 7</strong> = 6 + 6 + 1 = 12 + 1 = <strong>13</strong>! Mult mai rapid decât număratul pe degete.",
        "work_kicker": "4 adunări grele devenite ușoare", "work_class": "Clasa I · Minte rapidă",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">5 + 6</div><div class="ex">5 + 5 + 1 = <strong>11</strong></div></div>
          <div class="box-card"><div class="tag">6 + 7</div><div class="ex">6 + 6 + 1 = <strong>13</strong></div></div>
          <div class="box-card"><div class="tag">7 + 8</div><div class="ex">7 + 7 + 1 = <strong>15</strong></div></div>
          <div class="box-card"><div class="tag">8 + 9</div><div class="ex">8 + 8 + 1 = <strong>17</strong></div></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Încearcă fără degete!", "custom_row": "<span><strong>4 + 5 = ?</strong> · <strong>6 + 7 = ?</strong> · <strong>8 + 9 = ?</strong></span><span style='margin-left:auto; font-size:7pt; color:var(--ink-soft);'>9 · 13 · 17</span>"},
    },
    # p. 54
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Scăderea rapidă: „Coboară la 10!”",
        "rule_label": "Truc de calcul mental",
        "rule": "La orice scădere care trece peste 10 (de ex.: <strong>15 - 7</strong>), sari întâi înapoi până la <strong>10</strong> (-5), apoi mai scazi restul (-2)!",
        "tip": "Pentru <strong>minus 9</strong>: scade 10 și adună 1! (de ex.: <strong>16 - 9</strong> → 16 - 10 + 1 = <strong>7</strong>!)",
        "work_kicker": "Exemple rapide", "work_class": "Clasa I · Minte rapidă",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Drumul în 2 pași: 15 - 7 → cobori la 10 (-5), apoi încă -2 = 8</div>
          {number_line_hops_svg([15, 10, 8], "-5 · -2", LAV)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">13 - 5</div><p class="desc">13 - 3 = 10 → 10 - 2 = <strong>8</strong></p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">16 - 9</div><p class="desc">16 - 6 = 10 → 10 - 3 = <strong>7</strong></p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Provocare de 15 secunde", "custom_row": "<span><strong>14 - 9 = ?</strong> · <strong>16 - 8 = ?</strong> · <strong>12 - 5 = ?</strong></span><span style='margin-left:auto; font-size:7pt; color:var(--ink-soft);'>5 · 8 · 7</span>"},
    },
    # p. 55
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Cum citești cursiv, fără să te blochezi la silabe",
        "rule_label": "Citire ușoară",
        "rule": "După ce citești un cuvânt pe silabe (<em>ma-și-nă</em>), <strong>spune-l încă o dată legat</strong> (<em>mașină!</em>) înainte să treci la următorul.",
        "tip": "<strong>10 minute de citit zilnic</strong> (câte 1-2 pagini cu scris mare) fac minuni în clasa I!",
        "work_kicker": "3 pași pentru citirea cursivă", "work_class": "Clasa I · Citire",
        "body_html": """
        <div class="step-list">
          <div class="step-item"><div class="step-dot">1</div><p><strong>Plimbă ușor degetul pe sub rând</strong>, ca să nu sari cuvinte.</p></div>
          <div class="step-item"><div class="step-dot">2</div><p><strong>Citește cuvântul legat</strong> după ce l-ai silabisit, ca să-i înțelegi sensul.</p></div>
          <div class="step-item"><div class="step-dot">3</div><p><strong>Citiți pe roluri:</strong> un rând părintele, un rând copilul - dispare oboseala!</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Jocul „Cuvântul-fulger”", "custom_row": "<span>Alegeți 5 cuvinte scurte din lecție și citiți-le dintr-o singură privire, fără silabisire!</span>"},
    },
    # p. 56
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Cum scrii o dictare fără litere mâncate",
        "rule_label": "Trucul dictării curate",
        "rule": "Înainte să scrii cuvântul, <strong>spune-l încet în gând pe silabe</strong> și ascultă fiecare sunet în timp ce miști creionul.",
        "tip": "La finalul propoziției, recitește ce ai scris, urmărind cu vârful creionului fiecare cuvânt - prinzi imediat literele lipsă!",
        "work_kicker": "Cele 3 verificări la dictare", "work_class": "Clasa I · Scriere",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">1. Începutul</div><p class="desc">Am pus <strong>literă mare</strong> la început și la nume?</p></div>
          <div class="box-card"><div class="tag">2. Căciulițele</div><p class="desc">Am pus semnele la <strong>ă, â, î, ș, ț</strong> și punctul pe <strong>i</strong>?</p></div>
          <div class="box-card"><div class="tag">3. Finalul</div><p class="desc">Am pus semnul de final (<strong>. ? !</strong>)?</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Sfat pentru părinți", "custom_row": "<span>La dictare acasă, citiți mai întâi propoziția în întregime, apoi pe bucăți de 2-3 cuvinte, rar și clar.</span>"},
    },
    # p. 57
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "3 jocuri de 60 de secunde pentru concentrare",
        "rule_label": "Încălzirea minții",
        "rule": "Un minut de joc înainte de teme trezește atenția și reduce visatul cu ochii deschiși!",
        "tip": "Alege un singur joc înainte să deschizi caietul.",
        "work_kicker": "Alege un joc înainte de teme", "work_class": "Clasa I · Concentrare",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">1. Respirația 4-2-4</div><p class="desc">Tragi aer până la 4, ții 2, sufli ușor până la 4 (de 3 ori).</p></div>
          <div class="box-card"><div class="tag">2. Numără înapoi</div><p class="desc">Numără tare înapoi de la 20 la 0 (sau din 2 în 2 de la 20!).</p></div>
          <div class="box-card"><div class="tag">3. 5 lucruri în cameră</div><p class="desc">Numește rapid 5 lucruri rotunde din cameră fără să te ridici.</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Regula biroului", "custom_row": "<span>Pe masă stau doar caietul, penarul și memoratorul. Fără jucării sau ecrane lângă caiet!</span>"},
    },
    # p. 58
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Lista de verificat înainte să închizi caietul",
        "rule_label": "Micul școlar independent",
        "rule": "Verifică-ți tema în <strong>2 minute</strong> înainte să o arăți părinților!",
        "tip": "Obiceiul de a-ți verifica singur munca te ajută în fiecare clasă de acum înainte.",
        "work_kicker": "Cele 6 verificări simple", "work_class": "Clasa I · Independență",
        "body_html": """
        <div class="grid-2">
          <div class="check-item"><div class="chk-box"></div><span>Am scris <strong>data</strong> și am lucrat curat, fără pete.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>Am verificat semnele (<strong>+</strong> sau <strong>-</strong>) la fiecare calcul.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>La probleme am scris și unitatea (mere, lei, cărți).</span></div>
          <div class="check-item"><div class="chk-box"></div><span>Fiecare propoziție începe cu literă mare și are semn de final (<strong>. ? !</strong>).</span></div>
          <div class="check-item"><div class="chk-box"></div><span>Am verificat grupurile <strong>ce, ci, ge, gi, che, chi, ghe, ghi</strong>.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>Am pus caietele în ghiozdan pentru mâine.</span></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Trucul cu creionul", "custom_row": "<span>Treci cu vârful creionului pe sub fiecare rând scris - vei observa singur orice greșeală!</span>"},
    },
    # p. 59
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Harta progresului meu (Clasa I)",
        "rule_label": "Bifează ce stăpânești",
        "rule": "Bifează căsuța de fiecare dată când stăpânești bine un capitol fără să te mai uiți la regulă!",
        "tip": "Fiecare bifă arată cât de mult ai crescut în clasa I!",
        "work_kicker": "Capitolele mele din clasa I", "work_class": "Clasa I · Progres",
        "body_html": """
        <div class="grid-2">
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Numerele 0-100, comparare, pare/impare</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Alfabetul, vocalele și consoanele</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Adunarea și scăderea 0-20 cu trecere peste 10</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Grupurile ce, ci, ge, gi, che, chi, ghe, ghi</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Adunarea și scăderea 0-100 cu împrumut</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Silabe, î/â, mp/mb, x și punctuație (. ? !)</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Probleme, figuri 2D/3D, ceasul, calendarul, banii</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--minte);"></div><span>Trucurile SmartyClub de calcul și citire</span></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Când bifezi toate cele 8 căsuțe...", "custom_row": "<span>Ești 100% pregătit pentru <strong>clasa a II-a</strong>! Felicitări pentru toată munca ta!</span>"},
    },
]

TOC_MATE = [
    ("Numerele 0-31 și 0-100 (Z, U), citire/scriere", "4-6"),
    ("Comparare, ordonare, pare/impare, pas dat", "7-9"),
    ("Adunarea și scăderea 0-10 și 0-20 (cu trecere)", "10-13"),
    ("Adunarea 0-100 (fără și cu trecere)", "14-17"),
    ("Scăderea 0-100 (fără și cu împrumut)", "18-21"),
    ("Proba, necunoscuta, ordinea operațiilor, probleme", "22-26"),
    ("Figuri 2D, simetrie, corpuri 3D", "27-29"),
    ("Lungime, capacitate, masă, ceas, calendar, bani", "30-34"),
]
TOC_RO = [
    ("Alfabetul, vocale și consoane", "35-36"),
    ("Grupuri de litere (ce, ci, ge, gi, che, chi, ghe, ghi)", "37-40"),
    ("Grupuri de sunete și despărțirea în silabe", "41-42"),
    ("Scrierea cu î/â, mp/mb și litera x", "43-45"),
    ("Cuvântul, propoziția, punctuația (. ? ! - ,)", "46-48"),
    ("Sensuri, textul, biletul, invitația, caietul", "49-53"),
]
TOC_MINTE = [
    ("Prietenii lui 10 (fără degete)", "54"),
    ("Aproape dublu și scăderea „Coboară la 10!”", "55-56"),
    ("Citire cursivă și dictare fără litere mâncate", "57-58"),
    ("Jocuri de concentrare, listă de verificare, progres", "59-61"),
]

from clasa1_val4 import add_val4, add_pass2
add_val4(MATE_PAGES, RO_PAGES, MINTE_PAGES)
add_pass2(MATE_PAGES + RO_PAGES + MINTE_PAGES)
from clasa1_val4 import add_pass3
add_pass3(MATE_PAGES + RO_PAGES + MINTE_PAGES)

if __name__ == "__main__":
    build_grade(
        slug="clasa1_ro",
        pdf_name="Memorator-Clasa-1-RO-SmartyClub.pdf",
        grade_roman="I",
        grade_title="Clasa I",
        active_chip="Clasa I",
        subtitle="Esențialul de Matematică și Comunicare din clasa I (0-100, grupuri de litere, silabe), plus trucuri rapide de calcul și citire.",
        age_note="La 7-8 ani, o regulă lungă obosește - exemplul vizual rezolvă totul în câteva secunde.",
        mate_pages=MATE_PAGES,
        ro_pages=RO_PAGES,
        minte_pages=MINTE_PAGES,
        toc_mate=TOC_MATE,
        toc_ro=TOC_RO,
        toc_minte=TOC_MINTE,
    )
