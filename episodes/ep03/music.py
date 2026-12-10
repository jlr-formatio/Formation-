"""Épisode 3 — musique et bruitages (calés sur les événements de shots.py)."""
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

def splash_snd():
    t = tvec(0.7)
    s = noise(0.7, 700, 7000) * np.exp(-t * 7) * 0.8
    return (s + np.concatenate([pop(320, 130, 0.22), np.zeros(len(t) - int(0.22 * SR), np.float32)]) * 0.7).astype(np.float32)

def roar(d=1.3, f0=120, soft=1.0):
    """Rugissement joyeux de dessin animé (jamais effrayant)."""
    t = tvec(d); f = f0 * (1 + 0.25 * np.sin(np.pi * t / d)) * soft
    ph = 2 * np.pi * np.cumsum(f) / SR
    tone = (np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.35 * np.sin(3 * ph) + 0.2 * np.sin(5 * ph)) * (0.7 + 0.3 * np.sin(2 * np.pi * 22 * t))
    grit = noise(d, 150, 1500) * 0.8
    return ((tone * 0.35 + grit) * swell(len(t), 0.3) * 0.7).astype(np.float32)

def bleat(d=0.85, f0=430):
    """« Mêêê » d'un mouton."""
    t = tvec(d); f = f0 * (1 + 0.06 * np.sin(2 * np.pi * 7.5 * t)) * (1 - 0.08 * t / d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = sum((1 / k) * np.sin(k * ph) for k in range(1, 7))
    s = sosfilt(butter(2, [500, 2600], btype='band', fs=SR, output='sos'), s)
    return (s * swell(len(t), 0.15) * 0.9).astype(np.float32)

def boing(f0=300, f1=700, d=0.3):
    t = tvec(d); f = f0 + (f1 - f0) * np.minimum(1, t / 0.12)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * (1 + 0.3 * np.sin(2 * np.pi * 30 * t))).astype(np.float32)

def rumble(d=2.0):
    return (noise(d, 40, 220) * swell(int(d * SR), 0.5) * 1.5).astype(np.float32)

PENTA = ['C6', 'D6', 'F6', 'G6', 'A6', 'C7', 'D7']
GOD_PAD = ['F3', 'A3', 'C4', 'F4', 'A4', 'C5']

