"""Épisode 20 — Genèse 25.19-34 : plans dessinés (P01..P15). Ésaü et Jacob.
Dieu jamais représenté (lumière dorée). Aucun texte dans les dessins, aucun zoom."""
from scenes import *
from characters import draw_isaac, draw_rebecca, draw_esau, draw_jacob, draw_arc, _outline

def heart(ctx, x, y, r, a=1.0):
    if r <= 0 or a <= 0: return
    ctx.move_to(x, y + r * 0.9); ctx.curve_to(x - r * 1.6, y - r * 0.2, x - r * 0.8, y - r * 1.3, x, y - r * 0.45)
    ctx.curve_to(x + r * 0.8, y - r * 1.3, x + r * 1.6, y - r * 0.2, x, y + r * 0.9); ctx.close_path()
    ctx.set_source_rgba(*hx('#e8556a', a)); ctx.fill_preserve(); ctx.set_source_rgba(*hx('#8a1f34', 0.7 * a)); ctx.set_line_width(3); ctx.stroke()

def medaille(ctx, x, y, s, t, a=1.0):
    """Le droit d'aînesse : un insigne doré qui brille."""
    if s <= 0 or a <= 0: return
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, y, 120 * s, '#ffd36b', 0.5 * a); ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.arc(x, y, 50 * s, 0, 2 * PI); ctx.set_source(lg(x, y - 50 * s, x, y + 50 * s, [(0, '#ffe58a', a), (1, '#d99a1e', a)])); ctx.fill_preserve()
    ctx.set_source_rgba(*hx('#8a5a10', a)); ctx.set_line_width(5 * s); ctx.stroke()
    ctx.arc(x, y, 37 * s, 0, 2 * PI); ctx.set_source_rgba(*hx('#8a5a10', 0.6 * a)); ctx.set_line_width(2.5 * s); ctx.stroke()
    star(ctx, x, y, 26 * s, t, ph=0.4)

def marmite(ctx, x, y, s, t, feu=True):
    """Marmite de potage roux sur trois pierres ; (x, y) = le sol."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sx in (-70, 70): rock(ctx, sx, -12, 30, 20)
    if feu:
        for k in range(5):
            fl = 1 + 0.25 * math.sin(t * 12 + k * 2); fx = (k - 2) * 20
            ctx.move_to(fx - 14, -8); ctx.curve_to(fx - 12, -38 * fl, fx + 4, -52 * fl, fx, -62 * fl); ctx.curve_to(fx + 10, -46 * fl, fx + 14, -32, fx + 14, -8); ctx.close_path()
            ctx.set_source_rgba(1, 0.55 + 0.25 * (k % 2), 0.15, 0.9); ctx.fill()
    ctx.move_to(-96, -148); ctx.curve_to(-120, -60, -70, -30, 0, -30); ctx.curve_to(70, -30, 120, -60, 96, -148); ctx.close_path()
    ctx.set_source(lg(-100, -150, 100, -30, [(0, '#8a5a3a', 1), (1, '#4a2c1a', 1)])); ctx.fill_preserve(); _outline(ctx, 3.5)
    ellipse_path(ctx, 0, -148, 96, 22); ctx.set_source_rgba(*hx('#b8501e')); ctx.fill_preserve(); ctx.set_source_rgba(*hx('#3a2010')); ctx.set_line_width(9); ctx.stroke()
    for k in range(6):
        u = (t * 1.2 + k * 0.17) % 1.0
        ctx.arc(-60 + 24 * k, -148 + 5 * math.sin(k * 3), 4 + 6 * u, 0, 2 * PI); ctx.set_source_rgba(1, 0.65, 0.35, 0.9 * (1 - u)); ctx.fill()
    ctx.restore()
    vapeur(ctx, x, y - 165 * s, s, t)

def vapeur(ctx, x, y, s, t):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(11 * s)
    for k in range(3):
        u = (t * 0.5 + k / 3.0) % 1.0
        px = x + (k - 1) * 40 * s; py = y - u * 90 * s
        ctx.set_source_rgba(1, 1, 1, 0.65 * (1 - u))
        ctx.move_to(px, py); ctx.curve_to(px - 24 * s, py - 26 * s, px + 24 * s, py - 48 * s, px, py - 76 * s); ctx.stroke()

def bol(ctx, x, y, s, t, full=1.0, steam=True):
    """Écuelle de potage de lentilles."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-62, -8); ctx.curve_to(-56, 46, 56, 46, 62, -8); ctx.close_path()
    ctx.set_source(lg(0, -10, 0, 40, [(0, '#d8a060', 1), (1, '#9a6a32', 1)])); ctx.fill_preserve(); _outline(ctx, 3)
    ellipse_path(ctx, 0, -8, 62, 15); ctx.set_source_rgba(*hx('#7a4a20')); ctx.fill()
    if full > 0:
        ellipse_path(ctx, 0, -8, 54 * full, 11 * full); ctx.set_source_rgba(*hx('#c4591f')); ctx.fill()
        for k in range(7):
            ctx.arc((k - 3) * 13 * full, -8 + 4 * math.sin(k * 2.7), 4, 0, 2 * PI); ctx.set_source_rgba(*hx('#e8903a')); ctx.fill()
    ctx.restore()
    if steam and full > 0.5: vapeur(ctx, x, y - 16 * s, 0.6 * s, t)

