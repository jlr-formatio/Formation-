"""Épisode 17 — musique et bruitages."""
from music_lib import *

def cues(A):
    M, P, S, at, rng = standard(A, 'P14', 'n16', seed=17)
    for k in range(10): A.x(at('n01', 0.7) + 0.16 * k, pop(700 + 40 * (k % 3), 1500, 0.1), 0.2, 0.045)   # gazouillis, rires
    A.x(0.2, whoosh(1.2, 500, 3000), 0, 0.05)
    chime(A, at('n03', 0.68), ['F5', 'A5', 'C6', 'F6'], 0.0, 0.09)
    chime(A, at('n04', 0.74), ['A5', 'C6', 'F6'], 0.1, 0.10)
    A.x(at('n05', 0.55), whoosh(1.4, 600, 4000), 0, 0.06); pops(A, at('n05', 0.55), 7, 0.14, 420, 0.0, 0.05)
    A.x(at('n06', 0.32), pop(400, 1200, 0.3), 0, 0.10); chime(A, at('n06', 0.34), ['C6', 'E6', 'G6', 'C7'], 0.0, 0.08, inst=celesta)
    A.x(at('n06', 0.36), steps(rng, 1.5, 5.0), 0.5, 0.05)
    for k in range(9): A.x(M['P06'] + k * (at('n07', 0.55) - M['P06']) / 9, pop(600 + 50 * k, 1300, 0.1), -0.5 + k * 0.12, 0.05)
    chime(A, at('n07', 0.55), ['F6', 'C7'], 0.0, 0.12)
    for k in range(8): A.m(at('n09', 0.55) + 0.17 * k, celesta(hz(['G6', 'E6', 'G6', 'E6', 'C6', 'E6', 'G6', 'C7'][k]), 0.6), 0.3, 0.06)
    for k, n in enumerate(['F5', 'G5', 'A5', 'Bb5', 'C6', 'D6', 'E6', 'F6']): A.m(at('n10', 0.04) + 0.16 * k, celesta(hz(n), 0.9), -0.5 + 0.14 * k, 0.09)
    for k in range(20): A.x(at('n11', 0.02) + k * 0.68 * S['n11'] / 20, pop(800 + 30 * k, 1700, 0.07), -0.4 + 0.04 * k, 0.035)
    chime(A, at('n11', 0.78), ['F5', 'A5', 'C6', 'F6'], 0.0, 0.11)
    pops(A, at('n12', 0.45), 7, 0.18, 480, 0.0, 0.05)
    for k in range(6): A.m(at('n13', 0.05) + 0.2 * k, celesta(hz(['E6', 'G6', 'E6', 'C6', 'E6', 'G6'][k]), 0.5), -0.3, 0.05)
    chime(A, at('n13', 0.62), ['C6', 'E6', 'G6', 'C7'], 0.2, 0.08, inst=celesta)
    A.x(M['P13'] + 0.3, whoosh(1.8, 500, 3500), -0.3, 0.06); chime(A, M['P13'] + 2.0, ['F5', 'A5', 'C6', 'F6'], 0.0, 0.11)
    A.x(M['P15'], crackle(rng, 9.0), 0.1, 0.04)
    A.x(M['P02'] + 4.0, crackle(rng, 4.0), 0.0, 0.035)
    A.m(M['P15'], pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4']], 9.0, a=2.0, r=2.0, bright=0.25), 0, 0.14)
