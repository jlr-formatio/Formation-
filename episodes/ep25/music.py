"""Épisode 25 — musique et bruitages."""
from music_lib import *

def cues(A):
    M, P, S, at, rng = standard(A, 'P08', 'n07', seed=25)
    # accroche : vingt pièces d'argent qui tintent
    for k in range(20): A.x(0.15 + 0.065 * k + 0.34, pop(1500 + 25 * k, 2700 + 30 * k, 0.08), (-0.4, 0.4)[k % 2], 0.045)
    chime(A, 1.75, ['E6', 'G6', 'B6'], 0.2, 0.07, dt=0.1)
    # P02 : la tunique arrachée
    A.x(at('n02', 0.50), whoosh(0.7, 600, 4200), -0.2, 0.08)
    A.m(at('n02', 0.52), pad([hz(n) for n in ['D3', 'A3', 'D4', 'F4']], 3.6, a=0.8, r=1.5, bright=0.25), 0, 0.13)
    # P03 : la chute dans la citerne (vide)
    A.x(M['P03'] + 0.4, whoosh(0.55, 300, 1800), 0, 0.07)
    A.x(M['P03'] + 0.9, thud(0.6, 62), 0, 0.15)
    A.x(M['P03'] + 1.0, crackle(rng, 1.8), 0.1, 0.03)
    # P04 : repas, puis la caravane
    A.x(M['P04'] + 0.8, steps(rng, 4.0, 1.7), 0.3, 0.035)
    A.x(at('n04', 0.58), growl_camel(0.8), 0.5, 0.06)
    chime(A, at('n04', 0.6), ['A4', 'D5', 'F5'], 0.2, 0.07)
    # P05 : Juda propose
    A.m(M['P05'], pad([hz(n) for n in ['A2', 'E3', 'A3', 'C4']], M['P06'] - M['P05'], a=1.0, r=1.5, bright=0.2), 0, 0.12)
    A.x(at('n05', 0.42), pop(500, 1300, 0.25), 0.0, 0.09)
    # P06 : vingt pièces comptées
    t1 = at('n06', 0.12)
    for k in range(20): A.x(t1 + 0.09 * k + 0.36, pop(1400 + 20 * k, 2500 + 25 * k, 0.08), (0.5, -0.5)[k % 2], 0.045)
    # P07 : la caravane s'éloigne vers l'Égypte
    A.x(M['P07'] + 0.2, steps(rng, 3.2, 1.9), 0.0, 0.035)
    A.x(M['P07'] + 0.3, wind(3.0), 0, 0.03)
    A.m(M['P07'] + 0.2, pad([hz(n) for n in ['D3', 'F3', 'A3', 'D4']], 4.0, a=1.0, r=1.8, bright=0.2), 0, 0.12)
    chime(A, M['P09'] + 4.2, ['F5', 'A5', 'C6'], 0.0, 0.05)
