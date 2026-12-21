"""Épisode 17 — Genèse 21.1-7 : plans dessinés (P01..P15). La naissance d'Isaac, le rire de Sara.
Dieu jamais représenté (lumière dorée) ; aucun texte dans les dessins ; aucun zoom ; pudeur."""
from scenes import *

def mother(ctx, x, y, s, t, em='joie', talk=0.0, baby=1.0, facing=1, look=(0.3, 0.4), tilt=0.0):
    holding(ctx, draw_sarai, x, y, s, t, baby=baby, emotion=em, talk=talk, facing=facing, look=look, tilt=tilt, ph=0.4)

def father(ctx, x, y, s, t, em='joie', facing=-1, pose='down', look=(0.5, 0.2), talk=0.0, tilt=0.0):
    draw_abram(ctx, x, y, s, t, facing=facing, emotion=em, pose=pose, look=look, talk=talk, tilt=tilt, ph=1.3)

# P01 accroche : le bébé dans les bras, le rire
def shot_P01(ctx, t, d):
    camp_bg(ctx, t, cam=50 * ease(t / d), dusk=0.45, sun_hi=False, lit=0.6)
    u = back(clamp((t - 0.1) / 0.5))
    mother(ctx, 540, 720, 0.62, t, talk=laugh(t, t > LT('n01', 'P01') + 3.4), tilt=0.05 * math.sin(t * 3) if t > 4 else 0.0, baby=u)
    laugh_notes(ctx, 760, 620, t, a=clamp((t - 3.6) / 0.4))
    for k in range(3):
        t0 = 0.8 + 1.1 * k
        if t > t0: burst(ctx, 330 + 210 * k, 1010 - 90 * (k % 2), (t - t0) / 0.7, 70)
    sparkles(ctx, t, 0.3, n=20, seed=21, region=(150, 420, 930, 1100), decay=0.2)
    ground_cover(ctx, 1215, t, 'grass', dusk=0.45)

# P02 Abraham et Sara âgés, qui attendent ; la promesse
def shot_P02(ctx, t, d):
    fr = lambda f: AT('n03', 'P02', f)
    night = 0.7 * ease(clamp((t - fr(0.2)) / 2.0))
    camp_bg(ctx, t, cam=0, dusk=1.0 if night > 0 else 0.3, night=night, lit=0.6)
    prom = clamp((t - fr(0.68)) / 1.0)
    gold_light(ctx, 0.55 * prom, cx=540, cy=-260, t=t)
    gold_motes(ctx, t, 0.6 * prom, n=34, seed=2, region=(100, 80, 980, 900), up=False)
    em = 'triste' if fr(0.33) < t < fr(0.66) else ('surprise' if fr(0.66) < t < fr(0.82) else 'calme' if t < fr(0.33) else 'joie')
    up = (0.2, -0.6) if t > fr(0.66) else (0.3, 0.3)
    draw_sarai(ctx, 360, 840, 0.48, t, facing=1, emotion=em, look=up, pose='down' if t < fr(0.66) else 'hand', ph=0.4)
    draw_abram(ctx, 710, 815, 0.5, t, facing=-1, emotion=em, look=(-up[0], up[1]), pose='open' if fr(0.66) < t < fr(0.9) else 'down', ph=1.3)
    campfire(ctx, 540, 1110, 0.8, t)
    if prom > 0: star(ctx, 540, 420, 30 * back(prom), t, ph=0.2); burst(ctx, 540, 420, (t - fr(0.68)) / 0.8, 90)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=night)

# P03 « comment l'appeler : Isaac »
def shot_P03(ctx, t, d):
    fr = lambda f: AT('n04', 'P03', f)
    camp_bg(ctx, t, cam=120, dusk=1.0, night=0.7, lit=0.6)
    gold_light(ctx, 0.6 * clamp(t / 0.8), cx=540, cy=-260, t=t)
    swirl(ctx, 600, 560, t, clamp((t - fr(0.7)) / 0.5), r=170)
    u = back(clamp((t - fr(0.74)) / 0.6))
    if u > 0:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 610, 540, 200 * u, '#ffe39a', 0.6); ctx.set_operator(cairo.OPERATOR_OVER)
        draw_bebe(ctx, 600, 540, 1.7 * u, t)
        burst(ctx, 600, 560, (t - fr(0.74)) / 0.7, 130)
    draw_abram(ctx, 330, 850, 0.54, t, facing=1, emotion='surprise' if t < fr(0.75) else 'joie', look=(0.6, -0.6), pose=blend_pose('down', 'open', clamp((t - fr(0.3)) / 0.8)), ph=1.3)
    sparkles(ctx, t, fr(0.74), n=18, seed=33, region=(420, 380, 820, 800))
    ground_cover(ctx, 1220, t, 'grass', dusk=1.0, night=0.7)

