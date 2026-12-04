# Table Layout & Caption Mechanics

Everything about making MinerU's longtables readable: widths, caption
placement, the two longtable defaults that make a correctly-sized table still
look wrong, and the audit's reading of what it reports. Extracted from
SKILL.md step 6.5 and the table sections of tooling-and-gotchas.md; the
failure catalog for *what OCR does to tables* lives in
[ocr-failure-patterns.md](ocr-failure-patterns.md) (Table corruption section).

## The shrink ladder, in order

Every MinerU table comes out with `l` columns, and `l` never wraps — one long
benchmark name or a row of model names pushes the table off the page (MiMo-V2.6:
one table overshot the text block by 1247pt; another by 153pt). Apply these in
order until the table fits:

1. **Convert prose columns to a wrappable `L{}` column.** Define
   `\newcolumntype{L}[1]{>{\RaggedRight\arraybackslash}p{#1}}` in the preamble
   and give the label column — and any other column holding prose, such as a
   row of model names — an explicit width in `em` so it tracks the font size.
   Numeric columns stay `l` so the digits stay aligned. `C{}` (centred) suits
   model-name columns.
2. **Wrap the whole table in `{\footnotesize ... }`.** The size command must
   go *outside* the `longtable` — placed inside the alignment preamble (after
   `\endlastfoot`) it triggers `Misplaced \noalign`.
3. **Halve `\tabcolsep` for the widest tables** — the gutter alone can eat
   84–108pt (set it via `\setlength{\tabcolsep}{3pt}` or 1.8pt inside the
   wrapper group).
4. **Rotate long header names with `\rotatebox{90}{...}`.** The header names,
   not the data, set the `l`-column minimum: `ViewSpatial` at scriptsize is
   wider than any number in the column (Molmo3).
5. **For 21+ column mega-tables, `\tiny`.** (Molmo3's Tables 30/48, 22–23
   columns.)

After the ladder, a bounded 40–65pt overhang on the mega-tables is an
acceptable stopping point: the source PDF typically set those tables at ~6pt,
and unreadable-but-inside-the-margin is a worse trade than
readable-with-bounded-overhang. Record the residue in the example README
rather than chasing it to zero.

## Header alignment

- **A header written as one `\multicolumn` of flowing text** (`\multicolumn{7}{c}{Opus-5 GPT-5.6 Sol K3 ...}`, spaced by the typesetter, bearing no relation to the columns below) makes a table look misaligned even when every number is right — the data row underneath *does* align, that is the tell. Give each header its own cell, using `\shortstack{...}` where a name needs two lines, and keep the model order from the PDF.
- **A table that fills the text block also fixes its own alignment.** longtable centres a table narrower than `\textwidth`, so a 75%-width table sits inset from both margins, lining up with neither its caption nor the body prose. Measure the original PDF's column positions and rescale so columns + gutter fill `\textwidth`.

## Choosing the widths (the per-document part)

Measure the *original* PDF's column positions (pymupdf `page.get_text("dict")`,
or the x of each header span) and pass the result to `fix_table_width.py` as
JSON keyed by table ordinal:

```json
{"1": [[0, "L{13em}"], [1, "L{22em}"]],
 "3": [[0, "L{0.26\\linewidth}"]]}
```

Fractions of `\linewidth` are more robust than `em` when the caption font
differs. Measure the widest **unbreakable token** in each column — that, not
the average, sets the minimum.

**Measure the text block, do not assume it.** Read `\textwidth` off the
compiled PDF (page rect minus the geometry margins): US Letter with 2cm
margins is 498.6pt, A4 is 481.9pt, and a 17pt error is exactly the size of
the problem you are trying to fix.

## Caption mechanics

MinerU emits the caption as a body paragraph whose position follows reading
order — after the table about as often as before it, and consecutive tables'
captions bunch up and read as both belonging to the later one. Move each into
a real `\caption` directly under `\begin{longtable}` (that is where longtable
prints a top caption) with `fix_table_captions.py`. Then two longtable
defaults still bite:

- **`\LTcapwidth` defaults to 4in (~289pt) no matter how wide the table is.** In a 500pt table the caption renders as a narrow box centred inside it, its left edge matching neither the table nor the body text. Set `\setlength{\LTcapwidth}{\textwidth}` in the preamble.
- **A one-line caption is force-centred** (`\LT@makecaption` measures `\wd\@tempboxa` and wraps it in `\hfil...\hfil`), so a short caption sits mid-page while a longer one starts at the margin. Load the `caption` package with `singlelinecheck=false` for consistency; `labelfont=bf`, `labelsep=quad` match common paper style.
- **Drop `\def\LTcaptype{none}` everywhere once tables carry real captions** — with the `caption` package loaded it aborts the compile (`No float type 'none' defined`).
- **Continuation pages**: `\endfirsthead` / `\endhead` with a right-aligned （续表） marker, not a repeat of the whole caption.

The paper's existing captions are the reference for both defaults — measure
where the original's caption starts and how wide it runs before choosing.

## Reading the audit

```bash
scripts/audit_layout.py --pdf build/main_cn.pdf --margin <textblock-right-edge>
scripts/check_tables.py --parts parts          # --fix pads short rows
```

- Set the margin from your own geometry and measure the worst case once before believing the report: pymupdf line boxes include italic correction and side bearings, so lines that visually end inside the margin can measure a few points past it. ~8pt worst overhang is fine; a real defect is tens of points.
- A few "overlaps" are inline math split across lines — read the reported text before acting. Tall delimiters are another benign case: `\left\{` draws as several stacked `CMEX10` glyphs whose bounding boxes overlap by construction.
- **Caption overflows on a page with an over-wide table are not caption bugs**: longtable centres the caption box on the *table's* width, so the caption follows the table past the margin. Fix the table, not the caption.
- Two known spills: a joined URL becomes an unbreakable ~180pt atom (join the space *and* load `xurl` before `hyperref`); empty `enumerate` blocks print as stray `(a)` `(b)` (delete the whole environment; the structure check's `\begin`/`\end` counts drop accordingly — that is legitimate).
