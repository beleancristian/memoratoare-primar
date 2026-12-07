"""Clasa a III-a RO - Partea III Minte rapida SmartyClub (10 pagini, p. 66-75)."""

PAGES = [
    # p. 66
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Calcul rapid cu sute și mii",
        "rule_label": "Truc de calcul mental",
        "rule": "Când aduni sau scazi numere aproape rotunde (<strong>199, 298, 999</strong>), lucrează cu <strong>200, 300, 1000</strong> și corectează la final cu 1 sau 2!",
        "tip": "<strong>456 + 199</strong> → 456 + 200 - 1 = <strong>655</strong>! Fără creion, în 2 secunde!",
        "work_kicker": "3 exemple-fulger", "work_class": "Clasa a III-a · Minte rapidă",
        "body_html": """
        <div class="grid-3">
          <div class="box-card" style="text-align:center;"><div class="tag">345 + 199</div><div class="desc">345 + 200 - 1</div><div class="big" style="color:var(--minte-dark);">= 544</div></div>
          <div class="box-card" style="text-align:center;"><div class="tag">724 - 299</div><div class="desc">724 - 300 + 1</div><div class="big" style="color:var(--minte-dark);">= 425</div></div>
          <div class="box-card" style="text-align:center;"><div class="tag">2.350 + 998</div><div class="desc">2.350 + 1.000 - 2</div><div class="big" style="color:var(--minte-dark);">= 3.348</div></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Provocare de 15 secunde (fără creion!)", "custom_row": "<span><strong>538 + 199 = ?</strong> · <strong>642 - 198 = ?</strong> · <strong>1.450 + 999 = ?</strong></span><span style='margin-left:auto; font-size:7pt; color:var(--ink-soft);'>737 · 444 · 2.449</span>"},
    },
    # p. 67
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Trucuri rapide: ×11, ×5 și ×25",
        "rule_label": "Scurtături la înmulțire",
        "rule": "<strong>×5</strong> = jumătatea lui ×10. <strong>×11</strong> (cu 2 cifre, suma &lt; 10): desparți cifrele și pui suma lor la mijloc (<strong>24 × 11 = 264</strong>)!",
        "tip": "Exemplu la <strong>×5</strong>: <strong>48 × 5</strong> → jumătatea lui 48 e 24, pui un 0 → <strong>240</strong>!",
        "work_kicker": "3 trucuri care îi uimesc pe toți", "work_class": "Clasa a III-a · Minte rapidă",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">×5 (număr par)</div><p class="desc">Împarți la 2 și pui 0.</p><div class="ex">64 × 5 = <strong>320</strong></div></div>
          <div class="box-card"><div class="tag">×11 (trucul sumei)</div><p class="desc">2 + 4 = 6 → pui 6 la mijloc!</p><div class="ex">24 × 11 = <strong>264</strong><br>35 × 11 = <strong>385</strong></div></div>
          <div class="box-card"><div class="tag">×9 (rapid)</div><p class="desc">×10 minus numărul.</p><div class="ex">23 × 9 = 230 - 23 = <strong>207</strong></div></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Încearcă trucul lui 11!", "custom_row": "<span><strong>32 × 11 = ?</strong> · <strong>45 × 11 = ?</strong> · <strong>46 × 5 = ?</strong></span><span style='margin-left:auto; font-size:7pt; color:var(--ink-soft);'>352 · 495 · 230</span>"},
    },
    # p. 68
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Radarul de greșeli la × și :",
        "rule_label": "Verificare în 5 secunde",
        "rule": "Verifică orice înmulțire sau împărțire cu 3 filtre rapide: <strong>ultima cifră</strong>, <strong>estimarea</strong> și regula <strong>R &lt; Î</strong>!",
        "tip": "La <strong>47 × 6</strong>: ultima cifră trebuie să fie <strong>2</strong> (7 × 6 = 4<strong>2</strong>), iar 50 × 6 = 300 → 282 e sigur bun!",
        "work_kicker": "Cele 3 verificări-fulger", "work_class": "Clasa a III-a · Verificare",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">1. Ultima cifră</div><p class="desc">38 × 4 trebuie să se termine în <strong>2</strong> (8×4=32). Dacă ai 154, e sigur greșit!</p></div>
          <div class="box-card"><div class="tag">2. Estimare</div><p class="desc">312 × 3 ≈ 300 × 3 = 900. Dacă îți dă 9.360, ai pus un 0 în plus!</p></div>
          <div class="box-card"><div class="tag">3. Restul</div><p class="desc">La împărțire, restul TREBUIE să fie mai mic decât împărțitorul!</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Prinde greșeala fără să calculezi tot!", "custom_row": "<span>Care e greșit? <strong>24 × 3 = 72</strong> · <strong>37 × 4 = 149</strong> · <strong>45 : 7 = 6 r 3</strong></span><span style='margin-left:auto; font-size:7pt; color:var(--ink-soft);'>37×4 (7×4=28, ultima cifră e 8, nu 9!)</span>"},
    },
    # p. 69
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Harta celor 4 părți de vorbire (dintr-o privire)",
        "rule_label": "Sinteză de buzunar",
        "rule": "Toate cele 4 părți de vorbire din clasa a III-a într-un singur tabel - ideal de păstrat deschis la temele de gramatică!",
        "tip": "Într-o propoziție: <em>„El (pron.) citește (verb) cartea (subst.) nouă (adj.).”</em> - toate 4 împreună!",
        "work_kicker": "Substantiv · Adjectiv · Pronume · Verb", "work_class": "Clasa a III-a · Gramatică",
        "body_html": """
        <table class="info-table">
          <tr><th>Parte de vorbire</th><th>Ce arată / Întrebare</th><th>Exemple</th><th>Ce analizăm</th></tr>
          <tr><td><strong>Substantiv</strong></td><td>Ființă, lucru, fenomen</td><td>elev, carte, ploaie, Cluj</td><td>comun/propriu, nr., gen</td></tr>
          <tr><td><strong>Adjectiv</strong></td><td>Însușire (Cum este?)</td><td>vesel, albastru, harnică</td><td>se acordă cu subst.</td></tr>
          <tr><td><strong>Pronume</strong></td><td>Ține locul substantivului</td><td>eu, tu, el, ea, noi, voi, ei</td><td>persoană, nr., gen (III)</td></tr>
          <tr><td><strong>Verb</strong></td><td>Acțiune, stare, existență</td><td>citesc, doarme, va veni</td><td>persoană, număr, timp</td></tr>
        </table>
        """,
        "trap": {"kind": "challenge", "head": "Miniprovocare", "custom_row": "<span>Recunoaște cele 4 părți în: <strong>„Ea desenează flori galbene.”</strong></span><span style='margin-left:auto; font-size:7pt; color:var(--ink-soft);'>pron · verb · subst · adj</span>"},
    },
    # p. 70
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Cum scoți ideea principală în 60 de secunde",
        "rule_label": "Tehnică de lectură",
        "rule": "Nu reciti fragmentul de 5 ori în gol! Răspunde la două întrebări simple: <strong>„Despre CINE e vorba aici?”</strong> și <strong>„Ce s-a schimbat / ce a făcut?”</strong>",
        "tip": "Lipește cele două răspunsuri într-o singură propoziție de 6-10 cuvinte - aceea este ideea principală!",
        "work_kicker": "Metoda „Cine + Ce a făcut?”", "work_class": "Clasa a III-a · Lectură",
        "body_html": """
        <div class="step-list">
          <div class="step-item"><div class="step-dot">1</div><p>Citește fragmentul cu creionul în mână și subliniază <strong>2-3 cuvinte-cheie</strong> (nu propoziții întregi).</p></div>
          <div class="step-item"><div class="step-dot">2</div><p>Pune deoparte descrierile lungi și dialogurile mărunte.</p></div>
          <div class="step-item"><div class="step-dot">3</div><p>Scrie <strong>1 propoziție scurtă</strong>: „Ariciul găsește adăpost pentru iarnă.”</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Testul de 10 cuvinte", "custom_row": "<span>Dacă ideea ta principală are 3 rânduri, e prea lungă - scurteaz-o până încape pe un singur rând!</span>"},
    },
    # p. 71
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Cum înveți o lecție la Științe fără toceală",
        "rule_label": "Metoda „Profesorul”",
        "rule": "Nu învăța lecția pe de rost, citind-o de 10 ori! Citește un paragraf, <strong>închide cartea</strong> și <strong>explică-l cu cuvintele tale</strong>, ca și cum ai fi tu profesorul!",
        "tip": "Dacă poți explica simplu unei jucării sau unui părinte cum circulă apa în natură, înseamnă că ai înțeles lecția pe viață!",
        "work_kicker": "4 pași în 12 minute", "work_class": "Clasa a III-a · Învățare",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">1. Citește subtitlurile</div><p class="desc">Vezi harta lecției înainte să intri în detalii.</p></div>
          <div class="box-card"><div class="tag">2. Desenează o schemă mică</div><p class="desc">Cuvinte-cheie cu săgeți (3-4 idei mari, nu pagini întregi).</p></div>
          <div class="box-card"><div class="tag">3. Închide cartea și explică</div><p class="desc">Spune cu voce tare ce ai reținut, fără să te uiți.</p></div>
          <div class="box-card"><div class="tag">4. Repetă a doua zi (2 min)</div><p class="desc">O recapitulare de 2 minute dimineața fixează lecția în memorie.</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "De ce nu merge toceala?", "custom_row": "<span>Dacă uiți un singur cuvânt învățat pe de rost, te blochezi. Când înțelegi ideea, o spui mereu cu cuvintele tale!</span>"},
    },
    # p. 72
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Planul unei compuneri reușite în 5 minute",
        "rule_label": "Fără blocaj la foaia albă",
        "rule": "Nu te apuca să scrii direct pe curat! Fă pe o ciornă un <strong>miniplan de 3 rânduri</strong> (Început · Întâmplare · Final) și notează <strong>3 expresii frumoase</strong> - compunerea se scrie apoi singură!",
        "tip": "Păstrează regula <strong>1 idee nouă = 1 alineat nou</strong>.",
        "work_kicker": "Miniciorna de 5 minute", "work_class": "Clasa a III-a · Compunere",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">1. 3 idei pe ciornă</div><p class="desc">Când/Unde? Ce surpriză apare? Cum se termină?</p></div>
          <div class="box-card"><div class="tag">2. 3 expresii frumoase</div><p class="desc">Notează dinainte 3 imagini expresive (ex: <em>vânt jucăuș, lac oglindă</em>).</p></div>
          <div class="box-card"><div class="tag">3. Verificare finală</div><p class="desc">Recitește cu voce joasă: ai repetiții? Ai verificat ortogramele?</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Trucul sinonimelor", "custom_row": "<span>Dacă ai scris de 4 ori „a zis”, schimbă-l cu: a șoptit, a exclamat, a răspuns, a întrebat!</span>"},
    },
    # p. 73
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "3 exerciții de 60 s pentru concentrare",
        "rule_label": "Resetarea atenției",
        "rule": "Când simți că obosești între Matematică și Română, fă o <strong>pauză scurtă de 1 minut</strong> fără telefon - creierul își încarcă bateria instant!",
        "tip": "Ecranul (telefon/tabletă) în pauză NU odihnește creierul - dimpotrivă, îl obosește mai tare!",
        "work_kicker": "3 pauze inteligente de 60 de secunde", "work_class": "Clasa a III-a · Concentrare",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">1. Respirația 4-4-4</div><p class="desc">Inspiră 4 secunde, ține 4, expiră 4. De 3 ori, cu umerii relaxați.</p></div>
          <div class="box-card"><div class="tag">2. Șirul invers</div><p class="desc">Numără cu voce tare înapoi, din 4 în 4, de la 40 (40, 36, 32...) sau spune tabla lui 7 invers.</p></div>
          <div class="box-card"><div class="tag">3. Apă + întindere</div><p class="desc">Ridică-te 30 de secunde, întinde brațele sus și bea 3 guri de apă.</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Regula 25 + 5", "custom_row": "<span>Lucrezi concentrat 25 de minute, apoi iei 5 minute de pauză adevărată (mișcare, apă, fereastră).</span>"},
    },
    # p. 74
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Lista de verificat înainte să predai testul",
        "rule_label": "Cele 3 minute care salvează calificativul FB",
        "rule": "Nu preda niciodată lucrarea imediat ce ai terminat ultimul rând! Folosește <strong>ultimele 3 minute</strong> pentru aceste 6 verificări.",
        "tip": "Jumătate din greșelile de la teste nu sunt din neștiință, ci din grabă - lista asta le prinde pe toate!",
        "work_kicker": "Listă rapidă de verificare la test", "work_class": "Clasa a III-a · Teste",
        "body_html": """
        <div class="grid-2">
          <div class="check-item"><div class="chk-box"></div><span>Am scris <strong>numele și data</strong> și am rezolvat TOATE cerințele (inclusiv pe verso!).</span></div>
          <div class="check-item"><div class="chk-box"></div><span>Am respectat <strong>ordinea operațiilor</strong> și parantezele.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>Am verificat calculele grele cu <strong>proba</strong> și regula R &lt; Î.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>La probleme am scris <strong>planul, unitățile și răspunsul final</strong>.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>La română am verificat <strong>ortogramele</strong>, majusculele și semnele de punctuație.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>Am recitit compunerea să văd dacă are 3 alineate și sens clar.</span></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Regula de aur la test", "custom_row": "<span>Dacă te blochezi la un exercițiu greu, sari peste el, rezolvă tot ce știi și întoarce-te la el calm la final!</span>"},
    },
    # p. 75
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Harta progresului meu (Clasa a III-a)",
        "rule_label": "Bifează ce stăpânești",
        "rule": "Bifează căsuța de fiecare dată când stăpânești un capitol fără să mai deschizi pagina de reguli!",
        "tip": "Fiecare bifă e dovada progresului tău real în clasa a III-a!",
        "work_kicker": "Capitolele mele din Clasa a III-a", "work_class": "Clasa a III-a · Progres",
        "body_html": """
        <div class="grid-2">
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Numere 0-10.000, rotunjire și cifre romane</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Toate ortogramele și ghilimelele („ ”)</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Înmulțirea (2-3 cifre × 1-2 cifre) și împărțirea cu rest</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Substantivul (nr., gen) și adjectivul (acord)</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Ordinea operațiilor, paranteze, metoda figurativă</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Pronumele personal și verbul (cele 3 timpuri)</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Fracții, unghiuri, perimetru, măsurări, grafice</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Planul de idei, povestirea și compunerea narativă</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--minte);"></div><span>Trucuri SmartyClub de calcul rapid și verificare</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--minte);"></div><span>Învățatul fără toceală și strategia de test</span></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Când bifezi toate cele 10 căsuțe...", "custom_row": "<span>Ești 100% pregătit pentru <strong>clasa a IV-a</strong>! Felicitări pentru toată munca ta!</span>"},
    },
]
