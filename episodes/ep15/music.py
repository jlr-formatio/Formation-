"""Épisode 15 — musique et bruitages (calés sur les plans de shots.py)."""
from audio_lib import *

def whoosh(d=1.2, lo=500, hi=3000):
    return noise(d, lo, hi) * swell(int(d * SR), 0.5)

def wind(d=4.0):
    return noise(d, 200, 1400) * swell(int(d * SR), 0.5)

def steps(rng, d=4.0, rate=2.6):
    out = np.zeros(int(d * SR), np.float32); n = int(d * rate)
    for k in range(n):
        c = noise(0.08, 300, 2400) * np.exp(-tvec(0.08) * 50) * (0.6 + 0.4 * rng.rand())
        i = int((k + 0.2 * rng.rand()) / rate * SR)
        if i + len(c) < len(out): out[i:i + len(c)] += c
    return out

def crackle(rng, d=3.0):
    out = np.zeros(int(d * SR), np.float32)
    for _ in range(int(d * 30)):
        c = noise(0.03, 1200, 7000) * np.exp(-tvec(0.03) * 140) * (0.3 + 0.7 * rng.rand()); i = int(rng.rand() * (len(out) - len(c))); out[i:i + len(c)] += c
    return (out * swell(len(out), 0.3)).astype(np.float32)

def thud(d=0.5, f=95):
    t = tvec(d); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 14) + noise(d, 60, 300) * np.exp(-t * 25) * 0.5).astype(np.float32)

def baa(d=0.5):
    t = tvec(d); f = 320 + 30 * np.sin(2 * np.pi * 18 * t)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 22 * t)) * swell(len(t), 0.25) * 0.5).astype(np.float32)

GOD_PAD = ['F3', 'A3', 'C4', 'F4', 'A4', 'C5']
PENTA = ['C6', 'D6', 'E6', 'G6', 'A6', 'C7', 'D7']

def cues(A):
    TL = A.TL; M = TL.M; P = TL.place; S = TL.SPEECH
    rng = np.random.RandomState(15)
    at = lambda i, fr: P[i] + fr * S[i]
    # ---------- P01 accroche : les étoiles qui apparaissent
    A.m(0, pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4']], M['TITLE'] + 0.6, a=1.2, r=1.0, bright=0.3), 0, 0.2)
    A.x(0.2, crackle(rng, 9.0), 0.2, 0.04)
    for k in range(18): A.m(0.4 + 0.3 * k ** 0.9, celesta(hz(PENTA[(k * 3) % 7]), 1.0), -0.7 + 0.08 * k, 0.05)
    for k, nn in enumerate(['A5', 'C6', 'F6']): A.m(P['n02'] + 0.1 + k * 0.14, celesta(hz(nn), 1.4), 0.0, 0.10)
    A.jingle(M['TITLE'] + 0.15); A.jingle(M['ENDCARD'] + 0.2)
    # ---------- harpe douce (la nuit)
    A.harp_bed(M['P02'] - 0.2, M['P07'], gain=0.08, step=0.5)
    A.harp_bed(M['P08'], M['ENDCARD'] - 0.3, gain=0.08, step=0.5)
    # ---------- Voix de Dieu : nappe dorée
    for g in ('g01', 'g02', 'g03', 'g04'):
        A.m(P[g] - 0.2, pad([hz(n) for n in GOD_PAD], S[g] + 2.0, a=1.2, r=2.2, bright=0.35, vib=1), 0, 0.30)
        for k, nn in enumerate(['F5', 'A5', 'C6']): A.m(P[g] + 0.15 + k * 0.12, bell(hz(nn), 2.5), 0.2, 0.08)
    A.x(P['n03'] - 0.2, whoosh(2.0, 400, 3500), 0, 0.06)
    # ---------- P02/P03 le bouclier
    A.x(at('g01', 0.30), pop(400, 1000, 0.25), 0, 0.09)
    for k, nn in enumerate(['C6', 'E6', 'G6', 'C7']): A.m(at('g01', 0.32) + 0.1 * k, bell(hz(nn), 2.2), -0.2 + 0.15 * k, 0.08)
    A.x(M['P03'] + 0.6, whoosh(1.2, 300, 2500), 0, 0.07)
    # ---------- P04/P05 la plainte d'Abram : accords mineurs
    A.m(P['n06'], pad([hz(n) for n in ['D3', 'F3', 'A3', 'D4']], S['n06'] + S['n07'] + 2.0, a=1.0, r=2.0, bright=0.25), 0, 0.18)
    A.x(at('n06', 0.70), pop(300, 700, 0.2), 0.4, 0.07)
    # ---------- P06 les biens vont au serviteur
    for k in range(6): A.m(at('n08', 0.6) + 0.15 * k, celesta(hz(['C6', 'B5', 'A5', 'G5', 'F5', 'E5'][k]), 1.0), -0.5 + 0.2 * k, 0.06)
    # ---------- P07 un fils né de lui
    A.x(at('g02', 0.55), pop(500, 1300, 0.2), 0.3, 0.09)
    A.m(P['n10'], pad([hz(n) for n in ['F3', 'A3', 'C4', 'F4', 'A4']], 3.5, a=0.5, r=2.0, bright=0.5), 0, 0.22)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6']): A.m(P['n10'] + 0.14 * k, bell(hz(nn), 2.4), -0.3 + 0.2 * k, 0.09)
    # ---------- P08 dehors ; P09 compter les étoiles
    A.x(M['P08'] + 0.3, steps(rng, S['n11'] + 1.0, 2.4), 0, 0.05)
    for k in range(30): A.m(M['P09'] + 0.2 + 2.6 * (k / 30.0) ** 0.5, celesta(hz(PENTA[k % 7]), 0.8), np.sin(k) * 0.7, 0.045)
    # ---------- P10 telle sera ta postérité : la foule apparaît
    for k in range(18): A.x(at('n14', 0.05) + 0.09 * k, pop(450 + 30 * (k % 5), 1100, 0.1), -0.7 + 0.08 * k, 0.035)
    A.m(at('n14', 0.6), pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4']], 3.2, a=0.6, r=2.0, bright=0.5), 0, 0.18)
    # ---------- P11 la confiance d'Abram
    A.m(at('n15', 0.5), pad([hz(n) for n in GOD_PAD[:5]], 6.0, a=1.0, r=2.5, bright=0.5), 0, 0.22)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6']): A.m(P['n16'] + 0.2 * k, bell(hz(nn), 2.5), -0.3 + 0.2 * k, 0.08)
    # ---------- P12 le quiz
    A.x(at('n17', 0.25), pop(500, 1300), 0, 0.09)
    for k, nn in enumerate(['C6', 'E6', 'G6']): A.m(at('n17', 0.6) + 0.1 * k, bell(hz(nn), 1.8), 0.1, 0.09)
    A.x(at('n17', 0.78), pop(700, 1600), 0.6, 0.08)
    # ---------- P13 la nuit
    A.x(M['P13'], crackle(rng, 9.0), 0.1, 0.04)
    A.m(M['P13'], pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4']], 9.0, a=2.0, r=2.0, bright=0.25), 0, 0.14)
    ans = M['answer']
    A.refrains()
    for k, nn in enumerate(['F5', 'A5', 'C6', 'D6', 'F6']): A.m(ans + 0.35 * k, bell(hz(nn), 3.0), -0.6 + 0.3 * k, 0.10)
