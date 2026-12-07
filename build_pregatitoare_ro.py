"""Clasa Pregatitoare RO - 50 pagini (25 foi fata-verso), aliniat OMEN 3418/2013."""
from book_builder import build_grade
from clock_svg import clock_svg, digital_pill
from kids_art_svg import (hand_svg, dice_svg, icon_svg, croc_compare_svg, train_numbers_svg, ten_frame_svg, compare_lengths_svg, feather_stone_scale_svg, three_glasses_svg, clap_svg, tracing_card_svg, opposite_pair_svg)
from visuals_svg import (staircase_order_svg, week_wheel_svg, book_anatomy_svg, base10_overview_svg, base10_two_digit_svg, abacus_svg, even_odd_pairs_svg, fraction_pie_svg, friendly_2d_svg, solid_3d_svg, ruler_cm_svg, perimeter_unrolled_svg, area_grid_svg, balance_scale_svg, seasons_wheel_svg, banknotes_svg, number_line_hops_svg, sentence_train_svg, word_family_tree_svg, CYAN, ROSE, LAV, HONEY, MINT)
from visuals_svg import (sound_position_train_svg, punctuation_bubbles_svg, pencil_grip_svg)

MATE_PAGES = [
    # p. 4
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Orientare",
        "title": "Poziții spațiale: sus/jos, stânga/dreapta",
        "rule": "<strong>Sus</strong> e spre cer, <strong>jos</strong> e spre podea. <strong>Dreapta</strong> e mâna cu care scriu cei mai mulți copii (sau cu care salută); <strong>stânga</strong> e cealaltă mână.",
        "tip": "Pune un autocolant mic pe mâna dreaptă o săptămână - copilul va reține imediat direcția, fără să le mai încurce.",
        "work_kicker": "Cele 4 direcții de bază", "work_class": "Clasa Pregătitoare",
        "body_html": """
        <div class="box-card" style="text-align:center;">
          <svg viewBox="0 0 320 110" width="100%" height="104" xmlns="http://www.w3.org/2000/svg">
            <rect x="125" y="38" width="70" height="34" rx="8" fill="#EAF7FD" stroke="#2B9FD6" stroke-width="1.8"/>
            <text x="160" y="59" text-anchor="middle" font-family="Inter,sans-serif" font-size="11" font-weight="700" fill="#2C2847">EU</text>
            <!-- SUS -->
            <line x1="160" y1="36" x2="160" y2="14" stroke="#2B9FD6" stroke-width="2"/>
            <polygon points="160,8 155,16 165,16" fill="#2B9FD6"/>
            <text x="160" y="24" dx="26" font-family="Inter,sans-serif" font-size="10" font-weight="700" fill="#1B6F99">SUS</text>
            <!-- JOS -->
            <line x1="160" y1="74" x2="160" y2="96" stroke="#2B9FD6" stroke-width="2"/>
            <polygon points="160,102 155,94 165,94" fill="#2B9FD6"/>
            <text x="160" y="96" dx="26" font-family="Inter,sans-serif" font-size="10" font-weight="700" fill="#1B6F99">JOS</text>
            <!-- STANGA -->
            <line x1="122" y1="55" x2="62" y2="55" stroke="#D94C7A" stroke-width="2"/>
            <polygon points="56,55 64,50 64,60" fill="#D94C7A"/>
            <text x="26" y="59" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" font-weight="700" fill="#A62B54">STÂNGA</text>
            <!-- DREAPTA -->
            <line x1="198" y1="55" x2="258" y2="55" stroke="#7F5AC9" stroke-width="2"/>
            <polygon points="264,55 256,50 256,60" fill="#7F5AC9"/>
            <text x="294" y="59" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" font-weight="700" fill="#5A399E">DREAPTA</text>
          </svg>
        </div>
        """,
        "trap": {"no": "Încurci stânga cu dreapta când te uiți la cineva din față", "yes": "Verifică mereu după mâinile tale!", "note": "Când cineva stă cu fața la tine, mâna lui dreaptă e în partea ta stângă."},
    },
    # p. 5
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Orientare",
        "title": "În / pe, deasupra / dedesubt, în față / în spate",
        "rule": "Aceste cuvinte ne ajută să spunem <strong>exact unde se află</strong> un obiect față de altul.",
        "tip": "Joacă „Ascunde creionul!”: pune creionul <em>pe</em> carte, <em>sub</em> carte, <em>în</em> penar, <em>în fața</em> penarului.",
        "work_kicker": "Cele 3 perechi de poziții", "work_class": "Clasa Pregătitoare",
        "body_html": """
        <div class="grid-3">
          <div class="box-card" style="text-align:center;">
            <div class="tag">ÎN / PE</div>
            <svg viewBox="0 0 90 64" width="76" height="54" style="margin:1mm auto; display:block;">
              <rect x="20" y="24" width="50" height="32" rx="4" fill="#EAF7FD" stroke="#2B9FD6" stroke-width="1.8"/>
              <circle cx="45" cy="40" r="8" fill="#D94C7A"/>
              <circle cx="45" cy="14" r="7" fill="#7F5AC9"/>
            </svg>
            <p class="desc">Roz = <strong>în</strong> cutie<br>Mov = <strong>pe</strong> cutie</p>
          </div>
          <div class="box-card" style="text-align:center;">
            <div class="tag">DEASUPRA / DEDESUBT</div>
            <svg viewBox="0 0 90 64" width="76" height="54" style="margin:1mm auto; display:block;">
              <rect x="14" y="28" width="62" height="8" rx="3" fill="#2B9FD6"/>
              <circle cx="45" cy="14" r="7" fill="#E59535"/>
              <circle cx="45" cy="50" r="7" fill="#3B7A1A"/>
            </svg>
            <p class="desc">Galben = <strong>deasupra</strong><br>Verde = <strong>dedesubt</strong></p>
          </div>
          <div class="box-card" style="text-align:center;">
            <div class="tag">Aproape / Departe</div>
            <svg viewBox="0 0 90 64" width="76" height="54" style="margin:1mm auto; display:block;">
              <rect x="10" y="22" width="18" height="24" rx="3" fill="#2C2847"/>
              <circle cx="38" cy="34" r="6" fill="#2B9FD6"/>
              <circle cx="76" cy="34" r="6" fill="#D94C7A"/>
            </svg>
            <p class="desc">Albastru = <strong>aproape</strong><br>Roz = <strong>departe</strong></p>
          </div>
        </div>
        """,
        "trap": {"no": "Spui „pe cutie” când obiectul e înăuntru", "yes": "„În” = înăuntru · „Pe” = așezat deasupra, atingând suprafața", "note": "Verifică dacă obiectul e în interior (în) sau afară, deasupra (pe)."},
    },
    # p. 6
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Numere",
        "title": "Numerele de la 0 la 5",
        "rule": "<strong>0</strong> înseamnă nimic (cutie goală). Fiecare număr următor are <strong>cu 1 obiect mai mult</strong> decât cel dinainte.",
        "tip": "Numără arătând cu degetul <strong>fiecare obiect o singură dată</strong>. Ultimul număr rostit îți spune câte sunt în total.",
        "work_kicker": "Cifra și cantitatea ei (0-5)", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:22pt; color:var(--mate);">0</span>{hand_svg(0, 36)}</div><p class="desc">zero (nimic)</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:22pt; color:var(--mate);">1</span>{hand_svg(1, 36)}</div><p class="desc">unu</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:22pt; color:var(--mate);">2</span>{hand_svg(2, 36)}</div><p class="desc">doi</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:22pt; color:var(--ro);">3</span>{hand_svg(3, 36)}</div><p class="desc">trei</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:22pt; color:var(--ro);">4</span>{hand_svg(4, 36)}</div><p class="desc">patru</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:22pt; color:var(--minte);">5</span>{hand_svg(5, 36)}</div><p class="desc">cinci</p></div>
        </div>
        """,
        "trap": {"no": "Sari peste un obiect sau numeri același obiect de două ori", "yes": "Atingi cu degetul fiecare obiect pe rând, de la stânga la dreapta", "note": "Când sunt mai multe obiecte amestecate, mută-le cu mâna pe cele deja numărate."},
    },
    # p. 7
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Numere",
        "title": "Numerele de la 6 la 10",
        "rule": "Numerele de la <strong>6 la 9</strong> se scriu cu o singură cifră. <strong>10</strong> este primul număr scris cu <strong>două cifre</strong> (1 zece și 0 unități).",
        "tip": "Gândește numerele 6-10 ca <strong>o mână plină (5)</strong> plus încă 1, 2, 3, 4 sau 5 degete!",
        "work_kicker": "De la 6 la 10 (cu 5 + ceva)", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div class="big" style="font-size:17pt; color:var(--mate);">6</div><div style="display:flex; justify-content:center; gap:1mm;">{hand_svg(5, 28)}{hand_svg(1, 28)}</div><p class="desc">5 + 1 · șase</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div class="big" style="font-size:17pt; color:var(--mate);">7</div><div style="display:flex; justify-content:center; gap:1mm;">{hand_svg(5, 28)}{hand_svg(2, 28)}</div><p class="desc">5 + 2 · șapte</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div class="big" style="font-size:17pt; color:var(--ro);">8</div><div style="display:flex; justify-content:center; gap:1mm;">{hand_svg(5, 28)}{hand_svg(3, 28)}</div><p class="desc">5 + 3 · opt</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div class="big" style="font-size:17pt; color:var(--ro);">9</div><div style="display:flex; justify-content:center; gap:1mm;">{hand_svg(5, 28)}{hand_svg(4, 28)}</div><p class="desc">5 + 4 · nouă</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm; grid-column:span 2; background:var(--mate-pale); border-color:var(--mate-badge);"><div class="big" style="font-size:17pt; color:var(--mate-dark);">10 = o zece</div><div style="display:flex; justify-content:center; gap:3mm;">{hand_svg(5, 30)}{hand_svg(5, 30)}</div><p class="desc">5 + 5 · două mâini pline!</p></div>
        </div>
        """,
        "trap": {"no": "Scrii cifrele 3, 5 sau 6 în oglindă", "yes": "Verifică direcția: 6 are burtica jos, 9 are căpșorul sus", "note": "Nu te grăbi la scris - 6 și 9 sunt cele mai ușor de confundat la 6 ani."},
    },
    # p. 8
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Numere",
        "title": "Numerele de la 11 la 20",
        "rule": "Numerele de la <strong>11 la 19</strong> sunt formate din <strong>1 zece</strong> (cifra 1 în față) și unități (1-9). <strong>20</strong> înseamnă <strong>2 zeci</strong>.",
        "tip": "Când auzi „-sprezece” (<em>doisprezece, treisprezece</em>), știi imediat că prima cifră este <strong>1</strong>!",
        "work_kicker": "1 zece + unități (11-20)", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2.2mm;">
          <div class="tag">Exemplu vizual: 14 = 1 zece + 4 unități</div>
          {base10_two_digit_svg(1, 4)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.8mm 2.2mm;"><div class="tag">De la 11 la 15</div><p class="desc"><strong>11</strong>=10+1 · <strong>12</strong>=10+2 · <strong>13</strong>=10+3<br><strong>14</strong>=10+4 · <strong>15</strong>=10+5</p></div>
          <div class="box-card" style="padding:1.8mm 2.2mm;"><div class="tag">De la 16 la 20</div><p class="desc"><strong>16</strong>=10+6 · <strong>17</strong>=10+7 · <strong>18</strong>=10+8<br><strong>19</strong>=10+9 · <strong>20</strong>=10+10 (2 zeci)</p></div>
        </div>
        """,
        "trap": {"no": "Scrii „14” invers: 41", "yes": "Întâi zecile (1), apoi unitățile (4) → 14", "note": "Cifra 1 din față înseamnă „10”, deci 14 = 10 + 4."},
    },
    # p. 9
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Numere",
        "title": "Numerele de la 21 la 31",
        "rule": "Numerele de la <strong>21 la 29</strong> au <strong>2 zeci</strong> (cifra 2 în față). <strong>30</strong> are 3 zeci, iar <strong>31</strong> este cel mai mare număr de zile dintr-o lună!",
        "tip": "Uită-te pe un calendar de perete: vezi toate numerele de la <strong>1 la 31</strong> așezate exact la rând!",
        "work_kicker": "Toate numerele de la 21 la 31", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2.2mm;">
          <div class="tag">Exemplu vizual: 24 = 2 zeci + 4 unități</div>
          {base10_two_digit_svg(2, 4)}
        </div>
        <div class="box-card" style="text-align:center; padding:1.8mm;">
          <div class="tag">Șirul 21 - 31 (ca pe un calendar)</div>
          <div style="font-family:var(--font-display); font-size:11.5pt; letter-spacing:0.6px; color:var(--ink);">
            <strong>21 · 22 · 23 · 24 · 25 · 26 · 27 · 28 · 29 · <span style="color:var(--mate);">30</span> · <span style="color:var(--ro);">31</span></strong>
          </div>
        </div>
        """,
        "trap": {"no": "După 29 spui „douăzeci și zece”", "yes": "După 29 urmează 30 (treizeci)!", "note": "Când unitățile ajung la 9, trecem la următoarea zece: 19 → 20, 29 → 30."},
    },
    # p. 10
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Numere",
        "title": "Compararea numerelor: <, >, =",
        "rule": "Semnul <strong>&lt;</strong> înseamnă „mai mic”, <strong>&gt;</strong> înseamnă „mai mare”, iar <strong>=</strong> înseamnă „la fel” (egal).",
        "tip": "<strong>Trucul crocodilului:</strong> gura semnului se deschide mereu spre numărul <strong>mai mare</strong> (crocodilul mănâncă grămada mai mare!).",
        "work_kicker": "Cele 3 semne de comparare", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2.2mm;">
          <div class="tag">Crocodilul flămând deschide gura spre numărul MARE!</div>
          {croc_compare_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:17pt; color:var(--mate);">&lt;</div><p class="desc"><strong>4 &lt; 9</strong> (mai mic)</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:17pt; color:var(--ro);">&gt;</div><p class="desc"><strong>15 &gt; 11</strong> (mai mare)</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:17pt; color:var(--minte);">=</div><p class="desc"><strong>7 = 7</strong> (egal)</p></div>
        </div>
        """,
        "trap": {"no": "9 > 12 (pentru că 9 e mai mare decât 2)", "yes": "9 < 12 (un număr de 2 cifre e mereu mai mare decât unul de 1 cifră)", "note": "Compară întâi câte cifre au numerele: 12 are 2 cifre, 9 are doar 1 cifră."},
    },
    # p. 11
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Numere",
        "title": "Vecinii numerelor și ordonarea",
        "rule": "Fiecare număr are doi <strong>vecini</strong>: cel din stânga e <strong>cu 1 mai mic</strong>, cel din dreapta e <strong>cu 1 mai mare</strong>.",
        "tip": "<strong>Crescător</strong> = urci scara (de la mic la mare). <strong>Descrescător</strong> = cobori scara (de la mare la mic).",
        "work_kicker": "Vecini și șiruri ordonate", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Trenulețul vecinilor lui 8 (7 înainte, 9 după)</div>
          {train_numbers_svg([("6", ""), ("7", "cu 1 mai mic"), ("8", "AICI!"), ("9", "cu 1 mai mare"), ("10", "")], highlight=2)}
        </div>
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Scara ordonării: crescător (urci) și descrescător (cobori)</div>
          {staircase_order_svg([3, 7, 12, 18])}
        </div>
        """,
        "trap": {"no": "Vecinul mai mic al lui 10 este 11", "yes": "Vecinul mai mic al lui 10 este 9, iar vecinul mai mare este 11", "note": "Când cauți vecinul din stânga, numeri cu 1 înapoi."},
    },
    # p. 12 (OMEN 3418/2013: Numarare inainte/inapoi 0-31 si numeralul ordinal)
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Ordine",
        "title": "Numărarea înainte/înapoi și ordinea (primul, al doilea...)",
        "rule": "Putem număra <strong>crescător</strong> (înainte: 0, 1, 2... 31) sau <strong>descrescător</strong> (înapoi: 31, 30... 0). Locul într-un șir se arată spunând <strong>„primul”, „al doilea”, „al treilea”... „ultimul”</strong>!",
        "tip": "Exersează numărarea înapoi de la 20 la 0 ca la lansarea unei rachete și întreabă care obiect e al 3-lea sau al 5-lea din rând!",
        "work_kicker": "Înainte, înapoi și locul în șir", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Trenulețul ordinii (numeralul ordinal)</div>
          {train_numbers_svg([("1", "Primul"), ("2", "Al doilea"), ("3", "Al treilea"), ("4", "Al patrulea"), ("5", "Ultimul")], highlight=0)}
        </div>
        <div class="box-card" style="text-align:center; padding:1.6mm;">
          <div style="display:flex; justify-content:space-around; align-items:center;">
            <div>{icon_svg("bear", 26)}<div class="desc"><strong>1.</strong> Primul</div></div>
            <div>{icon_svg("cat", 26)}<div class="desc"><strong>2.</strong> Al doilea</div></div>
            <div>{icon_svg("dog", 26)}<div class="desc"><strong>3.</strong> Al treilea</div></div>
            <div>{icon_svg("fish", 26)}<div class="desc"><strong>4.</strong> Al patrulea</div></div>
            <div>{icon_svg("bee", 26)}<div class="desc"><strong>5.</strong> Ultimul</div></div>
          </div>
        </div>
        """,
        "trap": {"no": "Confunzi numărul total de obiecte cu locul unuia din șir", "yes": "Sunt 6 creioane pe masă, iar creionul verde este al patrulea!", "note": "Numărăm de obicei de la stânga la dreapta, exact cum citim."},
    },
    # p. 12
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Numere",
        "title": "Descompunerea numerelor până la 10",
        "rule": "Orice număr poate fi <strong>spart în două bucăți</strong> în mai multe feluri. Dacă știi perechile lui 5 și ale lui 10, vei calcula foarte ușor!",
        "tip": "Exersează cu 10 boabe sau creioane: împarte-le în două mâini și vezi câte sunt în fiecare mână.",
        "work_kicker": "Prietenii lui 5 și prietenii lui 10", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">8 = 5 + 3 (sau 4 + 4)</div>
            {ten_frame_svg(8, 5, CYAN, ROSE)}
            <p class="desc" style="margin-top:1mm;">5 albastre + 3 roz = <strong>8</strong></p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">10 = 7 + 3 (prietenii lui 10!)</div>
            {ten_frame_svg(10, 7, CYAN, ROSE)}
            <p class="desc" style="margin-top:1mm;">7 albastre + 3 roz = <strong>10</strong></p>
          </div>
        </div>
        <div class="box-card" style="text-align:center; padding:1.6mm;">
          <p class="desc"><strong>Perechi rapide pentru 10:</strong> &nbsp;1+9 · 2+8 · 3+7 · 4+6 · 5+5</p>
        </div>
        """,
        "trap": {"no": "Crezi că 6 se poate scrie doar ca 3 + 3", "yes": "6 = 1 + 5 = 2 + 4 = 3 + 3 = 0 + 6", "note": "Același număr are mai multe perechi care îl formează."},
    },
    # p. 13
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Operații",
        "title": "Ce înseamnă adunarea (+)",
        "rule": "<strong>Adunarea (+)</strong> înseamnă să <strong>pui împreună</strong> două grămezi de obiecte. Rezultatul este mereu mai mare (sau la fel, dacă aduni 0).",
        "tip": "Poți schimba ordinea numerelor la adunare: <strong>2 + 5</strong> dă exact cât <strong>5 + 2</strong> (= 7)!",
        "work_kicker": "Cum funcționează semnul +", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="box-card" style="text-align:center; padding:2mm;">
          <div class="tag">Punem grămezile împreună!</div>
          <div style="display:flex; align-items:center; justify-content:center; gap:3mm;">
            <div style="display:flex; gap:1mm;">{icon_svg("apple", 26)}{icon_svg("apple", 26)}{icon_svg("apple", 26)}</div>
            <span class="big" style="font-size:18pt; color:var(--mate);">+</span>
            <div style="display:flex; gap:1mm;">{icon_svg("apple", 26)}{icon_svg("apple", 26)}</div>
            <span class="big" style="font-size:18pt; color:var(--ink);">=</span>
            <span class="big" style="font-size:20pt; color:var(--ro);">5</span>
          </div>
          <p class="desc" style="margin-top:1mm;">3 mere + 2 mere = <strong>5 mere în total</strong></p>
        </div>
        <div class="box-card" style="text-align:center; padding:1.6mm;">
          <div class="tag">Pe tabla de 10: 4 + 3 = 7</div>
          {ten_frame_svg(7, 4, CYAN, ROSE)}
        </div>
        """,
        "trap": {"no": "La 6 + 2 numeri de la 1 (1, 2, 3, 4, 5, 6, 7, 8)", "yes": "Ții 6 în minte și adaugi doar 2: 7, 8!", "note": "Când pornești de la numărul mai mare, calculezi de două ori mai repede."},
    },
    # p. 14
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Operații",
        "title": "Adunarea până la 10 (trucuri ușoare)",
        "rule": "Trei reguli îți fac adunarea foarte simplă: <strong>+0</strong> nu schimbă numărul, <strong>+1</strong> dă vecinul următor, iar <strong>dublele</strong> se rețin ușor.",
        "tip": "Învață dublele ca pe o poezie: <em>1+1=2, 2+2=4, 3+3=6, 4+4=8, 5+5=10</em>!",
        "work_kicker": "Cele 3 familii ușoare de adunări", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Sărituri înainte pe axă (pornești din numărul MARE!)</div>
          {number_line_hops_svg([5, 6, 7, 8], "+1", CYAN)}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="tag">Duble ușoare</div><p class="desc">2+2=4 · 3+3=6<br>4+4=8 · 5+5=10</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="tag">+ 0 (neschimbat)</div><p class="desc">6 + 0 = 6<br>0 + 9 = 9</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="tag">Schimbi ordinea</div><p class="desc">2 + 7 = 7 + 2 = <strong>9</strong></p></div>
        </div>
        """,
        "trap": {"no": "5 + 0 = 0", "yes": "5 + 0 = 5 (dacă ai 5 mere și nu primești nimic, rămâi tot cu 5!)", "note": "Zero la adunare nu „șterge” numărul - îl lasă neschimbat."},
    },
    # p. 15
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Operații",
        "title": "Ce înseamnă scăderea (-)",
        "rule": "<strong>Scăderea (-)</strong> înseamnă să <strong>iei / tai</strong> din grămada inițială ca să vezi <strong>câte rămân</strong>.",
        "tip": "La scădere, numărul <strong>mai mare stă mereu primul</strong>. Rezultatul e mai mic (sau la fel, dacă scazi 0).",
        "work_kicker": "Cum funcționează semnul -", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="box-card" style="text-align:center; padding:2mm;">
          <div class="tag">Luăm din grămadă și vedem câte rămân!</div>
          <div style="display:flex; align-items:center; justify-content:center; gap:2.5mm;">
            <div style="display:flex; gap:1.5mm;">{icon_svg("balloon", 28)}{icon_svg("balloon", 28)}{icon_svg("balloon", 28)}{icon_svg("balloon_pop", 28)}{icon_svg("balloon_pop", 28)}</div>
            <span class="big" style="font-size:18pt; color:var(--ink);">=</span>
            <span class="big" style="font-size:20pt; color:var(--mate);">3</span>
          </div>
          <p class="desc" style="margin-top:1mm;">Aveam <strong>5 baloane</strong>, 2 s-au spart → rămân <strong>3 baloane</strong> (5 - 2 = 3)</p>
        </div>
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="tag">Rezultatul e mai MIC</div><p class="desc">7 - 3 = <strong>4</strong> (4 &lt; 7)</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="tag">Legătura cu adunarea</div><p class="desc">Dacă 4 + 3 = 7, atunci 7 - 3 = <strong>4</strong></p></div>
        </div>
        """,
        "trap": {"no": "2 - 6 = 4", "yes": "6 - 2 = 4 (nu poți lua 6 mere dacă ai doar 2!)", "note": "Nu schimba ordinea numerelor la scădere."},
    },
    # p. 16
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Operații",
        "title": "Scăderea până la 10 (reguli ușoare)",
        "rule": "<strong>Minus 0</strong> lasă numărul la fel. <strong>Minus 1</strong> dă vecinul din stânga. <strong>Un număr minus el însuși</strong> dă mereu <strong>0</strong>!",
        "tip": "Dacă ai 7 bomboane și le mănânci pe toate 7, rămân <strong>0</strong> bomboane (7 - 7 = 0).",
        "work_kicker": "Cele 3 scurtături la scădere", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Sărituri înapoi pe axă (8 - 3 = 5)</div>
          {number_line_hops_svg([8, 7, 6, 5], "-1", ROSE)}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="tag">Scazi 0</div><p class="desc">7 - 0 = <strong>7</strong><br>(nu iei nimic)</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="tag">Scazi tot</div><p class="desc">6 - 6 = <strong>0</strong><br>(rămâne gol)</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="tag">Scazi 1</div><p class="desc">9 - 1 = <strong>8</strong><br>(vecinul mic)</p></div>
        </div>
        """,
        "trap": {"no": "7 - 7 = 7", "yes": "7 - 7 = 0 (când iei tot, nu mai rămâne nimic)", "note": "Verifică pe degete: ridică 7 degete și lasă jos 7 → rămân 0."},
    },
    # p. 17
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Operații",
        "title": "Adunarea și scăderea 0-31 (fără trecere)",
        "rule": "Când aduni sau scazi numere până la 31 (fără trecere peste 10), lucrezi separat cu <strong>unitățile</strong>, iar <strong>zecile rămân neschimbate</strong> (sau se adună/scad cu zecile).",
        "tip": "Exemplu: <strong>14 + 3</strong> → 4 + 3 = 7, iar 1 zece rămâne → <strong>17</strong>!",
        "work_kicker": "Exemple ușoare în concentrul 0-31", "work_class": "Clasa Pregătitoare",
        "body_html": """
        <div class="grid-2">
          <div class="box-card" style="border-top:2pt solid var(--mate);">
            <div class="tag">Adunări până la 31</div>
            <div class="ex">12 + 5 = <strong>17</strong> (2 + 5 = 7)</div>
            <div class="ex">23 + 4 = <strong>27</strong> (3 + 4 = 7)</div>
            <div class="ex">10 + 20 = <strong>30</strong> (1 Z + 2 Z)</div>
          </div>
          <div class="box-card" style="border-top:2pt solid var(--ro);">
            <div class="tag">Scăderi până la 31</div>
            <div class="ex">18 - 5 = <strong>13</strong> (8 - 5 = 3)</div>
            <div class="ex">29 - 6 = <strong>23</strong> (9 - 6 = 3)</div>
            <div class="ex">30 - 10 = <strong>20</strong> (3 Z - 1 Z)</div>
          </div>
        </div>
        """,
        "trap": {"no": "14 + 3 = 44 (ai adunat 3 la zeci, nu la unități!)", "yes": "14 + 3 = 17 (aduni 3 doar la cifra unităților: 4 + 3 = 7)", "note": "3 înseamnă 3 unități, nu 3 zeci!"},
    },
    # p. 18
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Probleme",
        "title": "Probleme simple (cu o singură operație)",
        "rule": "Ascultă povestea și întreabă-te: <strong>au mai venit / au primit (+)</strong> sau <strong>au plecat / s-au luat (-)</strong>?",
        "tip": "Desenează cerculețe simple pentru obiecte: așa vezi imediat răspunsul corect.",
        "work_kicker": "Două povești rezolvate", "work_class": "Clasa Pregătitoare",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">Poveste de ADUNARE (+)</div>
            <p class="desc">Pe o creangă stau <strong>4 păsări</strong>. Mai vin <strong>3 păsări</strong>. Câte păsări sunt acum?</p>
            <div class="ex">4 + 3 = <strong>7 păsări</strong></div>
          </div>
          <div class="box-card">
            <div class="tag">Poveste de SCĂDERE (-)</div>
            <p class="desc">Într-un coș sunt <strong>9 nuci</strong>. Veverița ia <strong>4 nuci</strong>. Câte nuci au rămas?</p>
            <div class="ex">9 - 4 = <strong>5 nuci</strong></div>
          </div>
        </div>
        """,
        "trap": {"no": "Ghicești semnul fără să asculți întrebarea", "yes": "„în total / mai vin” → + · „au rămas / au plecat” → -", "note": "Repetă întrebarea de la final cu cuvintele tale înainte să scrii calculul."},
    },
    # p. 19
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Geometrie",
        "title": "Forme geometrice plane (2D)",
        "rule": "Formele plane sunt <strong>desenate pe foaie</strong>: <strong>pătrat</strong> (4 laturi egale), <strong>dreptunghi</strong> (4 laturi, 2 lungi și 2 scurte), <strong>triunghi</strong> (3 laturi), <strong>cerc</strong> (rotund).",
        "tip": "Caută forme prin casă: fereastra (dreptunghi), ceasul de perete (cerc), fața unui zar (pătrat), o felie de pizza (triunghi).",
        "work_kicker": "Cele 4 forme de bază", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="grid-4">
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Pătrat</div>{friendly_2d_svg("patrat", 54)}<p class="desc">4 laturi egale</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Dreptunghi</div>{friendly_2d_svg("dreptunghi", 54)}<p class="desc">2 lungi, 2 scurte</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Triunghi</div>{friendly_2d_svg("triunghi", 54)}<p class="desc">3 laturi, 3 colțuri</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Cerc</div>{friendly_2d_svg("cerc", 54)}<p class="desc">rotund, 0 colțuri</p></div>
        </div>
        """,
        "trap": {"no": "Confunzi pătratul cu dreptunghiul", "yes": "La pătrat toate cele 4 laturi sunt EXACT la fel de lungi", "note": "Dreptunghiul e ca o ușă (alungit), pătratul are toate laturile egale."},
    },
    # p. 20
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Geometrie",
        "title": "Corpuri geometrice (3D)",
        "rule": "Corpurile geometrice sunt obiecte pe care le poți <strong>ține în mână</strong>: <strong>cub</strong>, <strong>cuboid</strong>, <strong>sferă</strong>, <strong>cilindru</strong>.",
        "tip": "Unele corpuri se <strong>rostogolesc</strong> (sfera, cilindrul), iar altele <strong>stau nemișcate</strong> (cubul, cuboidul).",
        "work_kicker": "Cele 4 corpuri din jurul nostru", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="grid-4">
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Cub</div>{solid_3d_svg("cub", 64)}<p class="desc">Zarul (fețe pătrate)</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Paralelipiped</div>{solid_3d_svg("cuboid", 64)}<p class="desc">Cutia (fețe dreptunghi)</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Sferă</div>{solid_3d_svg("sfera", 64)}<p class="desc">Mingea (se rostogolește)</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Cilindru</div>{solid_3d_svg("cilindru", 64)}<p class="desc">Paharul (2 cercuri)</p></div>
        </div>
        """,
        "trap": {"no": "Spui că mingea e un cerc", "yes": "Mingea e o SFERĂ (o ții în mână), cercul e doar desenat pe foaie", "note": "Reține: desen pe foaie = formă 2D; obiect în mână = corp 3D."},
    },
    # p. 21
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Măsurări",
        "title": "Comparări: lung/scurt, greu/ușor, plin/gol",
        "rule": "Putem compara obiectele măsurând prin joc cu <strong>palma, pasul, creionul sau cana</strong>, ca să vedem ce e mai lung, ce e mai greu sau unde încape mai mult.",
        "tip": "Ca să compari corect două creioane, așază-le <strong>cu capetele la același nivel</strong>!",
        "work_kicker": "Ce putem compara în jurul nostru", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">Lung / Scurt</div>
            {compare_lengths_svg()}
            <p class="desc">Aliniezi ambele capete la fel!</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">Greu / Ușor</div>
            {feather_stone_scale_svg()}
            <p class="desc">Ce e GREU lasă talerul în jos!</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">Plin / Jumătate / Gol</div>
            {three_glasses_svg()}
            <p class="desc">Cât lichid încape în vas.</p>
          </div>
        </div>
        """,
        "trap": {"no": "Un obiect mare e mereu mai greu", "yes": "Un balon mare e mai ușor decât o piatră mică!", "note": "Greutatea se simte în mână sau la balanță, nu se ghicește după cât de mare pare obiectul."},
    },
    # p. 22
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Timpul",
        "title": "Momentele zilei și ceasul (ora fixă)",
        "rule": "O zi are 4 momente: <strong>dimineața, prânzul, seara și noaptea</strong>. Pe ceas, când acul lung stă pe <strong>12</strong>, acul scurt îți arată <strong>ora fixă</strong>!",
        "tip": "Acul <strong>scurt</strong> arată ora. Când acul lung e sus pe 12 și acul scurt pe 8, e <strong>ora 8 fix</strong>.",
        "work_kicker": "Cum citești ora fixă (cadran cu cifre + ceas digital)", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:2mm;">
            <div class="tag">Dimineața</div>
            {clock_svg(8, 0, size=82, highlight_nums=(8,), border_color="#2B9FD6")}
            <div style="margin-top:1.2mm;">{digital_pill("08:00", "#2B9FD6")}</div>
            <p class="desc" style="margin-top:0.8mm;"><strong>Ora 8 fix</strong> · La școală</p>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm;">
            <div class="tag">Prânzul</div>
            {clock_svg(12, 0, size=82, highlight_nums=(12,), border_color="#E59535")}
            <div style="margin-top:1.2mm;">{digital_pill("12:00", "#E59535")}</div>
            <p class="desc" style="margin-top:0.8mm;"><strong>Ora 12 fix</strong> · Masa</p>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm;">
            <div class="tag">Seara</div>
            {clock_svg(9, 0, size=82, highlight_nums=(9,), border_color="#7F5AC9")}
            <div style="margin-top:1.2mm;">{digital_pill("09:00", "#7F5AC9")}</div>
            <p class="desc" style="margin-top:0.8mm;"><strong>Ora 9 fix</strong> · Somnul</p>
          </div>
        </div>
        """,
        "trap": {"no": "Citești ora după acul lung (12)", "yes": "La ora fixă, acul lung e pe 12, iar ORA o arată acul SCURT!", "note": "Ține minte: acul scurt e „șeful orei”."},
    },
    # p. 23
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Timpul",
        "title": "Zilele săptămânii",
        "rule": "O săptămână are <strong>7 zile</strong>: <strong>5 zile de școală</strong> (luni - vineri) și <strong>2 zile de weekend</strong> (sâmbătă, duminică).",
        "tip": "Exersează cu <strong>ieri / azi / mâine</strong>: dacă azi e miercuri, ieri a fost marți, iar mâine va fi joi!",
        "work_kicker": "Cele 7 zile în ordine", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="box-card" style="padding:2mm;">
          <div class="tag">Cele 7 zile ale săptămânii (mereu în aceeași ordine!)</div>
          {week_wheel_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="tag">IERI</div><p class="desc">Ziua care a trecut</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm; background:var(--mate-pale);"><div class="tag">AZI</div><p class="desc"><strong>Ziua de acum</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="tag">MÂINE</div><p class="desc">Ziua care urmează</p></div>
        </div>
        """,
        "trap": {"no": "După duminică nu mai știi ce urmează", "yes": "După duminică vine din nou LUNI (ca o roată!)", "note": "Zilele săptămânii se repetă mereu în aceeași ordine."},
    },
    # p. 24
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Timpul",
        "title": "Cele 4 anotimpuri",
        "rule": "Un an are <strong>4 anotimpuri</strong> care se succed mereu la fel: <strong>primăvara → vara → toamna → iarna</strong>.",
        "tip": "Fiecare anotimp are câte <strong>3 luni</strong> (4 × 3 = 12 luni într-un an).",
        "work_kicker": "Cum recunoști fiecare anotimp", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="box-card" style="padding:2mm;">
          {seasons_wheel_svg()}
        </div>
        """,
        "trap": {"no": "După vară vine iarna", "yes": "Între vară și iarnă este TOAMNA (iar între iarnă și vară este PRIMĂVARA)", "note": "Spune-le mereu în cerc: primăvară → vară → toamnă → iarnă."},
    },
    # p. 25
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Banii",
        "title": "Banii: leul și banul",
        "rule": "În România cumpărăm cu <strong>lei</strong> (bancnote de hârtie) și <strong>bani</strong> (monede metalice).",
        "tip": "Joacă „De-a magazinul” acasă cu bancnote de <strong>1 leu, 5 lei și 10 lei</strong>!",
        "work_kicker": "Primele bancnote și monede", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="box-card" style="padding:2mm 2.2mm;">
          <div class="tag">Bancnote și monede din România</div>
          {banknotes_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card"><div class="tag">Bancnote uzuale</div><p class="desc">1 leu · 5 lei · 10 lei · 20 lei · 50 lei · 100 lei</p></div>
          <div class="box-card"><div class="tag">Monede (bani)</div><p class="desc">1 ban · 5 bani · 10 bani · 50 bani (50 + 50 = 1 leu)</p></div>
        </div>
        """,
        "trap": {"no": "2 bancnote de 1 leu fac mai mult decât 1 bancnotă de 5 lei", "yes": "Te uiți la NUMĂRUL scris pe bancnotă, nu la câte hârtii ai în mână!", "note": "O singură bancnotă de 5 lei valorează cât 5 bancnote de 1 leu."},
    },
    # p. 26
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Logică",
        "title": "Sortarea și gruparea obiectelor",
        "rule": "Putem grupa obiectele după un <strong>criteriu</strong> (o regulă): după <strong>culoare</strong>, după <strong>formă</strong> sau după <strong>mărime</strong>.",
        "tip": "Aceleași piese de Lego pot fi sortate azi după culoare, iar mâine după mărime!",
        "work_kicker": "Cele 3 reguli de sortare", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">1. După fel (fructe)</div>
            <div style="display:flex; justify-content:center; gap:1.5mm; margin:2mm 0;">{icon_svg("apple", 26)}{icon_svg("pear", 26)}{icon_svg("banana", 26)}</div>
            <p class="desc">Toate sunt fructe!</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">2. După fel (vehicule)</div>
            <div style="display:flex; justify-content:center; gap:1.5mm; margin:2mm 0;">{icon_svg("car", 26)}{icon_svg("bus", 26)}{icon_svg("plane", 26)}</div>
            <p class="desc">Toate merg sau zboară!</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">3. După fel (animale)</div>
            <div style="display:flex; justify-content:center; gap:1.5mm; margin:2mm 0;">{icon_svg("cat", 26)}{icon_svg("dog", 26)}{icon_svg("bear", 26)}</div>
            <p class="desc">Toate sunt animale!</p>
          </div>
        </div>
        """,
        "trap": {"no": "Schimbi regula la jumătatea sortării", "yes": "Păstrezi o singură regulă până termini de sortat toate obiectele", "note": "Spune regula cu voce tare înainte să începi: „Acum punem împreună doar ce e rotund!”."},
    },
    # p. 27
    {
        "subject": "mate", "layout": "kids", "tag": "Matematică · Date",
        "title": "Tabele simple cu simboluri",
        "rule": "Un <strong>tabel cu simboluri</strong> (liniuțe, buline sau steluțe) ne arată repede <strong>câte obiecte</strong> am numărat din fiecare fel.",
        "tip": "Fiecare bulină din tabel înseamnă <strong>1 obiect</strong>. Numără bulinele pe fiecare rând ca să afli totalul!",
        "work_kicker": "Exemplu: Jucăriile din cutie", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="box-card" style="padding:2mm;">
          <div class="tag">Câte jucării am găsit? (1 desen = 1 jucărie)</div>
          <table class="mini-table" style="width:100%;">
            <tr><th>Jucărie</th><th>Desene numărate</th><th>Total</th></tr>
            <tr><td><strong>Mașinuțe</strong></td><td><div style="display:flex; gap:1mm;">{icon_svg("car", 20)}{icon_svg("car", 20)}{icon_svg("car", 20)}{icon_svg("car", 20)}</div></td><td><strong>4</strong></td></tr>
            <tr><td><strong>Flori</strong></td><td><div style="display:flex; gap:1mm;">{icon_svg("flower", 20)}{icon_svg("flower", 20)}{icon_svg("flower", 20)}</div></td><td><strong>3</strong></td></tr>
            <tr><td><strong>Stele</strong></td><td><div style="display:flex; gap:1mm;">{icon_svg("star", 20)}{icon_svg("star", 20)}{icon_svg("star", 20)}{icon_svg("star", 20)}{icon_svg("star", 20)}</div></td><td><strong>5</strong></td></tr>
          </table>
        </div>
        """,
        "trap": {"no": "Compari lungimea rândului dacă bulinele sunt înghesuite", "yes": "Numără mereu simbolurile de pe fiecare rând!", "note": "Întrebare rapidă: care jucării sunt cele mai multe? Stelele (5)!"},
    },
]

