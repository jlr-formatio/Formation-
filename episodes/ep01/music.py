"""Épisode 1 — musique et bruitages."""
from audio_lib import *

def cues(A):
    TL = A.TL; M = TL.M; P = TL.place; end = TL.end
    rng = np.random.RandomState(9)
    # nappe grave de l'obscurité, jusqu'à « Dieu dit : »
    dd = end('n07') + 0.6; t = tvec(dd)
    dr = (0.5 * np.sin(2 * np.pi * hz('F2') * t) + 0.35 * np.sin(2 * np.pi * hz('C3') * t) + 0.12 * np.sin(2 * np.pi * hz('F3') * t)) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.11 * t))
    e = np.ones_like(t); e[:int(3 * SR)] = np.linspace(0, 1, int(3 * SR)); e[-int(0.7 * SR):] = np.linspace(1, 0, int(0.7 * SR))
    e *= np.where((t > M['TITLE'] - 0.3) & (t < M['P03'] + 0.5), 0.35, 1.0)
    A.m(0, (dr * e).astype(np.float32), 0, 0.10)
    A.m(0, noise(dd, 2500, 6000) * 0.25 * e, 0, 0.03)
    A.jingle(M['TITLE'] + 0.15); A.jingle(M['ENDCARD'] + 0.2)
    for t0, pan in [(0.55, 0.0), (8.0, -0.25)]:
        for k, (dl, g) in enumerate([(0, 1), (0.23, 0.35), (0.47, 0.15), (0.73, 0.07)]):
            A.x(t0 + dl, drop(), pan * (1 - 0.3 * k), 0.35 * g)
    for k in range(9):
        A.x(M['P03'] + 1.0 + k * 3.1 + rng.rand(), noise(1.8, 150, 900) * swell(int(1.8 * SR), 0.4), rng.uniform(-0.6, 0.6), 0.05)
    # souffle de l'Esprit, de gauche à droite
    d = M['P06'] - M['P05'] + 0.4; n = noise(d, 300, 1400) * swell(int(d * SR), 0.45)
    x = np.linspace(-0.8, 0.8, len(n)); i0 = int(M['P05'] * SR)
    A.sfx[i0:i0 + len(n), 0] += n * np.cos((x + 1) * np.pi / 4) * 1.414 * 0.09
    A.sfx[i0:i0 + len(n), 1] += n * np.sin((x + 1) * np.pi / 4) * 1.414 * 0.09
    for k, nn in enumerate(['C6', 'D6', 'F6', 'A6', 'C7']): A.m(P['n06'] + 0.3 + k * 0.09, harp(hz(nn), 2.0), -0.5 + 0.25 * k, 0.12)
    # la lumière
    ls = M['light']
    A.m(ls - 0.1, pad([hz(n) for n in ['F3', 'A3', 'C4', 'F4', 'A4', 'C5']], 7.5, a=1.6, r=3.0, bright=0.35, vib=1), 0, 0.55)
    A.m(ls + 0.2, pad([hz('F5'), hz('A5'), hz('C6')], 6.0, a=1.8, r=2.5, bright=0.2, vib=1), 0, 0.22)
    A.x(ls, noise(5.0, 5000, 11000) * swell(int(5.0 * SR), 0.45), 0, 0.05)
    for k, nn in enumerate(['F5', 'A5', 'C6', 'F6', 'A6']): A.m(ls + 0.9 + k * 0.12, bell(hz(nn), 3.0), -0.4 + 0.2 * k, 0.10)
    A.harp_bed(M['P07'] - 0.2, M['ENDCARD'] - 0.3, silent=[(M['sus_a'], M['sus_b'])], bright=(M['P12'], M['P14']))
    A.refrains()
    for lid in ['n09', 'n17', 'n20']: A.good_chord(P[lid])
    d = M['P09'] - M['P08'] + 1.0; A.x(M['P08'], noise(d, None, 400) * swell(int(d * SR), 0.5), 0, 0.12)
    A.x(M['P09'] + 0.3, noise(6.5, 400, 2500) * swell(int(6.5 * SR), 0.5), 0.3, 0.05)
    A.x(M['P09'] + 0.3, noise(6.5, None, 250) * swell(int(6.5 * SR), 0.3), 0, 0.10)
    A.x(M['P10'] + 0.6, noise(6.5, None, 700) * swell(int(6.5 * SR), 0.35), 0.5, 0.16)
    A.x(M['P10'] + 0.3, noise(6.5, None, 90) * swell(int(6.5 * SR), 0.5), 0, 0.35)
    A.waves(M['P11'] + 0.5, M['ENDCARD'] - 1)
    for i in range(9): A.x(M['P12'] + 1.35 + i * 0.85, pop(520 + i * 40, 1220 + i * 40), -0.6 + i * 0.15, 0.10)
    d = M['P14'] - M['P13']; r = noise(d, 3000, 9000)
    am = np.abs(np.convolve(rng.randn(len(r)).astype(np.float32), np.ones(4800) / 4800, mode='same')) * 12
    A.x(M['P13'], r * np.clip(am, 0, 1) * swell(len(r), 0.5), -0.3, 0.05)
    A.x(P['n24'], pop(600, 1500, 0.25), 0, 0.10)
    for k, n in enumerate(['F5', 'A5', 'C6', 'A5', 'G5', 'F5']): A.m(M['answer'] + 0.25 + 0.48 * k, bell(hz(n), 2.0), -0.3 + 0.12 * k, 0.16)
