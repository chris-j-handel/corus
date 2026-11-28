#!/bin/bash
# usage: bring_in.sh N [N...] — each brought in at the head gone through (as go_through.sh left it), then the next version brought current
set -u
R=/home/claude/corus; cd "$R" || exit 1
for N in "$@"; do
  want=$(cat /tmp/scratch/head_$N.txt 2>/dev/null); full=$(gh api repos/chris-j-handel/corus/pulls/$N --jq '.head.sha'); title=$(gh api repos/chris-j-handel/corus/pulls/$N --jq '.title')
  if [ -n "$want" ] && [ "$full" = "$want" ]; then gh api repos/chris-j-handel/corus/pulls/$N/merge -X PUT -f merge_method=merge -f sha="$full" -f commit_title="Merge #$N: $title" --jq '"#'$N' brought in: \(.merged) \(.sha[0:7])"' 2>&1 | tail -1
  else echo "#$N head ${full:0:7} is not the head gone through (${want:0:7}), not brought in"; fi; sleep 2
done
B=working/natural-intelligence-with-exhibit-one-its-next-version-v403mgr
cur=$(git branch --show-current)
git fetch -q --depth=300 origin main "+$B:refs/remotes/origin/copy" && git checkout -q -B copy-local refs/remotes/origin/copy && git -c user.name="Claude" -c user.email="noreply@anthropic.com" merge -q --no-ff origin/main -m "The next version's copy brought current with main

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01LzPhbibVpGEK2kvywqwQ5L" 2>&1 | tail -2
python3 -I kits/Living_File_Registry_TWENTY-SIX_Improving_Kit/check_set.py . 2>&1 | tail -1
o=$(git diff --name-only HEAD^1 HEAD 2>/dev/null | grep -v '^incoming/' | wc -l); echo "files other than incoming moved into the next version: $o"
[ "$o" = "0" ] && git push -q origin copy-local:$B 2>&1 | tail -1
echo "main $(git rev-parse --short origin/main)  next $(git rev-parse --short HEAD)"
[ -n "$cur" ] && git checkout -q "$cur"
