import shutil
import subprocess
from pathlib import Path
import fitz

DEV_DIR = Path(__file__).resolve().parent.parent
HTML_PATH = DEV_DIR / "proba_clasa2.html"
PDF_OUT = DEV_DIR / "Proba-8-pagini-Clasa-2-RO-SmartyClub.pdf"
PREVIEW_DIR = DEV_DIR / "preview"
DRIVE_OUT = Path(__file__).resolve().parent.parent / "output" / "Proba-8-pagini-Clasa-2-RO-SmartyClub.pdf"
CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")


def main():
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    cmd = [
        str(CHROME),
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        f"--print-to-pdf={PDF_OUT}",
        HTML_PATH.as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not PDF_OUT.exists():
        raise RuntimeError(f"Chrome failed: {res.stderr}")

    doc = fitz.open(PDF_OUT)
    print(f"Generated PDF: {PDF_OUT} ({len(doc)} pages)")
    for i, page in enumerate(doc, start=1):
        pix = page.get_pixmap(dpi=150)
        out_png = PREVIEW_DIR / f"page_{i:02d}.png"
        pix.save(out_png)
        rect = page.rect
        print(f"  Page {i}: {rect.width/72*25.4:.1f}x{rect.height/72*25.4:.1f} mm -> {out_png.name}")
    doc.close()

    DRIVE_OUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(PDF_OUT, DRIVE_OUT)
    print(f"Copied to Drive: {DRIVE_OUT}")


if __name__ == "__main__":
    main()
