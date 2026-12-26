"""Upgrade build_5_6_ani_ro.py into full Picture-Book mode (74% visual / 26% parent prompt)."""
import re
from pathlib import Path

P = Path(__file__).resolve().parent.parent
txt = P.read_text(encoding="utf-8")

# 1) Add kids_art_svg import
if "from kids_art_svg import" not in txt:
    txt = txt.replace(
        "from clock_svg import clock_svg, digital_pill",
        "from clock_svg import clock_svg, digital_pill\n"
        "from kids_art_svg import ("
        "hand_svg, dice_svg, icon_svg, croc_compare_svg, train_numbers_svg, "
        "ten_frame_svg, spatial_scene_svg, symmetry_art_svg, tracing_card_svg, "
        "CYAN, ROSE, LAV, HONEY, MINT)"
    )

# 2) Add "layout": "kids" to every page dict
txt = re.sub(r'("subject":\s*"(?:mate|romana|minte)",)', r'\1 "layout": "kids",', txt)
# Avoid double layout if re-run
txt = txt.replace('"layout": "kids", "layout": "kids",', '"layout": "kids",')

P.write_text(txt, encoding="utf-8")


def set_body(title_substr: str, body_expr: str):
    cur = P.read_text(encoding="utf-8")
    idx = cur.find(title_substr)
    if idx == -1:
        print("  MISS title:", title_substr)
        return
    m = re.search(r'"body_html":\s*f?"""[\s\S]*?"""', cur[idx:])
    if not m:
        print("  MISS body:", title_substr)
        return
    s, e = idx + m.start(), idx + m.end()
    P.write_text(cur[:s] + f'"body_html": {body_expr}' + cur[e:], encoding="utf-8")
    print("  [OK]", title_substr)


# p. 4: 0-5 with illustrated hands!
set_body("Cifrele de la 0 la 5", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2.5mm;"><span class="big" style="font-size:24pt; color:var(--mate);">0</span>{hand_svg(0, 38)}</div></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2.5mm;"><span class="big" style="font-size:24pt; color:var(--mate);">1</span>{hand_svg(1, 38)}</div></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2.5mm;"><span class="big" style="font-size:24pt; color:var(--mate);">2</span>{hand_svg(2, 38)}</div></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2.5mm;"><span class="big" style="font-size:24pt; color:var(--ro);">3</span>{hand_svg(3, 38)}</div></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2.5mm;"><span class="big" style="font-size:24pt; color:var(--ro);">4</span>{hand_svg(4, 38)}</div></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2.5mm;"><span class="big" style="font-size:24pt; color:var(--minte);">5</span>{hand_svg(5, 38)}</div></div>
        </div>
        """''')

# p. 5: 6-10 with two hands (5 + rest)
set_body("Cifrele de la 6 la 10", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:18pt; color:var(--mate);">6</div><div style="display:flex; justify-content:center; gap:1mm;">{hand_svg(5, 28)}{hand_svg(1, 28)}</div><p class="desc">5 + 1</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:18pt; color:var(--mate);">7</div><div style="display:flex; justify-content:center; gap:1mm;">{hand_svg(5, 28)}{hand_svg(2, 28)}</div><p class="desc">5 + 2</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:18pt; color:var(--ro);">8</div><div style="display:flex; justify-content:center; gap:1mm;">{hand_svg(5, 28)}{hand_svg(3, 28)}</div><p class="desc">5 + 3</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:18pt; color:var(--ro);">9</div><div style="display:flex; justify-content:center; gap:1mm;">{hand_svg(5, 28)}{hand_svg(4, 28)}</div><p class="desc">5 + 4</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm; grid-column:span 2; background:var(--mate-pale); border-color:var(--mate-badge);"><div class="big" style="font-size:18pt; color:var(--mate-dark);">10 = 5 + 5</div><div style="display:flex; justify-content:center; gap:3mm;">{hand_svg(5, 32)}{hand_svg(5, 32)}</div><p class="desc">Două mâini pline!</p></div>
        </div>
        """''')

# p. 6: Subitizare with 3D pastel dice!
set_body("Vezi câte sunt dintr-o singură privire", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.8mm;">{dice_svg(1, 44, CYAN)}<p class="desc"><strong>1</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">{dice_svg(2, 44, CYAN)}<p class="desc"><strong>2</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">{dice_svg(3, 44, ROSE)}<p class="desc"><strong>3</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">{dice_svg(4, 44, ROSE)}<p class="desc"><strong>4</strong> (pătrat)</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">{dice_svg(5, 44, LAV)}<p class="desc"><strong>5</strong> (4 + mijloc)</p></div>
          <div class="box-card" style="text-align:center; padding:1.8mm;">{dice_svg(6, 44, MINT)}<p class="desc"><strong>6</strong> (3 + 3)</p></div>
        </div>
        """''')

