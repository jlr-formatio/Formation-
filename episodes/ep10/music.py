"""Épisode 10 — musique et bruitages (calés sur les événements de shots.py)."""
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

def boing(f0=300, f1=700, d=0.3):
    t = tvec(d); f = f0 + (f1 - f0) * np.minimum(1, t / 0.12)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * (1 + 0.3 * np.sin(2 * np.pi * 30 * t))).astype(np.float32)

def rain_snd(d):
    return (noise(d, 1500, 9000) * 0.7 + noise(d, 200, 900) * 0.3).astype(np.float32)

def cues(A):
    TL = A.TL; M = TL.M; P = TL.place; S = TL.SPEECH
    rng = np.random.RandomState(20)
    at = lambda i, fr: P[i] + fr * S[i]
    MINOR = [['D3', 'F3', 'A3', 'D4', 'F4', 'A4'], ['Bb2', 'D3', 'F3', 'Bb3', 'D4', 'F4'], ['G2', 'Bb2', 'D3', 'G3', 'Bb3', 'D4'], ['A2', 'C#3', 'E3', 'A3', 'C#4', 'E4']]
    # ---------- P01 accroche : pluie, tonnerre, porte qui se ferme
    A.m(0, pad([hz(n) for n in ['D3', 'A3', 'F4']], M['TITLE'] + 0.6, a=1.2, r=1.0, bright=0.3), 0, 0.2)
    A.x(0.0, rain_snd(M['TITLE'] + 0.3) * swell(int((M['TITLE'] + 0.3) * SR), 0.5), 0, 0.06)
    A.x(0.6, thunder(3.0), -0.3, 0.12); A.x(P['n02'], thunder(2.5), 0.4, 0.10)
    tc = at('n01', 0.62)
    A.x(tc + 0.7, pop(200, 120, 0.4), 0.2, 0.12)
    for k, nn in enumerate(['F5', 'A5', 'C6']): A.m(tc + k * 0.12, bell(hz(nn), 2.5), 0.2, 0.10)
    A.jingle(M['TITLE'] + 0.15); A.jingle(M['ENDCARD'] + 0.2)
    # ---------- harpe : paisible avant, mineure pendant le déluge, espoir à la fin
    A.harp_bed(M['P02'] - 0.2, M['P07'], gain=0.12)
    A.harp_bed(M['P07'], M['P11'], step=0.6, gain=0.09, chords=MINOR)
    A.harp_bed(M['P11'], M['ENDCARD'] - 0.3, gain=0.11)
    # ---------- P02 l'ordre ; la famille
    A.m(P['n03'] - 0.1, pad([hz(n) for n in GOD_PAD], S['g01'] + 3.0, a=1.4, r=2.5, bright=0.35, vib=1), 0, 0.40)
    for k in range(8): ding_name(A, at('n04', 0.8) + 0.08 * k, -0.6 + 0.17 * k)
    # ---------- P03 sept jours ; six cents ans
    for k in range(7): A.m(at('n05', 0.1) + k * 0.28, celesta(hz(['C6', 'D6', 'E6', 'F6', 'G6', 'A6', 'C7'][k]), 1.0), -0.6 + 0.2 * k, 0.08)
    A.x(at('n06', 0.75), boing(300, 700, 0.3), 0, 0.08)
    # ---------- P04 / P05 la famille et les animaux montent
    for k in range(8): A.x(at('n07', 0.05) + k * 0.45, noise(0.08, 300, 1500), 0.4, 0.05)
    A.x(P['n08'] - 0.2, roar(0.8, 150, 1.2), 0.6, 0.10); A.x(at('n08', 0.2) + 0.4, bleat(0.6), 0.6, 0.10)
    for k in range(3): A.x(at('n08', 0.1 + 0.15 * k) + 0.5, tweet(rng, 3, 3000), 0.3, 0.05)
    # ---------- P06 l'Éternel ferma la porte
    tc = at('n09', 0.35)
    A.m(P['n09'] - 0.1, pad([hz(n) for n in GOD_PAD], 6.0, a=0.8, r=2.5, bright=0.45, vib=1), 0, 0.40)
    A.x(tc + 1.0, pop(180, 100, 0.5) * 1.2, 0, 0.16)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6']): A.m(tc + 1.0 + k * 0.1, bell(hz(nn), 2.5), 0, 0.12)
    A.x(P['n10'] + 0.5, rain_snd(4.0) * swell(int(4.0 * SR), 0.8), 0, 0.04)
    # ---------- P07 sources, écluses, pluie
    A.x(M['P07'], rain_snd(M['P10'] - M['P07'] + 1.0) * swell(int((M['P10'] - M['P07'] + 1.0) * SR), 0.5), 0, 0.10)
    A.x(at('n11', 0.3), noise(3.0, 100, 1500) * swell(int(3.0 * SR), 0.3), -0.3, 0.10)
    for k, fr in enumerate([0.7, 1.3, 1.9]): A.x(P['n11'] + fr * S['n11'] if fr < 1 else P['n12'] + (fr - 1) * S['n12'], thunder(2.5), [-0.4, 0.5, 0][k], 0.12)
    # ---------- P08 / P09 l'arche s'élève, les eaux grossissent
    A.x(at('n13', 0.35), noise(4.0, 60, 400) * swell(int(4.0 * SR), 0.5) * 1.5, 0, 0.10)
    A.m(at('n13', 0.4), pad([hz(n) for n in ['D3', 'A3', 'D4', 'F4']], 4.0, a=1.0, r=2.0, bright=0.3), 0, 0.20)
    A.x(M['P09'], noise(6.0, 100, 800) * swell(int(6.0 * SR), 0.5), 0, 0.08)
    # ---------- P10 il ne resta que Noé (sobre)
    A.m(P['n15'], pad([hz(n) for n in ['D3', 'F3', 'A3', 'D4']], 5.0, a=1.0, r=3.0, bright=0.25), 0, 0.26)
    A.m(at('n15', 0.5), bell(hz('A5'), 3.0), 0, 0.08)
    # ---------- P11 cent cinquante jours ; le rayon de lumière
    for k in range(5): A.m(P['n16'] + 0.3 + k * 0.5, celesta(hz(['A5', 'F5', 'A5', 'F5', 'A5'][k]), 0.9), -0.4 + 0.2 * k, 0.06)
    A.m(P['n17'] + 0.2, pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4', 'C5']], 4.0, a=0.8, r=2.5, bright=0.5), 0, 0.30)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6']): A.m(P['n17'] + 0.4 + k * 0.15, bell(hz(nn), 2.5), 0.3, 0.10)
    A.x(M['P11'], noise(8.0, 300, 2000) * swell(int(8.0 * SR), 0.5), 0, 0.03)
    # ---------- P12 fin
    ans = M['answer']
    A.refrains()
    A.x(M['P12'], noise(10.0, 300, 2000) * swell(int(10.0 * SR), 0.5), 0, 0.03)
    for k, nn in enumerate(['F5', 'A5', 'C6']): A.m(ans + 0.1 + k * 0.1, bell(hz(nn), 2.5), 0.2, 0.10)
    for k, n in enumerate(['F5', 'A5', 'C6', 'A5', 'G5', 'F5']): A.m(ans + 0.25 + 0.48 * k, bell(hz(n), 2.0), -0.3 + 0.12 * k, 0.14)
