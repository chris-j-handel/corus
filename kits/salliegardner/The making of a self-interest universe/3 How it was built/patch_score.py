#!/usr/bin/env python3
# v25: her passages open on Then; the word since is dissolved; her recorded voice is the centre of Kore and Aoede, said with the score.
# usage: patch_score.py <v24 file> <out file> <was/now json> <least st> <most st> <least words/s> <most words/s>
import sys, json
s = open(sys.argv[1], encoding='utf-8').read(); pairs = []; lo, hi, wl, wh = sys.argv[4:8]
def rep(old, new, where=None, n=1):
    global s
    c = s.count(old); assert c == n, (c, old[:90]); s = s.replace(old, new)
    if where: pairs.append([where, old, new])
rep("kind==='s0'?'Since then, '+voxLow(u.w)", "kind==='s0'?'Then, '+voxLow(u.w)", 'Her telling, the opening word of a passage')
rep("what she did since then: her prior ending", "on Then, what she did: her prior ending")
rep("the things the journey has passed since, at the", "the things the journey has passed after it, at the")
rep("s0: her prior ending, or the first thing since; s: a thing since;", "s0: her prior ending, or the first thing after it; s: a thing after it;")
rep("a thing the journey has passed since her prior ending", "a thing the journey has passed after her prior ending")
rep("// what she did since then", "// what she did, opening on Then")
rep("has passed since it was tied", "has passed after it was tied")
rep("say is a file in voice/, said once by the speech model Kokoro for this film.", "say is a file in voice/, said once by the speech model Kokoro for this film, with the score: how moved she is at each thing sets her delivery.")
rep("Each number tied since the last prime rings at full strength", "Each number tied after the last prime rings at full strength", 'Lesson 13, Ringing on')
rep("It tells what she did since then, from the ending of her passage before; then what she does now; then her two next thens.",
    "It opens on Then: what she did from the ending of her passage before. And now: what she does. Next, and then: her two next thens.", 'Lesson 17, Her telling, heard')
rep("and her voice tells it as I. Her voice is a recorded one, made for this film.",
    "and her voice tells it as I. Her voice moves with her story: brisk and settled at what is done, fuller at the now, lifted at the next, and lifted more at the then. "
    "It is quiet at her first line, at its height where outward becomes inward, at rest where she waits, and quick where something flies in. Her voice is a recorded one, made for this film.", 'Lesson 17, Her telling, heard')
rep("her prior ending, as done (Since then); each thing the journey has passed since, as done;", "her prior ending, as done (Then); each thing the journey has passed after it, as done;", 'Sources, Her voice')
rep("What she did since then is at the most four sentences:", "What is told as done is at the most four sentences:", 'Sources, Her voice')
rep("in its voices Emma and Heart mixed half and half, with British sounds, at nine tenths of the model&rsquo;s own pace, and the film plays that recording.",
    "in the colour of its voices Kore and Aoede mixed half and half, and the film plays that recording. Her delivery follows a score, this film&rsquo;s own reading of her story: for each thing she tells, "
    "how moved she is at it, and how much it is an arrival. What is done is said brisk and settled; the now fuller, with a held breath before an arrival; the next lifted; and the then lifted more. "
    "The score sets how much her pitch moves, how high it sits, her pace, her loudness and that breath. The movement of her pitch is set by moving the model&rsquo;s voice style from its level voices toward its lively ones. "
    f"Measured on the recordings, her pitch moves from {lo} to {hi} semitones across a sentence, and she says from {wl} to {wh} words a second.", 'Sources, Her voice')
rep("its 24th version, of 29 December 2026 (UTC). Its rows, its drawing and its 441 nows are as in each version before it; its words, its lessons and its sound are as in the 23rd, but for the lines on her voice; her recorded voice is this version&rsquo;s.",
    "its 25th version, of 29 December 2026 (UTC). Its rows, its drawing and its 441 nows are as in each version before it; its words, its lessons and its sound are as in the 23rd, but for the lines on her telling and her voice, and for one word of the thirteenth lesson; her recorded voice and its score are this version&rsquo;s.", 'Sources, Which film this is')
import re, html
i = s.index('<script>'); vis = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s[:i])))
print('the word since left: in what a viewer reads', len(re.findall(r'\bsince\b', vis, re.I)), '; in the script', len(re.findall(r'\bsince\b', s[i:], re.I)))
open(sys.argv[2], 'w', encoding='utf-8').write(s); json.dump(pairs, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('written', sys.argv[2], len(s), 'chars;', len(pairs), 'was/now pairs')