def cues(A):
    TL = A.TL; M = TL.M; P = TL.place; S = TL.SPEECH
    rng = np.random.RandomState(13)
    at = lambda i, fr: P[i] + fr * S[i]
    # ---------- P01 accroche : rugissement, bêlement, « qui ? »
    A.m(0, pad([hz(n) for n in ['F3', 'C4', 'A4']], M['TITLE'] + 0.6, a=1.2, r=1.0, bright=0.3), 0, 0.2)
    tl_, ts_ = at('n01', 0.36), at('n01', 0.72)
    A.x(tl_ - 0.05, roar(1.3), -0.4, 0.30); A.x(tl_ - 0.1, whoosh(0.6, 300, 2500), -0.4, 0.06)
    A.x(ts_ + 0.05, bleat(0.85), 0.4, 0.22); A.x(ts_ - 0.05, pop(400, 900, 0.2), 0.4, 0.08)
    A.x(P['n02'] - 0.1, boing(500, 900, 0.25), 0, 0.08)
    for k, nn in enumerate(['C5', 'F5', 'A5', 'C6']): A.m(P['n02'] + 0.4 + k * 0.12, harp(hz(nn), 1.8), -0.3 + 0.2 * k, 0.12)
    A.x(P['n02'] + 0.4, noise(2.0, 4000, 10000) * swell(int(2.0 * SR), 0.3), 0, 0.03)
    A.jingle(M['TITLE'] + 0.15); A.jingle(M['ENDCARD'] + 0.2)
    # ---------- harpe continue du récit (plus douce au 7e jour)
    A.harp_bed(M['P02'] - 0.2, M['P11'], bright=(M['P04'], M['P05']))
    A.harp_bed(M['P11'], M['ENDCARD'] - 0.3, step=0.55, gain=0.11, silent=[(M['sus_a'], M['sus_b'])])
    A.refrains()
    A.good_chord(at('n08', 0.65))
    # ---------- P02 plantes, poissons, oiseaux ; puis la terre vide
    for k in range(6): A.x(at('n03', 0.25) + k * 0.15, pop(600 + k * 40, 1300 + k * 40, 0.14), -0.5 + k * 0.2, 0.06)
    for fr in (0.45, 0.62): A.x(at('n03', fr) + 0.15, splash_snd(), 0.5, 0.07)
    A.x(at('n03', 0.78), tweet(rng, 3, 2800), 0.4, 0.06)
    A.x(P['n04'] + 1.0, noise(4.0, 300, 2500) * swell(int(4.0 * SR), 0.5), -0.3, 0.06)
    # ---------- P03 parole : la terre frémit
    A.m(P['n05'] - 0.1, pad([hz(n) for n in GOD_PAD], S['g01'] + 4.0, a=1.6, r=2.5, bright=0.35, vib=1), 0, 0.40)
    A.x(P['n05'], noise(5.0, 5000, 11000) * swell(int(5.0 * SR), 0.45), 0, 0.035)
    A.x(at('g01', 0.05), rumble(2.4), 0, 0.12)
    for k, fr in enumerate([0.40, 0.55, 0.72]):
        A.x(at('g01', fr), rumble(1.2), [-0.4, 0, 0.4][k], 0.10)
        A.m(at('g01', fr), bell(hz(['C6', 'F6', 'A6'][k]), 2.5), [-0.4, 0, 0.4][k], 0.10)
    # ---------- P04 les animaux surgissent
    for k in range(2): A.x(P['n06'] + 0.15 + k * 0.35, boing(350, 800, 0.3), [-0.2, 0.3][k], 0.09)
    t0s = [at('n07', 0.10), at('n07', 0.46), at('n07', 0.80)]
    for k, t0 in enumerate(t0s):
        A.x(t0, pop(250, 700, 0.25), [-0.5, 0, 0.4][k], 0.12); A.x(t0, noise(0.5, 300, 3000) * np.exp(-tvec(0.5) * 8), [-0.5, 0, 0.4][k], 0.08)
    A.x(t0s[0] + 0.35, bleat(0.8, 450), -0.5, 0.18); A.x(t0s[0] + 1.4, bleat(0.6, 620), -0.7, 0.12)
    A.x(t0s[1] + 0.8, chirp(5200, 6200, 0.06), 0, 0.05)
    A.x(t0s[2] + 0.3, roar(1.1, 130), 0.4, 0.26)
    for k in range(8): A.x(at('n08', 0.65) + k * 0.12, celesta(hz(PENTA[rng.randint(len(PENTA))]), 1.0), rng.uniform(-0.7, 0.7), 0.05)
    A.x(at('n08', 0.72), boing(300, 650, 0.3), 0, 0.07)
    # ---------- P05 « Faisons l'homme… » : silence attentif, lumière qui grandit
    A.m(P['n09'] - 0.1, pad([hz(n) for n in GOD_PAD], S['g02'] + 6.5, a=1.8, r=3.0, bright=0.4, vib=1), 0, 0.44)
    A.x(P['n09'] + 0.3, pop(700, 1100, 0.15), 0, 0.06)
    for k in range(3): A.x(P['n09'] + 0.6 + k * 0.5 + 1.0, tweet(rng, 2, 3000), -0.4, 0.04)
    A.x(P['g02'], noise(6.0, 4000, 11000) * swell(int(6.0 * SR), 0.6), 0, 0.05)
    # ---------- P06 création de l'homme et de la femme
    for (fr, pan) in [(0.02, -0.4), (0.70, 0.4)]:
        t0 = at('n10', fr)
        A.x(t0 - 0.3, whoosh(1.6, 1500, 7000), pan, 0.05)
        for k, nn in enumerate(['F4', 'A4', 'C5', 'F5', 'A5', 'C6', 'F6']): A.m(t0 + k * 0.08, harp(hz(nn), 2.4), pan, 0.13)
    for fr in (0.36, 0.92): A.m(at('n10', fr), bell(hz('A6'), 2.5), 0, 0.12)
    A.m(at('n10', 0.36) - 0.1, pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4', 'C5']], 6.0, a=0.8, r=2.5, bright=0.45), 0, 0.22)
    A.x(P['n11'] + 0.2, boing(350, 800, 0.3), 0, 0.08); A.x(P['n11'] + 1.0, tweet(rng, 3, 3000), 0.3, 0.06)
    A.x(P['n11'] + 1.7, bleat(0.6, 640), 0.2, 0.10); A.x(P['n11'] + 2.9, roar(0.8, 150, 1.2), -0.6, 0.12)
    # ---------- P07 bénédiction ; lumières sur les collines
    A.m(P['n12'] - 0.1, pad([hz(n) for n in GOD_PAD], S['g03'] + 5.0, a=1.5, r=2.5, bright=0.35, vib=1), 0, 0.40)
    for k in range(6): A.x(P['g03'] + 0.4 + k * 0.5, tweet(rng, 2, 2800 + 150 * k), rng.uniform(-0.6, 0.6), 0.04)
    for k in range(22): A.x(P['n13'] + 0.1 + k * (S['n13'] * 0.85 / 22), celesta(hz(PENTA[k % 7]) * (1 if k < 11 else 0.5), 1.0), -0.7 + 0.065 * k, 0.05)
    # ---------- P08 diriger et prendre soin
    n14 = P['n14']; D = S['n14']
    for k, dt in enumerate([-0.2, 0.5, 3.6]): A.x(n14 + 0.30 * D + dt + 0.15, splash_snd(), [0, -0.2, -0.4][k], 0.07)
    A.x(n14 + 0.40 * D, tweet(rng, 4, 3000), 0.3, 0.06)
    A.x(n14 + 0.50 * D - 0.4, noise(1.2, 200, 1200) * swell(int(1.2 * SR), 0.5), 0.5, 0.05)
    A.x(n14 + 0.50 * D + 0.4, bleat(0.5, 700), 0.4, 0.08)
    A.x(n14 + 0.72 * D, roar(1.4, 70, 0.8) * 0.5, 0.2, 0.10)   # ronronnement
    for k in range(6): A.x(n14 + 0.88 * D + k * 0.12, celesta(hz(PENTA[k]), 1.0), -0.5 + 0.2 * k, 0.05)
    # ---------- P09 nourriture
    A.x(at('n15', 0.50), pop(400, 1000, 0.2), -0.4, 0.09)
    for k, nn in enumerate(['C6', 'F6', 'A6']): A.m(at('n15', 0.50) + k * 0.1, celesta(hz(nn), 1.2), -0.4, 0.07)
    A.x(at('n15', 0.78), pop(900, 500, 0.15), 0.3, 0.10)
    for k in range(10): A.x(P['n16'] + 0.3 + k * 0.32, noise(0.06, 2000, 6000), [-0.5, 0.5][k % 2], 0.05)
    # ---------- P10 « très bon ! »
    vb = at('n17', 0.78)
    A.m(vb - 0.15, pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4', 'C5', 'F5']], 4.0, a=0.4, r=2.2, bright=0.55), 0, 0.36)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6', 'A6', 'C7']): A.m(vb + k * 0.09, bell(hz(nn), 2.5), -0.5 + 0.2 * k, 0.12)
    for k in range(6): A.x(vb + 0.05 * k, boing(300 + 40 * k, 700 + 60 * k, 0.25), -0.6 + 0.24 * k, 0.05)
    A.x(vb, roar(0.9, 150, 1.2), 0.5, 0.10); A.x(vb + 0.2, splash_snd(), -0.2, 0.06); A.x(vb + 0.3, tweet(rng, 3, 3200), 0.3, 0.05)
    # ---------- P11 repos du 7e jour
    A.x(at('n20', 0.15), roar(1.6, 85, 0.7) * 0.6, 0.4, 0.12)   # bâillement
    A.m(P['n19'], pad([hz(n) for n in ['F3', 'C4', 'A4']], 9.0, a=2.5, r=3.0, bright=0.25), 0, 0.18)
    A.x(M['P11'] + 0.5, noise(10.0, 300, 2000) * swell(int(10.0 * SR), 0.5), 0, 0.03)
    for k in range(3): A.x(P['n21'] + 0.8 + k * 1.1, chirp(2400, 3000, 0.09), -0.3, 0.03)
    # ---------- P12 bénédiction du 7e jour, puis fin
    A.m(M['P12'] + 0.2, pad([hz(n) for n in GOD_PAD], S['n22'] + 3.5, a=1.5, r=2.5, bright=0.35, vib=1), 0, 0.30)
    A.x(P['n23'] + 0.5, roar(1.0, 140, 1.1), -0.5, 0.14)
    for k in range(3): A.x(P['n23'] + 0.6 + k * 0.4, tweet(rng, 3, 2800 + 200 * k), [-0.5, 0.5, -0.6][k], 0.06)
    A.x(P['n24'], boing(350, 800, 0.3), 0, 0.07); A.x(P['n25'] + 0.1, bleat(0.5, 650), 0.5, 0.09)
    ans = M['answer']
    A.x(ans + 0.3, boing(350, 800, 0.3), 0.5, 0.07); A.x(ans + 0.6, boing(320, 760, 0.3), 0, 0.07)
    for k, n in enumerate(['F5', 'A5', 'C6', 'A5', 'G5', 'F5']): A.m(ans + 0.25 + 0.48 * k, bell(hz(n), 2.0), -0.3 + 0.12 * k, 0.16)
