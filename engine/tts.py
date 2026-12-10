"""Synthèse des voix : python3 engine/tts.py episodes/epXX
Narrateur = fr_FR-siwis-medium (féminine douce). Voix de Dieu (ids g..) = fr_FR-tom-medium, plus grave + réverbération.
Serpent de Genèse 3 (voix 'S', ids s..) = fr_FR-siwis-medium plus grave et feutrée, sans réverbération (seulement les paroles du texte)."""
import numpy as np, wave, json, sys, os, re, subprocess, warnings, logging, importlib.util
logging.disable(logging.WARNING); warnings.filterwarnings('ignore')
from piper_tts import PiperVoice, SynthesisConfig
V = os.path.expanduser('~/voices/')
epdir = os.path.abspath(sys.argv[1]); vo = os.path.join(epdir, 'vo'); os.makedirs(vo, exist_ok=True)
spec = importlib.util.spec_from_file_location('l', os.path.join(epdir, 'lines.py')); L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)
def mk(name):
    d = V + 'vits-piper-' + name + '/'
    return PiperVoice.load(d + name + '.onnx', config_path=d + name + '.onnx.json')
voices = {'N': mk('fr_FR-siwis-medium'), 'G': mk('fr_FR-tom-medium')}
voices['S'] = voices['N']
cfg = {'N': SynthesisConfig(length_scale=1.48, noise_scale=0.62, noise_w_scale=0.8), 'G': SynthesisConfig(length_scale=1.42, noise_scale=0.55, noise_w_scale=0.7),
       'S': SynthesisConfig(length_scale=1.38, noise_scale=0.5, noise_w_scale=0.6)}
only = set(sys.argv[2:])
for i, v, t in L.LINES:
    if only and i not in only: continue
    segs = [x for x in re.split(r'(?<=[.!?…])\s+', t) if x.strip()]
    parts = []; sr = 22050
    for k, seg in enumerate(segs):
        for c in voices[v].synthesize(seg, syn_config=cfg[v]):
            sr = c.sample_rate; a = c.audio_float_array.astype(np.float32)
            ii = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, ii[0] - 200):ii[-1] + 600]; parts.append(a)
        if k < len(segs) - 1: parts.append(np.zeros(int((0.62 if seg.endswith('…') else 0.45) * sr), np.float32))
    s = np.concatenate(parts)
    raw = os.path.join(vo, i + '_raw.wav')
    w = wave.open(raw, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(s, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    af = {'N': "highpass=f=70,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=1.5,aresample=48000",
          'G': "aresample=48000,rubberband=pitch=0.88:formant=preserved,highpass=f=60,lowshelf=f=180:g=3,apad=pad_dur=1.2,aecho=0.85:0.7:43|71|109|157|211:0.30|0.22|0.16|0.11|0.07",
          'S': "aresample=48000,rubberband=pitch=0.80:formant=shifted,highpass=f=90,equalizer=f=5500:t=q:w=1.5:g=4,lowpass=f=9000"}[v]
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', af, '-ar', '48000', '-ac', '1', os.path.join(vo, i + '.wav')], check=True)
    print(i, v, flush=True)
d = {}
for i, v, t in L.LINES:
    f = os.path.join(vo, i + '.wav')
    d[i] = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
json.dump(d, open(os.path.join(vo, 'durations.json'), 'w'), indent=1)
print('voix totale', round(sum(d.values()), 1), 's')
