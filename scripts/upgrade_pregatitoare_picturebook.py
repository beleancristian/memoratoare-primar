"""Upgrade build_pregatitoare_ro.py into full Picture-Book mode (74% visual / 26% parent prompt)."""
import re
from pathlib import Path

P = Path(__file__).resolve().parent.parent
txt = P.read_text(encoding="utf-8")

# 1) Ensure imports from visuals_svg and kids_art_svg
if "week_wheel_svg" not in txt:
    txt = txt.replace(
        "from visuals_svg import (",
        "from visuals_svg import (staircase_order_svg, week_wheel_svg, book_anatomy_svg, ",
    )
if "from kids_art_svg import" not in txt:
    txt = txt.replace(
        "from clock_svg import clock_svg, digital_pill",
        "from clock_svg import clock_svg, digital_pill\n"
        "from kids_art_svg import ("
        "hand_svg, dice_svg, icon_svg, croc_compare_svg, train_numbers_svg, "
        "ten_frame_svg, compare_lengths_svg, feather_stone_scale_svg, "
        "three_glasses_svg, clap_svg, tracing_card_svg, opposite_pair_svg)"
    )

# 2) Add "layout": "kids" to every page dict
txt = re.sub(r'("subject":\s*"(?:mate|romana|minte)",)', r'\1 "layout": "kids",', txt)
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


# p. 6: Numerele 0-5 with hands
set_body("Numerele de la 0 la 5", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:22pt; color:var(--mate);">0</span>{hand_svg(0, 36)}</div><p class="desc">zero (nimic)</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:22pt; color:var(--mate);">1</span>{hand_svg(1, 36)}</div><p class="desc">unu</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:22pt; color:var(--mate);">2</span>{hand_svg(2, 36)}</div><p class="desc">doi</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:22pt; color:var(--ro);">3</span>{hand_svg(3, 36)}</div><p class="desc">trei</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:22pt; color:var(--ro);">4</span>{hand_svg(4, 36)}</div><p class="desc">patru</p></div>
          <div class="box-card" style="text-align:center; padding:1.6mm;"><div style="display:flex; align-items:center; justify-content:center; gap:2mm;"><span class="big" style="font-size:22pt; color:var(--minte);">5</span>{hand_svg(5, 36)}</div><p class="desc">cinci</p></div>
        </div>
        """''')

# p. 7: Numerele 6-10 with two hands
set_body("Numerele de la 6 la 10", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div class="big" style="font-size:17pt; color:var(--mate);">6</div><div style="display:flex; justify-content:center; gap:1mm;">{hand_svg(5, 28)}{hand_svg(1, 28)}</div><p class="desc">5 + 1 · șase</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div class="big" style="font-size:17pt; color:var(--mate);">7</div><div style="display:flex; justify-content:center; gap:1mm;">{hand_svg(5, 28)}{hand_svg(2, 28)}</div><p class="desc">5 + 2 · șapte</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div class="big" style="font-size:17pt; color:var(--ro);">8</div><div style="display:flex; justify-content:center; gap:1mm;">{hand_svg(5, 28)}{hand_svg(3, 28)}</div><p class="desc">5 + 3 · opt</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm;"><div class="big" style="font-size:17pt; color:var(--ro);">9</div><div style="display:flex; justify-content:center; gap:1mm;">{hand_svg(5, 28)}{hand_svg(4, 28)}</div><p class="desc">5 + 4 · nouă</p></div>
          <div class="box-card" style="text-align:center; padding:1.4mm; grid-column:span 2; background:var(--mate-pale); border-color:var(--mate-badge);"><div class="big" style="font-size:17pt; color:var(--mate-dark);">10 = o zece</div><div style="display:flex; justify-content:center; gap:3mm;">{hand_svg(5, 30)}{hand_svg(5, 30)}</div><p class="desc">5 + 5 · două mâini pline!</p></div>
        </div>
        """''')

# p. 8: Numerele 11-20 with Base-10 visual
set_body("Numerele de la 11 la 20", '''f"""
        <div class="box-card" style="padding:1.8mm 2.2mm;">
          <div class="tag">Exemplu vizual: 14 = 1 zece + 4 unități</div>
          {base10_two_digit_svg(1, 4)}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.8mm 2.2mm;"><div class="tag">De la 11 la 15</div><p class="desc"><strong>11</strong>=10+1 · <strong>12</strong>=10+2 · <strong>13</strong>=10+3<br><strong>14</strong>=10+4 · <strong>15</strong>=10+5</p></div>
          <div class="box-card" style="padding:1.8mm 2.2mm;"><div class="tag">De la 16 la 20</div><p class="desc"><strong>16</strong>=10+6 · <strong>17</strong>=10+7 · <strong>18</strong>=10+8<br><strong>19</strong>=10+9 · <strong>20</strong>=10+10 (2 zeci)</p></div>
        </div>
        """''')

# p. 9: Numerele 21-31 with Base-10 visual
set_body("Numerele de la 21 la 31", '''f"""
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
        """''')

# p. 10: Compararea numerelor <, >, = with Hungry Crocodile!
set_body("Compararea numerelor: <, >, =", '''f"""
        <div class="box-card" style="padding:1.8mm 2.2mm;">
          <div class="tag">Crocodilul flămând deschide gura spre numărul MARE!</div>
          {croc_compare_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:17pt; color:var(--mate);">&lt;</div><p class="desc"><strong>4 &lt; 9</strong> (mai mic)</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:17pt; color:var(--ro);">&gt;</div><p class="desc"><strong>15 &gt; 11</strong> (mai mare)</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="big" style="font-size:17pt; color:var(--minte);">=</div><p class="desc"><strong>7 = 7</strong> (egal)</p></div>
        </div>
        """''')

# p. 11: Vecinii numerelor și ordonarea with Train + Staircase!
set_body("Vecinii numerelor și ordonarea", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Trenulețul vecinilor lui 8 (7 înainte, 9 după)</div>
          {train_numbers_svg([("6", ""), ("7", "cu 1 mai mic"), ("8", "AICI!"), ("9", "cu 1 mai mare"), ("10", "")], highlight=2)}
        </div>
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Scara ordonării: crescător (urci) și descrescător (cobori)</div>
          {staircase_order_svg()}
        </div>
        """''')