# P04 l'Éternel se souvint… et accomplit
def shot_P04(ctx, t, d):
    fr = lambda f: AT('n05', 'P04', f)
    dawn = ease(clamp(t / 3.0))
    camp_bg(ctx, t, cam=0, dusk=1.0 - 0.8 * dawn, night=0.5 * (1 - dawn), tents=((560, 520, 330),), tree=True, lit=0.5, sun_hi=False)
    gold_light(ctx, 0.75 * clamp((t - fr(0.05)) / 0.8), cx=560, cy=-220, t=t)
    gold_motes(ctx, t, 0.8 * clamp((t - fr(0.1)) / 1.0), n=46, seed=4, region=(200, 100, 920, 1000), up=False)
    ub = back(clamp((t - fr(0.55)) / 0.7))
    if ub > 0:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 560, 930, 300 * ub, '#ffe39a', 0.55); ctx.set_operator(cairo.OPERATOR_OVER)
    for k in range(7):
        flower(ctx, 120 + 140 * k, 1140 + 14 * (k % 2), 1.4, clamp((t - fr(0.55) - 0.14 * k) / 0.5), ['#ff8fa3', '#ffd23f', '#ffffff'][k % 3], t, ph=k)
    draw_sarai(ctx, 290, 850, 0.46, t, facing=1, emotion='surprise' if fr(0.55) < t < fr(0.8) else ('joie' if t >= fr(0.8) else 'calme'), look=(0.4, -0.5), pose='hand', ph=0.4)
    draw_abram(ctx, 830, 830, 0.46, t, facing=-1, emotion='joie' if t > fr(0.55) else 'calme', look=(0.4, -0.5), pose='open' if t > fr(0.6) else 'down', ph=1.3)
    ground_cover(ctx, 1225, t, 'grass')

# P05 l'enfant naît
def shot_P05(ctx, t, d):
    fr = lambda f: AT('n06', 'P05', f)
    camp_bg(ctx, t, cam=0, tents=((420, 460, 300), (960, 260, 170)))
    born = clamp((t - fr(0.32)) / 0.7)
    mother(ctx, 400, 790, 0.56, t, em='joie' if born > 0 else 'calme', baby=born, talk=laugh(t, fr(0.45) < t < fr(0.62)))
    if 0 < born < 1: burst(ctx, 410, 940, born, 160)
    run = ease(clamp((t - fr(0.36)) / 1.4))
    x = lerp(1300, 800, run)
    bob = abs(math.sin(t * 9)) * 14 * (1 - run)
    father(ctx, x, 810 - bob, 0.48, t, em='surprise' if t < fr(0.7) else 'joie', pose='open' if t > fr(0.55) else 'down', look=(0.6, 0.3))
    if born >= 1: laugh_notes(ctx, 560, 650, t, a=clamp((t - fr(0.5)) / 0.5))
    sparkles(ctx, t, fr(0.32), n=30, seed=51, region=(120, 420, 960, 1100), decay=0.25)
    for k in range(5): butterfly(ctx, 200 + 160 * k + 40 * math.sin(t + k), 520 + 40 * math.sin(t * 1.7 + k), t, col=['#ffb3c7', '#ffd23f', '#9ad0ff'][k % 3], s=0.9, ph=k)
    ground_cover(ctx, 1220, t, 'grass')

