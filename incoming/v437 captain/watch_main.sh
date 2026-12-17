#!/bin/bash
# The watch, no waiting: it ends as a writing arrives at main whose line has the words given, or with its seconds whole.
# bash "incoming/v437 captain/watch_main.sh" "<words, a|b|c>" <seconds, 540 with none given>
# It reads main each 20 seconds and writes nothing; a session's turn is at rest with it and no pass is spent.
pat="$1"; secs="${2:-540}"
git fetch -q origin main 2>/dev/null
start=$(git rev-parse origin/main); end=$((SECONDS+secs))
while [ $SECONDS -lt $end ]; do
  sleep 20
  git fetch -q origin main 2>/dev/null
  new=$(git log --format='%s' "$start"..origin/main 2>/dev/null | grep -i -m1 -E "$pat")
  if [ -n "$new" ]; then echo "arrived: $new"; exit 0; fi
done
echo "nothing arrived"
