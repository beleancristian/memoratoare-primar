from visuals_svg import communication_diagram_svg, verb_timeline_svg, sentence_map_svg
from visuals_svg import (story_mountain_svg, poem_anatomy_svg, functional_card_svg)
"""Clasa a IV-a RO - Partea II Limba si literatura romana (26 pagini, p. 44-69), OMEN 5003/2014."""

PAGES = [
    # p. 44
    {
        "subject": "romana", "tag": "Limba română · Comunicare",
        "title": "Comunicarea, dialogul și exprimarea opiniei",
        "rule": "Într-o situație de comunicare avem <strong>emițător, receptor, mesaj</strong> și <strong>cod</strong> (limba vorbită/scrisă sau gesturi). Când îți exprimi <strong>opinia</strong>, spui ce crezi ȘI aduci un <strong>argument (de ce)</strong>!",
        "tip": "Formula opiniei de nota 10: <strong>„Consider că... deoarece... De exemplu, în text...”</strong>",
        "work_kicker": "Cum construiești o opinie convingătoare", "work_class": "Clasa a IV-a · Comunicare",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Circuitul comunicării eficiente</div>
          {communication_diagram_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Exprimarea opiniei (O-R-E)</div><p class="desc"><strong>Opinie</strong> („Cred că...”) + <strong>Motiv</strong> („pentru că...”) + <strong>Exemplu</strong>.</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Dialog politicos</div><p class="desc">Asculți fără să întrerupi, răspunzi la subiect și argumentezi calm.</p></div>
        </div>
        """,
        "trap": {"no": "„Îmi place personajul pentru că e bun.” (prea vag!)", "yes": "„Îmi place personajul, deoarece a dat dovadă de curaj când...”", "note": "Un motiv concret + o legătură cu textul transformă un răspuns slab într-unul excelent."},
    },
    # p. 45
    {
        "subject": "romana", "tag": "Limba română · Fonetică",
        "title": "Fonetică, silabe și accent",
        "rule": "Fiecare silabă conține o vocală. Grupurile <strong>ce, ci, ge, gi, che, chi, ghe, ghi</strong> au 1 sunet când în aceeași silabă mai există o vocală (<em>ceas, gheață</em>) și 2 sunete când nu mai există (<em>cer, ghem</em>).",
        "tip": "Litera <strong>x</strong> are mereu <strong>2 sunete</strong> (<em>cs</em> sau <em>gz</em>): „pix” are 3 litere și 4 sunete!",
        "work_kicker": "Verificare rapidă: litere vs sunete", "work_class": "Clasa a IV-a · Fonetică",
        "body_html": """
        <table class="info-table">
          <tr><th>Cuvânt</th><th>Litere</th><th>Sunete</th><th>De ce?</th></tr>
          <tr><td><strong>ceas</strong></td><td>4</td><td>3</td><td>ce = 1 sunet (mai e vocala „a”)</td></tr>
          <tr><td><strong>ghiocel</strong></td><td>7</td><td>5</td><td>ghi = 1 sunet (o e în silabă) · ce = 2 sunete</td></tr>
          <tr><td><strong>examen</strong></td><td>6</td><td>7</td><td>x = 2 sunete (g + z)</td></tr>
        </table>
        """,
        "trap": {"no": "„examen” are 6 sunete", "yes": "„examen” are 6 litere și 7 sunete (e-g-z-a-m-e-n)!", "note": "Când numeri sunetele, ascultă cu atenție cum se aude cuvântul, nu număra doar literele."},
    },
    # p. 46
    {
        "subject": "romana", "tag": "Limba română · Punctuație",
        "title": "Punctuația completă (. ? ! , : - „ ” ...)",
        "rule": "Semnele de punctuație dau <strong>sens și ritm</strong> textului. Pe lângă cele cunoscute, <strong>punctele de suspensie (...)</strong> arată o pauză lungă, ezitare sau o idee lăsată în suspans.",
        "tip": "<strong>Niciodată virgulă între Subiect și Predicat!</strong> (Greșit: <em>„Elevul, scrie.”</em> · Corect: <em>„Elevul scrie.”</em>)",
        "work_kicker": "Toate semnele din clasa a IV-a", "work_class": "Clasa a IV-a · Punctuație",
        "body_html": """
        <table class="info-table">
          <tr><th>Semn</th><th>Rol principal</th><th>Exemplu</th></tr>
          <tr><td><strong>. ? !</strong></td><td>Final de enunț / întrebare / exclamare</td><td>Ai terminat? Bravo!</td></tr>
          <tr><td><strong>,</strong></td><td>Enumerare, strigare (vocativ), explicații</td><td>Mara<strong>,</strong> citește clar, rar și expresiv.</td></tr>
          <tr><td><strong>: și -</strong></td><td>Anunță enumerare sau dialog / replică</td><td>El spuse<strong>:</strong> / <strong>-</strong> Să pornim!</td></tr>
          <tr><td><strong>„ ” și ...</strong></td><td>Citat, titlu / pauză de suspans</td><td>A citit „Fram”... și i-a plăcut mult.</td></tr>
        </table>
        """,
        "trap": {"no": "Pui 4-5 puncte de suspensie (.....)", "yes": "Punctele de suspensie sunt ÎNTOTDEAUNA exact 3 puncte (...)", "note": "Când numele celui strigat apare în mijlocul propoziției, se izolează între DOUĂ virgule: „Vino, Dan, aici!”."},
    },
    # p. 47 - Ortograme I
    {
        "subject": "romana", "tag": "Limba română · Ortograme",
        "title": "Ortograme I: s-a/sa, s-au/sau, l-a/la, i-a/ia",
        "rule": "<strong>Cu cratimă</strong> (s-a, s-au, l-a, i-a, i-au) = urmează o <strong>acțiune (verb)</strong>! <strong>Legat</strong> (sa = a ei, sau = ori, la = loc, ia/iau = a lua).",
        "tip": "Testul de 2 secunde: dacă urmează un verb la trecut (<em>dus, jucat, văzut, dat</em>), pui cratimă!",
        "work_kicker": "Recapitulare-fulger", "work_class": "Clasa a IV-a · Ortografie",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Cu cratimă (+ verb)</div><div class="ex"><strong>s-a</strong> mirat · <strong>s-au</strong> oprit<br><strong>l-a</strong> chemat · <strong>i-a</strong> oferit · <strong>i-au</strong> scris</div></div>
          <div class="box-card"><div class="tag" style="color:var(--mate-dark);">Legat (alt sens)</div><div class="ex">cartea <strong>sa</strong> · mere <strong>sau</strong> pere<br>merg <strong>la</strong> film · eu <strong>iau</strong> / el <strong>ia</strong></div></div>
        </div>
        """,
        "trap": {"no": "I-a cartea de pe masă!", "yes": "Ia cartea de pe masă! („ia” este chiar verbul a lua → legat!)", "note": "În „I-a luat cartea”, verbul e „luat”, deci „i-a” cu cratimă."},
    },
    # p. 48 - Ortograme II
    {
        "subject": "romana", "tag": "Limba română · Ortograme",
        "title": "Ortograme II: v-a/va, v-ați/vați, ne-a/nea, ne-am/neam",
        "rule": "<strong>va</strong> legat arată <strong>viitorul</strong> (<em>va ploua</em>). <strong>v-a</strong> și <strong>v-ați</strong> au cratimă (<em>vouă/pe voi + a/ați</em>: <em>V-a plăcut? V-ați pregătit?</em>).",
        "tip": "<strong>ne-a / ne-am</strong> + verb (<em>ne-a spus, ne-am bucurat</em>); <strong>nea</strong> = zăpadă; <strong>neam</strong> = rudă/popor.",
        "work_kicker": "Comparație clară", "work_class": "Clasa a IV-a · Ortografie",
        "body_html": """
        <table class="info-table">
          <tr><th>Cu cratimă</th><th>Legat</th></tr>
          <tr><td><strong>v-a:</strong> Cine <strong>v-a</strong> ajutat? (pe voi + a ajutat)</td><td><strong>va:</strong> Mâine <strong>va</strong> veni vacanța (viitor!).</td></tr>
          <tr><td><strong>v-ați:</strong> <strong>V-ați</strong> făcut temele?</td><td><em>(nu există „vați” legat în română!)</em></td></tr>
          <tr><td><strong>ne-a / ne-am:</strong> <strong>Ne-a</strong> zâmbit · <strong>Ne-am</strong> oprit.</td><td><strong>nea</strong> (zăpadă) · <strong>neam</strong> (rudă)</td></tr>
        </table>
        """,
        "trap": {"no": "Mâine v-a ninge · Vați jucat în parc?", "yes": "Mâine va ninge · V-ați jucat în parc?", "note": "„V-ați” se scrie ÎNTOTDEAUNA cu cratimă!"},
    },
    # p. 49 - Ortograme III
    {
        "subject": "romana", "tag": "Limba română · Ortograme",
        "title": "Ortograme III: m-ai/mai, n-ai/nai, c-a/ca, de-a/dea",
        "rule": "<strong>m-ai</strong> = mă + ai (<em>m-ai ajutat</em>); <strong>mai</strong> = luna mai / încă / cel mai. <strong>n-ai</strong> = nu + ai; <strong>nai</strong> = instrument. <strong>de-a</strong> = de + a (<em>de-a v-ați ascunselea</em>); <strong>dea</strong> = verbul a da (<em>să dea</em>).",
        "tip": "Desfă cuvântul în gând! Dacă merge „mă + ai” → <strong>m-ai</strong>; dacă poți înlocui cu „încă” → <strong>mai</strong>!",
        "work_kicker": "Cele 4 perechi de clasa a IV-a", "work_class": "Clasa a IV-a · Ortografie",
        "body_html": """
        <table class="info-table">
          <tr><th>Cu cratimă (2 cuvinte)</th><th>Legat (1 cuvânt)</th></tr>
          <tr><td><strong>m-ai:</strong> Tu <strong>m-ai</strong> sunat ieri.</td><td><strong>mai:</strong> În luna <strong>mai</strong> e <strong>mai</strong> cald.</td></tr>
          <tr><td><strong>n-ai:</strong> <strong>N-ai</strong> uitat nimic?</td><td><strong>nai:</strong> Cântă la <strong>nai</strong>.</td></tr>
          <tr><td><strong>c-a:</strong> A spus <strong>c-a</strong> reușit (că + a).</td><td><strong>ca:</strong> Rapid <strong>ca</strong> vântul.</td></tr>
          <tr><td><strong>de-a:</strong> Ne jucăm <strong>de-a</strong> detectivii.</td><td><strong>dea:</strong> O să-mi <strong>dea</strong> cartea (a da).</td></tr>
        </table>
        """,
        "trap": {"no": "M-ai vrei un măr? · Tu mai chemat!", "yes": "Mai vrei un măr? (încă) · Tu m-ai chemat! (pe mine + ai chemat)", "note": "Întrebare-fulger: „pe mine + ai + verb” → m-ai!"},
    },
    # p. 50 - Ortograme IV
    {
        "subject": "romana", "tag": "Limba română · Ortograme",
        "title": "Ortograme IV: s-ar/sar, i-ar/iar, cea/ce-a, cel/ce-l",
        "rule": "<strong>s-ar</strong> + verb (<em>s-ar duce</em>); <strong>sar</strong> = verbul a sări (<em>eu sar</em>). <strong>i-ar</strong> + verb (<em>i-ar plăcea</em>); <strong>iar</strong> = din nou / și. <strong>cea/cel</strong> = „cea mai, cel mai”; <strong>ce-a/ce-l</strong> = ce+a / ce+îl.",
        "tip": "Dacă poți înlocui cu <strong>„din nou”</strong> sau <strong>„însă”</strong> → scrii <strong>iar</strong> legat!",
        "work_kicker": "Comparație directă", "work_class": "Clasa a IV-a · Ortografie",
        "body_html": """
        <table class="info-table">
          <tr><th>Cu cratimă</th><th>Legat</th></tr>
          <tr><td><strong>s-ar:</strong> El <strong>s-ar</strong> bucura să vii.</td><td><strong>sar:</strong> Copiii <strong>sar</strong> coarda (a sări).</td></tr>
          <tr><td><strong>i-ar:</strong> <strong>I-ar</strong> plăcea o bicicletă.</td><td><strong>iar:</strong> A nins <strong>iar</strong> (din nou)!</td></tr>
          <tr><td><strong>ce-a / ce-l:</strong> Uite <strong>ce-a</strong> scris · Știu <strong>ce-l</strong> ajută.</td><td><strong>cea / cel:</strong> <strong>Cea</strong> mai bună · <strong>Cel</strong> mai rapid.</td></tr>
        </table>
        """,
        "trap": {"no": "Iar plăcea să meargă la munte · Eu s-ar peste baltă!", "yes": "I-ar plăcea să meargă la munte · Eu sar peste baltă!", "note": "„s-ar” și „i-ar” exprimă o dorință sau o posibilitate (+ verb)."},
    },
    # p. 51 - Vocabular complet
    {
        "subject": "romana", "tag": "Limba română · Vocabular",
        "title": "Sinonime, antonime, omonime, familie de cuvinte",
        "rule": "<strong>Sinonime</strong> = același sens. <strong>Antonime</strong> = sens opus. <strong>Omonime</strong> = aceeași formă, sensuri diferite (<em>broască, lac, toc</em>). <strong>Familia de cuvinte</strong> = cuvinte formate din aceeași rădăcină, cu legătură de sens.",
        "tip": "<strong>Sens propriu</strong> = obișnuit (<em>picioarele mesei</em>? Nu, <em>picioarele copilului</em>!); <strong>sens figurat</strong> = poetic (<em>picior de plai, gură de rai</em>).",
        "work_kicker": "Toate noțiunile de vocabular într-un tabel", "work_class": "Clasa a IV-a · Vocabular",
        "body_html": """
        <table class="info-table">
          <tr><th>Noțiune</th><th>Definiție scurtă</th><th>Exemplu</th></tr>
          <tr><td><strong>Sinonime</strong></td><td>Același sens</td><td>zăpadă = nea · a zări = a vedea</td></tr>
          <tr><td><strong>Antonime</strong></td><td>Sens opus</td><td>harnic ≠ leneș · a câștiga ≠ a pierde</td></tr>
          <tr><td><strong>Omonime</strong></td><td>Aceeași formă, sens diferit</td><td><em>poartă</em> (subst.) / <em>poartă</em> (verb)</td></tr>
          <tr><td><strong>Familie</strong></td><td>Aceeași rădăcină + sens comun</td><td><em>bun</em> → bunic, bunătate, a îmbuna</td></tr>
        </table>
        """,
        "trap": {"no": "Pui „a bucura” (verb) ca sinonim pentru „vesel” (adjectiv)", "yes": "Sinonimele și antonimele au MEREU aceeași parte de vorbire (vesel = bucuros)!", "note": "Cuvintele din familie pot fi părți de vorbire diferite (bun - adj., bunătate - subst.)."},
    },
    # p. 52 - Substantivul
    {
        "subject": "romana", "tag": "Părți de vorbire · 1/5",
        "title": "Substantivul (analiză completă)",
        "rule": "<strong>Substantivul</strong> denumește ființe, lucruri, fenomene ale naturii, acțiuni sau sentimente (<em>bucurie, curaj</em>). Analizăm: <strong>felul</strong> (comun/propriu), <strong>numărul</strong> (sg./pl.) și <strong>genul</strong> (M, F, N).",
        "tip": "Testul de gen: <strong>un/doi = Masculin</strong> · <strong>o/două = Feminin</strong> · <strong>un/două = Neutru</strong>!",
        "work_kicker": "Model de analiză gramaticală", "work_class": "Clasa a IV-a · Morfologie",
        "body_html": """
        <div class="box-card">
          <div class="tag">Model de analiză (clasa a IV-a)</div>
          <p class="desc" style="line-height:1.65;">• <strong>„pădurile”</strong> = substantiv comun, număr plural, gen feminin (o pădure / două păduri)<br>• <strong>„Carpați”</strong> = substantiv propriu, număr plural, gen masculin<br>• <strong>„curajul”</strong> = substantiv comun, număr singular, gen neutru</p>
        </div>
        """,
        "trap": {"no": "„bucurie” sau „curaj” sunt adjective", "yes": "„o bucurie / un curaj” → sunt SUBSTANTIVE (adjectivul ar fi „bucuros / curajos”)!", "note": "Dacă poți pune „un / o” în față, e substantiv!"},
    },
    # p. 53 - Adjectivul
    {
        "subject": "romana", "tag": "Părți de vorbire · 2/5",
        "title": "Adjectivul (acord, poziție și scrierea cu „ii”)",
        "rule": "<strong>Adjectivul</strong> arată însușirea unui substantiv și se <strong>acordă în gen și număr</strong> cu acesta. Când stă <strong>înaintea</strong> unui substantiv masculin plural, primește articolul la final (<em><strong>harnicii</strong> elevi</em> - cu doi „i”)!",
        "tip": "Compară: <em>elevi harnic<strong>i</strong></em> (1 „i”) vs <em>harnic<strong>ii</strong> elevi</em> (2 „i”)! La fel: <em>codri verz<strong>i</strong></em> vs <em>verz<strong>ii</strong> codri</em>.",
        "work_kicker": "Regula de aur a lui „ii” la adjective", "work_class": "Clasa a IV-a · Morfologie",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">După substantiv (1 „i”)</div><div class="ex">copii <strong>veseli</strong><br>brazi <strong>înalți</strong><br>munți <strong>semeți</strong></div></div>
          <div class="box-card" style="background:var(--ro-pale); border-color:var(--ro-badge);"><div class="tag">Înainte de substantiv (2 „i”!)</div><div class="ex"><strong>veselii</strong> copii<br><strong>înalții</strong> brazi<br><strong>semeții</strong> munți</div></div>
        </div>
        """,
        "trap": {"no": "Scrii „frumoși munți” când vrei să spui „munții frumoși”", "yes": "„frumoșii munți” (cu doi „i” - al doilea „i” e articolul mutat de la „munții”)!", "note": "Când analizezi adjectivul, scrii genul și numărul substantivului cu care se acordă."},
    },
    # p. 54 - Pronumele
    {
        "subject": "romana", "tag": "Părți de vorbire · 3/5",
        "title": "Pronumele personal și de politețe",
        "rule": "<strong>Pronumele</strong> înlocuiește un substantiv. Pronumele personale au <strong>forme de subiect</strong> (<em>eu, tu, el, ea, noi, voi, ei, ele</em>) și <strong>alte forme</strong> (<em>mie, îmi, mă, pe tine, lui, îl, le</em>).",
        "tip": "<strong>Pronumele de politețe</strong> există doar la <strong>persoana a II-a</strong> (<em>dumneata, dumneavoastră</em>) și <strong>a III-a</strong> (<em>dumnealui, dumneaei, dumnealor</em>)!",
        "work_kicker": "Tabelul pronumelor", "work_class": "Clasa a IV-a · Morfologie",
        "body_html": """
        <table class="info-table">
          <tr><th>Persoana</th><th>Pronume personal (sg. / pl.)</th><th>Pronume de politețe</th></tr>
          <tr><td><strong>I</strong></td><td>eu / noi (mă, îmi, ne)</td><td><em>(nu există!)</em></td></tr>
          <tr><td><strong>a II-a</strong></td><td>tu / voi (te, îți, vă)</td><td>dumneata (sg.) · dumneavoastră (sg./pl.)</td></tr>
          <tr><td><strong>a III-a</strong></td><td>el, ea / ei, ele (îl, o, îi, le)</td><td>dumnealui, dumneaei / dumnealor</td></tr>
        </table>
        """,
        "trap": {"no": "Folosești „dumneavoastră” cu verb la singular („Dumneavoastră ai spus”)", "yes": "„Dumneavoastră ați spus” - cere MEREU verbul la persoana a II-a PLURAL!", "note": "Prescurtări corecte: dvs. (dumneavoastră), d-ta (dumneata)."},
    },
    # p. 55 - Numeralul
    {
        "subject": "romana", "tag": "Părți de vorbire · 4/5",
        "title": "Numeralul (cardinal și ordinal)",
        "rule": "<strong>Numeralul</strong> este partea de vorbire care exprimă un <strong>număr</strong> (numeral <strong>cardinal</strong>: <em>trei, zece, douăzeci</em>) sau <strong>ordinea</strong> obiectelor (numeral <strong>ordinal</strong>: <em>primul, al doilea, a treia</em>).",
        "tip": "Atenție la scrierea numeralelor compuse: <strong>paisprezece</strong>, <strong>șaisprezece</strong>, <strong>optsprezece</strong>, <strong>al optulea</strong>!",
        "work_kicker": "Cele 2 feluri de numerale", "work_class": "Clasa a IV-a · Morfologie",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Numeral CARDINAL (Câți? Câte?)</div><div class="ex"><strong>doi</strong> colegi · <strong>două</strong> fete<br><strong>doisprezece</strong> ani · <strong>douăsprezece</strong> cărți</div></div>
          <div class="box-card"><div class="tag">Numeral ORDINAL (Al câtelea?)</div><div class="ex"><strong>primul / întâiul</strong> · <strong>prima</strong><br><strong>al doilea</strong> · <strong>a doua</strong> · <strong>al zecelea</strong></div></div>
        </div>
        """,
        "trap": {"no": "„ora doisprezece” · „clasa întâia”", "yes": "„ora douăsprezece” (ora = feminin!) · „clasa întâi”!", "note": "Spunem corect „ora două” și „ora douăsprezece”, nu „ora doi”."},
    },
    # p. 56 - Verbul I
    {
        "subject": "romana", "tag": "Părți de vorbire · 5/5",
        "title": "Verbul I: persoană, număr, afirmativ / negativ",
        "rule": "<strong>Verbul</strong> exprimă acțiunea, starea sau existența. Are <strong>persoană</strong> (I, a II-a, a III-a), <strong>număr</strong> (singular/plural) și <strong>timp</strong>. Cu cuvântul <strong>„nu”</strong> devine la forma <strong>negativă</strong> (<em>nu scrie</em>).",
        "tip": "<strong>Atenție la „nu” + verb care începe cu vocală:</strong> <em>nu am → n-am, nu ai → n-ai, nu o → n-o</em>!",
        "work_kicker": "Model de analiză a verbului", "work_class": "Clasa a IV-a · Morfologie",
        "body_html": """
        <div class="box-card">
          <div class="tag">Model de analiză (clasa a IV-a)</div>
          <p class="desc" style="line-height:1.65;">• <strong>„alergăm”</strong> = verb, persoana I, număr plural, timp prezent, funcție sintactică de predicat<br>• <strong>„au descoperit”</strong> = verb, persoana a III-a, număr plural, timp trecut, predicat<br>• <strong>„nu va uita”</strong> = verb (formă negativă), persoana a III-a, singular, timp viitor, predicat</p>
        </div>
        """,
        "trap": {"no": "Confunzi persoana a III-a singular cu pluralul („ei merge”)", "yes": "Verifică cu pronumele: „el/ea merge” (sg.) · „ei/ele merg” (pl.)!", "note": "Verbul are mereu funcția sintactică de PREDICAT în clasa a IV-a."},
    },
    # p. 57 - Verbul II: timpuri & ortografie
    {
        "subject": "romana", "tag": "Părți de vorbire · 5/5",
        "title": "Verbul II: timpurile și verbele-capcană (a fi, a lua)",
        "rule": "Cele 3 timpuri: <strong>trecut</strong> (<em>am scris, scriam, scrisei, scrisesem</em>), <strong>prezent</strong> (<em>scriu</em>), <strong>viitor</strong> (<em>voi scrie, o să scriu</em>).",
        "tip": "<strong>Verbul „a fi” la poruncă (imperativ):</strong> afirmativ = <strong>Fii</strong> cuminte! (2 „i”); negativ = <strong>Nu fi</strong> trist! (1 singur „i”)!",
        "work_kicker": "Formele corecte ale verbelor la care se greșește cel mai des", "work_class": "Clasa a IV-a · Ortografie",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Axa celor 3 timpuri ale verbului</div>
          {verb_timeline_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Verbul „a fi” (ATENȚIE la „i”!)</div><p class="desc">eu <strong>sunt</strong> · tu <strong>ești</strong> · fii atent! · <strong>nu fi</strong> trist! (1 „i” la negativ!)</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Verbul „a lua”</div><p class="desc">eu <strong>iau</strong> · tu <strong>iei</strong> · el <strong>ia</strong> · noi <strong>luăm</strong> (nu „loăm”!)</p></div>
        </div>
        """,
        "trap": {"no": "Nu fii trist! · Eu ea-u cartea · El crează", "yes": "Nu fi trist! (1 „i”) · Eu iau cartea · El creează (2 „e”)!", "note": "După „nu” la imperativ, „fi” are ÎNTOTDEAUNA un singur „i”: Nu fi!"},
    },
    # p. 58 - Predicatul
    {
        "subject": "romana", "tag": "Sintaxă · Părți principale",
        "title": "Predicatul (motorul propoziției)",
        "rule": "<strong>Predicatul (P)</strong> este partea principală de propoziție care arată <strong>ce face subiectul</strong>. În clasa a IV-a, predicatul este exprimat printr-un <strong>verb</strong>!",
        "tip": "<strong>Începe ÎNTOTDEAUNA analiza unei propoziții cu Predicatul!</strong> Întrebarea: <em>„Ce face (cineva/ceva)?”</em>",
        "work_kicker": "Cum găsești predicatul în 2 secunde", "work_class": "Clasa a IV-a · Sintaxă",
        "body_html": """
        <div class="box-card">
          <div class="tag">Exemple cu Predicatul subliniat</div>
          <div class="ex">1) Soarele <strong style="color:var(--ro); text-decoration:underline;">încălzește</strong> pământul. (P = încălzește, verb)</div>
          <div class="ex">2) Copiii <strong style="color:var(--ro); text-decoration:underline;">au plecat</strong> în excursie. (P = au plecat, verb la trecut)</div>
          <div class="ex">3) Mâine <strong style="color:var(--ro); text-decoration:underline;">vom merge</strong> la muzeu. (P = vom merge, verb la viitor)</div>
        </div>
        """,
        "trap": {"no": "La „au plecat” subliniezi doar „plecat” ca predicat", "yes": "La trecut și viitor, predicatul cuprinde TOATĂ forma verbului: „au plecat”, „vom merge”!", "note": "Cuvintele „au” și „vom” fac parte din verb (verbe auxiliare)."},
    },
    # p. 59 - Subiectul
    {
        "subject": "romana", "tag": "Sintaxă · Părți principale",
        "title": "Subiectul (simplu și multiplu)",
        "rule": "<strong>Subiectul (S)</strong> este partea principală care arată <strong>CINE face acțiunea</strong> (întrebări: <em>Cine? Ce?</em> puse predicatului!). Poate fi exprimat prin <strong>substantiv</strong>, <strong>pronume</strong> sau <strong>numeral</strong>.",
        "tip": "<strong>Subiect simplu</strong> = 1 singur autor al acțiunii (<em>Mara citește</em>). <strong>Subiect multiplu</strong> = 2 sau mai mulți (<em>Mara și Vlad citesc</em>)!",
        "work_kicker": "Cum găsești subiectul corect", "work_class": "Clasa a IV-a · Sintaxă",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Subiect SIMPLU</div><div class="ex"><strong style="color:var(--mate-dark);">Vântul</strong> suflă tare. (subst.)<br><strong style="color:var(--mate-dark);">El</strong> a câștigat concursul. (pron.)<br><strong style="color:var(--mate-dark);">Trei</strong> au ajuns primii. (num.)</div></div>
          <div class="box-card"><div class="tag">Subiect MULTIPLU</div><div class="ex"><strong style="color:var(--mate-dark);">Ana, Dan și Mara</strong> pictează.<br>(Cine pictează? Ana, Dan și Mara!)</div></div>
        </div>
        """,
        "trap": {"no": "Crezi că subiectul stă mereu pe primul loc în propoziție", "yes": "Subiectul poate sta și la mijloc sau la final: „A venit iarna.” (Cine a venit? Iarna = S!)", "note": "Pune întrebarea „Cine?” direct predicatului - așa nu te păcălește ordinea cuvintelor."},
    },
    # p. 60 - Acordul S-P
    {
        "subject": "romana", "tag": "Sintaxă · Părți principale",
        "title": "Acordul Subiect-Predicat și subiectul ascuns",
        "rule": "<strong>Predicatul se acordă în număr și persoană cu Subiectul!</strong> Uneori subiectul nu este scris în propoziție, dar îl ghicești din forma verbului: <em>„Citesc o carte.”</em> → subiect inclus: <strong>(eu)</strong>!",
        "tip": "Când ai <strong>subiect multiplu</strong> (<em>Vlad și Mara</em>), predicatul trece obligatoriu la <strong>plural</strong> (<em>Vlad și Mara <strong>merg</strong></em>)!",
        "work_kicker": "Reguli de acord și subiect neexprimat", "work_class": "Clasa a IV-a · Sintaxă",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Acord corect S - P</div><div class="ex">Elevul <strong>citește</strong>. (sg. + sg.)<br>Elevii <strong>citesc</strong>. (pl. + pl.)<br>Eu și tu <strong>mergem</strong>. (pers. I pl.!)</div></div>
          <div class="box-card"><div class="tag">Subiect neexprimat</div><div class="ex">„Mergem la munte.” → S = <strong>(noi)</strong><br>„A nins toată noaptea.” → fără subiect</div></div>
        </div>
        """,
        "trap": {"no": "„Elevii citește” · „La școală, vine Mara și Vlad.”", "yes": "„Elevii citesc” · „La școală vin Mara și Vlad.” (subiect multiplu → plural!)", "note": "Și reține: NICIODATĂ virgulă între Subiect și Predicat!"},
    },
    # p. 61 - Parti secundare
    {
        "subject": "romana", "tag": "Sintaxă · Părți secundare",
        "title": "Părțile secundare de propoziție",
        "rule": "<strong>Părțile secundare</strong> lămuresc fie un <strong>substantiv</strong> (<em>Care? Ce fel de? Al cui? Câte?</em>), fie <strong>verbul/predicatul</strong> (<em>Ce? Pe cine? Unde? Când? Cum?</em>).",
        "tip": "Într-o propoziție dezvoltată: găsești întâi <strong>P</strong> și <strong>S</strong>, apoi pui întrebări de la ele ca să descoperi toate părțile secundare!",
        "work_kicker": "Harta întrebărilor pentru părțile secundare", "work_class": "Clasa a IV-a · Sintaxă",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Cum se leagă părțile secundare de Subiect și Predicat</div>
          {sentence_map_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Determină Substantivul (S)</div><p class="desc">Răspunde la <strong>Care? Ce fel de? Al cui?</strong> (ex: elevul <em>harnic</em>).</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Determină Verbul (P)</div><p class="desc">Răspunde la <strong>Ce? Unde? Când? Cum?</strong> (ex: rezolvă <em>la tablă</em>).</p></div>
        </div>
        """,
        "trap": {"no": "Confunzi partea de vorbire (substantiv) cu partea de propoziție (subiect)", "yes": "Parte de vorbire = CE ESTE (substantiv, verb); Parte de propoziție = CE ROL ARE (subiect, predicat, parte secundară)!", "note": "La analiză le spui mereu pe amândouă: „elevul” = substantiv comun (ce este), subiect (ce rol are)."},
    },
    # p. 62 - Text narativ & rezumat
    {
        "subject": "romana", "tag": "Limba română · Lectură",
        "title": "Textul narativ: planul de idei și rezumatul",
        "rule": "<strong>Rezumatul</strong> este povestirea pe scurt a unui text, respectând <strong>4 reguli stricte</strong>: 1) doar ideile principale; 2) persoana a III-a; 3) <strong>fără dialog</strong>; 4) <strong>fără opinii personale</strong> și fără citate!",
        "tip": "Rezumatul se face foarte ușor legând propozițiile din <strong>planul simplu de idei</strong> cu cuvinte de legătură (<em>mai întâi, apoi, deodată, în cele din urmă</em>).",
        "work_kicker": "Cum treci de la text la rezumat", "work_class": "Clasa a IV-a · Rezumatul",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Firul acțiunii → planul de idei → rezumatul</div>
          {story_mountain_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Planul de idei</div><p class="desc">1 propoziție scurtă pentru fiecare fragment important.</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Rezumatul</div><p class="desc">Doar faptele esențiale, <strong>la persoana a III-a, fără dialog copiat</strong>.</p></div>
        </div>
        """,
        "trap": {"no": "Scrii „Autorul spune că...” sau „Eu cred că...” în rezumat", "yes": "Povestești direct faptele personajelor, scurt și obiectiv!", "note": "Un rezumat bun are cam o treime din lungimea textului original."},
    },
    # p. 63 - Text liric & imagini artistice
    {
        "subject": "romana", "tag": "Limba română · Lectură",
        "title": "Textul liric: comparația și personificarea",
        "rule": "Poezia folosește <strong>expresii artistice</strong>: <strong>comparația</strong> alătură două lucruri cu ajutorul cuvintelor <em>ca, precum, asemenea</em> (<em>alb ca zăpada</em>); <strong>personificarea</strong> dă însușiri omenești lucrurilor din natură (<em>vântul șoptește, soarele zâmbește</em>).",
        "tip": "Mai recunoști și <strong>imagini vizuale</strong> (ce vezi), <strong>auditive</strong> (ce auzi) și <strong>de mișcare</strong>!",
        "work_kicker": "Figuri de stil pe înțelesul clasei a IV-a", "work_class": "Clasa a IV-a · Lectură",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Elementele poeziei (vers, strofă, rimă)</div>
          {poem_anatomy_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Comparația (cu „ca / precum”)</div><p class="desc">Alătură 2 lucruri asemănătoare: <em>„albă <strong>ca</strong> zăpada”</em>.</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Personificarea</div><p class="desc">Dă însușiri omenești naturii: <em>„vântul <strong>șoptește</strong>”</em>.</p></div>
        </div>
        """,
        "trap": {"no": "Confunzi comparația cu personificarea", "yes": "Are „ca / precum”? → Comparație! Face un lucru/animal ceva omenesc (zâmbește, vorbește)? → Personificare!", "note": "Folosește 1-2 comparații și 1 personificare în compunerile tale - ridică imediat calitatea textului!"},
    },
    # p. 64 - Text informativ
    {
        "subject": "romana", "tag": "Limba română · Lectură",
        "title": "Textul informativ și nonliterar (EN IV)",
        "rule": "Textele nonliterare (articole, pliante, tabele, orare, instrucțiuni) transmit <strong>informații exacte</strong>. Răspunsurile se găsesc <strong>direct în text</strong> sau se deduc logic din datele lui!",
        "tip": "La Evaluarea Națională primești de obicei <strong>1 text literar + 1 text informativ</strong> - citește cu aceeași atenție și casetele, legendele și subtitlurile!",
        "work_kicker": "Cum abordezi un text informativ", "work_class": "Clasa a IV-a · EN IV",
        "body_html": """
        <div class="step-list">
          <div class="step-item"><div class="step-dot">1</div><p>Uită-te la <strong>titlu, subtitluri și cuvinte îngroșate</strong> ca să vezi structura informației.</p></div>
          <div class="step-item"><div class="step-dot">2</div><p>Când cauți un răspuns, verifică <strong>cifrele, datele și cuvintele-cheie</strong> direct în paragraf.</p></div>
          <div class="step-item"><div class="step-dot">3</div><p>La întrebările de tip <strong>Adevărat / Fals</strong>, verifică FIECARE cuvânt (un singur „nu” sau o cifră schimbată face afirmația falsă!).</p></div>
        </div>
        """,
        "trap": {"no": "Răspunzi din ce știi tu de acasă, nu din ce scrie în text", "yes": "La test, adevărul este DOAR informația scrisă în textul dat!", "note": "Subliniază cu creionul dovada din text înainte să bifezi răspunsul."},
    },
    # p. 66 (OMEN 5003/2014: Textul dramatic / sceneta si campul lexical)
    {
        "subject": "romana", "tag": "Limba română · Text & Vocabular",
        "title": "Textul dramatic (sceneta) și câmpul lexical",
        "rule": "<strong>Textul dramatic</strong> (piesa de teatru / sceneta) este scris ca să fie jucat pe scenă: are <strong>personaje</strong>, <strong>replici</strong> (dialog) și <strong>indicații scenice</strong> în paranteze (cum se mișcă sau ce simt actorii).",
        "tip": "<strong>Câmpul lexical</strong> adună toate cuvintele care țin de <strong>același domeniu</strong> (de ex., câmpul lexical al școlii: <em>elev, bancă, caiet, cretă, lecție, pauză</em>)!",
        "work_kicker": "Cum recunoști o scenetă + exemplu de câmp lexical", "work_class": "Clasa a IV-a · Lectură",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">Fragment de scenetă (text dramatic)</div>
            <p class="desc" style="font-size:7.8pt; line-height:1.5;"><strong>MARA</strong> <em>(intrând grăbită)</em>: Ai găsit harta?<br><strong>VLAD</strong> <em>(zâmbind)</em>: Da, era chiar sub glob!</p>
          </div>
          <div class="box-card" style="background:var(--ro-pale); border-color:var(--ro-badge);">
            <div class="tag">Câmp lexical ≠ Familie de cuvinte</div>
            <p class="desc" style="font-size:7.8pt; line-height:1.5;"><strong>Câmp lexical (pădure):</strong> copac, frunză, căprioară, potecă, ciupercă.<br><strong>Familie (pădure):</strong> pădurar, pădurice, împădurit.</p>
          </div>
        </div>
        """,
        "trap": {"no": "Confunzi câmpul lexical cu familia de cuvinte", "yes": "Familia are aceeași RĂDĂCINĂ (pădure/pădurar); câmpul lexical are aceeași TEMĂ (pădure/copac/urs)!", "note": "Într-o scenetă, indicațiile din paranteze NU se citesc cu voce tare pe scenă - ele se joacă!"},
    },
    # p. 67 - Intrebari EN IV
    {
        "subject": "romana", "tag": "Limba română · EN IV",
        "title": "Cum răspunzi la întrebările de înțelegere (EN IV)",
        "rule": "Există 3 tipuri de întrebări pe text: <strong>1) Direct din text</strong> (cine, când, unde); <strong>2) Deduse (de ce?)</strong>; <strong>3) Opinie personală</strong> (ce ai fi făcut tu și de ce?).",
        "tip": "Răspunde mereu în <strong>propoziție completă</strong>, cu literă mare și semn de punctuație la final!",
        "work_kicker": "Model de răspuns complet", "work_class": "Clasa a IV-a · EN IV",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Întrebare de cauză („De ce?”)</div><p class="desc">Folosește conectorii: <strong>deoarece / pentru că / fiindcă</strong>.</p><div class="ex">Băiatul s-a oprit, <strong>deoarece</strong> a auzit un sunet din tufiș.</div></div>
          <div class="box-card"><div class="tag">Întrebare de opinie („Tu ce ai face?”)</div><p class="desc">Spune clar alegerea + 1 motiv bun.</p><div class="ex">Aș proceda la fel, <strong>pentru că</strong> prietenii se ajută la nevoie.</div></div>
        </div>
        """,
        "trap": {"no": "Începi răspunsul direct cu „Pentru că era frig.”", "yes": "Reiei ideea din întrebare: „Copiii au intrat în casă, pentru că era frig.”", "note": "Nu lăsa niciodată un spațiu gol la EN IV - chiar și o idee simplă, scrisă clar, primește puncte!"},
    },
    # p. 66 - Compunerea narativa
    {
        "subject": "romana", "tag": "Limba română · Redactare",
        "title": "Compunerea narativă (structură și expresivitate)",
        "rule": "Compunerea narativă povestește o întâmplare reală sau imaginară în <strong>3 părți cu alineate</strong> (Introducere, Cuprins, Încheiere), cu <strong>titlu expresiv</strong>, dialog scurt și expresii frumoase.",
        "tip": "Respectă <strong>limita de rânduri</strong> dacă e cerută (de ex., 10-15 rânduri) și nu lăsa finalul neterminat!",
        "work_kicker": "Listă de verificare pentru o compunere excelentă", "work_class": "Clasa a IV-a · Compunere",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Arhitectura compunerii de nota 10 (EN IV)</div>
          {story_mountain_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Checklist structură</div><p class="desc">Titlu sugestiv · 3 părți cu alineate · minim 1 dialog scurt.</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Expresivitate</div><p class="desc">Folosește <strong>2-3 expresii frumoase</strong> (comparații, adjective vii).</p></div>
        </div>
        """,
        "trap": {"no": "Începi fiecare propoziție cu „Apoi... Apoi... După aceea...”", "yes": "Variază legăturile: „Deodată...”, „În clipa următoare...”, „Între timp...”, „În cele din urmă...”!", "note": "Lasă 2 minute la final ca să verifici ortogramele și semnele de punctuație."},
    },
    # p. 67 - Compunerea descriptiva
    {
        "subject": "romana", "tag": "Limba română · Redactare",
        "title": "Compunerea descriptivă (peisaj / personaj)",
        "rule": "Descrierea prezintă <strong>cum arată</strong> un loc, un anotimp sau o ființă, folosind <strong>multe adjective</strong>, <strong>comparații</strong>, <strong>personificări</strong> și cele <strong>4 simțuri</strong> (ce vezi, auzi, miroși, atingi)!",
        "tip": "Organizează descrierea logic: de sus în jos (cer → munți → pădure → pârâu) sau de la aspectul fizic spre calitățile morale!",
        "work_kicker": "Cele 4 simțuri care dau viață unei descrieri", "work_class": "Clasa a IV-a · Compunere",
        "body_html": """
        <div class="grid-2">
          <div class="box-card"><div class="tag">Ce VEZI și ce AUZI</div><p class="desc"><strong>Culori și forme:</strong> <em>frunze arămii, cer senin</em><br><strong>Sunete:</strong> <em>foșnetul frunzelor, ciripitul păsărilor</em></p></div>
          <div class="box-card"><div class="tag">Ce MIROȘI și ce SIMȚI</div><p class="desc"><strong>Mirosuri:</strong> <em>parfum de brad, miros de pâine caldă</em><br><strong>Emoție:</strong> <em>mă cuprinde o stare de liniște și bucurie</em></p></div>
        </div>
        """,
        "trap": {"no": "Transformi descrierea unui peisaj într-o povestire cu dialog", "yes": "În descriere domină substantivele + adjectivele (nu acțiunile grăbite)!", "note": "Un tablou bun din cuvinte îl face pe cititor să „vadă” locul cu ochii minții."},
    },
    # p. 68 - Scrisoare, e-mail, invitatie
    {
        "subject": "romana", "tag": "Limba română · Scriere funcțională",
        "title": "Scrisoarea, e-mailul și invitația",
        "rule": "<strong>Scrisoarea</strong> are loc + dată, adresare, cuprins, formulă de încheiere și semnătură. <strong>E-mailul</strong> este scrisoarea electronică și are câmpurile: <strong>Către</strong>, <strong>Subiect</strong> (scurt și clar), <strong>Mesaj</strong> și <strong>Semnătură</strong>.",
        "tip": "Scrie un e-mail politicos și îngrijit, cu <strong>diacritice</strong> și fără prescurtări de chat („cf”, „bv”)!",
        "work_kicker": "Model de e-mail corect", "work_class": "Clasa a IV-a · Scriere",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Structura standard de mesaj adresat (scrisoare / invitație / e-mail)</div>
          {functional_card_svg("bilet")}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">E-mailul</div><p class="desc"><strong>Către</strong> (adresa) · <strong>Subiect</strong> scurt · Salut · Mesaj · Semnătură.</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Scrisoarea</div><p class="desc">Localitatea + data sus în dreapta, formulă de adresare cu virgulă.</p></div>
        </div>
        """,
        "trap": {"no": "Lași câmpul „Subiect” gol sau scrii tot mesajul în Subiect", "yes": "Subiectul e un titlu scurt de 3-5 cuvinte; mesajul se scrie dedesubt!", "note": "La invitație verifică mereu: CE? CÂND? UNDE? CINE invită?"},
    },
    # p. 69 - Jurnal, afis, fluturas
    {
        "subject": "romana", "tag": "Limba română · Scriere funcțională",
        "title": "Jurnalul, afișul și fluturașul informativ",
        "rule": "În <strong>jurnal</strong> notezi, pe zile, experiențe personale (la persoana I). <strong>Afișul</strong> anunță un eveniment. <strong>Fluturașul informativ</strong> (pliant scurt) prezintă clar un club, un concurs sau o campanie (de ex., reciclare).",
        "tip": "Pe un afiș sau fluturaș, folosește <strong>titlu mare</strong>, <strong>idei scurte</strong> și <strong>date exacte</strong>!",
        "work_kicker": "Când alegi fiecare format", "work_class": "Clasa a IV-a · Scriere",
        "body_html": f"""
        <div class="box-card" style="padding:1.6mm 2mm;">
          <div class="tag">Machetă vizuală de afiș / fluturaș informativ</div>
          {functional_card_svg("afis")}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Jurnalul</div><p class="desc">Dată + relatare sinceră la pers. I (fapte + gânduri proprii).</p></div>
          <div class="box-card" style="padding:1.4mm 1.8mm;"><div class="tag">Fluturașul</div><p class="desc">Afiș mic de mână: informații clare (Ce, Când, Unde, Contact).</p></div>
        </div>
        """,
        "trap": {"no": "Scrii un afiș fără oră sau fără locul evenimentului", "yes": "Fără CÂND și UNDE, nimeni nu știe când și unde să vină!", "note": "Verifică mereu cele 4 întrebări: CE, CÂND, UNDE, CINE."},
    },
]