# P06 « au temps fixé » : la course du soleil s'arrête juste à la bonne place
def shot_P06(ctx, t, d):
    fr = lambda f: AT('n07', 'P06', f)
    u = ease(clamp(t / fr(0.55)))
    camp_bg(ctx, t, cam=0, tents=((540, 420, 270),), sun_hi=False, lit=0.3)
    cx, cy, r = 540, 760, 400
    ctx.set_dash([14, 18]); ctx.set_line_width(6); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.arc(cx, cy, r, PI, 2 * PI); ctx.stroke(); ctx.set_dash([])
    for k in range(9):
        a = PI + k * PI / 8
        px, py = cx + math.cos(a) * r, cy + math.sin(a) * r
        lit = a <= PI + u * PI * 0.5 + 0.02
        ctx.arc(px, py, 15, 0, 2 * PI); ctx.set_source_rgba(*hx('#f6c453' if lit else '#ffffff')); ctx.fill()
    a = PI + u * PI * 0.5
    sun(ctx, cx + math.cos(a) * r, cy + math.sin(a) * r, 62, t)
    top = (cx, cy - r)
    stop = clamp((t - fr(0.55)) / 0.6)
    if stop > 0:
        burst(ctx, top[0], top[1], stop, 140)
        ctx.set_line_width(12); ctx.set_source_rgba(*hx('#e8a020', stop)); ctx.arc(top[0], top[1], 104 * back(stop), 0, 2 * PI); ctx.stroke()
        check_badge(ctx, top[0] + 118, top[1] + 60, 44, (t - fr(0.7)) / 0.5)
    mother(ctx, 540, 900, 0.34, t, baby=1.0)
    for k in range(8):
        flower(ctx, 100 + 130 * k, 1150 + 10 * (k % 2), 1.3, clamp((t - 0.3 - 0.35 * k) / 0.5), ['#ff8fa3', '#ffd23f', '#ffffff'][k % 3], t, ph=k)
    ground_cover(ctx, 1225, t, 'grass')

# P07 « Abraham donna le nom d'Isaac… » : « il rit »
def shot_P07(ctx, t, d):
    fr = lambda f: AT('n09', 'P07', f)
    camp_bg(ctx, t, cam=60, lit=0.2)
    lift = ease(clamp((t - LT('n08', 'P07')) / 1.2))
    holding(ctx, draw_abram, 420, 800 - 30 * lift, 0.56, t, baby=1.0, emotion='joie', talk=laugh(t, fr(0.45) < t < fr(1.3)), look=(0.3, 0.4), ph=1.3)
    draw_sarai(ctx, 850, 860, 0.42, t, facing=-1, emotion='joie', look=(0.6, 0.0), pose='hand' if t > fr(0.6) else 'down', talk=laugh(t, t > fr(0.7)), ph=0.4)
    if t > fr(0.55):
        laugh_notes(ctx, 620, 660, t, a=clamp((t - fr(0.55)) / 0.4)); laugh_notes(ctx, 260, 640, t + 0.4, a=clamp((t - fr(0.7)) / 0.4))
        sparkles(ctx, t, fr(0.55), n=28, seed=71, region=(120, 420, 960, 1000))
    for k in range(3):
        t0 = 0.4 + 1.2 * k
        if t > t0: burst(ctx, 760 + 90 * k, 500 + 60 * (k % 2), (t - t0) / 0.7, 60)
    ground_cover(ctx, 1225, t, 'grass')

# P08 huit jours : huit lumières ; le signe de l'alliance
def shot_P08(ctx, t, d):
    fr = lambda f: AT('n10', 'P08', f)
    camp_bg(ctx, t, cam=0, dusk=0.55, sun_hi=False, lit=0.7, tents=((120, 280, 180), (960, 280, 180)))
    number_dots(ctx, 540, 450, t, fr(0.04), 8, 8, 108, 30, step=0.16, fill='#ffc53d')
    cov = clamp((t - fr(0.45)) / 0.9)
    gold_light(ctx, 0.55 * cov, cx=540, cy=-260, t=t)
    if cov > 0:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 540, 930, 330, '#ffe39a', 0.5 * cov); ctx.set_operator(cairo.OPERATOR_OVER)
        for k in range(14):
            a = k * 2 * PI / 14 + t * 0.35
            star(ctx, 540 + math.cos(a) * 250, 900 + math.sin(a) * 120, 11 * cov, t, ph=k)
    father(ctx, 250, 860, 0.46, t, em='calme' if t < fr(0.45) else 'joie', facing=1, look=(0.6, 0.3), pose=blend_pose('down', 'open', cov * 0.6))
    mother(ctx, 760, 850, 0.46, t, em='joie', facing=-1, baby=1.0)
    ground_cover(ctx, 1225, t, 'grass', dusk=0.55)

