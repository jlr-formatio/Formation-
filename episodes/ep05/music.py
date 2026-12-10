"""Épisode 5 — musique et bruitages (calés sur les événements de shots.py)."""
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

def cues(A):
    TL = A.TL; M = TL.M; P = TL.place; S = TL.SPEECH
    rng = np.random.RandomState(15)
    at = lambda i, fr: P[i] + fr * S[i]
    # ---------- P01 accroche : les animaux et leurs noms
    A.m(0, pad([hz(n) for n in ['F3', 'C4', 'A4']], M['TITLE'] + 0.6, a=1.2, r=1.0, bright=0.3), 0, 0.2)
    tl_, tm_, to_ = at('n01', 0.05), at('n01', 0.22), at('n01', 0.40)
    A.x(tl_ + 0.2, roar(0.8, 150, 1.2), 0.5, 0.18); A.x(tm_ + 0.1, bleat(0.6), -0.5, 0.14); A.x(to_ + 0.6, tweet(rng, 3, 3000), 0.3, 0.06)
    for t0, pan in [(tl_ + 0.4, 0.5), (tm_ + 0.4, -0.5), (to_ + 1.0, 0.3)]: ding_name(A, t0, pan)
    A.x(P['n02'] + 0.4, pop(500, 900, 0.2), 0.4, 0.06)
    A.m(P['n02'] + 0.2, pad([hz(n) for n in ['D3', 'F3', 'A3']], 3.0, a=0.8, r=1.5, bright=0.25), 0, 0.14)
    A.jingle(M['TITLE'] + 0.15); A.jingle(M['ENDCARD'] + 0.2)
    # ---------- harpe
    A.harp_bed(M['P02'] - 0.2, M['P07'], bright=(M['P04'], M['P06']))
    A.harp_bed(M['P07'], M['P09'], step=0.6, gain=0.09, chords=[['D3', 'F3', 'A3', 'D4', 'F4', 'A4'], ['Bb2', 'D3', 'F3', 'Bb3', 'D4', 'F4']])
    A.harp_bed(M['P09'], M['ENDCARD'] - 0.3, bright=(M['P09'], M['P10']))
    # ---------- P02 parole
    A.m(P['n04'] - 0.1, pad([hz(n) for n in GOD_PAD], S['g01'] + 3.5, a=1.6, r=2.5, bright=0.35, vib=1), 0, 0.40)
    A.x(M['P02'] + 0.4, river(6.0), 0, 0.03)
    # ---------- P03 aide = soutien
    A.m(at('n05', 0.6), pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4', 'C5']], 4.0, a=0.6, r=2.0, bright=0.45), 0, 0.22)
    for k in range(6): A.x(at('n05', 0.6) + k * 0.12, celesta(hz(PENTA[k]), 1.0), -0.5 + 0.2 * k, 0.05)
    # ---------- P04 les animaux formés et amenés
    A.m(P['n06'] - 0.1, pad([hz(n) for n in GOD_PAD], 6.0, a=1.2, r=2.5, bright=0.35), 0, 0.26)
    for k, fr in enumerate([0.10, 0.20, 0.30, 0.40]): A.x(at('n06', fr), pop(250, 700, 0.25), 0.5, 0.10)
    A.x(at('n06', 0.30) + 0.3, roar(0.8, 150, 1.2), 0.6, 0.10); A.x(at('n06', 0.10) + 0.3, bleat(0.6), 0.5, 0.10)
    A.x(at('n06', 0.5), tweet(rng, 4, 3000), 0.3, 0.06)
    # ---------- P05 les noms
    for k, fr in enumerate([0.42, 0.62, 0.88]): ding_name(A, at('n07', fr) + 0.3, [0.5, 0.4, -0.5][k])
    A.x(at('n07', 0.42) + 0.4, bleat(0.6), 0.5, 0.12); A.x(at('n07', 0.62) + 0.2, tweet(rng, 2, 3200), 0.4, 0.06); A.x(at('n07', 0.88) + 0.2, roar(0.8, 150, 1.2), -0.5, 0.10)
    # ---------- P06 seul
    A.m(P['n08'], pad([hz(n) for n in ['D3', 'F3', 'A3', 'D4']], 5.0, a=1.0, r=2.5, bright=0.25), 0, 0.20)
    for k in range(6): A.x(M['P06'] + 0.4 + k * 0.6, pop(300, 200, 0.12), 0.4, 0.04)
    # ---------- P07 sommeil
    A.m(P['n09'] - 0.1, pad([hz(n) for n in ['F3', 'A3', 'C4', 'E4']], 9.0, a=2.0, r=3.0, bright=0.25), 0, 0.26)
    for k, nn in enumerate(['C6', 'A5', 'F5', 'C5']): A.m(at('n09', 0.55) + k * 0.4, celesta(hz(nn), 2.0), 0, 0.10)
    A.x(P['n10'], noise(4.0, 3000, 9000) * swell(int(4.0 * SR), 0.5), 0, 0.04)
    A.m(at('n10', 0.85), bell(hz('F6'), 2.5), 0.2, 0.10)
    # ---------- P08 la femme
    tf = at('n11', 0.15)
    A.m(tf - 0.2, pad([hz(n) for n in GOD_PAD], 7.0, a=1.0, r=2.5, bright=0.4, vib=1), 0, 0.32)
    for k, nn in enumerate(['F4', 'A4', 'C5', 'F5', 'A5', 'C6', 'F6']): A.m(tf + k * 0.08, harp(hz(nn), 2.4), 0.4, 0.14)
    A.x(tf - 0.3, whoosh(1.6, 1500, 7000), 0.4, 0.05); A.m(tf + 0.9, bell(hz('A6'), 2.5), 0.4, 0.10)
    # ---------- P09 « os de mes os »
    A.m(P['n13'], pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4', 'C5', 'F5']], 5.0, a=0.5, r=2.5, bright=0.55), 0, 0.30)
    for k in range(7): A.x(at('n13', 0.1) + k * 0.25, pop(600 + 50 * k, 1300 + 50 * k, 0.14), -0.6 + 0.2 * k, 0.06)
    A.x(at('n13', 0.2), tweet(rng, 3, 3000), 0.3, 0.05)
    # ---------- P10 une seule chair
    A.m(at('n14', 0.75), pad([hz(n) for n in ['F3', 'A3', 'C4', 'F4', 'A4']], 5.0, a=0.8, r=2.5, bright=0.45), 0, 0.24)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6']): A.m(P['n15'] + k * 0.3, bell(hz(nn), 2.5), -0.4 + 0.25 * k, 0.10)
    # ---------- P11 quelqu'un de rusé…
    A.m(P['n17'], pad([hz(n) for n in ['D3', 'Ab3', 'D4']], 4.0, a=0.6, r=2.0, bright=0.2), 0, 0.20)
    A.x(at('n17', 0.3), noise(2.5, 2500, 7000) * swell(int(2.5 * SR), 0.4), 0.5, 0.06)
    # ---------- P12 fin
    A.x(P['n18'] + 0.6, roar(0.8, 150, 1.2), 0.5, 0.08)
    for k in range(3): ding_name(A, P['n19'] + 0.6 + 0.3 * k, [-0.5, 0.5, 0][k])
    ans = M['answer']
    A.refrains()
    for k, n in enumerate(['F5', 'A5', 'C6', 'A5', 'G5', 'F5']): A.m(ans + 0.25 + 0.48 * k, bell(hz(n), 2.0), -0.3 + 0.12 * k, 0.16)
