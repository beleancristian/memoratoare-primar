"""Build script pentru Memorator de birou SmartyClub · Clasa a II-a (RO, 72 pagini)."""
import re
import shutil
import subprocess
from pathlib import Path
import fitz

from template_book import (
    render_back_cover,
    render_cover,
    render_page,
    render_parent_guide,
    render_toc,
    wrap_html,
)
from clasa2_ro import mate_1, mate_2, mate_3, romana, minte_rapida
from clasa2_val4 import add_val4, add_pass2
add_val4(mate_1.PAGES + mate_2.PAGES + mate_3.PAGES + romana.PAGES + minte_rapida.PAGES)
add_pass2(mate_1.PAGES + mate_2.PAGES + mate_3.PAGES + romana.PAGES + minte_rapida.PAGES)

DEV_DIR = Path(r"./local")
HTML_OUT = DEV_DIR / "clasa2_ro_full.html"
PDF_OUT = DEV_DIR / "Memorator-Clasa-2-RO-SmartyClub.pdf"
TEXT_OUT = DEV_DIR / "clasa2_ro_text.txt"
SHEETS_DIR = DEV_DIR / "sheets_clasa2_ro"
DRIVE_OUT = Path(
    r"./local OS\Cursuri & Protocoale\Memoratoare SmartyClub\Memorator-Clasa-2-RO-SmartyClub.pdf"
)
CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")

TOC_MATE = [
    ("Numerele 0-100 și 0-1000 (S, Z, U)", "4-6"),
    ("Comparare, ordonare, pare/impare, rotunjire", "7-8"),
    ("Numărarea cu pas dat (2, 5, 10, 100)", "9"),
    ("Adunarea și scăderea (fără și cu împrumut)", "10-13"),
    ("Proba, necunoscuta și cuvinte-cheie", "14-15"),
    ("Înmulțirea: noțiune și tabla lui ×2…×10", "16-25"),
    ("Împărțirea: noțiune, pași (2-10), cazuri speciale", "26-30"),
    ("Proba și ordinea operațiilor", "31-32"),
    ("„De 3 ori mai mult” vs „Cu 3 mai mult”", "33"),
    ("Probleme cu două operații", "34"),
    ("Fracții: jumătate și sfert", "35"),
    ("Figuri plane (2D) și axa de simetrie", "36-37"),
    ("Corpuri geometrice (3D)", "38"),
    ("Lungime, capacitate, masă", "39-40"),
    ("Timpul: ceasul, calendarul, banii", "41-43"),
    ("Tabele simple și grafice cu bare", "44"),
]

TOC_RO = [
    ("Alfabetul și ordinea alfabetică", "45"),
    ("Vocale și consoane", "46"),
    ("Grupuri de litere (ce, ci, ge, gi, che, chi...)", "47"),
    ("Grupuri de sunete uzuale (oa, ea, ia, ie...)", "48"),
    ("Despărțirea cuvintelor în silabe", "49"),
    ("Scrierea cu î și â", "50"),
    ("Scrierea cu m înainte de p/b și cu x (cs/gz)", "51-52"),
    ("Semnele de punctuație (. ? ! , : -)", "53-54"),
    ("Ortograme I: s-a / sa, s-au / sau", "55"),
    ("Ortograme II: într-un, dintr-un, l-a / la", "56"),
    ("Ortograme III: ne-a, ne-am, i-a / ia", "57"),
    ("Sinonime, antonime, familia de cuvinte", "58-59"),
    ("Propoziția simplă și dezvoltată", "60"),
    ("Textul narativ, liric și informativ", "61-63"),
    ("Biletul, felicitarea, afișul, așezarea în pagină", "64-65"),
]

TOC_MINTE = [
    ("Adunare rapidă: „Fă întâi 10!”", "66"),
    ("Scădere: „Rotunjește și corectează”", "67"),
    ("Trucuri rapide la tabla înmulțirii", "68"),
    ("Verifică un calcul în 5 secunde", "69"),
    ("Cum înveți o poezie mai repede", "70"),
    ("Citește fără să pierzi rândul", "71"),
    ("Testul ortogramelor în 3 secunde", "72"),
    ("3 exerciții de concentrare (60 s)", "73"),
    ("Lista de verificat înainte să închizi caietul", "74"),
    ("Harta progresului meu", "75"),
]


