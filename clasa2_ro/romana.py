"""Partea II - Limba romana (p. 42-61): 20 de pagini pe programa oficiala Clasa a II-a."""
from visuals_svg import sentence_train_svg, word_family_tree_svg
from visuals_svg import notebook_page_svg

PAGES = [
    # p. 42 - Alfabetul si ordinea alfabetica
    {
        "num": 42,
        "subject": "romana",
        "tag": "Limba română · Alfabet",
        "title": "Alfabetul și ordinea alfabetică",
        "rule": "Alfabetul limbii române are <strong>31 de litere</strong> (inclusiv cele 5 litere cu semne: <strong>ă, â, î, ș, ț</strong>). Fiecare literă are formă mare (A) și mică (a).",
        "tip": "Când două cuvinte încep cu <strong>aceeași literă</strong>, te uiți la <strong>a doua literă</strong> (apoi la a treia, dacă e nevoie): <em>casă</em> vine înainte de <em>carte</em>? Nu: ca<strong>r</strong>te → ca<strong>s</strong>ă!",
        "work_kicker": "Toate cele 31 de litere în ordine",
        "work_class": "Clasa a II-a · Alfabet",
        "body_html": """
        <div class="box-card" style="text-align:center; padding:3.5mm;">
          <div style="font-family:Fraunces,serif; font-size:12pt; font-weight:600; line-height:1.65; letter-spacing:0.06em; color:var(--ink);">
            A <span class="v">Ă Â</span> B C D E F G H I <span class="v">Î</span> J K L M<br>
            N O P Q R S <span class="v">Ș</span> T <span class="v">Ț</span> U V W X Y Z
          </div>
        </div>
        <div class="box-card">
          <div class="tag">Cum ordonezi alfabetic cuvinte cu același început</div>
          <p class="desc">Cuvinte: <em>măr, masă, munte, mare</em> → compari a 2-a și a 3-a literă:</p>
          <div class="ex">1. ma<strong>r</strong>e &nbsp;→&nbsp; 2. ma<strong>s</strong>ă &nbsp;→&nbsp; 3. m<strong>ă</strong>r &nbsp;→&nbsp; 4. m<strong>u</strong>nte</div>
        </div>
        """,
        "trap": {
            "no": "măr vine înainte de mare (pentru că „măr” e mai scurt)",
            "yes": "mare vine înainte de măr (a vine înainte de ă!)",
            "note": "Lungimea cuvântului nu contează! Contează doar ordinea literelor din alfabet: a, apoi ă, apoi â.",
        },
    },
    # p. 43 - Vocale si consoane
    {
        "num": 43,
        "subject": "romana",
        "tag": "Limba română · Fonetică",
        "title": "Vocale și consoane",
        "rule": "În limba română există <strong>7 vocale</strong> (se rostesc liber, fără obstacol) și <strong>consoane</strong> (se sprijină pe o vocală ca să formeze o silabă).",
        "tip": "Poți cânta o vocală prelung (<em>aaaa, eeee, oooo</em>), dar nu poți cânta o consoană (<em>p, t, c</em>) fără să adaugi un sunet.",
        "work_kicker": "Împărțirea sunetelor și un exemplu analizat",
        "work_class": "Clasa a II-a · Fonetică",
        "body_html": """
        <div class="grid-2">
          <div class="box-card" style="background:var(--ro-pale); border-color:var(--ro-badge);">
            <div class="tag">Cele 7 vocale</div>
            <div class="big" style="color:var(--ro); font-size:15pt; letter-spacing:0.08em;">a · ă · â · e · i · î · o · u</div>
            <p class="desc">(7 sunete vocalice: <strong>â</strong> și <strong>î</strong> sunt același sunet, scrise cu două litere diferite!)</p>
          </div>
          <div class="box-card">
            <div class="tag">Consoanele</div>
            <p class="desc" style="font-weight:600; color:var(--ink); line-height:1.55;">b, c, d, f, g, h, j, k, l, m, n, p, q, r, s, ș, t, ț, v, w, x, z</p>
            <p class="desc" style="margin-top:1mm;">Litera <strong>x</strong> are 2 sunete: <em>cs</em> (taxi) sau <em>gz</em> (examen).</p>
          </div>
        </div>
        <div class="box-card" style="text-align:center;">
          <div class="tag">Exemplu: cuvântul „școală”</div>
          <p class="desc" style="font-size:9pt;">ș (C) · c (C) · <span class="v">o</span> (V) · <span class="v">a</span> (V) · l (C) · <span class="v">ă</span> (V) &nbsp;→&nbsp; <strong>6 litere, 2 silabe (școa-lă)</strong></p>
        </div>
        """,
        "trap": {
            "no": "â și î sunt consoane pentru că au căciuliță",
            "yes": "ă, â și î sunt VOCALE!",
            "note": "Nu uita cele 3 vocale cu semne diacritice (ă, â, î) atunci când subliniezi vocalele dintr-un cuvânt.",
        },
    },
    # p. 44 - Grupuri de litere
    {
        "num": 44,
        "subject": "romana",
        "tag": "Limba română · Fonetică",
        "title": "Grupurile de litere (ce, ci, ge, gi, che, chi, ghe, ghi)",
        "rule": "Cele <strong>8 grupuri de litere</strong> redau un sunet special. Atenție: <strong>numărul de litere</strong> nu este mereu egal cu <strong>numărul de sunete</strong>!",
        "tip": "<strong>Regula scurtă:</strong> dacă în aceeași silabă <strong>MAI există o vocală</strong> după grup (<em>ceas, gheață</em>), grupul are <strong>1 singur sunet</strong>. Dacă NU mai există altă vocală (<em>cer, ger</em>), grupul are <strong>2 sunete</strong>.",
        "work_kicker": "Toate cele 8 grupuri cu exemple clare",
        "work_class": "Clasa a II-a · Fonetică",
        "body_html": """
        <table class="info-table">
          <tr><th>Grup (2 litere)</th><th>2 sunete (fără altă vocală)</th><th>1 sunet (are altă vocală în silabă)</th></tr>
          <tr><td><strong>ce / ci</strong></td><td><strong>ce</strong>r (3 l., 3 s.) · <strong>ci</strong>rc (4 l., 4 s.)</td><td><strong>ce</strong>as (4 l., 3 s.) · <strong>ci</strong>oară (6 l., 5 s.)</td></tr>
          <tr><td><strong>ge / gi</strong></td><td><strong>ge</strong>r (3 l., 3 s.) · <strong>gi</strong>rafă (6 l., 6 s.)</td><td><strong>ge</strong>am (4 l., 3 s.) · ma<strong>gi</strong>un (6 l., 5 s.)</td></tr>
          <tr><th>Grup (3 litere)</th><th>2 sunete (fără altă vocală)</th><th>1 sunet (are altă vocală în silabă)</th></tr>
          <tr><td><strong>che / chi</strong></td><td><strong>che</strong>ie (5 l., 4 s.) · <strong>chi</strong>p (4 l., 3 s.)</td><td><strong>che</strong>amă (6 l., 4 s.) · <strong>chi</strong>ar (5 l., 3 s.)</td></tr>
          <tr><td><strong>ghe / ghi</strong></td><td><strong>ghe</strong>m (4 l., 3 s.) · <strong>ghi</strong>d (4 l., 3 s.)</td><td><strong>ghe</strong>ață (6 l., 4 s.) · <strong>ghi</strong>ocel (7 l., 5 s.)</td></tr>
        </table>
        """,
        "trap": {
            "no": "„ceas” are 4 sunete · „ghem” are 4 sunete",
            "yes": "„ceas” are 3 sunete (č-a-s) · „ghem” are 3 sunete (g'-e-m)",
            "note": "În „ghem”, litera h nu se aude separat - ea doar îl face pe g „moale” (gh = 1 sunet + e + m = 3 sunete).",
        },
    },
    # p. 45 - Grupuri de sunete uzuale
    {
        "num": 45,
        "subject": "romana",
        "tag": "Limba română · Fonetică",
        "title": "Grupuri de sunete uzuale (oa, ea, ia, ie, ua, uă)",
        "rule": "Unele perechi de vocale se rostesc <strong>împreună, într-o singură silabă</strong>. Ele <strong>NU se despart</strong> la capăt de rând!",
        "tip": "Rostește cuvântul cu voce tare: în <strong>soa-re</strong> auzi „oa” dintr-o singură suflare (2 silabe, nu 3!).",
        "work_kicker": "Cele 6 grupuri pe care le întâlnești cel mai des",
        "work_class": "Clasa a II-a · Fonetică",
        "body_html": """
        <div class="grid-3">
          <div class="box-card"><div class="tag">Grupul OA</div><div class="big" style="color:var(--ro);">oa</div><div class="ex">s<strong>oa</strong>-re · fl<strong>oa</strong>-re</div></div>
          <div class="box-card"><div class="tag">Grupul EA</div><div class="big" style="color:var(--ro);">ea</div><div class="ex">st<strong>ea</strong> · s<strong>ea</strong>-ră</div></div>
          <div class="box-card"><div class="tag">Grupul IA</div><div class="big" style="color:var(--ro);">ia</div><div class="ex"><strong>ia</strong>r-nă · <strong>ia</strong>r-bă</div></div>
          <div class="box-card"><div class="tag">Grupul IE</div><div class="big" style="color:var(--ro);">ie</div><div class="ex"><strong>ie</strong>-pu-re · p<strong>ie</strong>-tre</div></div>
          <div class="box-card"><div class="tag">Grupul UA</div><div class="big" style="color:var(--ro);">ua</div><div class="ex">zi-<strong>ua</strong> · stea-<strong>ua</strong></div></div>
          <div class="box-card"><div class="tag">Grupul UĂ</div><div class="big" style="color:var(--ro);">uă</div><div class="ex">do-<strong>uă</strong> · no-<strong>uă</strong> · plo-<strong>uă</strong></div></div>
        </div>
        """,
        "trap": {
            "no": "e-pu-re · o-a-ie · do-u-ă",
            "yes": "ie-pu-re · oa-ie · do-uă",
            "note": "Atenție la cuvintele care ÎNCEP cu „ie”: scriem iepure, ied, ieri (cu i la început!), chiar dacă uneori, când vorbim repede, pare că încep cu „e”.",
        },
    },
    # p. 46 - Despartirea in silabe
    {
        "num": 46,
        "subject": "romana",
        "tag": "Limba română · Fonetică",
        "title": "Despărțirea cuvintelor în silabe",
        "rule": "<strong>Fiecare silabă are o vocală</strong> (a, ă, â, e, i, î, o, u). Nu există silabă formată doar din consoane.",
        "tip": "<strong>Truc de verificare:</strong><br>Pune palma sub bărbie și spune cuvântul rar. De câte ori coboară bărbia, atâtea silabe are.",
        "work_kicker": "Cele 4 reguli pe care le întâlnești cel mai des",
        "work_class": "Clasa a II-a · Fonetică",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">1. O consoană între vocale</div>
            <p class="desc">Consoana trece în silaba următoare (V-CV).</p>
            <div class="ex">c<span class="v">a</span><span class="dash">-</span>s<span class="v">ă</span> &nbsp;·&nbsp; m<span class="v">a</span><span class="dash">-</span>ș<span class="v">i</span><span class="dash">-</span>n<span class="v">ă</span></div>
          </div>
          <div class="box-card">
            <div class="tag">2. Două consoane între vocale</div>
            <p class="desc">Se despart între ele (VC-CV).</p>
            <div class="ex">c<span class="v">a</span>r<span class="dash">-</span>t<span class="v">e</span> &nbsp;·&nbsp; m<span class="v">u</span>n<span class="dash">-</span>t<span class="v">e</span></div>
          </div>
          <div class="box-card">
            <div class="tag">3. Excepție cu L sau R</div>
            <p class="desc">Dacă a doua e <strong>l</strong> sau <strong>r</strong> (după b, c, d, f, g, h, p, t, v), trec împreună.</p>
            <div class="ex">c<span class="v">a</span><span class="dash">-</span>pr<span class="v">ă</span> &nbsp;·&nbsp; t<span class="v">a</span><span class="dash">-</span>bl<span class="v">ă</span></div>
          </div>
          <div class="box-card">
            <div class="tag">4. Trei consoane între vocale</div>
            <p class="desc">Despărțim după prima consoană (VC-CCV).</p>
            <div class="ex">c<span class="v">o</span>n<span class="dash">-</span>str<span class="v">u</span>c<span class="dash">-</span>t<span class="v">o</span>r</div>
          </div>
        </div>
        """,
        "trap": {
            "no": "so-a-re · ca-rt-e",
            "yes": "soa-re · car-te",
            "note": "În „soa-re”, grupul „oa” nu se rupe. Iar la final de rând nu lăsa o singură literă pe rând.",
        },
    },
    # p. 47 - Scrierea cu î si â
    {
        "num": 47,
        "subject": "romana",
        "tag": "Limba română · Ortografie",
        "title": "Scrierea corectă cu î și â",
        "rule": "<strong>î</strong> se scrie la <strong>începutul</strong> și la <strong>sfârșitul</strong> cuvântului. <strong>â</strong> se scrie <strong>în interiorul</strong> cuvântului.",
        "tip": "<strong>Singura excepție importantă:</strong> cuvintele compuse păstrează <strong>î</strong> dacă al doilea cuvânt începe cu î: <em>ne + început = ne<strong>î</strong>nceput</em>, <em>re + întors = re<strong>î</strong>ntors</em>!",
        "work_kicker": "Unde pui î și unde pui â",
        "work_class": "Clasa a II-a · Ortografie",
        "body_html": """
        <div class="grid-3">
          <div class="box-card">
            <div class="tag">La început → Î</div>
            <div class="big" style="color:var(--ro);">î...</div>
            <div class="ex"><strong>î</strong>nvață · <strong>î</strong>mpărat<br><strong>î</strong>nger · <strong>î</strong>ntâi</div>
          </div>
          <div class="box-card">
            <div class="tag">La sfârșit → Î</div>
            <div class="big" style="color:var(--ro);">...î</div>
            <div class="ex">a cobor<strong>î</strong> · a ur<strong>î</strong><br>a hotăr<strong>î</strong> · a pâr<strong>î</strong></div>
          </div>
          <div class="box-card">
            <div class="tag">În interior → Â</div>
            <div class="big" style="color:var(--mate-dark);">...â...</div>
            <div class="ex">p<strong>â</strong>ine · c<strong>â</strong>ine<br>r<strong>â</strong>u · rom<strong>â</strong>n</div>
          </div>
        </div>
        <div class="box-card" style="background:var(--ro-pale); border-color:var(--ro-badge);">
          <div class="tag">Cuvinte compuse (păstrează î în mijloc!)</div>
          <p class="desc">ne<strong>î</strong>nțeles · ne<strong>î</strong>nfricat · re<strong>î</strong>ntâlnire · sub<strong>î</strong>nțeles · bine<strong>î</strong>nțeles</p>
        </div>
        """,
        "trap": {
            "no": "bineânțeles · neânceput · âmpărat",
            "yes": "bineînțeles · neînceput · împărat",
            "note": "Verifică dacă cuvântul e format din două bucăți: bine + înțeles → rămâne cu î!",
        },
    },
    # p. 48 - Scrierea cu m inainte de p si b
    {
        "num": 48,
        "subject": "romana",
        "tag": "Limba română · Ortografie",
        "title": "Scrierea cu m înainte de p și b",
        "rule": "Înainte de literele <strong>p</strong> și <strong>b</strong> scriem ÎNTOTDEAUNA <strong>m</strong>, niciodată <strong>n</strong>! (Nu te lua după cum pare că se aude când vorbești repede.)",
        "tip": "<strong>Truc de ținut minte:</strong> pentru <strong>m, p, b</strong> lipești ambele buze! De aceea <strong>m</strong> este „prietenul” lui <strong>p</strong> și <strong>b</strong>.",
        "work_kicker": "Exemple uzuale cu mp și mb",
        "work_class": "Clasa a II-a · Ortografie",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">Înainte de P → MP</div>
            <p class="desc" style="font-size:8.6pt; line-height:1.65; color:var(--ink);">
              î<strong>mp</strong>ărat · câ<strong>mp</strong> · ti<strong>mp</strong><br>
              co<strong>mp</strong>ot · lă<strong>mp</strong>i · î<strong>mp</strong>reună<br>
              i<strong>mp</strong>ortant · exe<strong>mp</strong>lu · si<strong>mp</strong>lu
            </p>
          </div>
          <div class="box-card">
            <div class="tag">Înainte de B → MB</div>
            <p class="desc" style="font-size:8.6pt; line-height:1.65; color:var(--ink);">
              u<strong>mb</strong>relă · zâ<strong>mb</strong>et · li<strong>mb</strong>ă<br>
              schi<strong>mb</strong> · bo<strong>mb</strong>oană · bu<strong>mb</strong>ac<br>
              sâ<strong>mb</strong>ătă · dece<strong>mb</strong>rie · u<strong>mb</strong>ră
            </p>
          </div>
        </div>
        <div class="box-card">
          <div class="tag">Cuvinte-capcană (excepții)</div>
          <p class="desc"><strong>Istanbul</strong> (nume propriu de oraș) și <strong>avanpost</strong> - în rest, în toate cuvintele din clasa a II-a scrii <strong>mp</strong> și <strong>mb</strong>!</p>
        </div>
        """,
        "trap": {
            "no": "unbrelă · bonboană · înpărat · tinp",
            "yes": "umbrelă · bomboană · împărat · timp",
            "note": "Când recitești tema la română, caută cu privirea toate grupurile „np” și „nb” și corectează-le imediat în „mp” și „mb”.",
        },
    },
    # NEW: Scrierea cu litera x (OMEN 3418 - Ortografie)
    {
        "num": 52,
        "subject": "romana",
        "tag": "Limba română · Ortografie",
        "title": "Scrierea cuvintelor cu litera x (cs / gz)",
        "rule": "<strong>X</strong> este o singură literă, dar se aude ca <strong>două sunete</strong>: fie <strong>cs</strong> (<em>pix, taxi</em>), fie <strong>gz</strong> (<em>examen, exemplu</em>).",
        "tip": "Nu scrie „cs” sau „gz” în locul lui <strong>x</strong> - dar atenție, există și câteva cuvinte care se scriu chiar cu <strong>cs</strong> (<em>rucsac, ticsit, cocs</em>)!",
        "work_kicker": "Cum se aude x în cuvintele din clasa a II-a",
        "work_class": "Clasa a II-a · Ortografie",
        "body_html": """
        <div class="grid-2">
          <div class="box-card" style="border-top:2pt solid var(--ro);">
            <div class="tag">X se aude „CS”</div>
            <p class="desc" style="font-size:8.6pt; line-height:1.65; color:var(--ink);">
              pi<strong>x</strong> · ta<strong>x</strong>i · bo<strong>x</strong> · fi<strong>x</strong><br>
              e<strong>x</strong>cursie · e<strong>x</strong>plicație · te<strong>x</strong>t<br>
              e<strong>x</strong>presie · a<strong>x</strong>ă · e<strong>x</strong>tra
            </p>
          </div>
          <div class="box-card" style="border-top:2pt solid var(--mate);">
            <div class="tag" style="color:var(--mate-dark);">X se aude „GZ”</div>
            <p class="desc" style="font-size:8.6pt; line-height:1.65; color:var(--ink);">
              e<strong>x</strong>amen · e<strong>x</strong>emplu · e<strong>x</strong>ercițiu<br>
              e<strong>x</strong>act · e<strong>x</strong>istă · a e<strong>x</strong>ersa<br>
              e<strong>x</strong>agerează · e<strong>x</strong>otic
            </p>
          </div>
        </div>
        <div class="box-card">
          <div class="tag">Atenție: 3 cuvinte care se scriu cu CS, nu cu X!</div>
          <p class="desc"><strong>rucsac</strong> · <strong>ticsit</strong> · <strong>cocs</strong> (iar cu <strong>cz</strong>: <em>eczemă</em>).</p>
        </div>
        """,
        "trap": {
            "no": "egzamen · egzercițiu · pics · ruxac",
            "yes": "examen · exercițiu · pix · rucsac",
            "note": "Ține minte regula de aur pentru școală: scriem „exercițiu” și „exemplu” cu X, dar „rucsac” cu CS!",
        },
    },
    # p. 49 - Semnele de punctuatie I
    {
        "num": 49,
        "subject": "romana",
        "tag": "Limba română · Punctuație",
        "title": "Semnele de punctuație I: .  ?  !",
        "rule": "Orice propoziție se termină cu un semn de punctuație care îți spune <strong>ce fel de propoziție</strong> este și <strong>cu ce ton</strong> o citești.",
        "tip": "Nu uita: după <strong>.</strong>, <strong>?</strong> și <strong>!</strong>, următoarea propoziție începe ÎNTOTDEAUNA cu <strong>literă mare</strong>!",
        "work_kicker": "Cele 3 semne de final de propoziție",
        "work_class": "Clasa a II-a · Punctuație",
        "body_html": """
        <div class="grid-3">
          <div class="box-card" style="text-align:center;">
            <div class="tag">Punctul</div>
            <div class="big" style="font-size:24pt; color:var(--mate);">.</div>
            <p class="desc">La finalul unei propoziții care <strong>spune / comunică</strong> ceva. Vocea coboară calm.</p>
            <div class="ex">Afară ninge liniștit<strong>.</strong></div>
          </div>
          <div class="box-card" style="text-align:center;">
            <div class="tag">Semnul întrebării</div>
            <div class="big" style="font-size:24pt; color:var(--ro);">?</div>
            <p class="desc">La finalul unei <strong>întrebări</strong> (Cine? Ce? Unde? Când? Cât?). Vocea urcă.</p>
            <div class="ex">Vii azi la joacă<strong>?</strong></div>
          </div>
          <div class="box-card" style="text-align:center;">
            <div class="tag">Semnul exclamării</div>
            <div class="big" style="font-size:24pt; color:var(--minte);">!</div>
            <p class="desc">Arată <strong>mirare, bucurie, strigăt, poruncă</strong> sau salut.</p>
            <div class="ex">Ce frumos a nins<strong>!</strong></div>
          </div>
        </div>
        """,
        "trap": {
            "no": "Lipsește semnul la final sau începi cu literă mică după „?”",
            "yes": "Unde mergi? Merg la bunici.",
            "note": "Verifică la fiecare dictare: început cu literă mare, final cu . / ? / !",
        },
    },
    # p. 50 - Semnele de punctuatie II
    {
        "num": 50,
        "subject": "romana",
        "tag": "Limba română · Punctuație",
        "title": "Semnele de punctuație II: ,  :  -",
        "rule": "<strong>Virgula (,)</strong> separă cuvintele dintr-o enumerare sau desparte o strigare de restul propoziției. <strong>Două puncte (:)</strong> anunță o enumerare sau vorbirea cuiva. <strong>Linia de dialog (-)</strong> arată că vorbește un personaj.",
        "tip": "Nu pune virgulă înainte de cuvântul <strong>„și”</strong> la sfârșitul unei enumerări: <em>mere, pere și nuci</em>.",
        "work_kicker": "Cum folosești virgula, două puncte și dialogul",
        "work_class": "Clasa a II-a · Punctuație",
        "body_html": """
        <div class="grid-3">
          <div class="box-card">
            <div class="tag">Virgula ( , )</div>
            <p class="desc"><strong>1. Enumerare:</strong> Am luat caiete<strong>,</strong> creioane și radieră.<br><strong>2. Strigare:</strong> <strong>Ioana,</strong> vino aici!</p>
          </div>
          <div class="box-card">
            <div class="tag">Două puncte ( : )</div>
            <p class="desc"><strong>1. Înainte de listă:</strong> În coș sunt<strong>:</strong> mere, nuci și gutui.<br><strong>2. Înainte de dialog:</strong> Mama spune<strong>:</strong></p>
          </div>
          <div class="box-card">
            <div class="tag">Linia de dialog ( - )</div>
            <p class="desc">Se pune la <strong>început de rând nou</strong> (cu alineat), de fiecare dată când vorbește altcineva:<br><strong>- Bună ziua!</strong></p>
          </div>
        </div>
        """,
        "trap": {
            "no": "Am cumpărat mere, pere, și banane.",
            "yes": "Am cumpărat mere, pere și banane.",
            "note": "Între ultimele două lucruri din enumerare punem „și”, FĂRĂ virgulă înaintea lui.",
        },
    },
    # p. 51 - Ortograme I
    {
        "num": 51,
        "subject": "romana",
        "tag": "Limba română · Ortograme",
        "title": "Ortograme I: s-a / sa și s-au / sau",
        "rule": "<strong>Cu cratimă (s-a, s-au)</strong> = urmează o <strong>acțiune</strong> (ce a făcut cineva).<br><strong>Legat (sa, sau)</strong> = poți înlocui cu <strong>„a ei”</strong> sau <strong>„ori”</strong>.",
        "tip": "Când nu ești sigur, fă înlocuirea în gând. Dacă sună bine cu „ori” sau „a ei”, scrie <strong>fără cratimă</strong>.",
        "work_kicker": "Cele 4 forme, față în față",
        "work_class": "Clasa a II-a · Ortografie",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">s-a (+ acțiune)</div>
            <p class="desc">Se scrie cu cratimă când urmează un cuvânt care arată o acțiune.</p>
            <div class="ex">Andrei <strong>s-a dus</strong> la școală.</div>
          </div>
          <div class="box-card">
            <div class="tag" style="color:var(--mate-dark);">sa (= a ei / lui)</div>
            <p class="desc">Se scrie legat când arată al cui este lucrul (poți pune „ei”).</p>
            <div class="ex">Cartea <strong>sa</strong> (a ei) e pe bancă.</div>
          </div>
          <div class="box-card">
            <div class="tag">s-au (+ acțiune, mai mulți)</div>
            <p class="desc">Se scrie cu cratimă când mai mulți au făcut o acțiune.</p>
            <div class="ex">Copiii <strong>s-au jucat</strong> în parc.</div>
          </div>
          <div class="box-card">
            <div class="tag" style="color:var(--mate-dark);">sau (= ori)</div>
            <p class="desc">Se scrie legat când alegi între două lucruri (înlocuiește cu „ori”).</p>
            <div class="ex">Vrei mere <strong>sau</strong> (ori) pere?</div>
          </div>
        </div>
        """,
        "trap": {
            "no": "Colega s-a adus caietul",
            "yes": "Colega sa a adus caietul",
            "note": "Verifică sensul: „colega ei” → deci „sa” legat! Dar în „Colega s-a bucurat”, „bucurat” e acțiune → „s-a” cu cratimă.",
        },
    },
    # p. 52 - Ortograme II
    {
        "num": 52,
        "subject": "romana",
        "tag": "Limba română · Ortograme",
        "title": "Ortograme II: într-un, dintr-un, l-a / la",
        "rule": "<strong>într-un, într-o, dintr-un, dintr-o</strong> se scriu ÎNTOTDEAUNA cu cratimă (vin din <em>întru + un</em>). După <strong>l-a</strong> urmează o acțiune; <strong>la</strong> arată locul sau direcția.",
        "tip": "<strong>Test rapid pentru l-a / la:</strong> dacă răspunde la întrebarea <em>„Unde?”</em> (la școală, la bunici), scrii <strong>la</strong> legat!",
        "work_kicker": "Cum le folosești fără greșeală",
        "work_class": "Clasa a II-a · Ortografie",
        "body_html": """
        <div class="grid-2">
          <div class="box-card">
            <div class="tag">într-un / într-o</div>
            <p class="desc">Arată locul („în interiorul unui...”). Mereu cu cratimă!</p>
            <div class="ex">Stă <strong>într-o</strong> casă · Pune <strong>într-un</strong> coș.</div>
          </div>
          <div class="box-card">
            <div class="tag">dintr-un / dintr-o</div>
            <p class="desc">Arată de unde vine ceva („din...”). Mereu cu cratimă!</p>
            <div class="ex">A ieșit <strong>dintr-un</strong> nor · <strong>dintr-o</strong> dată.</div>
          </div>
          <div class="box-card">
            <div class="tag">l-a (+ acțiune)</div>
            <p class="desc">„pe el + a făcut ceva” (urmează o acțiune).</p>
            <div class="ex">Mama <strong>l-a chemat</strong> pe Mihai.</div>
          </div>
          <div class="box-card">
            <div class="tag" style="color:var(--mate-dark);">la (Unde? / Când?)</div>
            <p class="desc">Arată locul, direcția sau ora (fără cratimă).</p>
            <div class="ex">Mergem <strong>la</strong> munte <strong>la</strong> ora 8.</div>
          </div>
        </div>
        """,
        "trap": {
            "no": "întrun parc · dintro carte · Merg l-a bunici",
            "yes": "într-un parc · dintr-o carte · Merg la bunici",
            "note": "Nu există „întrun” sau „dintro” scrise legat! Cratima stă mereu între „r” și „u/o”.",
        },
    },
    # p. 53 - Ortograme III
    {
        "num": 53,
        "subject": "romana",
        "tag": "Limba română · Ortograme",
        "title": "Ortograme III: ne-a / nea, ne-am / neam, i-a / ia",
        "rule": "<strong>Cu cratimă</strong> (ne-a, ne-am, i-a) = urmează o <strong>acțiune</strong> (ne-a spus, ne-am jucat, i-a dat). <strong>Legat</strong> = are alt sens (zăpadă, rudă, a lua).",
        "tip": "<strong>Test rapid pentru i-a / ia:</strong> dacă poți înlocui cu <strong>„prinde / apucă / cumpără”</strong> (<em>Ia cartea!</em>), scrie <strong>ia</strong> legat!",
        "work_kicker": "Cele 3 perechi-capcană explicate simplu",
        "work_class": "Clasa a II-a · Ortografie",
        "body_html": """
        <table class="info-table">
          <tr><th>Cu cratimă (+ acțiune)</th><th>Legat (alt înțeles)</th></tr>
          <tr>
            <td><strong>ne-a</strong>: Învățătoarea <strong>ne-a lăudat</strong>.</td>
            <td><strong>nea</strong> (= zăpadă / nenea): Afară cade <strong>nea</strong> (zăpadă).</td>
          </tr>
          <tr>
            <td><strong>ne-am</strong>: Noi <strong>ne-am bucurat</strong> mult.</td>
            <td><strong>neam</strong> (= rudă / popor): E din <strong>neam</strong> de viteji.</td>
          </tr>
          <tr>
            <td><strong>i-a</strong>: Elena <strong>i-a oferit</strong> o floare.</td>
            <td><strong>ia</strong> (= a lua / uite!): <strong>Ia</strong> ghiozdanul! · <strong>Ia</strong> privește!</td>
          </tr>
        </table>
        """,
        "trap": {
            "no": "Ana ia dat un creion · I-a cartea de pe masă!",
            "yes": "Ana i-a dat un creion · Ia cartea de pe masă!",
            "note": "În „i-a dat”, „dat” e acțiune → cu cratimă. În „Ia cartea!”, chiar „ia” e acțiunea (a lua) → legat!",
        },
    },
    # p. 54 - Sinonime si antonime
    {
        "num": 54,
        "subject": "romana",
        "tag": "Limba română · Vocabular",
        "title": "Cuvinte cu același sens și cu sens opus",
        "rule": "<strong>Sinonimele</strong> sunt cuvinte diferite care au <strong>același înțeles</strong> (vesel = bucuros). <strong>Antonimele</strong> au <strong>înțeles opus</strong> (vesel ≠ trist).",
        "tip": "Ca să nu le încurci: <strong>S</strong>inonime = <strong>S</strong>ens asemănător; <strong>A</strong>ntonime = <strong>A</strong>lt sens (opus).",
        "work_kicker": "Exemple utile pentru compuneri și teme",
        "work_class": "Clasa a II-a · Vocabular",
        "body_html": """
        <div class="grid-2">
          <div class="box-card" style="border-top:2pt solid var(--ok);">
            <div class="tag" style="color:var(--ok);">Același sens (Sinonime)</div>
            <p class="desc" style="line-height:1.65;">
              • <strong>nea</strong> = zăpadă = omăt<br>
              • <strong>prieten</strong> = amic = tovarăș<br>
              • <strong>harnic</strong> = silitor = muncitor<br>
              • <strong>a spune</strong> = a zice = a povesti<br>
              • <strong>drum</strong> = cale = cărare
            </p>
          </div>
          <div class="box-card" style="border-top:2pt solid var(--ro);">
            <div class="tag">Sens opus (Antonime)</div>
            <p class="desc" style="line-height:1.65;">
              • <strong>zi</strong> ≠ noapte<br>
              • <strong>cald</strong> ≠ rece<br>
              • <strong>harnic</strong> ≠ leneș<br>
              • <strong>aproape</strong> ≠ departe<br>
              • <strong>a urca</strong> ≠ a coborî
            </p>
          </div>
        </div>
        """,
        "trap": {
            "no": "Sensul opus pentru „mare” este „micuț” sau „nu mare”",
            "yes": "Sensul opus pentru „mare” este „mic”",
            "note": "Caută un alt cuvânt cu sens opus (cald ≠ rece), nu pune doar „nu” în fața cuvântului!",
        },
    },
    # p. 55 - Omonime si familia de cuvinte
    {
        "num": 55,
        "subject": "romana",
        "tag": "Limba română · Vocabular",
        "title": "Aceeași formă, sens diferit + Familia de cuvinte",
        "rule": "Unele cuvinte se scriu <strong>exact la fel</strong>, dar înseamnă lucruri diferite, în funcție de propoziție (<strong>broască</strong> de râu / <strong>broască</strong> la ușă). <strong>Familia de cuvinte</strong> adună cuvintele înrudite, formate din același cuvânt de bază.",
        "tip": "Ca să verifici dacă două cuvinte sunt din aceeași familie, întreabă-te: <em>au aceeași rădăcină ȘI legătură de sens?</em>",
        "work_kicker": "Exemple clare pentru ambele noțiuni",
        "work_class": "Clasa a II-a · Vocabular",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2.2mm;">
          <div class="tag">Copacul familiei de cuvinte (aceeași rădăcină + legătură de sens)</div>
          {word_family_tree_svg("pădur-", ["pădure", "pădurar", "pădurice", "împădurit"])}
        </div>
        <div class="box-card" style="padding:1.8mm 2.4mm;">
          <div class="tag">Aceeași formă, sens diferit (omonime)</div>
          <p class="desc"><strong>lac</strong> (de apă / de unghii) · <strong>toc</strong> (de pantof / de ochelari) · <strong>poartă</strong> (de fotbal / el poartă) · <strong>nouă</strong> (9 / carte nouă)</p>
        </div>
        """,
        "trap": {
            "no": "„carte” și „cartof” sunt din aceeași familie (încep cu „cart”)",
            "yes": "NU sunt înrudite! „carte” → cărticică, cărturar (au legătură de sens).",
            "note": "Nu e destul să semene la litere - cuvintele din aceeași familie trebuie să aibă legătură de înțeles!",
        },
    },
    # p. 56 - Propozitia
    {
        "num": 56,
        "subject": "romana",
        "tag": "Limba română · Comunicare",
        "title": "Propoziția (simplă și dezvoltată)",
        "rule": "Propoziția este o <strong>comunicare cu înțeles</strong>, formată dintr-un cuvânt sau din mai multe cuvinte. Începe cu <strong>literă mare</strong> și se termină cu <strong>. ? !</strong>.",
        "tip": "O <strong>propoziție simplă</strong> are doar 2 idei: <em>Cine? + Ce face?</em> (Copilul citește.). Dacă adaugi detalii (<em>unde, când, ce?</em>), devine <strong>dezvoltată</strong>.",
        "work_kicker": "Cum transformi o propoziție simplă în una bogată",
        "work_class": "Clasa a II-a · Comunicare",
        "body_html": f"""
        <div class="box-card" style="padding:2mm 2.4mm;">
          <div class="tag">Trenulețul propoziției (simplă → dezvoltată)</div>
          {sentence_train_svg()}
        </div>
        <div class="box-card" style="background:var(--ro-pale); border-color:var(--ro-badge); padding:1.8mm 2.5mm;">
          <p class="desc"><strong>Simplă:</strong> Copilul citește. &nbsp;→&nbsp; <strong>Dezvoltată:</strong> Copilul <em>harnic</em> citește <em>o carte</em> <em>în parc</em>.</p>
        </div>
        """,
        "trap": {
            "no": "„Pisica albă și pufoasă de pe gard.” (lipsește acțiunea!)",
            "yes": "„Pisica albă și pufoasă doarme pe gard.”",
            "note": "O propoziție completă are nevoie de un cuvânt care arată ce face / cum este (doarme, aleargă, este).",
        },
    },
    # p. 57 - Textul narativ
    {
        "num": 57,
        "subject": "romana",
        "tag": "Limba română · Lectură",
        "title": "Textul narativ (povestirea)",
        "rule": "Textul narativ <strong>povestește o întâmplare</strong> în ordine. Are mereu <strong>titlu</strong>, <strong>autor</strong>, <strong>personaje</strong>, <strong>timp</strong> și <strong>loc</strong>.",
        "tip": "Orice poveste are 3 părți clare: <strong>Începutul</strong> (cine, unde, când), <strong>Cuprinsul</strong> (ce se întâmplă) și <strong>Încheierea</strong> (cum se termină).",
        "work_kicker": "Harta unei povestiri (cele 5 întrebări)",
        "work_class": "Clasa a II-a · Lectură",
        "body_html": """
        <div class="grid-3">
          <div class="box-card">
            <div class="tag">1. Începutul (Introducere)</div>
            <p class="desc">Aflăm <strong>când</strong>, <strong>unde</strong> și <strong>cine</strong> sunt personajele.</p>
            <div class="ex">„Într-o zi de toamnă, în pădure...”</div>
          </div>
          <div class="box-card">
            <div class="tag">2. Cuprinsul (Întâmplarea)</div>
            <p class="desc">Aici apar acțiunile, dialogurile și problema de rezolvat.</p>
            <div class="ex">„Deodată, ariciul a auzit...”</div>
          </div>
          <div class="box-card">
            <div class="tag">3. Încheierea (Finalul)</div>
            <p class="desc">Cum se rezolvă totul și ce au învățat personajele.</p>
            <div class="ex">„De atunci, au rămas prieteni.”</div>
          </div>
        </div>
        <div class="box-card">
          <div class="tag">Întrebări rapide pe text</div>
          <p class="desc"><strong>Personaje</strong> = cine participă la întâmplare · <strong>Timp</strong> = când? · <strong>Loc</strong> = unde? · <strong>Învățătură</strong> = ce ne transmite povestea?</p>
        </div>
        """,
        "trap": {
            "no": "Să povestești textul amestecând finalul cu începutul",
            "yes": "Urmărești ordinea întâmplărilor: Mai întâi → Apoi → După aceea → La final",
            "note": "Când povestești cu cuvintele tale, folosește propoziții scurte și păstrează ordinea evenimentelor.",
        },
    },
    # p. 58 - Textul liric (poezia)
    {
        "num": 58,
        "subject": "romana",
        "tag": "Limba română · Lectură",
        "title": "Textul liric (poezia): vers, strofă, rimă",
        "rule": "Poezia exprimă <strong>sentimente și emoții</strong> sau descrie <strong>tablouri din natură</strong>. Este alcătuită din <strong>versuri</strong> (rânduri) grupate în <strong>strofe</strong>.",
        "tip": "<strong>Rima</strong> înseamnă potrivirea sunetelor de la <strong>sfârșitul versurilor</strong> (<em>soare / floare</em>, <em>vânt / pământ</em>).",
        "work_kicker": "Cum recunoști elementele unei poezii",
        "work_class": "Clasa a II-a · Lectură",
        "body_html": """
        <div class="grid-2">
          <div class="box-card" style="background:var(--ro-pale); border-color:var(--ro-badge);">
            <div class="tag">Exemplu de strofă (4 versuri)</div>
            <p class="desc" style="color:var(--ink); font-style:italic; line-height:1.65; font-size:8.3pt;">
              „Zboară fulgii din <strong style="color:var(--ro);">nor</strong>, &nbsp;(versul 1)<br>
              Peste satul alb, u<strong style="color:var(--ro);">șor</strong>, &nbsp;(versul 2)<br>
              Iarna așterne alb <strong style="color:var(--mate-dark);">covor</strong> &nbsp;(versul 3)<br>
              Până sus, pe delu<strong style="color:var(--mate-dark);">șor</strong>.” (versul 4)
            </p>
          </div>
          <div class="box-card">
            <div class="tag">Cele 3 cuvinte-cheie</div>
            <p class="desc" style="line-height:1.58;">
              • <strong>Vers</strong> = un singur rând din poezie.<br>
              • <strong>Strofă</strong> = o grupă de versuri (despărțită de alta printr-un rând liber).<br>
              • <strong>Rimă</strong> = finaluri care sună la fel (<em>nor / ușor</em>).
            </p>
          </div>
        </div>
        """,
        "trap": {
            "no": "Confunzi versul (1 rând) cu strofa (toată grupa de 4 rânduri)",
            "yes": "1 rând = 1 vers · 4 rânduri grupate = 1 strofă",
            "note": "Când ți se cere „transcrie a doua strofă”, copiezi toată grupa a doua de versuri, nu doar rândul 2!",
        },
    },
    # p. 59 - Textul informativ
    {
        "num": 59,
        "subject": "romana",
        "tag": "Limba română · Lectură",
        "title": "Textul informativ: cum găsești răspunsul",
        "rule": "Textul informativ ne dă <strong>informații reale și exacte</strong> (despre animale, planete, invenții, natură), fără personaje inventate.",
        "tip": "Nu răspunde din memorie! <strong>Întoarce-te în text</strong> și subliniază cu creionul propoziția exactă în care se află răspunsul.",
        "work_kicker": "Metoda în 3 pași pentru întrebări pe text",
        "work_class": "Clasa a II-a · Lectură",
        "body_html": """
        <div class="step-list">
          <div class="step-item"><div class="step-dot">1</div><p><strong>Citește titlul și întrebările</strong>: așa știi ce informație cauți (un număr, un loc, o cauză).</p></div>
          <div class="step-item"><div class="step-dot">2</div><p><strong>Caută cuvântul-cheie din întrebare direct în text</strong> și subliniază cu creionul propoziția potrivită.</p></div>
          <div class="step-item"><div class="step-dot">3</div><p><strong>Formulează un răspuns complet</strong> (pornind din întrebare), nu doar un singur cuvânt.</p></div>
        </div>
        <div class="box-card">
          <div class="tag">Diferența dintre poveste și text informativ</div>
          <p class="desc"><strong>Narativ:</strong> „Ursul i-a spus vulpii...” (poveste) &nbsp;·&nbsp; <strong>Informativ:</strong> „Ursul brun trăiește în pădurile de munte și hibernează iarna.” (fapte reale)</p>
        </div>
        """,
        "trap": {
            "no": "Întrebare: „Unde trăiește ursul?” → Răspuns: „În pădure.”",
            "yes": "Răspuns complet: „Ursul brun trăiește în pădurile de munte.”",
            "note": "Un răspuns complet pornește din cuvintele întrebării și se termină cu punct.",
        },
    },
    # p. 60 - Scrierea functionala
    {
        "num": 60,
        "subject": "romana",
        "tag": "Limba română · Scriere",
        "title": "Biletul, felicitarea și afișul",
        "rule": "Fiecare text scurt de zi cu zi are o <strong>structură fixă</strong>: <strong>Biletul</strong> anunță scurt pe cineva, <strong>Felicitarea</strong> transmite o urare, iar <strong>Afișul</strong> invită la un eveniment.",
        "tip": "La <strong>bilet</strong> nu uita cele 4 părți: <strong>Data</strong> (dreapta sus), <strong>Adresarea</strong> (Dragă...), <strong>Mesajul scurt</strong>, <strong>Semnătura</strong> (dreapta jos).",
        "work_kicker": "Cele 3 modele vizuale pe care le poți copia ca structură",
        "work_class": "Clasa a II-a · Scriere",
        "body_html": """
        <div class="grid-3">
          <div class="paper-sheet">
            <div class="tag" style="color:var(--ro-dark); margin-bottom:1mm;">1. Biletul</div>
            <div class="r">12 mai 2026</div>
            <div><strong>Dragă mamă,</strong></div>
            <div>Am mers la bibliotecă cu Radu. Mă întorc la ora 16.</div>
            <div class="r" style="margin-top:1.5mm; color:var(--ink);"><strong>Mara</strong></div>
          </div>
          <div class="paper-sheet">
            <div class="tag" style="color:var(--mate-dark); margin-bottom:1mm;">2. Felicitarea</div>
            <div><strong>Dragă bunică,</strong></div>
            <div>Îți urez La mulți ani, sănătate și multe bucurii!</div>
            <div class="r" style="margin-top:2mm; color:var(--ink);"><strong>Cu drag, Vlad</strong></div>
          </div>
          <div class="paper-sheet">
            <div class="tag" style="color:var(--minte-dark); margin-bottom:1mm;">3. Afișul</div>
            <div class="c">SERBAREA DE IARNĂ</div>
            <div><strong>Când?</strong> 18 dec., ora 10</div>
            <div><strong>Unde?</strong> Sala festivă</div>
            <div><strong>Cine?</strong> Clasa a II-a A</div>
          </div>
        </div>
        """,
        "trap": {
            "no": "Uiți data sau semnătura pe bilet (nu se știe cine l-a scris!)",
            "yes": "Bilet = Dată + Cui scrii + Mesaj scurt + Semnătură",
            "note": "La afiș verifică mereu cele 3 întrebări obligatorii: CE? CÂND? UNDE?",
        },
    },
    # p. 61 - Asezarea textului in pagina
    {
        "num": 61,
        "subject": "romana",
        "tag": "Limba română · Scriere",
        "title": "Așezarea corectă a textului în pagină",
        "rule": "Un caiet îngrijit se citește ușor: <strong>Data</strong> sus în dreapta, <strong>Titlul</strong> pe mijloc, <strong>Alineat</strong> (2 degete spațiu) la fiecare idee nouă și la fiecare linie de dialog.",
        "tip": "Lasă un <strong>rând liber</strong> între titlu și text - pagina va arăta imediat ordonată și curată!",
        "work_kicker": "Cum trebuie să arate pagina din caietul de română",
        "work_class": "Clasa a II-a · Scriere",
        "body_html": f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Model vizual de pagină așezată corect</div>
          {notebook_page_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.5mm 2mm;"><div class="tag">Alineatul</div><p class="desc">Lași <strong>2 degete</strong> la început de text și la fiecare idee nouă.</p></div>
          <div class="box-card" style="padding:1.5mm 2mm;"><div class="tag">Dialogul</div><p class="desc">Fiecare replică începe pe <strong>rând nou</strong> cu linie de dialog (—).</p></div>
        </div>
        """,
        "trap": {
            "no": "Scrii dialogul în continuare pe același rând, fără alineat",
            "yes": "Fiecare replică de dialog începe pe rând nou, cu alineat și „-”",
            "note": "Nu scrie până în marginea foii și nu înghesui cuvintele la capăt de rând - desparte corect în silabe.",
        },
    },
]
