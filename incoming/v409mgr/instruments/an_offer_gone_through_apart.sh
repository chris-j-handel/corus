#!/bin/bash
# usage: go_through.sh N, in the set an_offer_gone_through_apart.sh N   — one open offer gone through apart at its newest head; prints what is found, brings nothing in
set -u
N="$1"; R=${SET:-/home/claude/corus}; cd "$R" || exit 1   # R: a copy of the set, its origin fetched
REPO=$(git remote get-url origin | sed -E 's#\.git$##; s#^.*[:/]([^/]+/[^/]+)$#\1#')   # the set's address at the host, from the copy's own remote; no account's name in this page
git fetch -q --depth=300 origin main 2>/dev/null
J=$(gh api repos/$REPO/pulls/$N --jq '"\(.head.sha) \(.base.ref) \(.head.ref)"'); HEAD=${J%% *}; REST=${J#* }; BASE=${REST%% *}; REF=${REST#* }
SESS=$(gh api repos/$REPO/pulls/$N --jq '.title' | grep -oE '^v[0-9]+[A-Za-z0-9-]*' | head -1); [ -z "$SESS" ] && SESS=${REF##*-}   # the session by the offer's own title, its opening name; else by its branch's last word
case "$REF" in *"$SESS"*) ;; *) echo "  FOUND: the offer's title names $SESS and its branch does not: $REF";; esac
echo "== #$N head ${HEAD:0:7} base ${BASE:0:24} session $SESS"
if [ "${SKIP:-0}" != "1" ]; then timeout 900 python3 -I incoming/v404mgr/instruments/read_for_harm.py . $N incoming/v404mgr/The_sessions_v403cohering_and_v404helping_read_whole.md > /tmp/scratch/harm_$N.txt 2>&1; fi
grep -E "^  (0 |1 |3 check_set|4 |5 |7 )" /tmp/scratch/harm_$N.txt | cut -c1-170
echo "  instruments: $(grep -c '^  6 ' /tmp/scratch/harm_$N.txt), ending other than 0 and not a maker asking its two places:"
grep '^  6 ' /tmp/scratch/harm_$N.txt | grep -v 'executing ends 0' | grep -v 'make_draft[0-9]*\.py: executing ends 1' | grep -v ': calls \[' | cut -c1-200 | head -6
W=/tmp/scratch/wt_$N; cd "$W" || exit 1
echo "  files outside incoming/$SESS: $(git diff --name-only origin/main HEAD | grep -v "^incoming/$SESS/" | wc -l)"
git diff --name-only origin/main HEAD | grep -v "^incoming/$SESS/" | head -4
for mk in $(git diff --name-only origin/main HEAD | grep -E 'instruments/make_draft[0-9]+\.py$'); do
  d=$(basename "$mk" .py); rm -rf /tmp/scratch/mk_${N}_$d; mkdir -p /tmp/scratch/mk_${N}_$d/out /tmp/scratch/mk_${N}_$d/work
  python3 -I "$mk" /tmp/scratch/mk_${N}_$d/out /tmp/scratch/mk_${N}_$d/work >/dev/null 2>&1
  for f in /tmp/scratch/mk_${N}_$d/out/*; do b=$(basename "$f"); t=$(find incoming/$SESS -name "$b" | head -1)
    if [ -n "$t" ] && cmp -s "$f" "$t"; then echo "  made again byte for byte: $b"; else echo "  FOUND: made again other than laid, or not laid: $b"; fi; done
done
A=$(git diff origin/main HEAD | grep '^+' | grep -v '^+++' | grep -i -E "[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}|claude\.ai/|docs\.google|drive\.google|https?://" | grep -v "fonts.googleapis\|fonts.gstatic\|w3.org" | cut -c1-150 | head -4)
[ -n "$A" ] && echo "  FOUND an address or a link in an added line:" && echo "$A" || echo "  no address and no link in an added line"
echo "$HEAD" > /tmp/scratch/head_$N.txt
