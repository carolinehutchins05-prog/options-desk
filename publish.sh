#!/bin/bash
# Publish one run to the public Hutchins Market Research site.
# Usage: publish.sh KIND YYYY-MM-DD body.md
# KIND: news, sectors, premarket, verdict, whales-premarket, whales-midday, whales-close
# The body must already be free of positions, sizing and account data. desk.py checks again.
# Set DESK_SOURCE=cloud for cloud runs. A page they publish is never overwritten by the Mac.
set -euo pipefail
main() {
  local kind="${1:?kind}" date="${2:?YYYY-MM-DD}" body="${3:?path to markdown body}"
  body="$(cd "$(dirname "$body")" && pwd)/$(basename "$body")"
  cd "$(dirname "$0")"
  local try
  for try in 1 2 3; do
    git pull -q --rebase --autostash origin main
    python3 desk.py publish "$kind" "$date" "$body"
    git add archive index.html
    [ ! -d flow-log ] || git add flow-log
    [ ! -d scanner ] || git add scanner
    if git diff --cached --quiet; then echo "no changes"; return 0; fi
    git -c user.email=carolinehutchins05@gmail.com -c user.name="Caroline Hutchins" commit -q -m "${kind}, ${date}"
    if git push -q origin HEAD:main; then
      echo "published: https://carolinehutchins05-prog.github.io/options-desk/"
      return 0
    fi
    # Someone else pushed first. Undo only this commit's own files, then rebuild on top of theirs.
    git reset -q --soft HEAD~1
    git restore --source=HEAD --staged --worktree -- archive index.html
  done
  echo "FAILED: could not push after 3 tries. Nothing published." >&2
  return 4
}
main "$@"; exit $?
