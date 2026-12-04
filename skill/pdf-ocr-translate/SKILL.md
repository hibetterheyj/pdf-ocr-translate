---
name: pdf-ocr-translate
description: Translate OCR-produced LaTeX/Markdown papers into high-quality Chinese PDFs with source-PDF cross-checking, multi-agent chunked translation, heading normalization, high-resolution figure extraction, and reliable XeLaTeX/pandoc packaging. Recovers math symbols OCR dropped, refits over-wide tables, puts table captions back where they belong, reattaches flattened footnotes, and audits the compiled layout. Use when the input comes from MinerU, Nougat, Mathpix, OCR-to-LaTeX pipelines, or other noisy PDF-to-LaTeX conversions and the user wants a polished translated PDF rather than raw OCR output — especially when the OCR output is littered with U+FFFD placeholders, tables run off the page or their captions sit below/narrower than the table, footnotes have collapsed into stray digits and orphan paragraphs, or figures came out as low-resolution fragments. Also use when two OCR passes exist for the same PDF and someone has to decide which to trust, or when whole tables have been dumped as loose lines of text instead of longtables.
---

# PDF OCR Translate

Orchestration layer on top of the local `pdf` skill for translating OCR-generated
LaTeX/Markdown papers (MinerU, Nougat, Mathpix) into polished Chinese PDFs.

Seven worked examples live in `example/` (Kimi K3, DeepSeek V4, DeepSeek-V4.1-Flash,
Spatiotemporal, MAI-Thinking-1, MiMo-V2.6, Molmo3); each keeps the full pipeline
from raw OCR to compiled PDF. The failure catalog with per-run citations is
[references/ocr-failure-patterns.md](references/ocr-failure-patterns.md) — read it
when you meet damage you do not recognise.

## Environment Check

XeLaTeX + `ctex adjustbox multirow footmisc` (+ `kpsewhich` loop from
[references/compile-and-fonts.md](references/compile-and-fonts.md)) and Python
with pymupdf (`env/data_env/bin/python`). Zero-error compiles are the goal.

## Workflow

### 1. Inspect and Initialize

```bash
scripts/init_translation_workspace.sh <ocr_project_dir> <working_dir>   # or mkdir manually
```

Create `parts/`, `images_hi/`, and a working copy. Extract the PDF text layer
now — it is the tiebreaker for everything downstream: one `pdf_pages/page_NNN.txt`
per PDF page. State the printed-page mapping explicitly when briefing agents
(`page_NNN.txt` is usually printed page N, but verify per document — Molmo3's
title page *is* page 1, some papers put an unnumbered title first).

### 1.5. Two OCR Passes → Cross-Validate

Two passes fail differently and neither is uniformly better (DeepSeek-V4.1-Flash:
98.9% similarity, interchangeable; MiMo-V2.6: 87.8%, pipeline pass broke equation (1)
with a double subscript and dropped 11 of 12 `-` placeholders, VLM pass garbled prose).
Diff **per-table** — that is where they diverge and where damage is quietest —
and splice the better version of each into the base, keeping the splice in a script.
Full checklist: [references/ocr-failure-patterns.md](references/ocr-failure-patterns.md),
"When you have two OCR passes".

### 2. Clean, Recover, Repair (before splitting — the chunks inherit every fix)

Order matters: character-level noise first, then lost math, then structure,
because later passes need clean text to anchor on.

| Pass | Script | Catches |
|---|---|---|
| Artifact cleanup | `fix_ocr_artifacts.py` | escaped `\$`, Unicode math in text mode, control chars, math transcription junk (`\textgreater0`, `x\^{}`) — run again on the merged file |
| Math glyph recovery | `recover_math_glyphs.py` | variables MinerU wrote as U+FFFD; recover via span-level font data, **read each proposal in its sentence** — a wrong symbol compiles cleanly |
| Ligature restore | `fix_ligatures.py` | ff/fi `f` losses (`efective`, `ofline`, author names). Detect with the two-sided PDF test (broken absent from pdf_pages AND repaired present); pass per-document pairs with `--pairs`/`--pairs-file` |
| Raw-table rebuild | `rebuild_raw_tables.py` | whole tables dumped as loose lines (no `longtable`, no `&`). Rows from word y-bands, columns from numeric-cell x-centers; spec is per-document JSON. Verify row-by-row, then `check_tables.py` **before** dispatching agents |
| Structural fixes | `strip_ocr_contents.py`, `fix_table_captions.py`, `strip_leaked_figure_labels.py --labels ...` | hand-built Contents with stale page numbers; prose captions → `\caption` above the table; figure-interior lines leaked into prose (labels are per-document) |

Two rules for every pass you write:

- **Idempotency.** Passes run twice (pre-split and post-merge). Anchor on the
  structure you are editing, never on text a pass rewrites — a marker-string
  search worked once, then duplicated seven tables into nine on the second run.
- **Whole-table raw dumps are legal LaTeX.** Loose text compiles fine, so
  nothing errors: detect numerically (a window with ≥30 of 80 pure-numeric
  lines and no `&`), and expect captions glued (`Table41 Cameraintrinsics.`)
  or promoted to bogus `\subsection{}` blocks.

