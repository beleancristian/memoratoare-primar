"""Build script pentru Memorator de birou SmartyClub · Clasa a IV-a (RO, 82 pagini)."""
from book_builder import build_grade
from clasa4_ro import mate, romana, minte
from clasa4_val4 import add_val4
add_val4(mate.PAGES + romana.PAGES + minte.PAGES)
from clasa4_val4 import add_extra
add_extra(mate.PAGES + romana.PAGES + minte.PAGES)

TOC_MATE = [
    ("Numere 0-1.000.000, rotunjire, cifre romane (I-M)", "4-6"),
    ("Adunare/scădere 0-1.000.000, factor comun", "7-8"),
    ("Înmulțirea cu 1 și 2 cifre, cazuri cu zero", "9-11"),
    ("Împărțirea la 1 și 2 cifre, D = Î×C+R, necunoscuta", "12-15"),
    ("Ordinea operațiilor cu ( ) și [ ], ecuații", "16-17"),
    ("Metode: figurativă, mers invers, comparație, unitate", "18-22"),
    ("Fracții: tipuri, echivalente, a/b din N, operații", "23-27"),
    ("Geometrie: unghiuri/cerc/simetrie, drepte, patrulatere", "28-30"),
    ("Perimetrul, Aria (cm²/m²), Perimetru vs. arie, 3D", "31-34"),
    ("Transformări (m, l, kg, timp, bani), grafice, medie", "35-41"),
    ("Logică, strategie EN IV, toate formulele pe 1 pag.", "42-44"),
]
TOC_RO = [
    ("Comunicarea, opinia, fonetica, punctuația", "45-47"),
    ("Ortograme I-IV (s-a, l-a, v-a, m-ai, de-a, s-ar...)", "48-51"),
    ("Vocabular (sinonime, antonime, omonime, familie)", "52"),
    ("Substantiv, Adjectiv (ii), Pronume, Numeral", "53-56"),
    ("Verbul (analiză, timpuri, a fi / a lua / a crea)", "57-58"),
    ("Predicat, Subiect, acord S-P, părți secundare", "59-62"),
    ("Rezumat, liric, informativ, dramatic & câmp lexical", "63-66"),
    ("Întrebări EN IV, compunere narativă/descriptivă", "67-69"),
    ("Scrisoare, e-mail, invitație, jurnal, afiș, fluturaș", "70-71"),
]
TOC_MINTE = [
    ("Estimare la împărțiri și scurtături ×25, ×50, ×99", "72-73"),
    ("Harta părților de vorbire și harta propoziției", "74-75"),
    ("Harta mentală (Istorie/Geo) și rezumatul în 4 pași", "76-77"),
    ("Strategia EN IV (60 min) și tehnici de concentrare", "78-79"),
    ("Lista de verificare și harta spre gimnaziu", "80-81"),
]

if __name__ == "__main__":
    build_grade(
        slug="clasa4_ro",
        pdf_name="Memorator-Clasa-4-RO-SmartyClub.pdf",
        grade_roman="IV",
        grade_title="Clasa a IV-a",
        active_chip="Clasa a IV-a",
        subtitle="Ghidul complet pentru finalul ciclului primar și Evaluarea Națională (EN IV): Matematică, Limba română și tehnici SmartyClub de calcul și învățare.",
        age_note="La 10-11 ani, materia pregătește trecerea la gimnaziu - sintezele vizuale economisesc ore întregi de recapitulare.",
        mate_pages=mate.PAGES,
        ro_pages=romana.PAGES,
        minte_pages=minte.PAGES,
        toc_mate=TOC_MATE,
        toc_ro=TOC_RO,
        toc_minte=TOC_MINTE,
    )
