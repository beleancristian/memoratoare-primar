"""
SmartyClub. - Generator reutilizabil pentru seria Memoratoare de birou (A5 orizontal).
Paleta aprobata (7 dec 2026): nuante pale inspirate din SmartyKids, wordmark SmartyClub.
"""
from html import escape

CSS = r"""
  @font-face {
    font-family: 'Fraunces';
    src: url('assets/fonts/fraunces.woff2') format('woff2');
    font-weight: 400 800;
    font-style: normal;
    font-display: block;
  }
  @font-face {
    font-family: 'Inter';
    src: url('assets/fonts/inter.woff2') format('woff2');
    font-weight: 400 700;
    font-style: normal;
    font-display: block;
  }

  :root {
    --ink: #2C2847;
    --ink-soft: #544F6E;
    --muted: #7B7694;
    --line: #E5E1F0;
    --paper: #FAF9FC;
    --card: #FFFFFF;

    /* Matematica - Cyan moale */
    --mate: #2B9FD6;
    --mate-dark: #1B6F99;
    --mate-pale: #EAF7FD;
    --mate-badge: #D2EEFA;

    /* Limba romana - Zmeura/Magenta moale */
    --ro: #D94C7A;
    --ro-dark: #A62B54;
    --ro-pale: #FCEEF3;
    --ro-badge: #F7D6E3;

    /* Minte rapida - Lavanda/Violet moale + miere calda */
    --minte: #7F5AC9;
    --minte-dark: #5A399E;
    --minte-pale: #F1ECFA;
    --minte-badge: #E2D6F7;
    --warm: #E59535;
    --warm-pale: #FEF3E2;

    /* Validare / Capcana */
    --ok: #3B7A1A;
    --ok-pale: #E5F5DA;
    --err: #B83232;
    --err-pale: #FDE8E8;
  }

  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }

  @page {
    size: 210mm 148mm;
    margin: 0;
  }

  html, body {
    background: #E6E3EE;
    font-family: 'Inter', system-ui, sans-serif;
    color: var(--ink);
  }

  .page {
    width: 210mm;
    height: 148mm;
    position: relative;
    overflow: hidden;
    background: var(--paper);
    page-break-after: always;
    break-after: page;
  }
  .page:last-child {
    page-break-after: auto;
    break-after: auto;
  }

  .wm {
    font-family: 'Fraunces', Georgia, serif;
    font-weight: 600;
    letter-spacing: -0.02em;
    line-height: 1;
    display: inline-block;
  }
  .wm .s { color: var(--ink); }
  .wm .c { color: var(--ro); }

  /* Right-edge stepped physical index tabs (odd pages = right outer edge; even pages = left outer edge for duplex) */
  .edge-tab {
    position: absolute;
    right: 0;
    width: 7mm;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 2.5mm 0 0 2.5mm;
    z-index: 5;
  }
  .page.even .edge-tab {
    right: auto;
    left: 0;
    border-radius: 0 2.5mm 2.5mm 0;
  }
  .edge-tab span {
    writing-mode: vertical-rl;
    transform: rotate(180deg);
    font-family: 'Inter', sans-serif;
    font-size: 6.2pt;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #FFFFFF;
    white-space: nowrap;
  }
  .page.even .edge-tab span {
    transform: none;
  }
  .edge-tab.mate { top: 10mm; height: 41mm; background: var(--mate); }
  .edge-tab.romana { top: 53.5mm; height: 41mm; background: var(--ro); }
  .edge-tab.minte { top: 97mm; height: 41mm; background: var(--minte); }

  /* ==================== COVER ==================== */
  .page-cover {
    background: var(--minte-pale);
    color: var(--ink);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 13mm 16mm 12mm 22mm;
  }
  .cover-giant {
    position: absolute;
    right: 16mm;
    top: 30mm;
    font-family: 'Fraunces', Georgia, serif;
    font-weight: 600;
    font-size: 136pt;
    line-height: 0.85;
    letter-spacing: -0.05em;
    color: rgba(127, 90, 201, 0.14);
    pointer-events: none;
    user-select: none;
  }
  .cover-accent-bar {
    position: absolute;
    right: 0;
    top: 0;
    bottom: 0;
    width: 7mm;
    display: flex;
    flex-direction: column;
  }
  .cover-accent-bar .b1 { flex: 1; background: var(--mate); }
  .cover-accent-bar .b2 { flex: 1; background: var(--ro); }
  .cover-accent-bar .b3 { flex: 1; background: var(--minte); }
  .cover-top { display: flex; justify-content: space-between; align-items: center; padding-right: 4mm; }
  .cover-top .wm { font-size: 17pt; }
  .cover-edition {
    font-size: 7.5pt; font-weight: 600; letter-spacing: 0.14em; text-transform: uppercase;
    color: var(--minte-dark); background: #FFFFFF; border: 0.8pt solid var(--minte-badge);
    padding: 1.8mm 3.5mm; border-radius: 99px;
  }
  .cover-main { max-width: 128mm; z-index: 2; }
  .cover-kicker { font-size: 8.5pt; font-weight: 700; letter-spacing: 0.15em; text-transform: uppercase; color: var(--ro); margin-bottom: 3.5mm; }
  .cover-title { font-family: 'Fraunces', Georgia, serif; font-weight: 600; font-size: 36pt; line-height: 1.03; letter-spacing: -0.025em; color: var(--ink); margin-bottom: 4.5mm; }
  .cover-sub { font-size: 10.5pt; line-height: 1.48; color: var(--ink-soft); max-width: 112mm; }
  .cover-bottom { display: flex; justify-content: space-between; align-items: flex-end; padding-right: 4mm; z-index: 2; border-top: 0.7pt solid var(--minte-badge); padding-top: 5mm; }
  .cover-pills { display: flex; gap: 2.5mm; }
  .cover-pill { display: inline-flex; align-items: center; gap: 2mm; background: #FFFFFF; border: 0.7pt solid var(--line); padding: 1.6mm 3.2mm; border-radius: 2.2mm; font-size: 8pt; font-weight: 600; color: var(--ink); }
  .dot { width: 2.3mm; height: 2.3mm; border-radius: 50%; display: inline-block; }
  .dot.mate { background: var(--mate); }
  .dot.romana { background: var(--ro); }
  .dot.minte { background: var(--minte); }
  .cover-meta { font-size: 7.8pt; font-weight: 600; color: var(--minte-dark); text-align: right; }

  /* ==================== INTRO & TOC ==================== */
  .page-intro { padding: 11mm 20mm 10mm 14mm; display: flex; flex-direction: column; justify-content: space-between; } /* p. 2 is even: 20mm spiral on right */
  .top-bar { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 0.7pt solid var(--line); padding-bottom: 2.5mm; }
  .top-bar .wm { font-size: 11pt; }
  .top-bar .section-label { font-size: 7pt; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; color: var(--muted); }
  .intro-head { margin-top: 4mm; margin-bottom: 5mm; }
  .intro-head h1 { font-family: 'Fraunces', Georgia, serif; font-weight: 600; font-size: 20pt; line-height: 1.1; letter-spacing: -0.02em; color: var(--ink); margin-bottom: 2mm; }
  .intro-head p { font-size: 8.8pt; line-height: 1.45; color: var(--ink-soft); max-width: 158mm; }
  .steps-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 4mm; margin-bottom: 5mm; }
  .step-card { background: var(--card); border: 0.7pt solid var(--line); border-radius: 3mm; padding: 4mm 4.2mm; }
  .step-card.c1 { border-top: 2.2pt solid var(--mate); }
  .step-card.c2 { border-top: 2.2pt solid var(--ro); }
  .step-card.c3 { border-top: 2.2pt solid var(--minte); }
  .step-num { font-family: 'Fraunces', Georgia, serif; font-weight: 600; font-size: 16pt; line-height: 1; margin-bottom: 2mm; }
  .step-card.c1 .step-num { color: var(--mate); }
  .step-card.c2 .step-num { color: var(--ro); }
  .step-card.c3 .step-num { color: var(--minte); }
  .step-card h3 { font-size: 8.8pt; font-weight: 600; color: var(--ink); margin-bottom: 1.5mm; }
  .step-card p { font-size: 7.7pt; line-height: 1.42; color: var(--ink-soft); }
  .anatomy-box { background: var(--mate-pale); border: 0.7pt solid var(--mate-badge); border-radius: 3mm; padding: 3.5mm 4.5mm; display: flex; align-items: center; justify-content: space-between; gap: 5mm; }
  .anatomy-title { font-size: 7.2pt; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; color: var(--mate-dark); min-width: 30mm; }
  .anatomy-items { display: flex; gap: 4.5mm; flex: 1; }
  .anatomy-item { font-size: 7.6pt; line-height: 1.35; color: var(--ink-soft); }
  .anatomy-item strong { display: block; font-size: 7.8pt; color: var(--ink); }
  .page-foot { display: flex; justify-content: space-between; align-items: center; font-size: 7pt; color: var(--muted); margin-top: 2mm; }
  .page-num { font-family: 'Fraunces', Georgia, serif; font-weight: 600; font-size: 9pt; color: var(--ink); }

  .page-toc { padding: 9mm 13mm 8mm 20mm; display: flex; flex-direction: column; justify-content: space-between; }
  .toc-head { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 0.7pt solid var(--line); padding-bottom: 2.2mm; margin-bottom: 3.5mm; }
  .toc-head h1 { font-family: 'Fraunces', Georgia, serif; font-weight: 600; font-size: 16pt; letter-spacing: -0.02em; color: var(--ink); }
  .toc-grid { display: grid; grid-template-columns: 1.25fr 1fr 0.85fr; gap: 4mm; flex: 1; }
  .toc-col { background: var(--card); border: 0.7pt solid var(--line); border-radius: 2.8mm; padding: 3mm 3.4mm; display: flex; flex-direction: column; }
  .toc-col-head { display: flex; justify-content: space-between; align-items: center; padding-bottom: 1.8mm; margin-bottom: 2mm; border-bottom: 1.5pt solid var(--mate); }
  .toc-col.romana .toc-col-head { border-bottom-color: var(--ro); }
  .toc-col.minte .toc-col-head { border-bottom-color: var(--minte); }
  .toc-col-title { font-size: 7.5pt; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; color: var(--mate-dark); }
  .toc-col.romana .toc-col-title { color: var(--ro-dark); }
  .toc-col.minte .toc-col-title { color: var(--minte-dark); }
  .toc-col-range { font-size: 6.6pt; font-weight: 600; color: var(--muted); }
  .toc-list { list-style: none; display: flex; flex-direction: column; gap: 0.85mm; }
  .toc-list li { display: flex; justify-content: space-between; align-items: baseline; font-size: 6.4pt; line-height: 1.25; color: var(--ink); border-bottom: 0.35pt dotted #E2DEEC; padding-bottom: 0.45mm; }
  .toc-list li:last-child { border-bottom: none; }
  .toc-list .pg { font-weight: 600; color: var(--muted); margin-left: 2mm; flex-shrink: 0; }

  /* ==================== CONTENT PAGES ==================== */
  .page-content {
    display: grid;
    grid-template-columns: 74mm 1fr;
    padding-right: 7mm;
  }
  .page-content.even {
    padding-right: 0;
    padding-left: 7mm;
    grid-template-columns: 62mm 1fr;
  }
  .page-content.kids {
    grid-template-columns: 57mm 1fr;
  }
  .page-content.kids.even {
    grid-template-columns: 45mm 1fr;
  }
  .page-content.kids .col-left { padding: 7mm 4.5mm 6.5mm 19mm; }
  .page-content.kids.even .col-left { padding: 7mm 4.5mm 6.5mm 5.5mm; }
  .page-content.kids .topic-big-num { font-size: 22pt; margin-bottom: 1.4mm; }
  .page-content.kids .topic-title { font-size: 11.2pt; line-height: 1.12; margin-bottom: 2.2mm; }
  .page-content.kids .rule-box { padding: 2.2mm 2.6mm; }
  .page-content.kids .rule-text { font-size: 7.4pt; line-height: 1.38; }
  .page-content.kids .quick-key { font-size: 7pt; line-height: 1.32; margin-top: 2mm; }
  .col-left {
    background: var(--mate-pale);
    padding: 8.5mm 6mm 7.5mm 20mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    border-right: 0.7pt solid var(--mate-badge);
  }
  .page-content.even .col-left {
    padding: 8.5mm 6mm 7.5mm 7mm;
  }
  .page-content.romana .col-left { background: var(--ro-pale); border-right-color: var(--ro-badge); }
  .page-content.minte .col-left { background: var(--minte-pale); border-right-color: var(--minte-badge); }
  .col-right {
    background: var(--card);
    padding: 8mm 7.5mm 7.5mm 7.5mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }
  .page-content.even .col-right {
    padding: 8mm 20mm 7.5mm 7.5mm;
  }

  .topic-meta { display: flex; align-items: center; justify-content: space-between; margin-bottom: 1.8mm; }
  .topic-tag { font-size: 6.3pt; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; padding: 0.9mm 2.4mm; border-radius: 99px; background: var(--mate-badge); color: var(--mate-dark); }
  .page-content.romana .topic-tag { background: var(--ro-badge); color: var(--ro-dark); }
  .page-content.minte .topic-tag { background: var(--minte-badge); color: var(--minte-dark); }

  .topic-big-num { font-family: 'Fraunces', Georgia, serif; font-weight: 600; font-size: 30pt; line-height: 0.9; letter-spacing: -0.04em; color: var(--mate); margin-bottom: 2mm; }
  .page-content.romana .topic-big-num { color: var(--ro); }
  .page-content.minte .topic-big-num { color: var(--minte); }

  .topic-title { font-family: 'Fraunces', Georgia, serif; font-weight: 600; font-size: 13.5pt; line-height: 1.12; letter-spacing: -0.02em; color: var(--ink); margin-bottom: 3.5mm; }

  .rule-box { background: #FFFFFF; border-left: 2.5pt solid var(--mate); border-radius: 0 2.2mm 2.2mm 0; padding: 2.8mm 3.2mm; margin-bottom: 2.8mm; }
  .page-content.romana .rule-box { border-left-color: var(--ro); }
  .page-content.minte .rule-box { border-left-color: var(--minte); }
  .rule-label { font-size: 6.1pt; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; color: var(--mate-dark); margin-bottom: 1mm; }
  .page-content.romana .rule-label { color: var(--ro-dark); }
  .page-content.minte .rule-label { color: var(--minte-dark); }
  .rule-text { font-size: 7.9pt; line-height: 1.4; color: var(--ink); }

  .quick-key { font-size: 7.3pt; line-height: 1.38; color: var(--ink-soft); }
  .quick-key strong { color: var(--ink); }

  .left-foot { display: flex; justify-content: space-between; align-items: center; padding-top: 2mm; border-top: 0.6pt solid rgba(44, 40, 71, 0.1); font-size: 6.8pt; color: var(--muted); }
  .left-foot .wm { font-size: 9pt; }

  .work-header { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 2.8mm; }
  .work-kicker { font-size: 6.8pt; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; color: var(--muted); }
  .work-class { font-size: 6.8pt; font-weight: 600; color: var(--muted); }
  .work-body { flex: 1; display: flex; flex-direction: column; justify-content: center; gap: 3mm; }

  /* Bottom Trap / Challenge Strip */
  .trap-strip { background: var(--paper); border: 0.7pt solid var(--line); border-radius: 2.5mm; padding: 2.6mm 3.4mm; margin-top: 2.5mm; }
  .trap-strip.challenge { background: var(--warm-pale); border-color: #F4DCBA; }
  .trap-head { font-size: 6.3pt; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; color: var(--err); margin-bottom: 1.2mm; }
  .trap-strip.challenge .trap-head { color: #A86415; }
  .trap-row { display: flex; align-items: center; flex-wrap: wrap; gap: 2.5mm; font-size: 7.7pt; line-height: 1.32; }
  .badge-no { display: inline-flex; align-items: center; background: var(--err-pale); color: var(--err); font-weight: 600; padding: 0.7mm 2.2mm; border-radius: 1.4mm; }
  .badge-yes { display: inline-flex; align-items: center; background: var(--ok-pale); color: var(--ok); font-weight: 600; padding: 0.7mm 2.2mm; border-radius: 1.4mm; }
  .trap-note { font-size: 7.2pt; color: var(--ink-soft); margin-top: 1.1mm; line-height: 1.34; }

  /* Reusable Workbench Components */
  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 2.8mm; }
  .grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 2.6mm; }
  .grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 2.4mm; }

  .box-card { background: var(--paper); border: 0.7pt solid var(--line); border-radius: 2.4mm; padding: 2.8mm 3.2mm; }
  .box-card .tag { font-size: 6.3pt; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; color: var(--mate-dark); margin-bottom: 0.9mm; }
  .page-content.romana .box-card .tag { color: var(--ro-dark); }
  .page-content.minte .box-card .tag { color: var(--minte-dark); }
  .box-card .big { font-family: 'Fraunces', Georgia, serif; font-size: 13.5pt; font-weight: 600; color: var(--ink); line-height: 1.1; margin-bottom: 1mm; }
  .box-card .desc { font-size: 7.4pt; line-height: 1.34; color: var(--ink-soft); }
  .box-card .ex { font-size: 7.9pt; font-weight: 600; color: var(--ink); background: #FFFFFF; border: 0.5pt solid var(--line); border-radius: 1.4mm; padding: 1.1mm 2mm; margin-top: 1.4mm; }

  .step-list { display: flex; flex-direction: column; gap: 2.3mm; }
  .step-item { display: flex; gap: 2.6mm; align-items: flex-start; }
  .step-dot { width: 5mm; height: 5mm; border-radius: 50%; background: var(--mate); color: #FFFFFF; font-size: 7.2pt; font-weight: 700; display: flex; align-items: center; justify-content: center; flex-shrink: 0; margin-top: 0.2mm; }
  .page-content.romana .step-dot { background: var(--ro); }
  .page-content.minte .step-dot { background: var(--minte); }
  .step-item p { font-size: 7.9pt; line-height: 1.38; color: var(--ink); }

  /* Place value & vertical arithmetic */
  .calc-layout { display: grid; grid-template-columns: 44mm 1fr; gap: 4.5mm; align-items: center; }
  .col-math { background: var(--paper); border: 0.8pt solid var(--line); border-radius: 2.6mm; padding: 3mm 3.6mm; }
  .col-math table { width: 100%; border-collapse: collapse; text-align: center; font-variant-numeric: tabular-nums; }
  .col-math th { font-size: 6.8pt; font-weight: 700; color: var(--muted); letter-spacing: 0.1em; padding-bottom: 1.2mm; border-bottom: 0.6pt solid var(--line); }
  .col-math td { font-size: 15pt; font-weight: 600; padding: 0.6mm 0; color: var(--ink); }
  .col-math .borrow-row td { font-size: 8.8pt; font-weight: 700; color: var(--ro); padding: 1mm 0 0 0; }
  .col-math .op-cell { font-size: 12.5pt; color: var(--mate); width: 6.5mm; }
  .col-math .res-row td { border-top: 1.5pt solid var(--ink); padding-top: 1.2mm; color: var(--mate-dark); font-weight: 700; }
  .strike { text-decoration: line-through; color: #A8A3BD; font-weight: 500; }

  /* Data Table */
  .info-table { width: 100%; border-collapse: collapse; background: var(--paper); border: 0.7pt solid var(--line); border-radius: 2.4mm; overflow: hidden; font-size: 7.6pt; }
  .info-table th { background: var(--mate-pale); color: var(--mate-dark); font-size: 6.7pt; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; padding: 1.8mm 2.5mm; text-align: left; border-bottom: 0.7pt solid var(--mate-badge); }
  .page-content.romana .info-table th { background: var(--ro-pale); color: var(--ro-dark); border-bottom-color: var(--ro-badge); }
  .page-content.minte .info-table th { background: var(--minte-pale); color: var(--minte-dark); border-bottom-color: var(--minte-badge); }
  .info-table td { padding: 1.6mm 2.5mm; border-bottom: 0.5pt solid var(--line); color: var(--ink); vertical-align: top; }
  .info-table tr:last-child td { border-bottom: none; }

  /* Multiplication table page */
  .mult-layout { display: grid; grid-template-columns: 1fr 1fr; gap: 3.5mm; align-items: stretch; }
  .mult-col { background: var(--paper); border: 0.7pt solid var(--line); border-radius: 2.5mm; padding: 2.5mm 3.4mm; display: flex; flex-direction: column; justify-content: space-between; }
  .mult-row { display: flex; justify-content: space-between; align-items: center; padding: 1.2mm 0; border-bottom: 0.5pt dashed #DEDAE8; font-size: 9.2pt; font-variant-numeric: tabular-nums; }
  .mult-row:last-child { border-bottom: none; }
  .mult-row .eq { font-weight: 600; color: var(--ink); }
  .mult-row .ans { font-family: 'Fraunces', Georgia, serif; font-weight: 600; font-size: 10.5pt; color: var(--mate-dark); background: var(--mate-pale); padding: 0.4mm 2.2mm; border-radius: 1.3mm; min-width: 11mm; text-align: center; }

  /* Vowel/dash highlights */
  .v { color: var(--ro); font-weight: 700; }
  .dash { color: var(--mate); font-weight: 700; padding: 0 0.3mm; }

  /* Text skeleton card (bilet, felicitare, afis) */
  .paper-sheet { background: #FFFFFF; border: 0.8pt dashed #C8C1DC; border-radius: 2.2mm; padding: 2.6mm 3.2mm; font-size: 7.4pt; line-height: 1.4; color: var(--ink); }
  .paper-sheet .r { text-align: right; color: var(--muted); font-size: 6.8pt; }
  .paper-sheet .c { text-align: center; font-weight: 700; color: var(--ro-dark); margin: 0.8mm 0; }

  /* Checklist / Progress grid */
  .check-item { display: flex; align-items: center; gap: 2.4mm; background: var(--paper); border: 0.7pt solid var(--line); border-radius: 2mm; padding: 2mm 2.8mm; font-size: 7.8pt; color: var(--ink); }
  .chk-box { width: 4.2mm; height: 4.2mm; border: 1.2pt solid var(--minte); border-radius: 1mm; flex-shrink: 0; background: #FFFFFF; }

  /* Back cover (even page: spiral on right, accent bar on left outer edge) */
  .page-back {
    background: var(--minte-pale);
    padding: 14mm 22mm 12mm 18mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }
  .page-back .cover-accent-bar {
    right: auto;
    left: 0;
  }
  .owner-box {
    background: #FFFFFF;
    border: 1pt solid var(--minte-badge);
    border-radius: 3mm;
    padding: 5mm 6mm;
    max-width: 120mm;
  }
  .owner-label { font-size: 7.2pt; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; color: var(--minte-dark); margin-bottom: 3mm; }
  .owner-line { border-bottom: 1pt dashed #C5BCDD; height: 7.5mm; margin-bottom: 2.5mm; font-size: 8.5pt; color: var(--muted); display: flex; align-items: flex-end; padding-bottom: 1mm; }
  .series-row { display: flex; gap: 2.5mm; flex-wrap: wrap; margin-top: 3mm; }
  .series-chip { background: #FFFFFF; border: 0.7pt solid var(--line); border-radius: 99px; padding: 1.4mm 3.5mm; font-size: 7.6pt; font-weight: 600; color: var(--ink-soft); }
  .series-chip.active { background: var(--minte); color: #FFFFFF; border-color: var(--minte); }
"""


