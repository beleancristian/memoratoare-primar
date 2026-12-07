"""Partea I - Matematica (p. 4-15): Numere 0-1000, adunare, scadere, proba, inmultire intro."""
from visuals_svg import (
    base10_overview_svg, base10_two_digit_svg, abacus_svg, even_odd_pairs_svg,
    mult_array_svg, staircase_order_svg, number_line_hops_svg, part_whole_bar_svg,
    CYAN, ROSE
)

PAGES = [
    # p. 4
    {
        "num": 4,
        "subject": "mate",
        "tag": "Matematică · Numere",
        "title": "Numerele 0-100: zeci și unități",
        "rule": "Orice număr de două cifre este format din <strong>zeci (Z)</strong> în stânga și <strong>unități (U)</strong> în dreapta. <strong>1 zece = 10 unități</strong>.",
        "tip": "Când vezi numărul <strong>47</strong>, gândește-te la el ca la 4 pachete de câte 10 și încă 7 bucăți separate.",
        "work_kicker": "Cum citești și descompui un număr de 2 cifre",
        "work_class": "Clasa a II-a · 0-100",
        "body_html": f"""
        <div class="box-card" style="padding:2mm 2.5mm; text-align:center;">
          <div class="tag">Cum arată vizual 47 (zeci + unități)</div>
          {base10_two_digit_svg(4, 7)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:2mm;">
            <div class="tag">Tabelul pozițiilor</div>
            <table class="info-table" style="margin-top:1mm; text-align:center;">
              <tr><th style="text-align:center;">Z</th><th style="text-align:center;">U</th><th style="text-align:center;">Descompunere</th></tr>
              <tr><td><strong>4</strong></td><td><strong>7</strong></td><td>40 + 7 = 47</td></tr>
              <tr><td><strong>8</strong></td><td><strong>0</strong></td><td>80 + 0 = 80</td></tr>
            </table>
          </div>
          <div class="box-card" style="padding:2mm;">
            <div class="tag">Vecinii unui număr</div>
            <p class="desc"><strong>Predecesor</strong> (-1) · <strong>Succesor</strong> (+1)</p>
            <div class="ex" style="text-align:center; font-size:9pt;">46 ← <strong style="color:var(--mate-dark);">47</strong> → 48<br>69 ← <strong style="color:var(--mate-dark);">70</strong> → 71</div>
          </div>
        </div>
        """,
        "trap": {
            "no": "În 47 sunt 40 de zeci",
            "yes": "În 47 sunt 4 zeci și 7 unități",
            "note": "Cifra zecilor e 4 (adică 4 zeci = 40 de unități). Nu confunda numărul de zeci cu valoarea lor.",
        },
    },
    # p. 5
    {
        "num": 5,
        "subject": "mate",
        "tag": "Matematică · Numere",
        "title": "Numerele 0-1000: sute, zeci, unități",
        "rule": "Numerele de trei cifre au <strong>sute (S)</strong>, <strong>zeci (Z)</strong> și <strong>unități (U)</strong>. <strong>1 sută = 10 zeci = 100 de unități</strong>.",
        "tip": "Poziția cifrei îi dă valoarea. În <strong>353</strong>, primul 3 înseamnă 300, iar ultimul 3 înseamnă doar 3.",
        "work_kicker": "Blocuri zecimale (Base-10) și abacul S | Z | U",
        "work_class": "Clasa a II-a · 0-1000",
        "body_html": f"""
        <div class="box-card" style="padding:2mm 2.5mm;">
          {base10_overview_svg()}
        </div>
        <div style="display:grid; grid-template-columns: 0.9fr 1.35fr; gap:2.5mm; align-items:center;">
          <div class="box-card" style="padding:1.8mm 2mm; text-align:center;">
            <div class="tag">Abacul: 358</div>
            {abacus_svg([3, 5, 8], ["S", "Z", "U"], width=112)}
          </div>
          <table class="info-table" style="text-align:center; font-size:7.3pt;">
            <tr><th>Număr</th><th>S</th><th>Z</th><th>U</th><th>Descompunere</th></tr>
            <tr><td><strong>358</strong></td><td>3</td><td>5</td><td>8</td><td style="text-align:left;">300 + 50 + 8</td></tr>
            <tr><td><strong>604</strong></td><td>6</td><td>0</td><td>4</td><td style="text-align:left;">600 + 0 + 4</td></tr>
            <tr><td><strong>1000</strong></td><td colspan="3">1 mie</td><td style="text-align:left;">10 sute</td></tr>
          </table>
        </div>
        """,
        "trap": {
            "no": "„șase sute patru” = 64",
            "yes": "„șase sute patru” = 604",
            "note": "Când nu se aud zecile, pui 0 pe locul zecilor. Un număr care are sute are mereu 3 cifre.",
        },
    },
    # p. 6
    {
        "num": 6,
        "subject": "mate",
        "tag": "Matematică · Numere",
        "title": "Citirea și scrierea numerelor în litere",
        "rule": "Citești de la stânga la dreapta: întâi <strong>sutele</strong>, apoi <strong>zecile</strong>, apoi <strong>unitățile</strong> (cu „și” între zeci și unități de la 21 în sus).",
        "tip": "Atenție la cuvintele cu <strong>s</strong> sau <strong>z</strong>: <em>șaisprezece</em>, <em>optsprezece</em>, <em>douăzeci</em>, <em>șaizeci</em>.",
        "work_kicker": "Exemple de scriere corectă în litere",
        "work_class": "Clasa a II-a · 0-1000",
        "body_html": """
        <table class="info-table">
          <tr><th>Cu cifre</th><th>Cu litere (corect)</th><th>Observație utilă</th></tr>
          <tr><td><strong>14</strong></td><td>paisprezece</td><td>nu „patrusprezece”</td></tr>
          <tr><td><strong>16</strong></td><td>șaisprezece</td><td>fără „e” după „i”</td></tr>
          <tr><td><strong>18</strong></td><td>optsprezece</td><td>se scrie cu „pt”</td></tr>
          <tr><td><strong>60</strong></td><td>șaizeci</td><td>nu „șasezeci”</td></tr>
          <tr><td><strong>245</strong></td><td>două sute patruzeci și cinci</td><td>„sute” se scrie separat</td></tr>
          <tr><td><strong>709</strong></td><td>șapte sute nouă</td><td>nu rostim zero</td></tr>
        </table>
        """,
        "trap": {
            "no": "patrusprezece · șasezeci · doisute",
            "yes": "paisprezece · șaizeci · două sute",
            "note": "La 200 spunem „două sute” (separat), iar „zeci” se leagă de cifră: douăzeci, treizeci, patruzeci.",
        },
    },
    # p. 7
    {
        "num": 7,
        "subject": "mate",
        "tag": "Matematică · Numere",
        "title": "Compararea și ordonarea numerelor",
        "rule": "Mai întâi numeri <strong>câte cifre</strong> are fiecare număr (mai multe cifre = mai mare). Dacă au același număr de cifre, compari pe rând: <strong>S</strong>, apoi <strong>Z</strong>, apoi <strong>U</strong>.",
        "tip": "Gura semnului (<strong>&lt;</strong> sau <strong>&gt;</strong>) se deschide mereu spre numărul <strong>mai mare</strong>.",
        "work_kicker": "Semnele <, >, = și ordonarea",
        "work_class": "Clasa a II-a · 0-1000",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">Mai mic decât</div>
            <div class="big" style="color:var(--mate);">&lt;</div>
            <div class="ex">98 &lt; 102</div>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">Mai mare decât</div>
            <div class="big" style="color:var(--ro);">&gt;</div>
            <div class="ex">540 &gt; 539</div>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">Egal cu</div>
            <div class="big" style="color:var(--minte);">=</div>
            <div class="ex">300 + 20 = 320</div>
          </div>
        </div>
        <div class="box-card" style="padding:2mm 2.5mm;">
          {staircase_order_svg()}
        </div>
        """,
        "trap": {
            "no": "99 > 105 (pentru că 9 > 1)",
            "yes": "99 < 105 (2 cifre < 3 cifre)",
            "note": "Un număr de 3 cifre este ÎNTOTDEAUNA mai mare decât orice număr de 2 cifre.",
        },
    },
    # p. 8
    {
        "num": 8,
        "subject": "mate",
        "tag": "Matematică · Numere",
        "title": "Numere pare, impare și rotunjirea",
        "rule": "Te uiți doar la <strong>ultima cifră</strong>: <strong>0, 2, 4, 6, 8</strong> = număr <strong>par</strong> (cu soț); <strong>1, 3, 5, 7, 9</strong> = număr <strong>impar</strong> (fără soț).",
        "tip": "La <strong>rotunjire</strong>: cifra din dreapta 0-4 → rămâne pe loc (în jos); cifra 5-9 → urcă la următoarea zece/sută.",
        "work_kicker": "Par / impar și regula de rotunjire",
        "work_class": "Clasa a II-a · 0-1000",
        "body_html": f"""
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:2mm;">
            <div class="tag">Pare (cu soț: 0, 2, 4, 6, 8)</div>
            {even_odd_pairs_svg(8, CYAN)}
            <div class="ex">8 = 4 perechi · ex.: 14, 80, 312</div>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm;">
            <div class="tag">Impare (fără soț: 1, 3, 5, 7, 9)</div>
            {even_odd_pairs_svg(7, ROSE)}
            <div class="ex">7 = 3 perechi + 1 · ex.: 21, 75, 403</div>
          </div>
        </div>
        <div class="box-card" style="padding:2mm 2.5mm;">
          <div class="tag">Rotunjirea la zeci și la sute</div>
          <table class="info-table" style="margin-top:1mm;">
            <tr><th>Număr</th><th>Rotunjit la ZECI</th><th>Rotunjit la SUTE</th></tr>
            <tr><td><strong>243</strong></td><td>240 (3 → în jos)</td><td>200 (4 → în jos)</td></tr>
            <tr><td><strong>267</strong></td><td>270 (7 → în sus)</td><td>300 (6 → în sus)</td></tr>
            <tr><td><strong>350</strong></td><td>350 (rotund la zeci)</td><td>400 (5 urcă în sus!)</td></tr>
          </table>
        </div>
        """,
        "trap": {
            "no": "35 rotunjit la zeci = 30",
            "yes": "35 rotunjit la zeci = 40",
            "note": "Când cifra din dreapta este exact 5, rotunjim ÎNTOTDEAUNA în sus!",
        },
    },
    # NEW: Numararea cu pas dat (OMEN 3418)
    {
        "num": 9,
        "subject": "mate",
        "tag": "Matematică · Numere",
        "title": "Numărarea cu pas dat (2, 5, 10, 100)",
        "rule": "A număra cu pas dat înseamnă să <strong>aduni mereu același număr</strong> (crescător) sau să <strong>scazi mereu același număr</strong> (descrescător).",
        "tip": "Când numeri din <strong>10 în 10</strong>, se schimbă doar cifra zecilor. Când numeri din <strong>100 în 100</strong>, se schimbă doar cifra sutelor!",
        "work_kicker": "Cele 4 șiruri pe care le folosești cel mai des",
        "work_class": "Clasa a II-a · 0-1000",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2.5mm;">
          <div class="tag">Sărituri pe axa numerelor (pas +5)</div>
          {number_line_hops_svg([10, 15, 20, 25, 30, 35], "+5", CYAN)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.8mm 2.4mm;">
            <div class="tag">Din 2 în 2 &amp; din 5 în 5</div>
            <div class="ex">24, 26, 28, <strong>30, 32</strong> · 35, 40, 45, <strong>50, 55</strong></div>
          </div>
          <div class="box-card" style="padding:1.8mm 2.4mm;">
            <div class="tag">Din 10 în 10 &amp; din 100 în 100</div>
            <div class="ex">147, 157, <strong>167, 177</strong> · 235, 335, <strong>435, 535</strong></div>
          </div>
        </div>
        """,
        "trap": {
            "no": "După 197 (din 10 în 10) urmează 1107",
            "yes": "După 197 (din 10 în 10) urmează 207!",
            "note": "Când zecile ajung la 9 și mai aduni 1 zece, treci la suta următoare (19 zeci + 1 zece = 20 zeci = 200).",
        },
    },
    # p. 9
    {
        "num": 9,
        "subject": "mate",
        "tag": "Matematică · Operații",
        "title": "Adunarea fără trecere peste ordin",
        "rule": "Așezi numerele <strong>unul sub altul</strong>: unități sub unități, zeci sub zeci, sute sub sute. Aduni de la <strong>dreapta spre stânga</strong> (U → Z → S).",
        "tip": "Numerele care se adună se numesc <strong>termeni</strong>, iar rezultatul se numește <strong>sumă</strong> (sau total).",
        "work_kicker": "Exemplu lucrat pe coloane: 324 + 251",
        "work_class": "Clasa a II-a · 0-1000",
        "body_html": """
        <div class="calc-layout">
          <div class="col-math">
            <table>
              <thead><tr><th></th><th>S</th><th>Z</th><th>U</th></tr></thead>
              <tbody>
                <tr><td class="op-cell"></td><td>3</td><td>2</td><td>4</td></tr>
                <tr><td class="op-cell">+</td><td>2</td><td>5</td><td>1</td></tr>
                <tr class="res-row"><td class="op-cell">=</td><td>5</td><td>7</td><td>5</td></tr>
              </tbody>
            </table>
          </div>
          <div class="step-list">
            <div class="step-item"><div class="step-dot">1</div><p><strong>Unități:</strong> 4 + 1 = <strong>5</strong> (scriem 5 sub U).</p></div>
            <div class="step-item"><div class="step-dot">2</div><p><strong>Zeci:</strong> 2 + 5 = <strong>7</strong> (scriem 7 sub Z).</p></div>
            <div class="step-item"><div class="step-dot">3</div><p><strong>Sute:</strong> 3 + 2 = <strong>5</strong> (scriem 5 sub S). Suma: <strong>575</strong>.</p></div>
          </div>
        </div>
        <div class="box-card">
          <div class="tag">Proprietăți utile ale adunării</div>
          <p class="desc"><strong>Comutativitate:</strong> 25 + 13 = 13 + 25 (ordinea nu schimbă suma) &nbsp;·&nbsp; <strong>Cu zero:</strong> 340 + 0 = 340.</p>
        </div>
        """,
        "trap": {
            "no": "La 324 + 51 scrii 5 sub sute (3)",
            "yes": "La 324 + 51 aliniezi 1 sub 4 și 5 sub 2",
            "note": "Alinierea se face MEREU la dreapta (unități sub unități), chiar dacă al doilea număr are mai puține cifre.",
        },
    },
    # p. 10
    {
        "num": 10,
        "subject": "mate",
        "tag": "Matematică · Operații",
        "title": "Adunarea cu trecere peste ordin",
        "rule": "Când suma pe o coloană ajunge la <strong>10 sau mai mult</strong>, scrii <strong>ultima cifră</strong> jos și <strong>ții 1 în minte</strong> (îl treci sus pe coloana din stânga).",
        "tip": "Scrie mic, cu creionul, acel <strong>+1</strong> deasupra coloanei următoare - așa nu îl uiți niciodată.",
        "work_kicker": "Exemplu lucrat pas cu pas: 368 + 157",
        "work_class": "Clasa a II-a · 0-1000",
        "body_html": """
        <div class="calc-layout">
          <div class="col-math">
            <table>
              <thead><tr><th></th><th>S</th><th>Z</th><th>U</th></tr></thead>
              <tbody>
                <tr class="borrow-row"><td></td><td>+1</td><td>+1</td><td></td></tr>
                <tr><td class="op-cell"></td><td>3</td><td>6</td><td>8</td></tr>
                <tr><td class="op-cell">+</td><td>1</td><td>5</td><td>7</td></tr>
                <tr class="res-row"><td class="op-cell">=</td><td>5</td><td>2</td><td>5</td></tr>
              </tbody>
            </table>
          </div>
          <div class="step-list">
            <div class="step-item"><div class="step-dot">1</div><p><strong>Unități:</strong> 8 + 7 = <strong>15</strong>. Scriem <strong>5</strong>, trecem <strong>+1</strong> la zeci.</p></div>
            <div class="step-item"><div class="step-dot">2</div><p><strong>Zeci:</strong> 6 + 5 + <strong>1</strong> = <strong>12</strong>. Scriem <strong>2</strong>, trecem <strong>+1</strong> la sute.</p></div>
            <div class="step-item"><div class="step-dot">3</div><p><strong>Sute:</strong> 3 + 1 + <strong>1</strong> = <strong>5</strong>. Rezultat final: <strong>525</strong>.</p></div>
          </div>
        </div>
        """,
        "trap": {
            "no": "368 + 157 = 415 (ai uitat +1 din minte)",
            "yes": "368 + 157 = 525",
            "note": "Începe adunarea coloanei următoare chiar cu acel +1 din minte, ca să nu-l sari.",
        },
    },
    # p. 11
    {
        "num": 11,
        "subject": "mate",
        "tag": "Matematică · Operații",
        "title": "Scăderea fără trecere peste ordin",
        "rule": "Așezi numărul <strong>mai mare sus</strong> și pe cel mai mic jos, aliniat la dreapta (U sub U, Z sub Z, S sub S). Scazi de la <strong>dreapta la stânga</strong>.",
        "tip": "Termenii scăderii: <strong>descăzut</strong> - <strong>scăzător</strong> = <strong>diferență</strong> (sau rest).",
        "work_kicker": "Exemplu lucrat pe coloane: 685 - 243",
        "work_class": "Clasa a II-a · 0-1000",
        "body_html": """
        <div class="calc-layout">
          <div class="col-math">
            <table>
              <thead><tr><th></th><th>S</th><th>Z</th><th>U</th></tr></thead>
              <tbody>
                <tr><td class="op-cell"></td><td>6</td><td>8</td><td>5</td></tr>
                <tr><td class="op-cell">-</td><td>2</td><td>4</td><td>3</td></tr>
                <tr class="res-row"><td class="op-cell">=</td><td>4</td><td>4</td><td>2</td></tr>
              </tbody>
            </table>
          </div>
          <div class="step-list">
            <div class="step-item"><div class="step-dot">1</div><p><strong>Unități:</strong> 5 - 3 = <strong>2</strong>.</p></div>
            <div class="step-item"><div class="step-dot">2</div><p><strong>Zeci:</strong> 8 - 4 = <strong>4</strong>.</p></div>
            <div class="step-item"><div class="step-dot">3</div><p><strong>Sute:</strong> 6 - 2 = <strong>4</strong>. Diferența este <strong>442</strong>.</p></div>
          </div>
        </div>
        <div class="box-card">
          <div class="tag">Cazuri speciale la scădere</div>
          <p class="desc"><strong>Orice număr minus 0</strong> rămâne la fel (470 - 0 = 470) &nbsp;·&nbsp; <strong>Un număr minus el însuși</strong> dă 0 (470 - 470 = 0).</p>
        </div>
        """,
        "trap": {
            "no": "Scăderea se poate inversa: 243 - 685",
            "yes": "Descăzutul (sus) trebuie să fie mereu mai mare sau egal cu scăzătorul",
            "note": "Spre deosebire de adunare, la scădere NU poți schimba ordinea numerelor.",
        },
    },
    # p. 12
    {
        "num": 12,
        "subject": "mate",
        "tag": "Matematică · Operații",
        "title": "Scăderea cu împrumut (și peste zero)",
        "rule": "Când cifra de sus e mai mică decât cea de jos, <strong>împrumuți 1</strong> de la coloana din stânga (care valorează 10 în coloana ta).",
        "tip": "<strong>Ce faci când dai peste 0?</strong><br>Treci mai departe la sute. Suta împrumutată lasă <strong>9</strong> la zeci și duce <strong>10</strong> la unități.",
        "work_kicker": "Exemplu lucrat pas cu pas: 402 - 157",
        "work_class": "Clasa a II-a · 0-1000",
        "body_html": """
        <div class="calc-layout">
          <div class="col-math">
            <table>
              <thead><tr><th></th><th>S</th><th>Z</th><th>U</th></tr></thead>
              <tbody>
                <tr class="borrow-row"><td></td><td>3</td><td>9</td><td>12</td></tr>
                <tr><td class="op-cell"></td><td><span class="strike">4</span></td><td><span class="strike">0</span></td><td><span class="strike">2</span></td></tr>
                <tr><td class="op-cell">-</td><td>1</td><td>5</td><td>7</td></tr>
                <tr class="res-row"><td class="op-cell">=</td><td>2</td><td>4</td><td>5</td></tr>
              </tbody>
            </table>
          </div>
          <div class="step-list">
            <div class="step-item"><div class="step-dot">1</div><p><strong>La unități:</strong> 2 - 7 nu se poate. Zecile au 0, așa că împrumutăm 1 sută de la 4 (rămâne <strong>3</strong>).</p></div>
            <div class="step-item"><div class="step-dot">2</div><p><strong>Peste zero:</strong> 0 devine 10 zeci, dă 1 zece la unități și rămâne <strong>9</strong>. Unitățile devin <strong>12</strong>.</p></div>
            <div class="step-item"><div class="step-dot">3</div><p><strong>Scădem pe coloane:</strong> 12 - 7 = <strong>5</strong>, apoi 9 - 5 = <strong>4</strong>, apoi 3 - 1 = <strong>2</strong>. Rezultat: <strong>245</strong>.</p></div>
          </div>
        </div>
        """,
        "trap": {
            "no": "402 - 157 = 355",
            "yes": "402 - 157 = 245",
            "note": "Nu uita să scazi 1 și din cifra de la care ai împrumutat, iar când treci peste 0, acesta devine 9, nu 10.",
        },
    },
    # p. 13
    {
        "num": 13,
        "subject": "mate",
        "tag": "Matematică · Operații",
        "title": "Proba și aflarea numărului necunoscut",
        "rule": "Adunarea și scăderea sunt <strong>operații inverse</strong>. Proba adunării se face prin scădere, iar proba scăderii prin adunare.",
        "tip": "Când cauți un număr necunoscut (<strong>a</strong>), întreabă-te întâi: <em>„Caut ÎNTREGUL (cel mai mare) sau o PARTE?”</em>",
        "work_kicker": "Cele 3 cazuri de aflare a necunoscutei",
        "work_class": "Clasa a II-a · 0-1000",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2.5mm;">
          <div class="tag">Schema ÎNTREG și PĂRȚI (de ce scazi sau aduni)</div>
          {part_whole_bar_svg("60 (ÎNTREGUL)", "a (parte)", "25 (parte)")}
        </div>
        <div class="grid-3">
          <div class="box-card" style="padding:1.8mm 2.2mm;">
            <div class="tag">1. Termen necunoscut</div>
            <div class="big" style="font-size:10.5pt;">a + 25 = 60</div>
            <div class="ex">a = 60 - 25 = <strong>35</strong></div>
          </div>
          <div class="box-card" style="padding:1.8mm 2.2mm;">
            <div class="tag">2. Descăzut (ÎNTREG)</div>
            <div class="big" style="font-size:10.5pt;">a - 18 = 42</div>
            <div class="ex">a = 42 + 18 = <strong>60</strong></div>
          </div>
          <div class="box-card" style="padding:1.8mm 2.2mm;">
            <div class="tag">3. Scăzător (parte)</div>
            <div class="big" style="font-size:10.5pt;">75 - a = 30</div>
            <div class="ex">a = 75 - 30 = <strong>45</strong></div>
          </div>
        </div>
        """,
        "trap": {
            "no": "La 75 - a = 30 → a = 75 + 30 = 105",
            "yes": "La 75 - a = 30 → a = 75 - 30 = 45",
            "note": "Pune numărul găsit la locul lui în exercițiu: 75 - 105 nu se poate! 75 - 45 = 30 ✓",
        },
    },
    # p. 14
    {
        "num": 14,
        "subject": "mate",
        "tag": "Matematică · Probleme",
        "title": "Cuvinte-cheie la adunare și scădere",
        "rule": "În probleme, cuvintele îți spun operația: <strong>„cu ... mai mult”, „în total”, „împreună”</strong> → <strong>+</strong>; <strong>„cu ... mai puțin”, „au rămas”, „diferența”</strong> → <strong>-</strong>.",
        "tip": "Nu ghici operația doar după un cuvânt - imaginează-ți povestea: <em>s-au strâns mai multe sau au plecat?</em>",
        "work_kicker": "Dicționar rapid pentru probleme",
        "work_class": "Clasa a II-a · Probleme",
        "body_html": """
        <div class="grid-2">
          <div class="box-card" style="border-top:2pt solid var(--mate);">
            <div class="tag">Când ADUNI (+)</div>
            <p class="desc">• <strong>cu 12 mai mult</strong> / mai mare<br>• <strong>în total</strong> / împreună / suma<br>• au mai venit / a mai primit<br>• mărește cu 12</p>
            <div class="ex">Ana are 15 lei, Dan cu 12 mai mult:<br>15 + 12 = <strong>27 lei</strong></div>
          </div>
          <div class="box-card" style="border-top:2pt solid var(--ro);">
            <div class="tag" style="color:var(--ro-dark);">Când SCAZI (-)</div>
            <p class="desc">• <strong>cu 12 mai puțin</strong> / mai mic<br>• <strong>au rămas</strong> / restul / diferența<br>• a dat / au plecat / s-au vândut<br>• <strong>cu cât</strong> e mai mare A decât B?</p>
            <div class="ex">Din 30 de mere a dat 12:<br>30 - 12 = <strong>18 mere</strong></div>
          </div>
        </div>
        """,
        "trap": {
            "no": "„Cu cât e mai mare 40 decât 15?” → 40 + 15",
            "yes": "„Cu cât e mai mare 40 decât 15?” → 40 - 15 = 25",
            "note": "Întrebarea „Cu cât mai mult / mai mare?” cere MEREU diferența (scădere)!",
        },
    },
    # p. 15
    {
        "num": 15,
        "subject": "mate",
        "tag": "Matematică · Înmulțire",
        "title": "Înmulțirea: ce înseamnă și cazuri speciale",
        "rule": "Înmulțirea este o <strong>adunare repetată de termeni egali</strong>. Numerele care se înmulțesc se numesc <strong>factori</strong>, iar rezultatul se numește <strong>produs</strong>.",
        "tip": "<strong>3 × 4</strong> înseamnă „de 3 ori câte 4” (4 + 4 + 4 = 12). Ordinea factorilor nu schimbă produsul: <strong>3 × 4 = 4 × 3</strong>.",
        "work_kicker": "Cum funcționează și cele 3 reguli de aur",
        "work_class": "Clasa a II-a · Înmulțire",
        "body_html": f"""
        <div class="box-card" style="display:grid; grid-template-columns: 1.05fr 1fr; gap:2.5mm; align-items:center; padding:2.2mm 3mm;">
          <div>{mult_array_svg(3, 4)}</div>
          <div style="text-align:center;">
            <div class="tag">Adunare repetată → Înmulțire</div>
            <div style="font-size:10.5pt; font-weight:700; margin-top:1mm;">4 + 4 + 4 = <strong style="color:var(--mate-dark);">3 × 4 = 12</strong></div>
            <p class="desc" style="margin-top:1mm;"><strong>3</strong> (factor) × <strong>4</strong> (factor) = <strong>12</strong> (produs)</p>
          </div>
        </div>
        <div class="grid-3">
          <div class="box-card">
            <div class="tag">Înmulțirea cu 0</div>
            <div class="big">a × 0 = 0</div>
            <p class="desc">Zero „înghite” orice număr: 7 × 0 = 0.</p>
          </div>
          <div class="box-card">
            <div class="tag">Înmulțirea cu 1</div>
            <div class="big">a × 1 = a</div>
            <p class="desc">Numărul rămâne neschimbat: 7 × 1 = 7.</p>
          </div>
          <div class="box-card">
            <div class="tag">Schimbarea ordinii</div>
            <div class="big">a × b = b × a</div>
            <p class="desc">2 × 8 = 8 × 2 = 16 (înveți jumătate de tablă!).</p>
          </div>
        </div>
        """,
        "trap": {
            "no": "6 × 0 = 6 · 6 × 1 = 7",
            "yes": "6 × 0 = 0 · 6 × 1 = 6",
            "note": "Nu confunda cu adunarea! 6 + 0 = 6, dar 6 × 0 = 0 (de 6 ori nimic = nimic).",
        },
    },
]
