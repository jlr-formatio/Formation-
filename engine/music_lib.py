"""Musique et bruitages communs (à partir de l'épisode 17). music.py : `from music_lib import *`, `S = standard(A, ...)`."""
from audio_lib import *

def whoosh(d=1.2, lo=500, hi=3000): return noise(d, lo, hi) * swell(int(d * SR), 0.5)
def wind(d=4.0): return noise(d, 200, 1400) * swell(int(d * SR), 0.5)

def steps(rng, d=4.0, rate=2.6):
    out = np.zeros(int(d * SR), np.float32)
    for k in range(int(d * rate)):
        c = noise(0.08, 300, 2400) * np.exp(-tvec(0.08) * 50) * (0.6 + 0.4 * rng.rand())
        i = int((k + 0.2 * rng.rand()) / rate * SR)
        if i + len(c) < len(out): out[i:i + len(c)] += c
    return out

def crackle(rng, d=3.0):
    out = np.zeros(int(d * SR), np.float32)
    for _ in range(int(d * 30)):
        c = noise(0.03, 1200, 7000) * np.exp(-tvec(0.03) * 140) * (0.3 + 0.7 * rng.rand()); i = int(rng.rand() * (len(out) - len(c))); out[i:i + len(c)] += c
    return (out * swell(len(out), 0.3)).astype(np.float32)

def water(d=1.4): return noise(d, 700, 4500) * swell(int(d * SR), 0.4)

def thud(d=0.5, f=95):
    t = tvec(d); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 14) + noise(d, 60, 300) * np.exp(-t * 25) * 0.5).astype(np.float32)

def baa(d=0.5, f0=320):
    t = tvec(d); f = f0 + 30 * np.sin(2 * np.pi * 18 * t)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 22 * t)) * swell(len(t), 0.25) * 0.5).astype(np.float32)

def growl_camel(d=0.7):
    t = tvec(d); f = 130 + 40 * np.sin(2 * np.pi * 3 * t)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.5 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    return (s * (0.7 + 0.3 * np.sin(2 * np.pi * 27 * t)) * swell(len(t), 0.3) * 0.35).astype(np.float32)

GOD_PAD = ['F3', 'A3', 'C4', 'F4', 'A4', 'C5']

def chime(A, t, notes, pan=0.0, gain=0.08, dt=0.12, inst=bell, d=2.0):
    for k, n in enumerate(notes): A.m(t + dt * k, inst(hz(n), d), pan, gain)

def pops(A, t, n, dt=0.18, f0=500, pan=0.0, gain=0.07):
    for k in range(n): A.x(t + dt * k, pop(f0 + 40 * k, 2 * f0 + 60 * k, 0.15), pan, gain)

def mood_pad(A, t, d, notes=('D3', 'F3', 'A3', 'D4'), gain=0.16, bright=0.25):
    A.m(t, pad([hz(n) for n in notes], d, a=0.6, r=1.5, bright=bright), 0, gain)

def standard(A, quiz_shot, quiz_line, seed=1, bed_silent=()):
    """Accroche, jingles, harpe, voix de Dieu, quiz, question finale. Renvoie (M, P, S, at, rng)."""
    TL = A.TL; M = TL.M; P = TL.place; S = TL.SPEECH
    rng = np.random.RandomState(seed)
    at = lambda i, fr: P[i] + fr * S[i]
    intro = M.get('TITLE', M['P02'])   # depuis l'ép. 18 (24/12) : plus d'écran titre
    A.m(0, pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4']], intro + 0.6, a=1.2, r=1.0, bright=0.4), 0, 0.2)
    chime(A, 0.25, ['C6', 'E6', 'G6'], 0.3, 0.09, inst=celesta, d=1.2)
    if 'TITLE' in M: A.jingle(M['TITLE'] + 0.15)
    A.jingle(M['ENDCARD'] + 0.2)
    A.harp_bed(M['P02'] - 0.2, M[quiz_shot], gain=0.09, silent=bed_silent)
    A.harp_bed(M[quiz_shot], M['ENDCARD'] - 0.3, gain=0.08, step=0.5)
    for i, v, _ in A.EP.LINES:
        if v == 'G':
            A.m(P[i] - 0.2, pad([hz(n) for n in GOD_PAD], S[i] + 2.0, a=1.2, r=2.2, bright=0.35, vib=1), 0, 0.30)
            chime(A, P[i] + 0.15, ['F5', 'A5', 'C6'], 0.2, 0.08, d=2.5)
            A.x(P[i] - 0.5, whoosh(2.0, 400, 3500), 0, 0.05)
    q = quiz_line
    A.x(at(q, 0.25), pop(500, 1300), 0, 0.09)
    chime(A, at(q, 0.6), ['C6', 'E6', 'G6'], 0.1, 0.09, dt=0.1, d=1.8)
    A.x(at(q, 0.78), pop(700, 1600), 0.6, 0.08)
    A.refrains()
    chime(A, M['answer'], ['F5', 'A5', 'C6', 'D6', 'F6'], -0.2, 0.10, dt=0.35, d=3.0)
    return M, P, S, at, rng
