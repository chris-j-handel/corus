#!/usr/bin/env python3
"""v22: the film says which film it is and which copy of The 441 now boxes its rows are. Sources only; nothing drawn, paced or said changes."""
import re, html, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/orbweb_test/index_v21_backup.html'
DST = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, n, a[:90]); s = s.replace(a, b)
rep("<dl>\n<dt>The label beside the title</dt>",
    "<dl>\n<dt>Which film this is</dt><dd>Aiming a self-interest universe, its 22nd version, of 28 December 2026. Its rows, its drawing and its 441 nows are as in each version before it; its words, its lessons and her voice are this version&rsquo;s. A reader who speaks of the film says which version was read.</dd>\n<dt>The label beside the title</dt>")
rep("managing-table-v456-next, as it stood on 27 December 2026). They are that sheet&rsquo;s own, laid beside the film.",
    "managing-table-v456-next, its tab 16, as it stood on 27 December 2026 at cf096b9). Of the two objects with this title, that is the one on main. The film holds 441 rows and sixteen of the tab&rsquo;s columns, each cell as it is there; the tab&rsquo;s three later columns are not in the film. They are that sheet&rsquo;s own, laid beside the film.")
m = re.search(r'<meta name="claude:search" content="([^"]*)">', s); assert len(html.unescape(m.group(1))) < 600
open(DST, 'w', encoding='utf-8').write(s); print('written', len(s), 'characters')