# p. 7: Multimi 1 la 1 with illustrated apples & stars!
set_body("Mulțimi și perechi 1 la 1", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:2mm;">
            <div class="tag">Tot atâtea (=)</div>
            <div style="display:flex; justify-content:center; gap:1.5mm;">{icon_svg("apple", 24)}{icon_svg("apple", 24)}{icon_svg("apple", 24)}</div>
            <div style="color:var(--muted); font-size:9pt; line-height:0.9;">| &nbsp;&nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;&nbsp; |</div>
            <div style="display:flex; justify-content:center; gap:1.5mm;">{icon_svg("star", 24)}{icon_svg("star", 24)}{icon_svg("star", 24)}</div>
            <p class="desc" style="margin-top:1mm;">3 = 3 (perechi complete!)</p>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm;">
            <div class="tag">Mai multe (+)</div>
            <div style="display:flex; justify-content:center; gap:1mm;">{icon_svg("apple", 22)}{icon_svg("apple", 22)}{icon_svg("apple", 22)}{icon_svg("apple", 22)}</div>
            <div style="color:var(--muted); font-size:9pt; line-height:0.9;">| &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp; |</div>
            <div style="display:flex; justify-content:center; gap:1mm;">{icon_svg("star", 22)}{icon_svg("star", 22)}{icon_svg("star", 22)}</div>
            <p class="desc" style="margin-top:1mm;">4 mere &gt; 3 stele</p>
          </div>
          <div class="box-card" style="text-align:center; padding:2mm;">
            <div class="tag">Mai puține (-)</div>
            <div style="display:flex; justify-content:center; gap:1.5mm;">{icon_svg("apple", 22)}{icon_svg("apple", 22)}</div>
            <div style="color:var(--muted); font-size:9pt; line-height:0.9;">| &nbsp;&nbsp;&nbsp;&nbsp; |</div>
            <div style="display:flex; justify-content:center; gap:1mm;">{icon_svg("star", 22)}{icon_svg("star", 22)}{icon_svg("star", 22)}{icon_svg("star", 22)}</div>
            <p class="desc" style="margin-top:1mm;">2 mere &lt; 4 stele</p>
          </div>
        </div>
        """''')

# p. 8: Hungry Crocodile!
set_body("Mai mult, mai puțin, la fel", '''f"""
        <div class="box-card" style="padding:2mm 2.5mm;">
          <div class="tag">Crocodilul flămând deschide gura spre grămada MARE!</div>
          {croc_compare_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="big" style="font-size:18pt; color:var(--mate);">&lt;</div><p class="desc">3 &lt; 6 (mai puțin)</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="big" style="font-size:18pt; color:var(--ro);">&gt;</div><p class="desc">8 &gt; 4 (mai mult)</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="big" style="font-size:18pt; color:var(--minte);">=</div><p class="desc">5 = 5 (la fel)</p></div>
        </div>
        """''')

# p. 9: Vecinii numerelor with colorful Train!
set_body("Vecinii numerelor (1-10)", '''f"""
        <div class="box-card" style="padding:2mm;">
          <div class="tag">Trenulețul vecinilor lui 5 (4 înainte, 6 după!)</div>
          {train_numbers_svg([("3", ""), ("4", "înainte"), ("5", "AICI!"), ("6", "după"), ("7", "")], highlight=2)}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="big" style="font-size:14pt;">3 · <span style="color:var(--mate);">4</span> · 5</div></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="big" style="font-size:14pt;">6 · <span style="color:var(--ro);">7</span> · 8</div></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div class="big" style="font-size:14pt;">8 · <span style="color:var(--minte);">9</span> · 10</div></div>
        </div>
        """''')

# p. 10: Numeralul ordinal with colorful Train!
set_body("Primul, al doilea, al treilea... ultimul!", '''f"""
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
        """''')

# p. 11: Prietenii lui 5 & 10 with 5-frame & 10-frame!
set_body("Prietenii lui 5 și prietenii lui 10", '''f"""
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
        """''')

# p. 12: Primele adunari with real apples & balloons!
set_body("Primele adunări prin povești", '''f"""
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
        """''')

# p. 13: Primele scaderi with balloons flying away!
set_body("Primele scăderi prin povești", '''f"""
        <div class="box-card" style="padding:2mm; text-align:center;">
          <div class="tag">5 baloane - 2 sparte = 3 baloane</div>
          <div style="display:flex; align-items:center; justify-content:center; gap:2mm; margin:1mm 0;">
            {icon_svg("balloon", 30)}{icon_svg("balloon", 30)}{icon_svg("balloon", 30)}
            {icon_svg("balloon_pop", 30)}{icon_svg("balloon_pop", 30)}
            <span style="font-size:16pt; font-weight:800; color:var(--ink);">= 3</span>
          </div>
        </div>
        <div class="box-card" style="padding:2mm; text-align:center;">
          <div class="tag">6 stele - 2 ascunse = 4 stele</div>
          <div style="display:flex; align-items:center; justify-content:center; gap:2mm; margin:1mm 0;">
            {icon_svg("star", 28)}{icon_svg("star", 28)}{icon_svg("star", 28)}{icon_svg("star", 28)}
            <span style="opacity:0.25;">{icon_svg("star", 28)}</span><span style="opacity:0.25;">{icon_svg("star", 28)}</span>
            <span style="font-size:16pt; font-weight:800; color:var(--ink);">= 4</span>
          </div>
        </div>
        """''')

# p. 20: Pozitii spatiale with 4 illustrated scenes!
set_body("Poziții spațiale (sus/jos, stânga/dreapta)", '''f"""
        <div class="grid-2">
          <div class="box-card" style="text-align:center; padding:1.6mm;">{spatial_scene_svg("sus_jos")}</div>
          <div class="box-card" style="text-align:center; padding:1.6mm;">{spatial_scene_svg("stanga_dreapta")}</div>
          <div class="box-card" style="text-align:center; padding:1.6mm;">{spatial_scene_svg("inauntru_afara")}</div>
          <div class="box-card" style="text-align:center; padding:1.6mm;">{spatial_scene_svg("fata_spate")}</div>
        </div>
        """''')

# p. 26: Simetria with real Butterfly, Heart, Leaf!
set_body("Simetria în oglindă", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="tag">Fluturele</div>{symmetry_art_svg("butterfly")}<p class="desc">Stânga = Dreapta</p></div>
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="tag">Inima</div>{symmetry_art_svg("heart")}<p class="desc">Două jumătăți egale</p></div>
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="tag">Frunza</div>{symmetry_art_svg("leaf")}<p class="desc">Nervura = oglinda</p></div>
        </div>
        """''')

# p. 27: Gaseste intrusul with 3 illustrated icon rows (child POINTS without reading!)
set_body("Găsește intrusul și potrivește perechea", '''f"""
        <div style="display:flex; flex-direction:column; gap:2mm;">
          <div class="box-card" style="display:flex; align-items:center; justify-content:space-around; padding:1.6mm 2.5mm;">
            {icon_svg("apple", 30)}{icon_svg("pear", 30)}{icon_svg("banana", 30)}
            <div style="border:1.6pt dashed var(--ro); border-radius:2.5mm; padding:0.6mm 1.5mm; background:var(--ro-pale);">{icon_svg("carrot", 30)}</div>
          </div>
          <div class="box-card" style="display:flex; align-items:center; justify-content:space-around; padding:1.6mm 2.5mm;">
            {icon_svg("dog", 30)}{icon_svg("cat", 30)}{icon_svg("bear", 30)}
            <div style="border:1.6pt dashed var(--ro); border-radius:2.5mm; padding:0.6mm 1.5mm; background:var(--ro-pale);">{icon_svg("fish", 30)}</div>
          </div>
          <div class="box-card" style="display:flex; align-items:center; justify-content:space-around; padding:1.6mm 2.5mm;">
            {icon_svg("car", 30)}{icon_svg("bus", 30)}{icon_svg("car", 30)}
            <div style="border:1.6pt dashed var(--ro); border-radius:2.5mm; padding:0.6mm 1.5mm; background:var(--ro-pale);">{icon_svg("plane", 30)}</div>
          </div>
        </div>
        """''')

# p. 28: Vocalele with illustrated icons!
set_body("Vocalele: sunetele pe care le cântăm", '''f"""
        <div class="grid-4">
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:15pt; color:var(--ro);">A</div>{icon_svg("bee", 30)}<p class="desc">Albină</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:15pt; color:var(--ro);">E</div>{icon_svg("elephant", 30)}<p class="desc">Elefant</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:15pt; color:var(--ro);">I</div>{icon_svg("heart", 30)}<p class="desc">Inimă</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:15pt; color:var(--ro);">O</div>{icon_svg("glasses", 30)}<p class="desc">Ochelari</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:15pt; color:var(--ro);">U</div>{icon_svg("bear", 30)}<p class="desc">Urs</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:15pt; color:var(--ro);">Ă</div>{icon_svg("apple", 30)}<p class="desc">Măr</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm; grid-column:span 2; display:flex; align-items:center; justify-content:center; gap:3mm;">{icon_svg("star", 30)}<div><div class="big" style="font-size:14pt; color:var(--ro);">Î / Â</div><p class="desc">Înger · Pâine</p></div></div>
        </div>
        """''')

# p. 30: Cu ce sunet incepe cuvantul with icons!
set_body("Cu ce sunet începe cuvântul?", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="big" style="font-size:18pt; color:var(--ro);">S</div><div style="display:flex; justify-content:center; gap:2mm; margin:1mm 0;">{icon_svg("sun", 30)}{icon_svg("star", 30)}</div><p class="desc">soare · stea</p></div>
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="big" style="font-size:18pt; color:var(--mate);">M</div><div style="display:flex; justify-content:center; gap:2mm; margin:1mm 0;">{icon_svg("apple", 30)}{icon_svg("car", 30)}</div><p class="desc">măr · mașină</p></div>
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="big" style="font-size:18pt; color:var(--minte);">P</div><div style="display:flex; justify-content:center; gap:2mm; margin:1mm 0;">{icon_svg("cat", 30)}{icon_svg("tree", 30)}</div><p class="desc">pisică · pom</p></div>
        </div>
        """''')

# p. 32: Rime amuzante with illustrated pairs!
set_body("Rime amuzante", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:2mm;"><div style="display:flex; justify-content:center; align-items:center; gap:1.5mm;">{icon_svg("sun", 28)}<span>↔</span>{icon_svg("flower", 28)}</div><p class="desc" style="margin-top:1.2mm;"><strong>soare ↔ floare</strong></p></div>
          <div class="box-card" style="text-align:center; padding:2mm;"><div style="display:flex; justify-content:center; align-items:center; gap:1.5mm;">{icon_svg("house", 28)}<span>↔</span>{icon_svg("apple", 28)}</div><p class="desc" style="margin-top:1.2mm;"><strong>casă ↔ masă</strong></p></div>
          <div class="box-card" style="text-align:center; padding:2mm;"><div style="display:flex; justify-content:center; align-items:center; gap:1.5mm;">{icon_svg("bear", 28)}<span>↔</span>{icon_svg("star", 28)}</div><p class="desc" style="margin-top:1.2mm;"><strong>urs ↔ concurs</strong></p></div>
        </div>
        <div class="box-card" style="text-align:center; padding:1.6mm;"><p class="desc"><strong>pisică ↔ furnică</strong> · <strong>carte ↔ departe</strong> · <strong>stea ↔ nea</strong></p></div>
        """''')

# p. 35: Incalzirea mainii with real dotted tracing paths!
set_body("Încălzirea mâinii", '''f"""
        <div class="grid-2">
          <div class="box-card" style="padding:1.8mm;"><div class="tag">1. Ploaia (linii)</div>{tracing_card_svg("rain")}</div>
          <div class="box-card" style="padding:1.8mm;"><div class="tag">2. Munții (zigzag)</div>{tracing_card_svg("mountains")}</div>
          <div class="box-card" style="padding:1.8mm;"><div class="tag">3. Valurile mării</div>{tracing_card_svg("waves")}</div>
          <div class="box-card" style="padding:1.8mm;"><div class="tag">4. Baloane (cercuri)</div>{tracing_card_svg("balloons")}</div>
        </div>
        """''')

# p. 41: Respiratia Floare si lumanare with Flower & Candle illustrations!
set_body("Respirația „Floare și lumânare”", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="tag">1. Miroși floarea</div>{icon_svg("flower", 44)}<p class="desc" style="margin-top:1mm;">Tragi aer ușor pe nas (1, 2, 3)</p></div>
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="tag">2. Mică pauză</div>{icon_svg("cloud", 44)}<p class="desc" style="margin-top:1mm;">Ții aerul 1 secundă, umerii jos</p></div>
          <div class="box-card" style="text-align:center; padding:2mm;"><div class="tag">3. Sufli în lumânare</div>{icon_svg("candle", 44)}<p class="desc" style="margin-top:1mm;">Sufli încet și lung pe gură!</p></div>
        </div>
        """''')

print("PICTUREBOOK_5_6_DONE")
