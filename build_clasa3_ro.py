"""Build script pentru Memorator de birou SmartyClub · Clasa a III-a (RO, 78 pagini)."""
from book_builder import build_grade
from clasa3_ro import mate, romana, minte
from clasa3_val4 import add_val4
add_val4(mate.PAGES + romana.PAGES + minte.PAGES)

TOC_MATE = [
    ("Numere 0-10.000, comparare, rotunjire, cifre romane", "4-7"),
    ("Adunare și scădere 0-10.000, probă, necunoscută", "8-10"),
    ("Tabla înmulțirii, ×10/100/1000, proprietăți", "11-12"),
    ("Înmulțirea cu 1 și 2 cifre (până la 3 cifre × 1)", "13-16"),
    ("Împărțirea 0-100, cu rest, 2 cifre : 1, D=Î×C+R", "17-20"),
    ("Ordinea operațiilor, paranteze, necunoscuta", "21-23"),
    ("Probleme: metoda figurativă și reducerea la unitate", "24-27"),
    ("Fracții: noțiune, subunitare/echiunitare, comparare", "28-30"),
    ("Geometrie: coordonate, linii, unghiuri, perimetru, 3D", "31-37"),
    ("Măsurări (m, l, kg, timp, bani) și grafice cu bare", "38-42"),
]
TOC_RO = [
    ("Comunicarea, accentul, punctuația și ghilimelele", "43-45"),
    ("Ortograme I-IV (s-a, l-a, i-a, ne-a, v-a, ce-a, n-ai)", "46-49"),
    ("Sinonime, antonime, sens propriu/figurat, omonime", "50-52"),
    ("Substantivul (comun/propriu, număr, gen)", "53-54"),
    ("Adjectivul și acordul cu substantivul", "55"),
    ("Pronumele personal și de politețe", "56"),
    ("Verbul (acțiune/stare/existență și cele 3 timpuri)", "57-58"),
    ("Propoziția, textul narativ, portretul personajului", "59-61"),
    ("Planul de idei, povestirea, text liric/informativ", "62-64"),
    ("Compunerea, scrisoarea, invitația, jurnalul, afișul", "65-67"),
]
TOC_MINTE = [
    ("Calcul rapid cu sute/mii și trucuri ×11, ×5, ×25", "68-69"),
    ("Radarul de greșeli la × și :", "70"),
    ("Harta celor 4 părți de vorbire (sinteză)", "71"),
    ("Ideea principală în 60 s și învățat fără toceală", "72-73"),
    ("Planul compunerii în 5 min și pauze de 60 s", "74-75"),
    ("Lista de verificare la test și harta progresului", "76-77"),
]

if __name__ == "__main__":
    build_grade(
        slug="clasa3_ro",
        pdf_name="Memorator-Clasa-3-RO-SmartyClub.pdf",
        grade_roman="III",
        grade_title="Clasa a III-a",
        active_chip="Clasa a III-a",
        subtitle="Esențialul de Matematică (0-10.000, înmulțire/împărțire cu rest, segmente, perimetru) și Limba română (primele 4 părți de vorbire, ortograme, compunere), plus trucuri SmartyClub.",
        age_note="La 9-10 ani, volumul de materie crește brusc (gramatică și probleme cu segmente) - exemplul rezolvat lămurește totul rapid.",
        mate_pages=mate.PAGES,
        ro_pages=romana.PAGES,
        minte_pages=minte.PAGES,
        toc_mate=TOC_MATE,
        toc_ro=TOC_RO,
        toc_minte=TOC_MINTE,
    )