RO_PAGES = [
    # p. 28
    {
        "subject": "romana", "layout": "kids", "tag": "Limba română · Cartea",
        "title": "Cum este făcută o carte",
        "rule": "Orice carte are o <strong>copertă</strong> (care o protejează), un <strong>titlu</strong> (numele cărții), un <strong>autor</strong> (cine a scris-o) și <strong>pagini numerotate</strong>.",
        "tip": "Înainte să citiți o poveste, uitați-vă pe copertă și ghiciți împreună despre ce ar putea fi vorba!",
        "work_kicker": "Cele 4 părți ale unei cărți", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="box-card" style="padding:2mm;">
          <div class="tag">Părțile unei cărți (din afară și dinăuntru)</div>
          {book_anatomy_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Cum citim</div><p class="desc">De la <strong>stânga la dreapta</strong> și de <strong>sus în jos</strong>.</p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Cum o păstrăm</div><p class="desc">Răsfoim cu mâini curate și folosim <strong>semn de carte</strong>.</p></div>
        </div>
        """,
        "trap": {"no": "Îndoi colțurile paginilor ca să ții minte unde ai rămas", "yes": "Folosești un semn de carte și răsfoiești cu mâinile curate", "note": "Cartea e un prieten - o păstrăm curată și întreagă."},
    },
    # p. 29
    {
        "subject": "romana", "layout": "kids", "tag": "Limba română · Litere",
        "title": "Alfabetul cu litere mari de tipar",
        "rule": "La clasa pregătitoare recunoaștem <strong>literele mari de tipar</strong> (A, B, C...). Fiecare literă este „poza” unui <strong>sunet</strong> pe care îl auzim.",
        "tip": "Arată 3 litere pe zi pe etichete, indicatoare sau cărți și întreabă: <em>„Ce cuvânt începe cu litera asta?”</em>",
        "work_kicker": "Toate cele 31 de litere mari de tipar", "work_class": "Clasa Pregătitoare",
        "body_html": """
        <div class="box-card" style="text-align:center; padding:4.5mm;">
          <div style="font-family:Fraunces,serif; font-size:15pt; font-weight:600; line-height:1.85; letter-spacing:0.08em; color:var(--ink);">
            A <span class="v">Ă Â</span> B C D E F G H I <span class="v">Î</span><br>
            J K L M N O P Q R S <span class="v">Ș</span><br>
            T <span class="v">Ț</span> U V W X Y Z
          </div>
        </div>
        """,
        "trap": {"no": "Spui numele literei („em”, „er”) în loc de sunet („mmm”, „rrr”)", "yes": "Rostește SUNETUL scurt (m, r, s) ca să poți lega ușor cuvintele!", "note": "Când legi sunetele „m-a-m-a”, iese imediat „mama”, dar din „em-a-em-a” nu iese!"},
    },
    # p. 31 (OMEN 3418/2013: Literele mari si mici de tipar)
    {
        "subject": "romana", "layout": "kids", "tag": "Limba română · Alfabet",
        "title": "Literele mari și mici de tipar (perechi)",
        "rule": "În cărți și pe etichete întâlnim atât <strong>litere MARI</strong> (A, B, C), cât și <strong>litere mici</strong> de tipar (a, b, c). Ele reprezintă exact același sunet!",
        "tip": "Unele perechi arată aproape la fel (<strong>O o, S s, C c, P p, V v</strong>); altele își schimbă forma (<strong>A a, E e, G g, R r, B b, D d</strong>)!",
        "work_kicker": "Perechile de tipar care merită reținute", "work_class": "Clasa Pregătitoare",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">Arată aproape la fel</div>
            <div class="ex" style="font-size:10.5pt; line-height:1.7;">C c · K k · O o · P p · S s · Ș ș<br>U u · V v · W w · X x · Z z</div>
          </div>
          <div class="box-card" style="background:var(--ro-pale); border-color:var(--ro-badge);">
            <div class="tag">Își schimbă forma (atenție!)</div>
            <div class="ex" style="font-size:10.5pt; line-height:1.7;">A a · B b · D d · E e · F f · G g<br>H h · I i · L l · M m · N n · R r · T t</div>
          </div>
        </div>
        """,
        "trap": {"no": "Încurci litera mică „b” cu „d”", "yes": "„b” are burtica spre dreapta (→), „d” are burtica spre stânga (←)!", "note": "Când citești etichete în magazin sau titluri de cărți, caută perechea mare-mică!"},
    },
    # p. 30
    {
        "subject": "romana", "layout": "kids", "tag": "Limba română · Sunete",
        "title": "Vocalele: sunetele pe care le poți cânta",
        "rule": "Vocalele sunt <strong>A, Ă, Â, E, I, Î, O, U</strong>. Le recunoști ușor pentru că le poți <strong>cânta prelung</strong> fără să oprești aerul!",
        "tip": "Fiecare silabă dintr-un cuvânt are nevoie de o vocală - fără vocale nu putem rosti cuvintele.",
        "work_kicker": "Cele 8 litere pentru vocale (cu exemple)", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:18pt; color:var(--ro);">A</span>{icon_svg("bee", 26)}</div><p class="desc">Albină</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:18pt; color:var(--ro);">Ă</span>{icon_svg("apple", 26)}</div><p class="desc">Măr</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:18pt; color:var(--ro);">E</span>{icon_svg("elephant", 26)}</div><p class="desc">Elefant</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:18pt; color:var(--mate);">I</span>{icon_svg("heart", 26)}</div><p class="desc">Inimă</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:18pt; color:var(--mate);">O</span>{icon_svg("glasses", 26)}</div><p class="desc">Ochelari</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:18pt; color:var(--minte);">U</span>{icon_svg("bear", 26)}</div><p class="desc">Urs · și <strong>Î / Â</strong></p></div>
        </div>
        """,
        "trap": {"no": "Uiți căciulița la Ă sau acoperișul la Î / Â", "yes": "A, Ă și Â sunt sunete diferite: „măr” nu e „mar”!", "note": "Semnul de deasupra schimbă complet sunetul și sensul cuvântului."},
    },
    # p. 31
    {
        "subject": "romana", "layout": "kids", "tag": "Limba română · Sunete",
        "title": "Primele consoane ușoare (M, N, R, L, S, T, P, C)",
        "rule": "Consoanele se leagă de o vocală ca să formeze <strong>silabe</strong> și <strong>primele cuvinte</strong> (MA-MA, TA-TA, RA-MA, CA-SA).",
        "tip": "Când legi o consoană de o vocală, prelungește primul sunet până ajungi la al doilea: <em>mmmm-a → MA</em>!",
        "work_kicker": "Primele silabe ușor de citit", "work_class": "Clasa Pregătitoare",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">Legăm cu A și E</div>
            <p class="desc" style="font-size:9.5pt; font-weight:600; line-height:1.7; color:var(--ink);">
              MA · NA · RA · LA · SA · TA · PA · CA<br>
              ME · NE · RE · LE · SE · TE · PE
            </p>
          </div>
          <div class="box-card">
            <div class="tag">Primele cuvinte citite singur</div>
            <p class="desc" style="font-size:9.5pt; font-weight:600; line-height:1.7; color:var(--ro-dark);">
              MA-MA · TA-TA · NA-NA<br>
              RA-MA · SA-LA · CA-SA · MA-SA
            </p>
          </div>
        </div>
        """,
        "trap": {"no": "Sari direct la cuvinte lungi de 4 silabe", "yes": "Începe cu cuvinte scurte de 2 silabe (MA-SA, CA-SA, RA-MA)", "note": "Când copilul reușește să citească 3 cuvinte scurte, prinde imediat curaj!"},
    },
    # p. 32
    {
        "subject": "romana", "layout": "kids", "tag": "Limba română · Sunete",
        "title": "Sunetul la început, mijloc și sfârșit",
        "rule": "Putem auzi un sunet în <strong>3 locuri</strong> dintr-un cuvânt: la <strong>început</strong> (primul), în <strong>mijloc</strong> sau la <strong>sfârșit</strong> (ultimul).",
        "tip": "Desenează 3 căsuțe pentru fiecare cuvânt și pune o bulină în căsuța unde se aude sunetul căutat!",
        "work_kicker": "Unde se ascunde sunetul „M”?", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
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
            <p class="desc"><strong>ca<span style="color:var(--ro);">m</span>eră</strong></p>
            {sound_position_train_svg(("că", "m", "ilă"), 1)}
          </div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">
            <div class="tag">La sfârșit</div>
            {icon_svg("tree", 28)}
            <p class="desc"><strong>po<span style="color:var(--ro);">m</span></strong></p>
            {sound_position_train_svg(("p", "o", "m"), 2)}
          </div>
        </div>
        """,
        "trap": {"no": "Îi spui copilului cuvintele prea repede", "yes": "Rostește cuvântul rar și clar, prelungind puțin sunetul căutat", "note": "Acest joc e baza pentru dictările fără litere mâncate din clasa I."},
    },
    # p. 33
    {
        "subject": "romana", "layout": "kids", "tag": "Limba română · Silabe",
        "title": "Despărțirea în silabe (bătaia din palme)",
        "rule": "Cuvintele se rup în bucăți numite <strong>silabe</strong>. Câte bătăi din palme faci când spui cuvântul rar, atâtea silabe are!",
        "tip": "Poți pune și palma sub bărbie: de câte ori coboară bărbia, atâtea silabe ai!",
        "work_kicker": "Cuvinte de 1, 2, 3 și 4 silabe", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm; display:flex; align-items:center; justify-content:space-between;">
            <div style="display:flex; align-items:center; gap:2mm;">{icon_svg("bear", 26)}<div><div class="tag">1 silabă</div><p class="desc"><strong>urs · nor · rac</strong></p></div></div>
            <div>{clap_svg(20)}</div>
          </div>
          <div class="box-card" style="padding:1.6mm 2mm; display:flex; align-items:center; justify-content:space-between;">
            <div style="display:flex; align-items:center; gap:2mm;">{icon_svg("house", 26)}<div><div class="tag">2 silabe</div><p class="desc"><strong>ca-să · ma-să</strong></p></div></div>
            <div style="display:flex;">{clap_svg(18)}{clap_svg(18)}</div>
          </div>
          <div class="box-card" style="padding:1.6mm 2mm; display:flex; align-items:center; justify-content:space-between;">
            <div style="display:flex; align-items:center; gap:2mm;">{icon_svg("bee", 26)}<div><div class="tag">3 silabe</div><p class="desc"><strong>al-bi-nă · ma-și-nă</strong></p></div></div>
            <div style="display:flex;">{clap_svg(16)}{clap_svg(16)}{clap_svg(16)}</div>
          </div>
          <div class="box-card" style="padding:1.6mm 2mm; display:flex; align-items:center; justify-content:space-between;">
            <div style="display:flex; align-items:center; gap:2mm;">{icon_svg("butterfly", 26)}<div><div class="tag">4 silabe</div><p class="desc"><strong>ve-ve-ri-ță</strong></p></div></div>
            <div style="display:flex;">{clap_svg(15)}{clap_svg(15)}{clap_svg(15)}{clap_svg(15)}</div>
          </div>
        </div>
        """,
        "trap": {"no": "Desparți „urs” în u-rs", "yes": "„urs” are o singură vocală (u), deci o singură silabă!", "note": "Nu există silabă fără vocală."},
    },
    # p. 34
    {
        "subject": "romana", "layout": "kids", "tag": "Limba română · Comunicare",
        "title": "Cuvântul și propoziția",
        "rule": "<strong>Cuvântul</strong> numește un lucru, o ființă sau o acțiune (<em>pisică</em>). <strong>Propoziția</strong> leagă mai multe cuvinte ca să spună o idee completă (<em>Pisica doarme.</em>).",
        "tip": "Numără cuvintele dintr-o propoziție ridicând câte un deget la fiecare cuvânt rostit!",
        "work_kicker": "Cum deosebești cuvântul de propoziție", "work_class": "Clasa Pregătitoare",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">1 cuvânt (nu e poveste)</div>
            <div class="ex">minge · copil · aleargă</div>
          </div>
          <div class="box-card" style="background:var(--ro-pale); border-color:var(--ro-badge);">
            <div class="tag">O propoziție (spune o idee)</div>
            <div class="ex"><strong>Copilul</strong> &nbsp;|&nbsp; <strong>aleargă</strong> &nbsp;|&nbsp; <strong>afară.</strong></div>
            <p class="desc" style="margin-top:1mm;">Are <strong>3 cuvinte</strong>!</p>
          </div>
        </div>
        """,
        "trap": {"no": "Lipești cuvintele mici („în”, „la”, „cu”) de cuvântul următor", "yes": "„Ana merge în parc” are 4 cuvinte (și „în” este un cuvânt!)", "note": "Cuvintele mici (la, în, cu, pe, și) se numără și ele separat."},
    },
    # p. 35
    {
        "subject": "romana", "layout": "kids", "tag": "Limba română · Scriere",
        "title": "Semne grafice pregătitoare",
        "rule": "Înainte să scriem litere de mână, antrenăm degetele cu <strong>linii, bastonașe, bucle, zale și ovale</strong>, păstrând spațiul dintre ele.",
        "tip": "Mai bine <strong>1 rând curat și liniștit</strong> decât o pagină întreagă făcută în grabă!",
        "work_kicker": "Cele 4 mișcări de bază pentru scris", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">Linii oblice (ploaia)</div>
            {tracing_card_svg("rain")}
            <p class="desc">De sus în jos, ușor înclinat</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">Linii frânte (munții)</div>
            {tracing_card_svg("mountains")}
            <p class="desc">Sus - jos, colțuri ascuțite</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">Linii curbe (valurile)</div>
            {tracing_card_svg("waves")}
            <p class="desc">Rotunjit, fără să ridici creionul</p>
          </div>
        </div>
        """,
        "trap": {"no": "Apeși foarte tare cu creionul până se rupe vârful", "yes": "Ții creionul relaxat între 3 degete și lași mâna să alunece ușor", "note": "Dacă mâna obosește, scuturați degetele 10 secunde ca la pian!"},
    },
    # p. 36
    {
        "subject": "romana", "layout": "kids", "tag": "Limba română · Scriere",
        "title": "Cum îmi scriu prenumele",
        "rule": "Numele oamenilor (și al tău!) începe ÎNTOTDEAUNA cu <strong>literă mare</strong>. Exersează să îți scrii prenumele curat, fără să sari litere.",
        "tip": "Spune pe silabe prenumele tău în timp ce scrii fiecare literă (ex: <em>MA-RA</em>, <em>AN-DREI</em>).",
        "work_kicker": "Model de scriere pe etichetă", "work_class": "Clasa Pregătitoare",
        "body_html": """
        <div class="box-card" style="text-align:center; padding:4mm;">
          <div class="tag">Exemplu cu litere mari de tipar</div>
          <div style="font-family:Fraunces,serif; font-size:18pt; font-weight:600; letter-spacing:0.12em; color:var(--ro); margin:2mm 0;">M A R A &nbsp;&nbsp;·&nbsp;&nbsp; V L A D</div>
          <p class="desc">Fiecare literă are locul ei și aceeași înălțime.</p>
        </div>
        """,
        "trap": {"no": "Înghesui ultimele litere la marginea spațiului", "yes": "Începi din partea stângă și lași loc egal între litere", "note": "Când îți semnezi desenele, ești mândru de munca ta!"},
    },
    # p. 37
    {
        "subject": "romana", "layout": "kids", "tag": "Limba română · Ascultare",
        "title": "Cum ascult și repovestesc o poveste",
        "rule": "Când asculți o poveste, fii atent la <strong>3 lucruri</strong>: <strong>Cine</strong> apare (personajele), <strong>Unde</strong> se întâmplă și <strong>Ce s-a întâmplat</strong> la început și la final.",
        "tip": "După fiecare poveste citită seara, întreabă-l pe copil doar: <em>„Care personaj ți-a plăcut cel mai mult și de ce?”</em>",
        "work_kicker": "Cele 3 întrebări ale micului povestitor", "work_class": "Clasa Pregătitoare",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">1. Cine?</div><p class="desc">Oamenii sau animalele din poveste (personajele).</p></div>
          <div class="box-card"><div class="tag">2. Unde?</div><p class="desc">Locul întâmplării (în pădure, acasă, la mare).</p></div>
          <div class="box-card"><div class="tag">3. Ce s-a întâmplat?</div><p class="desc">Începutul, întâmplarea și finalul fericit.</p></div>
        </div>
        """,
        "trap": {"no": "Te uiți doar la poze fără să asculți cuvintele", "yes": "Asculți povestea și legi cuvintele de ilustrații", "note": "Ascultarea activă la 6 ani pune bazele înțelegerii textului din clasele I-IV."},
    },
    # p. 38
    {
        "subject": "romana", "layout": "kids", "tag": "Limba română · Comunicare",
        "title": "Formule de politețe (cuvinte magice)",
        "rule": "Cuvintele de politețe ne ajută să fim ascultați și să ne facem prieteni: <strong>Bună ziua</strong>, <strong>Te rog</strong>, <strong>Mulțumesc</strong>, <strong>Îmi pare rău</strong>.",
        "tip": "Când saluți un adult (învățătoarea, vecinii), spune <strong>„Bună dimineața / Bună ziua”</strong> și privește-l în ochi.",
        "work_kicker": "Când folosim cuvintele magice", "work_class": "Clasa Pregătitoare",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Când ne întâlnim</div><div class="ex">Bună dimineața! · Bună ziua! · Salut!</div></div>
          <div class="box-card"><div class="tag">Când cerem ceva</div><div class="ex">Te rog frumos, îmi dai creionul?</div></div>
          <div class="box-card"><div class="tag">Când primim ceva</div><div class="ex">Mulțumesc! · Cu plăcere!</div></div>
          <div class="box-card"><div class="tag">Când am greșit</div><div class="ex">Îmi pare rău! · Scuză-mă!</div></div>
        </div>
        """,
        "trap": {"no": "Spui „Dă-mi!” fără „Te rog”", "yes": "„Te rog frumos, îmi dai...?”", "note": "Tonul calm și un „te rog” deschid orice ușă."},
    },
    # p. 39
    {
        "subject": "romana", "layout": "kids", "tag": "Limba română · Comunicare",
        "title": "Regulile unui dialog frumos",
        "rule": "Într-un dialog, <strong>unul vorbește și celălalt ascultă</strong>. Nu vorbim toți deodată și nu întrerupem când altcineva vorbește.",
        "tip": "La școală, când vrei să răspunzi, <strong>ridici mâna</strong> și aștepți să fii numit.",
        "work_kicker": "Cele 3 reguli de aur ale conversației", "work_class": "Clasa Pregătitoare",
        "body_html": """
        <div class="step-list">
          <div class="step-item"><div class="step-dot">1</div><p><strong>Privesc spre cel care vorbește</strong> și îl ascult până termină propoziția.</p></div>
          <div class="step-item"><div class="step-dot">2</div><p><strong>Aștept să îmi vină rândul</strong> (la clasă ridic mâna liniștit).</p></div>
          <div class="step-item"><div class="step-dot">3</div><p><strong>Vorbesc clar și cu voce potrivită</strong> - nici prea încet, nici țipând.</p></div>
        </div>
        """,
        "trap": {"no": "Întrerupi pe cineva în mijlocul frazei", "yes": "Aștepți să termine și apoi spui ce ai de zis", "note": "Un bun vorbitor este mai întâi un bun ascultător."},
    },
    # p. 40
    {
        "subject": "romana", "layout": "kids", "tag": "Limba română · Semne",
        "title": "Semnele din povești: .  ?  !",
        "rule": "Chiar și înainte să citești singur cărți lungi, recunoști cele 3 semne de la finalul propozițiilor: <strong>.</strong> (spune), <strong>?</strong> (întreabă), <strong>!</strong> (se miră / strigă).",
        "tip": "Când vezi <strong>?</strong>, ridici puțin vocea ca la o întrebare. Când vezi <strong>!</strong>, citești cu entuziasm!",
        "work_kicker": "Cum arată și ce înseamnă", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Fiecare semn îți spune CU CE VOCE să citești propoziția!</div>
          {punctuation_bubbles_svg()}
        </div>
        """,
        "trap": {"no": "Citești o întrebare pe același ton plat ca o propoziție simplă", "yes": "La „?” ridici vocea la final: „Mergem în parc?”", "note": "Intonația face citirea vie și ușor de înțeles."},
    },
    # p. 41
    {
        "subject": "romana", "layout": "kids", "tag": "Limba română · Vocabular",
        "title": "Cuvinte cu sens opus (perechi)",
        "rule": "Multe cuvinte au un <strong>opus</strong> (înțeles contrar). Jocul cuvintelor opuse îmbogățește vocabularul în 2 minute pe zi!",
        "tip": "În mașină sau la plimbare, joacă „Spune invers!”: eu zic <em>cald</em>, tu zici <em>rece</em>!",
        "work_kicker": "Perechi utile pentru 6-7 ani", "work_class": "Clasa Pregătitoare",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;">{opposite_pair_svg("mare_mic")}<p class="desc"><strong>mare ↔ mic</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{opposite_pair_svg("zi_noapte")}<p class="desc"><strong>zi ↔ noapte</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{opposite_pair_svg("vesel_trist")}<p class="desc"><strong>vesel ↔ trist</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{opposite_pair_svg("plin_gol")}<p class="desc"><strong>plin ↔ gol</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm; grid-column:span 2;">{opposite_pair_svg("cald_rece")}<p class="desc"><strong>cald ↔ rece</strong> (iarna / vara)</p></div>
        </div>
        """,
        "trap": {"no": "Spui „nu cald” în loc de „rece”", "yes": "Caută cuvântul opus potrivit: cald ↔ rece, bun ↔ rău", "note": "Cuvintele opuse ne ajută să descriem lumea clar."},
    },
]

MINTE_PAGES = [
    # p. 42
    {
        "subject": "minte", "layout": "kids", "tag": "Minte rapidă · SmartyClub",
        "title": "Vezi cantitatea dintr-o privire (1-6)",
        "rule_label": "Superputerea ochilor",
        "rule": "Nu trebuie să numeri mereu 1, 2, 3, 4! Creierul poate recunoaște <strong>dintr-o singură privire</strong> grupele de 1-6 puncte, exact ca pe un zar.",
        "tip": "Aruncă un zar și spune numărul în <strong>1 secundă</strong>, fără să numeri punctele unul câte unul!",
        "work_kicker": "Tiparele pe care ochiul le prinde instant", "work_class": "Pregătitoare · Minte rapidă",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;">{dice_svg(1, 42, CYAN)}<p class="desc"><strong>1</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{dice_svg(2, 42, CYAN)}<p class="desc"><strong>2</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{dice_svg(3, 42, ROSE)}<p class="desc"><strong>3</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{dice_svg(4, 42, ROSE)}<p class="desc"><strong>4</strong> (pătrat)</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{dice_svg(5, 42, LAV)}<p class="desc"><strong>5</strong> (4 + mijloc)</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{dice_svg(6, 42, MINT)}<p class="desc"><strong>6</strong> (3 + 3)</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Joc de 1 minut acasă", "custom_row": "<span>Arată rapid 3, 4 sau 5 degete o secundă, apoi ascunde-le la spate. Copilul spune instant câte au fost!</span>"},
    },
    # p. 43
    {
        "subject": "minte", "layout": "kids", "tag": "Minte rapidă · SmartyClub",
        "title": "Prietenii lui 10 pe degete",
        "rule_label": "Jocul celor 10 degete",
        "rule": "Ridică ambele mâini (10 degete). Îndoaie câteva degete - cele <strong>rămase ridicate</strong> sunt „prietenul până la 10”!",
        "tip": "Exemplu: îndoi 3 degete → rămân <strong>7 ridicate</strong> → <strong>3 + 7 = 10</strong>!",
        "work_kicker": "Toate cele 5 perechi care fac 10", "work_class": "Pregătitoare · Minte rapidă",
        "body_html": f"""
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:1.6mm;">
            <div class="tag">5 + 5 = 10</div>
            <div style="display:flex; justify-content:center; gap:2mm;">{hand_svg(5, 32)}{hand_svg(5, 32)}</div>
          </div>
          <div class="box-card" style="text-align:center; padding:1.6mm;">
            <div class="tag">8 + 2 = 10</div>
            {ten_frame_svg(10, 8, CYAN, ROSE)}
          </div>
          <div class="box-card" style="text-align:center; padding:1.6mm;">
            <div class="tag">7 + 3 = 10</div>
            {ten_frame_svg(10, 7, CYAN, ROSE)}
          </div>
          <div class="box-card" style="text-align:center; padding:1.6mm;">
            <div class="tag">6 + 4 = 10 (și 9 + 1 = 10)</div>
            {ten_frame_svg(10, 6, CYAN, ROSE)}
          </div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Provocare-fulger", "custom_row": "<span>Părintele spune un număr (de ex.: „6!”), copilul răspunde cât îi lipsește până la 10 („4!”).</span>"},
    },
    # p. 44
    {
        "subject": "minte", "layout": "kids", "tag": "Minte rapidă · SmartyClub",
        "title": "3 jocuri de 1 minut pentru atenția vizuală",
        "rule_label": "Antrenamentul atenției",
        "rule": "Atenția la 6-7 ani se antrenează prin <strong>jocuri scurte de 1 minut</strong>, nu prin stat forțat nemișcat pe scaun!",
        "tip": "Un minut de joc înainte de o fișă ajută copilul să lucreze mult mai liniștit.",
        "work_kicker": "Alege un joc pe zi", "work_class": "Pregătitoare · Atenție",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">1. Detectivul de culori</div><p class="desc">„Găsește 4 lucruri verzi în cameră în 20 de secunde!”</p></div>
          <div class="box-card"><div class="tag">2. Ce a dispărut?</div><p class="desc">Pune 4 obiecte pe masă. Copilul închide ochii, ascunzi unul - ghicește care lipsește!</p></div>
          <div class="box-card"><div class="tag">3. Oglinda</div><p class="desc">Faci o mișcare lentă cu mâinile, copilul te copiază exact ca o oglindă.</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Regula pauzei", "custom_row": "<span>La 6-7 ani, lucrăm 10-12 minute, apoi facem 3 minute de mișcare sau joacă.</span>"},
    },
    # p. 45
    {
        "subject": "minte", "layout": "kids", "tag": "Minte rapidă · SmartyClub",
        "title": "Cum ții creionul și cum stai la birou",
        "rule_label": "Obiceiuri bune de la început",
        "rule": "Creionul se ține ușor între <strong>degetul mare și arătător</strong>, sprijinit pe degetul mijlociu (priza în 3 degete). Spatele stă drept, iar cealaltă mână <strong>ține foaia</strong>!",
        "tip": "Distanța bună de la ochi la caiet este cam cât lungimea antebrațului copilului (de la cot la pumn).",
        "work_kicker": "Cele 3 verificări rapide la birou", "work_class": "Pregătitoare · Scriere",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Verificare rapidă în 3 secunde înainte de scris</div>
          {pencil_grip_svg()}
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Sfat pentru părinți", "custom_row": "<span>Un creion triunghiular (mai gros) ajută degetele mici să prindă automat poziția corectă.</span>"},
    },
    # p. 46
    {
        "subject": "minte", "layout": "kids", "tag": "Minte rapidă · SmartyClub",
        "title": "3 pași înainte să începi o fișă",
        "rule_label": "Rutina micului școlar",
        "rule": "Când primește o fișă de lucru, copilul trece prin <strong>3 pași scurți</strong>: <strong>Respir</strong> (mă liniștesc) → <strong>Ascult</strong> cerința → <strong>Verific</strong> la final.",
        "tip": "Întreabă-l după ce citești cerința: <em>„Spune-mi cu cuvintele tale ce avem de făcut!”</em>",
        "work_kicker": "Minighidul de lucru curat", "work_class": "Pregătitoare · Independență",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">1. Respir (10 s)</div><p class="desc">Trag aer pe nas ca și cum aș mirosi o floare, suflu ușor ca într-o lumânare.</p></div>
          <div class="box-card"><div class="tag">2. Ascult bine</div><p class="desc">Nu încep să colorez până nu știu exact ce cere exercițiul.</p></div>
          <div class="box-card"><div class="tag">3. Mă uit la final</div><p class="desc">Verific dacă am terminat toate căsuțele și am lucrat curat.</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Laudă efortul, nu doar rezultatul", "custom_row": "<span>Spune „Îmi place cât de atent ai fost la liniuțe!”, nu doar „Ești deștept!”.</span>"},
    },
    # p. 47
    {
        "subject": "minte", "layout": "kids", "tag": "Minte rapidă · SmartyClub",
        "title": "Harta progresului meu (Pregătitoare)",
        "rule_label": "Bifează ce știi deja",
        "rule": "De fiecare dată când copilul stăpânește un capitol, <strong>bifați împreună căsuța</strong> cu un creion colorat sau lipiți un autocolant!",
        "tip": "Fiecare căsuță bifată e o mică victorie pe drumul spre clasa I!",
        "work_kicker": "Capitolele mele din clasa pregătitoare", "work_class": "Pregătitoare · Progres",
        "body_html": """
        <div class="grid-2">
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Pozițiile spațiale (stânga/dreapta, sus/jos)</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Literele mari de tipar și vocalele</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Numerele de la 0 la 31 și vecinii lor</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Despărțirea în silabe (bătaia din palme)</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Adunarea și scăderea până la 10 și 31</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Îmi scriu prenumele și ascult povești</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Forme 2D, corpuri 3D, ceasul, zilele, banii</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--minte);"></div><span>Prietenii lui 10 și jocurile de atenție</span></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Când bifezi toate cele 8 căsuțe...", "custom_row": "<span>Ești gata de <strong>clasa I</strong>! Felicitări pentru un an minunat!</span>"},
    },
]

