"""Épisode 12 — musique et bruitages (calés sur les événements de shots.py)."""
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

def rumble(d=2.5):
    """Grondement lointain d'un orage qui s'éloigne (doux, sans éclair)."""
    t = tvec(d)
    return ((noise(d, 40, 240) * (0.7 + 0.3 * np.sin(2 * np.pi * 3.3 * t))) * swell(len(t), 0.25)).astype(np.float32)

def wave_snd(d=2.2):
    """Une vague qui se lève puis s'apaise."""
    return (noise(d, 150, 2200) * swell(int(d * SR), 0.45)).astype(np.float32)

def bleat(d=0.7, f0=450):
    t = tvec(d); f = f0 * (1 + 0.06 * np.sin(2 * np.pi * 7.5 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = sum((1 / k) * np.sin(k * ph) for k in range(1, 7))
    s = sosfilt(butter(2, [500, 2600], btype='band', fs=SR, output='sos'), s)
    return (s * swell(len(t), 0.15) * 0.9).astype(np.float32)

def roar(d=1.0, f0=130, soft=1.0):
    t = tvec(d); f = f0 * (1 + 0.25 * np.sin(np.pi * t / d)) * soft
    ph = 2 * np.pi * np.cumsum(f) / SR
    tone = (np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.35 * np.sin(3 * ph)) * (0.7 + 0.3 * np.sin(2 * np.pi * 22 * t))
    return ((tone * 0.35 + noise(d, 150, 1500) * 0.8) * swell(len(t), 0.3) * 0.7).astype(np.float32)

def boing(f0=300, f1=700, d=0.3):
    t = tvec(d); f = f0 + (f1 - f0) * np.minimum(1, t / 0.12)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * (1 + 0.3 * np.sin(2 * np.pi * 30 * t))).astype(np.float32)

GOD_PAD = ['F3', 'A3', 'C4', 'F4', 'A4', 'C5']
PENTA = ['C6', 'D6', 'E6', 'G6', 'A6', 'C7', 'D7']

def cues(A):
    TL = A.TL; M = TL.M; P = TL.place; S = TL.SPEECH
    rng = np.random.RandomState(12)
    at = lambda i, fr: P[i] + fr * S[i]
    # ---------- P01 accroche : des nuages s'amassent… puis un rayon d'or
    A.m(0, pad([hz(n) for n in ['D3', 'F3', 'A3', 'D4']], M['TITLE'] + 0.6, a=1.2, r=1.0, bright=0.3), 0, 0.2)
    A.x(0.2, wind(5.5), 0, 0.07); A.x(1.0, rumble(3.0), 0, 0.10)
    for k, nn in enumerate(['A5', 'C6', 'F6']): A.m(P['n02'] + 0.1 + k * 0.14, celesta(hz(nn), 1.4), 0.0, 0.10)
    A.m(P['n02'] + 0.2, pad([hz(n) for n in ['F3', 'A3', 'C4', 'F4']], 3.5, a=0.8, r=2.0, bright=0.4), 0, 0.2)
    A.jingle(M['TITLE'] + 0.15); A.jingle(M['ENDCARD'] + 0.2)
    # ---------- harpe : paisible, puis plus lumineuse quand l'arc paraît
    A.harp_bed(M['P02'] - 0.2, M['P08'], gain=0.10)
    A.harp_bed(M['P08'], M['ENDCARD'] - 0.3, gain=0.12)
    # ---------- P02 Dieu parle à Noé et à ses fils
    A.m(P['n03'] - 0.1, pad([hz(n) for n in GOD_PAD], S['n03'] + S['g01'] + 2.5, a=1.4, r=2.5, bright=0.35, vib=1), 0, 0.34)
    for k, nn in enumerate(['F5', 'A5', 'C6']): A.m(P['g01'] + 0.2 + k * 0.12, bell(hz(nn), 2.5), 0.2, 0.10)
    # ---------- P03 alliance ; postérité : la foule des descendants apparaît
    for k in range(10): A.m(M['P03'] + 3.9 + 0.13 * k, celesta(hz(PENTA[k % 7]), 0.8), -0.5 + 0.11 * k, 0.05)
    # ---------- P04 oiseaux, bétail, tous les animaux de la terre
    for k, tt in enumerate((0.38, 0.45)): A.x(at('n05', tt), tweet(rng, 3, 3000 + 200 * k), 0.4 - 0.4 * k, 0.06)
    A.x(at('n05', 0.55), bleat(0.6, 470), -0.4, 0.09); A.x(at('n05', 0.72), roar(0.9, 140, 1.1), 0.5, 0.07)
    A.x(at('n05', 0.82), bleat(0.5, 520), 0.0, 0.06)
    # ---------- P05 toute chair : une onde de lumière traverse chacun
    t0 = at('n06', 0.50)
    for k in range(8): A.m(t0 + 0.17 * k, celesta(hz(PENTA[k % 7]), 0.9), -0.7 + 0.2 * k, 0.07)
    for k in range(7): A.m(t0 + 1.5 + 0.16 * k, celesta(hz(PENTA[(k + 2) % 7]), 0.9), -0.6 + 0.2 * k, 0.06)
    A.m(at('n06', 0.8), bell(hz('F6'), 2.5), 0.0, 0.10)
    # ---------- P06 la promesse : plus de déluge ; les vagues s'éteignent
    A.m(P['g02'] - 0.1, pad([hz(n) for n in GOD_PAD], S['g02'] + 2.5, a=1.5, r=3.0, bright=0.3, vib=1), 0, 0.36)
    for k, fr in enumerate((0.20, 0.34, 0.48, 0.60)):
        A.x(at('g02', fr), wave_snd(2.2), -0.5 + 0.35 * k, 0.09)
        A.m(at('g02', fr) + 1.0, celesta(hz(PENTA[(2 * k) % 7]), 1.2), -0.5 + 0.35 * k, 0.09)
    A.m(at('g02', 0.78), pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4']], 4.0, a=1.0, r=2.5, bright=0.45), 0, 0.18)
    # ---------- P07 un signe : on lève les yeux
    for k, nn in enumerate(['C6', 'E6', 'G6', 'C7']): A.m(at('n07', 0.44) + 0.16 * k, celesta(hz(nn), 1.4), -0.3 + 0.2 * k, 0.08)
    # ---------- P08 « j'ai placé mon arc dans la nue » : glissando de célesta pendant que l'arc se dessine
    A.m(P['g03'] - 0.1, pad([hz(n) for n in GOD_PAD], S['g03'] + 2.0, a=1.5, r=3.0, bright=0.3, vib=1), 0, 0.34)
    ta = at('g03', 0.26)
    for k, nn in enumerate(['F5', 'G5', 'A5', 'C6', 'D6', 'F6', 'G6', 'A6', 'C7']): A.m(ta + 0.45 * k, celesta(hz(nn), 1.3), -0.7 + 0.17 * k, 0.09)
    n8 = P['n08']
    A.m(n8 + 2.6, pad([hz(n) for n in ['F3', 'A3', 'C4', 'F4', 'A4']], 5.0, a=0.5, r=3.0, bright=0.6), 0, 0.26)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6']): A.m(n8 + 2.6 + k * 0.1, bell(hz(nn), 3.0), 0.0, 0.14)
    for k, nn in enumerate(['A6', 'C7', 'F7', 'C7', 'A6']): A.m(n8 + 3.0 + 0.16 * k, celesta(hz(nn), 1.0), -0.4 + 0.2 * k, 0.07)
    # ---------- P09 nuages qui s'amassent ; l'arc paraît ; « je me souviendrai »
    A.x(M['P09'] + 0.8, rumble(3.2), 0, 0.09); A.x(M['P09'] + 0.6, wind(3.5), 0, 0.05)
    A.m(M['P09'] + 0.6, pad([hz(n) for n in ['D3', 'A3', 'D4']], 4.0, a=1.0, r=2.0, bright=0.2), 0, 0.14)
    ta9 = at('g04', 0.44)
    for k, nn in enumerate(['A5', 'C6', 'F6', 'A6']): A.m(ta9 + 0.14 * k, celesta(hz(nn), 1.5), -0.2 + 0.2 * k, 0.11)
    A.m(P['g04'] + S['g04'] * 0.44, pad([hz(n) for n in GOD_PAD], S['g04'] * 0.56 + 2.5, a=0.8, r=3.0, bright=0.4, vib=1), 0, 0.30)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6', 'A6']): A.m(at('g04', 0.66) + 0.3 * k, bell(hz(nn), 2.5), -0.5 + 0.25 * k, 0.12)
    # ---------- P10 Dieu regarde l'arc ; l'alliance qui ne finira jamais
    A.m(M['P10'] + 0.2, pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4', 'C5']], S['n09'] + 1.5, a=0.8, r=2.5, bright=0.5), 0, 0.30)
    for k, nn in enumerate(['C6', 'E6', 'G6', 'C7', 'E7']): A.m(M['P10'] + 0.3 + 0.18 * k, celesta(hz(nn), 1.4), -0.4 + 0.2 * k, 0.09)
    A.m(at('n09', 0.62), bell(hz('F6'), 4.0), 0.0, 0.13)
    # ---------- P11 « Tel est le signe » ; pour Noé, sa famille, tous les êtres vivants
    A.m(P['g05'] - 0.1, pad([hz(n) for n in GOD_PAD], S['g05'] + 2.5, a=1.2, r=3.0, bright=0.35, vib=1), 0, 0.36)
    A.m(at('n11', 0.06), bell(hz('F5'), 2.0), -0.3, 0.12)
    for k in range(7): A.m(at('n11', 0.30) + 0.1 * k, bell(hz(['A5', 'C6', 'E6', 'F6', 'A6', 'C7', 'E7'][k]), 1.6), -0.6 + 0.2 * k, 0.08)
    for k in range(6): A.m(at('n11', 0.55) + 0.13 * k, celesta(hz(PENTA[k]), 1.0), 0.1 + 0.1 * k, 0.07)
    A.x(at('n11', 0.56), bleat(0.5, 480), -0.3, 0.06); A.x(at('n11', 0.7), roar(0.8, 150, 1.0), 0.4, 0.05)
    for k, tt in enumerate((1.0, 3.5)): A.x(M['P11'] + tt, tweet(rng, 3, 3000 + 200 * k), 0.3 - 0.3 * k, 0.05)
    # ---------- P12 « souviens-toi de la promesse » : soir doré
    for k, tt in enumerate((0.9, 2.4, 3.9)): A.x(M['P12'] + tt, tweet(rng, 3, 2900 + 150 * k), 0.4 - 0.4 * k, 0.05)
    for k, nn in enumerate(['A5', 'C6', 'F6', 'A6']): A.m(at('n12', 0.62) + 0.2 * k, celesta(hz(nn), 1.6), -0.3 + 0.2 * k, 0.09)
    A.m(at('n12', 0.62), pad([hz(n) for n in ['F3', 'A3', 'C4', 'F4']], 4.0, a=0.6, r=2.5, bright=0.5), 0, 0.2)
    # ---------- P13 fin : la mer est calme ; réponse
    ans = M['answer']
    A.refrains()
    A.x(ans, wave_snd(2.0), 0, 0.08)
    for k, nn in enumerate(['F5', 'A5', 'C6']): A.m(ans + 0.1 + k * 0.1, bell(hz(nn), 2.5), 0.2, 0.10)
    for k, n in enumerate(['F5', 'A5', 'C6', 'A5', 'G5', 'F5']): A.m(ans + 0.25 + 0.48 * k, bell(hz(n), 2.0), -0.3 + 0.12 * k, 0.14)
