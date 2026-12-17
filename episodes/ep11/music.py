"""Épisode 11 — musique et bruitages (calés sur les événements de shots.py)."""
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

def rain_snd(d):
    return (noise(d, 1500, 9000) * 0.7 + noise(d, 200, 900) * 0.3).astype(np.float32)

def coo(d=0.45, f0=430):
    """Roucoulement doux de la colombe."""
    t = tvec(d); f = f0 * (1 - 0.18 * t / d) * (1 + 0.03 * np.sin(2 * np.pi * 9 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    return ((np.sin(ph) + 0.3 * np.sin(2 * ph)) * np.sin(np.pi * t / d) ** 0.8 * 0.5).astype(np.float32)

def caw(d=0.3, f0=520):
    """Croassement bref (sans méchanceté)."""
    t = tvec(d); f = f0 * (1 - 0.35 * t / d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = sum((1 / k) * np.sin(k * ph) for k in range(1, 6)) * (0.6 + 0.4 * np.sin(2 * np.pi * 70 * t))
    s = sosfilt(butter(2, [400, 3000], btype='band', fs=SR, output='sos'), s)
    return (s * np.sin(np.pi * t / d) ** 0.5 * 0.5).astype(np.float32)

def creak(d=0.6):
    return (noise(d, 120, 900) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 11 * tvec(d)))) * swell(int(d * SR), 0.5)).astype(np.float32)

def thud(d=0.25):
    t = tvec(d)
    return ((noise(d, 800, 4000) * 0.5 + np.sin(2 * np.pi * 200 * t) * 0.6) * np.exp(-t * 28)).astype(np.float32)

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

def fire(d=2.0):
    return (noise(d, 300, 3000) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 7 * tvec(d)))) * swell(int(d * SR), 0.3) * 0.7).astype(np.float32)

def boing(f0=300, f1=700, d=0.3):
    t = tvec(d); f = f0 + (f1 - f0) * np.minimum(1, t / 0.12)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * (1 + 0.3 * np.sin(2 * np.pi * 30 * t))).astype(np.float32)

GOD_PAD = ['F3', 'A3', 'C4', 'F4', 'A4', 'C5']
PENTA = ['C6', 'D6', 'E6', 'G6', 'A6', 'C7', 'D7']