def bebe(ctx, x, y, s, t, roux=False, ph=0.0):
    draw_bebe(ctx, x, y, s, t, ph=ph, skin='#c68a5e')
    ctx.save(); ctx.translate(x, y + math.sin(t * 2 + ph) * 2); ctx.scale(s, s); ctx.rotate(-0.3)
    col = '#c8501e' if roux else '#3a2418'
    for ox, oy, r in ((-20, -44, 9), (-7, -51, 11), (8, -51, 11), (21, -44, 9), (0, -55, 9)) if roux else ((-10, -48, 8), (2, -51, 9), (14, -47, 7)):
        ctx.arc(ox, oy, r, 0, 2 * PI); ctx.set_source_rgba(*hx(col)); ctx.fill()
    ctx.restore()

def tente_bg(ctx, t, cam=0.0, dusk=0.0, night=0.0, lit=0.0):
    camp_bg(ctx, t, cam=cam, dusk=dusk, night=night, lit=lit, tents=((150, 320, 220), (950, 300, 200)))

# P01 accroche : le plat de lentilles contre le droit d'aînesse
def shot_P01(ctx, t, d):
    tente_bg(ctx, t, cam=30 * t / d, dusk=0.3)
    grab = ease(clamp((t - 2.2) / 1.0))
    draw_esau(ctx, 260, 830, 0.54, t, facing=1, emotion='surprise' if t < 2 else 'joie', look=(0.7, 0.2), pose='reach' if t > 0.8 else 'down', ph=0.3)
    draw_jacob(ctx, 830, 850, 0.5, t, age='jeune', facing=-1, emotion='calme', look=(0.6, -0.1), pose='reach', ph=1.9)
    bx = lerp(660, 500, grab)
    bol(ctx, bx, 950 - 30 * bump(t, 2.2, 1.0), 1.25, t)
    u = back(clamp((t - 0.4) / 0.5))
    mx = lerp(330, 760, ease(clamp((t - 3.0) / 1.2)))
    medaille(ctx, mx, 520 - 90 * bump(t, 3.0, 1.2), 1.15 * u, t)
    for k in range(3):
        t0 = 1.0 + 1.4 * k
        if t > t0: burst(ctx, 540 + 90 * (k - 1), 560, (t - t0) / 0.7, 90)
    ground_cover(ctx, 1225, t, 'grass', dusk=0.3)

