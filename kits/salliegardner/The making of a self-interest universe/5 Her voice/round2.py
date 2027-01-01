# Second round of voices: one passage, each voice naming itself first. usage: round2.py <model> <voices> <out dir>
import sys, os, re, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
model, voices, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True); k = Kokoro(model, voices); sr = 24000
S = ["Since then, my leg found the last sticky lap. I tied on one reach inward.", "And now, more room below my hub: I fold back there, with part-laps.", "Next, where the sticky line comes to the first spiral, I bite the first away."]
def aus(p, full):      # British sounds moved toward Australian ones, within the sounds the model has
    p = p.replace('lˈast', 'lˈ\x05st').replace('wˈɒn', 'wˈɐn')                      # last: the long vowel of bath; one
    p = p.replace('eɪ', '\x01').replace('aɪ', '\x02').replace('aʊ', '\x03').replace('a', 'æ')
    if full: p = p.replace('ɑː', 'ɐː').replace('ʌ', 'ɐ').replace('ɒ', 'ɔ').replace('ɔː', 'oː').replace('ɛ', 'e').replace('eə', 'eː').replace('ɔɪ', 'oɪ')
    return p.replace('\x01', 'æɪ').replace('\x02', 'ɑe').replace('\x03', 'æɔ').replace('\x05', 'ɐː')
V = [("Isabella, with Australian sounds, a little", [["bf_isabella", 1]], "en-gb", 1), ("Isabella, with Australian sounds, more", [["bf_isabella", 1]], "en-gb", 2), ("Lily, with Australian sounds, a little", [["bf_lily", 1]], "en-gb", 1),
     ("Lily", [["bf_lily", 1]], "en-gb", 0), ("Alice", [["bf_alice", 1]], "en-gb", 0), ("Sarah", [["af_sarah", 1]], "en-us", 0), ("Kore", [["af_kore", 1]], "en-us", 0), ("Aoede", [["af_aoede", 1]], "en-us", 0),
     ("Isabella with Lily", [["bf_isabella", .5], ["bf_lily", .5]], "en-gb", 0), ("Isabella with Sarah", [["bf_isabella", .6], ["af_sarah", .4]], "en-gb", 0), ("Isabella with a little Nicole", [["bf_isabella", .82], ["af_nicole", .18]], "en-gb", 0)]
N = ["eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen"]
def tidy(s):
    e = np.abs(s); thr = max(1e-4, e.max() * .012); idx = np.where(e > thr)[0]; s = s[max(0, idx[0] - int(.04 * sr)):idx[-1] + int(.07 * sr)].copy(); f = int(.008 * sr); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
    v = s[np.abs(s) > thr]; s = s * (10 ** (-21 / 20) / float(np.sqrt((v * v).mean()))); return s * min(1.0, 10 ** (-1.5 / 20) / float(np.abs(s).max()))
allp = []; shown = False
for i, (name, voice, lang, au) in enumerate(V):
    style = sum(w * k.get_voice_style(n) for n, w in voice).astype(np.float32); parts = []
    a, _ = k.create(f"Voice {N[i]}: {name}.", voice=style, speed=.95, lang=lang); parts.append(tidy(np.asarray(a, dtype=np.float32)))
    for s in S:
        if au:
            p = aus(k.tokenizer.phonemize(s, 'en-gb'), au == 2)
            if not shown or au == 2 and shown == 1: print(('a little: ' if au == 1 else 'more:     ') + p); shown = au
            a, _ = k.create(p, voice=style, speed=.95, lang='en-gb', is_phonemes=True)
        else: a, _ = k.create(s, voice=style, speed=.95, lang=lang, sentence_pause=.38, clause_pause=.12)
        parts.append(tidy(np.asarray(a, dtype=np.float32)))
    secs = sum(len(x) for x in parts[1:]) / sr; print('voice %-9s %-44s %.1f s' % (N[i], name, secs))
    for x, g in zip(parts, [.5, .55, .5, 1.4]): allp += [x, np.zeros(int(g * sr), dtype=np.float32)]
sf.write(os.path.join(out, 'round2.wav'), np.concatenate(allp), sr, subtype='PCM_16'); print('whole clip %.0f s' % (sum(len(x) for x in allp) / sr))
