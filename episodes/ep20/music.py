"""Épisode 20 — musique et bruitages."""
from music_lib import *

def cues(A):
    M, P, S, at, rng = standard(A, 'P14', 'n16', seed=20)
    A.x(0.8, whoosh(0.8, 600, 3000), -0.3, 0.05); A.x(3.0, whoosh(1.0, 800, 4000), 0.2, 0.07); chime(A, 4.2, ['C6', 'E6', 'G6'], 0.3, 0.08)
    A.x(M['P01'], crackle(rng, 4.0), 0.3, 0.03)
    chime(A, at('n03', 0.72), ['F5', 'A5', 'C6', 'F6'], 0.1, 0.09)
    for k in range(7): A.x(M['P04'] + 1.0 + k, thud(0.3, 130), -0.2 + 0.07 * k, 0.05)
    A.x(at('g01', 0.22), whoosh(2.0, 400, 2500), 0, 0.05)
    A.x(at('n05', 0.12), pop(420, 1200, 0.3), -0.3, 0.10); A.x(at('n06', 0.1), pop(480, 1300, 0.3), 0.3, 0.10)
    chime(A, at('n06', 0.8), ['A5', 'C6'], 0.0, 0.07, inst=celesta)
    A.x(M['P06'], steps(rng, 3.0, 3.0), -0.4, 0.05); A.x(M['P06'] + 3.0, crackle(rng, 3.0), 0.3, 0.035)
    pops(A, at('n08', 0.08), 4, 0.35, 700, -0.4, 0.05); pops(A, at('n08', 0.7), 3, 0.3, 700, 0.4, 0.05)
    A.x(M['P08'], crackle(rng, d=8.0), 0.1, 0.03); A.x(M['P08'], water(3.0), 0.1, 0.02); A.x(at('n09', 0.45), steps(rng, 1.8, 2.4), -0.5, 0.07)
    A.x(M['P09'], crackle(rng, 4.0), 0.4, 0.04)
    chime(A, at('n11', 0.55), ['D5', 'F#5', 'A5', 'D6'], -0.3, 0.09)
    A.m(M['P11'], pad([hz(n) for n in ['D3', 'A3', 'D4', 'F4']], 4.5, a=1.0, r=1.2, bright=0.2), 0, 0.12)
    A.x(at('n14', 0.75), whoosh(1.3, 500, 3800), 0.0, 0.08); chime(A, at('n14', 0.75) + 1.3, ['C6', 'E6', 'G6', 'C7'], 0.3, 0.08)
    A.x(at('n15', 0.32), steps(rng, 2.5, 2.8), -0.5, 0.06); chime(A, at('n15', 0.62), ['A5', 'E6'], 0.3, 0.07)
    A.x(M['P15'], crackle(rng, 9.0), 0.0, 0.04)