def render_page(p: dict) -> str:
    """Render a standard content page (Matematică / Limba română / Minte rapidă)."""
    subj = p["subject"]  # 'mate' | 'romana' | 'minte'
    tab_label = {"mate": "Matematică", "romana": "Limba română", "minte": "Minte rapidă"}[subj]
    trap_html = ""
    if p.get("trap"):
        t = p["trap"]
        cls = "trap-strip challenge" if t.get("kind") == "challenge" else "trap-strip"
        head = t.get("head", "Capcana frecventă")
        row_parts = []
        if t.get("no"):
            row_parts.append(f'<span class="badge-no">× {t["no"]}</span>')
        if t.get("yes"):
            row_parts.append(f'<span class="badge-yes">✓ {t["yes"]}</span>')
        if t.get("custom_row"):
            row_parts.append(t["custom_row"])
        note_html = f'<p class="trap-note">{t["note"]}</p>' if t.get("note") else ""
        trap_html = f"""
        <div class="{cls}">
          <div class="trap-head">{head}</div>
          <div class="trap-row">{''.join(row_parts)}</div>
          {note_html}
        </div>"""

    parity = "even" if p["num"] % 2 == 0 else "odd"
    kids_cls = " kids" if p.get("layout") == "kids" else ""
    tip_html = f'<p class="quick-key">{p["tip"]}</p>' if p.get("tip") else ""
    return f"""
<section class="page page-content {subj} {parity}{kids_cls}" data-page="{p['num']}">
  <div class="edge-tab {subj}"><span>{tab_label}</span></div>
  <div class="col-left">
    <div>
      <div class="topic-meta"><span class="topic-tag">{p['tag']}</span></div>
      <div class="topic-big-num">{p['num']}</div>
      <h2 class="topic-title">{p['title']}</h2>
      <div class="rule-box">
        <div class="rule-label">{p.get('rule_label', 'Regula de bază')}</div>
        <p class="rule-text">{p['rule']}</p>
      </div>
      {tip_html}
    </div>
    <div class="left-foot">
      <div class="wm"><span class="s">Smarty</span><span class="c">Club.</span></div>
      <span>p. {p['num']}</span>
    </div>
  </div>
  <div class="col-right">
    <div class="work-header">
      <span class="work-kicker">{p['work_kicker']}</span>
      <span class="work-class">{p.get('work_class', 'Clasa a II-a')}</span>
    </div>
    <div class="work-body">
      {p['body_html']}
    </div>
    {trap_html}
  </div>
</section>
"""


