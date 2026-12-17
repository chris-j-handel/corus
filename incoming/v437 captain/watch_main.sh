#!/bin/bash
# The watch, no waiting: it ends as a writing arrives at main that is this session's to read, or with its seconds whole.
# bash "incoming/v437 captain/watch_main.sh" "<the session's own name>" <seconds, 540 with none given>
# It reads main each 20 seconds and writes nothing; a session's turn is at rest with it and no pass is spent.
# A session's own name gives the names it reads; words with | between them are read as they are.
me="$1"; secs="${2:-540}"
case "$me" in
  *"v440"*) pat="by v439|by v445" ;;
  *"v442"*) pat="by v444|by v443" ;;
  *"v439"*) pat="by v440" ;;
  *"v445"*) pat="by v440|possibling" ;;
  *"v436"*) pat="by v439|by v440" ;;
  *"v444"*) pat="by v442" ;;
  *"v443"*) pat="by v442" ;;
  *"possibling"*) echo "no watch for a possibling: go on with your own library directly"; exit 0 ;;
  *) pat="$me" ;;
esac
git fetch -q origin main 2>/dev/null
start=$(git rev-parse origin/main); end=$((SECONDS+secs))
while [ $SECONDS -lt $end ]; do
  sleep 20
  git fetch -q origin main 2>/dev/null
  new=$(git log --format='%s' "$start"..origin/main 2>/dev/null | grep -i -m1 -E "$pat")
  if [ -n "$new" ]; then echo "arrived: $new"; exit 0; fi
done
echo "nothing arrived"
