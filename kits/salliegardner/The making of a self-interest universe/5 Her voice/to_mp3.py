# Turns her recorded sentences into the film's voice files. usage: to_mp3.py <wav dir> <out dir> <dur.json>
import sys, os, json, subprocess, soundfile as sf
src, out, durf = sys.argv[1:4]; os.makedirs(out, exist_ok=True); dur = {}; total = 0.0; size = 0
for f in sorted(os.listdir(src)):
    if not f.endswith('.wav'): continue
    cid = f[:-4]; info = sf.info(os.path.join(src, f)); dur[cid] = round(info.frames / info.samplerate * 1000); total += info.frames / info.samplerate
    dst = os.path.join(out, cid + '.mp3')
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', os.path.join(src, f), '-c:a', 'libmp3lame', '-b:a', '56k', '-ar', '24000', '-ac', '1', dst + '.tmp.mp3'], check=True); os.replace(dst + '.tmp.mp3', dst); size += os.path.getsize(dst)
subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', '0.25', '-c:a', 'libmp3lame', '-b:a', '56k', os.path.join(out, 'hush.mp3')], check=True)
json.dump(dur, open(durf, 'w')); ds = sorted(dur.values())
print(len(dur), 'sentences;', round(total / 60, 1), 'minutes of her voice;', round(size / 1e6, 2), 'MB; shortest', ds[0] / 1000, 's, longest', ds[-1] / 1000, 's')
