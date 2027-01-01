# Her clips laid on the film's own sound at the moments the page started them. The two are summed as a browser sums them, with no change of balance.
#   python3 mix.py <run dir>
import json, subprocess, sys, numpy as np
d = sys.argv[1]; R = json.load(open(d + '/run.json')); rate = R['rate']; fps = R['fps']; n = int(round(R['frames'] / fps * rate)); t0 = R['begin']['t']
snd = np.fromfile(d + '/sound.s16le', dtype='<i2').reshape(-1, 2).astype(np.float32) / 32768.0
if len(snd) < n: snd = np.vstack([snd, np.zeros((n - len(snd), 2), np.float32)])
snd = snd[:n]; vox = np.zeros((n, 2), np.float32)
plays = [c for c in R['clips'] if c[0] == 'play']; ends = {}; cuts = [c for c in R['clips'] if c[0] == 'cut']; nofile = [c for c in R['clips'] if c[0] == 'nofile']
spans = []
for c in plays:
    cid, ms = c[1], c[2]; at = (ms - t0) / 1000.0
    pcm = subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-i', f'/home/claude/orbweb/voice/{cid}.mp3', '-f', 'f32le', '-ac', '2', '-ar', str(rate), '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(pcm, dtype='<f4').reshape(-1, 2); o = int(round(at * rate)); m = min(len(a), n - o)
    if m > 0: vox[o:o + m] += a[:m]
    spans.append((cid, round(at, 3), round(len(a) / rate, 3), m < len(a)))
mix = snd + vox
db = lambda x: round(float(20 * np.log10(max(np.sqrt((x ** 2).mean()), 1e-9))), 1)
voiced = np.zeros(n, bool)
for cid, at, L, _ in spans: voiced[int(at * rate):int((at + L) * rate)] = True
pk = float(np.abs(mix).max())
print('seconds', round(n / rate, 2), '| clips', len(plays), '| cut short by the end', sum(1 for s in spans if s[3]), '| cuts', len(cuts), '| no file', len(nofile))
print('sound: whole', db(snd), 'dBFS, peak', round(float(np.abs(snd).max()), 3), '| while she speaks', db(snd[voiced]), '| while she does not', db(snd[~voiced]))
print('her voice while she speaks', db(vox[voiced]), 'dBFS, peak', round(float(np.abs(vox).max()), 3), '| she speaks for', round(voiced.sum() / rate, 1), 's of', round(n / rate, 1))
print('mix peak', round(pk, 3))
# two clips at once would be a fault of the telling: none may overlap
ov = [(spans[i][0], spans[i + 1][0]) for i in range(len(spans) - 1) if spans[i][1] + spans[i][2] > spans[i + 1][1] + 1e-3]
print('clips that overlap the next:', ov if ov else 'none')
g = min(1.0, 0.97 / pk) if pk > 0 else 1.0
if g < 1: print('the whole mix is turned down by', round(20 * np.log10(g), 2), 'dB to keep its peaks whole')
(np.clip(mix * g, -1, 1) * 32767).astype('<i2').tofile(d + '/mix.s16le')
json.dump({'spans': spans, 'gain': g, 'seconds': n / rate}, open(d + '/mix.json', 'w'))
print('first clips:', spans[:5]); print('last clips:', spans[-4:])
