#!/usr/bin/env python3
"""The winding down of the sessions, a session a row, made from the set, the exchange and the open offers: what of a
session's closing is in the set, by the parts the closings in the set have had (v410primes', v409pvnp's and
v410illustrating's): a page for a next session, a page for resuming, a page of value, a partner's sayings word for word,
the whole conversation as a partner gave it, a copy of its working documents, its notes for the gathering files placed,
and its offers brought in. A part is found by its file's name, or by the words of a page; a part not found is said as not found,
and no part is asked by it.
usage: python3 the_winding_down_of_the_sessions_made.py SET DAY COMMENTS_JSON OUT_CSV
SET: a copy of the set, origin/main and origin/nextv fetched. DAY: as 2026-11-30. COMMENTS_JSON: the exchange's lines of
the day and after, as the host returns them. The sessions are the living ones of The_sessions_now_in_plain_words.csv, but a session joined after the winding down,
its plain line opening with *Joined*."""
import subprocess, re, sys, os, csv, json, datetime
R, DAY, COMMENTS, OUT = sys.argv[1:5]
HERE = os.path.dirname(os.path.abspath(__file__))
def git(*a): return subprocess.run(['git', '-C', R] + list(a), capture_output=True, text=True).stdout
def gh(*a): return subprocess.run(['gh', 'api'] + list(a), capture_output=True, text=True).stdout
REPO = '/'.join(re.sub(r'\.git$', '', git('remote', 'get-url', 'origin').strip()).split('/')[-2:])
# a session's working documents, by the managing's knowing of them, and a file name a copy of it has in the set
DOCS = {
 'v408chain': [('The window of the opening', r'window.*copy|copy.*window|^The_window_of_the_opening_as_v408chain')],
 'v408natural': [('The window of Natural Intelligence after the opening', r'window.*copy|copy.*window'),
                 ('The register of co-chaining sentences', r'^The_register_of_co-chaining_sentences.*\.csv$')],
 'v410opusbio': [('The window of Natural Biology', r'window.*copy|copy.*window|^The_window_of_Natural_Biology')],
 'v410euler': [("Euler's formula math explaining", r'math_explaining'), ('Exhibit ONE in Natural Intelligence: a review', r'Exhibit_ONE_in_Natural_Intelligence_a_review')],
 'v412primes': [('The interests in the primes, its newer sheets', r'_sheet_|workbook')],
 'v409mgr': [('The managing table of the living expedition', r'managing_table')],
 'v412pvnp': [("Euler's formula math explaining, its tab of the ten, v410euler's", 'incoming/v410euler/Euler_s_universe_ten_between_its_dead_truth_and_its_living_intelligence.md')],   # its mirror at an other session's folder, by v412pvnp's line of 30 November, 11:03
}
ALL = [f for f in git('ls-tree', '-r', '--name-only', 'origin/main', 'incoming/').split('\n') if f]
plain = [r for r in csv.DictReader(open(os.path.join(HERE, '..', 'The_sessions_now_in_plain_words.csv'), encoding='utf-8')) if r['living or prior'] == 'living' and not r['doing now in plain words'].startswith('Joined')]
lines = json.load(open(COMMENTS, encoding='utf-8'))
opens = json.loads(gh(f'repos/{REPO}/pulls?state=open&per_page=100') or '[]')
nextg = '\n'.join(git('show', f'origin/nextv:{p}') for p in git('ls-tree', '--name-only', 'origin/nextv', 'gathering-value/').split('\n') if p.endswith('.md'))
norm = lambda s: re.sub(r'\s+', ' ', s.replace('*', '')).strip()
NG = norm(nextg)
def hour(t): return (datetime.datetime.fromisoformat(t.replace('Z', '+00:00')) - datetime.timedelta(hours=8)).strftime('%d %B, %H:%M').lstrip('0')
rows = []
for p in plain:
    s = p['session']
    files = [f.split('/')[-1] for f in git('ls-tree', '--name-only', 'origin/main', f'incoming/{s}/').split('\n') if f]
    pick = lambda pat: [f for f in files if re.search(pat, f, re.I)]
    hand = [c for c in lines if c['body'].startswith(f'**From {s},') and re.search(r'winding down|wind-down|the wrap|at its wrap|hand-off|handed|hands it on|hand it on', c['body'].split('\n')[0], re.I)]
    nxt = pick(r'^For_the_next|^For_a_next|for_the_session_going_on|^The_hand-offs_of_the_living_expedition')   # the managing's own, the page for the reorganizing
    res = pick(r'^Resuming_')
    val = pick(r'^The_value_of_')
    pared = pick(r'_pared\.md$|word_for_word')
    if not pared:
        for v in val:
            if 'word for word' in git('show', f'origin/main:incoming/{s}/{v}'): pared = [v + ', its sayings word for word']; break
    whole = pick(r'as_a_partner_gave_it|full_transcript|whole_transcript')
    if not whole:   # a session's whole conversation as a partner gave it to an other session, at that session's folder
        whole = [f for f in ALL if re.search(r'/given_to_this_session/.*_of_' + re.escape(s) + r'_as_a_partner_gave_it', f)]
    docs = []
    for title, pat in DOCS.get(s, []):
        c = [pat] if pat.startswith('incoming/') and git('ls-tree', '--name-only', 'origin/main', pat).strip() else ([] if pat.startswith('incoming/') else pick(pat))
        docs.append(f'{title}: ' + (c[0] if c else 'no copy found in the set'))
    notes = pick(r'^The_notes_of_.*for_the_gathering_files')
    placed = ''
    for n in notes:
        tot = got = 0
        for l in git('show', f'origin/main:incoming/{s}/{n}').split('\n'):
            m = re.match(r'^- \*\*([^*]+)\*\* · At \*(.+?)\*: (.*)$', l)
            if not m: continue
            tot += 1; got += norm(m.group(3))[:90] in NG
        placed = f'{got} of {tot} placed'
    if not notes:   # a page of notes in its own form, for the managing's hand, said by its name
        own = pick(r'_notes\.md$')
        if own: placed = 'a page of notes in its own form: ' + '; '.join(own)
    op = [f"#{o['number']}" for o in opens if o['head']['ref'].endswith('-' + s) or o['title'].startswith(s + ':')]   # a session's offer by its branch's last name or its title's first
    said = hour(hand[-1]['created_at']) if hand else ('not yet: a continuing session, by a partner\'s word at v413captain, 30 November, 10:02' if s == 'v409mgr' else 'not yet')
    rows.append([s, said, '; '.join(nxt) or 'none found', '; '.join(res) or 'none found',
                 '; '.join(val) or 'none found', '; '.join(pared) or 'none found', '; '.join(whole) or 'not in the set', ' · '.join(docs) or 'none known',
                 placed or 'no page of notes', ', '.join(op) or 'none'])
with open(OUT, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['Session', 'Its winding down said at the exchange, a partner\'s clock', 'Its page for a next session', 'Its page for resuming', 'Its page of value',
                'A partner\'s sayings word for word in the set', 'Its whole conversation as a partner gave it', 'Its working documents, a copy in the set',
                'Its notes for the gathering files', 'Its offers not yet brought in'])
    w.writerows(rows)
for r in rows: print(' | '.join(x[:60] for x in r))