def render_cover(grade_roman: str, grade_title: str, total_pages: int, subtitle: str, pills: list) -> str:
    pills_html = "".join(
        f'<span class="cover-pill"><span class="dot {cls}"></span>{txt}</span>'
        for cls, txt in pills
    )
    return f"""
<section class="page page-cover" data-page="1">
  <div class="cover-accent-bar"><div class="b1"></div><div class="b2"></div><div class="b3"></div></div>
  <div class="cover-giant">{grade_roman}</div>
  <div class="cover-top">
    <div class="wm"><span class="s">Smarty</span><span class="c">Club.</span></div>
    <div class="cover-edition">Seria primară · Ediția RO</div>
  </div>
  <div class="cover-main">
    <div class="cover-kicker">Memorator de birou · {total_pages} de pagini</div>
    <h1 class="cover-title">{grade_title}</h1>
    <p class="cover-sub">{subtitle}</p>
  </div>
  <div class="cover-bottom">
    <div class="cover-pills">{pills_html}</div>
    <div class="cover-meta">smartyclub.ro</div>
  </div>
</section>
"""


def _grade_in_phrase(grade_title: str) -> str:
    if "5-6 ani" in grade_title:
        return "de la 5-6 ani (grupa mare)"
    if grade_title.startswith("Clasa "):
        return "din clasa " + grade_title[len("Clasa "):]
    return f"din {grade_title.lower()}"


