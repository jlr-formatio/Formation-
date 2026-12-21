"""Épisode 21 — musique et bruitages."""
from music_lib import *

def cues(A):
    M, P, S, at, rng = standard(A, 'P13', 'n17', seed=21)
    for k in range(3): A.x(1.0 + 1.3 * k, thud(0.3, 140), 0.0, 0.05)
    A.x(M['P01'], crackle(rng, 3.0), -0.5, 0.02)
    A.m(M['P02'], pad([hz(n) for n in ['D3', 'A3', 'D4', 'F4']], 5.0, a=1.0, r=1.2, bright=0.2), 0, 0.12)
    A.x(at('n03', 0.0), steps(rng, 1.2, 4.0), 0.4, 0.05); A.x(at('n03', 0.8), steps(rng, 1.4, 3.5), 0.5, 0.05)
    A.x(at('n04', 0.55), baa(0.5, 520), 0.4, 0.07); A.x(at('n04', 0.75), baa(0.5, 600), 0.6, 0.06)
    chime(A, at('n06', 0.25), ['D5', 'F#5', 'A5'], 0.3, 0.07)
    A.x(at('n06', 0.62), whoosh(0.9, 700, 3500), 0.2, 0.05)
    A.x(at('n08', 0.0), steps(rng, 1.4, 3.0), 0.4, 0.05)
    for k in range(3): A.x(at('n11', 0.5) + 0.45 * k, pop(500 + 60 * k, 1100, 0.18), 0.0, 0.07)
    A.x(at('n09', 0.7), thud(0.6, 70), 0, 0.09); A.x(at('n12', 0.55), thud(0.5, 80), 0.3, 0.07)
    chime(A, at('n13', 0.3), ['E5', 'G5', 'B5', 'E6'], 0.2, 0.06, inst=celesta)
    A.x(M['P11'] + 0.1, whoosh(1.6, 500, 3800), 0, 0.06); chime(A, M['P11'] + 0.3, ['F5', 'A5', 'C6', 'F6'], 0.0, 0.09)
    pops(A, at('n14', 0.55), 8, 0.12, 500, -0.4, 0.05); pops(A, at('n14', 0.75), 3, 0.25, 700, 0.4, 0.06)
    A.x(at('n16', 0.2), steps(rng, 1.6, 2.6), -0.5, 0.07); A.x(at('n16', 0.72), steps(rng, 2.0, 5.0), 0.5, 0.07)
    A.x(M['P14'], crackle(rng, 9.0), 0.0, 0.04)