# P02 Isaac et Rebecca, sans enfant
def shot_P02(ctx, t, d):
    fr = lambda f: AT('n02', 'P02', f)
    tente_bg(ctx, t, cam=0, dusk=0.2)
    sad = t > fr(0.55)
    draw_isaac(ctx, 360, 830, 0.52, t, age='adulte', facing=1, emotion='triste' if sad else 'joie', look=(0.5, 0.0 if not sad else 0.4), pose='open' if fr(0.1) < t < fr(0.45) else 'down', ph=0.7)
    draw_rebecca(ctx, 710, 850, 0.5, t, facing=-1, emotion='triste' if sad else 'joie', look=(0.5, 0.0 if not sad else 0.4), pose='hand' if sad else 'down', ph=2.1)
    for k in range(3):
        u = back(clamp((t - fr(0.15) - 0.3 * k) / 0.4)) * (1 - ease(clamp((t - fr(0.55)) / 0.6)))
        heart(ctx, 460 + 80 * k, 520 - 50 * (k == 1) + 10 * math.sin(t * 3 + k), 30 * u)
    ub = clamp((t - fr(0.65)) / 0.5)
    if thought(ctx, 540, 470, 300, 220, ub, trail=(640, 720)):
        ctx.save(); thought_clip(ctx, 540, 470, 300, 220, back(ub))
        bebe(ctx, 540, 480, 1.3, t)
        ctx.restore()
    ground_cover(ctx, 1225, t, 'grass', dusk=0.2)

# P03 Isaac implore l'Éternel
def shot_P03(ctx, t, d):
    tente_bg(ctx, t, cam=60, dusk=1.0, night=0.55, lit=0.8)
    a = ease(clamp(t / 1.2))
    gold_light(ctx, 0.6 * a, cx=540, cy=-250, t=t)
    gold_motes(ctx, t, 0.7 * a, n=36, seed=3, region=(140, 120, 940, 900), up=True)
    draw_isaac(ctx, 420, 830, 0.56, t, age='adulte', facing=1, emotion='calme' if t < AT('n03', 'P03', 0.6) else 'joie', look=(0.3, -0.7), pose='rest', talk=talk_at(t, 0.3, AT('n03', 'P03', 0.55)), ph=0.7)
    draw_rebecca(ctx, 780, 880, 0.44, t, facing=-1, emotion='calme' if t < AT('n03', 'P03', 0.7) else 'joie', look=(0.4, -0.4), pose='hand', ph=2.1)
    k_ = clamp((t - AT('n03', 'P03', 0.72)) / 0.6)
    if k_ > 0: sparkles(ctx, t, AT('n03', 'P03', 0.72), n=24, seed=33, region=(500, 420, 980, 1000))
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.55)

# P04 les enfants se heurtent ; « Deux nations sont dans ton ventre »
def shot_P04(ctx, t, d):
    g = LT('g01', 'P04')
    tente_bg(ctx, t, cam=0, dusk=0.8, night=0.3, lit=0.6)
    a = ease(clamp((t - g + 0.8) / 1.0))
    if a > 0: gold_light(ctx, 0.65 * a, cx=540, cy=-250, t=t); gold_motes(ctx, t, 0.6 * a, n=30, seed=7, region=(100, 100, 980, 900), up=False)
    draw_rebecca(ctx, 540, 860, 0.48, t, age='mere', facing=1, emotion='surprise' if t < g else 'calme', look=(0.2, 0.6) if t < g else (0.2, -0.7), pose='rest', ph=2.1)
    if t < g + 0.3:
        for k, col in ((0, '#ffb347'), (1, '#8fd0ff')):
            ang = t * 5 + k * PI
            r = 60 + 90 * abs(math.sin(t * 3.3))
            px = 540 + math.cos(ang) * r; py = 1040 + math.sin(ang) * r * 0.35 - 40
            ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, px, py, 70, col, 0.8); ctx.set_operator(cairo.OPERATOR_OVER)
            ctx.arc(px, py, 20, 0, 2 * PI); ctx.set_source_rgba(*hx(col)); ctx.fill()
        for k in range(8):
            if t > 1.0 + 1.0 * k: burst(ctx, 540, 1000, (t - 1.0 - 1.0 * k) / 0.45, 60)
    else:
        sep = ease(clamp((t - g - (LE('g01', 'P04') - g) * 0.22) / 2.0))
        grow = ease(clamp((t - g - (LE('g01', 'P04') - g) * 0.5) / 1.5))
        for side, col, n, ox in ((-1, '#c0583a', 4, 0), (1, '#4a7fc0', 3, 0)):
            cx_ = 540 + side * (90 + 260 * sep)
            ellipse_path(ctx, cx_, 530, 205, 40); ctx.set_source_rgba(*hx('#7aa85a', 0.95)); ctx.fill()
            for k in range(n):
                voisin(ctx, cx_ - 46 * (n - 1) + 92 * k, 525 - 4 * (k % 2), 1.6 + (0.3 * grow if side < 0 else 0), t, ph=k + side, facing=-side, robe=col, walk=1.0 if 0 < sep < 1 else 0.0)
            ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, cx_, 470, 150, '#ffe39a', 0.35); ctx.set_operator(cairo.OPERATOR_OVER)
        u = clamp((t - g - (LE('g01', 'P04') - g) * 0.72) / 1.0)
        if u > 0: golden_thread(ctx, t, 290, 390, 790, 390, u, 1.0, 9)
    ground_cover(ctx, 1225, t, 'grass', dusk=0.8, night=0.3)

