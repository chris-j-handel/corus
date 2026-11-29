#!/usr/bin/env python3
"""A partner's sayings of one day, as the sessions carried them at the exchange word for word: a saying a line, with the
session carrying it and the hour of its line. For protecting the incoming: a session with no page of a partner's
sayings has them at its lines alone.
usage: python3 a_partner_s_sayings_of_a_day_as_said_at_the_exchange.py COMMENTS_JSON DAY OUT_MD
COMMENTS_JSON: the exchange's lines of the day as the host returns them. DAY: as 2026-11-29."""
import json, re, sys, datetime, collections
src, day, out = sys.argv[1], sys.argv[2], sys.argv[3]
seen, rows = set(), []
for c in json.load(open(src, encoding='utf-8')):
    m = re.match(r'\*\*From (v\d+[A-Za-z0-9-]*)', c['body'])
    if not m: continue
    s = m.group(1)
    t = (datetime.datetime.fromisoformat(c['created_at'].replace('Z', '+00:00')) - datetime.timedelta(hours=8))
    if t.date().isoformat() != day: continue
    for line in c['body'].split('\n'):
        if 'as said' not in line: continue
        tail = line[line.index('as said'):]
        for q in re.findall(r'\*([^*\n]{12,})\*', tail):
            q = q.strip()
            k = re.sub(r'\W+', ' ', q.lower()).strip()
            if k in seen: continue
            seen.add(k); rows.append((t.strftime('%H:%M'), s, q))
rows.sort()
by = collections.Counter(r[1] for r in rows)
L = [f'Incoming · v409mgr · {day} · a partner\'s sayings of the day, as said, gathered from the exchange', '',
     '# A partner\'s sayings of one day, as the sessions carried them, word for word', '',
     f'*Made by `instruments/a_partner_s_sayings_of_a_day_as_said_at_the_exchange.py` from the exchange\'s lines of {day}. A saying is in italics, as a session carried it after its own words* as said*. The hour is the hour of the line carrying it, a partner\'s clock. A saying carried by two sessions is here once, at its earliest line. No word here has authority.*', '',
     f'{len(rows)} sayings, at {len(by)} sessions: ' + ', '.join(f'{k} {v}' for k, v in sorted(by.items())) + '.', '']
for t, s, q in rows:
    L.append(f'- {t} · {s} · *{q}*')
open(out, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print(len(rows), 'sayings;', dict(by))
