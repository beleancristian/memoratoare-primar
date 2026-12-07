"""Partea I - Matematica (p. 16-33): Tabla inmultirii, impartire, ordine operatii, probleme."""
from visuals_svg import sharing_groups_svg
from visuals_svg import order_of_ops_stairs_svg
from visuals_svg import mult_table_visual_svg


def _mult_page(n: int, page_num: int, rule: str, tip: str, trap_no: str, trap_yes: str, trap_note: str) -> dict:
    left_rows = "".join(
        f'<div class="mult-row"><span class="eq">{n} × {i}</span><span class="ans">{n*i}</span></div>'
        for i in range(1, 6)
    )
    right_rows = "".join(
        f'<div class="mult-row"><span class="eq">{n} × {i}</span><span class="ans">{n*i}</span></div>'
        for i in range(6, 11)
    )
    return {
        "num": page_num,
        "subject": "mate",
        "tag": f"Tabla înmulțirii · ×{n}",
        "title": f"Înmulțirea cu {n}",
        "rule": rule,
        "tip": tip,
        "work_kicker": f"Toată tabla lui {n} (de la 1 la 10)",
        "work_class": "Clasa a II-a · Înmulțire",
        "body_html": f"""
        <div class="box-card" style="padding:1.2mm 1.8mm; margin-bottom:1.2mm;">{mult_table_visual_svg(n)}</div>
        <div class="mult-layout">
          <div class="mult-col">{left_rows}</div>
          <div class="mult-col">{right_rows}</div>
        </div>
        """,
        "trap": {"no": trap_no, "yes": trap_yes, "note": trap_note},
    }


