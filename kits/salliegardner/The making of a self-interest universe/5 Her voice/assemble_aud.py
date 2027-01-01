import sys, json, numpy as np, soundfile as sf
names = json.load(open('aud_names.json')); sr = 24000; out = []; rows = []
def f0(x):
    n = int(.04 * sr); vals = []
    for i in range(0, len(x) - n, n // 2):
        w = x[i:i + n]
        if np.sqrt((w * w).mean()) < .03: continue
        w = w - w.mean(); ac = np.correlate(w, w, 'full')[n - 1:]; lo, hi = sr // 400, sr // 90; j = lo + int(np.argmax(ac[lo:hi]))
        if ac[j] > .45 * ac[0]: vals.append(sr / j)
    return float(np.median(vals)) if vals else float('nan')
for i, name in enumerate(names, 1):
    parts = [sf.read(f'out/aud_{i}/{j}.wav')[0] for j in range(5)]; gaps = [.6, .58, .54, .4, 1.5]; body = np.concatenate(parts[1:])
    for p, g in zip(parts, gaps): out += [p, np.zeros(int(g * sr))]
    rows.append((i, name, round(sum(len(p) for p in parts[1:]) / sr, 1), round(f0(body)), round(float(np.abs(body).max()), 2)))
sf.write('out/audition.wav', np.concatenate(out), sr, subtype='PCM_16')
for r in rows: print('voice %d %-20s passage %.1f s  pitch about %d Hz  peak %.2f' % r)
print('whole clip', round(sum(len(p) for p in out) / sr, 1), 's')
