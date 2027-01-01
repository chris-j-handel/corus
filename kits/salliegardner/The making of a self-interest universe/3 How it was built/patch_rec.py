#!/usr/bin/env python3
# v24: her recorded voice. usage: patch_rec.py <v23 file> <out file> [was/now json]
import sys, re, json, os
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from tell_forms import TELL
s = open(sys.argv[1], encoding='utf-8').read(); pairs = []
def rep(old, new, where=None, n=1):
    global s
    c = s.count(old); assert c == n, (c, old[:90]); s = s.replace(old, new)
    if where: pairs.append([where, old, new])
eng = open(os.path.join(here, 'tell_engine2.js'), encoding='utf-8').read().replace('__TELL__', json.dumps([[r[0], [r[1], r[2], r[3], r[4]]] for r in TELL], ensure_ascii=False, separators=(',', ':')))
a, b = "/* Her voice, off until asked for.", "voxLab();voxFill();\n"
i = s.index(a); assert s.count(a) == 1; j = s.index(b, i) + len(b); s = s[:i] + eng + s[j:]
rep("fill:voxFill,next:voxNext,cut:voxCut}", "fill:voxFill,next:voxNext,cut:voxCut,rec:VREC,warm:voxWarm}")
rep("The voice is the device&rsquo;s own. Each English voice the device has is listed below: choose her by ear.",
    "Her voice is a recorded one, made for this film. The device&rsquo;s own English voices are listed with it below: choose her by ear.", 'Lesson 17, Her telling, heard')
rep("A sentence of more than 18 words is said in parts, a short breath between. ", "")
rep("The voice is the device&rsquo;s own: the one chosen in the seventeenth lesson, which this device keeps, else British English and a woman&rsquo;s where the device has one; a voice made as a novelty comes last. The chip&rsquo;s note names the voice in use. With no voice on the device, the chip says none here. ",
    "Her voice is recorded: each sentence she can say was said once by a speech model, Kokoro (Kokoro-82M, open, under the Apache 2.0 licence), in its voices Emma and Heart mixed half and half, with British sounds, at nine tenths of the model&rsquo;s own pace, and the film plays that recording. No person was recorded for the film. Where a recording does not come, the device&rsquo;s own voice says that sentence, a sentence of more than 18 words in parts. "
    "The seventeenth lesson lists the recorded voice with the device&rsquo;s own English voices, and this device keeps the one chosen; of the device&rsquo;s own, British English and a woman&rsquo;s comes first, and a voice made as a novelty last. The chip&rsquo;s note names the voice in use. ", 'Sources, Her voice')
rep("its 23rd version, of 29 December 2026 (UTC). Its rows, its drawing and its 441 nows are as in each version before it; its words, its lessons, its sound and her voice are this version&rsquo;s.",
    "its 24th version, of 29 December 2026 (UTC). Its rows, its drawing and its 441 nows are as in each version before it; its words, its lessons and its sound are as in the 23rd, but for the lines on her voice; her recorded voice is this version&rsquo;s.", 'Sources, Which film this is')
open(sys.argv[2], 'w', encoding='utf-8').write(s)
if len(sys.argv) > 3: json.dump(pairs, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', sys.argv[2], len(s), 'chars;', len(pairs), 'was/now pairs; none-here left:', s.count('none here'))
