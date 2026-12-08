"""Épisode 2 — musique et bruitages (calés sur les événements de shots.py)."""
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

def splash_snd():
    t = tvec(0.7)
    s = noise(0.7, 700, 7000) * np.exp(-t * 7) * 0.8
    return (s + np.concatenate([pop(320, 130, 0.22), np.zeros(len(t) - int(0.22 * SR), np.float32)]) * 0.7).astype(np.float32)

def whale(d=1.8, f0=230):
    t = tvec(d); f = f0 - 70 * t / d + 12 * np.sin(2 * np.pi * 1.5 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return ((np.sin(ph) + 0.3 * np.sin(2 * ph)) * swell(len(t), 0.4) * 0.5).astype(np.float32)

def whoosh(d=1.2, lo=500, hi=3000):
    return noise(d, lo, hi) * swell(int(d * SR), 0.5)

PENTA = ['C6', 'D6', 'F6', 'G6', 'A6', 'C7', 'D7']

def cues(A):
    TL = A.TL; M = TL.M; P = TL.place; S = TL.SPEECH
    rng = np.random.RandomState(12)
    # ---------- P01 accroche : soleil, lune, étoiles
    n1 = P['n01']; D1 = S['n01']
    ts, tm, tst = n1 + 0.30 * D1, n1 + 0.50 * D1, n1 + 0.66 * D1
    A.m(0, pad([hz(n) for n in ['F3', 'C4', 'A4']], M['TITLE'] + 0.6, a=1.5, r=1.0, bright=0.3), 0, 0.22)
    A.x(ts - 0.2, whoosh(1.4, 300, 1800), -0.4, 0.08)
    for k, nn in enumerate(['F4', 'A4', 'C5', 'F5']): A.m(ts + 0.1 + k * 0.08, harp(hz(nn), 2.2), -0.5 + 0.1 * k, 0.16)
    A.m(tm, bell(hz('A5'), 3.0), 0.45, 0.18)
    for k in range(22): A.x(tst + k * 0.11, celesta(hz(PENTA[rng.randint(len(PENTA))]), 1.0), rng.uniform(-0.7, 0.7), 0.05)
    for k, nn in enumerate(['C5', 'F5', 'A5', 'C6']): A.m(P['n02'] + 0.2 + k * 0.12, harp(hz(nn), 1.8), -0.3 + 0.2 * k, 0.12)
    A.jingle(M['TITLE'] + 0.15); A.jingle(M['ENDCARD'] + 0.2)
    # ---------- harpe continue du récit
    A.harp_bed(M['P03'] - 0.2, M['ENDCARD'] - 0.3, silent=[(M['sus_a'], M['sus_b'])], bright=(M['P10'], M['P14']))
    A.refrains()
    for lid in ['n12', 'n18']: A.good_chord(P[lid])
    # ---------- P03 fleurs et places vides
    f0 = P['n03'] + 0.55 * S['n03']
    for k in range(10): A.x(f0 + k * 0.22, pop(560 + k * 35, 1200 + k * 35, 0.15), -0.6 + k * 0.13, 0.07)
    n4 = P['n04']; D4 = S['n04']
    for k, fr in enumerate([0.52, 0.70, 0.86]): A.x(n4 + fr * D4, pop(420, 260, 0.2), [-0.4, 0.4, 0.0][k], 0.09)
    # ---------- P04 parole : lumière dorée, puis étincelles
    gd = P['n05']
    A.m(gd - 0.1, pad([hz(n) for n in ['F3', 'A3', 'C4', 'F4', 'A4', 'C5']], 8.5, a=1.6, r=2.5, bright=0.35, vib=1), 0, 0.42)
    A.x(gd, noise(6.0, 5000, 11000) * swell(int(6.0 * SR), 0.45), 0, 0.04)
    A.x(P['g01'] + 0.6 * S['g01'], whoosh(2.0, 200, 1200), 0.5, 0.07)
    for k, f in enumerate([hz('C6'), hz('F6'), hz('A6'), hz('C7'), hz('F6') * 2]): A.m(M['lights'] + k * 0.22, bell(f, 2.5), -0.4 + 0.2 * k, 0.12)
    # ---------- P05 la lampe s'allume, puis le calendrier des lunes
    on = P['n06'] + 0.30 * S['n06']
    A.x(on - 0.05, pop(300, 900, 0.25), 0, 0.12)
    A.m(on, pad([hz(n) for n in ['C4', 'E4', 'G4', 'C5']], 3.5, a=0.15, r=2.0, bright=0.5), 0, 0.25)
    A.x(on, noise(2.0, 2000, 8000) * swell(int(2.0 * SR), 0.15), 0, 0.05)
    tt0 = P['n07'] + 0.22 * S['n07']
    for k, nn in enumerate(['F5', 'G5', 'A5', 'C6', 'D6', 'C6', 'A5', 'G5']): A.m(tt0 + k * 0.42, celesta(hz(nn), 1.6), -0.7 + 0.2 * k, 0.12)
    # ---------- P06 lever du soleil (gauche), lever de la lune (droite)
    tsun = P['n08'] + 0.36 * S['n08']; tmoon = P['n08'] + 0.70 * S['n08']
    for k, nn in enumerate(['F3', 'A3', 'C4', 'F4', 'A4', 'C5', 'F5']): A.m(tsun + k * 0.09, harp(hz(nn), 2.4), -0.6 + 0.05 * k, 0.14)
    A.x(tsun, whoosh(1.8, 300, 2000), -0.6, 0.06)
    for k, nn in enumerate(['C6', 'A5', 'F5']): A.m(tmoon + k * 0.25, celesta(hz(nn), 2.0), 0.6, 0.12)
    for k in range(10): A.x(tmoon + 0.9 + k * 0.18, celesta(hz(PENTA[rng.randint(len(PENTA))]), 0.8), 0.6, 0.04)
    # ---------- P07 coucher / lever ; « il fit aussi les étoiles ! »
    n9 = P['n09']; D9 = S['n09']
    A.x(n9 + 0.42 * D9, whoosh(2.2, 200, 900), -0.5, 0.07)
    for k in range(28): A.x(P['n10'] + 0.1 + k * 0.06, celesta(hz(PENTA[rng.randint(len(PENTA))]), 0.9), rng.uniform(-0.8, 0.8), 0.05)
    A.m(P['n10'] + 0.1, pad([hz(n) for n in ['F4', 'A4', 'C5', 'F5']], 3.0, a=0.3, r=2.0, bright=0.4), 0, 0.15)
    # ---------- P08 rayons sur la terre, fleurs
    A.x(P['n11'], whoosh(3.0, 1500, 6000), -0.3, 0.05)
    fl0 = P['n11'] + 0.45 * S['n11']
    for k in range(10): A.x(fl0 + k * 0.18, pop(620 + k * 30, 1300 + k * 30, 0.14), -0.6 + k * 0.13, 0.06)
    # ---------- P09 parole sur la mer : l'eau frémit
    g2 = P['g02']
    A.m(P['n14'] - 0.1, pad([hz(n) for n in ['D3', 'A3', 'D4', 'F4', 'A4']], 10.5, a=1.6, r=2.5, bright=0.35, vib=1), 0, 0.36)
    A.waves(M['P09'] + 0.3, M['P11'] - 0.5, gain=0.04)
    for k in range(22): A.x(g2 + 0.5 + k * 0.38 + 0.2 * rng.rand(), pop(900, 1700, 0.07), rng.uniform(-0.6, 0.6), 0.04)
    sp = g2 + 0.58 * S['g02']
    for k, nn in enumerate(['D5', 'F5', 'A5', 'D6', 'F6', 'A6']): A.m(sp + k * 0.2, celesta(hz(nn), 1.6), -0.5 + 0.2 * k, 0.11)
    # ---------- P10 grands poissons, puis bancs
    n15 = P['n15']; n16 = P['n16']; D16 = S['n16']
    A.x(n15 - 0.4, whoosh(2.5, 150, 900), -0.6, 0.09)
    A.x(n15 + 1.6, whale(1.8), -0.1, 0.16)
    A.x(M['P10'] + 4.0, whale(1.6, 190), 0.5, 0.06)
    for j, fr in enumerate([0.05, 0.22, 0.40, 0.58]):
        for i in range(3): A.x(n16 + fr * D16 + 0.6 + i * 0.18, pop(700 + 120 * j, 1500 + 120 * j, 0.12), [0.6, -0.6, 0.5, -0.5][j], 0.07)
    A.x(n16 + 0.3, pop(500, 1100, 0.22), 0, 0.08)   # surprise du grand poisson
    # ---------- P11 oiseaux
    for k, t0 in enumerate([0.2, 1.5, 2.9]): A.x(M['P11'] + t0 + 0.6, tweet(rng, 3, 2500 + 400 * k), [-0.5, 0.5, 0.2][k], 0.07)
    t0 = P['n17'] + 0.55 * S['n17']
    A.x(t0 + 0.2, tweet(rng, 2, 3000), 0.6, 0.06); A.x(t0 + 1.85, tweet(rng, 4, 3300), -0.6, 0.07)
    A.x(M['P11'], noise(8.0, 200, 1500) * swell(int(8.0 * SR), 0.5), 0, 0.03)
    # ---------- P12 bénédiction : la vie se multiplie
    g3 = P['g03']; D3 = S['g03']
    A.m(P['n19'] - 0.1, pad([hz(n) for n in ['F3', 'A3', 'C4', 'F4', 'A4', 'C5']], 12.5, a=1.5, r=2.5, bright=0.35, vib=1), 0, 0.38)
    for k, fr in enumerate([0.18, 0.24, 0.30, 0.40, 0.45, 0.50, 0.55, 0.60, 0.62]): A.x(g3 + fr * D3, pop(650 + 40 * k, 1400 + 40 * k, 0.12), rng.uniform(-0.6, 0.6), 0.06)
    for k, fr in enumerate([0.70, 0.76, 0.82, 0.88]): A.x(g3 + fr * D3, tweet(rng, 2, 2800 + 200 * k), rng.uniform(-0.6, 0.6), 0.05)
    A.waves(M['P12'] + 0.3, M['ENDCARD'] - 1, gain=0.035)
    # ---------- P13 petits poissons et oisillons
    n20 = P['n20']
    for k in range(3): A.x(n20 + 0.35 + k * 0.45, chirp(3800, 5000, 0.08), -0.6, 0.06)
    for k in range(5): A.x(n20 + 0.3 + k * 0.2, pop(1000 + 80 * k, 1900 + 80 * k, 0.08), 0.2, 0.05)
    # ---------- P14 fin : vent sur la terre vide, puis le rivage plein de vie
    p14 = M['P14']; ans = M['answer']
    A.x(p14 + 0.6, noise(4.5, 300, 2500) * swell(int(4.5 * SR), 0.5), -0.4, 0.06)
    A.x(p14 + 4.8, tweet(rng, 3, 2800), 0.5, 0.06); A.x(p14 + 6.3, chirp(2600, 3400, 0.1), 0.2, 0.05)
    A.x(p14 + 7.0, whoosh(1.2, 800, 4000), 0.4, 0.05)
    for t0 in [P['n23'] + 0.4, P['n24'] + 0.3, ans + 0.2, ans + 1.4]:
        A.x(t0 + 0.15, splash_snd(), 0.4, 0.07); A.x(t0 + 1.15, splash_snd(), 0.5, 0.06)
    A.x(P['n23'] + 1.6, pop(400, 900, 0.2), 0.5, 0.07)
    A.x(P['n23'], pop(600, 1500, 0.25), 0, 0.10)
    for k, n in enumerate(['F5', 'A5', 'C6', 'A5', 'G5', 'F5']): A.m(ans + 0.25 + 0.48 * k, bell(hz(n), 2.0), -0.3 + 0.12 * k, 0.16)
