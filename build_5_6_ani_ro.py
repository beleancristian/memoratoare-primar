"""5-6 ani (Grupa Mare / Inainte de scoala) RO - 44 pagini (22 foi fata-verso), SmartyClub."""
from book_builder import build_grade
from clock_svg import clock_svg, digital_pill
from kids_art_svg import (hand_svg, dice_svg, icon_svg, croc_compare_svg, train_numbers_svg, ten_frame_svg, spatial_scene_svg, symmetry_art_svg, tracing_card_svg, pairing_svg, compare_lengths_svg, feather_stone_scale_svg, three_glasses_svg, clap_svg, opposite_pair_svg, CYAN, ROSE, LAV, HONEY, MINT)
from visuals_svg import (base10_overview_svg, base10_two_digit_svg, abacus_svg, even_odd_pairs_svg, fraction_pie_svg, friendly_2d_svg, solid_3d_svg, ruler_cm_svg, perimeter_unrolled_svg, area_grid_svg, balance_scale_svg, seasons_wheel_svg, banknotes_svg, number_line_hops_svg, sentence_train_svg, word_family_tree_svg, CYAN, ROSE, LAV, HONEY, MINT)

MATE_PAGES = [
    # p. 4
    {
        "subject": "mate", "layout": "kids", "tag": "Numere · 0-5",
        "title": "Cifrele de la 0 la 5 (cifră, buline, degete)",
        "rule_label": "Joc de 1 minut pentru părinte",
        "rule": "Arată pe rând câte o cifră și cere-i copilului să ridice <strong>tot atâtea degete</strong> sau să aducă tot atâtea creioane!",
        "tip": "<strong>0</strong> înseamnă pumnul strâns (nimic). Fiecare cifră următoare adaugă <strong>încă 1</strong>.",
        "work_kicker": "De la 0 la 5 dintr-o privire", "work_class": "5-6 ani · Grupa Mare",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2.5mm;"><span class="big" style="font-size:24pt; color:var(--mate);">0</span>{hand_svg(0, 38)}</div></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2.5mm;"><span class="big" style="font-size:24pt; color:var(--mate);">1</span>{hand_svg(1, 38)}</div></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2.5mm;"><span class="big" style="font-size:24pt; color:var(--mate);">2</span>{hand_svg(2, 38)}</div></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2.5mm;"><span class="big" style="font-size:24pt; color:var(--ro);">3</span>{hand_svg(3, 38)}</div></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2.5mm;"><span class="big" style="font-size:24pt; color:var(--ro);">4</span>{hand_svg(4, 38)}</div></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2.5mm;"><span class="big" style="font-size:24pt; color:var(--minte);">5</span>{hand_svg(5, 38)}</div></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Joc rapid acasă", "custom_row": "<span>„Adu-mi 3 lingurițe și 2 șervețele!” - copilul leagă cifra de obiecte reale.</span>"},
    },
    # p. 5
    {
        "subject": "mate", "layout": "kids", "tag": "Numere · 6-10",
        "title": "Cifrele de la 6 la 10 (o mână + încă ceva)",
        "rule_label": "Joc de 1 minut pentru părinte",
        "rule": "La 5-6 ani, numerele 6-10 se prind cel mai ușor ca <strong>o mână plină (5)</strong> plus încă 1, 2, 3, 4 sau 5 degete la cealaltă mână!",
        "tip": "Spune „Arată-mi <strong>7</strong> pe degete!” → o mână plină (5) + 2 degete!",
        "work_kicker": "De la 6 la 10 (5 + restul)", "work_class": "5-6 ani · Grupa Mare",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:18pt; color:var(--mate);">6</div><div style="display:flex; justify-content:center; gap:1mm;">{hand_svg(5, 28)}{hand_svg(1, 28)}</div><p class="desc">5 + 1</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:18pt; color:var(--mate);">7</div><div style="display:flex; justify-content:center; gap:1mm;">{hand_svg(5, 28)}{hand_svg(2, 28)}</div><p class="desc">5 + 2</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:18pt; color:var(--ro);">8</div><div style="display:flex; justify-content:center; gap:1mm;">{hand_svg(5, 28)}{hand_svg(3, 28)}</div><p class="desc">5 + 3</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:18pt; color:var(--ro);">9</div><div style="display:flex; justify-content:center; gap:1mm;">{hand_svg(5, 28)}{hand_svg(4, 28)}</div><p class="desc">5 + 4</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm; grid-column:span 2; background:var(--mate-pale); border-color:var(--mate-badge);"><div class="big" style="font-size:18pt; color:var(--mate-dark);">10 = 5 + 5</div><div style="display:flex; justify-content:center; gap:3mm;">{hand_svg(5, 32)}{hand_svg(5, 32)}</div><p class="desc">Două mâini pline!</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Atenție la 6 și 9", "custom_row": "<span>6 are burtica JOS (stă așezat); 9 are căpșorul SUS (stă pe un picior)!</span>"},
    },
    # p. 6
    {
        "subject": "mate", "layout": "kids", "tag": "Numere · Subitizare",
        "title": "Vezi câte sunt dintr-o singură privire (1-6)",
        "rule_label": "Superputerea ochilor",
        "rule": "Nu număra mereu 1, 2, 3, 4! Învață-l pe copil să recunoască <strong>pe loc</strong> grupele de 1-6 puncte, exact ca pe un zar.",
        "tip": "Aruncați un zar mare pe masă: cine spune primul cât a picat, fără să numere bulinele, câștigă un punct!",
        "work_kicker": "Tiparele de zar (1-6)", "work_class": "5-6 ani · Calcul vizual",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.8mm;">{dice_svg(1, 44, CYAN)}<p class="desc"><strong>1</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">{dice_svg(2, 44, CYAN)}<p class="desc"><strong>2</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">{dice_svg(3, 44, ROSE)}<p class="desc"><strong>3</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">{dice_svg(4, 44, ROSE)}<p class="desc"><strong>4</strong> (pătrat)</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">{dice_svg(5, 44, LAV)}<p class="desc"><strong>5</strong> (4 + mijloc)</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">{dice_svg(6, 44, MINT)}<p class="desc"><strong>6</strong> (3 + 3)</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "De ce e aur jocul ăsta?", "custom_row": "<span>Copiii care recunosc grupele de 3-6 dintr-o privire renunță cel mai repede la număratul pe degete!</span>"},
    },
    # p. 7 (OMEN 4694/2019: Multimi si corespondenta 1 la 1)
    {
        "subject": "mate", "layout": "kids", "tag": "Numere · Mulțimi",
        "title": "Mulțimi și perechi 1 la 1 (tot atâtea)",
        "rule_label": "Formăm perechi",
        "rule": "O <strong>mulțime</strong> este o grupă de obiecte care au ceva în comun (de ex.: doar mere sau doar cuburi roșii). Ca să compari două mulțimi fără să numeri, le pui <strong>în perechi 1 la 1</strong>!",
        "tip": "Pune pe masă 4 cești și 4 lingurițe: fiecare ceașcă primește o linguriță → sunt <strong>tot atâtea</strong>!",
        "work_kicker": "Cum comparăm prin perechi 1 la 1", "work_class": "5-6 ani · Mulțimi",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:2mm;">
            <div class="tag">Tot atâtea (=)</div>
            {pairing_svg(3, 3)}
            <p class="desc" style="margin-top:0.8mm;"><strong>3 = 3</strong> (fiecare are pereche!)</p>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm;">
            <div class="tag">Mai multe (+)</div>
            {pairing_svg(4, 3)}
            <p class="desc" style="margin-top:0.8mm;"><strong>4 &gt; 3</strong> (1 măr fără pereche)</p>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm;">
            <div class="tag">Mai puține (-)</div>
            {pairing_svg(2, 4)}
            <p class="desc" style="margin-top:0.8mm;"><strong>2 &lt; 4</strong> (mai puține mere)</p>
          </div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Joc de sortat acasă", "custom_row": "<span>„Pune toate cuburile albastre într-o mulțime și toate cuburile mici în alta!”</span>"},
    },
    # p. 8
    {
        "subject": "mate", "layout": "kids", "tag": "Numere · Comparare",
        "title": "Mai mult, mai puțin, la fel (<, >, =)",
        "rule_label": "Joc de 1 minut",
        "rule": "Pune două grămezi mici de cuburi sau boabe. Copilul spune unde sunt <strong>mai multe</strong>, unde sunt <strong>mai puține</strong> sau dacă sunt <strong>la fel (=)</strong>.",
        "tip": "<strong>Crocodilul flămând (&lt; / &gt;)</strong> deschide mereu gura mare spre grămada cu <strong>mai multe</strong> obiecte!",
        "work_kicker": "Cele 3 semne pe înțelesul celor mici", "work_class": "5-6 ani · Comparare",
        "body_html": f"""
        <div class="box-card" style="padding:2mm 2.5mm;">
          <div class="tag">Crocodilul flămând deschide gura spre grămada MARE!</div>
          {croc_compare_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="big" style="font-size:18pt; color:var(--mate);">&lt;</div><p class="desc">3 &lt; 6 (mai puțin)</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="big" style="font-size:18pt; color:var(--ro);">&gt;</div><p class="desc">8 &gt; 4 (mai mult)</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="big" style="font-size:18pt; color:var(--minte);">=</div><p class="desc">5 = 5 (la fel)</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Joc rapid", "custom_row": "<span>„Eu am 4 nuci, tu ai 6 nuci. Cum facem să avem LA FEL?” (mai primesc eu 2 sau îmi dai tu 1!).</span>"},
    },
    # p. 8
    {
        "subject": "mate", "layout": "kids", "tag": "Numere · Ordine",
        "title": "Vecinii numerelor (1-10)",
        "rule_label": "Joc de 1 minut",
        "rule": "Fiecare număr are un vecin <strong>înainte</strong> (cu 1 mai mic) și un vecin <strong>după</strong> (cu 1 mai mare).",
        "tip": "Exersează pe scări când urcați (1, 2, 3... 10) și când coborâți (10, 9, 8... 1)!",
        "work_kicker": "Căsuța vecinilor", "work_class": "5-6 ani · Ordine",
        "body_html": f"""
        <div class="box-card" style="padding:2mm;">
          <div class="tag">Trenulețul vecinilor lui 5 (4 înainte, 6 după!)</div>
          {train_numbers_svg([("3", ""), ("4", "înainte"), ("5", "AICI!"), ("6", "după"), ("7", "")], highlight=2)}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="big" style="font-size:14pt;">3 · <span style="color:var(--mate);">4</span> · 5</div></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="big" style="font-size:14pt;">6 · <span style="color:var(--ro);">7</span> · 8</div></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="big" style="font-size:14pt;">8 · <span style="color:var(--minte);">9</span> · 10</div></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Jocul „Cine lipsește din tren?”", "custom_row": "<span>Spune șirul cu un număr lipsă („3, 4, ..., 6, 7!”) - copilul strigă imediat numărul ascuns!</span>"},
    },
    # p. 10 (OMEN 4694/2019: Numeralul ordinal)
    {
        "subject": "mate", "layout": "kids", "tag": "Numere · Poziție",
        "title": "Primul, al doilea, al treilea... ultimul!",
        "rule_label": "Ordinea în șir",
        "rule": "Când obiectele stau în rând, le arătăm locul cu <strong>numeralul ordinal</strong>: <strong>primul</strong> (1), <strong>al doilea</strong> (2), <strong>al treilea</strong> (3), al patrulea (4), al cincilea (5)... până la <strong>ultimul</strong>!",
        "tip": "Așază 5 jucării în șir indian spre ușă și întreabă: <em>„Cine e al treilea? Cine e ultimul?”</em>",
        "work_kicker": "Trenulețul ordinii (de la stânga la dreapta)", "work_class": "5-6 ani · Ordine",
        "body_html": f"""
        <div class="box-card" style="padding:2mm;">
          <div class="tag">Trenulețul ordinii (de la locomotivă spre capăt)</div>
          {train_numbers_svg([("1", "Primul"), ("2", "Al doilea"), ("3", "Al treilea"), ("4", "Al patrulea"), ("5", "Ultimul")], highlight=0)}
        </div>
        <div class="box-card" style="text-align:center; padding:1.8mm;">
          <div style="display:flex; justify-content:space-around; align-items:center;">
            <div>{icon_svg("bear", 28)}<div class="desc"><strong>1.</strong> Primul</div></div>
            <div>{icon_svg("cat", 28)}<div class="desc"><strong>2.</strong> Al doilea</div></div>
            <div>{icon_svg("dog", 28)}<div class="desc"><strong>3.</strong> Al treilea</div></div>
            <div>{icon_svg("elephant", 28)}<div class="desc"><strong>4.</strong> Ultimul</div></div>
          </div>
        </div>
        """,
        "trap": {"no": "Spui „doi-lea” sau confunzi locul cu numărul total", "yes": "„Sunt 5 copii în rând, iar Mara este a treia!”", "note": "Numărăm de obicei de la stânga la dreapta (exact cum citim)."},
    },
    # p. 11
    {
        "subject": "mate", "layout": "kids", "tag": "Numere · Prieteni",
        "title": "Prietenii lui 5 și prietenii lui 10",
        "rule_label": "Secretul micilor matematicieni",
        "rule": "Ridică 5 degete (sau 10) și ascunde câteva: <strong>cele ridicate și cele ascunse</strong> formează perechea magică până la 5 sau până la 10!",
        "tip": "Când copilul știe prietenii lui 5 și ai lui 10, adunările din clasa pregătitoare și clasa I vor fi joacă de copii!",
        "work_kicker": "Perechile magice ale lui 5 și 10", "work_class": "5-6 ani · Descompunere",
        "body_html": f"""
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:2mm;">
            <div class="tag">Prietenii lui 5 (ex.: 2 + 3 = 5)</div>
            {ten_frame_svg(5, 2, CYAN, ROSE)}
            <p class="desc" style="margin-top:1.2mm;"><strong>1+4</strong> · <strong>2+3</strong> · <strong>0+5</strong> = 5</p>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm; background:var(--mate-pale); border-color:var(--mate-badge);">
            <div class="tag">Prietenii lui 10 (ex.: 7 + 3 = 10)</div>
            {ten_frame_svg(10, 7, CYAN, ROSE)}
            <p class="desc" style="margin-top:1.2mm;"><strong>1+9</strong> · <strong>2+8</strong> · <strong>3+7</strong> · <strong>4+6</strong> · <strong>5+5</strong></p>
          </div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Joc-fulger în mașină", "custom_row": "<span>Părintele: „Am 3 mere, câte mai trebuie până la 5?” · „Am 7, câte mai trebuie până la 10?”</span>"},
    },
    # p. 10
    {
        "subject": "mate", "layout": "kids", "tag": "Numere · Adunare",
        "title": "Primele adunări prin povești (+)",
        "rule_label": "Punem împreună",
        "rule": "<strong>Adunarea (+)</strong> înseamnă să pui două grupe împreună ca să vezi <strong>câte sunt în total</strong>.",
        "tip": "Inventează povești cu lucrurile preferate ale copilului: mașinuțe, căpșuni, dinozauri, steluțe!",
        "work_kicker": "Povești cu buline (0-10)", "work_class": "5-6 ani · Adunare",
        "body_html": f"""
        <div class="box-card" style="padding:2mm; text-align:center;">
          <div class="tag">2 mere + 3 mere = 5 mere</div>
          <div style="display:flex; align-items:center; justify-content:center; gap:2mm; margin:1mm 0;">
            {icon_svg("apple", 30)}{icon_svg("apple", 30)}
            <span style="font-size:16pt; font-weight:800; color:var(--mate);">+</span>
            {icon_svg("apple", 30)}{icon_svg("apple", 30)}{icon_svg("apple", 30)}
            <span style="font-size:16pt; font-weight:800; color:var(--ink);">= 5</span>
          </div>
        </div>
        <div class="box-card" style="padding:2mm; text-align:center;">
          <div class="tag">4 baloane + 2 baloane = 6 baloane</div>
          <div style="display:flex; align-items:center; justify-content:center; gap:1.5mm; margin:1mm 0;">
            {icon_svg("balloon", 28)}{icon_svg("balloon", 28)}{icon_svg("balloon", 28)}{icon_svg("balloon", 28)}
            <span style="font-size:16pt; font-weight:800; color:var(--ro);">+</span>
            {icon_svg("balloon", 28)}{icon_svg("balloon", 28)}
            <span style="font-size:16pt; font-weight:800; color:var(--ink);">= 6</span>
          </div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Truc pentru părinți", "custom_row": "<span>Încurajează copilul să țină numărul mare în minte („4”) și să numere doar ce adaugă („5, 6!”).</span>"},
    },
    # p. 11
    {
        "subject": "mate", "layout": "kids", "tag": "Numere · Scădere",
        "title": "Primele scăderi prin povești (-)",
        "rule_label": "Luăm din grămadă",
        "rule": "<strong>Scăderea (-)</strong> înseamnă că <strong>pleacă, se mănâncă sau se dau</strong> câteva obiecte și vedem <strong>câte au rămas</strong>.",
        "tip": "Pune 6 nuci pe masă, acoperă 2 cu palma și întreabă: <em>„Câte au rămas la vedere?”</em> → <strong>4</strong>!",
        "work_kicker": "Povești cu buline (0-10)", "work_class": "5-6 ani · Scădere",
        "body_html": f"""
        <div class="box-card" style="padding:2.2mm 3mm; text-align:center;">
          <div class="tag">5 baloane - 2 sparte = 3 baloane</div>
          <div style="display:grid; grid-template-columns: repeat(5, 34px) auto; justify-content:center; align-items:center; gap:3mm; margin:1.2mm 0;">
            <div>{icon_svg("balloon", 30)}</div><div>{icon_svg("balloon", 30)}</div><div>{icon_svg("balloon", 30)}</div>
            <div>{icon_svg("balloon_pop", 30)}</div><div>{icon_svg("balloon_pop", 30)}</div>
            <span style="font-size:16pt; font-weight:800; color:var(--ink); padding-left:2mm;">= 3</span>
          </div>
        </div>
        <div class="box-card" style="padding:2.2mm 3mm; text-align:center;">
          <div class="tag">6 stele - 2 ascunse = 4 stele</div>
          <div style="display:grid; grid-template-columns: repeat(6, 30px) auto; justify-content:center; align-items:center; gap:2.5mm; margin:1.2mm 0;">
            <div>{icon_svg("star", 28)}</div><div>{icon_svg("star", 28)}</div><div>{icon_svg("star", 28)}</div><div>{icon_svg("star", 28)}</div>
            <div style="opacity:0.25;">{icon_svg("star", 28)}</div><div style="opacity:0.25;">{icon_svg("star", 28)}</div>
            <span style="font-size:16pt; font-weight:800; color:var(--ink); padding-left:2mm;">= 4</span>
          </div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Jocul „Câte s-au ascuns?”", "custom_row": "<span>Pune 5 cuburi pe masă, ascunde câteva sub o cană - copilul vede câte au rămas și ghicește câte sunt ascunse!</span>"},
    },
    # p. 12
    {
        "subject": "mate", "layout": "kids", "tag": "Numere · 11-20",
        "title": "Primele numere mari: 11-20",
        "rule_label": "O zece + unități",
        "rule": "După 10, toate numerele până la 19 încep cu <strong>1</strong> (1 zece + 1, 2, 3... până la 9). <strong>20</strong> înseamnă două zeci!",
        "tip": "Numărați împreună treptele, pașii până la parc sau cărțile de pe raft până la 20!",
        "work_kicker": "Trenulețul 11 - 20", "work_class": "5-6 ani · Numere",
        "body_html": """
        <div class="box-card" style="text-align:center; padding:4mm;">
          <div class="tag">De la 11 la 20</div>
          <div style="font-family:Fraunces,serif; font-size:16pt; font-weight:600; line-height:1.85; color:var(--ink); letter-spacing:0.05em;">
            11 · 12 · 13 · 14 · 15<br>
            16 · 17 · 18 · 19 · <span style="color:var(--mate-dark);">20</span>
          </div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Joc de numărat înapoi", "custom_row": "<span>Lansarea rachetei! Numărați înapoi de la 10 la 0 (sau de la 20 la 0): „10, 9, 8... 1, 0, START!”</span>"},
    },
    # p. 15 - Ceasul I: Anatomia ceasului (cadran mare numerotat 1-12)
    {
        "subject": "mate", "layout": "kids", "tag": "Timpul · Ceasul I",
        "title": "Facem cunoștință cu ceasul (1 - 12)",
        "rule_label": "Cele 2 ace magice",
        "rule": "Pe cadran sunt numerele de la <strong>1 la 12</strong>. Ceasul are două ace: <strong style='color:var(--ro);'>acul SCURT</strong> (roz) arată <strong>ORA</strong>, iar <strong style='color:var(--mate-dark);'>acul LUNG</strong> (albastru) arată <strong>MINUTELE</strong>!",
        "tip": "Acele merg mereu spre dreapta: 12 → 1 → 2 → 3 → ... → 12. O tură completă a acului lung = <strong>1 oră (60 de minute)</strong>!",
        "work_kicker": "Cadranul complet (ore și sferturi)", "work_class": "5-6 ani · Ceasul",
        "body_html": f"""
        <div style="display:grid; grid-template-columns: 1.05fr 1fr; gap:3mm; align-items:center;">
          <div class="box-card" style="text-align:center; padding:2.2mm;">
            {clock_svg(3, 0, size=134, show_5min_outer=True, highlight_nums=(3, 12))}
          </div>
          <div style="display:flex; flex-direction:column; gap:2mm;">
            <div class="box-card" style="padding:2.2mm 2.8mm; border-left:2.4pt solid var(--ro);">
              <div class="tag" style="color:var(--ro);">Acul SCURT (roz) = ORA</div>
              <p class="desc">Se mișcă încet, din oră în oră. El e „șeful orei”!</p>
            </div>
            <div class="box-card" style="padding:2.2mm 2.8mm; border-left:2.4pt solid var(--mate);">
              <div class="tag" style="color:var(--mate-dark);">Acul LUNG (albastru) = MINUTELE</div>
              <p class="desc"><strong>12</strong> = fix (:00) · <strong>3</strong> = și un sfert (:15)<br><strong>6</strong> = și jumătate (:30) · <strong>9</strong> = fără un sfert (:45)</p>
            </div>
          </div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Joc cu un ceas din casă", "custom_row": "<span>„Arată-mi cu degetul unde e acul SCURT și unde e acul LUNG! Spre ce număr arată fiecare?”</span>"},
    },
    # p. 16 - Ceasul II: Ora fixa + Momentele zilei (analogic + digital)
    {
        "subject": "mate", "layout": "kids", "tag": "Timpul · Ceasul II",
        "title": "Ora fixă (:00) și momentele zilei",
        "rule_label": "Acul lung pe 12 = FIX",
        "rule": "Când <strong style='color:var(--mate-dark);'>acul lung</strong> stă drept în sus, pe <strong>12</strong>, este <strong>oră fixă (:00)</strong>. Te uiți doar unde arată <strong style='color:var(--ro);'>acul scurt</strong>!",
        "tip": "Ziua are 4 momente: <strong>dimineața</strong> (trezirea), <strong>prânzul</strong> (masa), <strong>după-amiaza</strong> (joaca) și <strong>seara / noaptea</strong> (somnul).",
        "work_kicker": "4 ore fixe (ceas cu ace + ceas digital)", "work_class": "5-6 ani · Ceasul",
        "body_html": f"""
        <div class="grid-4">
          <div class="box-card" style="text-align:center; padding:2mm 1.5mm;">
            <div class="tag">Dimineața</div>
            {clock_svg(7, 0, size=76, highlight_nums=(7,), border_color="#2B9FD6")}
            <div style="margin-top:1.2mm;">{digital_pill("07:00", "#2B9FD6")}</div>
            <p class="desc" style="margin-top:0.8mm;"><strong>Ora 7 fix</strong></p>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm 1.5mm;">
            <div class="tag">Prânzul</div>
            {clock_svg(12, 0, size=76, highlight_nums=(12,), border_color="#E59535")}
            <div style="margin-top:1.2mm;">{digital_pill("12:00", "#E59535")}</div>
            <p class="desc" style="margin-top:0.8mm;"><strong>Ora 12 fix</strong></p>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm 1.5mm;">
            <div class="tag">După-amiaza</div>
            {clock_svg(4, 0, size=76, highlight_nums=(4,), border_color="#D94C7A")}
            <div style="margin-top:1.2mm;">{digital_pill("04:00", "#D94C7A")}</div>
            <p class="desc" style="margin-top:0.8mm;"><strong>Ora 4 fix</strong></p>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm 1.5mm;">
            <div class="tag">Seara</div>
            {clock_svg(9, 0, size=76, highlight_nums=(9,), border_color="#7F5AC9")}
            <div style="margin-top:1.2mm;">{digital_pill("09:00", "#7F5AC9")}</div>
            <p class="desc" style="margin-top:0.8mm;"><strong>Ora 9 fix</strong></p>
          </div>
        </div>
        """,
        "trap": {"no": "Citești ora după acul lung (spui mereu 12)", "yes": "Acul lung pe 12 spune „FIX” (:00); acul SCURT (roz) arată ora!", "note": "La 12 fix, ambele ace stau suprapuse sus, pe 12."},
    },
    # p. 17 - Ceasul III: Si jumatate (:30)
    {
        "subject": "mate", "layout": "kids", "tag": "Timpul · Ceasul III",
        "title": "Ceasul: și jumătate (:30)",
        "rule_label": "Acul lung pe 6 = :30",
        "rule": "Când <strong style='color:var(--mate-dark);'>acul lung</strong> ajunge drept în jos, pe <strong>6</strong>, a trecut <strong>o jumătate de oră (:30)</strong>. <strong style='color:var(--ro);'>Acul scurt</strong> stă exact la jumătatea drumului dintre două numere!",
        "tip": "Privește partea colorată de pe cadran: de la 12 până la 6 este exact <strong>jumătate de pizza</strong> = <strong>30 de minute</strong>!",
        "work_kicker": "Cum citești „și jumătate” (analogic + digital)", "work_class": "5-6 ani · Ceasul",
        "body_html": f"""
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:2.2mm;">
            <div class="tag">Ora 2 și jumătate</div>
            {clock_svg(2, 30, size=100, sector=(0, 180, "#EAF7FD"), highlight_nums=(2,), border_color="#2B9FD6")}
            <div style="margin-top:1.2mm;">{digital_pill("02:30", "#2B9FD6")}</div>
            <p class="desc" style="margin-top:0.8mm;">Acul scurt a trecut de <strong>2</strong> (e între 2 și 3)</p>
          </div>
          <div class="box-card" style="text-align:center; padding:2.2mm;">
            <div class="tag">Ora 6 și jumătate</div>
            {clock_svg(6, 30, size=100, sector=(0, 180, "#FCEEF3"), highlight_nums=(6,), border_color="#D94C7A")}
            <div style="margin-top:1.2mm;">{digital_pill("06:30", "#D94C7A")}</div>
            <p class="desc" style="margin-top:0.8mm;">Acul scurt a trecut de <strong>6</strong> (e între 6 și 7)</p>
          </div>
        </div>
        """,
        "trap": {"no": "Când acul scurt e între 2 și 3, spui „3 și jumătate”", "yes": "Spui mereu numărul de care acul scurt ABIA a trecut (2 și jumătate)!", "note": "Când acul lung e pe 6, ceasul digital arată mereu :30."},
    },
    # p. 18 - Ceasul IV: Si un sfert (:15) si fara un sfert (:45)
    {
        "subject": "mate", "layout": "kids", "tag": "Timpul · Ceasul IV",
        "title": "Și un sfert (:15) și fără un sfert (:45)",
        "rule_label": "Ceasul tăiat în 4 sferturi",
        "rule": "Când <strong style='color:var(--mate-dark);'>acul lung</strong> e pe <strong>3</strong>, e <strong>și un sfert (:15)</strong>. Când e pe <strong>9</strong>, mai lipsește doar un sfert până la ora următoare: <strong>fără un sfert (:45)</strong>!",
        "tip": "Taie imaginar cadranul în 4 felii egale (12-3, 3-6, 6-9, 9-12). Fiecare felie = <strong>un sfert de oră (15 minute)</strong>!",
        "work_kicker": "Cele două sferturi (analogic + digital)", "work_class": "5-6 ani · Ceasul",
        "body_html": f"""
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:2.2mm;">
            <div class="tag">3 și un sfert (1 felie)</div>
            {clock_svg(3, 15, size=100, sector=(0, 90, "#EAF7FD"), highlight_nums=(3,), border_color="#2B9FD6")}
            <div style="margin-top:1.2mm;">{digital_pill("03:15", "#2B9FD6")}</div>
            <p class="desc" style="margin-top:0.8mm;">Acul lung pe <strong>3</strong> → 3 și 15 minute</p>
          </div>
          <div class="box-card" style="text-align:center; padding:2.2mm;">
            <div class="tag">4 fără un sfert (mai e 1 felie!)</div>
            {clock_svg(3, 45, size=100, sector=(270, 360, "#FEF3E2"), highlight_nums=(4,), border_color="#E59535")}
            <div style="margin-top:1.2mm;">{digital_pill("03:45", "#E59535")}</div>
            <p class="desc" style="margin-top:0.8mm;">Acul lung pe <strong>9</strong> → aproape <strong>4</strong> (3:45)</p>
          </div>
        </div>
        """,
        "trap": {"no": "La 3:45 spui „3 fără un sfert”", "yes": "La 3:45 mai lipsesc 15 min până la 4 → spui „4 fără un sfert”!", "note": "Uită-te la acul scurt: la „fără un sfert”, e aproape lipit de ora care URMEAZĂ."},
    },
    # p. 15
    {
        "subject": "mate", "layout": "kids", "tag": "Timpul · Calendar",
        "title": "Zilele săptămânii și cele 4 anotimpuri",
        "rule_label": "Ritmul timpului",
        "rule": "Săptămâna are <strong>7 zile</strong> (luni - duminică). Anul are <strong>4 anotimpuri</strong>: primăvara, vara, toamna, iarna.",
        "tip": "Întreabă dimineața: <em>„Ce zi e azi? Ce zi a fost ieri? Ce zi va fi mâine?”</em>",
        "work_kicker": "Cele 7 zile și cele 4 anotimpuri", "work_class": "5-6 ani · Timpul",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          {seasons_wheel_svg()}
        </div>
        <div class="box-card" style="padding:1.6mm 2.4mm; text-align:center;">
          <p class="desc"><strong>Grădiniță:</strong> luni, marți, miercuri, joi, vineri &nbsp;·&nbsp; <strong>Weekend:</strong> sâmbătă, duminică</p>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Joc rapid", "custom_row": "<span>„În ce anotimp e ziua ta de naștere? Ce haine purtăm atunci?”</span>"},
    },
    # p. 16
    {
        "subject": "mate", "layout": "kids", "tag": "Orientare · Spațiu",
        "title": "Poziții spațiale (sus/jos, stânga/dreapta)",
        "rule_label": "Joc de mișcare",
        "rule": "<strong>Sus / jos</strong>, <strong>stânga / dreapta</strong>, <strong>în față / în spate</strong>, <strong>înăuntru / afară</strong> - sunt direcțiile care îl ajută pe copil să se orienteze și pe caiet!",
        "tip": "Jocul „Robotul ascultător”: dă-i comenzi scurte - <em>„Fă 2 pași în față, întoarce-te la dreapta, ridică mâna stângă!”</em>",
        "work_kicker": "Cele 4 perechi de bază", "work_class": "5-6 ani · Orientare",
        "body_html": f"""
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:1.6mm;">{spatial_scene_svg("sus_jos")}</div>
          <div class="box-card" style="text-align:center; padding:1.6mm;">{spatial_scene_svg("stanga_dreapta")}</div>
          <div class="box-card" style="text-align:center; padding:1.6mm;">{spatial_scene_svg("inauntru_afara")}</div>
          <div class="box-card" style="text-align:center; padding:1.6mm;">{spatial_scene_svg("fata_spate")}</div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Truc pentru stânga/dreapta", "custom_row": "<span>Desenează o mică steluță pe mâna dreaptă câteva zile - va reține firesc, prin joacă!</span>"},
    },
    # p. 17
    {
        "subject": "mate", "layout": "kids", "tag": "Logică · Tipare",
        "title": "Șiruri și tipare logice („Ce urmează?”)",
        "rule_label": "Antrenamentul logicii",
        "rule": "Un <strong>tipar</strong> este o regulă care se repetă la fel (ex: <em>albastru - roz - albastru - roz</em>). Copilul descoperă regula și ghicește <strong>ce piesă urmează</strong>!",
        "tip": "Puteți face șiruri acasă cu paste, cuburi Lego, nasturi sau fructe (măr - banană - măr - ?).",
        "work_kicker": "3 tipare de joacă (de la ușor la isteț)", "work_class": "5-6 ani · Logică",
        "body_html": """
        <div class="step-list">
          <div class="step-item" style="align-items:center;"><div class="step-dot">1</div><p style="font-size:9.5pt;"><strong>Tipar A - B - A - B:</strong> &nbsp;<span style="color:var(--mate); font-size:13pt;">●</span> <span style="color:var(--ro); font-size:13pt;">▲</span> <span style="color:var(--mate); font-size:13pt;">●</span> <span style="color:var(--ro); font-size:13pt;">▲</span> &nbsp;→&nbsp; <span style="display:inline-block; border:1.4pt dashed var(--mate); border-radius:2mm; padding:0.4mm 3mm; font-weight:800; color:var(--mate-dark); background:var(--mate-pale);">?</span></p></div>
          <div class="step-item" style="align-items:center;"><div class="step-dot">2</div><p style="font-size:9.5pt;"><strong>Tipar A - A - B:</strong> &nbsp;<span style="color:var(--mate); font-size:13pt;">■ ■</span> <span style="color:var(--minte); font-size:13pt;">●</span> <span style="color:var(--mate); font-size:13pt;">■ ■</span> &nbsp;→&nbsp; <span style="display:inline-block; border:1.4pt dashed var(--minte); border-radius:2mm; padding:0.4mm 3mm; font-weight:800; color:var(--minte-dark); background:var(--minte-pale);">?</span></p></div>
          <div class="step-item" style="align-items:center;"><div class="step-dot">3</div><p style="font-size:9.5pt;"><strong>Tipar A - B - C:</strong> &nbsp;<span style="color:var(--mate); font-size:13pt;">●</span> <span style="color:var(--ro); font-size:13pt;">■</span> <span style="color:#E59535; font-size:13pt;">▲</span> <span style="color:var(--mate); font-size:13pt;">●</span> <span style="color:var(--ro); font-size:13pt;">■</span> &nbsp;→&nbsp; <span style="display:inline-block; border:1.4pt dashed var(--ro); border-radius:2mm; padding:0.4mm 3mm; font-weight:800; color:var(--ro-dark); background:var(--ro-pale);">?</span></p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Joc de 30 de secunde", "custom_row": "<span>„Spune șirul cu voce tare ca pe un cântec: cerc-pătrat, cerc-pătrat...!” Urechea prinde regula imediat.</span>"},
    },
    # p. 18
    {
        "subject": "mate", "layout": "kids", "tag": "Forme · 2D",
        "title": "Forme plane: cerc, pătrat, triunghi, dreptunghi",
        "rule_label": "Vânătoarea de forme",
        "rule": "Recunoaștem cele 4 forme de bază după <strong>câte colțuri și laturi</strong> au: cercul e rotund (0 colțuri), triunghiul are 3, pătratul și dreptunghiul au 4.",
        "tip": "„Vânătoarea de forme”: găsește în cameră 1 cerc, 1 pătrat, 1 dreptunghi și 1 triunghi!",
        "work_kicker": "Cele 4 forme prietenoase", "work_class": "5-6 ani · Forme",
        "body_html": f"""
        <div class="grid-4">
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Cerc</div>{friendly_2d_svg("cerc", 54)}<p class="desc">rotund (0 colțuri)</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Pătrat</div>{friendly_2d_svg("patrat", 54)}<p class="desc">4 laturi egale</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Triunghi</div>{friendly_2d_svg("triunghi", 54)}<p class="desc">3 colțuri</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Dreptunghi</div>{friendly_2d_svg("dreptunghi", 54)}<p class="desc">alungit (4 colțuri)</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Întrebare isteață", "custom_row": "<span>„Câte colțuri au împreună un triunghi și un pătrat?” (3 + 4 = 7 colțuri!).</span>"},
    },
    # p. 19
    {
        "subject": "mate", "layout": "kids", "tag": "Forme · 3D",
        "title": "Corpuri 3D prin joacă (cub, sferă, cilindru)",
        "rule_label": "Obiecte pe care le ții în mână",
        "rule": "Unele obiecte au forme 3D: <strong>cubul</strong> (zarul), <strong>sfera</strong> (mingea), <strong>cilindrul</strong> (paharul) și <strong>paralelipipedul</strong> (cutia de pantofi).",
        "tip": "Testează pe o carte înclinată care corpuri <strong>se rostogolesc</strong> (mingea, tubul) și care <strong>alunecă</strong> (cubul, cutia)!",
        "work_kicker": "Obiectele noastre de zi cu zi", "work_class": "5-6 ani · Forme 3D",
        "body_html": f"""
        <div class="grid-4">
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Cub</div>{solid_3d_svg("cub", 64)}<p class="desc">Zarul</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Sferă</div>{solid_3d_svg("sfera", 64)}<p class="desc">Mingea</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Cilindru</div>{solid_3d_svg("cilindru", 64)}<p class="desc">Paharul</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;"><div class="tag">Paralelipiped</div>{solid_3d_svg("cuboid", 64)}<p class="desc">Cutia</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Joc „Sacul misterios”", "custom_row": "<span>Pune o minge și un cub într-o pungă - copilul le pipăie fără să se uite și spune ce formă a atins!</span>"},
    },
    # p. 20
    {
        "subject": "mate", "layout": "kids", "tag": "Logică · Sortare",
        "title": "Sortare și comparații (mare/mic, lung/scurt)",
        "rule_label": "Ordine și observație",
        "rule": "Putem ordona 3-5 obiecte de la cel mai <strong>mic la cel mai mare</strong> (sau invers) și le putem grupa după <strong>culoare, formă sau mărime</strong>.",
        "tip": "Când compari 3 creioane ca lungime, așază-le cu <strong>un capăt la același nivel</strong>!",
        "work_kicker": "Cum ordonăm și comparăm", "work_class": "5-6 ani · Măsurări",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.8mm 1.4mm;">
            <div class="tag">Lungime</div>
            {compare_lengths_svg()}
            <p class="desc" style="margin-top:0.8mm;">scurt → mijlociu → lung</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.4mm;">
            <div class="tag">Greutate</div>
            {feather_stone_scale_svg()}
            <p class="desc" style="margin-top:0.8mm;">pană (ușor) vs. piatră (greu)</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.4mm;">
            <div class="tag">Cantitate</div>
            {three_glasses_svg()}
            <p class="desc" style="margin-top:0.8mm;">gol → jumătate → plin</p>
          </div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Joc rapid", "custom_row": "<span>Ordonează 4 creioane de la cel mai scurt la cel mai lung în 10 secunde!</span>"},
    },
    # p. 21
    {
        "subject": "mate", "layout": "kids", "tag": "Banii · Joacă",
        "title": "De-a magazinul: primele bancnote (1, 5, 10 lei)",
        "rule_label": "Primele noțiuni despre bani",
        "rule": "La magazin plătim cu <strong>lei</strong>. Ne uităm la <strong>cifra scrisă pe bancnotă</strong>: 1 leu, 5 lei sau 10 lei!",
        "tip": "Jucați-vă „De-a magazinul” acasă: pune etichete de 2 lei, 3 lei, 5 lei pe 3 jucării și plătiți cu bancnote de joc!",
        "work_kicker": "Cele 3 bancnote prietenoase", "work_class": "5-6 ani · Banii",
        "body_html": f"""
        <div class="box-card" style="padding:2mm 2.2mm;">
          <div class="tag">Bancnote și monede pe care le vezi la magazin</div>
          {banknotes_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center;"><div class="tag">1 leu</div><p class="desc">Cea mai mică bancnotă</p></div>
          <div class="box-card" style="text-align:center;"><div class="tag">5 lei</div><p class="desc">Cât 5 bancnote de 1 leu</p></div>
          <div class="box-card" style="text-align:center;"><div class="tag">10 lei</div><p class="desc">5 lei + 5 lei = 10 lei</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Întrebare la magazin", "custom_row": "<span>„Un măr costă 2 lei și o banană 3 lei. Cât plătim în total?” (2 + 3 = 5 lei!).</span>"},
    },
    # p. 22
    {
        "subject": "mate", "layout": "kids", "tag": "Logică · Simetrie",
        "title": "Simetria în oglindă (fluturele și frunza)",
        "rule_label": "Joc vizual",
        "rule": "Un desen este <strong>simetric</strong> când partea stângă și partea dreaptă sunt <strong>identice ca într-o oglindă</strong>!",
        "tip": "Îndoaie o foaie pe jumătate, picură puțină acuarelă pe o parte și apasă - când o deschizi, obții un fluture perfect simetric!",
        "work_kicker": "Exemple de simetrie din natură", "work_class": "5-6 ani · Simetrie",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="tag">Fluturele</div>{symmetry_art_svg("butterfly")}<p class="desc">Stânga = Dreapta</p></div>
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="tag">Inima</div>{symmetry_art_svg("heart")}<p class="desc">Două jumătăți egale</p></div>
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="tag">Frunza</div>{symmetry_art_svg("leaf")}<p class="desc">Nervura = oglinda</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Joc în oglindă", "custom_row": "<span>Pune o oglindă mică pe jumătatea unui desen și vezi cum se completează singur!</span>"},
    },
    # p. 23
    {
        "subject": "mate", "layout": "kids", "tag": "Logică · Labirint & Grile",
        "title": "Găsește intrusul și potrivește perechea",
        "rule_label": "Gândire logică",
        "rule": "Când ai 4 obiecte și 3 dintre ele au ceva în comun, cel care <strong>nu respectă regula</strong> este <strong>intrusul</strong>!",
        "tip": "Cere-i mereu copilului să spună <strong>DE CE</strong> a ales intrusul - explicația lui antrenează gândirea și vorbirea!",
        "work_kicker": "3 minighicitori de logică", "work_class": "5-6 ani · Logică",
        "body_html": f"""
        <div style="display:flex; flex-direction:column; gap:2.2mm;">
          <div class="box-card" style="display:grid; grid-template-columns: repeat(4, 1fr); align-items:center; justify-items:center; padding:2mm;">
            <div>{icon_svg("apple", 32)}</div><div>{icon_svg("carrot", 32)}</div><div>{icon_svg("pear", 32)}</div><div>{icon_svg("banana", 32)}</div>
          </div>
          <div class="box-card" style="display:grid; grid-template-columns: repeat(4, 1fr); align-items:center; justify-items:center; padding:2mm;">
            <div>{icon_svg("dog", 32)}</div><div>{icon_svg("cat", 32)}</div><div>{icon_svg("fish", 32)}</div><div>{icon_svg("bear", 32)}</div>
          </div>
          <div class="box-card" style="display:grid; grid-template-columns: repeat(4, 1fr); align-items:center; justify-items:center; padding:2mm;">
            <div>{icon_svg("plane", 32)}</div><div>{icon_svg("car", 32)}</div><div>{icon_svg("bus", 32)}</div><div>{icon_svg("bike", 32)}</div>
          </div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Inventați 1 intrus pe zi!", "custom_row": "<span>La masă sau în mașină, spune 4 cuvinte și lasă copilul să descopere intrusul - apoi schimbați rolurile!</span>"},
    },
]

RO_PAGES = [
    # p. 24
    {
        "subject": "romana", "layout": "kids", "tag": "Sunete · Vocale",
        "title": "Vocalele: sunetele pe care le cântăm",
        "rule_label": "Joc de voce",
        "rule": "<strong>A, E, I, O, U, Ă, Î</strong> sunt vocalele. Le recunoști ușor pentru că le poți cânta prelung: <em>aaaa, eeee, oooo</em>!",
        "tip": "Cântați împreună vocalele cu voce de urs (groasă) și cu voce de șoricel (subțire)!",
        "work_kicker": "Vocalele cu exemple prietenoase", "work_class": "5-6 ani · Sunete",
        "body_html": f"""
        <div class="grid-4">
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:15pt; color:var(--ro);">A</div>{icon_svg("bee", 30)}<p class="desc">Albină</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:15pt; color:var(--ro);">E</div>{icon_svg("elephant", 30)}<p class="desc">Elefant</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:15pt; color:var(--ro);">I</div>{icon_svg("heart", 30)}<p class="desc">Inimă</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:15pt; color:var(--ro);">O</div>{icon_svg("glasses", 30)}<p class="desc">Ochelari</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:15pt; color:var(--ro);">U</div>{icon_svg("bear", 30)}<p class="desc">Urs</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:15pt; color:var(--ro);">Ă</div>{icon_svg("apple", 30)}<p class="desc">Măr</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm; grid-column:span 2; display:flex; align-items:center; justify-content:center; gap:3mm;">{icon_svg("star", 30)}<div><div class="big" style="font-size:14pt; color:var(--ro);">Î / Â</div><p class="desc">Înger · Pâine</p></div></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Joc de 30 de secunde", "custom_row": "<span>„Spune un animal care începe cu A, unul cu E și unul cu U!”</span>"},
    },
    # p. 25
    {
        "subject": "romana", "layout": "kids", "tag": "Litere · Alfabet",
        "title": "Literele mari de tipar (A - Z)",
        "rule_label": "Fiecare literă = un sunet",
        "rule": "La 5-6 ani e suficient să recunoaștem treptat <strong>literele mari de tipar</strong> și să rostim <strong>sunetul</strong> lor scurt (<em>mmm, sss, rrr</em>), nu numele (<em>em, es, er</em>)!",
        "tip": "Începeți cu literele din <strong>numele copilului</strong> și ale celor din familie - le reține cel mai repede!",
        "work_kicker": "Harta literelor mari de tipar", "work_class": "5-6 ani · Litere",
        "body_html": """
        <div class="box-card" style="text-align:center; padding:3.5mm 3mm;">
          <div style="font-family:Fraunces,serif; font-size:15.5pt; font-weight:600; line-height:1.8; letter-spacing:0.1em; color:var(--ink);">
            A <span class="v">Ă Â</span> B C D E F G H I <span class="v">Î</span><br>
            J K L M N O P Q R S <span class="v">Ș</span><br>
            T <span class="v">Ț</span> U V W X Y Z
          </div>
          <p class="desc" style="margin-top:2.2mm; padding-top:1.8mm; border-top:0.6pt solid var(--line);">
            <strong style="color:var(--ro);">Cu roz (Ă, Â, Î, Ș, Ț):</strong> cele 5 litere cu semne speciale ale limbii române!
          </p>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Joc pe stradă", "custom_row": "<span>Când vă plimbați, căutați „litera zilei” pe panouri și pe numerele de mașină!</span>"},
    },
    # p. 26
    {
        "subject": "romana", "layout": "kids", "tag": "Sunete · Auz",
        "title": "Cu ce sunet începe cuvântul?",
        "rule_label": "Joc auditiv (fără caiet!)",
        "rule": "Rostește un cuvânt prelungind puțin primul sunet (<em>ssss-oare</em>, <em>mmmm-inge</em>) și întreabă copilul: <strong>„Ce sunet ai auzit la început?”</strong>",
        "tip": "Auzul fonematic la 5-6 ani este cea mai bună pregătire ca să învețe ușor să citească în clasa I!",
        "work_kicker": "Exemple ușoare de început", "work_class": "5-6 ani · Sunete",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="big" style="font-size:18pt; color:var(--ro);">S</div><div style="display:flex; justify-content:center; gap:2mm; margin:1mm 0;">{icon_svg("sun", 30)}{icon_svg("star", 30)}</div><p class="desc">soare · stea</p></div>
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="big" style="font-size:18pt; color:var(--mate);">M</div><div style="display:flex; justify-content:center; gap:2mm; margin:1mm 0;">{icon_svg("apple", 30)}{icon_svg("car", 30)}</div><p class="desc">măr · mașină</p></div>
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="big" style="font-size:18pt; color:var(--minte);">P</div><div style="display:flex; justify-content:center; gap:2mm; margin:1mm 0;">{icon_svg("cat", 30)}{icon_svg("tree", 30)}</div><p class="desc">pisică · pom</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Jocul „Valiza cu sunetul M”", "custom_row": "<span>„Plecăm în excursie și punem în valiză DOAR lucruri care încep cu M: măr, minge, mănuși...!”</span>"},
    },
    # p. 27
    {
        "subject": "romana", "layout": "kids", "tag": "Sunete · Silabe",
        "title": "Despărțirea în silabe (din palme!)",
        "rule_label": "Joc de ritm",
        "rule": "Spuneți cuvântul rar și <strong>bateți din palme</strong> la fiecare bucată: <em>ca-să</em> (2 bătăi), <em>ma-și-nă</em> (3 bătăi), <em>urs</em> (1 bătaie)!",
        "tip": "Puteți și să săriți ca broscuțele: 1 săritură pentru fiecare silabă!",
        "work_kicker": "1, 2 și 3 bătăi din palme", "work_class": "5-6 ani · Silabe",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:2mm 1.5mm;">
            <div class="tag">1 bătaie</div>
            <div style="margin:1.5mm 0;">{icon_svg("bear", 28)}</div>
            <div style="display:flex; justify-content:center; gap:2mm; font-weight:800; font-size:10.5pt; color:var(--ink);">
              <div><div>urs</div><div>{clap_svg(22)}</div></div>
            </div>
            <p class="desc" style="margin-top:1mm;">la fel: nor · rac</p>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm 1.5mm;">
            <div class="tag">2 bătăi</div>
            <div style="margin:1.5mm 0;">{icon_svg("house", 28)}</div>
            <div style="display:flex; justify-content:center; gap:3mm; font-weight:800; font-size:10.5pt; color:var(--ink);">
              <div><div>ca</div><div>{clap_svg(22)}</div></div>
              <div><div>să</div><div>{clap_svg(22)}</div></div>
            </div>
            <p class="desc" style="margin-top:1mm;">la fel: lu-nă · pe-ște</p>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm 1.5mm;">
            <div class="tag">3 bătăi</div>
            <div style="margin:1.5mm 0;">{icon_svg("bee", 28)}</div>
            <div style="display:flex; justify-content:center; gap:2.2mm; font-weight:800; font-size:10.5pt; color:var(--ink);">
              <div><div>al</div><div>{clap_svg(20)}</div></div>
              <div><div>bi</div><div>{clap_svg(20)}</div></div>
              <div><div>nă</div><div>{clap_svg(20)}</div></div>
            </div>
            <p class="desc" style="margin-top:1mm;">la fel: bu-ni-că</p>
          </div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Provocare amuzantă", "custom_row": "<span>Câte bătăi din palme are numele tău? Dar numele mamei și al tatei?</span>"},
    },
    # p. 28
    {
        "subject": "romana", "layout": "kids", "tag": "Sunete · Rime",
        "title": "Rime amuzante (cuvinte care sună la fel)",
        "rule_label": "Joc pentru ureche",
        "rule": "Două cuvinte <strong>rimează</strong> când au același sfârșit (<em>soare - floare, pisică - furnică, casă - masă</em>)!",
        "tip": "Inventați rime haioase, chiar și cu cuvinte născocite - copilul râde și își antrenează urechea pentru citit!",
        "work_kicker": "Perechi care rimează", "work_class": "5-6 ani · Rime",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:2mm;"><div style="display:flex; justify-content:center; align-items:center; gap:1.5mm;">{icon_svg("sun", 28)}<span>↔</span>{icon_svg("flower", 28)}</div><p class="desc" style="margin-top:1.2mm;"><strong>soare ↔ floare</strong></p></div>
          <div class="box-card" style="text-align:center; padding:2mm;"><div style="display:flex; justify-content:center; align-items:center; gap:1.5mm;">{icon_svg("house", 28)}<span>↔</span>{icon_svg("apple", 28)}</div><p class="desc" style="margin-top:1.2mm;"><strong>casă ↔ masă</strong></p></div>
          <div class="box-card" style="text-align:center; padding:2mm;"><div style="display:flex; justify-content:center; align-items:center; gap:1.5mm;">{icon_svg("bear", 28)}<span>↔</span>{icon_svg("star", 28)}</div><p class="desc" style="margin-top:1.2mm;"><strong>urs ↔ concurs</strong></p></div>
        </div>
        <div class="box-card" style="text-align:center; padding:1.6mm;"><p class="desc"><strong>pisică ↔ furnică</strong> · <strong>carte ↔ departe</strong> · <strong>stea ↔ nea</strong></p></div>
        """,
        "trap": {"kind": "challenge", "head": "Completează rima!", "custom_row": "<span>„Pe o frunză stă o ... (furnică / pisică)!” · „Sus pe cer e un ... (nor / cocor)!”</span>"},
    },
    # p. 29
    {
        "subject": "romana", "layout": "kids", "tag": "Vocabular · Opuse",
        "title": "Cuvinte opuse (jocul „Spune invers!”)",
        "rule_label": "Vocabular prin joacă",
        "rule": "Un joc super simplu oriunde ați fi: tu spui un cuvânt, copilul spune <strong>exact opusul lui</strong>!",
        "tip": "Când se descurcă ușor cu cuvinte simple (mare/mic), treceți la acțiuni (<em>urcă/coboară, deschide/închide</em>)!",
        "work_kicker": "8 perechi de bază", "work_class": "5-6 ani · Vocabular",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.6mm 1.2mm;">{opposite_pair_svg("mare_mic")}<p class="desc"><strong>mare ↔ mic</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm 1.2mm;">{opposite_pair_svg("zi_noapte")}<p class="desc"><strong>zi ↔ noapte</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm 1.2mm;">{opposite_pair_svg("vesel_trist")}<p class="desc"><strong>vesel ↔ trist</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm 1.2mm;">{opposite_pair_svg("plin_gol")}<p class="desc"><strong>plin ↔ gol</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm 1.2mm;">{opposite_pair_svg("cald_rece")}<p class="desc"><strong>cald ↔ rece</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm 1.2mm;">{opposite_pair_svg("repede_incet")}<p class="desc"><strong>repede ↔ încet</strong></p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Schimbați rolurile!", "custom_row": "<span>Lasă copilul să-ți dea el cuvinte și să te verifice - copiii adoră să fie „profesorul”!</span>"},
    },
    # p. 30
    {
        "subject": "romana", "layout": "kids", "tag": "Vorbire · Povești",
        "title": "Povestirea în 3 pași (Întâi → Apoi → La final)",
        "rule_label": "Vorbire clară și ordonată",
        "rule": "Ajută-l pe copil să spună ce a făcut la grădiniță sau o poveste, în <strong>3 pași simpli</strong>: <strong>1) Întâi... 2) Apoi... 3) La final...</strong>",
        "tip": "În loc de „Cum a fost la grădi?” (răspuns: „Bine”), întreabă: <em>„Care a fost cel mai amuzant lucru de azi?”</em>",
        "work_kicker": "Scheletul unei povestiri clare", "work_class": "5-6 ani · Vorbire",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">1. Întâi...</div><p class="desc">Cine era acolo și unde a început totul?</p></div>
          <div class="box-card"><div class="tag">2. Apoi...</div><p class="desc">Ce s-a întâmplat interesant sau neașteptat?</p></div>
          <div class="box-card"><div class="tag">3. La final...</div><p class="desc">Cum s-a terminat povestea?</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Joc „Povestea în doi”", "custom_row": "<span>Tu spui o propoziție („Într-o zi, un arici a găsit o cheie...”), iar copilul spune ce urmează!</span>"},
    },
    # p. 31
    {
        "subject": "romana", "layout": "kids", "tag": "Scriere · Mână",
        "title": "Încălzirea mâinii (linii, valuri, cercuri)",
        "rule_label": "Pregătire pentru scris",
        "rule": "Înainte de litere, degetele mici au nevoie de joacă: <strong>plastilină, decupat, înșirat mărgele</strong> și <strong>semne grafice mari</strong> (linii, valuri, zigzaguri, cercuri).",
        "tip": "<strong>2 minute de plastilină</strong> antrenează mușchii degetelor mai bine decât o pagină de bastonașe obositoare!",
        "work_kicker": "Cele 4 trasee de încălzire", "work_class": "5-6 ani · Motricitate",
        "body_html": f"""
        <div class="grid-2">
          <div class="box-card" style="padding:1.8mm;"><div class="tag">1. Ploaia (linii)</div>{tracing_card_svg("rain")}</div>
          <div class="box-card" style="padding:1.8mm;"><div class="tag">2. Munții (zigzag)</div>{tracing_card_svg("mountains")}</div>
          <div class="box-card" style="padding:1.8mm;"><div class="tag">3. Valurile mării</div>{tracing_card_svg("waves")}</div>
          <div class="box-card" style="padding:1.8mm;"><div class="tag">4. Baloane (cercuri)</div>{tracing_card_svg("balloons")}</div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Sfat util", "custom_row": "<span>Desenați traseele mari cu degetul în aer sau pe spate înainte de a le face pe foaie!</span>"},
    },
    # p. 32
    {
        "subject": "romana", "layout": "kids", "tag": "Comunicare · Politețe",
        "title": "Cuvintele magice și ascultatul",
        "rule_label": "Bunele maniere la 5-6 ani",
        "rule": "4 formule care îl ajută pe copil să se integreze ușor la școală: <strong>Bună ziua</strong>, <strong>Te rog</strong>, <strong>Mulțumesc</strong> și <strong>Îmi pare rău</strong>.",
        "tip": "Învățăm și regula <strong>„Aștept să termine celălalt”</strong>: când vrei să spui ceva, pui mâna ușor pe brațul mamei fără să întrerupi!",
        "work_kicker": "Cele 4 cuvinte magice", "work_class": "5-6 ani · Comunicare",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Salutul</div><div class="ex">Bună dimineața! · Bună ziua!</div></div>
          <div class="box-card"><div class="tag">Cererea</div><div class="ex">Te rog frumos, mă ajuți?</div></div>
          <div class="box-card"><div class="tag">Recunoștința</div><div class="ex">Mulțumesc! · Cu plăcere!</div></div>
          <div class="box-card"><div class="tag">Scuza</div><div class="ex">Îmi pare rău, n-am vrut!</div></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Puterea exemplului", "custom_row": "<span>Copiii de 5-6 ani imită exact tonul pe care îl aud acasă - un „mulțumesc” cald prinde imediat!</span>"},
    },
    # p. 33
    {
        "subject": "romana", "layout": "kids", "tag": "Lectură · Povești",
        "title": "Ritualul de seară: 10 minute de poveste",
        "rule_label": "Cel mai bun cadou înainte de școală",
        "rule": "<strong>10 minute de citit cu voce tare seara</strong> îi dublează copilului vocabularul și îi dezvoltă atenția și imaginația fără niciun efort!",
        "tip": "Treci din când în când cu degetul pe sub cuvintele mari - copilul va face singur legătura dintre vorbe și litere.",
        "work_kicker": "3 întrebări frumoase după poveste", "work_class": "5-6 ani · Lectură",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">1. Ce ți-a plăcut?</div><p class="desc">Îl ajută să își exprime emoțiile și preferințele.</p></div>
          <div class="box-card"><div class="tag">2. Ce ai fi făcut tu?</div><p class="desc">Îi antrenează imaginația și gândirea critică.</p></div>
          <div class="box-card"><div class="tag">3. Ce crezi că urmează?</div><p class="desc">Oprește-te înainte de final și lasă-l să inventeze sfârșitul!</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Fără ecrane cu 30 min înainte de somn", "custom_row": "<span>O carte cu poze liniștește creierul înainte de culcare și ajută la un somn odihnitor.</span>"},
    },
]

MINTE_PAGES = [
    # p. 34
    {
        "subject": "minte", "layout": "kids", "tag": "Atenție · Memorie",
        "title": "Jocuri de 1 minut pentru memoria vizuală",
        "rule_label": "Creierul ca un aparat foto",
        "rule": "La 5-6 ani, memoria vizuală se antrenează prin <strong>jocuri scurte și vesele</strong> - fără fișe plictisitoare!",
        "tip": "Începeți cu <strong>3 obiecte</strong>; când devine ușor, treceți la <strong>4 sau 5 obiecte</strong>!",
        "work_kicker": "3 jocuri preferate de copii", "work_class": "5-6 ani · Memorie",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">1. Ce a dispărut?</div><p class="desc">Pune 4 obiecte pe masă (10 s). Copilul închide ochii, iei unul - ghicește care lipsește!</p></div>
          <div class="box-card"><div class="tag">2. Cumpărături în gând</div><p class="desc">„Merg la piață și iau mere.” Al doilea repetă și adaugă un fruct nou!</p></div>
          <div class="box-card"><div class="tag">3. Poza din cameră</div><p class="desc">Privește o pagină cu poze 10 s, închide cartea și spune 3 lucruri pe care le-a văzut!</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Secretul reușitei", "custom_row": "<span>Opriți jocul cât încă e distractiv (2-3 minute) - așa copilul îl va cere singur mâine!</span>"},
    },
    # p. 35
    {
        "subject": "minte", "layout": "kids", "tag": "Atenție · Răbdare",
        "title": "Jocuri de atenție și răbdare",
        "rule_label": "Antrenamentul autocontrolului",
        "rule": "Răbdarea și atenția se antrenează ca un mușchi, prin jocuri de tip <strong>„Stop / Pornește”</strong>!",
        "tip": "Jocul „Statuile muzicale” (dansezi cât merge muzica, îngheți când se oprește) e cel mai bun antrenament de autocontrol!",
        "work_kicker": "3 jocuri de 60 de secunde", "work_class": "5-6 ani · Atenție",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">1. Statuile</div><p class="desc">Când părintele bate o dată din palme, copilul „îngheață” 5 secunde ca o statuie!</p></div>
          <div class="box-card"><div class="tag">2. Detectivul</div><p class="desc">„Găsește 4 lucruri albastre în cameră fără să alergi!” (observație calmă).</p></div>
          <div class="box-card"><div class="tag">3. Fă invers</div><p class="desc">Eu ridic mâinile → tu le lași jos; eu stau jos → tu te ridici!</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Durata potrivită la 5-6 ani", "custom_row": "<span>Un copil de 5-6 ani se poate concentra intens 10-12 minute - după aceea are nevoie de o pauză scurtă de mișcare.</span>"},
    },
    # p. 36
    {
        "subject": "minte", "layout": "kids", "tag": "Obiceiuri · Creion",
        "title": "Priza creionului și postura la masă",
        "rule_label": "Mâna relaxată",
        "rule": "Creionul stă ușor între <strong>degetul mare și arătător</strong>, sprijinit pe mijlociu (ca un cioc de pasăre). Cealaltă mână <strong>ține foaia</strong>!",
        "tip": "Un creion gros triunghiular face priza corectă mult mai ușoară pentru degetele copiilor de 5-6 ani.",
        "work_kicker": "3 verificări rapide", "work_class": "5-6 ani · Scriere",
        "body_html": """
        <div class="step-list">
          <div class="step-item"><div class="step-dot">1</div><p><strong>„Ciocul de pasăre”:</strong> degetul mare și arătătorul prind creionul relaxat (nu în pumn!).</p></div>
          <div class="step-item"><div class="step-dot">2</div><p><strong>Mâna de ajutor:</strong> cealaltă mână stă pe foaie ca să nu se miște desenul.</p></div>
          <div class="step-item"><div class="step-dot">3</div><p><strong>Spatele drept, capul sus</strong> - nu lipim nasul de foaie!</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Exercițiu de 10 secunde", "custom_row": "<span>Dacă degetele se încordează, cântați 10 secunde „la pian” pe masă ca să se relaxeze!</span>"},
    },
    # p. 37
    {
        "subject": "minte", "layout": "kids", "tag": "Obiceiuri · Calm",
        "title": "Respirația „Floare și lumânare”",
        "rule_label": "Calm în 20 de secunde",
        "rule": "Când copilul e agitat, supărat sau grăbit, faceți împreună de 3 ori respirația <strong>„Miroși o floare → Sufli într-o lumânare”</strong>!",
        "tip": "<strong>Pe nas</strong> (miroși încet o floare) → <strong>Pe gură</strong> (sufli ușor, lung, într-o lumânare ca să nu o stingi brusc).",
        "work_kicker": "Cei 3 pași simpli", "work_class": "5-6 ani · Emoții",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="tag">1. Miroși floarea</div>{icon_svg("flower", 44)}<p class="desc" style="margin-top:1mm;">Tragi aer ușor pe nas (1, 2, 3)</p></div>
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="tag">2. Mică pauză</div>{icon_svg("cloud", 44)}<p class="desc" style="margin-top:1mm;">Ții aerul 1 secundă, umerii jos</p></div>
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="tag">3. Sufli în lumânare</div>{icon_svg("candle", 44)}<p class="desc" style="margin-top:1mm;">Sufli încet și lung pe gură!</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Când o folosiți?", "custom_row": "<span>Înainte de o activitate de concentrare, înainte de somn sau când apare frustrarea la un exercițiu.</span>"},
    },
    # p. 38
    {
        "subject": "minte", "layout": "kids", "tag": "Obiceiuri · Rutină",
        "title": "Micul independent (ce pot face singur la 5-6 ani)",
        "rule_label": "Încredere în sine",
        "rule": "Un copil care știe să facă singur lucruri mici acasă merge la școală <strong>curajos și sigur pe el</strong>!",
        "tip": "Lasă-l să încerce singur 1 minut înainte să intervii - fiecare reușită mică îi crește încrederea!",
        "work_kicker": "6 lucruri de „copil mare”", "work_class": "5-6 ani · Independență",
        "body_html": """
        <div class="grid-2">
          <div class="check-item"><div class="chk-box"></div><span>Îmi strâng creioanele și jucăriile după ce termin.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>Îmi pregătesc singur rucsacul cu sticla de apă.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>Ascult cerința până la capăt înainte să încep.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>Încerc încă o dată dacă am greșit - greșeala mă ajută să învăț!</span></div>
          <div class="check-item"><div class="chk-box"></div><span>Cer ajutor politicos: „Te rog, îmi arăți cum?”</span></div>
          <div class="check-item"><div class="chk-box"></div><span>Mă spăl pe mâini și păstrez cărțile curate.</span></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Sfat de aur pentru părinți", "custom_row": "<span>Laudă efortul („Ai avut răbdare să termini!”), nu perfecțiunea.</span>"},
    },
    # p. 39
    {
        "subject": "minte", "layout": "kids", "tag": "Progres · 5-6 ani",
        "title": "Harta micului explorator (5-6 ani)",
        "rule_label": "Bifează fiecare victorie!",
        "rule": "De fiecare dată când copilul stăpânește un joc sau o noțiune din ghid, puneți împreună o <strong>bifă sau o steluță</strong> în căsuță!",
        "tip": "Fără grabă și fără comparații - fiecare copil are ritmul lui!",
        "work_kicker": "Cele 8 etape spre clasa pregătitoare", "work_class": "5-6 ani · Progres",
        "body_html": """
        <div class="grid-2">
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Recunosc și număr ușor până la 10 (și 20)</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Recunosc vocalele și primele litere mari</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Știu prietenii lui 5 și 10 și primele adunări/scăderi</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Aud primul sunet și bat din palme pe silabe</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Citesc ceasul (ora fixă și jumătate) și știu zilele</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Găsesc rime, cuvinte opuse și povestesc în 3 pași</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Recunosc formele 2D/3D, tiparele și direcțiile</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--minte);"></div><span>Țin creionul corect și mă joc atent 10 minute</span></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Când bifezi toate cele 8 căsuțe...", "custom_row": "<span>Ești pregătit cu zâmbetul pe buze pentru <strong>clasa pregătitoare</strong>! Bravo, micule explorator!</span>"},
    },
]

