"""Shared builder for all SmartyClub Memorator grades."""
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

DEV_DIR = Path(__file__).resolve().parent
DRIVE_DIR = Path(__file__).resolve().parent / "output"
CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")


def strip_tags(s: str) -> str:
    s = re.sub(r"<svg.*?</svg>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def check_overflow(html_path: Path):
    check_html = DEV_DIR / f"_chk_{html_path.stem}.html"
    src = html_path.read_text(encoding="utf-8")
    checker = """
<script>
window.addEventListener('load', () => {
  const issues = [];
  document.querySelectorAll('.page').forEach((el, idx) => {
    const p = el.dataset.page || (idx + 1);
    if (el.scrollHeight > el.clientHeight + 2 || el.scrollWidth > el.clientWidth + 2) {
      issues.push(`p.${p}: scroll ${el.scrollWidth}x${el.scrollHeight} > client ${el.clientWidth}x${el.clientHeight}`);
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
    return m.group(1).strip() if m else "NO_REPORT"


def make_contact_sheets(pdf_path: Path, out_dir: Path, per_sheet: int = 12):
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("sheet_*.png"):
        old.unlink()
    doc = fitz.open(pdf_path)
    total = len(doc)
    cols, rows = 3, 4
    w_thumb, h_thumb, pad = 420, 296, 16
    sheet_idx = 0
    for start in range(0, total, per_sheet):
        sheet_idx += 1
        canvas = fitz.Pixmap(
            fitz.csRGB,
            fitz.IRect(0, 0, cols * w_thumb + (cols + 1) * pad, rows * h_thumb + (rows + 1) * pad),
            False,
        )
        canvas.clear_with(235)
        for offset in range(per_sheet):
            pno = start + offset
            if pno >= total:
                break
            page = doc[pno]
            mat = fitz.Matrix(w_thumb / page.rect.width, h_thumb / page.rect.height)
            pix = page.get_pixmap(matrix=mat, alpha=False)
            r, c = offset // cols, offset % cols
            pix.set_origin(pad + c * (w_thumb + pad), pad + r * (h_thumb + pad))
            canvas.copy(pix, pix.irect)
        out_png = out_dir / f"sheet_{sheet_idx:02d}_p{start+1:02d}-p{min(start+per_sheet, total):02d}.png"
        canvas.save(out_png)
    doc.close()


def copy_to_drive(pdf_out: Path, target_pdf: Path) -> str:
    """Un singur PDF pe caiet în Drive, fără -v2 (regula lui Cristian). Dacă e deschis, spune clar și nu face copie."""
    target_pdf.parent.mkdir(exist_ok=True)
    try:
        shutil.copy2(pdf_out, target_pdf)
        return f"Copied -> {target_pdf}"
    except PermissionError:
        return (f"NU S-A COPIAT: {target_pdf.name} e deschis (închide-l și rulează din nou). "
                f"PDF-ul nou e în {pdf_out}")


def run_drawing_check(html_path: Path) -> None:
    """Verificarea desenelor (repetări, pagini fără desen) rulează singură la fiecare build."""
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("verifica_desene", DEV_DIR / "scripts" / "verifica_desene.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.check(str(html_path))
    except Exception as e:  # verificarea nu oprește build-ul
        print(f"  (verificarea desenelor nu a rulat: {e})")


def build_grade(
    slug: str,
    pdf_name: str,
    grade_roman: str,
    grade_title: str,
    active_chip: str,
    subtitle: str,
    age_note: str,
    mate_pages: list,
    ro_pages: list,
    minte_pages: list,
    toc_mate: list,
    toc_ro: list,
    toc_minte: list,
):
    content_pages = mate_pages + ro_pages + minte_pages
    for idx, p in enumerate(content_pages, start=4):
        p["num"] = idx
    total_pages = len(content_pages) + 4
    assert total_pages % 2 == 0, f"{grade_title}: total_pages={total_pages} must be even for duplex!"

    m_start = 4
    m_end = m_start + len(mate_pages) - 1
    r_start = m_end + 1
    r_end = r_start + len(ro_pages) - 1
    mi_start = r_end + 1
    mi_end = mi_start + len(minte_pages) - 1

    pills = [
        ("mate", f"Matematică · {len(mate_pages)} pag."),
        ("romana", f"Limba română · {len(ro_pages)} pag."),
        ("minte", f"Minte rapidă · {len(minte_pages)} pag."),
    ]
    sections = [
        render_cover(grade_roman, grade_title, total_pages, subtitle, pills),
        render_parent_guide(grade_title, age_note=age_note),
        render_toc(
            grade_title,
            toc_mate,
            toc_ro,
            toc_minte,
            mate_range=f"p. {m_start}-{m_end}",
            ro_range=f"p. {r_start}-{r_end}",
            minte_range=f"p. {mi_start}-{mi_end}",
            total_pages=total_pages,
        ),
    ]
    for p in content_pages:
        sections.append(render_page(p))
    sections.append(render_back_cover(grade_title, total_pages, active_chip=active_chip))

    html_out = DEV_DIR / f"{slug}_full.html"
    pdf_out = DEV_DIR / pdf_name
    text_out = DEV_DIR / f"{slug}_text.txt"
    sheets_dir = DEV_DIR / f"sheets_{slug}"

    html_out.write_text(wrap_html(f"SmartyClub. - Memorator de birou · {grade_title}", "\n".join(sections)), encoding="utf-8")

    lines = []
    for p in content_pages:
        lines.append(f"=== p. {p['num']} | {p['title']} ===")
        lines.append(strip_tags(p["rule"]))
        lines.append(strip_tags(p["tip"]))
        lines.append(strip_tags(p["body_html"]))
        if p.get("trap"):
            t = p["trap"]
            lines.append(strip_tags(f"{t.get('head','')} {t.get('no','')} {t.get('yes','')} {t.get('custom_row','')} {t.get('note','')}"))
    text_out.write_text("\n".join(lines), encoding="utf-8")

    cmd = [
        str(CHROME),
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_out}",
        html_out.as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not pdf_out.exists():
        raise RuntimeError(f"Chrome failed for {slug}: {res.stderr}")

    doc = fitz.open(pdf_out)
    n_pdf = len(doc)
    doc.close()

    ov = check_overflow(html_out)
    make_contact_sheets(pdf_out, sheets_dir, per_sheet=12)

    DRIVE_DIR.mkdir(parents=True, exist_ok=True)
    target_pdf = DRIVE_DIR / pdf_name
    copied = copy_to_drive(pdf_out, target_pdf)
    print(f"[{grade_title}] {n_pdf} pages ({n_pdf//2} duplex sheets) | Overflow: {ov} | {copied}")
    run_drawing_check(html_out)
    return ov