### 3. Split into Chunks

```bash
scripts/split_translation_chunks.py main.tex --output-dir parts --pdf-pages-dir ../pdf_pages
```

Splits at heading boundaries into 150–700-line chunks, removes page-marker
residue, writes `CHUNK_MAP.json` (chunk → PDF page range). Budget by ` `
density, not line count. Run `check_tables.py --parts parts` once more before
dispatch — a declared-vs-actual column mismatch is one regex now, a
re-translation later.

### 4. Translate in Parallel

Settle terminology **before** dispatch (it is the one thing the per-chunk
architecture cannot self-correct): vendor's Chinese docs beat the glossary beat
literal translation — DeepSeek's own docs call `reasoning effort` 思考强度;
one report caught this, its sibling shipped four renderings. Give every agent
[references/glossary.md](references/glossary.md) and the shared policy file.

Agent brief essentials (full guide: [references/orchestration.md](references/orchestration.md)):

- its chunk file + policy + **its own printed page range** (mapping stated explicitly)
- preserve LaTeX/math/`\label{}`/table `&` counts exactly; keep model/benchmark/dataset names, numbers, URLs in English
- keep OCR numeric prefixes in headings; collapse multi-line headings to one line
- **checking is not the agent's job** — hand it a pre-verified correction list and cap investigation; agents that re-read the PDF stall (5 of 13 exhausted their context on one run; the same chunks finished in 5 turns once re-briefed)
- receipts as `line | OCR → corrected | page`, or 无差异; spot-check with `verify_corrections.py`

### 5. Merge, Patches, Headings

```bash
scripts/merge_translation_chunks.py parts/ --output main_cn.tex --dedupe-headings
```

Injects `\tableofcontents` after the title block, dedupes shared headings.
Then apply the placement-sensitive patches —
[assets/preamble_patches_cn.tex](assets/preamble_patches_cn.tex) has them with
the reasoning; the three that silently fail if misplaced:

- `\figurename{图}`/`\tablename{表}`/`\contentsname{目录}` renewcommands in the **body** (polyglossia resets all three at language activation)
- the platform's real font **first** in the `\IfFontExistsTF` chain (Songti SC on macOS; a SimSun fallback that cannot load kills the run with `input SimSun`)
- `xurl` before `hyperref`; `\setlength{\LTcapwidth}{\textwidth}` in the preamble

Then normalize headings:

```bash
scripts/normalize_heading_levels.py main_cn.tex --write
```

Five rules (numbered → `\section`, N.M → `\subsection`, appendix letters,
Abstract/References → `\section*`, title → centred block). Two known misses:
the title rule only fires in the first 30 lines — convert it manually when the
preamble is long; and the patterns need trailing-dot support
(`2.1. Heading`) — the script accepts both.

### 6. Cross-Validate, then Escape

Verify numbers/model names/benchmark scores against `pdf_pages/` (focus on
whatever the agents flagged). Then, before compiling:

- **scan every `\caption{` line for an unescaped `%`** — a translator's `（ASR，%）` comments out the rest of the line, and the resulting broken longtable cascades into thousands of errors
- delete all `\def\LTcaptype{none}` wrappers (they collide with the caption package once tables carry real captions)
- wrap raw Unicode math in prose (`∆⊙⊗πθ`) in `$...$` with a math-mode-aware pass
- the `\n` literal trap: never globally replace `\n` — restrict to the body, or restore with `\textbackslash{}n`+letter → `\n`+letter

### 6.5. Make the Tables Fit, then Audit

Every MinerU table has `l` columns and `l` never wraps. The shrink ladder
(`fix_table_width.py --plan`, then manual `\rotatebox{90}` headers, `\tiny`
for 21+ columns), caption mechanics (`\LTcapwidth`, `singlelinecheck=false`),
and the audit's reading of its own output:
[references/table-layout.md](references/table-layout.md). One audit rule worth
repeating here: caption overflows on a page with an over-wide table mean
**fix the table**, not the caption.

### 7. Compile

```bash
xelatex -interaction=nonstopmode main_cn.tex   # ×3: content, cross-refs, TOC
```

Clear stale `.aux`/`.toc` before diagnosing any cascade; fix the *first* error
in the log, not the loudest. The full symptom → cause table (SimSun file
lookup, `No float type 'none'`, `\@writefile`, `semantic nest size`, …) lives
in [references/ocr-failure-patterns.md](references/ocr-failure-patterns.md),
"Compile-stage traps"; environment and font-chain details in
[references/compile-and-fonts.md](references/compile-and-fonts.md).

### 8. Verify

Spot-check the PDF, then the mechanical checks (they catch what spot-checks miss):

```bash
scripts/audit_layout.py --pdf build/main_cn.pdf --margin <textblock-right-edge>
scripts/check_tables.py --parts parts
scripts/check_structure.py --parts parts --compare baseline.json
scripts/check_terminology.py --paths main_cn.tex parts/ --ignore-glob 'build*' --ignore-glob '*POLICY*'
```

