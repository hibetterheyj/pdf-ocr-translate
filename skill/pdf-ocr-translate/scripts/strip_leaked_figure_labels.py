#!/usr/bin/env python3
"""Drop body lines MinerU read out of a figure's interior.

A figure containing a table or a column header gets its cells emitted as
ordinary body paragraphs — often a section away from the figure, where they
read as stray fragments. The re-rendered images_hi/ figure already carries
that text, so the leaked copies are pure duplication.

Only whole standalone lines are matched, so a table row label of the same
name is not caught. Labels are per-document (they are figure content, never
translated): pass them with --labels, or take the built-in MiMo-V2.6 set with
--defaults.

Usage:  strip_leaked_figure_labels.py main.tex --labels "Qwen3.5-9B" "MiMo-..." [more]
        strip_leaked_figure_labels.py main.tex --defaults
"""
from __future__ import annotations

import argparse
from pathlib import Path

# The set found in one report (MiMo-V2.6, Figure 17's column header). Exact
# standalone lines as they appear in both source and translated file — the
# labels were never translated, they are figure content.
BUILTIN: set[str] = {
    "Qwen3.5-9B",
    "MiMo-V2.6-Distill-Qwen-9B SFT RL",
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("tex", nargs="?", default="main.tex")
    ap.add_argument("--labels", nargs="*", default=[],
                    help="exact standalone lines to drop (quote each)")
    ap.add_argument("--defaults", action="store_true",
                    help="also drop the built-in MiMo-V2.6 set")
    args = ap.parse_args()

    targets = set(args.labels)
    if args.defaults:
        targets |= BUILTIN
    if not targets:
        ap.error("no labels given: pass --labels or --defaults")

    path = Path(args.tex)
    lines = path.read_text(encoding="utf-8").split("\n")
    kept = [l for l in lines if l.strip() not in targets]
    removed = len(lines) - len(kept)
    path.write_text("\n".join(kept), encoding="utf-8")
    print(f"leaked figure labels removed: {removed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
