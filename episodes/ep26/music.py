"""Épisode 26 — musique et bruitages."""
from music_lib import *

def cues(A):
    M, P, S, at, rng = standard(A, 'P09', 'n09', seed=26)
    # accroche : trois jours -> trois notes de célesta, puis l'éclat
    for k, n in enumerate(['C5', 'E5', 'G5']): A.m(0.35 + 0.45 * k, celesta(hz(n), 1.6), -0.3 + 0.3 * k, 0.09)
    chime(A, 1.65, ['C6', 'E6', 'G6', 'C7'], 0.2, 0.08, dt=0.09)
    # P02-P03 : la prison (nappe grave, torche qui crépite), les deux songes
    A.m(M['P02'], pad([hz(n) for n in ['D3', 'F3', 'A3', 'C4']], M['P05'] - M['P02'], a=1.0, r=1.6, bright=0.2), 0, 0.12)
    A.x(M['P02'], crackle(rng, 14.0), 0.0, 0.025)
    A.x(at('n02', 0.55), pop(500, 1300, 0.25), -0.4, 0.07); A.x(at('n02', 0.62), pop(600, 1400, 0.25), 0.4, 0.07)
    chime(A, at('n03', 0.55), ['F5', 'A5', 'C6'], 0.0, 0.06, dt=0.15)
    # P04 : le rêve de l'échanson
    for k, n in enumerate(['A5', 'C6', 'E6', 'A6']): A.m(at('n04', 0.1) + 0.2 * k, celesta(hz(n), 1.4), -0.3 + 0.2 * k, 0.07)
    A.x(at('n04', 0.66), drop(), 0.3, 0.06)
    chime(A, at('n04', 0.84), ['C6', 'E6', 'G6'], 0.2, 0.08)
    # P05 : trois jours (trois tintements), la tête relevée, la coupe
    for k in range(3): A.x(at('n05', 0.1) + 0.5 * k + 0.15, pop(700 + 120 * k, 1500 + 160 * k, 0.2), 0, 0.08)
    A.x(at('n05', 0.5), whoosh(0.6, 500, 3500), 0.2, 0.07)
    chime(A, at('n05', 0.78), ['C6', 'E6', 'G6', 'C7'], 0.2, 0.08)
    # P06 : « souviens-toi de moi »
    A.m(at('n06', 0.1), pad([hz(n) for n in ['D3', 'A3', 'D4', 'F4']], 4.0, a=1.0, r=1.6, bright=0.2), 0, 0.12)
    # P07 : la cour de Pharaon
    chime(A, at('n07', 0.02), ['C5', 'E5', 'G5', 'C6', 'E6'], 0.0, 0.09, dt=0.12, d=2.5)
    A.x(at('n07', 0.4), whoosh(0.8, 500, 3600), 0.0, 0.07)
    # P08 : il l'oublia (cloche grave, vent dans la cellule)
    A.m(M['P08'], pad([hz(n) for n in ['D3', 'F3', 'A3', 'D4']], 5.0, a=1.2, r=2.0, bright=0.15), 0, 0.12)
    A.x(M['P08'], wind(4.4), 0, 0.03)
    A.m(at('n08', 0.55), bell(hz('D3'), 3.0), 0, 0.08)
    chime(A, M['P10'] + 4.2, ['F5', 'A5', 'C6'], 0.0, 0.05)