# p. 12: Numărarea înainte/înapoi și ordinea (ordinal) with Train + Animals!
set_body("Numărarea înainte/înapoi și ordinea", '''f"""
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
        """''')

# p. 13: Descompunerea numerelor până la 10 with Ten-Frames!
set_body("Descompunerea numerelor până la 10", '''f"""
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
        """''')

# p. 14: Ce înseamnă adunarea (+) with Apples + Ten-Frame!
set_body("Ce înseamnă adunarea (+)", '''f"""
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
        """''')

# p. 15: Adunarea până la 10 with Number Line Hops!
set_body("Adunarea până la 10 (trucuri ușoare)", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Sărituri înainte pe axă (pornești din numărul MARE!)</div>
          {number_line_hops_svg([5, 6, 7, 8], "+1", CYAN)}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="tag">Duble ușoare</div><p class="desc">2+2=4 · 3+3=6<br>4+4=8 · 5+5=10</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="tag">+ 0 (neschimbat)</div><p class="desc">6 + 0 = 6<br>0 + 9 = 9</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="tag">Schimbi ordinea</div><p class="desc">2 + 7 = 7 + 2 = <strong>9</strong></p></div>
        </div>
        """''')

# p. 16: Ce înseamnă scăderea (-) with Stars!
set_body("Ce înseamnă scăderea (-)", '''f"""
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
        """''')

# p. 17: Scăderea până la 10 with Number Line Hops!
set_body("Scăderea până la 10 (reguli ușoare)", '''f"""
        <div class="box-card" style="padding:1.8mm 2mm;">
          <div class="tag">Sărituri înapoi pe axă (8 - 3 = 5)</div>
          {number_line_hops_svg([8, 7, 6, 5], "-1", ROSE)}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="tag">Scazi 0</div><p class="desc">7 - 0 = <strong>7</strong><br>(nu iei nimic)</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="tag">Scazi tot</div><p class="desc">6 - 6 = <strong>0</strong><br>(rămâne gol)</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="tag">Scazi 1</div><p class="desc">9 - 1 = <strong>8</strong><br>(vecinul mic)</p></div>
        </div>
        """''')

# p. 22: Comparări: lung/scurt, greu/ușor, plin/gol with kids_art_svg!
set_body("Comparări: lung/scurt, greu/ușor, plin/gol", '''f"""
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
        """''')

# p. 24: Zilele săptămânii with Week Wheel!
set_body("Zilele săptămânii", '''f"""
        <div class="box-card" style="padding:2mm;">
          <div class="tag">Cele 7 zile ale săptămânii (mereu în aceeași ordine!)</div>
          {week_wheel_svg()}
        </div>
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="tag">IERI</div><p class="desc">Ziua care a trecut</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm; background:var(--mate-pale);"><div class="tag">AZI</div><p class="desc"><strong>Ziua de acum</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;"><div class="tag">MÂINE</div><p class="desc">Ziua care urmează</p></div>
        </div>
        """''')

# p. 27: Sortarea și gruparea obiectelor with Icons!
set_body("Sortarea și gruparea obiectelor", '''f"""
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
        """''')

# p. 28: Tabele simple cu simboluri with Pictogram Icons!
set_body("Tabele simple cu simboluri", '''f"""
        <div class="box-card" style="padding:2mm;">
          <div class="tag">Câte jucării am găsit? (1 desen = 1 jucărie)</div>
          <table class="mini-table" style="width:100%;">
            <tr><th>Jucărie</th><th>Desene numărate</th><th>Total</th></tr>
            <tr><td><strong>Mașinuțe</strong></td><td><div style="display:flex; gap:1mm;">{icon_svg("car", 20)}{icon_svg("car", 20)}{icon_svg("car", 20)}{icon_svg("car", 20)}</div></td><td><strong>4</strong></td></tr>
            <tr><td><strong>Flori</strong></td><td><div style="display:flex; gap:1mm;">{icon_svg("flower", 20)}{icon_svg("flower", 20)}{icon_svg("flower", 20)}</div></td><td><strong>3</strong></td></tr>
            <tr><td><strong>Stele</strong></td><td><div style="display:flex; gap:1mm;">{icon_svg("star", 20)}{icon_svg("star", 20)}{icon_svg("star", 20)}{icon_svg("star", 20)}{icon_svg("star", 20)}</div></td><td><strong>5</strong></td></tr>
          </table>
        </div>
        """''')

# p. 29: Cum este făcută o carte with Book Anatomy SVG!
set_body("Cum este făcută o carte", '''f"""
        <div class="box-card" style="padding:2mm;">
          <div class="tag">Părțile unei cărți (din afară și dinăuntru)</div>
          {book_anatomy_svg()}
        </div>
        <div class="grid-2">
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Cum citim</div><p class="desc">De la <strong>stânga la dreapta</strong> și de <strong>sus în jos</strong>.</p></div>
          <div class="box-card" style="padding:1.6mm 2mm;"><div class="tag">Cum o păstrăm</div><p class="desc">Răsfoim cu mâini curate și folosim <strong>semn de carte</strong>.</p></div>
        </div>
        """''')

# p. 35: Despărțirea în silabe with Clap SVG + Icons!
set_body("Despărțirea în silabe (bătaia din palme)", '''f"""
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
        """''')

# p. 37: Semne grafice pregătitoare with Tracing Cards!
set_body("Semne grafice pregătitoare", '''f"""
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
        """''')

# p. 43: Cuvinte cu sens opus with Opposite Pair SVGs!
set_body("Cuvinte cu sens opus (perechi)", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;">{opposite_pair_svg("mare_mic")}<p class="desc"><strong>mare ↔ mic</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{opposite_pair_svg("zi_noapte")}<p class="desc"><strong>zi ↔ noapte</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{opposite_pair_svg("vesel_trist")}<p class="desc"><strong>vesel ↔ trist</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{opposite_pair_svg("plin_gol")}<p class="desc"><strong>plin ↔ gol</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm; grid-column:span 2;">{opposite_pair_svg("cald_rece")}<p class="desc"><strong>cald ↔ rece</strong> (iarna / vara)</p></div>
        </div>
        """''')

# p. 44: Vezi cantitatea dintr-o privire (1-6) with 3D Dice!
set_body("Vezi cantitatea dintr-o privire (1-6)", '''f"""
        <div class="grid-3">
          <div class="box-card" style="text-align:center; padding:1.5mm;">{dice_svg(1, 42, CYAN)}<p class="desc"><strong>1</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{dice_svg(2, 42, CYAN)}<p class="desc"><strong>2</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{dice_svg(3, 42, ROSE)}<p class="desc"><strong>3</strong></p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{dice_svg(4, 42, ROSE)}<p class="desc"><strong>4</strong> (pătrat)</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{dice_svg(5, 42, LAV)}<p class="desc"><strong>5</strong> (4 + mijloc)</p></div>
          <div class="box-card" style="text-align:center; padding:1.5mm;">{dice_svg(6, 42, MINT)}<p class="desc"><strong>6</strong> (3 + 3)</p></div>
        </div>
        """''')

# p. 45: Prietenii lui 10 pe degete with Hand SVGs!
set_body("Prietenii lui 10 pe degete", '''f"""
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
        """''')

print("Done upgrading Pregatitoare to Picture-Book mode!")