# P05 les jumeaux
def shot_P05(ctx, t, d):
    s6 = LT('n06', 'P05')
    tente_bg(ctx, t, cam=80, dusk=0.0, lit=0.2)
    u1 = back(clamp((t - AT('n05', 'P05', 0.12)) / 0.6)); u2 = back(clamp((t - s6 - 0.2) / 0.6))
    draw_isaac(ctx, 170, 830, 0.46, t, age='adulte', facing=1, emotion='surprise' if t < s6 + 1 else 'joie', look=(0.6, 0.3), pose='open', ph=0.7)
    draw_rebecca(ctx, 920, 850, 0.44, t, age='mere', facing=-1, emotion='joie', look=(0.6, 0.3), pose='hand', ph=2.1)
    ellipse_path(ctx, 540, 1105, 290, 44); ctx.set_source_rgba(*hx('#a8683a')); ctx.fill()
    ellipse_path(ctx, 540, 1090, 255, 33); ctx.set_source_rgba(*hx('#e8c070')); ctx.fill()
    if u1 > 0:
        bebe(ctx, 420, 990, 1.9 * u1, t, roux=True)
        burst(ctx, 420, 980, (t - AT('n05', 'P05', 0.12)) / 0.7, 150)
    if u2 > 0:
        bebe(ctx, 660, 1010, 1.7 * u2, t, ph=1.6)
        burst(ctx, 660, 990, (t - s6 - 0.2) / 0.7, 130)
        hu = ease(clamp((t - s6 - 1.4) / 0.6))
        if hu > 0:
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for w_, col in ((30, '#8a5a3a'), (22, '#c68a5e')):
                ctx.set_line_width(w_); ctx.set_source_rgba(*hx(col)); ctx.move_to(600, 1040); ctx.curve_to(560, 1075, 520, 1085, lerp(600, 476, hu), lerp(1040, 1066, hu)); ctx.stroke()
            ctx.arc(lerp(600, 470, hu), lerp(1040, 1064, hu), 17, 0, 2 * PI); ctx.set_source_rgba(*hx('#c68a5e')); ctx.fill()
    sparkles(ctx, t, AT('n05', 'P05', 0.12), n=26, seed=51, region=(120, 380, 960, 900), decay=0.2)
    ground_cover(ctx, 1235, t, 'grass')

