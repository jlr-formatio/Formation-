"""Épisode 4 — musique et bruitages (calés sur les événements de shots.py)."""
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

def cues(A):
    TL = A.TL; M = TL.M; P = TL.place; S = TL.SPEECH
    rng = np.random.RandomState(14)
    at = lambda i, fr: P[i] + fr * S[i]
    # ---------- P01 accroche : jardin, fleuve, deux arbres
    A.m(0, pad([hz(n) for n in ['F3', 'C4', 'A4']], M['TITLE'] + 0.6, a=1.2, r=1.0, bright=0.3), 0, 0.2)
    A.x(0.2, river(M['TITLE']), 0, 0.03)
    A.x(at('n01', 0.25), whoosh(1.4, 2000, 8000), 0, 0.05)
    for k, nn in enumerate(['F5', 'A5', 'C6']): A.m(at('n01', 0.70) + k * 0.1, celesta(hz(nn), 1.5), -0.5, 0.12)
    for k, nn in enumerate(['D5', 'F5', 'A5']): A.m(at('n01', 0.84) + k * 0.1, celesta(hz(nn), 1.5), 0.5, 0.12)
    A.x(P['n02'] + 0.1, tweet(rng, 2, 3000), 0.3, 0.05)
    A.jingle(M['TITLE'] + 0.15); A.jingle(M['ENDCARD'] + 0.2)
    # ---------- harpe : discrète sur la terre nue, pleine dans le jardin
    A.harp_bed(M['P02'] - 0.2, M['P06'], step=0.55, gain=0.10, chords=[['D3', 'F3', 'A3', 'D4', 'F4', 'A4'], ['Bb2', 'D3', 'F3', 'Bb3', 'D4', 'F4']])
    A.harp_bed(M['P06'], M['ENDCARD'] - 0.3, bright=(M['P06'], M['P09']))
    # ---------- P02 terre nue, vent, tourbillon
    A.x(M['P02'] + 0.5, wind(6.0), -0.3, 0.07); A.x(M['P02'] + 6.0, wind(6.0), 0.3, 0.06)
    for k, fr in enumerate([0.12, 0.20, 0.28]): A.x(at('n04', fr), pop(420, 260, 0.2), [-0.4, 0, 0.4][k], 0.08)
    A.x(at('n04', 0.55), whoosh(3.0, 300, 2500), -0.5, 0.08)
    # ---------- P03 vapeur
    A.x(at('n05', 0.1), noise(5.0, 3000, 9000) * swell(int(5.0 * SR), 0.4), 0, 0.04)
    for k in range(12): A.x(at('n05', 0.5) + k * 0.22, celesta(hz(PENTA[rng.randint(7)]), 0.8), rng.uniform(-0.7, 0.7), 0.04)
    # ---------- P04 la poussière se rassemble
    A.m(P['n06'] - 0.2, pad([hz(n) for n in GOD_PAD], 9.0, a=1.8, r=2.5, bright=0.35, vib=1), 0, 0.36)
    A.x(at('n06', 0.15), whoosh(3.0, 200, 1500), 0, 0.09)
    # ---------- P05 le souffle de vie
    A.m(P['n07'] - 0.1, pad([hz(n) for n in GOD_PAD], 7.0, a=1.5, r=2.5, bright=0.35, vib=1), 0, 0.34)
    A.x(at('n07', 0.25), noise(2.2, 1500, 8000) * swell(int(2.2 * SR), 0.6), -0.4, 0.09)
    tl = at('n07', 0.70)
    A.m(tl - 0.1, pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4', 'C5', 'F5']], 4.0, a=0.3, r=2.4, bright=0.55), 0, 0.34)
    for k, nn in enumerate(['F4', 'A4', 'C5', 'F5', 'A5', 'C6', 'F6']): A.m(tl + k * 0.08, harp(hz(nn), 2.4), -0.3 + 0.1 * k, 0.15)
    A.m(at('n07', 0.85), bell(hz('A6'), 2.5), 0, 0.12)
    # ---------- P06 le jardin pousse
    for k in range(10): A.x(at('n09', 0.10) + k * 0.35, pop(500 + 40 * k, 1100 + 40 * k, 0.15), -0.7 + 0.15 * k, 0.07)
    for k, nn in enumerate(['C5', 'F5', 'A5', 'C6']): A.m(at('n09', 0.72) + k * 0.12, harp(hz(nn), 1.8), 0, 0.12)
    A.x(M['P06'] + 0.5, tweet(rng, 3, 2800), 0.4, 0.05)
    # ---------- P07 cueillir, goûter
    tp = at('n10', 0.70)
    A.x(tp, pop(900, 500, 0.15), 0.3, 0.10); A.x(tp + 1.6, noise(0.12, 1500, 6000), 0, 0.10)
    for k in range(6): A.x(at('n10', 0.5) + k * 0.12, celesta(hz(PENTA[k]), 1.0), -0.5 + 0.2 * k, 0.05)
    # ---------- P08 les deux arbres
    for k, nn in enumerate(['C6', 'F6', 'A6']): A.m(at('n11', 0.30) + k * 0.1, bell(hz(nn), 2.5), -0.5, 0.10)
    for k, nn in enumerate(['A5', 'D6', 'F6']): A.m(at('n11', 0.62) + k * 0.1, bell(hz(nn), 2.5), 0.5, 0.10)
    # ---------- P09 le fleuve et ses quatre bras
    A.x(M['P09'], river(TL.SPEECH['n12'] + TL.SPEECH['n13'] + 2.5), 0, 0.05)
    for k, fr in enumerate([0.02, 0.50, 0.66, 0.86]): A.m(at('n13', fr), bell(hz(['F5', 'A5', 'C6', 'F6'][k]), 2.0), -0.45 + 0.3 * k, 0.12)
    for k in range(8): A.x(at('n13', 0.02) + 0.4 + k * 0.1, celesta(hz(PENTA[(k * 2) % 7]), 0.9), -0.5, 0.05)
    # ---------- P10 arroser, protéger
    tw = at('n14', 0.55)
    for k in range(14): A.x(tw + k * 0.25, pop(1400, 900, 0.06), rng.uniform(-0.3, 0.3), 0.04)
    for k in range(5): A.x(tw + 0.3 + k * 0.35 + 0.6, pop(600 + 60 * k, 1200 + 60 * k, 0.14), -0.4 + 0.2 * k, 0.06)
    A.x(at('n15', 0.5), noise(1.5, 300, 1500) * swell(int(1.5 * SR), 0.4), 0.5, 0.05)
    A.x(at('n15', 0.70) + 1.0, tweet(rng, 2, 3200), 0.5, 0.05)
    # ---------- P11 l'ordre de l'Éternel Dieu
    A.m(P['n16'] - 0.1, pad([hz(n) for n in GOD_PAD], S['g01'] + 3.5, a=1.6, r=2.5, bright=0.35, vib=1), 0, 0.40)
    for k in range(10): A.x(at('g01', 0.05) + 0.2 + k * 0.1, celesta(hz(PENTA[k % 7]), 0.9), rng.uniform(-0.7, 0.7), 0.04)
    A.m(at('g01', 0.40), bell(hz('D5'), 3.0), 0.4, 0.10)
    A.m(at('g01', 0.82), pad([hz(n) for n in ['D3', 'A3', 'D4']], 3.5, a=0.8, r=2.0, bright=0.25), 0, 0.20)
    # ---------- P12 sauf un seul ; l'homme est seul
    for k in range(4): A.m(at('n17', 0.05) + k * 0.25, celesta(hz(['C6', 'D6', 'F6', 'A6'][k]), 1.2), -0.6 + 0.4 * k, 0.08)
    A.m(P['n18'] - 0.1, pad([hz(n) for n in ['D3', 'F3', 'A3', 'D4']], 5.0, a=1.0, r=2.5, bright=0.25), 0, 0.18)
    for k in range(2): A.x(P['n18'] + 0.6 + k * 1.0, tweet(rng, 2, 2800), -0.5 + k, 0.05)
    # ---------- P13 fin
    for t0 in (P['n19'] + 0.4, M['answer'] + 0.5): A.x(t0, pop(350, 800, 0.2), -0.4, 0.06)
    ans = M['answer']
    A.refrains()
    for k, n in enumerate(['F5', 'A5', 'C6', 'A5', 'G5', 'F5']): A.m(ans + 0.25 + 0.48 * k, bell(hz(n), 2.0), -0.3 + 0.12 * k, 0.16)
