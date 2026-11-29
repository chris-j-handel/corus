#!/usr/bin/env python3
"""A sweep of a set's living files for a word of a coming again, a returning or a going back.
It sizes a pass and decides nothing: a place saying it of a thing of nature is weighed by a session, one place at a time.

usage: python3 -I a_coming_again_swept_in_the_living_files.py SET            the number of places, a living file a line
       python3 -I a_coming_again_swept_in_the_living_files.py SET TITLE      the places of one living file, by its title's words
       python3 -I a_coming_again_swept_in_the_living_files.py SET --lay      one droplet laid at the head of the gathering file
                                                                             of each living file with a place; laid already, passed over
SET is a copy of the next version, its living files at its root and its gathering files in gathering-value."""
import sys, re, os, glob
RX = re.compile(r"\b(again|returns?|returning|returned|comes? back|coming back|goes? back|going back|went back|recurs?|recurring|repeats?|repeating|repeated|a second time|once more|re-?enters?|re-?entering)\b", re.I)
def living_of(root):
    out = {}
    for g in sorted(glob.glob(os.path.join(root, 'gathering-value', '*.md'))):
        title = os.path.basename(g)[:-3]
        c = [f for f in glob.glob(os.path.join(root, '*.md')) if re.fullmatch(r'(Exhibit_[A-Z-]+_)?' + re.escape(title) + r'_v\d+\w*\.md', os.path.basename(f))]
        if len(c) == 1: out[title] = (c[0], g)
    return out
def places(path):
    return [(i, m.group(0), l[max(0, m.start() - 90):m.end() + 70].strip()) for i, l in enumerate(open(path, encoding='utf-8'), 1) for m in RX.finditer(l)]
DROPLET = ('- **Possible incohering** · Nothing comes again in nature, and no going back is possibly existing: a thing at a form it had is at a next, '
           'a later moment, its prior as it was. This file says a coming again, a returning or a going back at {n} {pl}, by a sweep of its words. '
           'The places are weighed one at a time: a place saying it of a thing of nature is said as a next, and no place is moved by the sweep.')
NUMBERS = ' The one of its parts\' titles saying it: "Seventeen primes, two to fifty-nine, and returning from sixty-one".'
MARK = 'Nothing comes again in nature, and no going back is possibly existing'
def main():
    root = sys.argv[1]; L = living_of(root)
    if len(sys.argv) == 2:
        tot = 0
        for t, (lv, g) in sorted(L.items(), key=lambda kv: -len(places(kv[1][0]))):
            n = len(places(lv)); tot += n; print(f"{n:5}  {t}")
        print(f"{tot:5}  in {sum(1 for t in L if places(L[t][0]))} of {len(L)} living files with a gathering file")
    elif sys.argv[2] == '--lay':
        laid = 0
        for t, (lv, g) in sorted(L.items()):
            n = len(places(lv))
            if not n: continue
            T = open(g, encoding='utf-8').read().split('\n')
            if any(MARK in l for l in T): continue
            h = [i for i, l in enumerate(T) if l.startswith('## Head')]
            if len(h) != 1: print('no one head:', t); continue
            nx = next(i for i in range(h[0] + 1, len(T) + 1) if i == len(T) or T[i].startswith('## ') or T[i].startswith('### '))
            at = nx
            while at > h[0] + 1 and not T[at - 1].strip(): at -= 1
            note = DROPLET.format(n=n, pl='place' if n == 1 else 'places') + (NUMBERS if t == 'Natural_Numbers' else '')
            T[at:at] = [note]; open(g, 'w', encoding='utf-8').write('\n'.join(T)); laid += 1
        print(laid, 'droplets laid')
    else:
        t = sys.argv[2]
        for i, w, c in places(L[t][0]): print(f"{i}: [{w}] …{c}…")
if __name__ == '__main__': main()
