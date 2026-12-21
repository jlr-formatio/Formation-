"""Épisode 22 — Genèse 28.10-22 : plans dessinés (P01..P14). L'échelle de Jacob.
Dieu jamais représenté (lumière dorée au sommet) ; anges : silhouettes sans visage. Aucun texte dans les dessins, aucun zoom."""
from scenes import *
from characters import draw_jacob, draw_cruche

def nuit(ctx, t, night=0.9, cam=0.0):
    canaan_bg(ctx, t, cam=cam, cl=0.15, dusk=1.0, night=night, olives=False)
    stars_field(ctx, t, 110, 44, (0, -100, W, 760), a=night, rmin=2, rmax=6)
    for x, y, w, h in ((80, 1080, 70, 36), (980, 1100, 90, 44), (870, 1065, 44, 24)):
        rock(ctx, x, y, w, h)

def echelle(ctx, t, u=1.0, a=1.0, x0=640, y0=1120, x1=540, y1=170, w0=300, w1=90):
    """Échelle de lumière, de la terre au ciel ; u : elle se construit de bas en haut."""
    if u <= 0 or a <= 0: return
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x1, y1, 330, '#ffe39a', 0.55 * a * clamp(u)); ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    def at(v, side):
        return lerp(x0, x1, v) + side * lerp(w0, w1, v) / 2, lerp(y0, y1, v)
    for wd, al in ((34, 0.25), (16, 0.95)):
        ctx.set_line_width(wd); ctx.set_source_rgba(*hx('#ffd877', al * a))
        for side in (-1, 1):
            ctx.move_to(*at(0, side)); ctx.line_to(*at(min(u, 1.0), side)); ctx.stroke()
    for k in range(17):
        v = (k + 0.5) / 17.0
        if v > u: continue
        ctx.set_line_width(lerp(15, 7, v)); ctx.set_source_rgba(*hx('#fff0b8', a))
        ctx.move_to(*at(v, -1)); ctx.line_to(*at(v, 1)); ctx.stroke()

def anges(ctx, t, a=1.0, n=6, x0=640, y0=1120, x1=540, y1=170):
    """Les anges montent (à gauche) et descendent (à droite) ; visages sans traits."""
    for k in range(n):
        up = k % 2 == 0
        v = (t * 0.075 + k / n) % 1.0
        if not up: v = 1.0 - v
        v = 0.06 + 0.84 * v
        side = -1 if up else 1
        x = lerp(x0, x1, v) + side * lerp(300, 90, v) * 0.3
        y = lerp(y0, y1, v)
        s = lerp(0.36, 0.14, v)
        al = a * clamp(min(v - 0.06, 0.9 - v) * 9)
        if al <= 0.01: continue
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, y - 100 * s, 190 * s, '#fff0c0', 0.6 * al); ctx.set_operator(cairo.OPERATOR_OVER)
        visitor(ctx, x, y - 260 * s, s, t, ph=k * 1.3, facing=1 if up else -1, col=('#fdf6e3', '#e2d5b4'), walk=1.0, a=al)

def dormeur(ctx, t, hx_=300, hy_=1050, s=0.42, a=1.0):
    """Jacob endormi, la tête sur la pierre, sous son manteau."""
    rock(ctx, hx_ - 20, hy_ + 62, 120, 52)
    br = math.sin(t * 1.7) * 4
    ctx.save(); ctx.translate(hx_, hy_); ctx.rotate(-PI / 2 + 0.06)
    draw_jacob(ctx, 0, 0, s, t, age='jeune', facing=1, emotion='calme', lid=0.0, blink=False, ph=1.9)
    ctx.restore()
    bx = hx_ + 100 * s / 0.42
    ctx.move_to(bx, hy_ - 56 - br * 0.5); ctx.curve_to(bx + 90, hy_ - 84 - br, bx + 180, hy_ - 56, bx + 250, hy_ - 36)
    ctx.line_to(bx + 252, hy_ + 62); ctx.curve_to(bx + 160, hy_ + 78, bx + 60, hy_ + 74, bx - 8, hy_ + 58); ctx.close_path()
    ctx.set_source(lg(0, hy_ - 80, 0, hy_ + 80, [(0, '#a8743f', 1), (1, '#6e4522', 1)])); ctx.fill_preserve()
    ctx.set_source_rgba(*hx(INKB, 0.6)); ctx.set_line_width(3.5); ctx.stroke()
    ctx.set_line_width(7); ctx.set_source_rgba(*hx('#e8c890', 0.8)); ctx.move_to(bx + 30, hy_ - 66 - br * 0.6); ctx.curve_to(bx + 46, hy_, bx + 46, hy_ + 30, bx + 36, hy_ + 66); ctx.stroke()