def strip_tags(s: str) -> str:
    s = re.sub(r"<svg.*?</svg>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def make_contact_sheets(pdf_path: Path, out_dir: Path, per_sheet: int = 12):
    out_dir.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(pdf_path)
    total = len(doc)
    cols = 3
    rows = 4
    w_thumb, h_thumb = 420, 296
    pad = 16
    sheet_idx = 0
    for start in range(0, total, per_sheet):
        sheet_idx += 1
        canvas = fitz.Pixmap(fitz.csRGB, fitz.IRect(0, 0, cols * w_thumb + (cols + 1) * pad, rows * h_thumb + (rows + 1) * pad), False)
        canvas.clear_with(235)
        for offset in range(per_sheet):
            pno = start + offset
            if pno >= total:
                break
            page = doc[pno]
            mat = fitz.Matrix(w_thumb / page.rect.width, h_thumb / page.rect.height)
            pix = page.get_pixmap(matrix=mat, alpha=False)
            r = offset // cols
            c = offset % cols
            x0 = pad + c * (w_thumb + pad)
            y0 = pad + r * (h_thumb + pad)
            pix.set_origin(x0, y0)
            canvas.copy(pix, pix.irect)
        out_png = out_dir / f"sheet_{sheet_idx:02d}_p{start+1:02d}-p{min(start+per_sheet, total):02d}.png"
        canvas.save(out_png)
        print(f"  Contact sheet: {out_png.name}")
    doc.close()


def check_overflow(html_path: Path):
    """Run headless Chrome with a small injected check script to detect any overflowing pages."""
    check_html = DEV_DIR / "_overflow_check.html"
    src = html_path.read_text(encoding="utf-8")
    checker = """
<script>
window.addEventListener('load', () => {
  const issues = [];
  document.querySelectorAll('.page').forEach((el, idx) => {
    const p = el.dataset.page || (idx + 1);
    const sh = el.scrollHeight, ch = el.clientHeight;
    const sw = el.scrollWidth, cw = el.clientWidth;
    if (sh > ch + 2 || sw > cw + 2) {
      issues.push(`p.${p}: scroll ${sw}x${sh} > client ${cw}x${ch}`);
    }
    el.querySelectorAll('.col-left, .col-right').forEach(col => {
      if (col.scrollHeight > col.clientHeight + 2) {
        issues.push(`p.${p} (${col.className}): scrollH ${col.scrollHeight} > clientH ${col.clientHeight}`);
      }
    });
  });
  const pre = document.createElement('pre');
  pre.id = 'OVERFLOW_REPORT';
  pre.textContent = issues.length ? issues.join('\\n') : 'ALL_OK';
  document.body.appendChild(pre);
});
</script>
</body>"""
    check_html.write_text(src.replace("</body>", checker), encoding="utf-8")
    res = subprocess.run(
        [str(CHROME), "--headless=new", "--disable-gpu", "--no-sandbox", "--dump-dom", check_html.as_uri()],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    check_html.unlink(missing_ok=True)
    m = re.search(r'<pre id="OVERFLOW_REPORT">(.*?)</pre>', res.stdout, flags=re.S)
    report = m.group(1).strip() if m else "NO_REPORT"
    print("Overflow audit:", report)
    return report


def main():
    content_pages = mate_1.PAGES + mate_2.PAGES + mate_3.PAGES + romana.PAGES + minte_rapida.PAGES
    # Auto-assign sequential page numbers 4..(3+N) so inserting pages never breaks numbering
    for idx, p in enumerate(content_pages, start=4):
        p["num"] = idx
    total_pages = len(content_pages) + 4  # cover(1), intro(2), toc(3), back(last)
    assert total_pages % 2 == 0, f"Total pages ({total_pages}) must be even for duplex printing!"

    sections = [
        render_cover(
            "II",
            "Clasa a II-a",
            total_pages,
            "Regulile esențiale de Matematică și Limba română pe care copilul le folosește zilnic la teme, plus trucuri rapide de calcul și concentrare.",
            [("mate", "Matematică · 41 pag."), ("romana", "Limba română · 21 pag."), ("minte", "Minte rapidă · 10 pag.")],
        ),
        render_parent_guide("Clasa a II-a"),
        render_toc("Clasa a II-a", TOC_MATE, TOC_RO, TOC_MINTE),
    ]
    for p in content_pages:
        sections.append(render_page(p))
    sections.append(render_back_cover("Clasa a II-a", total_pages))

    full_html = wrap_html("SmartyClub. - Memorator de birou · Clasa a II-a (RO)", "\n".join(sections))
    HTML_OUT.write_text(full_html, encoding="utf-8")

    # Export clean text dump for Romanian proofreading
    lines = []
    for p in content_pages:
        lines.append(f"=== p. {p['num']} | {p['title']} ===")
        lines.append(strip_tags(p["rule"]))
        lines.append(strip_tags(p["tip"]))
        lines.append(strip_tags(p["body_html"]))
        if p.get("trap"):
            t = p["trap"]
            lines.append(strip_tags(f"{t.get('head','')} {t.get('no','')} {t.get('yes','')} {t.get('custom_row','')} {t.get('note','')}"))
    TEXT_OUT.write_text("\n".join(lines), encoding="utf-8")

    # Render PDF
    cmd = [
        str(CHROME),
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        f"--print-to-pdf={PDF_OUT}",
        HTML_OUT.as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not PDF_OUT.exists():
        raise RuntimeError(f"Chrome failed: {res.stderr}")

    doc = fitz.open(PDF_OUT)
    print(f"Generated PDF: {PDF_OUT} ({len(doc)} pages)")
    doc.close()

    check_overflow(HTML_OUT)
    make_contact_sheets(PDF_OUT, SHEETS_DIR, per_sheet=12)

    DRIVE_OUT.parent.mkdir(parents=True, exist_ok=True)
    from book_builder import copy_to_drive, run_drawing_check
    print(copy_to_drive(PDF_OUT, DRIVE_OUT))
    run_drawing_check(HTML_OUT)


if __name__ == "__main__":
    main()
