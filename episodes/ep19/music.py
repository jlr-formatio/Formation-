"""Épisode 19 — musique et bruitages."""
from music_lib import *

def cues(A):
    M, P, S, at, rng = standard(A, 'P15', 'n17', seed=19)
    for k in range(10): A.x(0.5 + 0.22 * k, pop(520 + 50 * k, 1300, 0.1), -0.5 + 0.1 * k, 0.05)
    for k in range(3): A.x(0.9 + 1.8 * k, water(1.0), 0.0, 0.07)
    chime(A, at('n03', 0.62), ['F5', 'A5', 'C6', 'F6'], 0.3, 0.08)
    A.x(M['P04'], steps(rng, 5.0, 3.2), -0.2, 0.06); A.x(M['P04'] + 0.8, growl_camel(0.6), 0.4, 0.05)
    A.x(at('n05', 0.25), growl_camel(0.8), -0.4, 0.06); A.x(at('n05', 0.3), thud(), -0.3, 0.07)
    chime(A, at('n06', 0.05), ['D5', 'A5', 'D6'], 0.0, 0.07)
    A.x(at('n07', 0.35), water(1.2), 0.2, 0.05); A.x(at('n07', 0.65), pop(600, 1500, 0.22), 0.3, 0.08)
    A.x(at('n08', 0.35), steps(rng, 2.0, 3.0), -0.4, 0.05); chime(A, at('n08', 0.45), ['C6', 'E6', 'G6', 'C7'], -0.3, 0.07, inst=celesta)
    A.x(at('n09', 0.0), steps(rng, 1.3, 5.0), 0.4, 0.06)
    A.x(at('n10', 0.6), water(1.6), 0.1, 0.09)
    k = 0
    t = at('n12', 0.0)
    while t < M['P11'] - 0.6:
        A.x(t + 0.45, water(0.8), 0.1, 0.08); A.x(t + 0.85, steps(rng, 0.8, 5.0), -0.3, 0.05); t += 1.7; k += 1
    A.x(at('n11', 0.6), growl_camel(0.6), 0.5, 0.05)
    chime(A, at('n14', 0.08), ['A5', 'C#6', 'E6', 'A6'], 0.0, 0.10, dt=0.09)
    A.x(at('n15', 0.3), whoosh(1.4, 600, 4000), 0.0, 0.05); chime(A, at('n15', 0.75), ['F5', 'A5', 'C6', 'F6'], 0.2, 0.09)
    A.x(M['P14'] + 0.2, whoosh(1.3, 500, 3500), 0, 0.05); chime(A, M['P14'] + 0.6, ['C5', 'E5', 'G5', 'C6'], 0.0, 0.10, dt=0.08)
    A.x(M['P16'], crackle(rng, 3.0), 0.1, 0.02)
