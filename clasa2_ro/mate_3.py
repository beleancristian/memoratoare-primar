"""Partea I - Matematica (p. 34-41): Fractii, geometrie 2D/3D, masurari, timp, bani."""
from visuals_svg import (
    fraction_pie_svg, friendly_2d_svg, solid_3d_svg, ruler_cm_svg,
    balance_scale_svg, seasons_wheel_svg, banknotes_svg,
    CYAN, ROSE, LAV, HONEY, MINT
)
from clock_svg import clock_svg, digital_pill
from visuals_svg import order_of_ops_stairs_svg

PAGES = [
    # p. 34 - Fractii
    {
        "num": 34,
        "subject": "mate",
        "tag": "Matematică · Fracții",
        "title": "Fracții: jumătate (1/2) și sfert (1/4)",
        "rule": "O fracție arată <strong>părți egale</strong> dintr-un întreg. <strong>Jumătatea (doimea)</strong> = împărțit la <strong>2</strong>. <strong>Sfertul (pătrimea)</strong> = împărțit la <strong>4</strong>.",
        "tip": "Numărul de jos îți spune în <strong>câte părți egale</strong> ai tăiat întregul; cel de sus arată <strong>câte părți ai luat</strong>.",
        "work_kicker": "Cum arată vizual jumătatea și sfertul",
        "work_class": "Clasa a II-a · Fracții",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:2mm;">
            <div class="tag">Întregul (1)</div>
            {fraction_pie_svg(1, 1, size=62, fill="#D2EEFA")}
            <p class="desc" style="margin-top:1mm;"><strong>2/2</strong> sau <strong>4/4</strong> = 1 întreg</p>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm;">
            <div class="tag">Jumătate (1/2)</div>
            {fraction_pie_svg(1, 2, size=62, fill=CYAN)}
            <p class="desc" style="margin-top:1mm;">Împarți la 2 (12 : 2 = <strong>6</strong>)</p>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm;">
            <div class="tag">Sfert (1/4)</div>
            {fraction_pie_svg(1, 4, size=62, fill=LAV)}
            <p class="desc" style="margin-top:1mm;">Împarți la 4 (12 : 4 = <strong>3</strong>)</p>
          </div>
        </div>
        <div class="box-card" style="display:flex; align-items:center; justify-content:center; gap:3.5mm; padding:1.8mm 3mm;">
          {fraction_pie_svg(1, 2, size=36, fill=ROSE)}
          <span style="font-family:Fraunces,serif; font-size:12pt; font-weight:700; color:var(--ink);">1/2 = 2/4</span>
          {fraction_pie_svg(2, 4, size=36, fill=ROSE)}
          <span class="desc"><strong>Fracții echivalente:</strong> 2 sferturi fac exact 1 jumătate!</span>
        </div>
        """,
        "trap": {
            "no": "1/4 este mai mare decât 1/2 (pentru că 4 > 2)",
            "yes": "1/2 > 1/4 (o jumătate de pizza e mai mare decât un sfert!)",
            "note": "Cu cât împarți aceeași pizza la mai mulți copii, cu atât felia devine mai mică.",
        },
    },
    # p. 35 - Figuri plane (2D)
    {
        "num": 35,
        "subject": "mate",
        "tag": "Matematică · Geometrie",
        "title": "Figuri plane (2D)",
        "rule": "Figurile plane sunt „desenate pe foaie” (au doar lungime și lățime). Le recunoști după numărul de <strong>laturi</strong> și <strong>vârfuri</strong>.",
        "tip": "<strong>Pătratul</strong> este un dreptunghi special care are toate cele 4 laturi egale.",
        "work_kicker": "Cele 4 figuri plane de bază",
        "work_class": "Clasa a II-a · Geometrie",
        "body_html": f"""
        <div class="grid-4">
          <div class="box-card" style="text-align:center; padding:2mm 1.5mm;">
            <div class="tag">Pătrat</div>
            {friendly_2d_svg("patrat", size=58)}
            <p class="desc" style="margin-top:1mm;"><strong>4 laturi egale</strong><br>4 vârfuri</p>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm 1.5mm;">
            <div class="tag">Dreptunghi</div>
            {friendly_2d_svg("dreptunghi", size=58)}
            <p class="desc" style="margin-top:1mm;"><strong>4 laturi</strong> (2 câte 2 egale), 4 vârfuri</p>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm 1.5mm;">
            <div class="tag">Triunghi</div>
            {friendly_2d_svg("triunghi", size=58)}
            <p class="desc" style="margin-top:1mm;"><strong>3 laturi</strong><br>3 vârfuri</p>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm 1.5mm;">
            <div class="tag">Cerc</div>
            {friendly_2d_svg("cerc", size=58)}
            <p class="desc" style="margin-top:1mm;"><strong>0 laturi drepte</strong><br>0 vârfuri</p>
          </div>
        </div>
        """,
        "trap": {
            "no": "Un pătrat rotit pe colț nu mai e pătrat",
            "yes": "Rămâne pătrat oricum îl rotești (are tot 4 laturi egale și colțuri drepte)",
            "note": "Nu te lua doar după poziția desenului pe pagină - verifică laturile și colțurile!",
        },
    },
    # NEW: Axa de simetrie (OMEN 3418)
    {
        "num": 37,
        "subject": "mate",
        "tag": "Matematică · Geometrie",
        "title": "Axa de simetrie",
        "rule": "<strong>Axa de simetrie</strong> este linia dreaptă care împarte o figură în <strong>două jumătăți identice</strong>: dacă îndoi foaia pe acea linie, cele două părți se suprapun perfect.",
        "tip": "Gândește-te la <strong>aripile unui fluture</strong> sau la o <strong>oglindă</strong> pusă pe mijloc: ce vezi în stânga se vede exact la fel și în dreapta.",
        "work_kicker": "Axe de simetrie la figuri plane simple",
        "work_class": "Clasa a II-a · Geometrie",
        "body_html": """
        <div class="grid-4">
          <div class="box-card" style="text-align:center;">
            <div class="tag">Pătrat</div>
            <svg viewBox="0 0 80 70" width="66" height="58" style="margin:1mm auto; display:block;">
              <rect x="15" y="10" width="50" height="50" fill="#EAF7FD" stroke="#2B9FD6" stroke-width="1.8"/>
              <line x1="40" y1="4" x2="40" y2="66" stroke="#D94C7A" stroke-width="1.4" stroke-dasharray="3 2"/>
              <line x1="9" y1="35" x2="71" y2="35" stroke="#D94C7A" stroke-width="1.4" stroke-dasharray="3 2"/>
              <line x1="11" y1="6" x2="69" y2="64" stroke="#7F5AC9" stroke-width="1.1" stroke-dasharray="2 2"/>
              <line x1="69" y1="6" x2="11" y2="64" stroke="#7F5AC9" stroke-width="1.1" stroke-dasharray="2 2"/>
            </svg>
            <p class="desc"><strong>4 axe</strong><br>de simetrie</p>
          </div>
          <div class="box-card" style="text-align:center;">
            <div class="tag">Dreptunghi</div>
            <svg viewBox="0 0 80 70" width="66" height="58" style="margin:1mm auto; display:block;">
              <rect x="8" y="16" width="64" height="38" fill="#FCEEF3" stroke="#D94C7A" stroke-width="1.8"/>
              <line x1="40" y1="9" x2="40" y2="61" stroke="#2B9FD6" stroke-width="1.5" stroke-dasharray="3 2"/>
              <line x1="2" y1="35" x2="78" y2="35" stroke="#2B9FD6" stroke-width="1.5" stroke-dasharray="3 2"/>
            </svg>
            <p class="desc"><strong>2 axe</strong><br>(pe mijloc)</p>
          </div>
          <div class="box-card" style="text-align:center;">
            <div class="tag">Triunghi (laturi egale)</div>
            <svg viewBox="0 0 80 70" width="66" height="58" style="margin:1mm auto; display:block;">
              <polygon points="40,10 70,60 10,60" fill="#F1ECFA" stroke="#7F5AC9" stroke-width="1.8"/>
              <line x1="40" y1="4" x2="40" y2="66" stroke="#D94C7A" stroke-width="1.5" stroke-dasharray="3 2"/>
            </svg>
            <p class="desc"><strong>1-3 axe</strong><br>(după formă)</p>
          </div>
          <div class="box-card" style="text-align:center;">
            <div class="tag">Cerc</div>
            <svg viewBox="0 0 80 70" width="66" height="58" style="margin:1mm auto; display:block;">
              <circle cx="40" cy="35" r="25" fill="#FEF3E2" stroke="#E59535" stroke-width="1.8"/>
              <line x1="40" y1="6" x2="40" y2="64" stroke="#D94C7A" stroke-width="1.2" stroke-dasharray="3 2"/>
              <line x1="11" y1="35" x2="69" y2="35" stroke="#D94C7A" stroke-width="1.2" stroke-dasharray="3 2"/>
              <line x1="19" y1="14" x2="61" y2="56" stroke="#7F5AC9" stroke-width="1" stroke-dasharray="2 2"/>
            </svg>
            <p class="desc"><strong>Oricâte axe</strong><br>prin centru</p>
          </div>
        </div>
        """,
        "trap": {
            "no": "Diagonala dreptunghiului este axă de simetrie",
            "yes": "Dreptunghiul are DOAR 2 axe (una orizontală și una verticală)",
            "note": "Încearcă cu o coală A4: dacă o îndoi pe diagonală, colțurile NU se suprapun!",
        },
    },
    # p. 36 - Corpuri geometrice (3D)
    {
        "num": 36,
        "subject": "mate",
        "tag": "Matematică · Geometrie",
        "title": "Corpuri geometrice (3D)",
        "rule": "Corpurile geometrice pot fi <strong>ținute în mână</strong> (au volum). Ele au <strong>fețe</strong>, <strong>muchii</strong> și <strong>vârfuri</strong>.",
        "tip": "Leagă fiecare corp de un obiect real: <strong>cub</strong> = zar, <strong>cuboid</strong> = cutie de pantofi, <strong>cilindru</strong> = pahar, <strong>con</strong> = cornet, <strong>sferă</strong> = minge.",
        "work_kicker": "Cele 5 corpuri 3D din clasa a II-a",
        "work_class": "Clasa a II-a · Geometrie",
        "body_html": f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">Cub (zar)</div>
            {solid_3d_svg("cub", size=78, labeled=True)}
            <p class="desc">6 fețe pătrate · 12 muchii · 8 vârfuri</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">Paralelipiped (cutie)</div>
            {solid_3d_svg("cuboid", size=78)}
            <p class="desc">6 fețe dreptunghiulare · 12 muchii</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">
            <div class="tag">Cilindru (pahar)</div>
            {solid_3d_svg("cilindru", size=78)}
            <p class="desc">2 fețe cerc + 1 față curbată</p>
          </div>
        </div>
        <div class="grid-2">
          <div class="box-card" style="display:flex; align-items:center; gap:2.5mm; padding:1.8mm 2.5mm;">
            <div style="flex-shrink:0;">{solid_3d_svg("con", size=50)}</div>
            <div><div class="tag">Con (cornet)</div><p class="desc">1 bază în formă de cerc, 1 vârf ascuțit.</p></div>
          </div>
          <div class="box-card" style="display:flex; align-items:center; gap:2.5mm; padding:1.8mm 2.5mm;">
            <div style="flex-shrink:0;">{solid_3d_svg("sfera", size=50)}</div>
            <div><div class="tag">Sferă (minge)</div><p class="desc">Se rostogolește ușor, 0 vârfuri, 0 fețe plane.</p></div>
          </div>
        </div>
        """,
        "trap": {
            "no": "Mingea este un cerc · Zarul este un pătrat",
            "yes": "Mingea este o SFERĂ · Zarul este un CUB",
            "note": "Cercul și pătratul sunt plate (pe foaie); sfera și cubul sunt corpuri (în 3D).",
        },
    },
    # p. 37 - Lungime si capacitate
    {
        "num": 37,
        "subject": "mate",
        "tag": "Matematică · Măsurări",
        "title": "Lungimea (m, cm) și capacitatea (l, ml)",
        "rule": "<strong>Lungimea</strong> se măsoară cu rigla sau metrul (<strong>1 m = 100 cm</strong>). <strong>Capacitatea</strong> (lichidele) se măsoară în litri (<strong>1 l = 1000 ml</strong>).",
        "tip": "Repere ușoare din viața de zi cu zi: lățimea unui deget ≈ <strong>1 cm</strong>; o sticlă mare de apă ≈ <strong>1 litru</strong>.",
        "work_kicker": "Unități, instrumente și transformări utile",
        "work_class": "Clasa a II-a · Măsurări",
        "body_html": f"""
        <div class="box-card" style="padding:2mm 2.5mm;">
          <div class="tag">Cum măsori corect cu rigla (aliniat exact la 0!)</div>
          {ruler_cm_svg(6)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="border-top:2pt solid var(--mate); padding:2mm 2.5mm;">
            <div class="tag">Lungimea (m, cm)</div>
            <div class="ex">1 m = 100 cm · 3 m = 300 cm</div>
          </div>
          <div class="box-card" style="border-top:2pt solid var(--minte); padding:2mm 2.5mm;">
            <div class="tag" style="color:var(--minte-dark);">Capacitatea (l, ml)</div>
            <div class="ex">1 l = 1000 ml · jumătate = 500 ml</div>
          </div>
        </div>
        """,
        "trap": {
            "no": "La riglă începi să măsori de la 1 cm",
            "yes": "Așezi capătul obiectului exact la gradația 0!",
            "note": "Dacă începi de la 1 în loc de 0, vei măsura cu 1 cm mai mult decât lungimea reală.",
        },
    },
    # p. 38 - Masa
    {
        "num": 38,
        "subject": "mate",
        "tag": "Matematică · Măsurări",
        "title": "Măsurarea masei (kg, g)",
        "rule": "Masa ne spune <strong>cât de greu</strong> este un corp. Unitatea principală este <strong>kilogramul (kg)</strong>, iar pentru obiecte ușoare folosim <strong>gramul (g)</strong>.",
        "tip": "<strong>1 kg = 1000 g</strong>. Un pachet de zahăr sau de făină are exact <strong>1 kg</strong>; un creion are cam <strong>10 g</strong>.",
        "work_kicker": "Cântarul și compararea maselor",
        "work_class": "Clasa a II-a · Măsurări",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2.5mm;">
          <div class="tag">Cum funcționează balanța (echilibru vs. mai greu)</div>
          {balance_scale_svg()}
        </div>
        <div class="box-card" style="padding:1.8mm 2.5mm;">
          <div class="tag">Transformări și repere utile</div>
          <p class="desc"><strong>1 kg = 1000 g</strong> · jumătate = 500 g · sfert = 250 g &nbsp;|&nbsp; În <strong>kg</strong>: pepene (6 kg) · În <strong>g</strong>: măr (150 g), ciocolată (100 g).</p>
        </div>
        """,
        "trap": {
            "no": "1 kg de fier e mai greu decât 1 kg de pene",
            "yes": "Au EXACT aceeași masă: ambele cântăresc 1 kg!",
            "note": "Nu te lăsa păcălit de mărime: un obiect mare și ușor (o pernă) poate cântări mai puțin decât o piatră mică.",
        },
    },
    # p. 39 - Timpul: ceasul
    {
        "num": 39,
        "subject": "mate",
        "tag": "Matematică · Timpul",
        "title": "Măsurarea timpului: ceasul",
        "rule": "Acul <strong>scurt</strong> arată <strong>ora</strong>. Acul <strong>lung</strong> arată <strong>minutele</strong> (fiecare cifră de pe cadran înseamnă 5 minute). <strong>1 oră = 60 de minute</strong>.",
        "tip": "Cele 4 repere ale acului lung: pe <strong>12</strong> = fix, pe <strong>3</strong> = și un sfert (:15), pe <strong>6</strong> = și jumătate (:30), pe <strong>9</strong> = fără un sfert (:45).",
        "work_kicker": "Cum citești cele 4 poziții-cheie",
        "work_class": "Clasa a II-a · Timpul",
        "body_html": f"""
        <div class="grid-4">
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;">
            <div class="tag">Ora fixă</div>
            {clock_svg(3, 0, size=74, highlight_nums=(3,), border_color=CYAN)}
            <div style="margin-top:1mm;">{digital_pill("03:00", CYAN)}</div>
            <p class="desc" style="margin-top:0.6mm;">ora 3 fix</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;">
            <div class="tag">Și un sfert</div>
            {clock_svg(3, 15, size=74, sector=(0, 90, "#EAF7FD"), highlight_nums=(3,), border_color=CYAN)}
            <div style="margin-top:1mm;">{digital_pill("03:15", CYAN)}</div>
            <p class="desc" style="margin-top:0.6mm;">3 și un sfert</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;">
            <div class="tag">Și jumătate</div>
            {clock_svg(3, 30, size=74, sector=(0, 180, "#FCEEF3"), highlight_nums=(3,), border_color=ROSE)}
            <div style="margin-top:1mm;">{digital_pill("03:30", ROSE)}</div>
            <p class="desc" style="margin-top:0.6mm;">3 și jumătate</p>
          </div>
          <div class="box-card" style="text-align:center; padding:1.8mm 1.2mm;">
            <div class="tag">Fără un sfert</div>
            {clock_svg(3, 45, size=74, sector=(270, 360, "#FEF3E2"), highlight_nums=(4,), border_color=HONEY)}
            <div style="margin-top:1mm;">{digital_pill("03:45", HONEY)}</div>
            <p class="desc" style="margin-top:0.6mm;">4 fără un sfert</p>
          </div>
        </div>
        <div class="box-card" style="text-align:center; padding:1.6mm 2.5mm;">
          <p class="desc"><strong>1 zi = 24 de ore</strong> · <strong>1 oră = 60 de minute</strong> · După ora 12:00 aduni 12 (ex.: 3 după-amiaza = <strong>15:00</strong>).</p>
        </div>
        """,
        "trap": {
            "no": "03:45 înseamnă „3 fără un sfert”",
            "yes": "03:45 înseamnă „4 fără un sfert” (mai sunt 15 min până la 4!)",
            "note": "La „fără un sfert”, spunem mereu ora care URMEAZĂ.",
        },
    },
    # p. 40 - Calendarul
    {
        "num": 40,
        "subject": "mate",
        "tag": "Matematică · Timpul",
        "title": "Calendarul: zile, săptămâni, luni, anotimpuri",
        "rule": "<strong>1 săptămână = 7 zile</strong> · <strong>1 an = 12 luni</strong> = <strong>4 anotimpuri</strong> = <strong>365 de zile</strong> (sau 366 în anul bisect, din 4 în 4 ani).",
        "tip": "<strong>Trucul cu pumnii:</strong> pe nodurile degetelor sunt lunile de <strong>31 de zile</strong>, iar în scobituri sunt lunile de <strong>30 de zile</strong> (februarie are 28 sau 29).",
        "work_kicker": "Lunile anului și numărul de zile",
        "work_class": "Clasa a II-a · Calendarul",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          {seasons_wheel_svg()}
        </div>
        <div class="box-card" style="padding:1.8mm 2.5mm;">
          <p class="desc"><strong>31 de zile (7 luni):</strong> ian., mar., mai, iul., aug., oct., dec. &nbsp;·&nbsp; <strong>30 de zile (4 luni):</strong> apr., iun., sept., nov. &nbsp;·&nbsp; <strong>Februarie:</strong> 28 (29 bisect).</p>
        </div>
        """,
        "trap": {
            "no": "Iulie are 31 de zile, deci august are 30",
            "yes": "Iulie ȘI august sunt două luni la rând cu câte 31 de zile!",
            "note": "La fel, și decembrie și ianuarie au amândouă câte 31 de zile.",
        },
    },
    # p. 41 - Banii
    {
        "num": 41,
        "subject": "mate",
        "tag": "Matematică · Banii",
        "title": "Banii: leul, banul, euro și restul",
        "rule": "Moneda României este <strong>leul (RON)</strong>. <strong>1 leu = 100 de bani</strong>. În multe țări din Europa se folosește <strong>euro (€)</strong> (1 euro = 100 de cenți).",
        "tip": "Când calculezi <strong>restul</strong> la magazin, scazi din suma pe care ai dat-o prețul lucrurilor cumpărate: <strong>Rest = Suma dată - Preț</strong>.",
        "work_kicker": "Monede, bancnote și un calcul de cumpărături",
        "work_class": "Clasa a II-a · Banii",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2.2mm;">
          <div class="tag">Bancnote și monede uzuale în România</div>
          {banknotes_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.8mm 2.4mm;">
            <div class="tag">Echivalențe rapide</div>
            <div class="ex">50 de bani + 50 de bani = <strong>1 leu</strong><br>10 lei + 10 lei = 20 de lei</div>
          </div>
          <div class="box-card" style="padding:1.8mm 2.4mm;">
            <div class="tag">Exemplu la librărie (plătești cu 50 lei)</div>
            <div class="ex">7 + 18 = 25 de lei → Rest: 50 - 25 = <strong>25 de lei</strong></div>
          </div>
        </div>
        """,
        "trap": {
            "no": "50 de bani + 50 de bani = 100 de lei",
            "yes": "50 de bani + 50 de bani = 100 de bani = 1 leu",
            "note": "Nu amesteca leii cu banii în aceeași adunare! 100 de bani fac doar 1 leu.",
        },
    },
    # NEW: Tabele si grafice cu bare (OMEN 3418 - Domeniul Date)
    {
        "num": 44,
        "subject": "mate",
        "tag": "Matematică · Date",
        "title": "Tabele simple și grafice cu bare",
        "rule": "Un <strong>tabel</strong> ordonează informațiile pe rânduri și coloane. Un <strong>grafic cu bare</strong> transformă numerele din tabel în coloane colorate, ca să vezi dintr-o privire cine are cel mai mult.",
        "tip": "Când citești un grafic, uită-te întâi la <strong>numerele de pe marginea stângă</strong> și vezi cât valorează fiecare liniuță (1, 2 sau 5).",
        "work_kicker": "Exemplu: Fructele preferate din clasa a II-a",
        "work_class": "Clasa a II-a · Date",
        "body_html": """
        <div class="grid-2" style="align-items:center;">
          <div class="box-card">
            <div class="tag">1. Tabelul cu date</div>
            <table class="info-table" style="margin-top:1.2mm;">
              <tr><th>Fruct</th><th style="text-align:center;">Număr copii</th></tr>
              <tr><td>Mere</td><td style="text-align:center;"><strong>8</strong></td></tr>
              <tr><td>Banane</td><td style="text-align:center;"><strong>10</strong></td></tr>
              <tr><td>Căpșuni</td><td style="text-align:center;"><strong>6</strong></td></tr>
              <tr><td><strong>Total copii</strong></td><td style="text-align:center;"><strong>24</strong></td></tr>
            </table>
          </div>
          <div class="box-card">
            <div class="tag">2. Graficul cu bare</div>
            <svg viewBox="0 0 180 98" width="100%" height="92" xmlns="http://www.w3.org/2000/svg">
              <!-- Grid lines -->
              <line x1="26" y1="14" x2="170" y2="14" stroke="#E5E1F0" stroke-width="1"/>
              <line x1="26" y1="32" x2="170" y2="32" stroke="#E5E1F0" stroke-width="1"/>
              <line x1="26" y1="50" x2="170" y2="50" stroke="#E5E1F0" stroke-width="1"/>
              <line x1="26" y1="68" x2="170" y2="68" stroke="#E5E1F0" stroke-width="1"/>
              <line x1="26" y1="80" x2="170" y2="80" stroke="#7B7694" stroke-width="1.3"/>
              <line x1="26" y1="10" x2="26" y2="80" stroke="#7B7694" stroke-width="1.3"/>
              <!-- Y labels -->
              <text x="21" y="17" text-anchor="end" font-family="Inter,sans-serif" font-size="8" fill="#7B7694">10</text>
              <text x="21" y="35" text-anchor="end" font-family="Inter,sans-serif" font-size="8" fill="#7B7694">8</text>
              <text x="21" y="53" text-anchor="end" font-family="Inter,sans-serif" font-size="8" fill="#7B7694">6</text>
              <text x="21" y="83" text-anchor="end" font-family="Inter,sans-serif" font-size="8" fill="#7B7694">0</text>
              <!-- Bars -->
              <rect x="40" y="32" width="28" height="48" rx="3" fill="#2B9FD6"/>
              <text x="54" y="28" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.5" font-weight="700" fill="#1B6F99">8</text>
              <text x="54" y="92" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" fill="#2C2847">Mere</text>
              <rect x="86" y="14" width="28" height="66" rx="3" fill="#D94C7A"/>
              <text x="100" y="10" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.5" font-weight="700" fill="#A62B54">10</text>
              <text x="100" y="92" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" fill="#2C2847">Banane</text>
              <rect x="132" y="50" width="28" height="30" rx="3" fill="#7F5AC9"/>
              <text x="146" y="46" text-anchor="middle" font-family="Inter,sans-serif" font-size="8.5" font-weight="700" fill="#5A399E">6</text>
              <text x="146" y="92" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" fill="#2C2847">Căpșuni</text>
            </svg>
          </div>
        </div>
        """,
        "trap": {
            "no": "Ghicești din ochi, fără să urmărești linia din stânga",
            "yes": "Urmărești linia de la vârful barei până la scara din stânga (Banane = 10)",
            "note": "Din grafic poți răspunde rapid la întrebarea „cu cât mai mulți?”: Banane față de Căpșuni → 10 - 6 = 4 copii.",
        },
    },
]