def render_parent_guide(grade_title: str, age_note: str = "La 8 ani, o regulă lungă obosește.") -> str:
    grade_ref = _grade_in_phrase(grade_title)
    return f"""
<section class="page page-intro" data-page="2">
  <div>
    <div class="top-bar">
      <div class="wm"><span class="s">Smarty</span><span class="c">Club.</span></div>
      <div class="section-label">Ghid scurt pentru părinți</div>
    </div>
    <div class="intro-head">
      <h1>Cum îl folosești în 5 minute pe zi</h1>
      <p>Acest memorator nu este un manual de citit din scoarță în scoarță. E făcut să stea deschis pe birou lângă caietul de teme, ca un dicționar vizual pe care copilul îl răsfoiește ușor când are nevoie.</p>
    </div>
    <div class="steps-grid">
      <div class="step-card c1">
        <div class="step-num">01</div>
        <h3>Deschide la marginea colorată</h3>
        <p>Marginea exterioară are 3 culori: albastru-cer pentru Matematică, roz-zmeură pentru Română și lavandă pentru Minte rapidă. Găsiți capitolul în 3 secunde.</p>
      </div>
      <div class="step-card c2">
        <div class="step-num">02</div>
        <h3>Arată exemplul, nu definiția</h3>
        <p>{age_note} Citiți împreună regula scurtă din stânga, apoi urmăriți exemplul vizual din dreapta.</p>
      </div>
      <div class="step-card c3">
        <div class="step-num">03</div>
        <h3>Verifică capcana de jos</h3>
        <p>Fiecare pagină are jos cea mai frecventă greșeală {grade_ref}. Când copilul o vede dinainte, o evită singur la teme și la școală.</p>
      </div>
    </div>
    <div class="anatomy-box">
      <div class="anatomy-title">Cum e așezată<br>fiecare pagină</div>
      <div class="anatomy-items">
        <div class="anatomy-item"><strong>Stânga · Ancora</strong>Numărul lecției și regula scurtă, fără teorie inutilă.</div>
        <div class="anatomy-item"><strong>Dreapta · Exemplul</strong>Calculul sau schema lucrată pas cu pas, ușor de urmărit.</div>
        <div class="anatomy-item"><strong>Jos · Capcana</strong>Comparația clară „Așa NU / Așa DA”, ca să observe greșeala.</div>
      </div>
    </div>
  </div>
  <div class="page-foot">
    <span>Memorator de birou · {grade_title} · smartyclub.ro</span>
    <span class="page-num">2</span>
  </div>
</section>
"""