# P06 le chasseur et l'homme des tentes
def shot_P06(ctx, t, d):
    half = AT('n07', 'P06', 0.45)
    canaan_bg(ctx, t, cam=160 * t / d, olives=True, gy=1000)
    tent(ctx, 850, 1090, 420, 300, t)
    x = 90 + 180 * ease(clamp(t / half))
    draw_esau(ctx, x, 830, 0.52, t, facing=1, emotion='joie', look=(0.6, 0.0), pose='reach', ph=0.3)
    draw_arc(ctx, x + 140, 930, 1.0, 0.1 * math.sin(t * 3), carquois=False)
    bird = (t * 180) % 1300 - 100
    butterfly(ctx, bird, 450 + 30 * math.sin(t * 4), t, s=1.1)
    a = ease(clamp((t - half) / 0.5))
    draw_jacob(ctx, 840, 900, 0.46, t, age='jeune', facing=-1, emotion='calme' if t < half else 'joie', look=(0.4, 0.3), pose='rest' if t < half else 'hand', ph=1.9)
    marmite(ctx, 640, 1140, 0.55, t)
    if a > 0:
        sparkles(ctx, t, half, n=12, seed=61, region=(620, 560, 1000, 900))
    ground_cover(ctx, 1235, t, 'grass')

# P07 chacun son préféré
def shot_P07(ctx, t, d):
    fr = lambda f: AT('n08', 'P07', f)
    tente_bg(ctx, t, cam=0, dusk=0.45, lit=0.5)
    draw_isaac(ctx, 120, 840, 0.4, t, age='adulte', facing=1, emotion='joie', look=(0.7, 0.0), pose='reach', ph=0.7)
    draw_esau(ctx, 350, 860, 0.42, t, facing=-1, emotion='joie', look=(0.6, 0.0), pose='down', ph=0.3)
    draw_jacob(ctx, 730, 870, 0.4, t, age='jeune', facing=1, emotion='joie', look=(0.6, 0.0), pose='down', ph=1.9)
    draw_rebecca(ctx, 950, 850, 0.42, t, age='mere', facing=-1, emotion='joie', look=(0.7, 0.0), pose='reach', ph=2.1)
    for k in range(4):
        u = back(clamp((t - fr(0.08) - 0.35 * k) / 0.4))
        if u > 0: heart(ctx, 190 + 45 * (k % 2), 700 - 70 * k - 10 * math.sin(t * 3 + k), 28 * u)
        u2 = back(clamp((t - fr(0.7) - 0.3 * k) / 0.4))
        if u2 > 0: heart(ctx, 830 + 45 * (k % 2), 700 - 70 * k - 10 * math.sin(t * 3 + k), 28 * u2)
    bol(ctx, 240, 1100, 1.0, t)
    ground_cover(ctx, 1225, t, 'grass', dusk=0.45)

# P08 Jacob cuisine, Ésaü rentre épuisé
def shot_P08(ctx, t, d):
    fr = lambda f: AT('n09', 'P08', f)
    tente_bg(ctx, t, cam=0, dusk=0.55, lit=0.4)
    draw_jacob(ctx, 790, 860, 0.5, t, age='jeune', facing=-1, emotion='calme', look=(0.5, 0.4) if t < fr(0.6) else (0.7, 0.0), pose='reach' if (t % 1.4) < 0.7 else 'hand', ph=1.9)
    marmite(ctx, 560, 1150, 0.9, t)
    u = ease(clamp((t - fr(0.45)) / 1.8))
    if t > fr(0.45):
        sway = math.sin(t * 5) * 0.07 * (1 - u * 0.5)
        ctx.save(); ctx.translate(lerp(-160, 250, u), 1130); ctx.rotate(sway); ctx.translate(-lerp(-160, 250, u), -1130)
        draw_esau(ctx, lerp(-160, 250, u), 870, 0.5, t, facing=1, emotion='triste', look=(0.6, 0.4), pose='down', lid=0.55, tilt=0.1, ph=0.3)
        ctx.restore()
        for k in range(3):
            v = (t * 1.3 + k * 0.33) % 1.0
            ctx.arc(lerp(-160, 250, u) + 80 + 30 * k, 760 + 60 * v, 9 * (1 - v), 0, 2 * PI); ctx.set_source_rgba(0.6, 0.85, 1.0, 0.9); ctx.fill()
    ground_cover(ctx, 1235, t, 'grass', dusk=0.55)

