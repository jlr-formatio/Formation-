"""Épisode 22 — musique et bruitages."""
from music_lib import *

def cues(A):
    M, P, S, at, rng = standard(A, 'P13', 'n12', seed=22)
    for k, n in enumerate(['C5', 'E5', 'G5', 'C6', 'E6', 'G6']): A.m(0.3 + 0.22 * k, celesta(hz(n), 1.4), -0.3 + 0.12 * k, 0.08)
    A.x(M['P02'], steps(rng, 6.0, 2.6), 0.0, 0.06); A.x(M['P02'], wind(7.0), 0.2, 0.03)
    A.x(at('n03', 0.55), thud(0.6, 85), -0.3, 0.09)
    A.m(M['P04'], pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4', 'C5']], 9.0, a=2.0, r=2.0, bright=0.35), 0, 0.14)
    for k, n in enumerate(['F4', 'A4', 'C5', 'F5', 'A5', 'C6', 'F6', 'A6']): A.m(at('n04', 0.3) + 0.33 * k, celesta(hz(n), 1.6), -0.4 + 0.11 * k, 0.09)
    k = 0; t = M['P05'] + 0.4
    while t < M['P06'] - 0.5:
        A.m(t, celesta(hz(['C6', 'D6', 'E6', 'G6', 'E6', 'D6'][k % 6]), 1.0), 0.4 if k % 2 else -0.4, 0.05); t += 0.55; k += 1
    A.x(at('g02', 0.36), whoosh(1.5, 500, 3800), 0.3, 0.05); A.x(at('g02', 0.68), whoosh(1.5, 500, 3800), -0.3, 0.05)
    chime(A, at('g02', 0.55), ['A5', 'C6', 'F6'], 0.3, 0.07)
    A.x(M['P08'] + 0.4, pop(500, 1300, 0.25), 0.0, 0.09)
    A.x(M['P09'] + 0.1, whoosh(1.4, 500, 4200), 0, 0.07)
    A.x(at('n09', 0.15) + 0.9, thud(0.6, 90), 0.2, 0.10); A.x(at('n09', 0.66), water(1.8), 0.2, 0.04)
    chime(A, at('n09', 0.7), ['E5', 'A5', 'C#6', 'E6'], 0.2, 0.07)
    chime(A, at('n10', 0.45), ['F5', 'A5', 'C6', 'F6'], 0.0, 0.10)
    chime(A, at('n11', 0.72), ['C5', 'E5', 'G5', 'C6'], 0.0, 0.08, dt=0.08)
    A.x(M['P14'], crackle(rng, 8.0), 0.2, 0.035)