def render_toc(
    grade_title: str,
    mate_items: list,
    ro_items: list,
    minte_items: list,
    mate_range: str = "p. 4-44",
    ro_range: str = "p. 45-65",
    minte_range: str = "p. 66-75",
    total_pages: int = 76,
) -> str:
    def ul(items):
        return "".join(f'<li><span>{t}</span><span class="pg">{pg}</span></li>' for t, pg in items)
    return f"""
<section class="page page-toc" data-page="3">
  <div class="toc-head">
    <h1>Cuprins · {grade_title}</h1>
    <div class="wm" style="font-size: 10.5pt;"><span class="s">Smarty</span><span class="c">Club.</span></div>
  </div>
  <div class="toc-grid">
    <div class="toc-col mate">
      <div class="toc-col-head"><span class="toc-col-title">Matematică</span><span class="toc-col-range">{mate_range}</span></div>
      <ul class="toc-list">{ul(mate_items)}</ul>
    </div>
    <div class="toc-col romana">
      <div class="toc-col-head"><span class="toc-col-title">Limba română</span><span class="toc-col-range">{ro_range}</span></div>
      <ul class="toc-list">{ul(ro_items)}</ul>
    </div>
    <div class="toc-col minte">
      <div class="toc-col-head"><span class="toc-col-title">Minte rapidă</span><span class="toc-col-range">{minte_range}</span></div>
      <ul class="toc-list">{ul(minte_items)}</ul>
    </div>
  </div>
  <div class="page-foot">
    <span>{total_pages} de pagini ({total_pages // 2} de foi față-verso) · Format de birou cu spirală · smartyclub.ro</span>
    <span class="page-num">3</span>
  </div>
</section>
"""


