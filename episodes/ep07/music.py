"""Épisode 7 — musique et bruitages (calés sur les événements de shots.py)."""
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

def cues(A):
    TL = A.TL; M = TL.M; P = TL.place; S = TL.SPEECH
    rng = np.random.RandomState(17)
    at = lambda i, fr: P[i] + fr * S[i]
    MINOR = [['D3', 'F3', 'A3', 'D4', 'F4', 'A4'], ['Bb2', 'D3', 'F3', 'Bb3', 'D4', 'F4'], ['G2', 'Bb2', 'D3', 'G3', 'Bb3', 'D4'], ['A2', 'C#3', 'E3', 'A3', 'C#4', 'E4']]
    # ---------- P01 accroche : soir, voix
    A.m(0, pad([hz(n) for n in ['D3', 'A3', 'F4']], M['TITLE'] + 0.6, a=1.2, r=1.0, bright=0.3), 0, 0.2)
    A.x(0.2, wind(M['TITLE']), 0, 0.04)
    A.m(P['g00'] - 0.2, pad([hz(n) for n in GOD_PAD], 4.0, a=0.6, r=2.0, bright=0.35, vib=1), 0, 0.36)
    A.jingle(M['TITLE'] + 0.15); A.jingle(M['ENDCARD'] + 0.2)
    # ---------- harpe : mineure jusqu'à la promesse, puis majeure (espérance)
    A.harp_bed(M['P02'] - 0.2, M['P06'], step=0.55, gain=0.10, chords=MINOR)
    A.harp_bed(M['P07'], M['P08'], gain=0.12)
    A.harp_bed(M['P08'], M['P09'], step=0.6, gain=0.09, chords=MINOR[:2])
    A.harp_bed(M['P09'], M['P11'], gain=0.11)
    A.harp_bed(M['P11'], M['P13'], step=0.6, gain=0.09, chords=MINOR)
    A.harp_bed(M['P13'], M['ENDCARD'] - 0.3, gain=0.11)
    # ---------- P02 / P03 la voix qui parcourt le jardin ; « Où es-tu ? »
    A.x(M['P02'] + 0.3, noise(6.0, 3000, 9000) * swell(int(6.0 * SR), 0.5), 0.4, 0.03)
    for k in range(4): A.x(at('n04', 0.3) + k * 0.25, noise(0.3, 800, 4000) * swell(int(0.3 * SR), 0.5), -0.4, 0.05)
    A.m(P['n05'] - 0.1, pad([hz(n) for n in GOD_PAD], 4.0, a=0.8, r=2.0, bright=0.35, vib=1), 0, 0.36)
    # ---------- P04 accusations
    for k, fr in enumerate([0.05, 0.55]): A.m(at('n08', fr), bell(hz(['D5', 'A4'][k]), 1.5), [-0.4, 0.4][k], 0.08)
    # ---------- P05 le serpent tombe et rampe
    A.x(at('n09', 0.55), pop(500, 150, 0.35), 0.3, 0.10); A.x(at('n09', 0.6), hiss(1.2), 0.3, 0.06)
    A.x(at('n09', 0.75), noise(2.5, 200, 1500) * swell(int(2.5 * SR), 0.4), -0.2, 0.06)
    # ---------- P06 la promesse
    A.m(P['n10'] - 0.1, pad([hz(n) for n in GOD_PAD], S['g02'] + 3.0, a=1.6, r=2.5, bright=0.4, vib=1), 0, 0.42)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6']): A.m(at('g02', 0.55) + k * 0.12, bell(hz(nn), 3.0), -0.3 + 0.2 * k, 0.12)
    # ---------- P07 le chemin de lumière jusqu'à l'étoile
    for k in range(10): A.m(at('n11', 0.15) + k * 0.25, celesta(hz(['F5', 'G5', 'A5', 'C6', 'D6', 'F6', 'G6', 'A6', 'C7', 'F7'][k]), 1.2), -0.5 + 0.1 * k, 0.07)
    A.m(at('n11', 0.75), pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4', 'C5', 'F5']], 4.0, a=0.3, r=2.2, bright=0.55), 0, 0.32)
    # ---------- P08 vie dure ; « tu es poussière »
    for k in range(4): A.x(at('n12', 0.4) + k * 0.3, pop(300, 180, 0.15), -0.4 + 0.25 * k, 0.06)
    for k in range(8): A.x(at('n12', 0.6) + k * 0.5, noise(0.12, 200, 1200), 0, 0.06)
    A.m(P['g03'] - 0.1, pad([hz(n) for n in ['D3', 'A3', 'D4', 'F4']], S['g03'] + 2.5, a=0.8, r=2.5, bright=0.3, vib=1), 0, 0.36)
    A.x(P['g03'] + 0.2, wind(3.0), 0.4, 0.06)
    # ---------- P09 le nom d'Ève
    for k, nn in enumerate(['C6', 'E6', 'G6']): A.m(at('n13', 0.3) + k * 0.1, celesta(hz(nn), 1.5), 0.4, 0.10)
    for k in range(5): A.x(at('n13', 0.6) + k * 0.2, pop(600 + 50 * k, 1200 + 50 * k, 0.12), -0.5 + 0.25 * k, 0.05)
    # ---------- P10 habits de peau
    A.m(P['n14'] - 0.1, pad([hz(n) for n in GOD_PAD], 6.0, a=1.0, r=2.5, bright=0.4, vib=1), 0, 0.30)
    for k, nn in enumerate(['F4', 'A4', 'C5', 'F5', 'A5', 'C6']): A.m(at('n14', 0.55) + k * 0.08, harp(hz(nn), 2.4), 0, 0.13)
    A.m(P['n15'], pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4']], 3.5, a=0.5, r=2.0, bright=0.45), 0, 0.22)
    # ---------- P11 chassés
    A.x(M['P11'] + 0.3, wind(6.0), -0.3, 0.06)
    for k in range(10): A.x(at('n16', 0.0) + 0.5 + k * 0.5, noise(0.08, 300, 1500), [-0.3, 0.3][k % 2], 0.04)
    # ---------- P12 chérubins et épée flamboyante
    A.m(P['n17'], pad([hz(n) for n in ['D3', 'A3', 'D4', 'F#4', 'A4']], 7.0, a=1.0, r=2.5, bright=0.45), 0, 0.28)
    A.x(at('n17', 0.55), fire(5.0), 0, 0.10)
    for k in range(2): A.x(at('n17', 0.3) + 0.3 * k, whoosh(1.5, 1500, 7000), [-0.5, 0.5][k], 0.06)
    # ---------- P13 fin
    ans = M['answer']
    A.refrains()
    A.m(ans + 0.1, bell(hz('F6'), 3.0), 0, 0.12)
    for k, n in enumerate(['F5', 'A5', 'C6', 'A5', 'G5', 'F5']): A.m(ans + 0.25 + 0.48 * k, bell(hz(n), 2.0), -0.3 + 0.12 * k, 0.14)
