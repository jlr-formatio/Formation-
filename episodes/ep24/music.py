"""Épisode 24 — musique et bruitages."""
from music_lib import *

def cues(A):
    M, P, S, at, rng = standard(A, 'P12', 'n13', seed=24)
    for k, n in enumerate(['C5', 'E5', 'G5', 'B5', 'C6', 'E6', 'G6', 'B6']): A.m(0.4 + 0.22 * k, celesta(hz(n), 1.4), -0.4 + 0.11 * k, 0.08)
    chime(A, at('n01', 0.55), ['F5', 'A5', 'C6'], 0.0, 0.08)
    A.x(M['P02'] + 1.0, baa(0.8, 380), -0.4, 0.04); A.x(M['P02'] + 4.0, baa(0.7, 430), 0.4, 0.035)
    A.x(at('n04', 0.45), whoosh(0.9, 500, 4000), 0.1, 0.07)
    chime(A, at('n04', 0.47), ['C5', 'E5', 'G5', 'C6', 'E6', 'G6'], 0.1, 0.11, dt=0.09, d=2.5)
    A.m(at('n05', 0.42), pad([hz(n) for n in ['D3', 'A3', 'D4', 'F4']], 4.0, a=1.0, r=1.5, bright=0.25), 0, 0.14)
    A.x(M['P06'] + 0.5, pop(500, 1300, 0.25), 0.0, 0.09)
    A.x(at('n07', 0.62), whoosh(0.8, 500, 3600), 0.0, 0.07); chime(A, at('n07', 0.7), ['A4', 'C#5', 'E5', 'A5'], 0.0, 0.09, dt=0.12)
    for k in range(4): A.x(at('n08', 0.45) + 0.25 * k, thud(0.3, 90 + 6 * k), (-0.4, 0.4)[k % 2], 0.06)
    A.x(at('n09', 0.2), pop(600, 1400, 0.25), 0.0, 0.08)
    A.m(M['P09'], pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4', 'C5']], M['P10'] - M['P09'], a=1.5, r=2.0, bright=0.4), 0, 0.14)
    for k, n in enumerate(['F5', 'G5', 'A5', 'C6', 'D6', 'F6', 'G6', 'A6', 'C7', 'D7', 'F7']):
        A.m(at('n10', 0.3) + 0.16 * k, celesta(hz(n), 1.4), -0.5 + 0.1 * k, 0.07)
    chime(A, at('n10', 0.72) + 1.4, ['F5', 'A5', 'C6', 'F6'], 0.0, 0.08)
    chime(A, at('n12', 0.5), ['C5', 'E5', 'A5'], -0.2, 0.07)
    A.x(M['P11'], crackle(rng, 5.0), 0.2, 0.03)
