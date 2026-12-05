#!/bin/bash
# Course-authoring helper: turn edits in a pinned kernel tree into verified patch files.
#   1. sparse/full checkout of the pinned tag in $TREE, make your edits, commit each change
#      (git commit -s, message explains WHY; mark teaching patches "Not intended for upstream")
#   2. ./make-patches.sh $TREE N OUTDIR      exports the last N commits and checks they apply
set -euo pipefail
TREE=$1; N=$2; OUT=$3
mkdir -p "$OUT"
git -C "$TREE" format-patch -q -"$N" -o "$(cd "$OUT" && pwd)"
BASE=$(git -C "$TREE" rev-parse "HEAD~$N")
TMP=$(mktemp -d); git -C "$TREE" worktree add -q --detach "$TMP" "$BASE"
for p in "$OUT"/*.patch; do git -C "$TMP" apply --check "$p" && git -C "$TMP" apply "$p" && echo "applies: $(basename "$p")"; done
git -C "$TREE" worktree remove --force "$TMP"
[ -x "$TREE/scripts/checkpatch.pl" ] && "$TREE/scripts/checkpatch.pl" --no-tree "$OUT"/*.patch || true