# P09 « cent ans » : cent lumières
def shot_P09(ctx, t, d):
    fr = lambda f: AT('n11', 'P09', f)
    camp_bg(ctx, t, cam=0, dusk=1.0, night=0.55, lit=0.7, tents=((120, 280, 180), (960, 280, 180)), tree=False)
    number_dots(ctx, 540, 340, t, fr(0.02), 100, 10, 46, 13, step=(fr(0.7) - fr(0.02)) / 100.0)
    big = clamp((t - fr(0.78)) / 0.5)
    holding(ctx, draw_abram, 540, 940 - 24 * bump(t, fr(0.8), 0.5), 0.5, t, baby=1.0, emotion='surprise' if fr(0.75) < t < fr(1.1) else 'joie', look=(0.3, -0.4) if t < fr(0.75) else (0.3, 0.4), ph=1.3)
    if big > 0: sparkles(ctx, t, fr(0.78), n=30, seed=91, region=(60, 300, 1020, 900))
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.55)

# P10 « Dieu m'a fait un sujet de rire ; quiconque l'apprendra rira de moi »
def shot_P10(ctx, t, d):
    fr = lambda f: AT('n12', 'P10', f)
    camp_bg(ctx, t, cam=0, tents=((540, 420, 270),), tree=True)
    for k in range(7):   # voisins et serviteurs qui accourent en apprenant la nouvelle
        u = ease(clamp((t - fr(0.45) - 0.18 * k) / 1.0))
        if u <= 0: continue
        left = k % 2 == 0
        x = lerp(-80 if left else 1160, 110 + 55 * k if left else 1000 - 50 * k, u)
        voisin(ctx, x, 1115 + 8 * (k % 3), 2.3, t, ph=k * 1.4, facing=1 if left else -1, walk=1.0 if u < 1 else 0.0,
               robe=['#4a7fc0', '#4f9a55', '#8a62b0', '#c0483a', '#2f8a90'][k % 5], skin=['#a86b45', '#8d5a3b', '#c68a5e'][k % 3])
        if u >= 1: laugh_notes(ctx, x, 920, t + 0.3 * k, a=clamp((t - fr(0.7)) / 0.4))
    mother(ctx, 540, 770, 0.54, t, talk=talk_at(t, fr(0.12), LE('n12', 'P10')), look=(0.3, 0.0), baby=1.0)
    laugh_notes(ctx, 760, 620, t, a=clamp((t - fr(0.6)) / 0.4))
    gold_motes(ctx, t, 0.5 * clamp((t - fr(0.12)) / 1.0), n=26, seed=13)
    ground_cover(ctx, 1225, t, 'grass')

# P11 autrefois elle avait ri (souvenir en médaillon) ; maintenant le fils est là
def shot_P11(ctx, t, d):
    fr = lambda f: AT('n13', 'P11', f)
    camp_bg(ctx, t, cam=180, dusk=0.25, lit=0.3)
    u = back(clamp((t - fr(0.02)) / 0.5)) * (1 - ease(clamp((t - fr(0.6)) / 0.5)))
    if u > 0.01:
        thought(ctx, 320, 500, 440, 320, u, trail=(640, 700))
        ctx.save(); thought_clip(ctx, 320, 500, 440, 320, u)
        rect(ctx, 90, 330, 460, 340, lg(0, 330, 0, 670, [(0, '#f7d7a0', 1), (1, '#d9a35b', 1)]))
        tent(ctx, 420, 690, 260, 300, t)
        draw_sarai(ctx, 260, 470, 0.34, t, facing=1, emotion='joie', pose='hand', talk=laugh(t, t < fr(0.45)), tilt=0.05 * math.sin(t * 12), ph=0.4)
        ctx.restore()
    now = clamp((t - fr(0.6)) / 0.7)
    mother(ctx, 700 - 160 * ease(now), 840, 0.44 + 0.1 * ease(now), t, baby=1.0, talk=laugh(t, t > fr(0.85)), look=(0.3, 0.3))
    if now > 0:
        laugh_notes(ctx, 770, 700, t, a=now); laugh_notes(ctx, 300, 720, t + 0.5, a=clamp((t - fr(0.8)) / 0.4))
        sparkles(ctx, t, fr(0.62), n=24, seed=111, region=(120, 420, 960, 1000))
    ground_cover(ctx, 1225, t, 'grass', dusk=0.25)

