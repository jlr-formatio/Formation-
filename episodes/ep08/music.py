"""Épisode 8 — musique et bruitages (calés sur les événements de shots.py)."""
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
    rng = np.random.RandomState(18)
    at = lambda i, fr: P[i] + fr * S[i]
    MINOR = [['D3', 'F3', 'A3', 'D4', 'F4', 'A4'], ['Bb2', 'D3', 'F3', 'Bb3', 'D4', 'F4'], ['G2', 'Bb2', 'D3', 'G3', 'Bb3', 'D4'], ['A2', 'C#3', 'E3', 'A3', 'C#4', 'E4']]
    # ---------- P01 accroche
    A.m(0, pad([hz(n) for n in ['D3', 'A3', 'F4']], M['TITLE'] + 0.6, a=1.2, r=1.0, bright=0.3), 0, 0.2)
    A.x(0.3, fire(4.0), -0.4, 0.05); A.x(0.6, fire(4.0), 0.4, 0.05)
    for k, nn in enumerate(['F5', 'A5', 'C6']): A.m(at('n01', 0.35) + k * 0.1, bell(hz(nn), 2.5), 0.4, 0.10)
    A.m(at('n01', 0.75), pad([hz(n) for n in ['D3', 'Ab3', 'D4']], 3.0, a=0.3, r=1.5, bright=0.25), -0.3, 0.18)
    A.jingle(M['TITLE'] + 0.15); A.jingle(M['ENDCARD'] + 0.2)
    # ---------- harpe : douce pour la famille, mineure dès la colère
    A.harp_bed(M['P02'] - 0.2, M['P06'], gain=0.12)
    A.harp_bed(M['P06'], M['P10'], step=0.6, gain=0.09, chords=MINOR, silent=[(M['P08'] - 0.2, M['P09'])])
    A.harp_bed(M['P10'], M['P12'], step=0.6, gain=0.09, chords=MINOR[:2])
    A.harp_bed(M['P12'], M['ENDCARD'] - 0.3, gain=0.10)
    # ---------- P02 / P03 naissances
    tb = at('n03', 0.6)
    for k, nn in enumerate(['C6', 'E6', 'G6', 'C7']): A.m(tb + k * 0.1, celesta(hz(nn), 1.5), 0.4, 0.10)
    A.x(at('n05', 0.38), whoosh(1.2, 1500, 6000), 0, 0.05)
    for k in range(3): A.x(at('n05', 0.7) + 0.3 * k + 0.3, bleat(0.5, 520 + 40 * k), 0.5, 0.07)
    for k in range(6): A.x(at('n05', 0.5) + k * 0.25, noise(0.1, 200, 1200), -0.5, 0.05)
    # ---------- P04 offrandes
    A.x(at('n06', 0.75), fire(4.0), -0.4, 0.07); A.x(at('n07', 0.70), fire(4.0), 0.4, 0.07)
    A.x(at('n07', 0.1) + 0.3, bleat(0.4, 700), 0.5, 0.06)
    # ---------- P05 regard favorable
    A.m(at('n08', 0.15), pad([hz(n) for n in GOD_PAD], 5.0, a=0.8, r=2.5, bright=0.45, vib=1), 0.3, 0.30)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6']): A.m(at('n08', 0.3) + k * 0.12, bell(hz(nn), 2.5), 0.4, 0.10)
    A.m(at('n08', 0.6), pad([hz(n) for n in ['D3', 'Ab3', 'D4']], 3.0, a=0.5, r=1.5, bright=0.2), -0.4, 0.16)
    # ---------- P06 / P07 la parole à Caïn ; l'ombre à la porte
    A.m(P['g01'] - 0.4, pad([hz(n) for n in GOD_PAD], S['g01'] + S['g02'] + 3.0, a=1.4, r=2.5, bright=0.35, vib=1), 0, 0.38)
    A.x(at('g02', 0.15), noise(3.0, 60, 300) * swell(int(3.0 * SR), 0.4) * 1.5, -0.3, 0.08)
    A.x(at('n10', 0.1), noise(3.0, 60, 300) * swell(int(3.0 * SR), 0.4) * 1.5, 0.3, 0.07)
    for k, nn in enumerate(['F5', 'A5', 'C6']): A.m(at('n10', 0.65) + k * 0.12, bell(hz(nn), 2.0), 0.3, 0.10)
    # ---------- P08 dans les champs (sobre)
    A.x(M['P08'] + 0.3, wind(6.0), 0, 0.08)
    A.m(at('n11', 0.5), pad([hz(n) for n in ['D3', 'F3', 'Ab3', 'D4']], 5.0, a=1.0, r=3.0, bright=0.2), 0, 0.26)
    A.x(at('n11', 0.75) + 0.5, pop(200, 120, 0.3), 0, 0.08)
    for k in range(3): A.x(at('n11', 0.75) + 0.4 + 0.15 * k, bleat(0.4, 640), [-0.6, 0.6, 0.7][k], 0.06)
    # ---------- P09 « Où est ton frère ? »
    A.m(P['n12'] - 0.1, pad([hz(n) for n in ['D3', 'A3', 'D4', 'F4']], S['g03'] + S['n13'] + S['g04'] + 4.0, a=1.2, r=2.5, bright=0.3, vib=1), 0, 0.34)
    A.x(P['g04'] + 0.5, wind(4.0), 0.3, 0.06)
    # ---------- P10 errant ; le signe
    A.x(M['P10'] + 0.3, wind(6.0), -0.3, 0.06)
    for k, nn in enumerate(['C6', 'F6', 'A6']): A.m(at('n15', 0.3) + k * 0.12, celesta(hz(nn), 1.8), 0, 0.10)
    A.m(at('n15', 0.3), pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4']], 4.0, a=0.6, r=2.0, bright=0.4), 0, 0.20)
    # ---------- P11 vers Nod
    A.x(M['P11'] + 0.2, wind(5.0), 0.3, 0.06)
    # ---------- P12 fin
    ans = M['answer']
    A.refrains()
    for k in range(3): A.x(P['n17'] + 0.6 + 0.3 * k, bleat(0.4, 560 + 40 * k), [-0.5, -0.3, 0.5][k], 0.06)
    for k, n in enumerate(['F5', 'A5', 'C6', 'A5', 'G5', 'F5']): A.m(ans + 0.25 + 0.48 * k, bell(hz(n), 2.0), -0.3 + 0.12 * k, 0.14)
