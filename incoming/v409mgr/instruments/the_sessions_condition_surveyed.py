#!/usr/bin/env python3
"""A survey of the sessions' condition, from the set and the exchange alone. It sizes a look and decides nothing.
usage: python3 -I the_sessions_condition_surveyed.py SET LINES_JSON [LINES_JSON ...] -- SESSION [SESSION ...]
SET is a clone of the set with origin/main fetched; a LINES_JSON is a page of the exchange's lines as the host gives them.
For a session: its files in the live set, pages and instruments; the newest moment a file of it moved; its lines at the exchange
and its newest line's own words of working, stalling, breaking and restoring."""
import sys, os, re, json, subprocess
root = sys.argv[1]; k = sys.argv.index('--'); pages = sys.argv[2:k]; sessions = sys.argv[k + 1:]
lines = []
for p in pages:
    try: lines += json.load(open(p, encoding='utf-8'))
    except Exception: pass
def git(*a): return subprocess.run(['git', '-C', root] + list(a), capture_output=True, text=True).stdout
for s in sessions:
    files = [f for f in git('ls-tree', '-r', '--name-only', 'origin/main', f'incoming/{s}').split('\n') if f]
    md = sum(1 for f in files if f.endswith('.md')); py = sum(1 for f in files if '/instruments/' in f and f.endswith('.py'))
    last = git('log', '-1', '--format=%cd', '--date=format:%d %b %H:%M', 'origin/main', '--', f'incoming/{s}').strip() or 'none'
    own = [c for c in lines if re.match(r"\*\*From " + re.escape(s) + r"\b", c.get('body', ''))]
    newest = max(own, key=lambda c: c['created_at']) if own else None
    print(f"== {s}: {len(files)} files in the live set, {md} pages, {py} instruments; newest moved {last}; lines at the exchange from 25 November: {len(own)}")
    if newest:
        m = re.search(r"\*\*This session's line now\.\*\*(.*)", newest['body'])
        print(f"   newest line {newest['created_at'][5:16].replace('T', ' ')} UTC ·{(m.group(1) if m else ' (no closing words)')[:420]}")
