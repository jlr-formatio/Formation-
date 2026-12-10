"""Épisode 6 — musique et bruitages (calés sur les événements de shots.py)."""
from audio_lib import *

def chirp(f0=2600, f1=3900, d=0.11):
    t = tvec(d); f = f0 + (f1 - f0) * np.sin(np.pi * t / d)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 0.6 * 0.6).astype(np.float32)

def tweet(rng, n=3, base=2600):
    parts = []
    for k in range(n):
        b = base * (1 + 0.12 * rng.rand())
        parts.append(chirp(b, b * 1.45, 0.07 + 0.05 * rng.rand())); parts.append(np.zeros(int(0.045 * SR), np.float32))
    return np.concatenate(parts)

def whoosh(d=1.2, lo=500, hi=3000):
    return noise(d, lo, hi) * swell(int(d * SR), 0.5)

def wind(d=4.0):
    return noise(d, 200, 1400) * swell(int(d * SR), 0.5)

def river(d):
    return noise(d, 800, 5000) * 0.6

PENTA = ['C6', 'D6', 'F6', 'G6', 'A6', 'C7', 'D7']
GOD_PAD = ['F3', 'A3', 'C4', 'F4', 'A4', 'C5']

def roar(d=1.0, f0=130, soft=1.0):
    t = tvec(d); f = f0 * (1 + 0.25 * np.sin(np.pi * t / d)) * soft
    ph = 2 * np.pi * np.cumsum(f) / SR
    tone = (np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.35 * np.sin(3 * ph)) * (0.7 + 0.3 * np.sin(2 * np.pi * 22 * t))
    return ((tone * 0.35 + noise(d, 150, 1500) * 0.8) * swell(len(t), 0.3) * 0.7).astype(np.float32)

