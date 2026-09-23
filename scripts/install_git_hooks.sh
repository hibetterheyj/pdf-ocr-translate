#!/bin/sh
# Install the repo's version-controlled git hooks into .git/hooks/.
#
# Why this exists: .git/hooks/ is not tracked, so a fresh clone has no hooks.
# .gitignore can express "ignore nested .git/" but it CANNOT express a file
# size limit, nor "this directory contains a .git/". The 10 MiB cap and the
# staged-gitlink rejection therefore both live in a hook that somebody
# installs. Run this once after cloning.
#
# Usage:
#   scripts/install_git_hooks.sh          # copy hooks into .git/hooks/
#   scripts/install_git_hooks.sh --check  # report whether they match
set -eu

REPO_ROOT=$(git rev-parse --show-toplevel)
SRC="${REPO_ROOT}/scripts/git-hooks"
DST=$(git rev-parse --git-path hooks)
DST="${REPO_ROOT}/${DST}"

if [ ! -d "${SRC}" ]; then
    echo "no hook sources at ${SRC}" >&2
    exit 1
fi

if [ "${1:-}" = "--check" ]; then
    rc=0
    for f in "${SRC}"/*; do
        name=$(basename "$f")
        if cmp -s "$f" "${DST}/${name}"; then
            echo "ok       ${name}"
        else
            echo "MISSING/STALE  ${name}"
            rc=1
        fi
    done
    exit "$rc"
fi

mkdir -p "${DST}"
for f in "${SRC}"/*; do
    name=$(basename "$f")
    cp "$f" "${DST}/${name}"
    chmod +x "${DST}/${name}"
    echo "installed ${name} -> ${DST}/${name}"
done