TOC_MATE = [
    ("Poziții spațiale (sus/jos, stânga/dreapta, în/pe)", "4-5"),
    ("Numerele 0-5, 6-10, 11-20, 21-31", "6-9"),
    ("Comparare (<, >, =), vecini, ordonare și ordinal", "10-12"),
    ("Descompunerea numerelor până la 10", "13"),
    ("Adunarea (+) și scăderea (-) 0-10", "14-17"),
    ("Adunare/scădere 0-31 și probleme simple", "18-19"),
    ("Forme plane (2D) și corpuri (3D)", "20-21"),
    ("Comparări, ceasul (fix), zilele, anotimpurile", "22-25"),
    ("Banii (leu/ban), sortare, tabele cu simboluri", "26-28"),
]
TOC_RO = [
    ("Cartea, literele mari și mici de tipar", "29-31"),
    ("Vocalele și primele consoane ușoare", "32-33"),
    ("Sunetul în cuvânt și despărțirea în silabe", "34-35"),
    ("Cuvântul, propoziția și semnele grafice", "36-37"),
    ("Prenumele meu și ascultarea poveștilor", "38-39"),
    ("Politețea, dialogul, semne (. ? !), opuse", "40-43"),
]
TOC_MINTE = [
    ("Vezi cantitatea dintr-o privire (1-6)", "44"),
    ("Prietenii lui 10 pe degete", "45"),
    ("3 jocuri de 1 minut pentru atenția vizuală", "46"),
    ("Poziția creionului și rutina de lucru", "47-48"),
    ("Harta progresului meu", "49"),
]

from kids_art_val4 import add_val4
add_val4(MATE_PAGES, RO_PAGES, MINTE_PAGES)

if __name__ == "__main__":
    build_grade(
        slug="pregatitoare_ro",
        pdf_name="Memorator-Clasa-Pregatitoare-RO-SmartyClub.pdf",
        grade_roman="P",
        grade_title="Clasa Pregătitoare",
        active_chip="Pregătitoare",
        subtitle="Primele noțiuni de Matematică și Comunicare pe înțelesul celor mici (6-7 ani), cu pagini aerisite și jocuri scurte de atenție.",
        age_note="La 6-7 ani, copilul învață prin imagini și joc, nu din definiții.",
        mate_pages=MATE_PAGES,
        ro_pages=RO_PAGES,
        minte_pages=MINTE_PAGES,
        toc_mate=TOC_MATE,
        toc_ro=TOC_RO,
        toc_minte=TOC_MINTE,
    )
