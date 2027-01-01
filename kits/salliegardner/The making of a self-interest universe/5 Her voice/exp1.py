# What can be varied in her delivery: the two halves of a voice's style, a direction from level voices to lively ones, the pace, and an exclamation mark.
import sys, os, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
model, voices, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True); k = Kokoro(model, voices); sr = 24000
st = lambda n: k.get_voice_style(n).astype(np.float32)
lively, level = ['af_kore', 'af_sarah', 'bf_lily', 'bf_alice', 'af_sky'], ['bf_emma', 'af_nicole', 'bf_isabella', 'af_river', 'af_bella']
d = np.mean([st(v) for v in lively], 0) - np.mean([st(v) for v in level], 0)
K, A = st('af_kore'), st('af_aoede'); C = .5 * K + .5 * A
def mix(timbre, pros, beta=0.0):
    s = timbre.copy(); s[..., 128:] = pros[..., 128:] + beta * d[..., 128:]; return s
S = ["And now, at the rim I fold inward. Outward becomes inward.", "Next, something flies in, and it sticks.", "I am head down, feet on the radii, waiting. The web is my sense of touch."]
V = {'centre': (mix(C, C), 1.0, S), 'kore': (K, 1.0, S), 'aoede': (A, 1.0, S), 'koreTimbre_aoedeProsody': (mix(K, A), 1.0, S), 'aoedeTimbre_koreProsody': (mix(A, K), 1.0, S),
     'lift_-1.0': (mix(C, C, -1.0), 1.0, S), 'lift_-0.5': (mix(C, C, -.5), 1.0, S), 'lift_+0.5': (mix(C, C, .5), 1.0, S), 'lift_+1.0': (mix(C, C, 1.0), 1.0, S), 'lift_+1.5': (mix(C, C, 1.5), 1.0, S), 'lift_+2.0': (mix(C, C, 2.0), 1.0, S),
     'firstHalfMoved_+1.0': (C + np.concatenate([d[..., :128], 0 * d[..., 128:]], -1), 1.0, S),
     'exclaim': (mix(C, C), 1.0, [s.replace('inward.', 'inward!').replace('sticks.', 'sticks!').replace('touch.', 'touch!') for s in S]), 'pace_0.88': (mix(C, C), .88, S), 'pace_1.10': (mix(C, C), 1.10, S)}
man = {}
for name, (style, speed, sents) in V.items():
    for i, s in enumerate(sents):
        a, _ = k.create(s, voice=style.astype(np.float32), speed=speed, lang='en-us', sentence_pause=.38, clause_pause=.12); p = os.path.join(out, f'{name}_{i}.wav'); sf.write(p, np.asarray(a, dtype=np.float32), sr, subtype='PCM_16'); man[f'{name}_{i}'] = {'path': p, 'words': len(s.split())}
json.dump(man, open(os.path.join(out, 'manifest.json'), 'w')); print(len(man), 'clips; style shape', K.shape, '; size of the lively-minus-level direction against a voice\'s own style, second half:', round(float(np.linalg.norm(d[60, 0, 128:]) / np.linalg.norm(C[60, 0, 128:])), 2))