# P09 « Laisse-moi manger de ce roux ! »
def shot_P09(ctx, t, d):
    tente_bg(ctx, t, cam=40, dusk=0.65, lit=0.5)
    shake = 8 * math.sin(t * 11) * (1 if (t % 2.2) < 0.8 else 0)
    draw_esau(ctx, 330 + shake, 820, 0.6, t, facing=1, emotion='peur', look=(0.8, 0.3), pose=blend_pose('rest', 'reach', ease(clamp((t - 1.0) / 0.6))), talk=talk_at(t, 0.3, LE('n10', 'P09')), ph=0.3)
    marmite(ctx, 800, 1150, 1.0, t)
    for k in range(3):
        t0 = 0.8 + 1.4 * k
        if t > t0: burst(ctx, 800, 930, (t - t0) / 0.7, 120)
    ground_cover(ctx, 1235, t, 'grass', dusk=0.65)

# P10 « Vends-moi ton droit d'aînesse »
def shot_P10(ctx, t, d):
    s12 = LT('n12', 'P10')
    tente_bg(ctx, t, cam=0, dusk=0.7, lit=0.6)
    draw_jacob(ctx, 790, 840, 0.54, t, age='jeune', facing=-1, emotion='calme', look=(0.6, -0.1), pose='reach' if t < s12 else 'down', talk=talk_at(t, AT('n11', 'P10', 0.3), LE('n11', 'P10')), ph=1.9)
    draw_esau(ctx, 290, 850, 0.52, t, facing=1, emotion='surprise', look=(0.6, -0.4) if t > s12 else (0.7, 0.0), pose='down', ph=0.3)
    bol(ctx, 560, 990, 1.0, t)
    u = back(clamp((t - AT('n11', 'P10', 0.55)) / 0.6))
    medaille(ctx, 300, 500 + 8 * math.sin(t * 3), 1.3 * u, t)
    if t > s12:
        for k in range(14):
            v = clamp((t - s12 - 0.08 * k) / 0.3)
            if v > 0:
                a_ = k * 2 * PI / 14 + t * 0.5
                star(ctx, 300 + math.cos(a_) * 120, 500 + math.sin(a_) * 120, 10 * v, t, ph=k)
    ground_cover(ctx, 1235, t, 'grass', dusk=0.7)

# P11 « Je m'en vais mourir »
def shot_P11(ctx, t, d):
    tente_bg(ctx, t, cam=80, dusk=0.8, lit=0.7)
    drama = ease(clamp((t - 1.0) / 0.8))
    ctx.save(); ctx.translate(330, 1150); ctx.rotate(-0.12 * drama); ctx.translate(-330, -1150)
    draw_esau(ctx, 330, 840, 0.58, t, facing=1, emotion='triste', look=(0.3, -0.5), pose=blend_pose('rest', 'hand', drama), lid=1.0 - 0.8 * bump(t, 1.6, 1.6), talk=talk_at(t, AT('n13', 'P11', 0.2), LE('n13', 'P11')), ph=0.3)
    ctx.restore()
    draw_jacob(ctx, 830, 880, 0.46, t, age='jeune', facing=-1, emotion='calme', look=(0.6, 0.0), pose='rest', ph=1.9)
    bol(ctx, 640, 1060, 1.1, t)
    medaille(ctx, 540 + 40 * math.sin(t * 2), 470 + 30 * math.sin(t * 3), 0.9 - 0.2 * drama, t, a=1.0 - 0.35 * drama)
    ground_cover(ctx, 1235, t, 'grass', dusk=0.8)

# P12 il jure ; l'échange
def shot_P12(ctx, t, d):
    fr = lambda f: AT('n14', 'P12', f)
    tente_bg(ctx, t, cam=0, dusk=0.85, lit=0.8)
    swap = ease(clamp((t - fr(0.75)) / 1.3))
    draw_esau(ctx, 270, 850, 0.52, t, facing=1, emotion='calme' if swap < 0.9 else 'joie', look=(0.6, 0.0), pose='wave' if fr(0.5) < t < fr(0.95) else ('reach' if swap > 0.5 else 'down'), talk=talk_at(t, fr(0.55), fr(0.95)), ph=0.3)
    draw_jacob(ctx, 810, 850, 0.52, t, age='jeune', facing=-1, emotion='joie' if swap > 0.6 else 'calme', look=(0.6, 0.0), pose='reach', talk=talk_at(t, fr(0.08), fr(0.45)), ph=1.9)
    bol(ctx, lerp(650, 430, swap), 960 + 60 * math.sin(PI * swap), 1.1, t)
    medaille(ctx, lerp(360, 720, swap), 560 - 120 * math.sin(PI * swap), 1.1, t)
    if swap >= 1: sparkles(ctx, t, fr(0.75) + 1.3, n=24, seed=121, region=(540, 380, 960, 800))
    ground_cover(ctx, 1235, t, 'grass', dusk=0.85)

