"""Épisode 13 — musique et bruitages (calés sur les événements de shots.py)."""
from audio_lib import *

def whoosh(d=1.2, lo=500, hi=3000):
    return noise(d, lo, hi) * swell(int(d * SR), 0.5)

def wind(d=4.0):
    return noise(d, 200, 1400) * swell(int(d * SR), 0.5)

def rumble(d=2.5):
    t = tvec(d)
    return ((noise(d, 40, 240) * (0.7 + 0.3 * np.sin(2 * np.pi * 3.3 * t))) * swell(len(t), 0.25)).astype(np.float32)

def clack(d=0.1):
    """Une brique qui se pose."""
    t = tvec(d); return ((noise(d, 800, 4200) * 1.3 + np.sin(2 * np.pi * 210 * t) * 0.6) * np.exp(-t * 48)).astype(np.float32)

def tap(f=520, d=0.14):
    t = tvec(d); return ((np.sin(2 * np.pi * f * t) * 0.8 + noise(d, 1500, 5500) * 0.5) * np.exp(-t * 38)).astype(np.float32)

def scrape(d=1.2):
    t = tvec(d); return (noise(d, 1200, 5200) * swell(len(t), 0.45) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * t))).astype(np.float32)

def crackle(rng, d=3.0):
    out = np.zeros(int(d * SR), np.float32)
    for _ in range(int(d * 30)):
        c = noise(0.03, 1200, 7000) * np.exp(-tvec(0.03) * 140) * (0.3 + 0.7 * rng.rand()); i = int(rng.rand() * (len(out) - len(c))); out[i:i + len(c)] += c
    return (out * swell(len(out), 0.3)).astype(np.float32)

def murmur(d=3.0):
    t = tvec(d); return (noise(d, 180, 950) * (0.55 + 0.45 * np.sin(2 * np.pi * 3.1 * t + 1.3 * np.sin(2 * np.pi * 0.7 * t))) * swell(len(t), 0.4)).astype(np.float32)

def thud(d=0.5, f=95):
    t = tvec(d); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 14) + noise(d, 60, 300) * np.exp(-t * 25) * 0.5).astype(np.float32)

def blop(rng):
    d = 0.12; t = tvec(d); f = 180 + 160 * rng.rand()
    return (np.sin(2 * np.pi * np.cumsum(f * (1 + 1.5 * np.exp(-t * 30))) / SR) * np.exp(-t * 28)).astype(np.float32)

def syl(f0, f1, f2, d=0.12):
    t = tvec(d); s = np.zeros_like(t)
    for k in range(1, 14):
        fk = k * f0; w = np.exp(-((fk - f1) / (0.28 * f1)) ** 2) + 0.6 * np.exp(-((fk - f2) / (0.22 * f2)) ** 2)
        s += w * np.sin(2 * np.pi * fk * t) / k ** 0.3
    return (s * np.sin(np.pi * t / d) ** 1.2 * 0.5).astype(np.float32)

def babble(rng, n=4):
    """Des syllabes qui n'appartiennent à aucune langue : le langage confondu."""
    parts = []
    for _ in range(n):
        parts.append(syl(110 + 140 * rng.rand(), 350 + 600 * rng.rand(), 1100 + 1400 * rng.rand(), 0.09 + 0.07 * rng.rand()))
        parts.append(np.zeros(int((0.02 + 0.05 * rng.rand()) * SR), np.float32))
    return np.concatenate(parts)

GOD_PAD = ['F3', 'A3', 'C4', 'F4', 'A4', 'C5']
PENTA = ['C6', 'D6', 'E6', 'G6', 'A6', 'C7', 'D7']
MINOR = [['D3', 'F3', 'A3', 'D4', 'F4', 'A4'], ['Bb2', 'D3', 'F3', 'Bb3', 'D4', 'F4'], ['G3', 'Bb3', 'D4', 'G4', 'Bb4', 'D5'], ['A2', 'C3', 'E3', 'A3', 'C4', 'E4']]