def bleat(d=0.7, f0=450):
    t = tvec(d); f = f0 * (1 + 0.06 * np.sin(2 * np.pi * 7.5 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = sum((1 / k) * np.sin(k * ph) for k in range(1, 7))
    s = sosfilt(butter(2, [500, 2600], btype='band', fs=SR, output='sos'), s)
    return (s * swell(len(t), 0.15) * 0.9).astype(np.float32)

def ding_name(A, t0, pan=0.0):
    for k, nn in enumerate(['C6', 'G6']): A.m(t0 + k * 0.09, celesta(hz(nn), 1.2), pan, 0.10)

def hiss(d=0.8):
    return (noise(d, 4000, 9000) * swell(int(d * SR), 0.3) * 0.8).astype(np.float32)

def cues(A):
    TL = A.TL; M = TL.M; P = TL.place; S = TL.SPEECH
    rng = np.random.RandomState(16)
    at = lambda i, fr: P[i] + fr * S[i]
    MINOR = [['D3', 'F3', 'A3', 'D4', 'F4', 'A4'], ['Bb2', 'D3', 'F3', 'Bb3', 'D4', 'F4'], ['G2', 'Bb2', 'D3', 'G3', 'Bb3', 'D4'], ['A2', 'C#3', 'E3', 'A3', 'C#4', 'E4']]
    # ---------- P01 accroche
    A.m(0, pad([hz(n) for n in ['D3', 'A3', 'F4']], M['TITLE'] + 0.6, a=1.2, r=1.0, bright=0.3), 0, 0.2)
    A.x(at('n01', 0.05), hiss(0.9), 0.4, 0.07); A.x(P['n02'] + 0.3, hiss(0.5), 0.4, 0.06)
    for k, nn in enumerate(['A5', 'C6', 'E6']): A.m(at('n01', 0.28) + k * 0.1, celesta(hz(nn), 1.5), 0.4, 0.10)
    A.jingle(M['TITLE'] + 0.15); A.jingle(M['ENDCARD'] + 0.2)
    # ---------- harpe : majeure dans le jardin, mineure après la désobéissance
    A.harp_bed(M['P02'] - 0.2, M['P07'], gain=0.12)
    A.harp_bed(M['P07'], M['P09'], step=0.55, gain=0.10, chords=MINOR[:2])
    A.harp_bed(M['P09'], M['ENDCARD'] - 0.3, step=0.6, gain=0.10, chords=MINOR, silent=[(M['P12'] - 0.5, M['P12'] + 0.8)])
    # ---------- P02 le plus rusé
    A.x(M['P02'] + 0.5, noise(3.0, 2500, 7000) * swell(int(3.0 * SR), 0.5), -0.3, 0.04)
    A.x(at('n04', 0.55), pop(700, 1200, 0.12), 0.2, 0.08); A.x(at('n04', 0.6), celesta(hz('E6'), 1.0), 0.2, 0.08)
    # ---------- P03 / P06 le serpent parle
    for sid in ('s01', 's02'):
        A.m(P[sid] - 0.2, pad([hz(n) for n in ['D3', 'Ab3', 'D4']], S[sid] + 1.5, a=0.8, r=1.5, bright=0.2), 0.3, 0.16)
        A.x(P[sid] - 0.3, hiss(0.6), 0.4, 0.05)
    # ---------- P04 tous les arbres, sauf un
    for k in range(4): A.m(at('n06', 0.45) + k * 0.25, celesta(hz(['C6', 'D6', 'F6', 'A6'][k]), 1.2), -0.6 + 0.4 * k, 0.09)
    A.m(P['n06'], pad([hz(n) for n in ['F3', 'C4', 'A4']], 5.0, a=1.0, r=2.0, bright=0.35), 0, 0.18)
    # ---------- P06 « comme des dieux » : le fruit scintille
    for k in range(10): A.x(at('s02', 0.55) + k * 0.15, celesta(hz(['A5', 'C6', 'E6', 'A6'][k % 4]), 0.9), 0.3, 0.04)
    # ---------- P07 attention
    A.m(P['n10'] - 0.1, pad([hz(n) for n in ['D3', 'Ab3', 'D4', 'F4']], 4.5, a=0.3, r=2.0, bright=0.3), 0, 0.26)
    for k in range(3): A.x(P['n10'] + 0.3 + k * 0.6, bell(hz('D5'), 1.5), 0, 0.07)
    # ---------- P08 trois scintillements
    for k, fr in enumerate([0.20, 0.45, 0.80]): A.m(at('n11', fr), celesta(hz(['A5', 'C6', 'E6'][k]), 1.5), 0.3, 0.10)
    # ---------- P09 le fruit
    for fr in (0.08, 0.55): A.x(at('n12', fr), pop(900, 500, 0.15), 0.3, 0.09)
    for fr in (0.25, 0.85): A.x(at('n12', fr), noise(0.12, 1500, 6000), 0, 0.10)
    A.m(at('n12', 0.85) + 0.2, pad([hz(n) for n in ['D3', 'F3', 'Ab3', 'D4']], 4.0, a=0.4, r=2.5, bright=0.2), 0, 0.24)
    # ---------- P10 honte, feuilles
    for k in range(6): A.x(at('n13', 0.55) + k * 0.3, noise(0.25, 800, 4000) * swell(int(0.25 * SR), 0.5), -0.4 + 0.15 * k, 0.06)
    A.x(at('n13', 0.2), hiss(0.8), 0.6, 0.05)
    # ---------- P11 vent du soir
    A.x(M['P11'] + 0.2, wind(6.0), 0, 0.07)
    A.m(P['n14'], pad([hz(n) for n in ['D3', 'A3', 'D4', 'F4']], 5.0, a=1.0, r=2.5, bright=0.25), 0, 0.22)
    # ---------- P12 fin
    A.x(P['n16'] + 0.4, hiss(0.5), 0.2, 0.05)
    ans = M['answer']
    A.refrains()
    for k in range(4): A.m(ans + 0.1 + k * 0.2, celesta(hz(['C6', 'D6', 'F6', 'A6'][k]), 1.2), -0.6 + 0.4 * k, 0.08)
    for k, n in enumerate(['F5', 'A5', 'C6', 'A5', 'G5', 'F5']): A.m(ans + 0.25 + 0.48 * k, bell(hz(n), 2.0), -0.3 + 0.12 * k, 0.14)
