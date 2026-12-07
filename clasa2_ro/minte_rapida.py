from visuals_svg import number_line_hops_svg, CYAN
"""Partea III - Minte rapida SmartyClub (p. 62-71): 10 pagini de calcul mental, memorie, concentrare."""

PAGES = [
    # p. 62
    {
        "num": 62,
        "subject": "minte",
        "tag": "Minte rapidă · SmartyClub",
        "title": "Adunarea rapidă: „Fă întâi 10!”",
        "rule_label": "Trucul de calcul mental",
        "rule": "Creierul adoră numerele rotunde (10, 20, 30, 100). Când aduni în minte, <strong>sparge al doilea număr</strong> ca să ajungi întâi la o zece întreagă!",
        "tip": "Perechile-prietene ale lui 10: <strong>1+9</strong>, <strong>2+8</strong>, <strong>3+7</strong>, <strong>4+6</strong>, <strong>5+5</strong>. Dacă le știi pe de rost, aduni de 3 ori mai repede.",
        "work_kicker": "Cum gândești rapid: 38 + 7 și 47 + 25",
        "work_class": "Clasa a II-a · Minte rapidă",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Săritura spre zecea rotundă: 28 + 7 = 28 + 2 + 5 = 35</div>
          {number_line_hops_svg([28, 30, 35], "+2 · +5", CYAN)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">49 + 6</div><p class="desc">49 + <strong>1</strong> = 50 → 50 + <strong>5</strong> = <strong>55</strong></p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">37 + 8</div><p class="desc">37 + <strong>3</strong> = 40 → 40 + <strong>5</strong> = <strong>45</strong></p></div>
        </div>
        """,
        "trap": {
            "kind": "challenge",
            "head": "Provocare de 15 secunde (fără creion!)",
            "custom_row": '<span><strong>48 + 6 = ?</strong> &nbsp;·&nbsp; <strong>67 + 8 = ?</strong> &nbsp;·&nbsp; <strong>79 + 14 = ?</strong></span><span style="margin-left:auto; font-size:7pt; color:var(--ink-soft);">Răspunsuri: 54 · 75 · 93</span>',
        },
    },
    # p. 63
    {
        "num": 63,
        "subject": "minte",
        "tag": "Minte rapidă · SmartyClub",
        "title": "Scăderea rapidă: „Rotunjește și corectează”",
        "rule_label": "Trucul de calcul mental",
        "rule": "Când scazi <strong>19, 29, 39 sau 99</strong>, nu te chinui cu împrumutul. Scade numărul rotund (20, 30, 40, 100), apoi <strong>dă înapoi 1</strong>!",
        "tip": "<strong>De ce merge?</strong><br>Dacă scazi 20 în loc de 19, ai scăzut cu 1 în plus - așa că îl pui la loc la final.",
        "work_kicker": "Cum gândești în 2 salturi: 64 - 19",
        "work_class": "Clasa a II-a · Minte rapidă",
        "body_html": """
        <div class="box-card" style="padding:2.5mm 3.5mm;">
          <svg viewBox="0 0 360 82" width="100%" height="74" xmlns="http://www.w3.org/2000/svg">
            <line x1="20" y1="58" x2="340" y2="58" stroke="#A6A1BD" stroke-width="1.4"/>
            <circle cx="72" cy="58" r="4.5" fill="#7B7694"/>
            <circle cx="136" cy="58" r="5.5" fill="#E59535"/>
            <circle cx="305" cy="58" r="5" fill="#7F5AC9"/>
            <text x="72" y="75" text-anchor="middle" font-family="Inter, sans-serif" font-size="11" font-weight="600" fill="#7B7694">44</text>
            <text x="136" y="75" text-anchor="middle" font-family="Fraunces, serif" font-size="13" font-weight="700" fill="#B56E18">45</text>
            <text x="305" y="75" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" font-weight="700" fill="#2C2847">64</text>
            <path d="M 302 52 Q 188 -4 75 52" fill="none" stroke="#7F5AC9" stroke-width="1.8" stroke-dasharray="4 3"/>
            <polygon points="74,52 83,47 81,55" fill="#7F5AC9"/>
            <rect x="160" y="6" width="56" height="18" rx="9" fill="#7F5AC9"/>
            <text x="188" y="18.5" text-anchor="middle" font-family="Inter, sans-serif" font-size="10" font-weight="700" fill="#FFFFFF">1) - 20</text>
            <path d="M 76 55 Q 104 36 131 54" fill="none" stroke="#E59535" stroke-width="2"/>
            <polygon points="132,55 123,53 127,47" fill="#E59535"/>
            <rect x="87" y="32" width="36" height="15" rx="7.5" fill="#E59535"/>
            <text x="105" y="42.5" text-anchor="middle" font-family="Inter, sans-serif" font-size="9.5" font-weight="700" fill="#FFFFFF">2) +1</text>
          </svg>
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center;"><div class="tag">82 - 29</div><div class="desc">82 - 30 + 1</div><div class="big" style="color:var(--minte-dark);">= 53</div></div>
          <div class="box-card" style="text-align:center;"><div class="tag">75 - 18</div><div class="desc">75 - 20 + 2</div><div class="big" style="color:var(--minte-dark);">= 57</div></div>
          <div class="box-card" style="text-align:center;"><div class="tag">143 - 99</div><div class="desc">143 - 100 + 1</div><div class="big" style="color:var(--minte-dark);">= 44</div></div>
        </div>
        """,
        "trap": {
            "kind": "challenge",
            "head": "Provocare de 15 secunde (fără creion!)",
            "custom_row": '<span><strong>53 - 19 = ?</strong> &nbsp;·&nbsp; <strong>71 - 29 = ?</strong> &nbsp;·&nbsp; <strong>126 - 99 = ?</strong></span><span style="margin-left:auto; font-size:7pt; color:var(--ink-soft);">Răspunsuri: 34 · 42 · 27</span>',
        },
    },
    # p. 64
    {
        "num": 64,
        "subject": "minte",
        "tag": "Minte rapidă · SmartyClub",
        "title": "Trucuri rapide la tabla înmulțirii",
        "rule_label": "Scurtături de memorie",
        "rule": "Nu trebuie să te blochezi dacă uiți un rezultat! Poți afla în 2 secunde orice rezultat folosind <strong>dublarea</strong> sau <strong>×10</strong>.",
        "tip": "Dacă știi bine doar <strong>×2, ×5 și ×10</strong>, poți calcula singur aproape toată tabla înmulțirii!",
        "work_kicker": "4 scurtături pe care copiii le prind din prima",
        "work_class": "Clasa a II-a · Minte rapidă",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">×4 = dublul dublului</div>
            <p class="desc">Dublezi o dată, apoi încă o dată.</p>
            <div class="ex">4 × 9 → 9+9 = 18 → 18+18 = <strong>36</strong></div>
          </div>
          <div class="box-card">
            <div class="tag">×5 = jumătatea lui ×10</div>
            <p class="desc">Pui un 0 la final, apoi împarți la jumătate.</p>
            <div class="ex">5 × 8 → 80 : 2 = <strong>40</strong></div>
          </div>
          <div class="box-card">
            <div class="tag">×9 = ×10 minus o dată</div>
            <p class="desc">Înmulțești cu 10 și scazi numărul.</p>
            <div class="ex">9 × 7 → 70 - 7 = <strong>63</strong></div>
          </div>
          <div class="box-card">
            <div class="tag">×6 = ×5 plus o dată</div>
            <p class="desc">Calculezi cu 5 și mai adaugi numărul o dată.</p>
            <div class="ex">6 × 8 → 40 + 8 = <strong>48</strong></div>
          </div>
        </div>
        """,
        "trap": {
            "kind": "challenge",
            "head": "Încearcă scurtătura acum!",
            "custom_row": '<span><strong>4 × 7</strong> (dublu-dublu) &nbsp;·&nbsp; <strong>9 × 6</strong> (60 - 6) &nbsp;·&nbsp; <strong>6 × 7</strong> (35 + 7)</span><span style="margin-left:auto; font-size:7pt; color:var(--ink-soft);">28 · 54 · 42</span>',
        },
    },
    # p. 65
    {
        "num": 65,
        "subject": "minte",
        "tag": "Minte rapidă · SmartyClub",
        "title": "Verifică un calcul în 5 secunde",
        "rule_label": "Radarul de greșeli",
        "rule": "Înainte să treci la exercițiul următor, fă două verificări fulger: <strong>estimarea din ochi</strong> (e pe-aproape?) și <strong>ultima cifră</strong>.",
        "tip": "Radarul de greșeli prinde 9 din 10 erori de neatenție fără să refaci tot calculul de la capăt!",
        "work_kicker": "Cum prinzi o greșeală în 5 secunde",
        "work_class": "Clasa a II-a · Minte rapidă",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">1. Estimarea din ochi (rotunjire)</div>
            <p class="desc">Ai calculat <strong>298 + 195</strong> și ți-a dat <strong>393</strong>?<br>Rotunjește rapid: 300 + 200 = <strong>500</strong>!<br>393 e prea departe de 500 → ai uitat 1 în minte! Corect: <strong>493</strong>.</p>
          </div>
          <div class="box-card">
            <div class="tag">2. Testul ultimei cifre</div>
            <p class="desc">Ai calculat <strong>64 + 28</strong> și ți-a dat <strong>94</strong>?<br>Uită-te doar la unități: 4 + 8 = 1<strong>2</strong>!<br>Rezultatul TREBUIE să se termine în <strong>2</strong>, nu în 4. Corect: <strong>92</strong>.</p>
          </div>
        </div>
        <div class="box-card">
          <div class="tag">3. Testul mărimii la scădere și împărțire</div>
          <p class="desc">Rezultatul unei scăderi (sau împărțiri) nu poate fi NICIODATĂ mai mare decât primul număr!</p>
        </div>
        """,
        "trap": {
            "kind": "challenge",
            "head": "Găsește intrusul în 5 secunde (fără să calculezi tot!)",
            "custom_row": '<span>Care e sigur greșit? <strong>49 + 38 = 87</strong> &nbsp;·&nbsp; <strong>73 - 26 = 59</strong> &nbsp;·&nbsp; <strong>6 × 7 = 42</strong></span><span style="margin-left:auto; font-size:7pt; color:var(--ink-soft);">73-26 (3-6 nu dă 9!)</span>',
        },
    },
    # p. 66
    {
        "num": 66,
        "subject": "minte",
        "tag": "Minte rapidă · SmartyClub",
        "title": "Cum înveți o poezie de 3 ori mai repede",
        "rule_label": "Metoda filmului în imagini",
        "rule": "Nu citi toată poezia de 20 de ori la rând! Învaț-o <strong>câte 2 versuri</strong> și transformă fiecare vers într-o <strong>imagine amuzantă în minte</strong>.",
        "tip": "Creierul uită ușor cuvintele seci, dar ține minte imediat <strong>un film colorat</strong> care ți se derulează în minte.",
        "work_kicker": "Metoda în 4 pași (durează sub 10 minute)",
        "work_class": "Clasa a II-a · Memorie",
        "body_html": """
        <div class="step-list">
          <div class="step-item"><div class="step-dot">1</div><p><strong>Citește cu voce tare o singură dată</strong> ca să înțelegi povestea poeziei (cuvintele necunoscute se explică întâi!).</p></div>
          <div class="step-item"><div class="step-dot">2</div><p><strong>Pornește „filmul” în minte:</strong> pentru fiecare vers, imaginează-ți exact ce vezi (un fulg uriaș, un sat, un derdeluș).</p></div>
          <div class="step-item"><div class="step-dot">3</div><p><strong>Câte 2 versuri + cu ochii închiși:</strong> citești versurile 1-2, închizi ochii și le spui. Apoi 3-4. Apoi le legi pe toate 4!</p></div>
          <div class="step-item"><div class="step-dot">4</div><p><strong>Trucul de seară:</strong> spune poezia o dată înainte de culcare - noaptea creierul o „salvează” și dimineața o știi perfect.</p></div>
        </div>
        """,
        "trap": {
            "kind": "challenge",
            "head": "Sfat pentru părinți",
            "custom_row": '<span>Când copilul se blochează la un vers, nu-i șopti cuvântul - întreabă-l: <strong>„Ce se vedea în film după fulgi?”</strong></span>',
        },
    },
    # p. 67
    {
        "num": 67,
        "subject": "minte",
        "tag": "Minte rapidă · SmartyClub",
        "title": "Cum citești fără să pierzi rândul",
        "rule_label": "Citire clară și cursivă",
        "rule": "Când ochii sar rândul sau copilul se bâlbâie la cuvinte lungi, <strong>ajută-te de deget</strong> ca să urmărești rândul și fă pauze scurte la semnele de punctuație.",
        "tip": "<strong>10 minute de citit zilnic</strong> dintr-o carte care îi place copilului fac mai mult decât o oră de citit forțat duminica.",
        "work_kicker": "3 trucuri simple pentru o citire fluidă",
        "work_class": "Clasa a II-a · Citire",
        "body_html": """
        <div class="grid-3">
          <div class="box-card">
            <div class="tag">1. Urmărește cu degetul</div>
            <p class="desc">Plimbă degetul (sau un creion) <strong>lin sub rând</strong>, fără să-l oprești la fiecare literă. Ochiul rămâne fixat pe rândul corect.</p>
          </div>
          <div class="box-card">
            <div class="tag">2. Semaforul semnelor</div>
            <p class="desc">La <strong>virgulă (,)</strong> faci o pauză scurtă (galben).<br>La <strong>punct (. ? !)</strong> te oprești și tragi aer (roșu).</p>
          </div>
          <div class="box-card">
            <div class="tag">3. Taie cuvântul lung</div>
            <p class="desc">Când vezi un cuvânt greu (<em>îm-pre-ju-ri-mi</em>), acoperă a doua jumătate cu degetul, citește prima parte, apoi leagă-le.</p>
          </div>
        </div>
        """,
        "trap": {
            "kind": "challenge",
            "head": "Joc de 2 minute acasă: „Citirea în ecou”",
            "custom_row": '<span>Părintele citește o propoziție cu intonație, copilul o repetă imediat ca un ecou, urmărind textul cu ochii.</span>',
        },
    },
    # p. 68
    {
        "num": 68,
        "subject": "minte",
        "tag": "Minte rapidă · SmartyClub",
        "title": "Testul ortogramelor în 3 secunde",
        "rule_label": "Harta de buzunar",
        "rule": "Nu toci definiții! Pune-ți o singură întrebare: <strong>„Urmează o acțiune (ce a făcut cineva)?”</strong> Dacă DA → pui <strong>cratimă</strong>!",
        "tip": "Păstrează pagina asta deschisă la fiecare dictare sau compunere - toate ortogramele clasei a II-a sunt într-un singur tabel.",
        "work_kicker": "Toate ortogramele clasei a II-a într-un singur loc",
        "work_class": "Clasa a II-a · Sinteză",
        "body_html": """
        <table class="info-table">
          <tr><th>Cu cratimă (acțiune / 2 cuvinte)</th><th>Legat (testul de înlocuire)</th></tr>
          <tr><td><strong>s-a</strong> dus · <strong>s-au</strong> jucat</td><td><strong>sa</strong> (= a ei) · <strong>sau</strong> (= ori)</td></tr>
          <tr><td><strong>l-a</strong> văzut · <strong>l-am</strong> chemat</td><td><strong>la</strong> (= unde? la școală)</td></tr>
          <tr><td><strong>i-a</strong> dat · <strong>i-au</strong> adus</td><td><strong>ia</strong> (= a lua / privește!)</td></tr>
          <tr><td><strong>ne-a</strong> spus · <strong>ne-am</strong> jucat</td><td><strong>nea</strong> (= zăpadă) · <strong>neam</strong> (= rudă)</td></tr>
          <tr><td><strong>într-un</strong> / <strong>într-o</strong> · <strong>dintr-un</strong> / <strong>dintr-o</strong></td><td><em>(acestea se scriu MEREU cu cratimă!)</em></td></tr>
        </table>
        """,
        "trap": {
            "kind": "challenge",
            "head": "Verificare fulger (alege forma corectă)",
            "custom_row": '<span>1) El <strong>(s-a / sa)</strong> trezit. · 2) Vrei ceai <strong>(s-au / sau)</strong> lapte? · 3) Merg <strong>(l-a / la)</strong> bunici.</span><span style="margin-left:auto; font-size:7pt; color:var(--ink-soft);">1) s-a · 2) sau · 3) la</span>',
        },
    },
    # p. 69
    {
        "num": 69,
        "subject": "minte",
        "tag": "Minte rapidă · SmartyClub",
        "title": "3 exerciții de 60 de secunde înainte de teme",
        "rule_label": "Încălzirea creierului",
        "rule": "Exact ca la sport, creierul lucrează mai bine după <strong>1 minut de încălzire</strong>. Fă un singur joc din cele 3 înainte să deschizi caietul de teme!",
        "tip": "Încălzirea scurtează timpul petrecut la teme cu 15-20 de minute, pentru că reduce visatul cu ochii deschiși.",
        "work_kicker": "Alege 1 exercițiu înainte să începi temele",
        "work_class": "Clasa a II-a · Concentrare",
        "body_html": """
        <div class="grid-3">
          <div class="box-card" style="border-top:2pt solid var(--mate);">
            <div class="tag">1. Respirația pătrat (30 s)</div>
            <p class="desc">Tragi aer pe nas numărând până la <strong>4</strong> → ții <strong>2</strong> → dai afară ușor pe gură până la <strong>4</strong>. Repeți de 3 ori. Calmează agitația imediat.</p>
          </div>
          <div class="box-card" style="border-top:2pt solid var(--ro);">
            <div class="tag">2. Numărătoarea inversă (45 s)</div>
            <p class="desc">Numără cu voce tare, cât de repede poți, din <strong>2 în 2 înapoi de la 30</strong> (30, 28, 26...) sau din <strong>3 în 3 de la 30</strong>. Trezește atenția imediat.</p>
          </div>
          <div class="box-card" style="border-top:2pt solid var(--minte);">
            <div class="tag">3. Detectivul camerei (60 s)</div>
            <p class="desc">Caută rapid cu ochii <strong>5 obiecte albastre</strong> din cameră și numește-le, apoi <strong>5 obiecte rotunde</strong>. Îți fixează atenția pe „aici și acum”.</p>
          </div>
        </div>
        """,
        "trap": {
            "kind": "challenge",
            "head": "Regula biroului curat",
            "custom_row": '<span>Pe birou rămân DOAR caietul, creionul și acest memorator. Jucăriile și tableta stau în altă cameră cât durează temele.</span>',
        },
    },
    # p. 70
    {
        "num": 70,
        "subject": "minte",
        "tag": "Minte rapidă · SmartyClub",
        "title": "Lista de verificat înainte să închizi caietul",
        "rule_label": "Autoverificarea copilului",
        "rule": "Un copil independent își verifică singur tema în <strong>2 minute</strong>, înainte să o arate părinților. Treci rapid prin cele 6 puncte!",
        "tip": "Fă din lista asta un obicei zilnic - la teste, exact aceste 6 verificări aduc calificativul maxim.",
        "work_kicker": "Cele 6 verificări ale unui școlar organizat",
        "work_class": "Clasa a II-a · Independență",
        "body_html": """
        <div class="grid-2">
          <div class="check-item"><div class="chk-box"></div><span>Am scris <strong>data</strong> și am lucrat curat, fără să sar rânduri aiurea.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>La <strong>matematică</strong>, am verificat semnele (+, -, ×, :) și împrumuturile.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>La <strong>probleme</strong>, am răspuns chiar la întrebarea finală și am pus unitatea.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>La <strong>română</strong>, fiecare propoziție are literă mare și semn (. ? !).</span></div>
          <div class="check-item"><div class="chk-box"></div><span>Am verificat ortogramele (s-a/sa, l-a/la) și grupurile <strong>mp / mb</strong>.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>Am pus caietele și penarul înapoi în ghiozdan pentru mâine.</span></div>
        </div>
        """,
        "trap": {
            "kind": "challenge",
            "head": "Trucul cu creionul",
            "custom_row": '<span>Recitește tema rar, cu voce tare, arătând fiecare cuvânt cu vârful creionului - vei vedea singur literele mâncate!</span>',
        },
    },
    # p. 71
    {
        "num": 71,
        "subject": "minte",
        "tag": "Minte rapidă · SmartyClub",
        "title": "Harta progresului meu",
        "rule_label": "Bifează ce stăpânești",
        "rule": "De fiecare dată când simți că știi bine un capitol fără să te mai uiți la regulă, <strong>bifează căsuța</strong> cu un creion colorat!",
        "tip": "Nu e o întrecere cu alții - e dovada ta că în fiecare lună devii mai sigur pe tine la școală.",
        "work_kicker": "Capitolele mele din Clasa a II-a",
        "work_class": "Clasa a II-a · Progres",
        "body_html": """
        <div class="grid-2">
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Numerele 0-1000, comparare și rotunjire</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Alfabetul, vocalele și grupurile de litere</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Adunarea și scăderea cu împrumut (și peste 0)</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Despărțirea în silabe, î/â și m înainte de p/b</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Toată tabla înmulțirii (×2 până la ×10)</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Ortogramele (s-a/sa, s-au/sau, l-a/la, i-a/ia)</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Împărțirea, ordinea operațiilor și problemele</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Textul narativ, poezia, biletul și așezarea în pagină</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Fracții, geometrie 2D/3D, ceasul, calendarul, banii</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--minte);"></div><span>Trucurile SmartyClub de calcul și concentrare</span></div>
        </div>
        """,
        "trap": {
            "kind": "challenge",
            "head": "Când bifezi toate cele 10 căsuțe...",
            "custom_row": '<span>Ești 100% pregătit pentru <strong>clasa a III-a</strong>! Felicitări pentru toată munca ta din anul acesta!</span>',
        },
    },
]
