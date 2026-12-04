#!/usr/bin/env python3
"""Structural fixes for the Molmo3 OCR LaTeX (idempotent).

Passes, all anchored on structure (never on text a pass rewrites):
1. Table 17 caption: two bogus \subsection blocks (caption text split) →
   a single prose caption paragraph + remove the headings.
2. "Table41 Cameraintrinsics." glued caption → "Table 41 Camera intrinsics."
3. Broken wrapped URLs in the References: join continuation lines.
4. Remove the flattened footnote "1https://roboflow.com" paragraph and
   reattach as \footnote{} on the "every" word of its host sentence
   (marker lost in OCR; PDF page 70 shows superscript 1 after "every").
5. Headings split mid-title across lines: collapse to one line so the
   normalizer can see them.
"""
import re
import sys
from pathlib import Path

def fix_table17_headings(text: str) -> tuple[str, int]:
    # \subsection{Table 17 Checks on MultiViewPoints\nlabels.}\label{...}
    # \subsection{RH20T and 97\% on DL3DV.}\label{...}
    # → plain caption paragraph "Table 17 Checks on MultiViewPoints labels. RH20T and 97% on DL3DV."
    pat = re.compile(
        r"\\subsection\{Table 17 Checks on MultiViewPoints\nlabels\.\}\\label\{[^}]*\}\n+"
        r"\\subsection\{RH20T and 97\\% on DL3DV\.\}\\label\{[^}]*\}\n?")
    rep = "Table 17 Checks on MultiViewPoints labels. RH20T and 97\\% on DL3DV.\n"
    text, n = pat.subn(rep, text)
    return text, n

def fix_table41_caption(text: str) -> tuple[str, int]:
    text, n = re.subn(r"Table41 Cameraintrinsics\.", "Table 41 Camera intrinsics.", text)
    return text, n

def fix_urls(text: str) -> tuple[str, int]:
    joins = [
        # (prefix line, continuation line, joined)
        (r"https://storage\.googleapis\.com/deepmind-media/\nModel-Cards/Gemini-3-Pro-Image-Model-Card\.pdf",
         "https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Image-Model-Card.pdf"),
        (r"https://storage\.googleapis\.com/deepmind-media/Model-Cards/\nGemini-3-Pro-Model-Card\.pdf",
         "https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf"),
        (r"https://blog\.google/\ninnovation-and-ai/models-and-research/gemini-models/introducing-gemini-3-7-flash/",
         "https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-3-7-flash/"),
    ]
    n_total = 0
    for pat, rep in joins:
        text, n = re.subn(pat, rep, text)
        n_total += n
    return text, n_total

def fix_footnote(text: str) -> tuple[str, int]:
    # remove the orphan paragraph
    orphan = "1https://roboflow.com\n\n"
    if orphan in text:
        text = text.replace(orphan, "", 1)
    # attach to "ahead of every model" — the sentence the PDF page 70 shows
    anchor = "Calibration puts Molmo3 ahead of every\nmodel\n"
    fixed = "Calibration puts Molmo3 ahead of every model\\footnote{https://roboflow.com}\n"
    if anchor in text:
        text = text.replace(anchor, fixed, 1)
        return text, 1
    # already applied?
    if fixed in text:
        return text, 0
    return text, 0

def collapse_multiline_headings(text: str) -> tuple[str, int]:
    # \subsection{Title text\ncontinuation}\label{key}  → one line
    pat = re.compile(r"(\\subsection\{[^}\n]*\n[^}\n]*)(\})", re.M)
    out = []
    n = 0
    for m in pat.finditer(text):
        n += 1
    def repl(m):
        return m.group(1).replace("\n", " ") + m.group(2)
    text = pat.sub(repl, text)
    return text, n

def main() -> int:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "main.tex")
    text = path.read_text(encoding="utf-8")
    t1, n1 = fix_table17_headings(text)
    t2, n2 = fix_table41_caption(t1)
    t3, n3 = fix_urls(t2)
    t4, n4 = fix_footnote(t3)
    t5, n5 = collapse_multiline_headings(t4)
    path.write_text(t5, encoding="utf-8")
    print(f"table17 headings: {n1}, table41 caption: {n2}, urls joined: {n3}, "
          f"footnote reattached: {n4}, headings collapsed: {n5}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
