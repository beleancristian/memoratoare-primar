"""Clasa a III-a RO - Partea II Limba si literatura romana (24 pagini, p. 42-65), OMEN 5003/2014."""
from visuals_svg import (base10_overview_svg, base10_two_digit_svg, abacus_svg, even_odd_pairs_svg, fraction_pie_svg, friendly_2d_svg, solid_3d_svg, ruler_cm_svg, perimeter_unrolled_svg, area_grid_svg, balance_scale_svg, seasons_wheel_svg, banknotes_svg, number_line_hops_svg, sentence_train_svg, word_family_tree_svg, CYAN, ROSE, LAV, HONEY, MINT)
from visuals_svg import communication_diagram_svg, verb_timeline_svg

PAGES = [
    # p. 42
    {
        "subject": "romana", "tag": "Limba română · Comunicare",
        "title": "Comunicarea: emițător, receptor, mesaj",
        "rule": "În orice comunicare există 3 elemente: <strong>emițătorul</strong> (cel care trimite mesajul), <strong>receptorul</strong> (cel care îl primește) și <strong>mesajul</strong> (informația transmisă).",
        "tip": "Într-un dialog, <strong>rolurile se schimbă mereu</strong>: când vorbești ești emițător, când asculți devii receptor!",
        "work_kicker": "Schema comunicării", "work_class": "Clasa a III-a · Comunicare",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Schema comunicării (cine transmite → ce → cui)</div>
          {communication_diagram_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Comunicare verbală</div><p class="desc">Prin <strong>cuvinte</strong> (orală = vorbită; scrisă = mesaje, cărți).</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Comunicare nonverbală</div><p class="desc">Prin <strong>gesturi, mimică, zâmbet</strong>, semne de circulație.</p></div>
        </div>
        """,
        "trap": {"no": "Comunicarea există doar când vorbim cu voce tare", "yes": "Există comunicare verbală (cuvinte) și nonverbală (gesturi, mimică, semne de circulație).", "note": "Un mesaj bun este clar, politicos și potrivit pentru cel care îl ascultă."},
    },
    # p. 43
    {
        "subject": "romana", "tag": "Limba română · Fonetică",
        "title": "Silaba, accentul și despărțirea la capăt de rând",
        "rule": "<strong>Accentul</strong> este rostirea mai apăsată a unei silabe dintr-un cuvânt. Uneori accentul schimbă complet înțelesul cuvântului (<em>cópii</em> ≠ <em>copíi</em>, <em>términă</em> ≠ <em>terminắ</em>)!",
        "tip": "La capăt de rând desparți <strong>doar pe silabe</strong> și NU lași niciodată o literă singură pe rând!",
        "work_kicker": "Cuvinte unde accentul schimbă sensul", "work_class": "Clasa a III-a · Fonetică",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Accent pe prima silabă</div><div class="ex"><strong>có</strong>-pii (foi trase la xerox)<br><strong>vé</strong>-se-lă (bucuroasă)<br><strong>tór</strong>-turi (prăjituri)</div></div>
          <div class="box-card"><div class="tag">Accent pe altă silabă</div><div class="ex">co-<strong>píi</strong> (fete și băieți)<br>ve-<strong>sé</strong>-lă (farfurii și oale)<br>tor-<strong>túri</strong> (chinuri)</div></div>
        </div>
        """,
        "trap": {"no": "Desparți „a-pă” la capăt de rând lăsând doar litera „a-”", "yes": "Treci tot cuvântul „apă” pe rândul următor!", "note": "Cuvintele de o singură silabă (urs, brad, ceas) nu se despart niciodată."},
    },
    # p. 44
    {
        "subject": "romana", "tag": "Limba română · Punctuație",
        "title": "Semnele de punctuație și ghilimelele („ ”)",
        "rule": "Pe lângă <strong>. ? ! , : -</strong>, în clasa a III-a folosim <strong>ghilimelele („ ”)</strong> ca să marcăm <strong>cuvintele exacte ale cuiva</strong>, un <strong>titlu</strong> sau gândurile unui personaj.",
        "tip": "În română, ghilimelele se deschid <strong>jos („)</strong> și se închid <strong>sus (”)</strong>!",
        "work_kicker": "Toate semnele de punctuație uzuale", "work_class": "Clasa a III-a · Punctuație",
        "body_html": """
        <table class="info-table">
          <tr><th>Semn</th><th>Când îl folosești</th><th>Exemplu</th></tr>
          <tr><td><strong>. ? !</strong></td><td>Final de propoziție (enunț / întrebare / mirare)</td><td>Vine vacanța!</td></tr>
          <tr><td><strong>,</strong></td><td>Enumerare, strigare, explicații scurte</td><td>Radu<strong>,</strong> ia cartea, caietul și pixul.</td></tr>
          <tr><td><strong>: și -</strong></td><td>Înainte de enumerare sau dialog / replică nouă</td><td>Mama spune<strong>:</strong> / <strong>-</strong> Bravo!</td></tr>
          <tr><td><strong>„ ”</strong></td><td>Citat exact, titluri, gânduri</td><td>Am citit <strong>„</strong>Amintiri din copilărie<strong>”</strong>.</td></tr>
        </table>
        """,
        "trap": {"no": "Pui virgulă între subiect și predicat („Copilul, citește.”)", "yes": "Nu se pune NICIODATĂ virgulă între cine face acțiunea și acțiune!", "note": "Verifică: „Copilul citește.” (fără virgulă!)."},
    },
    # p. 45 - Ortograme I
    {
        "subject": "romana", "tag": "Limba română · Ortograme",
        "title": "Ortograme I: s-a/sa, s-au/sau, într-un, dintr-un",
        "rule": "<strong>s-a / s-au</strong> + acțiune (<em>s-a dus, s-au jucat</em>). <strong>sa</strong> = a ei (<em>cartea sa</em>); <strong>sau</strong> = ori (<em>ceai sau lapte</em>). <strong>într-un, într-o, dintr-un, dintr-o</strong> au MEREU cratimă!",
        "tip": "Fă testul înlocuirii în 2 secunde: dacă merge „ori” sau „a ei”, scrie legat (fără cratimă)!",
        "work_kicker": "Recapitulare esențială", "work_class": "Clasa a III-a · Ortografie",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Cu cratimă</div><div class="ex">El <strong>s-a</strong> oprit <strong>într-un</strong> parc.<br>Ei <strong>s-au</strong> întors <strong>dintr-o</strong> excursie.</div></div>
          <div class="box-card"><div class="tag" style="color:var(--mate-dark);">Fără cratimă (legat)</div><div class="ex">Prietena <strong>sa</strong> (a ei) citește.<br>Mergi pe jos <strong>sau</strong> (ori) cu bicicleta?</div></div>
        </div>
        """,
        "trap": {"no": "întrun caiet · dintro poveste · colegii sau bucurat", "yes": "într-un caiet · dintr-o poveste · colegii s-au bucurat", "note": "„bucurat” e acțiune → deci „s-au” cu cratimă!"},
    },
    # p. 46 - Ortograme II
    {
        "subject": "romana", "tag": "Limba română · Ortograme",
        "title": "Ortograme II: l-a/la, i-a/ia, i-au/iau",
        "rule": "<strong>l-a, i-a, i-au</strong> sunt urmate de o <strong>acțiune</strong> (<em>l-a văzut, i-a dat, i-au spus</em>). <strong>la</strong> arată locul (<em>la școală</em>); <strong>ia / iau</strong> vin de la „a lua” (<em>Eu iau, el ia</em>)!",
        "tip": "Dacă poți înlocui cu <strong>„prind / cumpăr”</strong> (<em>Eu iau un măr</em>), scrii legat (<strong>ia / iau</strong>)!",
        "work_kicker": "Comparație directă", "work_class": "Clasa a III-a · Ortografie",
        "body_html": """
        <table class="info-table">
          <tr><th>Cu cratimă (+ acțiune)</th><th>Legat (loc / „a lua”)</th></tr>
          <tr><td><strong>l-a:</strong> Tata <strong>l-a ajutat</strong> pe Vlad.</td><td><strong>la:</strong> Mergem <strong>la</strong> bunici <strong>la</strong> ora 5.</td></tr>
          <tr><td><strong>i-a:</strong> Mara <strong>i-a oferit</strong> un desen.</td><td><strong>ia:</strong> <strong>Ia</strong> penarul! · <strong>Ia</strong> uite ce frumos!</td></tr>
          <tr><td><strong>i-au:</strong> Colegii <strong>i-au cântat</strong> „La mulți ani”.</td><td><strong>iau:</strong> Eu <strong>iau</strong> caietul. · Ei <strong>iau</strong> o pauză.</td></tr>
        </table>
        """,
        "trap": {"no": "Eu i-au ghiozdanul · Copiii iau adus flori", "yes": "Eu iau ghiozdanul (a lua) · Copiii i-au adus flori (acțiune: adus)!", "note": "Când „iau” este el însuși acțiunea (a lua), se scrie legat!"},
    },
    # p. 47 - Ortograme III
    {
        "subject": "romana", "tag": "Limba română · Ortograme",
        "title": "Ortograme III: ne-a/nea, ne-am/neam, m-a/ma, v-a/va",
        "rule": "<strong>ne-a, ne-am, m-a, v-a</strong> stau lângă o <strong>acțiune</strong> (<em>ne-a spus, m-a chemat, v-a plăcut</em>). <strong>va</strong> legat arată <strong>viitorul</strong> (<em>va ninge, va veni</em>)!",
        "tip": "Atenție mare la <strong>va / v-a</strong>: <em>El <strong>va</strong> pleca mâine</em> (viitor, legat) vs <em>Vă + a → <strong>V-a</strong> plăcut filmul?</em> (trecut, cratimă)!",
        "work_kicker": "Cele 4 perechi explicate clar", "work_class": "Clasa a III-a · Ortografie",
        "body_html": """
        <table class="info-table">
          <tr><th>Cu cratimă (trecut / + acțiune)</th><th>Legat (alt sens / viitor)</th></tr>
          <tr><td><strong>ne-a / ne-am:</strong> Ne-a dat · Ne-am jucat.</td><td><strong>nea</strong> (= zăpadă) · <strong>neam</strong> (= rudă)</td></tr>
          <tr><td><strong>m-a:</strong> Bunica <strong>m-a</strong> îmbrățișat.</td><td><strong>ma:</strong> nu există singur (doar în cuvinte: <em>mama</em>)</td></tr>
          <tr><td><strong>v-a:</strong> Învățătoarea <strong>v-a</strong> lăudat (pe voi).</td><td><strong>va:</strong> Mâine <strong>va</strong> fi soare (viitor!).</td></tr>
        </table>
        """,
        "trap": {"no": "Mâine v-a ploua · El va spus adevărul", "yes": "Mâine va ploua (viitor!) · El v-a spus adevărul (vouă + a spus)!", "note": "Dacă acțiunea se întâmplă în viitor („mâine”), scrii mereu „va” legat!"},
    },
    # p. 48 - Ortograme IV
    {
        "subject": "romana", "tag": "Limba română · Ortograme",
        "title": "Ortograme IV: cea/ce-a, cel/ce-l, c-a/ca, n-ai/nai",
        "rule": "Când <strong>ce-a, ce-l, c-a, n-ai</strong> au cratimă, ele leagă <strong>două cuvinte</strong> (<em>ce + a, ce + îl, că + a, nu + ai</em>). Legat (<strong>cea, cel, ca, nai</strong>) este un singur cuvânt!",
        "tip": "Test rapid: desfă cuvântul! Dacă are sens <strong>„nu ai”</strong> → scrie <strong>n-ai</strong>. Dacă e instrument muzical → <strong>nai</strong>!",
        "work_kicker": "Cum le deosebești pe loc", "work_class": "Clasa a III-a · Ortografie",
        "body_html": """
        <table class="info-table">
          <tr><th>Cu cratimă (2 cuvinte legate)</th><th>Legat (1 singur cuvânt)</th></tr>
          <tr><td><strong>ce-a</strong> (= ce + a): Uite <strong>ce-a</strong> desenat!</td><td><strong>cea:</strong> <strong>Cea</strong> mai bună carte.</td></tr>
          <tr><td><strong>ce-l</strong> (= ce + îl): Știu <strong>ce-l</strong> bucură.</td><td><strong>cel:</strong> <strong>Cel</strong> mai rapid alergător.</td></tr>
          <tr><td><strong>c-a</strong> (= că + a): A zis <strong>c-a</strong> venit.</td><td><strong>ca:</strong> Alb <strong>ca</strong> zăpada.</td></tr>
          <tr><td><strong>n-ai</strong> (= nu + ai): <strong>N-ai</strong> uitat caietul?</td><td><strong>nai:</strong> Cântă la <strong>nai</strong> (instrument).</td></tr>
        </table>
        """,
        "trap": {"no": "Ce-a mai frumoasă zi · Nu știu cea făcut", "yes": "Cea mai frumoasă zi · Nu știu ce-a făcut (ce + a făcut)!", "note": "Când urmează „mai” (cea mai, cel mai), se scrie ÎNTOTDEAUNA legat!"},
    },
    # p. 49 - Sinonime si antonime
    {
        "subject": "romana", "tag": "Limba română · Vocabular",
        "title": "Sinonime și antonime",
        "rule": "<strong>Sinonimele</strong> sunt cuvinte cu formă diferită și <strong>același înțeles</strong> (sau foarte apropiat). <strong>Antonimele</strong> sunt cuvinte cu <strong>înțeles opus</strong>.",
        "tip": "O regulă importantă: sinonimul și antonimul trebuie să fie <strong>aceeași parte de vorbire</strong> (verb cu verb: <em>a urca ≠ a coborî</em>; adjectiv cu adjectiv: <em>cald ≠ rece</em>)!",
        "work_kicker": "Exemple pentru compuneri bogate", "work_class": "Clasa a III-a · Vocabular",
        "body_html": """
        <div class="grid-2">
          <div class="box-card" style="border-top:2pt solid var(--ok);"><div class="tag" style="color:var(--ok);">Sinonime (același sens)</div><p class="desc" style="line-height:1.6;">• curajos = viteaz = neînfricat<br>• a privi = a se uita = a zări<br>• taină = secret · dar = cadou<br>• vesel = bucuros = voios</p></div>
          <div class="box-card" style="border-top:2pt solid var(--ro);"><div class="tag">Antonime (sens opus)</div><p class="desc" style="line-height:1.6;">• curajos ≠ fricos (laș)<br>• a câștiga ≠ a pierde<br>• prieten ≠ dușman<br>• adevăr ≠ minciună</p></div>
        </div>
        """,
        "trap": {"no": "Sinonimele se folosesc doar la exerciții", "yes": "În compuneri, sinonimele te ajută să NU repeți același cuvânt în 3 propoziții la rând!", "note": "În loc de „copilul... copilul... copilul”, folosește „băiatul / micul explorator / el”."},
    },
    # p. 50 - Sens propriu / figurat + familia
    {
        "subject": "romana", "tag": "Limba română · Vocabular",
        "title": "Sens propriu, sens figurat și familia de cuvinte",
        "rule": "<strong>Sensul propriu</strong> este înțelesul obișnuit al cuvântului (<em>inimă de om</em>). <strong>Sensul figurat</strong> este un înțeles poetic, neobișnuit (<em>inima pădurii, inimă de aur</em>).",
        "tip": "<strong>Familia de cuvinte</strong> strânge toate cuvintele formate din aceeași rădăcină, cu legătură de înțeles: <em>lemn → lemnar, lemnărie, a înlemni</em>.",
        "work_kicker": "Comparație: sens propriu vs sens figurat", "work_class": "Clasa a III-a · Vocabular",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2.2mm;">
          <div class="tag">Copacul familiei de cuvinte (aceeași rădăcină + legătură de sens)</div>
          {word_family_tree_svg("lemn-", ["lemn", "lemnar", "lemnărie", "a înlemni"])}
        </div>
        <table class="info-table">
          <tr><th>Cuvânt</th><th>Sens propriu</th><th>Sens figurat (poetic)</th></tr>
          <tr><td><strong>aur</strong></td><td>Inel din <strong>aur</strong>.</td><td>Inimă de <strong>aur</strong>.</td></tr>
          <tr><td><strong>covor</strong></td><td><strong>Covor</strong> în cameră.</td><td><strong>Covor</strong> de frunze.</td></tr>
        </table>
        """,
        "trap": {"no": "„Pădure” și „pălărie” sunt din aceeași familie", "yes": "Familia lui „pădure”: pădurice, pădurar, împădurit (aceeași rădăcină + legătură de sens!)", "note": "Sensul figurat face compunerile mult mai frumoase și expresive."},
    },
    # p. 52 (OMEN 5003/2014: Cuvinte cu aceeasi forma si inteles diferit - omonime)
    {
        "subject": "romana", "tag": "Limba română · Vocabular",
        "title": "Cuvinte cu aceeași formă și înțeles diferit (omonime)",
        "rule": "Există cuvinte care <strong>se scriu și se pronunță la fel</strong>, dar au <strong>înțelesuri complet diferite</strong> (se numesc <strong>omonime</strong>). Doar <strong>propoziția</strong> îți spune despre ce e vorba!",
        "tip": "Când întâlnești un cuvânt cu mai multe înțelesuri, uită-te la cuvintele din jurul lui ca să îi afli sensul!",
        "work_kicker": "4 perechi celebre de omonime", "work_class": "Clasa a III-a · Vocabular",
        "body_html": """
        <table class="info-table">
          <tr><th>Cuvântul</th><th>Înțelesul 1</th><th>Înțelesul 2</th></tr>
          <tr><td><strong>lac</strong></td><td>Înotăm în <strong>lac</strong>. (apă)</td><td>Dăm ușa cu <strong>lac</strong>. (vopsea)</td></tr>
          <tr><td><strong>broască</strong></td><td><strong>Broasca</strong> sare în iaz. (animal)</td><td>Am reparat <strong>broasca</strong> ușii. (încuietoare)</td></tr>
          <tr><td><strong>toc</strong></td><td>Am pus ochelarii în <strong>toc</strong>. (cutie)</td><td>Pantofii au <strong>toc</strong> înalt. / <strong>Toc</strong> zarzavat.</td></tr>
          <tr><td><strong>cer</strong></td><td>Pe <strong>cer</strong> sunt nori. (boltă)</td><td><strong>Cer</strong> politicos ajutor. (acțiune)</td></tr>
        </table>
        """,
        "trap": {"no": "Confunzi omonimele cu sinonimele", "yes": "Sinonime = forme DIFERITE, același sens (vesel = bucuros). Omonime = ACEEAȘI formă, sensuri DIFERITE (lac / lac)!", "note": "Un joc grozav: inventează două propoziții diferite cu „mai”, „vin” sau „poartă”."},
    },
    # p. 53 - Substantivul I
    {
        "subject": "romana", "tag": "Părți de vorbire · 1/4",
        "title": "Substantivul I: comun și propriu",
        "rule": "<strong>Substantivul</strong> este partea de vorbire care denumește <strong>ființe</strong> (copil, lup), <strong>lucruri</strong> (carte, masă) și <strong>fenomene ale naturii</strong> (ploaie, vânt, fulger).",
        "tip": "<strong>Substantivele comune</strong> denumesc lucruri de același fel (<em>oraș, băiat</em> - literă mică). <strong>Substantivele proprii</strong> denumesc o singură ființă sau un singur loc anume (<em>Târgu Mureș, Vlad</em> - MEREU cu literă mare!).",
        "work_kicker": "Cum recunoști substantivul (testul de 2 secunde)", "work_class": "Clasa a III-a · Gramatică",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Substantive COMUNE</div><p class="desc">Ființe: <em>elev, pisică, albină</em><br>Lucruri: <em>caiet, pădure, pod</em><br>Fenomene: <em>ninsoare, tunet, ger</em></p></div>
          <div class="box-card"><div class="tag">Substantive PROPRII (literă mare!)</div><p class="desc">Oameni: <em>Mara, Mihai Eminescu</em><br>Locuri: <em>Mureș, Sighișoara, Carpați</em><br>Animale/Sărbători: <em>Grivei, Crăciun</em></p></div>
        </div>
        <div class="box-card" style="background:var(--ro-pale); border-color:var(--ro-badge);">
          <p class="desc" style="color:var(--ink);"><strong>Test rapid:</strong> Poți pune în față <strong>„un / o / niște”</strong> sau îl poți număra (1 carte, 2 cărți)? Atunci e <strong>substantiv</strong>!</p>
        </div>
        """,
        "trap": {"no": "„ploaie” sau „vânt” nu sunt substantive pentru că nu le poți ține în mână", "yes": "Fenomenele naturii (ploaie, zăpadă, furtună, ger) SUNT substantive!", "note": "Substantivul propriu se scrie cu literă mare oriunde apare în propoziție."},
    },
    # p. 52 - Substantivul II
    {
        "subject": "romana", "tag": "Părți de vorbire · 1/4",
        "title": "Substantivul II: numărul și genul",
        "rule": "Substantivul are <strong>2 numere</strong>: <strong>singular</strong> (unul singur: <em>floare</em>) și <strong>plural</strong> (mai multe: <em>flori</em>). Și are <strong>3 genuri</strong>: <strong>masculin, feminin, neutru</strong>.",
        "tip": "<strong>Trucul care nu dă greș pentru gen:</strong> numără substantivul cu <strong>1 și 2</strong>!<br>un / doi = <strong>M</strong> · o / două = <strong>F</strong> · un / două = <strong>N</strong>!",
        "work_kicker": "Tabelul genurilor (testul 1 - 2)", "work_class": "Clasa a III-a · Gramatică",
        "body_html": """
        <div class="grid-3">
          <div class="box-card" style="border-top:2pt solid var(--mate);">
            <div class="tag">Masculin (M)</div>
            <div class="big" style="font-size:12pt; color:var(--mate-dark);">un ... / doi ...</div>
            <div class="ex">un elev / doi elevi<br>un brad / doi brazi</div>
          </div>
          <div class="box-card" style="border-top:2pt solid var(--ro);">
            <div class="tag">Feminin (F)</div>
            <div class="big" style="font-size:12pt; color:var(--ro-dark);">o ... / două ...</div>
            <div class="ex">o floare / două flori<br>o carte / două cărți</div>
          </div>
          <div class="box-card" style="border-top:2pt solid var(--minte);">
            <div class="tag">Neutru (N)</div>
            <div class="big" style="font-size:12pt; color:var(--minte-dark);">un ... / două ...</div>
            <div class="ex">un caiet / două caiete<br>un oraș / două orașe</div>
          </div>
        </div>
        """,
        "trap": {"no": "„caiet” este masculin pentru că zicem „un caiet”", "yes": "„un caiet / DOUĂ caiete” → genul NEUTRU (un / două)!", "note": "Nu te opri la „un”! Verifică mereu și pluralul (doi sau două?)."},
    },
    # p. 53 - Adjectivul
    {
        "subject": "romana", "tag": "Părți de vorbire · 2/4",
        "title": "Adjectivul (însușirea) și acordul lui",
        "rule": "<strong>Adjectivul</strong> este partea de vorbire care arată <strong>însușirea unui substantiv</strong> (răspunde la: <em>Cum este? Ce fel de?</em>). El se <strong>acordă în gen și număr</strong> cu substantivul pe care îl însoțește!",
        "tip": "Adjectivul e „cameleonul” gramaticii: își schimbă forma după substantiv (<em>băiat <strong>harnic</strong> → fată <strong>harnică</strong> → copii <strong>harnici</strong></em>)!",
        "work_kicker": "Cum recunoști și acorzi adjectivul", "work_class": "Clasa a III-a · Gramatică",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">Însușiri (culori, mărimi, calități)</div>
            <p class="desc">• culoare: <em>roșu, auriu, verde</em><br>• mărime/formă: <em>mare, rotund, înalt</em><br>• caracter: <em>vesel, bun, curajos</em></p>
          </div>
          <div class="box-card">
            <div class="tag">Acordul (se ia după substantiv!)</div>
            <div class="ex">cer <strong>senin</strong> (N, sg.)<br>mare <strong>senină</strong> (F, sg.)<br>zile <strong>senine</strong> (F, pl.)</div>
          </div>
        </div>
        """,
        "trap": {"no": "„codru verde” - crezi că adjectivul stă mereu DUPĂ substantiv", "yes": "Poate sta și ÎNAINTE („frumoasa poveste”, „mândrul soare” - atenție la scriere: „frumoșii copii” cu doi „i”)!", "note": "Când adjectivul stă înaintea unui substantiv masculin la plural, primește doi „i”: „harnicii elevi”."},
    },
    # p. 54 - Pronumele personal
    {
        "subject": "romana", "tag": "Părți de vorbire · 3/4",
        "title": "Pronumele personal și de politețe",
        "rule": "<strong>Pronumele</strong> este partea de vorbire care <strong>ține locul unui substantiv</strong> (ca să nu repetăm mereu același nume). Are <strong>3 persoane</strong> (I, a II-a, a III-a) și 2 numere.",
        "tip": "<strong>Pronumele de politețe</strong> arată respectul față de adulți sau necunoscuți: <strong>dumneata, dumneavoastră, dumnealui, dumneaei</strong>.",
        "work_kicker": "Tabelul pronumelor personale", "work_class": "Clasa a III-a · Gramatică",
        "body_html": """
        <table class="info-table" style="text-align:center;">
          <tr><th>Persoana</th><th style="text-align:center;">Singular (o persoană)</th><th style="text-align:center;">Plural (mai multe)</th><th>Cine este?</th></tr>
          <tr><td><strong>Persoana I</strong></td><td><strong>eu</strong></td><td><strong>noi</strong></td><td style="text-align:left;">cel care vorbește</td></tr>
          <tr><td><strong>Persoana a II-a</strong></td><td><strong>tu</strong></td><td><strong>voi</strong></td><td style="text-align:left;">cel cu care vorbim</td></tr>
          <tr><td><strong>Persoana a III-a</strong></td><td><strong>el, ea</strong> (gen M/F)</td><td><strong>ei, ele</strong> (gen M/F)</td><td style="text-align:left;">cel despre care vorbim</td></tr>
        </table>
        """,
        "trap": {"no": "„eu” și „tu” au gen masculin sau feminin", "yes": "DOAR persoana a III-a (el/ea, ei/ele) are gen!", "note": "Persoana I (eu, noi) și a II-a (tu, voi) nu au gen."},
    },
    # p. 55 - Verbul I
    {
        "subject": "romana", "tag": "Părți de vorbire · 4/4",
        "title": "Verbul I: acțiunea, starea, existența",
        "rule": "<strong>Verbul</strong> este partea de vorbire care arată <strong>acțiunea</strong> (<em>aleargă, scrie</em>), <strong>starea</strong> (<em>doarme, stă, tace</em>) sau <strong>existența</strong> (<em>este, se află</em>).",
        "tip": "Întrebarea rapidă pentru verb: <strong>„Ce face?”</strong>. Verbul are <strong>persoană</strong> (eu citesc, tu citești, el citește) și <strong>număr</strong> (sg. / pl.).",
        "work_kicker": "Cele 3 feluri de verbe", "work_class": "Clasa a III-a · Gramatică",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">Acțiune</div><div class="ex">citesc · desenează · sar · cântăm</div></div>
          <div class="box-card"><div class="tag">Stare</div><div class="ex">doarme · așteaptă · stă · se bucură</div></div>
          <div class="box-card"><div class="tag">Existență</div><div class="ex">este · sunt · există · se află</div></div>
        </div>
        """,
        "trap": {"no": "„este” sau „doarme” nu sunt verbe, pentru că nu te miști", "yes": "Și „este” (existență), și „doarme” (stare) SUNT verbe!", "note": "Fără verb, o propoziție nu poate avea acțiune (nu are predicat)."},
    },
    # p. 56 - Verbul II: timpurile
    {
        "subject": "romana", "tag": "Părți de vorbire · 4/4",
        "title": "Verbul II: timpurile (trecut, prezent, viitor)",
        "rule": "Timpul verbului arată <strong>CÂND</strong> se petrece acțiunea: <strong>trecut</strong> (ieri), <strong>prezent</strong> (acum) sau <strong>viitor</strong> (mâine).",
        "tip": "Pune în gând cuvântul <strong>ieri / acum / mâine</strong> în fața verbului ca să afli timpul într-o secundă!",
        "work_kicker": "Exemplu: verbul „a citi” la toate cele 3 timpuri", "work_class": "Clasa a III-a · Gramatică",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Axa timpului (când se petrece acțiunea?)</div>
          {verb_timeline_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Trecut (ieri)</div><p class="desc">am scris, scriam, scrisei</p></div>
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Prezent (acum)</div><p class="desc">scriu, citești, aleargă</p></div>
          <div class="box-card" style="padding:1.4mm 1.6mm;"><div class="tag">Viitor (mâine)</div><p class="desc">voi scrie, o să scriu</p></div>
        </div>
        """,
        "trap": {"no": "Scrii „voi fi citit” sau confunzi „citeam” cu prezentul", "yes": "„ieri citeam” → TRECUT! „acum citesc” → PREZENT!", "note": "Testul cu „ieri / acum / mâine” funcționează la orice verb."},
    },
    # p. 57 - Propozitia
    {
        "subject": "romana", "tag": "Limba română · Sintaxă",
        "title": "Propoziția simplă și cea dezvoltată",
        "rule": "<strong>Propoziția simplă</strong> are doar părțile esențiale: <strong>cine face acțiunea</strong> și <strong>ce face</strong> (<em>Vântul bate.</em>). <strong>Propoziția dezvoltată</strong> adaugă detalii (<em>Vântul rece bate puternic prin pădure.</em>).",
        "tip": "Poți <strong>dezvolta</strong> o propoziție punând întrebări: <em>Cum? Unde? Când? Ce?</em> Și o poți <strong>simplifica</strong> tăind detaliile până rămân doar cele 2 cuvinte de bază!",
        "work_kicker": "De la simplu la dezvoltat", "work_class": "Clasa a III-a · Propoziția",
        "body_html": f"""
        <div class="box-card" style="padding:2mm 2.2mm;">
          <div class="tag">Trenulețul propoziției (simplă → dezvoltată)</div>
          {sentence_train_svg()}
        </div>
        <div class="box-card" style="padding:1.8mm 2.4mm; background:var(--ro-pale); border-color:var(--ro-badge);">
          <p class="desc"><strong>Simplă (S + P):</strong> Copilul citește. &nbsp;→&nbsp; <strong>Dezvoltată:</strong> Copilul <em>harnic</em> citește <em>o carte</em> <em>în parc</em>.</p>
        </div>
        """,
        "trap": {"no": "„Elevii silitori din clasa a III-a.” (fără verb = nu e propoziție!)", "yes": "Orice propoziție are obligatoriu un VERB!", "note": "Când simplifici o propoziție, nu tăia niciodată verbul."},
    },
    # p. 58 - Textul narativ
    {
        "subject": "romana", "tag": "Limba română · Lectură",
        "title": "Textul narativ: momentele și elementele",
        "rule": "Textul narativ relatează <strong>întâmplări într-o ordine logică</strong>, cu <strong>personaje</strong>, <strong>timp</strong> și <strong>spațiu (loc)</strong>.",
        "tip": "Când analizezi un text narativ, notează rapid 4 întrebări pe ciornă: <strong>Când? Unde? Cine? Ce se întâmplă?</strong>",
        "work_kicker": "Structura în 3 părți", "work_class": "Clasa a III-a · Lectură",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">1. Introducere</div><p class="desc">Când? Unde? Cine sunt personajele? (situația de la început)</p></div>
          <div class="box-card"><div class="tag">2. Cuprins</div><p class="desc">Întâmplarea principală, obstacolul, dialogurile și acțiunile.</p></div>
          <div class="box-card"><div class="tag">3. Încheiere</div><p class="desc">Cum se rezolvă totul și învățătura poveștii.</p></div>
        </div>
        """,
        "trap": {"no": "Confunzi autorul cu personajul principal", "yes": "Autorul e omul care a scris textul; personajul trăiește în poveste!", "note": "Uneori povestea e spusă la persoana I („eu”), dar autorul și povestitorul sunt roluri diferite."},
    },
    # p. 59 - Portretul personajului
    {
        "subject": "romana", "tag": "Limba română · Lectură",
        "title": "Portretul fizic și moral al unui personaj",
        "rule": "<strong>Însușirile fizice</strong> spun cum arată personajul pe dinafară (<em>înalt, ochi albaștri, păr cârlionțat</em>). <strong>Însușirile morale</strong> arată cum este pe dinăuntru (<em>harnic, curajos, sincer, generos</em>).",
        "tip": "Însușirile morale reies cel mai bine din <strong>faptele și vorbele personajului</strong>, chiar dacă autorul nu le numește direct!",
        "work_kicker": "Cum caracterizezi un personaj în 2 minute", "work_class": "Clasa a III-a · Lectură",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Portret FIZIC (ce vezi)</div><p class="desc">Vârstă, înălțime, chip, ochi, păr, îmbrăcăminte (<em>„avea ochi senini și zâmbet cald”</em>).</p></div>
          <div class="box-card"><div class="tag">Portret MORAL (ce face / simte)</div><p class="desc">Calități și defecte dovedite prin fapte (<em>„și-a ajutat colegul → e săritor și bun”</em>).</p></div>
        </div>
        """,
        "trap": {"no": "Scrii „e bun” fără să spui de ce", "yes": "Dovedești fiecare însușire cu o faptă din text: „Este curajos, deoarece...”", "note": "O caracterizare bună combină 2-3 însușiri cu exemple concrete din poveste."},
    },
    # p. 60 - Planul de idei
    {
        "subject": "romana", "tag": "Limba română · Lectură",
        "title": "Ideile principale și planul simplu de idei",
        "rule": "<strong>Ideea principală</strong> spune <strong>cel mai important lucru</strong> dintr-un fragment, într-o singură propoziție scurtă. Toate ideile principale puse în ordine formează <strong>planul simplu de idei</strong>.",
        "tip": "Întreabă-te după fiecare fragment: <em>„Dacă ar trebui să povestesc paragraful ăsta într-o singură propoziție, ce aș zice?”</em>",
        "work_kicker": "Cum scoți ideea principală (3 reguli)", "work_class": "Clasa a III-a · Planul de idei",
        "body_html": """
        <div class="step-list">
          <div class="step-item"><div class="step-dot">1</div><p>Împarți textul în fragmente logice (de obicei după alineate / schimbări de loc sau acțiune).</p></div>
          <div class="step-item"><div class="step-dot">2</div><p>Elimini detaliile mărunte și dialogurile; păstrezi doar <strong>acțiunea centrală</strong>.</p></div>
          <div class="step-item"><div class="step-dot">3</div><p>Formulezi o propoziție scurtă și clară (sau un titlu), numerotată: <strong>1. ... 2. ... 3. ...</strong></p></div>
        </div>
        """,
        "trap": {"no": "Copiezi primele 3 rânduri din fragment ca idee principală", "yes": "Ideea principală e o SINGURĂ propoziție scurtă, cu cuvintele tale!", "note": "Planul simplu de idei este scheletul după care poți povesti tot textul fără să uiți nimic."},
    },
    # p. 61 - Povestirea
    {
        "subject": "romana", "tag": "Limba română · Redactare",
        "title": "Povestirea unui text (fără dialog copiat)",
        "rule": "A povesti un text înseamnă să spui <strong>întâmplările pe scurt, cu cuvintele tale</strong>, la <strong>persoana a III-a</strong>, transformând dialogul în povestire!",
        "tip": "<strong>Transformarea dialogului:</strong><br><em>- Vino repede! a strigat Ana.</em> → <strong>Ana l-a chemat repede.</strong>",
        "work_kicker": "Cum transformi dialogul în povestire", "work_class": "Clasa a III-a · Redactare",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">În text (cu dialog)</div><div class="ex">- Unde mergi, bunicule? întrebă Dan.<br>- Merg în livadă, răspunse el.</div></div>
          <div class="box-card" style="background:var(--ok-pale); border-color:#C3E4AF;"><div class="tag" style="color:var(--ok);">În povestire (fără dialog!)</div><div class="ex">Dan l-a întrebat pe bunic unde merge, iar acesta i-a răspuns că pleacă în livadă.</div></div>
        </div>
        """,
        "trap": {"no": "Copiezi replicile cu linia de dialog în povestire", "yes": "În povestire NU folosim linii de dialog - spunem ce au vorbit personajele!", "note": "Urmează ordinea planului de idei și păstrează același timp al verbelor (trecut sau prezent)."},
    },
    # p. 62 - Text liric si informativ
    {
        "subject": "romana", "tag": "Limba română · Lectură",
        "title": "Textul liric (poezia) și textul informativ",
        "rule": "<strong>Textul liric</strong> (poezia) transmite emoții prin versuri, strofe și rimă. <strong>Textul informativ</strong> (nonliterar) oferă informații reale din reviste, enciclopedii, orare, tabele.",
        "tip": "La textul informativ nu inventezi - cauți <strong>dovada exactă în text</strong> și formulezi răspunsuri complete!",
        "work_kicker": "Comparație: Literar vs. informativ", "work_class": "Clasa a III-a · Tipuri de texte",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Text literar (poveste / poezie)</div><p class="desc">• Scop: să ne emoționeze și să ne încânte.<br>• Conține imagini frumoase, personaje, sens figurat.</p></div>
          <div class="box-card"><div class="tag">Text informativ (nonliterar)</div><p class="desc">• Scop: să ne informeze exact.<br>• Conține fapte reale, cifre, definiții, tabele, orare.</p></div>
        </div>
        """,
        "trap": {"no": "Cauți „personaje” într-un articol despre planete", "yes": "Articolul despre planete e text informativ (fapte reale, nu personaje!)", "note": "Când citești un orar sau un pliant, citești tot un text nonliterar."},
    },
    # p. 63 - Compunerea narativa
    {
        "subject": "romana", "tag": "Limba română · Redactare",
        "title": "Compunerea narativă (cele 3 părți)",
        "rule": "O compunere bună are <strong>un titlu potrivit</strong> și <strong>3 părți clar despărțite prin alineate</strong>: Introducere (2-3 propoziții), Cuprins (partea cea mai lungă) și Încheiere (concluzia / sentimentul tău).",
        "tip": "Îmbogățește compunerea cu <strong>2-3 expresii frumoase</strong> (ex.: <em>soare blând, covor de frunze, a zâmbit cu gura până la urechi</em>) și un scurt dialog!",
        "work_kicker": "Scheletul unei compuneri pentru calificativul FB", "work_class": "Clasa a III-a · Compunere",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">1. Introducere</div><p class="desc">Când? Unde? Cine? (ex.: <em>Într-o sâmbătă senină de toamnă, am plecat cu familia în pădure.</em>)</p></div>
          <div class="box-card"><div class="tag">2. Cuprins</div><p class="desc">Ce s-a întâmplat pas cu pas + o mică provocare / surpriză + 2 replici de dialog.</p></div>
          <div class="box-card"><div class="tag">3. Încheiere</div><p class="desc">Cum s-a terminat ziua și ce ai simțit (<em>Nu voi uita niciodată acea aventură!</em>).</p></div>
        </div>
        """,
        "trap": {"no": "Scrii tot textul într-un singur bloc, fără alineate", "yes": "Fiecare parte (Introducere, Cuprins, Încheiere) începe cu ALINEAT nou!", "note": "Recitește compunerea la final ca să verifici ortogramele și să scoți repetițiile."},
    },
    # p. 64 - Scrisoarea, cartea postala, invitatia
    {
        "subject": "romana", "tag": "Limba română · Scriere funcțională",
        "title": "Scrisoarea, cartea poștală și invitația",
        "rule": "Fiecare are un format clar: <strong>scrisoarea</strong> are loc și dată, adresare, cuprins, încheiere și semnătură. <strong>Invitația</strong> răspunde la: <em>Cine? Ce? Când? Unde?</em>",
        "tip": "Pe <strong>cartea poștală</strong> (vedere): în stânga scrii mesajul scurt, iar în dreapta scrii <strong>adresa destinatarului</strong>!",
        "work_kicker": "Elementele obligatorii ale scrisorii și invitației", "work_class": "Clasa a III-a · Scriere",
        "body_html": """
        <div class="grid-2">
          <div class="paper-sheet">
            <div class="tag" style="color:var(--ro-dark);">Scrisoarea</div>
            <div class="r">Târgu Mureș, 15 mai 2026</div>
            <div><strong>Dragă bunicule,</strong></div>
            <div>Îți scriu să îți spun că am luat FB la test...</div>
            <div class="r" style="color:var(--ink);"><strong>Cu drag, Radu</strong></div>
          </div>
          <div class="paper-sheet">
            <div class="tag" style="color:var(--mate-dark);">Invitația</div>
            <div class="c">INVITAȚIE</div>
            <div>Te invit la ziua mea de naștere!</div>
            <div><strong>Când?</strong> Sâmbătă, ora 16:00</div>
            <div><strong>Unde?</strong> Str. Florilor nr. 8 · <strong>Mara</strong></div>
          </div>
        </div>
        """,
        "trap": {"no": "Uiți locul și data la scrisoare sau ora la invitație", "yes": "Scrisoare = Loc, dată + Adresare + Conținut + Încheiere + Semnătură", "note": "După „Dragă bunicule,” pui virgulă și treci pe rând nou!"},
    },
    # p. 65 - Jurnalul si afisul
    {
        "subject": "romana", "tag": "Limba română · Scriere funcțională",
        "title": "Jurnalul și afișul",
        "rule": "<strong>Jurnalul</strong> este un caiet personal în care notezi, pe zile, întâmplări și ce ai simțit (la persoana I: <em>eu</em>). <strong>Afișul</strong> anunță public un eveniment cu titlu mare și detalii clare.",
        "tip": "O pagină de jurnal începe mereu cu <strong>data</strong> (ex.: <em>Marți, 12 octombrie</em>) și formula <strong>„Dragă jurnalule,”</strong>.",
        "work_kicker": "Cele 2 modele funcționale", "work_class": "Clasa a III-a · Scriere",
        "body_html": """
        <div class="grid-2">
          <div class="paper-sheet">
            <div class="tag" style="color:var(--minte-dark);">Pagină de jurnal</div>
            <div class="r">Vineri, 10 aprilie</div>
            <div><strong>Dragă jurnalule,</strong></div>
            <div>Azi am mers cu clasa la grădina zoologică. Cel mai mult mi-au plăcut girafele...</div>
          </div>
          <div class="paper-sheet">
            <div class="tag" style="color:var(--ro-dark);">Afișul</div>
            <div class="c">TÂRGUL DE CĂRȚI AL ȘCOLII</div>
            <div><strong>Când?</strong> Joi, 22 aprilie, 10:00-13:00</div>
            <div><strong>Unde?</strong> Curtea școlii</div>
            <div><strong>Organizator:</strong> Clasa a III-a B</div>
          </div>
        </div>
        """,
        "trap": {"no": "Scrii un roman întreg pe un afiș", "yes": "Afișul trebuie să fie scurt, aerisit și lizibil de la distanță (CE, CÂND, UNDE, CINE)!", "note": "În jurnal poți scrie sincer despre emoțiile tale - e spațiul tău personal."},
    },
]
