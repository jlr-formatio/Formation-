"""Épisode 23 — musique et bruitages."""
from music_lib import *

def cues(A):
    M, P, S, at, rng = standard(A, 'P13', 'n14', seed=23)
    for k in range(6): A.x(0.4 + 0.75 * k, thud(0.35, 80 + 8 * (k % 3)), (-0.3, 0.3)[k % 2], 0.06)
    A.x(M['P01'], wind(8.0), 0, 0.03)
    A.x(M['P03'], water(1.8), -0.2, 0.035); A.x(M['P03'] + 1.6, water(1.8), 0.2, 0.03); A.x(M['P03'] + 3.4, water(1.8), 0.0, 0.025)
    A.x(M['P04'], wind(M['P05'] - M['P04'] + 1.0), -0.2, 0.035)
    A.m(M['P05'], pad([hz(n) for n in ['D3', 'A3', 'D4', 'F4']], M['P07'] - M['P05'], a=2.0, r=2.0, bright=0.3), 0, 0.14)
    t = M['P05'] + 0.6; k = 0
    while t < M['P07'] - 0.4:
        A.x(t, thud(0.35, 70 + 10 * (k % 3)), (-0.3, 0.3)[k % 2], 0.07); t += 0.72; k += 1
    A.x(at('n06', 0.55), whoosh(0.7, 600, 4500), -0.2, 0.08); chime(A, at('n06', 0.58), ['E6', 'B5'], -0.2, 0.07)
    chime(A, at('n08', 0.25), ['C5', 'E5', 'G5'], -0.2, 0.06)
    chime(A, at('n10', 0.34), ['F5', 'A5', 'C6', 'F6', 'A6'], -0.2, 0.10, dt=0.12, d=3.0)
    A.m(at('n10', 0.3), pad([hz(n) for n in ['F3', 'C4', 'F4', 'A4', 'C5']], S['n10'] * 0.75, a=1.0, r=2.0, bright=0.4, vib=1), 0, 0.22)
    chime(A, at('n10', 0.86), ['C6', 'F6', 'A6'], 0.2, 0.08)
    chime(A, at('n11', 0.76), ['A5', 'C6', 'E6', 'A6'], -0.1, 0.09, dt=0.1)
    chime(A, at('n12', 0.45), ['C5', 'E5', 'G5', 'C6'], 0.0, 0.08, dt=0.08)
    A.x(M['P12'], steps(rng, 4.0, 1.4), 0.0, 0.06)
    for k, n in enumerate(['C5', 'E5', 'G5', 'C6', 'E6']): A.m(M['P12'] + 0.4 + 0.3 * k, celesta(hz(n), 1.6), -0.2 + 0.1 * k, 0.08)