def render_back_cover(grade_title: str, total_pages: int, active_chip: str = None) -> str:
    active = active_chip or grade_title
    grades = ["5-6 ani", "Pregătitoare", "Clasa I", "Clasa a II-a", "Clasa a III-a", "Clasa a IV-a"]
    chips = "".join(
        f'<span class="series-chip{" active" if g == active else ""}">{g}</span>'
        for g in grades
    )
    return f"""
<section class="page page-back" data-page="{total_pages}">
  <div class="cover-accent-bar"><div class="b1"></div><div class="b2"></div><div class="b3"></div></div>
  <div class="cover-top">
    <div class="wm"><span class="s">Smarty</span><span class="c">Club.</span></div>
    <div class="cover-edition">Seria primară · RO</div>
  </div>

  <div class="owner-box">
    <div class="owner-label">Acest memorator de birou aparține:</div>
    <div class="owner-line">Nume și prenume:</div>
    <div class="owner-line">Clasa / Școala:</div>
  </div>

  <div>
    <div style="font-size: 7.5pt; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; color: var(--minte-dark); margin-bottom: 1.5mm;">Toată seria primară SmartyClub.</div>
    <div class="series-row">{chips}</div>
    <div class="page-foot" style="margin-top: 5mm; border-top: 0.7pt solid var(--minte-badge); padding-top: 3mm;">
      <span>Realizat de SmartyClub · Târgu Mureș și Sighișoara</span>
      <span style="font-weight: 600; color: var(--minte-dark);">smartyclub.ro</span>
    </div>
  </div>
</section>
"""


def wrap_html(title: str, sections_html: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="ro">
<head>
<meta charset="UTF-8">
<title>{escape(title)}</title>
<style>{CSS}</style>
</head>
<body>
{sections_html}
</body>
</html>
"""