def cues(A):
    TL = A.TL; M = TL.M; P = TL.place; S = TL.SPEECH
    rng = np.random.RandomState(11)
    at = lambda i, fr: P[i] + fr * S[i]
    # ---------- P01 accroche : le soir, la colombe et sa feuille
    A.m(0, pad([hz(n) for n in ['F3', 'C4', 'A4']], M['TITLE'] + 0.6, a=1.2, r=1.0, bright=0.35), 0, 0.2)
    A.x(0.3, wind(5.0), 0, 0.05); A.x(1.0, coo(0.45, 440), 0.4, 0.10); A.x(2.4, coo(0.4, 400), 0.2, 0.08)
    for k, nn in enumerate(['A5', 'C6', 'F6']): A.m(P['n02'] + 0.1 + k * 0.14, celesta(hz(nn), 1.4), 0.0, 0.10)
    A.jingle(M['TITLE'] + 0.15); A.jingle(M['ENDCARD'] + 0.2)
    # ---------- harpe : paisible, puis plus lumineuse après la terre sèche
    A.harp_bed(M['P02'] - 0.2, M['P09'], gain=0.10)
    A.harp_bed(M['P09'], M['ENDCARD'] - 0.3, gain=0.12)
    # ---------- P02 Dieu se souvint ; un vent
    A.m(P['n03'] - 0.1, pad([hz(n) for n in GOD_PAD], 6.0, a=1.4, r=2.5, bright=0.35, vib=1), 0, 0.36)
    A.x(at('n03', 0.55), wind(3.4), 0, 0.12)
    for k, nn in enumerate(['F5', 'A5', 'C6']): A.m(at('n03', 0.2) + k * 0.12, bell(hz(nn), 2.5), 0.2, 0.10)
    # ---------- P03 les sources se ferment ; la pluie cesse ; les eaux se retirent
    A.x(M['P03'], rain_snd(3.0) * swell(int(3.0 * SR), 0.15), 0, 0.08)
    for fr in (0.18, 0.3): A.x(at('n04', fr), pop(200, 110, 0.4), 0.0, 0.10)
    A.x(at('n04', 0.6), noise(3.0, 100, 900) * swell(int(3.0 * SR), 0.5), 0, 0.05)
    A.m(at('n04', 0.5), pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4']], 4.0, a=1.0, r=2.0, bright=0.4), 0, 0.18)
    # ---------- P04 l'arche s'arrête ; les sommets apparaissent
    A.x(M['P04'] + 3.5, creak(0.7), 0, 0.12); A.x(M['P04'] + 4.15, thud(0.3) * 1.4, 0, 0.18)
    for k, nn in enumerate(['E6', 'G6', 'A6', 'C7']): A.m(at('n06', 0.05 + 0.2 * k), celesta(hz(nn), 1.0), -0.5 + 0.35 * k, 0.09)
    # ---------- P05 quarante jours ; la fenêtre ; le corbeau
    for k in range(2): A.x(M['P05'] + 0.3 + 1.4 * k, whoosh(1.2, 400, 2500), -0.3 + 0.6 * k, 0.05)
    A.x(M['P05'] + 3.0, creak(0.8), 0, 0.12)
    for tt in (4.7, 6.6): A.x(M['P05'] + tt, caw(0.3, 520), 0.4, 0.07)
    A.x(M['P05'] + 4.5, whoosh(0.6, 1500, 5000), 0.3, 0.05)
    # ---------- P06 la première colombe : elle part, ne trouve pas, revient
    A.x(M['P06'] + 1.2, coo(0.4, 430), 0.0, 0.10); A.x(M['P06'] + 1.5, whoosh(0.7, 1500, 5000), 0.3, 0.05)
    A.m(M['P06'] + 5.3, pad([hz(n) for n in ['D3', 'F3', 'A3', 'D4']], 4.5, a=1.0, r=2.5, bright=0.25), 0, 0.16)
    A.x(M['P06'] + 7.0, coo(0.5, 340), 0.0, 0.07)
    A.m(M['P06'] + 10.4, pad([hz(n) for n in ['F3', 'A3', 'C4', 'F4']], 3.5, a=0.8, r=2.0, bright=0.4), 0, 0.18)
    A.m(M['P06'] + 11.7, bell(hz('A5'), 2.5), 0, 0.10); A.x(M['P06'] + 11.5, coo(0.4, 470), 0.0, 0.09)
    # ---------- P07 sept jours ; la seconde colombe ; la feuille d'olivier
    for k in range(7): A.m(M['P07'] + 0.3 + 0.3 * k, celesta(hz(PENTA[k]), 1.0), -0.6 + 0.2 * k, 0.08)
    A.x(M['P07'] + 3.1, coo(0.4, 430), 0.0, 0.09); A.x(M['P07'] + 3.3, whoosh(0.7, 1500, 5000), 0.3, 0.05)
    A.m(M['P07'] + 4.0, pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4']], 5.0, a=1.2, r=2.5, bright=0.35), 0, 0.2)
    for k, nn in enumerate(['A5', 'C6', 'F6', 'A6']): A.m(M['P07'] + 5.6 + k * 0.16, celesta(hz(nn), 1.6), 0.3, 0.12)
    A.x(M['P07'] + 7.4, coo(0.45, 470), 0.0, 0.09)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6']): A.m(M['P07'] + 8.5 + k * 0.12, bell(hz(nn), 2.5), 0.0, 0.14)
    # ---------- P08 sept autres jours ; elle ne revint plus
    for k in range(7): A.m(M['P08'] + 0.2 + 0.24 * k, celesta(hz(PENTA[k]), 0.9), -0.6 + 0.2 * k, 0.07)
    A.x(M['P08'] + 2.2, coo(0.4, 430), 0.0, 0.08); A.x(M['P08'] + 2.5, whoosh(0.8, 1500, 5000), 0.3, 0.05)
    A.m(M['P08'] + 4.3, pad([hz(n) for n in ['D3', 'A3', 'D4']], 3.5, a=1.5, r=2.0, bright=0.2), 0, 0.14)
    # ---------- P09 la couverture ôtée ; la terre sèche
    A.x(M['P09'] + 0.3, creak(1.0), 0, 0.12); A.x(M['P09'] + 0.6, whoosh(1.2, 300, 2000), 0.4, 0.06)
    A.m(M['P09'] + 1.8, celesta(hz('A5'), 1.2), 0.0, 0.10)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6']): A.m(M['P09'] + 2.9 + k * 0.1, bell(hz(nn), 3.0), 0.0, 0.14)
    A.m(M['P09'] + 2.9, pad([hz(n) for n in ['F3', 'A3', 'C4', 'F4', 'A4']], 5.0, a=1.0, r=3.0, bright=0.5), 0, 0.26)
    for k, tt in enumerate((3.4, 4.7, 5.9)): A.x(M['P09'] + tt, tweet(rng, 4, 2800 + 200 * k), 0.4 - 0.4 * k, 0.05)
    # ---------- P10 Dieu parle ; la porte ; la sortie de l'arche
    A.m(P['g01'] - 0.1, pad([hz(n) for n in GOD_PAD], S['g01'] + 2.5, a=1.2, r=3.0, bright=0.35, vib=1), 0, 0.40)
    A.x(M['P10'] + 4.2, creak(1.0), 0.2, 0.12); A.x(M['P10'] + 5.2, thud(0.3), 0.2, 0.12)
    for k in range(8): A.x(M['P10'] + 9.5 + 0.4 * k, noise(0.08, 300, 1500), 0.4, 0.05)
    A.x(M['P10'] + 10.0, roar(0.8, 150, 1.2), 0.5, 0.07); A.x(M['P10'] + 11.2, bleat(0.6), 0.5, 0.09)
    for k in range(3): A.x(M['P10'] + 10.7 + 0.35 * k, tweet(rng, 3, 3000), 0.3, 0.05)
    # ---------- P11 l'autel ; l'odeur agréable
    for k in range(5): A.x(M['P11'] + 1.0 + 0.55 * k, thud(0.25), 0.2, 0.10)
    A.x(M['P11'] + 3.9, fire(6.0), 0.2, 0.07)
    A.m(P['n17'] - 0.1, pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4', 'C5']], S['n17'] + 1.5, a=0.8, r=2.5, bright=0.5), 0, 0.30)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6']): A.m(P['n17'] + 0.4 + k * 0.15, bell(hz(nn), 2.5), 0.3, 0.10)
    # ---------- P12 « Je ne maudirai plus la terre » : la terre fleurit
    A.m(P['g02'] - 0.1, pad([hz(n) for n in GOD_PAD], S['g02'] + 2.5, a=1.5, r=3.0, bright=0.3, vib=1), 0, 0.36)
    for k in range(15): A.m(M['P12'] + 2.0 + 0.28 * k, celesta(hz(PENTA[k % 7]), 0.8), -0.7 + 0.1 * k, 0.05)
    A.x(M['P12'] + 4.0, bleat(0.6, 520), -0.4, 0.07)
    for k, tt in enumerate((5.4, 7.2, 9.0)): A.x(M['P12'] + tt, tweet(rng, 3, 3000 + 150 * k), 0.4 - 0.4 * k, 0.05)
    # ---------- P13 les saisons
    A.m(P['g03'] - 0.1, pad([hz(n) for n in GOD_PAD], S['g03'] + 2.0, a=1.5, r=3.0, bright=0.3, vib=1), 0, 0.34)
    for k in range(6): A.m(M['P13'] + 3.9 + 0.2 * k, celesta(hz(PENTA[k]), 0.8), -0.5 + 0.2 * k, 0.05)
    A.x(M['P13'] + 4.9, wind(2.0), 0, 0.08); A.m(M['P13'] + 5.2, bell(hz('E7'), 2.0), 0.3, 0.05)
    A.m(M['P13'] + 6.0, pad([hz(n) for n in ['D3', 'A3', 'D4', 'F#4']], 2.5, a=1.0, r=1.5, bright=0.6), 0, 0.12)
    for k, nn in enumerate(['A6', 'F6', 'D6', 'A5']): A.m(M['P13'] + 8.8 + 0.4 * k, celesta(hz(nn), 1.0), 0.0, 0.07)
    # ---------- P14 fin
    ans = M['answer']
    A.refrains()
    for k, nn in enumerate(['F5', 'A5', 'C6']): A.m(ans + 0.1 + k * 0.1, bell(hz(nn), 2.5), 0.2, 0.10)
    for k, n in enumerate(['F5', 'A5', 'C6', 'A5', 'G5', 'F5']): A.m(ans + 0.25 + 0.48 * k, bell(hz(n), 2.0), -0.3 + 0.12 * k, 0.14)
