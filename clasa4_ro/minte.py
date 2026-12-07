from visuals_svg import sentence_map_svg
"""Clasa a IV-a RO - Partea III Minte rapida SmartyClub (10 pagini, p. 70-79)."""

PAGES = [
    # p. 70
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Estimarea rapidă la împărțiri cu 2 cifre",
        "rule_label": "Truc pentru împărțiri mari",
        "rule": "Ca să ghicești din prima cifra câtului la <strong>648 : 18</strong>, rotunjește pe 18 la <strong>20</strong>: 64 : 20 ≈ <strong>3</strong>! Verifici: 3 × 18 = 54 ✓!",
        "tip": "Dacă împărțitorul e <strong>19, 28, 39, 48</strong>, rotunjește-l la zecea superioară (20, 30, 40, 50) - estimezi câtul în 2 secunde!",
        "work_kicker": "Cum estimezi fără ștersături", "work_class": "Clasa a IV-a · Minte rapidă",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Exemplu: 576 : 24</div><p class="desc">Rotunjești 24 ≈ 25.<br>De câte ori intră 25 în 57? De <strong>2 ori</strong>!<br>2 × 24 = 48 → rest 9 → 96 : 24 = <strong>4</strong> → <strong>24</strong>!</p></div>
          <div class="box-card"><div class="tag">Exemplu: 468 : 39</div><p class="desc">Rotunjești 39 ≈ 40.<br>46 : 40 = <strong>1</strong> (rest 7) → 78 : 39 = <strong>2</strong> → <strong>12</strong>!</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Estimează prima cifră a câtului în 5 secunde!", "custom_row": "<span><strong>87 : 29 ≈ ?</strong> · <strong>152 : 38 ≈ ?</strong> · <strong>235 : 47 ≈ ?</strong></span><span style='margin-left:auto; font-size:7pt; color:var(--ink-soft);'>3 · 4 · 5</span>"},
    },
    # p. 71
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Scurtături de calcul mental: ×25, ×50, ×99",
        "rule_label": "Viteza de calcul",
        "rule": "<strong>×50</strong> = împarți la 2 și pui <strong>00</strong>. <strong>×25</strong> = împarți la 4 și pui <strong>00</strong>. <strong>×99</strong> = ×100 minus numărul!",
        "tip": "Exemplu: <strong>36 × 25</strong> → 36 : 4 = 9 → pui 00 → <strong>900</strong>! În 2 secunde, fără creion!",
        "work_kicker": "3 scurtături care îți economisesc minute la test", "work_class": "Clasa a IV-a · Minte rapidă",
        "body_html": """
        <div class="grid-3">
          <div class="box-card" style="text-align:center;"><div class="tag">×50 (:2, apoi 00)</div><div class="desc">48 × 50 → 24 + 00</div><div class="big" style="color:var(--minte-dark);">2.400</div></div>
          <div class="box-card" style="text-align:center;"><div class="tag">×25 (:4, apoi 00)</div><div class="desc">32 × 25 → 8 + 00</div><div class="big" style="color:var(--minte-dark);">800</div></div>
          <div class="box-card" style="text-align:center;"><div class="tag">×99 (×100 - nr.)</div><div class="desc">14 × 99 → 1400 - 14</div><div class="big" style="color:var(--minte-dark);">1.386</div></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Provocare de 15 secunde (fără creion!)", "custom_row": "<span><strong>24 × 25 = ?</strong> · <strong>64 × 50 = ?</strong> · <strong>12 × 99 = ?</strong></span><span style='margin-left:auto; font-size:7pt; color:var(--ink-soft);'>600 · 3.200 · 1.188</span>"},
    },
    # p. 72
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Harta celor 5 părți de vorbire (sinteză)",
        "rule_label": "Toată morfologia pe o pagină",
        "rule": "Toate cele <strong>5 părți de vorbire</strong> învățate în clasele I-IV, puse față în față ca să nu le încurci niciodată la analiză!",
        "tip": "Într-o singură propoziție: <em>„Ei (pron.) au citit (verb) trei (num.) povești (subst.) grozave (adj.).”</em>",
        "work_kicker": "Substantiv · Adjectiv · Pronume · Numeral · Verb", "work_class": "Clasa a IV-a · Sinteză",
        "body_html": """
        <table class="info-table">
          <tr><th>Parte de vorbire</th><th>Ce exprimă</th><th>Ce analizăm</th></tr>
          <tr><td><strong>Substantiv</strong></td><td>Ființe, lucruri, fenomene, stări</td><td>comun/propriu, număr, gen</td></tr>
          <tr><td><strong>Adjectiv</strong></td><td>Însușirea substantivului</td><td>se acordă în gen și număr cu subst.</td></tr>
          <tr><td><strong>Pronume</strong></td><td>Ține locul substantivului</td><td>personal/politețe, pers., nr., gen (III)</td></tr>
          <tr><td><strong>Numeral</strong></td><td>Număr (trei) sau ordine (al treilea)</td><td>cardinal / ordinal</td></tr>
          <tr><td><strong>Verb</strong></td><td>Acțiune, stare, existență</td><td>persoană, număr, timp (trecut/prez./viitor)</td></tr>
        </table>
        """,
        "trap": {"kind": "challenge", "head": "Verificare-fulger", "custom_row": "<span>Recunoaște cele 5 părți în: <strong>„Noi am primit două cărți noi.”</strong></span><span style='margin-left:auto; font-size:7pt; color:var(--ink-soft);'>pron · verb · num · subst · adj</span>"},
    },
    # p. 73
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Harta propoziției (Predicat + Subiect + Secundare)",
        "rule_label": "Toată sintaxa pe o pagină",
        "rule": "Analiza sintactică merge mereu în aceeași ordine: <strong>1) Predicatul (verbul)</strong> → <strong>2) Subiectul (Cine?)</strong> → <strong>3) Părțile secundare</strong> (întrebări de la S și P)!",
        "tip": "Nu pune niciodată întrebări la întâmplare - fiecare parte secundară se leagă cu o săgeată de cuvântul pe care îl lămurește!",
        "work_kicker": "Exemplu complet analizat", "work_class": "Clasa a IV-a · Sintaxă",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Ordinea de analiză: 1. Predicatul → 2. Subiectul → 3. Părțile secundare</div>
          {sentence_map_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Pasul 1: Predicatul</div><p class="desc">Găsești verbul (motorul propoziției!).</p></div>
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Pasul 2: Subiectul</div><p class="desc">Întrebi: <strong>Cine</strong> face acțiunea?</p></div>
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Pasul 3: Secundarele</div><p class="desc">Întrebi: <strong>Care? Ce? Unde? Când?</strong></p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Proba eliminării", "custom_row": "<span>Dacă scoți toate părțile secundare, rămâne propoziția simplă: „Elevii rezolvă.” (are sens complet!).</span>"},
    },
    # p. 74
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Harta mentală pentru Istorie și Geografie",
        "rule_label": "Învățare vizuală",
        "rule": "În clasa a IV-a apar Istoria și Geografia. În loc să tocești 2 pagini de text, desenează o <strong>hartă mentală</strong> pe o foaie orizontală: <strong>tema în mijloc</strong> + <strong>4 ramuri colorate</strong>!",
        "tip": "Fiecare ramură are doar <strong>cuvinte-cheie scurte</strong> (nu propoziții lungi) - vezi toată lecția dintr-o singură privire!",
        "work_kicker": "Exemplu: 4 ramuri pentru o lecție de Geografie", "work_class": "Clasa a IV-a · Memorie",
        "body_html": """
        <div class="grid-2">
          <div class="box-card" style="border-left:2.5pt solid var(--mate);"><div class="tag">Ramura 1: Unde?</div><p class="desc">Așezare, vecini, limite pe hartă.</p></div>
          <div class="box-card" style="border-left:2.5pt solid var(--ro);"><div class="tag">Ramura 2: Relief și Ape</div><p class="desc">Munți, dealuri, câmpii, râuri principale.</p></div>
          <div class="box-card" style="border-left:2.5pt solid var(--minte);"><div class="tag">Ramura 3: Orașe / Oameni</div><p class="desc">Orașe importante, ocupații, tradiții.</p></div>
          <div class="box-card" style="border-left:2.5pt solid var(--ok);"><div class="tag" style="color:var(--ok);">Ramura 4: 2 fapte speciale</div><p class="desc">Ceva unic de reținut (o rezervație, o cetate).</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Testul de 60 de secunde", "custom_row": "<span>După ce faci harta mentală, întoarce foaia cu fața în jos și povestește cele 4 ramuri din memorie!</span>"},
    },
    # p. 75
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Metoda rezumatului curat în 4 pași",
        "rule_label": "Fără blocaj la rezumat",
        "rule": "Rezumatul nu e o compunere lungă și nici o copiere! Urmează exact cei <strong>4 pași</strong> și scoți un rezumat impecabil în 10 minute.",
        "tip": "Regula de aur: <strong>elimină dialogul</strong>, <strong>treci la persoana a III-a</strong> și păstrează doar firul acțiunii!",
        "work_kicker": "Cei 4 pași practici", "work_class": "Clasa a IV-a · Redactare",
        "body_html": """
        <div class="step-list">
          <div class="step-item"><div class="step-dot">1</div><p>Împarte textul în 3-4 fragmente și scoate <strong>câte 1 idee principală</strong> pe ciornă.</p></div>
          <div class="step-item"><div class="step-dot">2</div><p>Transformă replicile de dialog în povestire (<em>„El a întrebat dacă...”</em>).</p></div>
          <div class="step-item"><div class="step-dot">3</div><p>Leagă ideile cursiv, la persoana a III-a, păstrând același timp verbal.</p></div>
          <div class="step-item"><div class="step-dot">4</div><p>Recitește și taie orice detaliu care nu schimbă firul poveștii!</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Verificare rapidă", "custom_row": "<span>Ai vreo linie de dialog (-) sau vreun „eu cred”? Dacă DA, scoate-le imediat!</span>"},
    },
    # p. 76
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Strategia de test la Evaluarea Națională (EN IV)",
        "rule_label": "Calm, clar și organizat",
        "rule": "La Evaluarea Națională ai <strong>60 de minute</strong> pe probă - timp suficient dacă nu te blochezi la un singur exercițiu!",
        "tip": "<strong>Strategia în 2 valuri:</strong> în primul val (35 min) rezolvi tot ce știi sigur; în al doilea val (15 min) revii la cele grele; ultimele 10 min sunt pentru <strong>verificare</strong>!",
        "work_kicker": "Cum gestionezi cele 60 de minute", "work_class": "Clasa a IV-a · EN IV",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">Min. 0 - 35 (Valul 1)</div><p class="desc">Rezolvi curat tot ce știi din prima. Dacă un exercițiu pare greu, îl marchezi ușor și mergi mai departe!</p></div>
          <div class="box-card"><div class="tag">Min. 35 - 50 (Valul 2)</div><p class="desc">Te întorci calm la exercițiile marcate. Creierul a lucrat deja în fundal la ele!</p></div>
          <div class="box-card"><div class="tag">Min. 50 - 60 (Verificare)</div><p class="desc">Verifici calculele, unitățile, ortogramele și dacă ai bifat toate grilele.</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Dacă simți emoții la începutul testului", "custom_row": "<span>Fă 3 respirații lente 4-2-4, citește prima cerință ușoară și emoțiile dispar în 2 minute!</span>"},
    },
    # p. 77
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "3 tehnici de 60 s pentru concentrare și memorie",
        "rule_label": "Antrenament mental",
        "rule": "La 10-11 ani, temele cer mai multă răbdare. Folosește aceste <strong>3 tehnici rapide</strong> ca să rămâi ager fără să stai 3 ore la birou!",
        "tip": "Somnul bun (9-10 ore) fixează noaptea tot ce ai învățat peste zi!",
        "work_kicker": "3 trucuri de eficiență", "work_class": "Clasa a IV-a · Concentrare",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">1. Începe cu ce e greu</div><p class="desc">Fă întâi materia mai grea (când mintea e proaspătă) și lasă ce e ușor la final!</p></div>
          <div class="box-card"><div class="tag">2. Telefonul în altă cameră</div><p class="desc">O singură notificare îți rupe concentrarea pentru 10 minute.</p></div>
          <div class="box-card"><div class="tag">3. Blocuri de 25 + 5 min</div><p class="desc">25 de minute de lucru fără întrerupere, apoi 5 minute de mișcare adevărată.</p></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Trucul memoriei pe termen lung", "custom_row": "<span>Recapitulează o lecție nouă 2 minute seara și 2 minute a doua zi - o vei reține de 4 ori mai bine!</span>"},
    },
    # p. 78
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Lista de verificare înainte să predai lucrarea",
        "rule_label": "Ultimele 5 minute de aur",
        "rule": "Fă aceste 6 verificări înainte să lași stiloul jos la orice test sau la Evaluarea Națională!",
        "tip": "Fiecare minut de verificare te poate feri de 1-2 greșeli de neatenție.",
        "work_kicker": "Verificare finală", "work_class": "Clasa a IV-a · Teste",
        "body_html": """
        <div class="grid-2">
          <div class="check-item"><div class="chk-box"></div><span>Am verificat toate paginile lucrării (să nu fi sărit vreun exercițiu!).</span></div>
          <div class="check-item"><div class="chk-box"></div><span>Am respectat parantezele <strong>( )</strong> și <strong>[ ]</strong> și ordinea operațiilor.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>Am transformat unitățile (m/cm, kg/g, h/min) și am scris <strong>cm²/m²</strong> la arii.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>La probleme am scris <strong>pașii, unitățile și răspunsul final</strong>.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>La română am verificat <strong>acordul S-P</strong>, <strong>ortogramele</strong> și semnele de punctuație.</span></div>
          <div class="check-item"><div class="chk-box"></div><span>Compunerea are titlu, 3 alineate și răspunde exact la cerință.</span></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Ai grijă la grilă!", "custom_row": "<span>La întrebările cu variante (a, b, c, d), citește TOATE cele 4 variante înainte să încercuiești!</span>"},
    },
    # p. 79
    {
        "subject": "minte", "tag": "Minte rapidă · SmartyClub",
        "title": "Harta progresului meu (spre gimnaziu!)",
        "rule_label": "Bifează ce stăpânești",
        "rule": "Bifează fiecare capitol pe măsură ce îl stăpânești bine - ele sunt temelia ta pentru <strong>clasa a V-a</strong>!",
        "tip": "Ești aproape de finalul ciclului primar - fii mândru de cât de departe ai ajuns!",
        "work_kicker": "Capitolele mele din clasa a IV-a", "work_class": "Clasa a IV-a · Progres",
        "body_html": """
        <div class="grid-2">
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Numere 0-1.000.000, rotunjire și cifre romane</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Toate ortogramele și semnele de punctuație</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Înmulțire cu 2 cifre, împărțire la 1-2 cifre, [ ]</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Cele 5 părți de vorbire (subst., adj., pron., num., verb)</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Metode de rezolvare a problemelor (segmente, mers invers, comparație)</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Predicatul, subiectul, acordul S-P, părți secundare</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--mate);"></div><span>Fracții, perimetru, arie, transformări de unități</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--ro);"></div><span>Rezumatul, compunerea narativă și descriptivă</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--minte);"></div><span>Calcul mental rapid și hărți mentale (Istorie/Geo)</span></div>
          <div class="check-item"><div class="chk-box" style="border-color:var(--minte);"></div><span>Strategia de 60 de minute pentru EN IV</span></div>
        </div>
        """,
        "trap": {"kind": "challenge", "head": "Când bifezi toate cele 10 căsuțe...", "custom_row": "<span>Ești 100% pregătit pentru <strong>clasa a V-a și gimnaziu</strong>! Felicitări pentru toți cei 5 ani de școală primară!</span>"},
    },
]