def cues(A):
    TL = A.TL; M = TL.M; P = TL.place; S = TL.SPEECH
    rng = np.random.RandomState(13)
    at = lambda i, fr: P[i] + fr * S[i]
    # ---------- P01 accroche : une tour qui doit toucher le ciel
    A.m(0, pad([hz(n) for n in ['D3', 'F3', 'A3', 'D4']], M['TITLE'] + 0.6, a=1.2, r=1.0, bright=0.3), 0, 0.2)
    A.x(0.2, wind(5.5), 0, 0.06)
    for k, tt in enumerate((0.9, 1.6, 2.5, 3.2, 4.3, 5.4, 6.6)): A.x(tt, tap(470 + 50 * (k % 3)), -0.6 + 0.2 * k, 0.04)
    A.m(at('n01', 0.70), bell(hz('A5'), 2.5), 0.1, 0.09); A.m(at('n01', 0.70) + 0.25, bell(hz('E6'), 2.5), 0.2, 0.08)
    for k, nn in enumerate(['A5', 'C6', 'F6']): A.m(P['n02'] + 0.1 + k * 0.14, celesta(hz(nn), 1.4), 0.0, 0.10)
    A.m(P['n02'] + 0.2, pad([hz(n) for n in ['F3', 'A3', 'C4', 'F4']], 3.5, a=0.8, r=2.0, bright=0.4), 0, 0.2)
    A.jingle(M['TITLE'] + 0.15); A.jingle(M['ENDCARD'] + 0.2)
    # ---------- harpe : le chantier, puis (après la dispersion) le même thème en mode mineur
    A.harp_bed(M['P02'] - 0.2, M['P09'], gain=0.10)
    A.harp_bed(M['P11'], M['ENDCARD'] - 0.3, chords=MINOR, gain=0.085)
    # ---------- P02 une seule langue, les mêmes mots : même note, même image
    A.x(M['P02'] + 0.3, murmur(4.3), 0, 0.05)
    for tt in (0.7, 1.7, 2.7, 3.6): A.m(M['P02'] + tt, bell(hz('C6'), 1.4), 0.0, 0.07)
    # ---------- P03 la plaine de Schinear : on s'installe
    A.x(M['P03'] + 0.1, wind(4.3), -0.2, 0.05)
    A.m(M['P03'] + 4.2, pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4']], 3.2, a=0.6, r=2.0, bright=0.5), 0, 0.18)
    for q in range(4): A.x(M['P03'] + 4.45 + 0.4 * q, pop(300, 700, 0.2), -0.6 + 0.4 * q, 0.08); A.x(M['P03'] + 4.55 + 0.4 * q, thud(0.3, 120), -0.6 + 0.4 * q, 0.05)
    # ---------- P04 des briques, cuites au feu
    n6 = P['n06']
    for k in range(10): A.x(M['P04'] + 0.5 + 0.63 * k, noise(0.25, 120, 600) * swell(int(0.25 * SR), 0.4), 0.4, 0.05)
    A.x(n6 + 0.55, pop(), -0.3, 0.08); A.x(n6 + 2.2, pop(500, 1400), -0.3, 0.08)
    A.x(n6 + 2.3, whoosh(0.9, 200, 2200), 0.4, 0.08); A.x(n6 + 2.4, crackle(rng, 4.3), 0.5, 0.07)
    A.m(n6 + 3.0, bell(hz('A5'), 2.0), 0.3, 0.07)
    # ---------- P05 la brique pour pierre, le bitume pour ciment
    for i in range(15): A.x(M['P05'] + 0.9 + 0.38 + 0.05 * i, clack(), -0.8 + 1.6 * i / 14, 0.07)
    for i in range(15): A.x(M['P05'] + 5.5 + 0.38 + 0.05 * i, clack(), -0.8 + 1.6 * i / 14, 0.07)
    A.m(M['P05'] + 1.9, bell(hz('A5'), 1.6), -0.2, 0.09); A.m(M['P05'] + 2.3, bell(hz('C6'), 1.6), 0.2, 0.09)
    A.x(M['P05'] + 3.9, scrape(1.5), 0, 0.07)
    for k in range(9): A.x(M['P05'] + 3.4 + 0.27 * k, blop(rng), 0.6, 0.05)
    # ---------- P06 « bâtissons-nous une ville et une tour… faisons-nous un nom, afin que nous ne soyons pas dispersés »
    n8 = P['n08']; f6 = lambda fr: P['n09'] + fr * S['n09']
    A.x(n8 + 0.4, pop(380, 900, 0.25), 0, 0.08)
    for k in range(5): A.x(f6(0.06) + 0.18 * k, clack(), -0.5 + 0.25 * k, 0.04)
    for k in range(9): A.m(f6(0.22) + 0.32 * k, celesta(hz(PENTA[k % 7]), 0.9), -0.5 + 0.12 * k, 0.07)
    A.m(f6(0.44), pad([hz(n) for n in ['F3', 'A3', 'C4', 'F4']], 3.0, a=0.6, r=1.8, bright=0.5), 0, 0.18)
    for k, nn in enumerate(['F5', 'A5', 'C6']): A.m(f6(0.52) + 0.1 * k, bell(hz(nn), 2.0), 0.0, 0.10)
    A.m(f6(0.68), pad([hz(n) for n in ['D3', 'Ab3', 'C4', 'F#4']], 3.6, a=0.7, r=2.2, bright=0.25), 0, 0.20)
    A.x(f6(0.86), thud(0.7, 85), 0, 0.12)
    # ---------- P07 une ville, une tour, un nom, tous ensemble
    f7 = lambda fr: P['n10'] + fr * S['n10']
    for k, (fr, nn) in enumerate(((0.02, 'F5'), (0.14, 'A5'), (0.36, 'C6'), (0.48, 'F6'))):
        A.x(f7(fr), pop(), -0.4 + 0.27 * k, 0.07); A.m(f7(fr) + 0.05, celesta(hz(nn), 1.3), -0.4 + 0.27 * k, 0.10)
    A.m(f7(0.74), pad([hz(n) for n in GOD_PAD[:5]], 3.4, a=0.6, r=2.0, bright=0.5), 0, 0.22)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6']): A.m(f7(0.74) + 0.14 * k, bell(hz(nn), 2.2), -0.3 + 0.2 * k, 0.09)
    # ---------- P08 l'Éternel descendit : la lumière dorée descend
    A.m(M['P08'] + 0.2, pad([hz(n) for n in GOD_PAD], 6.5, a=3.5, r=2.0, bright=0.35, vib=1), 0, 0.28)
    A.x(M['P08'] + 0.3, whoosh(4.6, 400, 3500), 0, 0.06)
    for k, nn in enumerate(['F5', 'A5', 'C6']): A.m(M['P08'] + 4.7 + 0.12 * k, bell(hz(nn), 2.5), 0.1, 0.10)
    # ---------- P09 « ils sont un seul peuple, un même langage… rien ne les empêcherait »
    A.m(P['g01'] - 0.1, pad([hz(n) for n in GOD_PAD], S['g01'] + 2.5, a=1.4, r=2.5, bright=0.35, vib=1), 0, 0.34)
    for k, nn in enumerate(['F5', 'A5', 'C6']): A.m(P['g01'] + 0.2 + k * 0.12, bell(hz(nn), 2.5), 0.2, 0.09)
    t_ = M['P09'] + 0.3; k = 0
    while t_ < P['g01'] + S['g01'] - 0.3:
        A.x(t_, clack(), -0.6 + 0.3 * (k % 5), 0.035); t_ += 0.40 if t_ < at('g01', 0.62) else 0.22; k += 1
    for fr in (None, 0.26, 0.5, 0.74): A.m(M['P09'] + 0.3 if fr is None else at('g01', fr), bell(hz('C6'), 1.4), 0.0, 0.07)
    A.m(at('g01', 0.62), pad([hz(n) for n in ['F3', 'A3', 'C4', 'F4', 'A4']], 3.5, a=2.0, r=1.2, bright=0.45), 0, 0.20)
    # ---------- P10 « descendons, et là confondons leur langage » : les langues se mélangent
    A.m(P['g02'] - 0.1, pad([hz(n) for n in GOD_PAD], S['g02'] + 2.5, a=1.4, r=2.5, bright=0.35, vib=1), 0, 0.34)
    tb = P['g02'] + 0.27 * S['g02']
    for k, nn in enumerate(['C6', 'C#6', 'F#6', 'G6']): A.m(tb + 0.04 * k, bell(hz(nn), 2.2), -0.4 + 0.27 * k, 0.11)
    A.x(tb, whoosh(1.0, 300, 4000), 0, 0.10)
    for j in range(4): A.x(tb + 0.28 + 0.05 * j, clack(), -0.6 + 0.4 * j, 0.09)
    n0 = P['n13']
    for k in range(18):
        tt = tb + 0.4 + 0.33 * k
        if tt < n0 - 0.2: A.x(tt, babble(rng, 3 + k % 3), -0.8 + 0.4 * (k % 5), 0.05)
    for k in range(16):
        nn = ['C6', 'C#6', 'E6', 'F#6', 'G6', 'Bb6', 'B6', 'D7'][(k * 3) % 8]
        A.m(n0 + 0.12 * k, celesta(hz(nn), 0.9), np.sin(k * 0.9) * 0.7, 0.05)
    A.x(n0, whoosh(2.4, 500, 5000), 0, 0.07)
    A.m(n0 + 2.8, pad([hz(n) for n in ['D3', 'F3', 'A3', 'D4']], 4.6, a=1.5, r=2.5, bright=0.2), 0, 0.24)
    # ---------- P11 ils les dispersa : les groupes s'éloignent
    A.x(M['P11'], wind(8.5), 0, 0.07); A.x(M['P11'] + 0.2, murmur(6.0), -0.2, 0.05)
    for k, (tt, nn) in enumerate(((1.0, 'D6'), (2.6, 'A5'), (4.2, 'F5'), (5.8, 'D5'))): A.m(M['P11'] + tt, celesta(hz(nn), 1.8), 0.6 * (-1) ** k, 0.07)
    A.m(at('n14', 0.78), bell(hz('D4'), 4.0), 0, 0.10)
    # ---------- P12 Babel : la confusion, puis la dispersion sur toute la terre
    f12 = lambda fr: P['n15'] + fr * S['n15']
    A.m(f12(0.30), pad([hz(n) for n in ['D3', 'F3', 'Ab3', 'B3']], 3.2, a=0.6, r=2.0, bright=0.25), 0, 0.18)
    for k, nn in enumerate(['D6', 'F6', 'Ab6', 'B6']): A.m(f12(0.30) + 0.12 * k, celesta(hz(nn), 1.4), -0.3 + 0.2 * k, 0.07)
    A.x(f12(0.30), whoosh(1.5, 400, 3500), 0, 0.06)
    for i in range(13): A.m(f12(0.62) + 0.22 * i, celesta(hz(PENTA[(i * 3) % 7]), 1.2), -0.8 + 0.13 * i, 0.05)
    A.x(f12(0.62), wind(4.0), 0, 0.06)
    # ---------- P13 la nuit : l'appel, la question, puis des feux loin les uns des autres
    A.m(M['P13'], pad([hz(n) for n in ['D3', 'A3', 'D4', 'F4']], 8.0, a=2.0, r=2.0, bright=0.2), 0, 0.14)
    ans = M['answer']
    A.refrains()
    A.x(ans, crackle(rng, 3.4), 0, 0.05)
    for k, nn in enumerate(['D5', 'F5', 'A5', 'C6', 'E6']): A.m(ans + 0.35 * k, bell(hz(nn), 3.0), -0.6 + 0.3 * k, 0.10)
    A.m(ans, pad([hz(n) for n in ['D3', 'A3', 'C4', 'F4', 'A4']], 4.0, a=0.5, r=3.0, bright=0.3), 0, 0.22)