PAGES = [
    # p. 16 - x2
    _mult_page(
        2, 16,
        "A înmulți cu <strong>2</strong> înseamnă <strong>să dublezi numărul</strong> (îl aduni cu el însuși: 2 × 7 = 7 + 7).",
        "Toate rezultatele din tabla lui 2 sunt <strong>numere pare</strong> (se termină în 0, 2, 4, 6 sau 8).",
        "2 × 8 = 14", "2 × 8 = 16",
        "Gândește-te la dublu: 8 + 8 = 16. Dacă rezultatul e impar, sigur e o greșeală.",
    ),
    # p. 17 - x3
    _mult_page(
        3, 17,
        "Sari din <strong>3 în 3</strong>: 3, 6, 9, 12, 15, 18, 21, 24, 27, 30.",
        "<strong>Truc de verificare:</strong> adună cifrele rezultatului! Mereu îți dă <strong>3, 6 sau 9</strong> (ex: 24 → 2 + 4 = 6).",
        "3 × 7 = 24", "3 × 7 = 21",
        "Verifică cu 3 × 7: 3 × 6 = 18, mai adaugi 3 → 21 (2 + 1 = 3 ✓).",
    ),
    # p. 18 - x4
    _mult_page(
        4, 18,
        "A înmulți cu <strong>4</strong> înseamnă <strong>dublul dublului</strong>! (4 × 7 → dublul lui 7 e 14, dublul lui 14 e 28).",
        "Toate rezultatele din tabla lui 4 sunt <strong>numere pare</strong> și se pot verifica împărțind de două ori la 2.",
        "4 × 8 = 36", "4 × 8 = 32",
        "Dublul lui 8 e 16; dublul lui 16 e 32 (4 × 9 e 36, nu 4 × 8).",
    ),
    # p. 19 - x5
    _mult_page(
        5, 19,
        "Rezultatele din tabla lui <strong>5</strong> se termină mereu în <strong>0</strong> (la număr par) sau în <strong>5</strong> (la număr impar).",
        "Gândește ca la ceas (minutele din 5 în 5): 5, 10, 15, 20, 25, 30, 35, 40, 45, 50.",
        "5 × 7 = 30", "5 × 7 = 35",
        "7 este număr impar → rezultatul se termină obligatoriu în 5!",
    ),
    # p. 20 - x6
    _mult_page(
        6, 20,
        "<strong>6 = 5 + 1</strong>: când uiți un produs cu 6, calculează cu 5 și mai adaugă o dată numărul! (6 × 7 = 35 + 7 = 42).",
        "<strong>Rimă ușor de reținut:</strong> 6 × 4 = 24, 6 × 6 = 36, 6 × 8 = 48 (ultima cifră e chiar numărul!).",
        "6 × 7 = 48", "6 × 7 = 42",
        "6 × 8 = 48 (rimează cu 8), iar 6 × 7 e cu 6 mai mic: 48 - 6 = 42.",
    ),
    # p. 21 - x7
    _mult_page(
        7, 21,
        "Cea mai mare parte din tabla lui <strong>7</strong> o știi deja invers (7 × 2 = 2 × 7). De reținut cu grijă: <strong>7 × 7 = 49</strong> și <strong>7 × 8 = 56</strong>.",
        "<strong>Truc pentru 7 × 8 = 56:</strong> citește cifrele la rând: <strong>5, 6, 7, 8</strong> → <strong>56 = 7 × 8</strong>!",
        "7 × 8 = 54", "7 × 8 = 56",
        "54 este 6 × 9. Pentru 7 × 8 ține minte șirul 5-6-7-8 (56 = 7 × 8).",
    ),
    # p. 22 - x8
    _mult_page(
        8, 22,
        "Poți ajunge la <strong>×8</strong> dublând de 3 ori (ex: 8 × 6 → 12 → 24 → 48) sau făcând <strong>×10 minus ×2</strong>.",
        "Uită-te la ultimele cifre din tabla lui 8: <strong>8, 6, 4, 2, 0</strong> - apoi se repetă exact la fel: <strong>8, 6, 4, 2, 0</strong>!",
        "8 × 8 = 62", "8 × 8 = 64",
        "8 × 8 = 64. Verifică prin dublare: 8 × 4 = 32, iar 32 + 32 = 64.",
    ),
    # p. 23 - x9
    _mult_page(
        9, 23,
        "<strong>Trucul lui 9:</strong> cifra zecilor este <strong>cu 1 mai mică</strong> decât numărul cu care înmulțești, iar <strong>suma cifrelor e mereu 9</strong>!",
        "Exemplu <strong>9 × 7</strong>: zecile = 7 - 1 = <strong>6</strong>; ce aduni la 6 ca să facă 9? <strong>3</strong> → <strong>63</strong>!",
        "9 × 6 = 56", "9 × 6 = 54",
        "5 + 6 = 11 (nu e 9!). 5 + 4 = 9 ✓. Suma cifrelor te salvează mereu la tabla lui 9.",
    ),
    # p. 24 - x10
    _mult_page(
        10, 24,
        "Când înmulțești un număr cu <strong>10</strong>, îi adaugi pur și simplu un <strong>0 la final</strong> (10 × 7 = 70, 10 × 10 = 100).",
        "Tabla lui 10 este cea mai rapidă și te ajută să verifici și tabla lui 5 (jumătate) și tabla lui 9 (scazi o dată numărul).",
        "10 × 10 = 1000", "10 × 10 = 100",
        "Adaugi un singur 0 la 10: 10 + un 0 = 100 (1000 are trei zerouri).",
    ),
    # p. 25 - Impartirea intro
    {
        "num": 25,
        "subject": "mate",
        "tag": "Matematică · Împărțire",
        "title": "Împărțirea: ce înseamnă și legătura cu înmulțirea",
        "rule": "Împărțirea înseamnă să <strong>împarți în părți egale</strong>. Termenii: <strong>deîmpărțit : împărțitor = cât</strong>.",
        "tip": "Nu există o tablă separată de tocit! Întreabă-te: <em>„Cu ce înmulțesc 4 ca să obțin 24?”</em> → <strong>6</strong>!",
        "work_kicker": "Împărțirea este înmulțirea citită invers",
        "work_class": "Clasa a II-a · Împărțire",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2.4mm;">
          <div class="tag">24 de bomboane împărțite egal la 4 copii → 24 : 4 = 6</div>
          {sharing_groups_svg(4, 6)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.8mm 2.4mm;">
            <div class="tag">Cei 3 termeni ai împărțirii</div>
            <p class="desc"><strong>24</strong> (deîmpărțit) : <strong>4</strong> (împărțitor) = <strong>6</strong> (cât)</p>
          </div>
          <div class="box-card" style="padding:1.8mm 2.4mm;">
            <div class="tag">Familia de operații (4, 6, 24)</div>
            <div class="ex">4 × 6 = 24 → 24 : 4 = 6 și 24 : 6 = 4</div>
          </div>
        </div>
        """,
        "trap": {
            "no": "4 : 24 = 6",
            "yes": "24 : 4 = 6",
            "note": "La împărțire (ca la scădere), numărul pe care îl împarți (cel mai mare) stă MEREU primul!",
        },
    },
    # p. 26 - Impartirea la 2, 3, 4, 5
    {
        "num": 26,
        "subject": "mate",
        "tag": "Matematică · Împărțire",
        "title": "Împărțirea la 2, 3, 4 și 5",
        "rule": "<strong>: 2</strong> = jumătatea numărului. <strong>: 4</strong> = jumătatea jumătății. Pentru <strong>: 3</strong> și <strong>: 5</strong>, verifică rapid cu tabla înmulțirii.",
        "tip": "Exemplu la <strong>: 4</strong>: cât face 32 : 4? Jumătatea lui 32 e 16; jumătatea lui 16 e <strong>8</strong>!",
        "work_kicker": "Tabel rapid pentru 2, 3, 4 și 5",
        "work_class": "Clasa a II-a · Împărțire",
        "body_html": """
        <div class="grid-4">
          <div class="box-card">
            <div class="tag">La 2</div>
            <p class="desc" style="font-variant-numeric:tabular-nums; line-height:1.55;">
              2:2=<strong>1</strong><br>4:2=<strong>2</strong><br>6:2=<strong>3</strong><br>8:2=<strong>4</strong><br>10:2=<strong>5</strong><br>12:2=<strong>6</strong><br>14:2=<strong>7</strong><br>16:2=<strong>8</strong><br>18:2=<strong>9</strong><br>20:2=<strong>10</strong>
            </p>
          </div>
          <div class="box-card">
            <div class="tag">La 3</div>
            <p class="desc" style="font-variant-numeric:tabular-nums; line-height:1.55;">
              3:3=<strong>1</strong><br>6:3=<strong>2</strong><br>9:3=<strong>3</strong><br>12:3=<strong>4</strong><br>15:3=<strong>5</strong><br>18:3=<strong>6</strong><br>21:3=<strong>7</strong><br>24:3=<strong>8</strong><br>27:3=<strong>9</strong><br>30:3=<strong>10</strong>
            </p>
          </div>
          <div class="box-card">
            <div class="tag">La 4</div>
            <p class="desc" style="font-variant-numeric:tabular-nums; line-height:1.55;">
              4:4=<strong>1</strong><br>8:4=<strong>2</strong><br>12:4=<strong>3</strong><br>16:4=<strong>4</strong><br>20:4=<strong>5</strong><br>24:4=<strong>6</strong><br>28:4=<strong>7</strong><br>32:4=<strong>8</strong><br>36:4=<strong>9</strong><br>40:4=<strong>10</strong>
            </p>
          </div>
          <div class="box-card">
            <div class="tag">La 5</div>
            <p class="desc" style="font-variant-numeric:tabular-nums; line-height:1.55;">
              5:5=<strong>1</strong><br>10:5=<strong>2</strong><br>15:5=<strong>3</strong><br>20:5=<strong>4</strong><br>25:5=<strong>5</strong><br>30:5=<strong>6</strong><br>35:5=<strong>7</strong><br>40:5=<strong>8</strong><br>45:5=<strong>9</strong><br>50:5=<strong>10</strong>
            </p>
          </div>
        </div>
        """,
        "trap": {
            "no": "28 : 4 = 8",
            "yes": "28 : 4 = 7 (pentru că 7 × 4 = 28)",
            "note": "Înmulțește mereu rezultatul cu împărțitorul ca să fii 100% sigur.",
        },
    },
    # p. 27 - Impartirea la 6, 7, 8
    {
        "num": 27,
        "subject": "mate",
        "tag": "Matematică · Împărțire",
        "title": "Împărțirea la 6, 7 și 8",
        "rule": "Acestea sunt împărțirile la care se greșește cel mai des. Întreabă-te de fiecare dată: <strong>„Ce număr înmulțit cu 6/7/8 dă deîmpărțitul?”</strong>",
        "tip": "Ține minte cele 3 perechi-vedetă: <strong>42 : 6 = 7</strong>, <strong>56 : 7 = 8</strong>, <strong>64 : 8 = 8</strong>.",
        "work_kicker": "Tabel rapid pentru 6, 7 și 8",
        "work_class": "Clasa a II-a · Împărțire",
        "body_html": """
        <div class="grid-3">
          <div class="box-card">
            <div class="tag">La 6</div>
            <p class="desc" style="font-variant-numeric:tabular-nums; line-height:1.55;">
              6:6=<strong>1</strong> &nbsp;·&nbsp; 36:6=<strong>6</strong><br>
              12:6=<strong>2</strong> &nbsp;·&nbsp; 42:6=<strong>7</strong><br>
              18:6=<strong>3</strong> &nbsp;·&nbsp; 48:6=<strong>8</strong><br>
              24:6=<strong>4</strong> &nbsp;·&nbsp; 54:6=<strong>9</strong><br>
              30:6=<strong>5</strong> &nbsp;·&nbsp; 60:6=<strong>10</strong>
            </p>
          </div>
          <div class="box-card">
            <div class="tag">La 7</div>
            <p class="desc" style="font-variant-numeric:tabular-nums; line-height:1.55;">
              7:7=<strong>1</strong> &nbsp;·&nbsp; 42:7=<strong>6</strong><br>
              14:7=<strong>2</strong> &nbsp;·&nbsp; 49:7=<strong>7</strong><br>
              21:7=<strong>3</strong> &nbsp;·&nbsp; 56:7=<strong>8</strong><br>
              28:7=<strong>4</strong> &nbsp;·&nbsp; 63:7=<strong>9</strong><br>
              35:7=<strong>5</strong> &nbsp;·&nbsp; 70:7=<strong>10</strong>
            </p>
          </div>
          <div class="box-card">
            <div class="tag">La 8</div>
            <p class="desc" style="font-variant-numeric:tabular-nums; line-height:1.55;">
              8:8=<strong>1</strong> &nbsp;·&nbsp; 48:8=<strong>6</strong><br>
              16:8=<strong>2</strong> &nbsp;·&nbsp; 56:8=<strong>7</strong><br>
              24:8=<strong>3</strong> &nbsp;·&nbsp; 64:8=<strong>8</strong><br>
              32:8=<strong>4</strong> &nbsp;·&nbsp; 72:8=<strong>9</strong><br>
              40:8=<strong>5</strong> &nbsp;·&nbsp; 80:8=<strong>10</strong>
            </p>
          </div>
        </div>
        """,
        "trap": {
            "no": "54 : 6 = 8 · 56 : 8 = 6",
            "yes": "54 : 6 = 9 · 56 : 8 = 7",
            "note": "Nu confunda 54 (care e 6 × 9) cu 56 (care e 7 × 8)!",
        },
    },
    # p. 28 - Impartirea la 9 si 10
    {
        "num": 28,
        "subject": "mate",
        "tag": "Matematică · Împărțire",
        "title": "Împărțirea la 9 și la 10",
        "rule": "<strong>Trucul la : 9:</strong> adună <strong>1</strong> la cifra zecilor! (ex: <strong>63 : 9</strong> → zecile sunt 6 → 6 + 1 = <strong>7</strong>!). La <strong>: 10</strong>, tai un 0 de la final.",
        "tip": "Trucul cu „zecile + 1” merge pentru toată tabla lui 9, de la 18 : 9 = 2 până la 81 : 9 = 9!",
        "work_kicker": "Tabel rapid pentru 9 și 10",
        "work_class": "Clasa a II-a · Împărțire",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">La 9 (zecile + 1!)</div>
            <p class="desc" style="font-variant-numeric:tabular-nums; line-height:1.6;">
              9 : 9 = <strong>1</strong> &nbsp;&nbsp;·&nbsp;&nbsp; 54 : 9 = <strong>6</strong> (5+1)<br>
              18 : 9 = <strong>2</strong> &nbsp;·&nbsp; 63 : 9 = <strong>7</strong> (6+1)<br>
              27 : 9 = <strong>3</strong> &nbsp;·&nbsp; 72 : 9 = <strong>8</strong> (7+1)<br>
              36 : 9 = <strong>4</strong> &nbsp;·&nbsp; 81 : 9 = <strong>9</strong> (8+1)<br>
              45 : 9 = <strong>5</strong> &nbsp;·&nbsp; 90 : 9 = <strong>10</strong>
            </p>
          </div>
          <div class="box-card">
            <div class="tag">La 10 (tai un zero)</div>
            <p class="desc" style="font-variant-numeric:tabular-nums; line-height:1.6;">
              10 : 10 = <strong>1</strong> &nbsp;&nbsp;·&nbsp;&nbsp; 60 : 10 = <strong>6</strong><br>
              20 : 10 = <strong>2</strong> &nbsp;&nbsp;·&nbsp;&nbsp; 70 : 10 = <strong>7</strong><br>
              30 : 10 = <strong>3</strong> &nbsp;&nbsp;·&nbsp;&nbsp; 80 : 10 = <strong>8</strong><br>
              40 : 10 = <strong>4</strong> &nbsp;&nbsp;·&nbsp;&nbsp; 90 : 10 = <strong>9</strong><br>
              50 : 10 = <strong>5</strong> &nbsp;&nbsp;·&nbsp;&nbsp; 100 : 10 = <strong>10</strong>
            </p>
          </div>
        </div>
        """,
        "trap": {
            "no": "72 : 9 = 7 (ai pus chiar cifra zecilor)",
            "yes": "72 : 9 = 8 (7 + 1 = 8)",
            "note": "Nu uita să aduni 1 la cifra zecilor: 7 + 1 = 8, iar 8 × 9 = 72 ✓.",
        },
    },
    # p. 29 - Cazuri speciale la impartire
    {
        "num": 29,
        "subject": "mate",
        "tag": "Matematică · Împărțire",
        "title": "Cazuri speciale la împărțire (0 și 1)",
        "rule": "<strong>a : 1 = a</strong> (rămâne la fel) &nbsp;·&nbsp; <strong>a : a = 1</strong> (dă 1) &nbsp;·&nbsp; <strong>0 : a = 0</strong> (dă 0) &nbsp;·&nbsp; <strong>NU putem împărți la 0!</strong>",
        "tip": "De ce nu merge <strong>8 : 0</strong>? Pentru că nu există niciun număr care înmulțit cu 0 să dea 8!",
        "work_kicker": "Cele 4 cazuri speciale de reținut",
        "work_class": "Clasa a II-a · Împărțire",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">1. Împărțirea la 1</div>
            <div class="big">9 : 1 = 9</div>
            <p class="desc">Dacă împarți 9 mere la 1 singur copil, el primește toate cele 9 mere.</p>
          </div>
          <div class="box-card">
            <div class="tag">2. Număr împărțit la el însuși</div>
            <div class="big">9 : 9 = 1</div>
            <p class="desc">9 mere la 9 copii → fiecare primește exact 1 măr (pentru a ≠ 0).</p>
          </div>
          <div class="box-card">
            <div class="tag">3. Zero împărțit la un număr</div>
            <div class="big">0 : 9 = 0</div>
            <p class="desc">Dacă ai 0 bomboane la 9 copii, fiecare primește 0 bomboane.</p>
          </div>
          <div class="box-card" style="background:var(--err-pale); border-color:#F2C4C4;">
            <div class="tag" style="color:var(--err);">4. Interzis! Împărțirea la 0</div>
            <div class="big" style="color:var(--err);">9 : 0 = nu are sens</div>
            <p class="desc">Nu poți împărți la 0 grupe. Împărțitorul nu este niciodată 0.</p>
          </div>
        </div>
        """,
        "trap": {
            "no": "7 : 7 = 0 · 0 : 7 = 7",
            "yes": "7 : 7 = 1 · 0 : 7 = 0",
            "note": "Nu confunda 7 - 7 = 0 cu 7 : 7 = 1! La împărțire, un număr împărțit la el însuși dă 1.",
        },
    },
    # p. 30 - Proba inmultirii si impartirii + necunoscut
    {
        "num": 30,
        "subject": "mate",
        "tag": "Matematică · Operații",
        "title": "Proba și numărul necunoscut (× și :)",
        "rule": "Înmulțirea și împărțirea sunt <strong>operații inverse</strong>. Proba înmulțirii se face prin împărțire, iar proba împărțirii prin înmulțire.",
        "tip": "La numărul necunoscut (<strong>a</strong>), întreabă-te: <em>„Caut numărul cel mai MARE (deîmpărțitul) sau unul mai MIC?”</em>",
        "work_kicker": "Cele 3 cazuri de aflare a necunoscutei",
        "work_class": "Clasa a II-a · × și :",
        "body_html": """
        <div class="grid-3">
          <div class="box-card">
            <div class="tag">1. Factor necunoscut</div>
            <div class="big" style="font-size:11.5pt;">a × 6 = 42</div>
            <p class="desc">Caut un factor → <strong>împart</strong>.</p>
            <div class="ex">a = 42 : 6<br>a = <strong>7</strong></div>
          </div>
          <div class="box-card">
            <div class="tag">2. Deîmpărțit necunoscut</div>
            <div class="big" style="font-size:11.5pt;">a : 5 = 8</div>
            <p class="desc">Caut cel mai mare → <strong>înmulțesc</strong>.</p>
            <div class="ex">a = 8 × 5<br>a = <strong>40</strong></div>
          </div>
          <div class="box-card">
            <div class="tag">3. Împărțitor necunoscut</div>
            <div class="big" style="font-size:11.5pt;">36 : a = 4</div>
            <p class="desc">Caut împărțitorul → <strong>împart</strong>.</p>
            <div class="ex">a = 36 : 4<br>a = <strong>9</strong></div>
          </div>
        </div>
        <div class="box-card">
          <div class="tag">Proba rapidă</div>
          <p class="desc">Ai aflat <strong>56 : 7 = 8</strong>? Verifică imediat: <strong>8 × 7 = 56</strong> ✓</p>
        </div>
        """,
        "trap": {
            "no": "La 36 : a = 4 → a = 36 × 4",
            "yes": "La 36 : a = 4 → a = 36 : 4 = 9",
            "note": "Înmulțești DOAR când lipsește primul număr (deîmpărțitul: a : 5 = 8).",
        },
    },
    # p. 31 - Ordinea efectuarii operatiilor
    {
        "num": 31,
        "subject": "mate",
        "tag": "Matematică · Operații",
        "title": "Ordinea efectuării operațiilor",
        "rule": "Întâi rezolvi ce e în <strong>paranteze ( )</strong>. Apoi faci <strong>× și :</strong> (în ordinea în care apar). La final faci <strong>+ și -</strong> (de la stânga la dreapta).",
        "tip": "Gândește-te la <strong>× și :</strong> ca la „operații VIP” - intră mereu înaintea lui <strong>+ și -</strong>!",
        "work_kicker": "Cum rezolvi corect un exercițiu mixt",
        "work_class": "Clasa a II-a · Ordinea operațiilor",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Treptele priorității (de sus în jos!)</div>
          {order_of_ops_stairs_svg(with_brackets=False)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Fără paranteze</div><p class="desc">20 + <strong>3 × 4</strong> = 20 + 12 = <strong>32</strong><br>(întâi înmulțirea!)</p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Cu paranteze</div><p class="desc"><strong>(20 + 3)</strong> × 2 = 23 × 2 = <strong>46</strong><br>(întâi paranteza!)</p></div>
        </div>
        """,
        "trap": {
            "no": "20 + 4 × 5 = 24 × 5 = 120",
            "yes": "20 + 4 × 5 = 20 + 20 = 40",
            "note": "Nu calcula automat de la stânga la dreapta când vezi un × sau : mai încolo în exercițiu!",
        },
    },
    # p. 32 - De 3 ori mai mult vs Cu 3 mai mult
    {
        "num": 32,
        "subject": "mate",
        "tag": "Matematică · Probleme",
        "title": "„De 3 ori mai mult” vs „Cu 3 mai mult”",
        "rule": "Cuvântul din față decide operația:<br><strong>CU</strong> → adunare (+) sau scădere (-)<br><strong>DE ... ORI</strong> → înmulțire (×) sau împărțire (:)",
        "tip": "Încercuiește mereu cu creionul cuvântul <strong>cu</strong> sau expresia <strong>de ... ori</strong> înainte să scrii calculul.",
        "work_kicker": "Același start: Ana are 6 creioane",
        "work_class": "Clasa a II-a · Probleme",
        "body_html": """
        <div class="box-card">
          <div style="display:flex; justify-content:space-between; align-items:baseline; margin-bottom:1.5mm;">
            <span style="font-size:8.2pt; font-weight:600;">Radu are <strong>cu 3 mai multe</strong> decât Ana</span>
            <span style="font-family:Fraunces,serif; font-size:11pt; font-weight:600; color:var(--mate-dark);">6 + 3 = 9</span>
          </div>
          <svg viewBox="0 0 360 34" width="100%" height="34" xmlns="http://www.w3.org/2000/svg">
            <rect x="2" y="5" width="110" height="24" rx="5" fill="#D2EEFA" stroke="#2B9FD6" stroke-width="1.4"/>
            <text x="57" y="21" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="600" fill="#2C2847">6 (cât Ana)</text>
            <rect x="116" y="5" width="55" height="24" rx="5" fill="#2B9FD6"/>
            <text x="143.5" y="21" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="700" fill="#FFFFFF">+ 3</text>
            <text x="184" y="21" font-family="Inter, sans-serif" font-size="10.5" fill="#7B7694">Adaugi doar încă 3 creioane.</text>
          </svg>
        </div>
        <div class="box-card">
          <div style="display:flex; justify-content:space-between; align-items:baseline; margin-bottom:1.5mm;">
            <span style="font-size:8.2pt; font-weight:600;">Mara are <strong>de 3 ori mai multe</strong> decât Ana</span>
            <span style="font-family:Fraunces,serif; font-size:11pt; font-weight:600; color:var(--minte-dark);">6 × 3 = 18</span>
          </div>
          <svg viewBox="0 0 360 34" width="100%" height="34" xmlns="http://www.w3.org/2000/svg">
            <rect x="2" y="5" width="110" height="24" rx="5" fill="#E2D6F7" stroke="#7F5AC9" stroke-width="1.4"/>
            <text x="57" y="21" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="600" fill="#2C2847">6</text>
            <rect x="118" y="5" width="110" height="24" rx="5" fill="#E2D6F7" stroke="#7F5AC9" stroke-width="1.4"/>
            <text x="173" y="21" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="600" fill="#2C2847">6</text>
            <rect x="234" y="5" width="110" height="24" rx="5" fill="#7F5AC9"/>
            <text x="289" y="21" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="700" fill="#FFFFFF">6 (a 3-a oară)</text>
          </svg>
        </div>
        """,
        "trap": {
            "no": "„de 2 ori mai puțin” → 10 - 2",
            "yes": "„de 2 ori mai puțin” → 10 : 2 = 5",
            "note": "„Mai puțin” nu înseamnă mereu scădere! Dacă are „de ... ori” în față, împarți.",
        },
    },
    # p. 33 - Probleme cu doua operatii
    {
        "num": 33,
        "subject": "mate",
        "tag": "Matematică · Probleme",
        "title": "Probleme cu două operații (planul în 3 pași)",
        "rule": "Nu sări direct la răspuns! Găsește întâi <strong>ce îți lipsește</strong> (pasul 1), apoi răspunde la <strong>întrebarea finală</strong> (pasul 2).",
        "tip": "Scrie mereu <strong>unitatea de măsură</strong> lângă rezultat (mere, lei, cărți) - așa știi exact ce ai aflat.",
        "work_kicker": "Exemplu rezolvat cu plan de rezolvare",
        "work_class": "Clasa a II-a · Probleme",
        "body_html": """
        <div class="box-card" style="background:var(--mate-pale); border-color:var(--mate-badge);">
          <div class="tag">Enunțul problemei</div>
          <p class="desc" style="color:var(--ink);">Pe un raft sunt <strong>8 cărți</strong>, iar pe al doilea raft sunt <strong>de 3 ori mai multe</strong>. Câte cărți sunt <strong>în total</strong> pe cele două rafturi?</p>
        </div>
        <div class="step-list">
          <div class="step-item"><div class="step-dot">1</div><p><strong>Câte cărți sunt pe al doilea raft?</strong> (întrebarea ascunsă)<br>8 × 3 = <strong>24 de cărți</strong></p></div>
          <div class="step-item"><div class="step-dot">2</div><p><strong>Câte cărți sunt în total pe ambele rafturi?</strong> (întrebarea finală)<br>8 + 24 = <strong>32 de cărți</strong></p></div>
          <div class="step-item"><div class="step-dot">3</div><p><strong>Într-un singur exercițiu:</strong> 8 + 8 × 3 = 8 + 24 = <strong>32</strong>. Răspuns: 32 de cărți.</p></div>
        </div>
        """,
        "trap": {
            "no": "Te oprești la 8 × 3 = 24 și scrii Răspuns: 24",
            "yes": "Recitești întrebarea finală („în total”) → 8 + 24 = 32",
            "note": "Cea mai frecventă greșeală la problemele cu două operații este să te oprești după primul calcul!",
        },
    },
]
