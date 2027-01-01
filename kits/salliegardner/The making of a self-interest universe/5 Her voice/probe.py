import sys, time, inspect, numpy as np
from kokoro_onnx import Kokoro
model, voices = sys.argv[1], sys.argv[2]
k = Kokoro(model, voices)
print('create:', str(inspect.signature(k.create))[:300])
vs = k.get_voices(); print(len(vs), 'voices; women (British):', [v for v in vs if v.startswith('bf_')], '| (American):', [v for v in vs if v.startswith('af_')])
st = k.get_voice_style('bf_emma'); print('a voice style:', type(st).__name__, getattr(st, 'shape', None), getattr(st, 'dtype', None))
txt = "Since then, my leg found the last sticky lap. I tied on one reach inward."
for voice, lang in [('bf_emma', 'en-gb'), (0.5 * k.get_voice_style('bf_emma') + 0.5 * k.get_voice_style('af_heart'), 'en-gb')]:
    t = time.time(); s, sr = k.create(txt, voice=voice, speed=1.0, lang=lang); dt = time.time() - t
    print('made', round(len(s) / sr, 2), 's of sound at', sr, 'Hz in', round(dt, 2), 's; peak', round(float(np.abs(s).max()), 3), '; words a second', round(len(txt.split()) / (len(s) / sr), 2))
