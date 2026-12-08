"""Verifică un memorator după regulile de desen (Cristian, 7 dec 2026).

Folosire:  python -X utf8 scripts/verifica_desene.py clasa1_ro_full.html [alt_caiet_full.html ...]
(fișierele *_full.html le scrie build-ul lângă PDF)

Semnalează, pe fiecare pagină de conținut:
  1. DUBLU      - două cartonașe ale căror titluri numesc aceeași noțiune (toate cuvintele importante
                  din titlul mai scurt apar și în celălalt). Exemplul care a dus la regulă: Clasa I p. 27,
                  „Interior / exterior” și „În interior, pe contur sau în exterior”.
  2. FĂRĂ DESEN - pagina nu are niciun <svg> și nicio iconiță în zona de lucru.
  3. ACELAȘI DESEN - un desen mare identic pe două pagini diferite (Clasa I p. 51-52: biletul și
                  invitația aveau același model; fiecare noțiune își are exemplul ei).
Nu dă verdictul final: paginile semnalate se deschid și se privesc.
Lecția: Cowork OS/Neo/invatat/desene-in-materiale-notiunea-nu-pagina.md
"""
import html
import json
import re
import sys
from pathlib import Path

VAZUTE = Path(__file__).with_name("pagini_verificate.json")

STOP = {"și", "sau", "cu", "în", "la", "de", "pe", "un", "o", "cele", "cel", "ce", "cum", "din", "al", "ale", "lui",
        "mai", "pentru", "fără", "le", "este", "sunt", "pas", "exemplu", "exemplul", "desen", "desene", "desenul", "așa",
        "arată", "testul", "vezi", "grupul", "trucul", "rapid", "rapidă", "regula", "două", "trei", "patru"}


def words(t: str) -> set:
    return {w for w in re.findall(r"[a-zăâîșț]{4,}", t.lower()) if w not in STOP}


def _vazute(path: str) -> dict:
    """Paginile deja privite și găsite în regulă (tabele, liste de bifat, cartonașe-pereche): nu se mai raportează."""
    if VAZUTE.exists():
        return json.loads(VAZUTE.read_text(encoding="utf-8")).get(Path(path).name, {})
    return {}


def check(path: str, toate: bool = False) -> int:
    src = open(path, encoding="utf-8").read()
    ok = {} if toate else _vazute(path)
    ok_dublu, ok_fara = set(ok.get("dublu_ok", [])), set(ok.get("fara_desen_ok", []))
    pages = re.split(r'(?=<section class="page page-content)', src)[1:]
    n = 0
    print(f"== {path}")
    for pg in pages:
        num = re.search(r'data-page="(\d+)"', pg).group(1)
        work = pg.split('class="col-right"', 1)[-1] if 'class="col-right"' in pg else pg
        tags = [html.unescape(re.sub(r"<[^>]+>", "", t)).strip() for t in re.findall(r'class="tag"[^>]*>(.*?)</div>', work, flags=re.S)]
        ws = [(t, words(t)) for t in tags if words(t)]
        for a in range(len(ws)):
            for b in range(a + 1, len(ws)):
                (ta, wa), (tb, wb) = ws[a], ws[b]
                small, big = (wa, wb) if len(wa) <= len(wb) else (wb, wa)
                if len(small) >= 2 and small <= big and int(num) not in ok_dublu:
                    print(f"  p. {num}: DUBLU „{ta}” și „{tb}”")
                    n += 1
        if "<svg" not in work and int(num) not in ok_fara:
            print(f"  p. {num}: FĂRĂ DESEN (de privit)")
            n += 1
    seen = {}
    for pg in pages:
        num = int(re.search(r'data-page="(\d+)"', pg).group(1))
        work = pg.split('class="col-right"', 1)[-1]
        for svg in re.findall(r"<svg.*?</svg>", work, flags=re.S):
            if len(svg) > 1500:
                seen.setdefault(svg, set()).add(num)
    ok_acelasi = set(ok.get("acelasi_ok", []))
    for svg, nums in seen.items():
        if len(nums) > 1 and not set(nums) <= ok_acelasi:
            print(f"  p. {', '.join(map(str, sorted(nums)))}: ACELAȘI DESEN pe pagini diferite (de privit)")
            n += 1
    print(f"  semnalări noi: {n} (pagini deja privite și lăsate așa: {len(ok_dublu | ok_fara)}, lista: {VAZUTE.name})")
    return n


if __name__ == "__main__":
    toate = "--toate" in sys.argv
    for f in [a for a in sys.argv[1:] if a != "--toate"]:
        check(f, toate)
