# Voice exploring: the sounds of a passage as the model is given them, and each woman's voice of the model on the same lines, with how long, how high and how much its pitch moves.
import sys, os, json, time, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
model, voices, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
k = Kokoro(model, voices); sr = 24000
S = ["Since then, my leg found the last sticky lap. I tied on one reach inward.", "And now, more room below my hub: I fold back there, with part-laps.", "Next, where the sticky line comes to the first spiral, I bite the first away."]
ph = [k.tokenizer.phonemize(s, 'en-gb') for s in S]; print('sounds given, British:'); [print('  ', p) for p in ph]
vocab = getattr(k.tokenizer, 'vocab', None) or getattr(k, 'vocab', None) or {}
print('in the model\'s set of sounds:', {c: (c in vocab) for c in 'ʉæɐaeoɔɑɜəɪʊɾːɒʌɛ'})
def f0s(x):
    n = int(.04 * sr); v = []
    for i in range(0, len(x) - n, n // 4):
        w = x[i:i + n]
        if np.sqrt((w * w).mean()) < .03: continue
        w = w - w.mean(); ac = np.correlate(w, w, 'full')[n - 1:]; lo, hi = sr // 420, sr // 90; j = lo + int(np.argmax(ac[lo:hi]))
        if ac[j] > .5 * ac[0]: v.append(sr / j)
    return np.array(v)
rows = []
for name in [v for v in k.get_voices() if v[:2] in ('af', 'bf')]:
    lang = 'en-gb' if name[0] == 'b' else 'en-us'; d = os.path.join(out, name); os.makedirs(d, exist_ok=True); parts = []
    for i, s in enumerate(S):
        p = os.path.join(d, f'{i}.wav')
        if not os.path.exists(p):
            a, _ = k.create(s, voice=name, speed=.95, lang=lang, sentence_pause=.38, clause_pause=.12); sf.write(p, np.asarray(a, dtype=np.float32), sr, subtype='PCM_16')
        parts.append(sf.read(p)[0])
    x = np.concatenate(parts); f = f0s(x); st = 12 * np.log2(f / np.median(f)); q = np.percentile(st, [10, 90])
    e = np.array([np.sqrt((x[i:i + 1200] ** 2).mean()) for i in range(0, len(x) - 1200, 1200)]); e = e[e > .02]
    rows.append((name, len(x) / sr, np.median(f), q[1] - q[0], float(np.std(20 * np.log10(e)))))
print('%-12s %7s %7s %11s %9s' % ('voice', 'secs', 'pitch', 'pitch range', 'loud var'))
for r in sorted(rows, key=lambda r: -r[3]): print('%-12s %7.1f %7.0f %11.1f %9.1f' % r)
