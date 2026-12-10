"""Épisode 9 — musique et bruitages (calés sur les événements de shots.py)."""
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

def fire(d=2.0):
    return (noise(d, 300, 3000) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 7 * tvec(d)))) * swell(int(d * SR), 0.3) * 0.7).astype(np.float32)

def hammer():
    t = tvec(0.25)
    return ((noise(0.25, 800, 4000) * 0.6 + np.sin(2 * np.pi * 220 * t) * 0.5) * np.exp(-t * 30)).astype(np.float32)

def thunder(d=3.0):
    return (noise(d, 30, 250) * swell(int(d * SR), 0.15) * 2.0).astype(np.float32)

def cues(A):
    TL = A.TL; M = TL.M; P = TL.place; S = TL.SPEECH
    rng = np.random.RandomState(19)
    at = lambda i, fr: P[i] + fr * S[i]
    MINOR = [['D3', 'F3', 'A3', 'D4', 'F4', 'A4'], ['Bb2', 'D3', 'F3', 'Bb3', 'D4', 'F4']]
    # ---------- P01 accroche : chantier joyeux
    A.m(0, pad([hz(n) for n in ['F3', 'C4', 'A4']], M['TITLE'] + 0.6, a=1.2, r=1.0, bright=0.3), 0, 0.2)
    t0 = 0.3
    while t0 < M['TITLE'] - 0.3:
        A.x(t0, hammer(), rng.uniform(-0.5, 0.5), 0.10); t0 += 0.45 + 0.3 * rng.rand()
    A.x(P['n02'], tweet(rng, 3, 3000), 0.4, 0.05)
    A.jingle(M['TITLE'] + 0.15); A.jingle(M['ENDCARD'] + 0.2)
    # ---------- harpe
    A.harp_bed(M['P02'] - 0.2, M['P03'], step=0.6, gain=0.09, chords=MINOR)
    A.harp_bed(M['P03'], M['ENDCARD'] - 0.3, gain=0.12, bright=(M['P08'], M['P10']))
    # ---------- P02 méchanceté, affliction
    A.x(M['P02'] + 1.0, wind(6.0), 0, 0.07)
    A.m(P['n05'], pad([hz(n) for n in ['D3', 'F3', 'A3', 'D4']], 4.0, a=1.0, r=2.5, bright=0.25), 0, 0.24)
    # ---------- P03 grâce
    A.m(P['n06'], pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4', 'C5']], 5.0, a=0.6, r=2.5, bright=0.5), 0, 0.30)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6']): A.m(at('n06', 0.3) + k * 0.12, bell(hz(nn), 2.5), -0.3 + 0.2 * k, 0.10)
    # ---------- P04 la famille
    A.x(M['P04'] + 0.3, pop(500, 1000, 0.15), -0.2, 0.07)
    for k, fr in enumerate([0.55, 0.72, 0.88]): ding_name(A, at('n09', fr) + 0.1, [-0.2, 0.2, 0.5][k])
    # ---------- P05 l'ordre : le plan de l'arche
    A.m(P['n10'] - 0.1, pad([hz(n) for n in GOD_PAD], S['g01'] + 3.0, a=1.5, r=2.5, bright=0.35, vib=1), 0, 0.40)
    for k in range(12): A.m(at('g01', 0.05) + k * 0.13, celesta(hz(PENTA[k % 7]), 0.9), -0.6 + 0.1 * k, 0.05)
    # ---------- P06 la construction
    t0 = M['P06'] + 0.3
    while t0 < M['P07'] - 0.3:
        A.x(t0, hammer(), rng.uniform(-0.6, 0.6), 0.09); t0 += 0.35 + 0.3 * rng.rand()
    for k in range(3): A.m(at('n12', 0.10 + 0.08 * k), celesta(hz(['C6', 'E6', 'G6'][k]), 1.2), 0, 0.08)
    A.m(at('n12', 0.55), bell(hz('A6'), 2.0), 0, 0.08); A.x(at('n12', 0.75), pop(300, 200, 0.25), 0.3, 0.08)
    # ---------- P07 déluge annoncé ; l'alliance
    A.x(at('n13', 0.1), thunder(3.0), 0, 0.10)
    A.m(P['g02'] - 0.2, pad([hz(n) for n in GOD_PAD], S['g02'] + 3.5, a=1.2, r=2.5, bright=0.45, vib=1), 0, 0.42)
    for k in range(8): A.x(at('g02', 0.40) + k * 0.15 + (0.35 if k > 4 else 0), pop(600 + 60 * k, 1200 + 60 * k, 0.12), -0.7 + 0.2 * k, 0.05)
    # ---------- P08 « alliance » : le nœud doré
    A.m(at('n14', 0.1), pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4', 'C5', 'F5']], 4.5, a=0.5, r=2.5, bright=0.55), 0, 0.30)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6', 'A6']): A.m(at('n14', 0.1) + k * 0.3, bell(hz(nn), 2.5), -0.4 + 0.2 * k, 0.10)
    # ---------- P09 les animaux deux par deux
    A.x(at('n15', 0.05) + 1.0, roar(0.8, 150, 1.2), 0.6, 0.10); A.x(at('n15', 0.22) + 1.0, bleat(0.6), 0.6, 0.10)
    for k in range(6): A.x(at('n15', 0.15) + k * 0.4, tweet(rng, 2, 3000), 0.4, 0.04)
    # ---------- P10 tout exécuté
    A.m(at('n16', 0.6), pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4', 'C5']], 4.0, a=0.4, r=2.5, bright=0.5), 0, 0.30)
    for k, nn in enumerate(['C6', 'F6', 'A6', 'C7']): A.m(at('n16', 0.6) + k * 0.12, celesta(hz(nn), 1.5), 0, 0.08)
    # ---------- P11 fin
    ans = M['answer']
    A.refrains()
    for k in range(3): ding_name(A, P['n18'] + 0.9 + 0.3 * k, -0.3 + 0.3 * k)
    A.x(ans + 0.2, thunder(2.0), 0, 0.06)
    for k, n in enumerate(['F5', 'A5', 'C6', 'A5', 'G5', 'F5']): A.m(ans + 0.25 + 0.48 * k, bell(hz(n), 2.0), -0.3 + 0.12 * k, 0.14)
