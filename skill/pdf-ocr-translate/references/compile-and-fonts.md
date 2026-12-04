# Compile, Fonts and Packaging

Environment setup, compile strategy, the font chain, the missing-glyph sweep
and pandoc packaging. The *symptom → cause* table for compile errors lives in
[ocr-failure-patterns.md](ocr-failure-patterns.md) (Compile-stage traps);
table width and caption mechanics live in [table-layout.md](table-layout.md).

## XeLaTeX Installation (macOS)

```bash
brew install --cask basictex    # ~140MB; then refresh PATH:
eval "$(/usr/libexec/path_helper)"
```

BasicTeX is minimal. Check before compiling, then install what is actually
missing (avoids iterative install loops):

```bash
for pkg in ctex multirow adjustbox footmisc mhchem ucharclasses stmaryrd bbold setspace parskip calc; do
  kpsewhich ${pkg}.sty > /dev/null 2>&1 || echo "MISSING: $pkg"
done
sudo /Library/TeX/texbin/tlmgr install <missing ones>
```

Note: `calc`, `longtable`, `tabularx`, `booktabs` come with BasicTeX's `tools`
collection — `tlmgr` will not find them as standalone packages.

## Compile Strategy

Native XeLaTeX, three passes (content → cross-refs → TOC):

```bash
xelatex -interaction=nonstopmode main_cn.tex   # ×3
```

`latexmk -xelatex` works when available. Do **not** use `-halt-on-error` on
OCR-derived LaTeX: the expected trajectory is ~20-50 non-fatal errors → 0;
power through with `-interaction=nonstopmode`. Zero-error compiles are
achievable (spatiotemporal, MAI-Thinking-1, Molmo3).

`pandoc input.tex -o out.pdf` alone cannot make a PDF — it requires
`--pdf-engine=xelatex`. If the user strictly needs a pandoc-authored artifact,
wrap the already-compiled native PDF with `pdfpages`
(`scripts/build_pandoc_wrapper.py`).

## CJK Font Chain

Start from [assets/font_preamble_snippet.tex](../assets/font_preamble_snippet.tex).
Rules that bite:

- `\usepackage[fontset=none]{ctex}` is safer than ctex defaults; set `\setCJKmainfont`/`\setCJKsansfont` explicitly (preamble-only commands).
- **Put the platform's real font first** in MinerU's `\IfFontExistsTF` chain — `Songti SC` (macOS serif) before any SimSun/FangSong fallback. A fallback that resolves on lookup but cannot load sends TeX hunting for a *file* named SimSun and dies with Emergency stop.
- macOS system fonts: Songti SC (宋体), Heiti SC (黑体), PingFang SC, Kaiti SC (楷体). Windows-only: SimSun, FangSong. Last resort: Arial Unicode MS.
- `\renewcommand{\figurename}{图}` / `\tablename` / `\contentsname` go **in the body** right after `\begin{document}` — polyglossia resets all three at language activation; preamble-level settings are silently lost.

## Missing-Glyph Sweep (post-compile)

After the first compile that produces a PDF:

```bash
grep 'Missing character' main_cn.log | sort -u
```

This enumerates raw Unicode math left in prose. Common offenders:
`⋄`→`$\diamond$`, `≃`→`$\simeq$`, `∎`→`$\blacksquare$`, `∘`→`$\circ$`,
`⊥`→`$\bot$`, `⌀`→`$\emptyset$`, `▷`→`$\triangleright$`, `↦`→`$\mapsto$`;
`•`/`‣` stay as text bullets.

**Fix with a stateful text/math-mode tracker, not a global regex**: walk the
file tracking math spans and replace each occurrence only outside them. If
collecting match positions first, iterate once building a new string or
replace from the end backwards — positions go stale once a replacement changes
the string length (a naive loop was observed replacing CJK glyphs adjacent to
the target char).

## Cross-Validation with Source PDF

```python
import fitz
doc = fitz.open("source.pdf")
for page in doc:
    text = page.get_text("text")
```

Save per-page text to `pdf_pages/page_NNN.txt` at setup time and hand each
translation subagent its section's page-range files (the spatiotemporal
pattern) — the authoritative reference is then cheap for agents to consult
for every `U+FFFD` reconstruction and every number check. Verify numerical
values, model names, benchmark results, citation keys: "2.5×" → "2.5 倍" is
fine; "104B" → "10.4B" is a critical error.

Note: the PDF text layer inserts a space between math glyphs
(`f u s e d - R o P E`) — collapse whitespace and hyphens on both sides
before substring search, or you get false negatives.