def zzz(ctx, t, x, y):
    for k in range(3):
        u = (t * 0.45 + k / 3.0) % 1.0
        star(ctx, x + 50 * u + 12 * math.sin(u * 6), y - 130 * u, 12 * (1 - u) + 4, t, ph=k)

def pierre_dressee(ctx, x, y, s, t, up=1.0, huile=0.0):
    """La pierre dressée pour monument ; (x, y) = le sol ; huile (0..1) : l'huile qui coule sur son sommet."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(PI / 2 * (1 - ease(up)) * 0.92)
    ctx.move_to(-62, 0); ctx.curve_to(-78, -110, -64, -250, -24, -282); ctx.curve_to(16, -300, 62, -262, 66, -190); ctx.curve_to(74, -110, 70, -50, 60, 0); ctx.close_path()
    ctx.set_source(lg(-70, 0, 70, 0, [(0, '#c2b29e', 1), (1, '#86745f', 1)])); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INKB, 0.6)); ctx.set_line_width(4); ctx.stroke()
    ctx.set_line_width(4); ctx.set_source_rgba(*hx(INKB, 0.25)); ctx.move_to(-30, -200); ctx.line_to(-12, -130); ctx.move_to(30, -90); ctx.line_to(46, -40); ctx.stroke()
    if huile > 0:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hx('#f2c94c', 0.95))
        ellipse_path(ctx, 0, -284, 46 * huile, 13 * huile); ctx.fill()
        for k, (ox, ln) in enumerate(((-34, 130), (-6, 90), (28, 160))):
            ctx.set_line_width(11 - 2 * k % 5); ctx.move_to(ox, -280); ctx.line_to(ox + 4 * k - 4, -280 + ln * clamp(huile * 1.4 - 0.2 * k)); ctx.stroke()
    ctx.restore()

# P01 accroche : l'échelle, les anges, le dormeur
def shot_P01(ctx, t, d):
    nuit(ctx, t)
    echelle(ctx, t, 1.0)
    anges(ctx, t + 2.0, 1.0)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.9)
    dormeur(ctx, t, 190, 1130, 0.34)
    for k in range(3):
        t0 = 0.6 + 1.6 * k
        if t > t0: burst(ctx, 540, 170, (t - t0) / 0.8, 180)

# P02 Jacob marche seul
def shot_P02(ctx, t, d):
    fr = lambda f: AT('n02', 'P02', f)
    cam = 320 * t / d
    dk = ease(clamp(t / d))
    canaan_bg(ctx, t, cam=cam, olives=True, dusk=0.3 + 0.6 * dk, night=0.15 * dk)
    sun(ctx, 850, 520 + 330 * dk, 70, t)
    ctx.move_to(-20, 1145); ctx.curve_to(300, 1125, 700, 1165, W + 20, 1135); ctx.set_line_width(70); ctx.set_source_rgba(*hx('#d9b98a', 0.9)); ctx.stroke()
    for k in range(6):
        rock(ctx, (k * 240 - cam * 2) % 1400 - 140, 1180 + 14 * (k % 2), 30 + 8 * (k % 3), 18)
    x = 330 + 200 * t / d
    look_back = fr(0.62) < t < fr(0.92)
    draw_jacob(ctx, x, 850 - 12 * abs(math.sin(t * 5.5)), 0.56, t, age='jeune', facing=-1 if look_back else 1, emotion='peur' if t > fr(0.55) else 'triste', look=(0.6, 0.0), pose='down', ph=1.9)
    staff(ctx, x + (-112 if look_back else 112), 1020, 1.0, 0.1 * math.sin(t * 5.5))
    ground_cover(ctx, 1240, t, 'grass', dusk=0.3 + 0.6 * dk, night=0.15 * dk)

# P03 la pierre pour chevet
def shot_P03(ctx, t, d):
    fr = lambda f: AT('n03', 'P03', f)
    nk = ease(clamp(t / fr(0.5)))
    canaan_bg(ctx, t, cam=320, olives=True, dusk=1.0, night=0.2 + 0.65 * nk)
    stars_field(ctx, t, 110, 44, (0, -100, W, 760), a=nk, rmin=2, rmax=6)
    lie = t > fr(0.72)
    if not lie:
        bend = ease(clamp((t - fr(0.3)) / 1.0))
        draw_jacob(ctx, 620, 850 + 40 * bend, 0.54, t, age='jeune', facing=-1, emotion='calme', look=(0.5, 0.5), pose=blend_pose('down', 'reach', bend), ph=1.9)
        u = ease(clamp((t - fr(0.28)) / 1.0))
        rock(ctx, lerp(900, 340, u), 1140 - 190 * math.sin(PI * u), 120, 52)
        staff(ctx, 800, 1050, 1.0, 0.2)
    else:
        dormeur(ctx, t, 330, 1080, 0.42)
        zzz(ctx, t, 300, 920)
        burst(ctx, 500, 1060, (t - fr(0.72)) / 0.8, 180)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.85)

# P04 l'échelle apparaît
def shot_P04(ctx, t, d):
    nuit(ctx, t)
    echelle(ctx, t, ease(clamp((t - AT('n04', 'P04', 0.3)) / 2.8)))
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.9)
    dormeur(ctx, t, 190, 1130, 0.34); zzz(ctx, t, 180, 990)
    if t > AT('n04', 'P04', 0.72): burst(ctx, 540, 170, (t - AT('n04', 'P04', 0.72)) / 0.9, 260)

# P05 les anges montent et descendent
def shot_P05(ctx, t, d):
    nuit(ctx, t)
    echelle(ctx, t, 1.0)
    anges(ctx, t * 1.6 + 1.0, ease(clamp(t / 1.2)), n=8)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.9)
    dormeur(ctx, t, 190, 1130, 0.34)
    gold_motes(ctx, t, 0.6, n=30, seed=51, region=(200, 150, 880, 1050), up=True)

# P06 « Je suis l'Éternel »
def shot_P06(ctx, t, d):
    g = LT('g01', 'P06')
    nuit(ctx, t, night=0.8)
    a = ease(clamp((t - 0.3) / 1.4))
    gold_light(ctx, 0.85 * a, cx=540, cy=-120, t=t)
    echelle(ctx, t, 1.0)
    anges(ctx, t * 0.7, 0.55, n=4)
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 540, 130, 300 + 30 * math.sin(t * 2), '#fff3c4', 0.85 * a); ctx.set_operator(cairo.OPERATOR_OVER)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.8)
    dormeur(ctx, t, 190, 1130, 0.34)
    mid = g + (LE('g01', 'P06') - g) * 0.62
    if t > mid:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 340, 1150, 330, '#ffd36b', 0.5 * ease(clamp((t - mid) / 1.0))); ctx.set_operator(cairo.OPERATOR_OVER)
        sparkles(ctx, t, mid, n=30, seed=61, region=(80, 940, 1000, 1220), decay=0.08)

# P07 « Je suis avec toi, je te garderai » : un halo sur Jacob, un chemin qui part et revient
def shot_P07(ctx, t, d):
    nuit(ctx, t, night=0.75)
    gold_light(ctx, 0.5, cx=540, cy=-160, t=t)
    k_ = AT('g02', 'P07', 0.05)
    u = ease(clamp((t - k_) / 1.2))
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 300, 1080, 280, '#ffe39a', 0.55 * u); ctx.set_operator(cairo.OPERATOR_OVER)
    for k in range(10):
        a_ = k * 2 * PI / 10 + t * 0.6
        star(ctx, 320 + math.cos(a_) * 250, 1060 + math.sin(a_) * 100, 10 * u, t, ph=k)
    golden_thread(ctx, t, 340, 960, 930, 560, ease(clamp((t - AT('g02', 'P07', 0.36)) / 1.5)), 1.0, 9)
    golden_thread(ctx, t, 930, 560, 200, 700, ease(clamp((t - AT('g02', 'P07', 0.68)) / 1.5)), 1.0, 9)
    b = back(clamp((t - AT('g02', 'P07', 0.55)) / 0.5))
    if b > 0: star(ctx, 930, 560, 34 * b, t, ph=0.3); burst(ctx, 930, 560, (t - AT('g02', 'P07', 0.55)) / 0.8, 100)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.75)
    dormeur(ctx, t, 190, 1110, 0.4)

# P08 il s'éveille
def shot_P08(ctx, t, d):
    dawn = ease(clamp(t / 2.0))
    canaan_bg(ctx, t, cam=320, olives=True, dusk=1.0 - 0.45 * dawn, night=0.7 * (1 - dawn))
    stars_field(ctx, t, 90, 44, (0, -100, W, 760), a=0.8 * (1 - dawn), rmin=2, rmax=6)
    rock(ctx, 250, 1130, 120, 52)
    up = back(clamp((t - 0.4) / 0.6))
    draw_jacob(ctx, 540, 1000 - 170 * min(1.05, up), 0.58, t, age='jeune', facing=1, emotion='surprise', look=(0.3 * math.sin(t * 1.6), -0.5), pose='open' if t > AT('n07', 'P08', 0.5) else 'hand', talk=talk_at(t, AT('n07', 'P08', 0.25), LE('n07', 'P08')), ph=1.9)
    burst(ctx, 540, 640, (t - 0.5) / 0.8, 200)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0 - 0.45 * dawn, night=0.7 * (1 - dawn))

# P09 « C'est ici la porte des cieux ! »
def shot_P09(ctx, t, d):
    canaan_bg(ctx, t, cam=320, olives=True, dusk=0.6)
    a = ease(clamp(t / 1.0))
    gold_light(ctx, 0.75 * a, cx=540, cy=-200, t=t)
    echelle(ctx, t, 1.0, a=0.28 * a)
    draw_jacob(ctx, 470, 920 + 10 * math.sin(t * 14) * (1 if t < 2.2 else 0), 0.54, t, age='jeune', facing=1, emotion='peur', look=(0.4, -0.8), pose='rest', talk=talk_at(t, AT('n08', 'P09', 0.25), LE('n08', 'P09')), ph=1.9)
    gold_motes(ctx, t, 0.8 * a, n=34, seed=91, region=(100, 100, 980, 900), up=False)
    ground_cover(ctx, 1225, t, 'grass', dusk=0.6)

# P10 la pierre dressée, l'huile
def shot_P10(ctx, t, d):
    fr = lambda f: AT('n09', 'P10', f)
    canaan_bg(ctx, t, cam=320, olives=True, dusk=0.15)
    sun(ctx, 170, 560 - 200 * ease(clamp(t / 3.0)), 66, t)
    up = clamp((t - fr(0.15)) / 1.1)
    huile = ease(clamp((t - fr(0.66)) / 1.4))
    pierre_dressee(ctx, 660, 1150, 1.1, t, up=up, huile=huile)
    pour = fr(0.62) < t < fr(0.62) + 2.0
    draw_jacob(ctx, 330, 850, 0.56, t, age='jeune', facing=1, emotion='joie' if up >= 1 else 'calme', look=(0.6, 0.0), pose='reach', ph=1.9)
    if t > fr(0.5):
        draw_cruche(ctx, lerp(440, 540, ease(clamp((t - fr(0.5)) / 0.7))), lerp(900, 795, ease(clamp((t - fr(0.5)) / 0.7))), 0.55, 1.35 if pour else 0.3, 0.0, t)
        if pour:
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(13); ctx.set_source_rgba(*hx('#f2c94c', 0.95))
            ctx.move_to(576, 790); ctx.curve_to(625, 786, 652, 806, 660, 838); ctx.stroke()
    if huile > 0: burst(ctx, 660, 840, (t - fr(0.66)) / 0.9, 150); sparkles(ctx, t, fr(0.66), n=18, seed=101, region=(500, 650, 840, 1050))
    if 0 < up < 1: burst(ctx, 660, 1130, up, 140)
    ground_cover(ctx, 1230, t, 'grass', dusk=0.15)

# P11 Béthel, « maison de Dieu »
def shot_P11(ctx, t, d):
    canaan_bg(ctx, t, cam=320 + 90 * ease(t / d), olives=True)
    sun(ctx, 860, 300, 70, t)
    a = back(clamp((t - AT('n10', 'P11', 0.45)) / 0.7))
    if a > 0:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 540, 640, 300 * a, '#ffe39a', 0.55); ctx.set_operator(cairo.OPERATOR_OVER)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_width(22); ctx.set_source_rgba(*hx('#f0a81e', 0.95))
        ctx.move_to(540 - 170 * a, 640); ctx.line_to(540, 640 - 170 * a); ctx.line_to(540 + 170 * a, 640); ctx.stroke()
        ctx.move_to(540 - 130 * a, 610); ctx.line_to(540 - 130 * a, 640 + 130 * a); ctx.line_to(540 + 130 * a, 640 + 130 * a); ctx.line_to(540 + 130 * a, 610); ctx.stroke()
        sparkles(ctx, t, AT('n10', 'P11', 0.45), n=22, seed=111, region=(240, 380, 840, 860))
    pierre_dressee(ctx, 540, 1150, 0.85, t, up=1.0, huile=1.0)
    for k in range(8):
        flower(ctx, 90 + 130 * k, 1160 + 14 * (k % 2), 1.4, clamp((t - 0.3 - 0.3 * k) / 0.5), ['#ff8fa3', '#ffd23f', '#ffffff'][k % 3], t, ph=k)
    ground_cover(ctx, 1235, t, 'grass')

# P12 le vœu
def shot_P12(ctx, t, d):
    canaan_bg(ctx, t, cam=420, olives=True, dusk=0.3)
    pierre_dressee(ctx, 820, 1150, 0.8, t, up=1.0, huile=1.0)
    draw_jacob(ctx, 430, 840, 0.6, t, age='jeune', facing=1, emotion='joie', look=(0.4, -0.3), pose='wave' if t < AT('n11', 'P12', 0.75) else 'rest', talk=talk_at(t, AT('n11', 'P12', 0.2), LE('n11', 'P12')), ph=1.9)
    a = ease(clamp((t - AT('n11', 'P12', 0.72)) / 0.8))
    if a > 0: gold_light(ctx, 0.55 * a, cx=540, cy=-240, t=t); sparkles(ctx, t, AT('n11', 'P12', 0.72), n=22, seed=121, region=(140, 380, 940, 900))
    butterfly(ctx, 250 + 90 * math.sin(t * 1.3), 500 + 50 * math.sin(t * 2.1), t, col='#ffd23f', s=1.0)
    butterfly(ctx, 800 + 70 * math.sin(t * 1.1 + 2), 600 + 40 * math.sin(t * 1.9), t, col='#9ad0ff', s=0.9, ph=2)
    ground_cover(ctx, 1225, t, 'grass', dusk=0.3)

# P13 quiz gratuit
def shot_P13(ctx, t, d):
    quiz_shot(ctx, t, d, 'P13', 'n12', lambda c, tt: camp_bg(c, tt, dusk=0.6, sun_hi=False, lit=0.6),
              hero=lambda c, tt, pose: draw_jacob(c, 140, 900, 0.32, tt, age='jeune', facing=1, emotion='joie', pose=pose, look=(0.6, -0.1), ph=1.9))

# P14 sous les étoiles : abonne-toi ; et toi ?
def shot_P14(ctx, t, d):
    ans = MK('answer', 'P14')
    nuit(ctx, t, night=0.8)
    echelle(ctx, t, 1.0, a=0.16 + 0.14 * clamp((t - ans) / 1.0))
    campfire(ctx, 700, 1110, 0.9, t)
    draw_jacob(ctx, 380, 860, 0.52, t, age='jeune', facing=1, emotion='calme' if t < ans else 'joie', look=(0.4, -0.7), pose='down' if t < ans else blend_pose('down', 'open', clamp((t - ans) / 0.8)), ph=1.9)
    if t > ans: sparkles(ctx, t, ans, n=22, seed=9, region=(200, 300, 880, 900))
    for k in range(3):
        t0 = 0.8 + 2.0 * k
        if t > t0: burst(ctx, 200 + 340 * k, 380 + 60 * (k % 2), (t - t0) / 0.8, 60)
    ground_cover(ctx, 1235, t, 'grass', dusk=1.0, night=0.8)

SHOT_FN = {n: globals()['shot_' + n] for n in ['P%02d' % i for i in range(1, 15)]}