Clean finish = 0 errors, 0 `Missing character`, all figures/tables present,
audit findings only inline-math fragments, terminology check with no
unacknowledged hits. Take the structure baseline (`check_structure.py
--baseline`) *before* translation so the comparison proves the pass was
lossless.

## Scripts

| Script | Stage | What it does |
|---|---|---|
| `init_translation_workspace.sh` | 1 | working copy + `parts/` + `images_hi/` |
| `fix_ocr_artifacts.py` | 2 | escaped `\$`, Unicode math, control chars, math transcription junk (math spans only) |
| `recover_math_glyphs.py` | 2 | U+FFFD math via span-level fonts; worklist read against the sentence |
| `fix_ligatures.py` | 2 | ff/fi losses; two-sided PDF test; per-document `--pairs`/`--pairs-file` |
| `rebuild_raw_tables.py` | 2 | whole-table raw dumps → longtables from word coordinates; JSON spec; `% REBUILT:` idempotency |
| `strip_ocr_contents.py` | 2 | hand-built Contents with stale page numbers |
| `strip_leaked_figure_labels.py` | 2 | figure-interior lines leaked into prose; `--labels` per document |
| `fix_table_captions.py` | 2/5 | prose captions → `\caption` above table; drops LTcaptype; continuation marker |
| `split_translation_chunks.py` | 3 | heading-boundary chunks + `CHUNK_MAP.json`; strips page markers |
| `merge_translation_chunks.py` | 5 | merge parts; TOC after title block; dedupe headings |
| `normalize_heading_levels.py` | 5 | numbered/appendix headings → proper levels |
| `render_figures.py` | any | 400 DPI figures from caption ink-bbox; `images_hi/manifest.json` |
| `fix_table_width.py` | 6.5 | longtable sizing from a JSON width plan; structure-anchored (idempotent) |
| `audit_layout.py` | 8 | margin overflows, overlaps, stray list markers |
| `check_tables.py` | 3/8 | declared vs actual column counts per row; `--fix` pads short rows |
| `check_structure.py` | 8 | `\label`/`\caption`/`\includegraphics` counts, before/after |
| `check_terminology.py` | 8 | glossary drift on the merged file (parses glossary.md directly) |
| `verify_corrections.py` | 4 | agent-claimed corrections really in the PDF (whitespace-tolerant) |
| `check_latex_translation.py` | 8 | untranslated prose, bad escapes, OCR placeholders |
| `extract_hd_figures.py` | any | pdfimages/pdftocairo extraction fallback |
| `compile_pdf.sh` | 7 | native compile + optional pandoc wrapper |

## Reference Files

| File | Read when |
|---|---|
| [references/ocr-failure-patterns.md](references/ocr-failure-patterns.md) | you meet damage you do not recognise — the catalog of every failure mode across the seven runs, with per-run citations; also the two-OCR-pass diff checklist and the compile symptom→cause table |
| [references/glossary.md](references/glossary.md) | before dispatching agents, and in the review pass — the terminology rules (what stays English, what translates, banned variants) |
| [references/orchestration.md](references/orchestration.md) | briefing and sequencing subagents; why verifying agents stall and how to stop it |
| [references/translation-policy.md](references/translation-policy.md) | what to translate / preserve; heading mapping rules |
| [references/table-layout.md](references/table-layout.md) | sizing wide tables, caption mechanics, reading the layout audit |
| [references/compile-and-fonts.md](references/compile-and-fonts.md) | environment setup, font chain, missing-glyph sweep, pandoc packaging |
| [assets/preamble_patches_cn.tex](assets/preamble_patches_cn.tex) | the placement-sensitive preamble edits, with why each goes where |
| [assets/font_preamble_snippet.tex](assets/font_preamble_snippet.tex) | CJK-safe font setup with macOS fallbacks |
| [assets/heading_examples.tex](assets/heading_examples.tex) | heading normalization before/after |
| [assets/deepseek_v4_paper_template/](assets/deepseek_v4_paper_template) | copyable modular starter project |

## Examples

| Example | Read it for |
|---|---|
| [kimi_k3_report](../../example/kimi_k3_report/) | the first run: chunking, 6 agents, heading normalization |
| [deepseek_v4_report](../../example/deepseek_v4_report/) | the modular parts layout |
| [spatiotemporal_composability_report](../../example/spatiotemporal_composability_report/) | heavy math: ~900 U+FFFD recovered, zero-error compile, math-mode glyph sweep |
| [mai_thinking_1_report](../../example/mai_thinking_1_report/) | largest run: 35 chunks / 27 agents, ~170 ligature fixes, the `\n` trap (173 errors → targeted restore) |
| [deepseek_v4_1_flash_report](../../example/deepseek_v4_1_flash_report/) | most complete script set: 80 U+FFFD via span fonts, 12 figures re-rendered, flowing-text header split; **start here** |
| [mimo_v2_6_report](../../example/mimo_v2_6_report/) | two-OCR-pass splice, footnotes reattached, LTcapwidth/caption defaults |
| [molmo3_report](../../example/molmo3_report/) | five whole tables rebuilt from word coordinates; caption-`%` cascade (5,179 errors); wide-table shrink ladder; polyglossia resets `\figurename` |
