#!/usr/bin/env bash
# Run the tree checks on the tree ci sees: the index, with nothing untracked and nothing ignored.
#
# Why this exists: on 2026-12-22 build_index.py --check passed on the working tree and failed in ci
# on the same commit. The check names every file in INDEX.json and warns when one is missing; the
# files were gitignored but still sat on the disk, so the local run found them and ci's checkout,
# which has only tracked files, did not. A check that passes locally and fails on the remote is
# worse than no check: it costs a push and it teaches nobody anything.
#
# usage:
#   bash build/check_tracked_tree.sh
#
# Exit 0 when every check passes on the tracked tree, 1 when one fails. Run it before a push.
set -euo pipefail

repo="$(git rev-parse --show-toplevel)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

# checkout-index writes what the next commit will contain: the index. Untracked and ignored files
# stay behind, which is exactly the difference between this machine and the runner.
git -C "$repo" checkout-index -a --prefix="$tmp/"

cd "$tmp"

fail=0
run() {
  echo "--- $*"
  if ! "$@"; then fail=1; fi
}

run python3 docs/build_index.py --check
run python3 skills/build_manifest.py --check
run python3 build/make_stats.py --inputs-only --check

if [ "$fail" != "0" ]; then
  echo
  echo "REFUSED: a check fails on the tracked tree. The working tree can still pass because an"
  echo "ignored or untracked file is on the disk here and will not be on the runner."
  exit 1
fi

echo
echo "All checks pass on the tracked tree."
