#!/bin/bash
# usage: bring_in.sh N [N...], in the set the_offers_brought_in_at_the_head_gone_through.sh — each offer brought in at the head gone through, as go_through.sh (in the set an_offer_gone_through_apart.sh) laid it, then the next version brought current
set -u
R=${SET:-/home/claude/corus}; cd "$R" || exit 1   # R: a copy of the set, its origin fetched
REPO=$(git remote get-url origin | sed -E 's#\.git$##; s#^.*[:/]([^/]+/[^/]+)$#\1#')   # the set's address at the host, from the copy's own remote; no account's name in this page
for N in "$@"; do
  want=$(cat /tmp/scratch/head_$N.txt 2>/dev/null); full=$(gh api repos/$REPO/pulls/$N --jq '.head.sha'); title=$(gh api repos/$REPO/pulls/$N --jq '.title')
  if [ -n "$want" ] && [ "$full" = "$want" ]; then gh api repos/$REPO/pulls/$N/merge -X PUT -f merge_method=merge -f sha="$full" -f commit_title="Merge #$N: $title" --jq '"#'$N' brought in: \(.merged) \(.sha[0:7])"' 2>&1 | tail -1
  else echo "#$N head ${full:0:7} is not the head gone through (${want:0:7}), not brought in"; fi; sleep 2
done
B=working/natural-intelligence-with-exhibit-one-its-next-version-v403mgr
# the next version brought current in a copy of its own, apart from the copy a session is working in: nothing unlaid is in its way
W=/tmp/scratch/next_version_current
git fetch -q --depth=300 origin main "+$B:refs/remotes/origin/copy" || { echo "the fetch failed: the next version is not brought current"; exit 1; }
git worktree remove --force "$W" 2>/dev/null; git worktree prune
git worktree add -q --detach "$W" refs/remotes/origin/copy || { echo "no copy of the next version: it is not brought current"; exit 1; }
cd "$W" || exit 1
if git merge-base --is-ancestor origin/main HEAD; then echo "the next version is current with main already"; else
  git -c user.name="${MANAGING_NAME:?}" -c user.email="${MANAGING_ADDRESS:?}" merge -q --no-ff origin/main -m "The next version's copy brought current with main

${MANAGING_TRAILER:?the commit's closing lines, from the session's own workspace; no link and no address in this page}" || { echo "the merge did not go whole: the next version is not brought current"; exit 1; }
  python3 -I kits/Living_File_Registry_TWENTY-SIX_Improving_Kit/check_set.py . 2>&1 | tail -1
  o=$(git diff --name-only HEAD^1 HEAD | grep -v '^incoming/' | wc -l); echo "files other than incoming moved into the next version: $o"
  if [ "$o" = "0" ]; then git push -q origin HEAD:$B 2>&1 | tail -1; else echo "not pushed: a file other than incoming moved"; fi
fi
echo "main $(git rev-parse --short origin/main)  next $(git rev-parse --short HEAD)"
