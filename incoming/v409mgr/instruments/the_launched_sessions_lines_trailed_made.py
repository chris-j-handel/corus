#!/usr/bin/env python3
"""The launched sessions' lines at the exchange, a line a row, in their order: its hour on a partner's clock, the session,
its line's subject in its own words, a partner's words it carried with their hour, as said, and its line now. For watching
a session's stated aiming beside its doing, by a partner's word of 30 November, 11:42:
*from here lets track the stated aiming of each so far and watch the drifts*
It reads the exchange's lines and writes one table; it judges nothing.
usage: python3 the_launched_sessions_lines_trailed_made.py COMMENTS_JSON SESSIONS OUT_CSV
COMMENTS_JSON: the exchange's lines as the host returns them. SESSIONS: names with commas, as v413captain,v413bothbothing."""
import json, re, sys, csv, datetime
src, names, out = sys.argv[1], sys.argv[2].split(','), sys.argv[3]
rows = []
for c in json.load(open(src, encoding='utf-8')):
    m = re.match(r'\*\*From (v\d+[A-Za-z0-9-]*),', c['body'])
    if not m or m.group(1) not in names: continue
    t = datetime.datetime.fromisoformat(c['created_at'].replace('Z', '+00:00')) - datetime.timedelta(hours=8)
    head = c['body'].split('\n')[0].strip('*').strip()
    subject = head.split(': ', 1)[1] if ': ' in head else head   # its line's subject, after whom it is to
    carried = []
    for h, said in re.findall(r"^- \*\*A partner's (?:word|saying|asking|sayings)[^*]*?(\d{1,2}:\d{2})[^*]*\*\*\s*\*(.+?)\*(?=[\s.,;]|$)", c['body'], re.M):   # the first saying in italics after the line's bold head
        carried.append(f'{h}: {said}')
    now = re.search(r"\*\*This session's line now\.\*\*\s*(.+)", c['body'])
    rows.append([m.group(1), t.strftime('%d %B, %H:%M').lstrip('0'), subject, ' · '.join(carried), now.group(1).strip() if now else ''])
with open(out, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['Session', "Its line at the exchange, a partner's clock", 'Its line\'s subject, in its own words',
                "A partner's words it carried, with their hour, as said", 'Its line now, in its own words'])
    w.writerows(rows)
print(len(rows), 'lines of', ', '.join(f"{n} {sum(r[0] == n for r in rows)}" for n in names))