# P13 il mange, se lève et s'en va
def shot_P13(ctx, t, d):
    fr = lambda f: AT('n15', 'P13', f)
    tente_bg(ctx, t, cam=0, dusk=1.0, night=0.35, lit=0.8)
    go = ease(clamp((t - fr(0.3)) / (d - fr(0.3))))
    eat = t < fr(0.3)
    x = lerp(350, -120, go)
    draw_esau(ctx, x, 850 + (0 if eat else -10 * abs(math.sin(t * 6))), 0.5, t, facing=1 if eat else -1, emotion='joie', look=(0.3, 0.5) if eat else (0.6, 0.0), pose='hold' if eat else 'down', ph=0.3)
    if eat: bol(ctx, x + 10, 955 - 40 * abs(math.sin(t * 5)), 1.0, t)
    else: bol(ctx, 420, 1120, 1.0, t, full=0.0)
    a = ease(clamp((t - fr(0.6)) / 0.8))
    draw_jacob(ctx, 780, 850, 0.52, t, age='jeune', facing=-1, emotion='calme', look=(0.5, -0.4) if a > 0 else (0.6, 0.0), pose='down', ph=1.9)
    medaille(ctx, 780, 530 + 8 * math.sin(t * 3), 1.0 + 0.15 * a, t)
    if a > 0: burst(ctx, 780, 530, (t - fr(0.6)) / 0.9, 160)
    ground_cover(ctx, 1235, t, 'grass', dusk=1.0, night=0.35)

# P14 quiz gratuit
def shot_P14(ctx, t, d):
    quiz_shot(ctx, t, d, 'P14', 'n16', lambda c, tt: tente_bg(c, tt, dusk=0.6, lit=0.6),
              hero=lambda c, tt, pose: draw_jacob(c, 140, 900, 0.32, tt, age='jeune', facing=1, emotion='joie', pose=pose, look=(0.6, -0.1), ph=1.9))

# P15 la nuit : abonne-toi ; et toi ?
def shot_P15(ctx, t, d):
    ans = MK('answer', 'P15')
    tente_bg(ctx, t, cam=0, dusk=1.0, night=0.7, lit=0.9)
    stars_field(ctx, t, 110, 33, (0, -100, W, 760), a=0.5 + 0.5 * clamp((t - ans) / 1.0), rmin=2, rmax=6)
    campfire(ctx, 540, 1110, 0.9, t)
    draw_esau(ctx, 290, 870, 0.46, t, facing=1, emotion='calme', look=(0.5, -0.4), pose='down', ph=0.3)
    draw_jacob(ctx, 790, 870, 0.46, t, age='jeune', facing=-1, emotion='joie', look=(0.5, -0.4), pose='down' if t < ans else blend_pose('down', 'open', clamp((t - ans) / 0.8)), ph=1.9)
    medaille(ctx, 540, 500, 0.9 * back(clamp((t - ans) / 0.6)), t)
    if t > ans: sparkles(ctx, t, ans, n=22, seed=9, region=(200, 300, 880, 900))
    for k in range(3):
        t0 = 0.8 + 2.0 * k
        if t > t0: burst(ctx, 200 + 340 * k, 380 + 60 * (k % 2), (t - t0) / 0.8, 60)
    ground_cover(ctx, 1235, t, 'grass', dusk=1.0, night=0.7)

SHOT_FN = {n: globals()['shot_' + n] for n in ['P%02d' % i for i in range(1, 16)]}