TOC_MATE = [
    ("Cifrele 0-5, 6-10 și cantitatea dintr-o privire", "4-6"),
    ("Mulțimi, perechi 1 la 1 și comparare (<, >, =)", "7-8"),
    ("Vecinii numerelor și numeralul ordinal (1-10)", "9-10"),
    ("Prietenii lui 5 și 10, adunări, scăderi, 11-20", "11-14"),
    ("Ceasul complet (cadran, fix, :30, :15/:45) + zile", "15-19"),
    ("Poziții spațiale și tipare logice („Ce urmează?”)", "20-21"),
    ("Forme 2D, corpuri 3D, sortare, bani, simetrie, logică", "22-27"),
]
TOC_RO = [
    ("Vocalele și literele mari de tipar (A-Z)", "28-29"),
    ("Primul sunet și despărțirea în silabe (din palme)", "30-31"),
    ("Rime amuzante și cuvinte opuse", "32-33"),
    ("Povestirea în 3 pași și încălzirea mâinii", "34-35"),
    ("Cuvintele magice și ritualul de seară", "36-37"),
]
TOC_MINTE = [
    ("Jocuri de 1 minut: memorie vizuală și atenție", "38-39"),
    ("Priza creionului și respirația „Floare și lumânare”", "40-41"),
    ("Micul independent și harta exploratorului", "42-43"),
]

from cinci_sase_val4 import add_val4
add_val4(MATE_PAGES + RO_PAGES + MINTE_PAGES)

if __name__ == "__main__":
    build_grade(
        slug="5_6_ani_ro",
        pdf_name="Memorator-5-6-ani-Grupa-Mare-RO-SmartyClub.pdf",
        grade_roman="5-6",
        grade_title="5-6 ani · Grupa Mare",
        active_chip="5-6 ani",
        subtitle="Ghid vizual de joacă și pregătire pentru școală: numere 0-20, ceasul, forme, tipare, primele litere și jocuri de 1 minut pentru părinte și copil.",
        age_note="La 5-6 ani, copilul învață exclusiv prin joacă și din imagini - fiecare pagină are un joc de 1 minut pentru tine și copil.",
        mate_pages=MATE_PAGES,
        ro_pages=RO_PAGES,
        minte_pages=MINTE_PAGES,
        toc_mate=TOC_MATE,
        toc_ro=TOC_RO,
        toc_minte=TOC_MINTE,
    )
