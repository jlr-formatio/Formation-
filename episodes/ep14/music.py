"""Épisode 14 — musique et bruitages (calés sur les plans de shots.py)."""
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
    rng = np.random.RandomState(14)
    at = lambda i, fr: P[i] + fr * S[i]
    # ---------- P01 accroche
    A.m(0, pad([hz(n) for n in ['D3', 'A3', 'D4', 'F4']], M['TITLE'] + 0.6, a=1.2, r=1.0, bright=0.3), 0, 0.2)
    A.x(0.2, wind(6.0), 0, 0.06)
    A.m(1.0, bell(hz('A5'), 2.5), -0.2, 0.08); A.m(2.1, bell(hz('D6'), 2.5), 0.2, 0.08)
    A.x(6.0, baa(), 0.6, 0.05)
    for k, nn in enumerate(['A5', 'C6', 'F6']): A.m(P['n02'] + 0.1 + k * 0.14, celesta(hz(nn), 1.4), 0.0, 0.10)
    A.jingle(M['TITLE'] + 0.15); A.jingle(M['ENDCARD'] + 0.2)
    # ---------- harpe tout au long du récit
    A.harp_bed(M['P02'] - 0.2, M['P03'] + 0.3, gain=0.10)
    A.harp_bed(M['P06'], M['P10'] + 0.3, gain=0.10)
    A.harp_bed(M['P11'], M['P14'], gain=0.09)
    A.harp_bed(M['P14'], M['ENDCARD'] - 0.3, gain=0.08, step=0.5)
    # ---------- P02 les trois personnages apparaissent
    for fr in (0.0, 0.38, 0.66): A.x(at('n03', fr) + 0.05, pop(), -0.4 + fr, 0.08)
    # ---------- Voix de Dieu : nappe dorée
    for g in ('g01', 'g02', 'g03', 'g04'):
        A.m(P[g] - 0.2, pad([hz(n) for n in GOD_PAD], S[g] + 2.0, a=1.2, r=2.2, bright=0.35, vib=1), 0, 0.30)
        for k, nn in enumerate(['F5', 'A5', 'C6']): A.m(P[g] + 0.15 + k * 0.12, bell(hz(nn), 2.5), 0.2, 0.08)
    A.x(P['n04'] - 0.3, whoosh(2.0, 400, 3500), 0, 0.06)
    for k in range(10): A.m(at('g01', 0.72) + 0.22 * k, celesta(hz(PENTA[k % 7]), 0.9), -0.5 + 0.1 * k, 0.06)
    # ---------- P04 la grande nation : petits pops, puis la source
    for k in range(16): A.x(at('g02', 0.05) + 0.06 * k * 3, pop(420 + 30 * (k % 5), 900, 0.12), -0.7 + 0.09 * k, 0.04)
    A.m(at('g02', 0.72), pad([hz(n) for n in ['F4', 'A4', 'C5', 'F5']], 3.2, a=0.8, r=2.0, bright=0.6), 0, 0.16)
    # ---------- P05 les familles s'allument une à une
    for k in range(12): A.m(at('g03', 0.62) + 0.18 * k, celesta(hz(PENTA[(k * 2) % 7]), 1.0), -0.6 + 0.1 * k, 0.07)
    # ---------- P06 les familles apparaissent
    for k in range(6): A.x(at('n05', 0.45) + 0.22 * k, pop(500, 1200), -0.6 + 0.24 * k, 0.07)
    # ---------- P07 / P08 le départ, la marche, l'arrivée
    A.x(M['P07'] + 0.2, steps(rng, S['n06'] + 1.2, 2.4), 0, 0.06)
    A.x(M['P08'] + 0.2, steps(rng, S['n07'] + 1.2, 3.0), 0, 0.05); A.x(M['P08'] + 0.3, wind(9.0), 0, 0.05)
    A.x(M['P08'] + 2.0, baa(), -0.5, 0.05); A.x(M['P08'] + 6.5, baa(), 0.4, 0.05)
    arr = at('n07', 0.74)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6']): A.m(arr + 0.14 * k, bell(hz(nn), 2.4), -0.3 + 0.2 * k, 0.09)
    A.m(arr, pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4']], 3.5, a=0.6, r=2.0, bright=0.5), 0, 0.18)
    # ---------- P09 les chênes de Moré, la ville au loin
    A.x(at('n08', 0.66), pop(300, 700, 0.2), 0.5, 0.07)
    # ---------- P10 « ce pays » : balayage doré
    A.x(P['g04'] + 0.3, whoosh(2.4, 600, 5000), -0.5, 0.06)
    # ---------- P11 la pensée des enfants, puis le silence
    for k in range(14): A.x(at('n10', 0.06) + 0.1 * k, pop(600 + 40 * (k % 4), 1400, 0.1), -0.5 + 0.07 * k, 0.04)
    A.m(at('n10', 0.7), pad([hz(n) for n in ['D3', 'F3', 'A3', 'D4']], 3.5, a=0.8, r=2.0, bright=0.25), 0, 0.18)
    # ---------- P12 l'autel : les pierres, puis le feu
    for k in range(5): A.x(M['P12'] + 0.3 + 0.5 * k, thud(0.4, 110 + 10 * k), -0.3 + 0.15 * k, 0.10)
    A.x(M['P12'] + 3.2, crackle(rng, 2.5), 0.3, 0.06)
    # ---------- P13 les tentes, l'autel, la prière ; la marche vers le midi
    for k in range(3): A.x(at('n12', 0.1) + 0.35 * k, pop(260, 600, 0.2), -0.6 + 0.6 * k, 0.07)
    A.x(at('n12', 0.45), crackle(rng, 3.0), 0.4, 0.05)
    A.m(at('n12', 0.65), pad([hz(n) for n in GOD_PAD[:5]], 4.0, a=0.8, r=2.0, bright=0.5), 0, 0.20)
    A.x(P['n13'], steps(rng, S['n13'] + 1.0, 2.8), 0, 0.05)
    # ---------- P14 le quiz
    A.x(at('n14', 0.25), pop(500, 1300), 0, 0.09)
    for k, nn in enumerate(['C6', 'E6', 'G6']): A.m(at('n14', 0.6) + 0.1 * k, bell(hz(nn), 1.8), 0.1, 0.09)
    A.x(at('n14', 0.78), pop(700, 1600), 0.6, 0.08)
    # ---------- P15 la nuit sous les étoiles
    A.x(M['P15'], crackle(rng, 9.0), 0.1, 0.04)
    A.m(M['P15'], pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4']], 9.0, a=2.0, r=2.0, bright=0.25), 0, 0.14)
    ans = M['answer']
    A.refrains()
    for k, nn in enumerate(['F5', 'A5', 'C6', 'D6', 'F6']): A.m(ans + 0.35 * k, bell(hz(nn), 3.0), -0.6 + 0.3 * k, 0.10)
