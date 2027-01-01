# Says texts with the Kokoro speech model. usage: synth.py <model> <voices> <job.json> <out dir>
# job: {"voice": [[name, weight], ...], "lang": "en-gb", "speed": 0.9, "clips": {id: text}}; writes <out>/<id>.wav (24 kHz, mono), skipping those there
import sys, os, json, time, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
model, voices, jobf, out = sys.argv[1:5]; budget = float(sys.argv[5]) if len(sys.argv) > 5 else 1e9
job = json.load(open(jobf, encoding='utf-8')); os.makedirs(out, exist_ok=True)
k = Kokoro(model, voices); style = sum(w * k.get_voice_style(n) for n, w in job['voice']).astype(np.float32)
def tidy(s, sr, lead=.04, tail=.07):
    e = np.abs(s); thr = max(1e-4, e.max() * .012); idx = np.where(e > thr)[0]
    if len(idx): s = s[max(0, idx[0] - int(lead * sr)):min(len(s), idx[-1] + int(tail * sr))]
    f = int(.008 * sr); s = s.copy(); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
    v = s[np.abs(s) > thr]; rms = float(np.sqrt((v * v).mean())) if len(v) else 1e-3
    s = s * (10 ** (-21 / 20) / rms); pk = float(np.abs(s).max())
    return s * min(1.0, 10 ** (-1.5 / 20) / pk)
t0 = time.time(); made = 0; secs = 0.0; left = 0
for cid, txt in job['clips'].items():
    p = os.path.join(out, cid + '.wav')
    if os.path.exists(p): continue
    if time.time() - t0 > budget: left += 1; continue
    s, sr = k.create(txt, voice=style, speed=job.get('speed', 1.0), lang=job.get('lang', 'en-us'), sentence_pause=job.get('sentence_pause', .38), clause_pause=job.get('clause_pause', .12))
    s = tidy(np.asarray(s, dtype=np.float32), sr); sf.write(p + '.part.wav', s, sr, subtype='PCM_16'); os.replace(p + '.part.wav', p); made += 1; secs += len(s) / sr
print(json.dumps({'made': made, 'sound_s': round(secs, 1), 'took_s': round(time.time() - t0, 1), 'left': left}))