# P12 « Qui aurait dit à Abraham : Sara allaitera des enfants ? »
def shot_P12(ctx, t, d):
    fr = lambda f: AT('n14', 'P12', f)
    camp_bg(ctx, t, cam=0, dusk=0.6, sun_hi=False, lit=0.8, tents=((150, 300, 200), (940, 300, 200)))
    mother(ctx, 380, 820, 0.52, t, talk=talk_at(t, fr(0.12), LE('n14', 'P12')), look=(0.6, 0.0) if t < fr(0.62) else (0.3, 0.5), baby=1.0)
    father(ctx, 790, 800, 0.5, t, em='joie', look=(0.6, 0.2) if t < fr(0.62) else (0.7, 0.5), pose='hand' if fr(0.15) < t < fr(0.55) else 'down', tilt=-0.08 * clamp((t - fr(0.62)) / 0.6))
    ub = clamp((t - fr(0.62)) / 0.6)
    if ub > 0:
        for k in range(6):
            a = k * PI / 3 + t * 0.6
            star(ctx, 390 + math.cos(a) * 150, 960 + math.sin(a) * 90, 12 * ub, t, ph=k)
    gold_motes(ctx, t, 0.7, n=30, seed=121)
    ground_cover(ctx, 1225, t, 'grass', dusk=0.6)

# P13 promesse tenue : un fil de lumière relie l'étoile de la promesse à l'enfant
def shot_P13(ctx, t, d):
    fr = lambda f: AT('n15', 'P13', f)
    camp_bg(ctx, t, cam=0, dusk=1.0, night=0.8, lit=0.9)
    star(ctx, 220, 320, 34, t, ph=0.3)
    u = ease(clamp((t - 0.3) / 1.8))
    golden_thread(ctx, t, 220, 320, 540, 1000, u, 1.0, 9)
    draw_sarai(ctx, 300, 870, 0.44, t, facing=1, emotion='joie', look=(0.6, 0.2), pose='down', ph=0.4)
    draw_abram(ctx, 780, 840, 0.46, t, facing=-1, emotion='joie', look=(0.6, 0.2), pose='open' if t > fr(0.5) else 'down', ph=1.3)
    lit = clamp((t - 2.0) / 0.5)
    if lit > 0:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 540, 1000, 260 * lit, '#ffe39a', 0.6); ctx.set_operator(cairo.OPERATOR_OVER)
        burst(ctx, 540, 1000, (t - 2.0) / 0.8, 150); check_badge(ctx, 660, 920, 40, (t - fr(0.7)) / 0.5)
    ellipse_path(ctx, 540, 1100, 150, 40); ctx.set_source_rgba(*hx('#a8683a')); ctx.fill()
    ellipse_path(ctx, 540, 1088, 128, 30); ctx.set_source_rgba(*hx('#e8c070')); ctx.fill()
    draw_bebe(ctx, 540, 1040, 1.5, t)
    ground_cover(ctx, 1235, t, 'grass', dusk=1.0, night=0.8)

# P14 quiz gratuit
def shot_P14(ctx, t, d):
    quiz_shot(ctx, t, d, 'P14', 'n16', lambda c, tt: camp_bg(c, tt, dusk=0.6, sun_hi=False, lit=0.6),
              hero=lambda c, tt, pose: draw_abram(c, 140, 900, 0.34, tt, facing=1, emotion='joie', pose=pose, look=(0.6, -0.1), ph=1.3))

# P15 le soir : abonne-toi ; et toi ?
def shot_P15(ctx, t, d):
    ans = MK('answer', 'P15')
    camp_bg(ctx, t, cam=0, dusk=1.0, night=0.75, lit=0.9)
    stars_field(ctx, t, 110, 33, (0, -100, W, 760), a=0.5 + 0.5 * clamp((t - ans) / 1.0), rmin=2, rmax=6)
    campfire(ctx, 540, 1100, 0.9, t)
    mother(ctx, 360, 860, 0.46, t, look=(0.6, -0.2) if t > ans - 3 else (0.3, 0.4), baby=1.0)
    draw_abram(ctx, 730, 840, 0.46, t, facing=-1, emotion='joie', look=(0.5, -0.3), pose='down' if t < ans else blend_pose('down', 'open', clamp((t - ans) / 0.8)), ph=1.3)
    if t > ans: sparkles(ctx, t, ans, n=22, seed=9, region=(200, 300, 880, 900))
    for k in range(3):
        t0 = 1.0 + 2.2 * k
        if t > t0: burst(ctx, 200 + 340 * k, 380 + 60 * (k % 2), (t - t0) / 0.8, 60)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.75)

SHOT_FN = {n: globals()['shot_' + n] for n in ['P%02d' % i for i in range(1, 16)]}
