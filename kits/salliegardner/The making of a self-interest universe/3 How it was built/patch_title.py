#!/usr/bin/env python3
"""The title and the line beside the subtitle, as the user gave them on 28 December: the title is now Aiming a self-interest universe, and
the line that opened After the garden cross spider now opens Cohering with all observings of garden cross spider. The subtitle is as it was.
The changing label after the line (reported behaviour; reported, simplified here; this film's own assumption) stays, and the Sources entry
on that label says what the line before it is. Nothing else changes; the header is a line taller at the widths where the longer text wraps."""
import re, html, sys

SRC, DST = sys.argv[1], sys.argv[2]
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, n, a[:90])
    s = s.replace(a, b)


OLD, NEW = 'Webbing a universe is aiming', 'Aiming a self-interest universe'
rep('<title>' + OLD + '</title>', '<title>' + NEW + '</title>')
rep('<meta name="claude:search" content="' + OLD + ':', '<meta name="claude:search" content="' + NEW + ':')
rep('<h1>' + OLD + '</h1>', '<h1>Aiming a <span class="nw">self-interest</span> universe</h1>')
rep('#stg{font-size:14px;', '.nw,#src i{white-space:nowrap}\n#stg{font-size:14px;')
rep('<div id="src">After the garden cross spider, <i>Araneus diadematus</i> <span id="prov">',
    '<div id="src">Cohering with all observings of garden cross spider, <i>Araneus diadematus</i> <span id="prov">')
rep('<dt>The label beside the title</dt><dd>It says how far each caption goes: reported behaviour; reported, simplified here; or this film&rsquo;s own assumption.',
    '<dt>The label beside the title</dt><dd>It says how far each caption goes: reported behaviour; reported, simplified here; or this film&rsquo;s own assumption. '
    'The line before it, Cohering with all observings of garden cross spider, is this film&rsquo;s aiming. What it coheres with so far is what is listed here, paper by paper, with each simplifying and each assumption of the film&rsquo;s own marked at its caption.')
assert OLD not in s
m = re.search(r'<meta name="claude:search" content="([^"]*)">', s)
assert len(html.unescape(m.group(1))) < 600, len(html.unescape(m.group(1)))
open(DST, 'w', encoding='utf-8').write(s)
print('written', len(s), 'characters; search description', len(html.unescape(m.group(1))))
