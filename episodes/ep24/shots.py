"""Épisode 24 — Genèse 37.1-11 : plans dessinés (P01..P13). Les rêves de Joseph. Aucun texte dans les dessins, aucun zoom."""
from scenes import *
from characters import draw_joseph, draw_jacob, draw_frere

def champ(ctx, t, cam=0.0, dusk=0.0, night=0.0):
    canaan_bg(ctx, t, cam=cam, dusk=dusk, night=night, olives=True)

def nuit(ctx, t, night=0.9):
    canaan_bg(ctx, t, cl=0.15, dusk=1.0, night=night, olives=False)
    stars_field(ctx, t, 80, 17, (0, -100, W, 760), a=night, rmin=2, rmax=5)

def agneau(ctx, x, y, s, t, ph=0.0, facing=1):
    """Petit mouton blanc ; (x, y) = au sol."""
    ctx.save(); ctx.translate(x, y - abs(math.sin(t * 2.6 + ph)) * 5); ctx.scale(facing * s, s)
    ctx.set_line_width(11); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hx('#4a3a2e'))
    for xx in (-42, -18, 18, 42): ctx.move_to(xx, -36); ctx.line_to(xx, -2); ctx.stroke()
    for cx_, cy_, r in ((-40, -66, 34), (0, -76, 42), (40, -66, 34), (-18, -48, 34), (20, -48, 34)):
        ctx.arc(cx_, cy_, r, 0, 2 * PI); ctx.set_source_rgba(*hx('#f6f1e6')); ctx.fill()
    ellipse_path(ctx, 68, -90, 24, 28); ctx.set_source_rgba(*hx('#d9b99a')); ctx.fill()
    ellipse_path(ctx, 50, -102, 10, 18); ctx.fill()
    ctx.set_source_rgba(*hx(INKB)); ctx.arc(74, -96, 4, 0, 2 * PI); ctx.fill()
    ctx.arc(68, -116, 18, 0, 2 * PI); ctx.set_source_rgba(*hx('#f6f1e6')); ctx.fill()
    ctx.restore()

def gerbe(ctx, x, y, s, t, lean=0.0, a=1.0, halo=0.0):
    """Gerbe d'épis liée ; (x, y) = le pied ; lean : penchée (rad) ; halo : lumière."""
    if halo > 0:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, y - 150 * s, 220 * s, '#ffe39a', 0.6 * halo); ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.save(); ctx.translate(x, y); ctx.rotate(lean); ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(-5, 6):
        topx = k * 17 + 2 * math.sin(t * 2 + k); topy = -262 + abs(k) * 7
        ctx.set_line_width(9); ctx.set_source_rgba(*hx('#b8862a', a)); ctx.move_to(k * 8, 0); ctx.curve_to(k * 3, -80, k * 3, -130, topx, topy); ctx.stroke()
        for j in range(4):
            yy = topy + j * 17
            for side in (-1, 1):
                ctx.save(); ctx.translate(topx - k * j * 1.6 + side * 8, yy); ctx.rotate(side * 0.5 + k * 0.06)
                ellipse_path(ctx, 0, 0, 7, 14); ctx.set_source_rgba(*hx('#f2c84b', a)); ctx.fill(); ctx.restore()
    ctx.set_line_width(20); ctx.set_source_rgba(*hx('#8a5a22', a)); ctx.move_to(-34, -104); ctx.curve_to(-10, -94, 10, -94, 34, -104); ctx.stroke()
    ctx.restore()

def les_freres(ctx, t, y, s, emotion='calme', pose='down', xs=(110, 280, 800, 970), ks=(0, 1, 2, 3), look_to=540, talk=0.0):
    for i, (x, k) in enumerate(zip(xs, ks)):
        f = 1 if x < look_to else -1
        draw_frere(ctx, k, x, y + 14 * (i % 2), s, t, facing=f, emotion=emotion, ph=1.3 * i + k, pose=pose, look=(0.7, 0.0), talk=talk)

# P01 accroche : le songe
def astres(ctx, t, u, bow, cx=540, cy=700):
    """Soleil, lune et onze étoiles autour de Joseph ; bow (0..1) : ils s'inclinent devant lui."""
    b = ease(bow)
    sx, sy = cx - 300, lerp(330, 560, b)
    mx, my = cx + 300, lerp(330, 560, b)
    sun(ctx, sx, sy + 8 * math.sin(t * 2), 76 * u, t)
    moon(ctx, mx, my + 8 * math.sin(t * 2 + 1), 70 * u, t, clamp(u))
    for k in range(11):
        an = PI * (1.0 + k / 10.0)
        x = cx + math.cos(an) * lerp(440, 400, b)
        y0 = cy + math.sin(an) * 470
        y = lerp(y0, max(y0 + 150, 560) if abs(x - cx) > 200 else y0 + 190, b)
        dip = math.sin(t * 3 + k * 0.6) * 10
        v = back(clamp(u * 1.6 - 0.06 * k))
        if v > 0:
            ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, y + dip, 70, '#fff0b0', 0.6 * v); ctx.set_operator(cairo.OPERATOR_OVER)
            star(ctx, x, y + dip, 30 * v, t, ph=k)

def shot_P01(ctx, t, d):
    nuit(ctx, t)
    astres(ctx, t, clamp(t / 0.8), clamp((t - d * 0.42) / 1.6), cy=820)
    draw_joseph(ctx, 540, 850, 0.58, t, facing=1, emotion='surprise', look=(0.5 * math.sin(t * 1.5), -0.7), pose='open', ph=0.7)
    if t > d * 0.62: burst(ctx, 540, 720, (t - d * 0.62) / 0.8, 200)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.9)

# P02 Joseph fait paître le troupeau avec ses frères
def shot_P02(ctx, t, d):
    cam = 160 * t / d
    champ(ctx, t, cam=cam)
    sun(ctx, 880, 260, 72, t)
    for k, (x, s) in enumerate(((150, 0.9), (330, 0.75), (900, 0.95), (720, 0.7))):
        agneau(ctx, x - cam * 0.4, 1010 + 22 * (k % 2), s, t, ph=k * 1.7, facing=1 if k < 2 else -1)
    fr_ = AT('n02', 'P02', 0.62)
    draw_frere(ctx, 0, 190, 900, 0.36, t, facing=1, emotion='calme', ph=0.3, look=(0.6, 0.0))
    draw_frere(ctx, 4, 900, 920, 0.36, t, facing=-1, emotion='joie', ph=2.3, look=(0.6, 0.0), pose='hand' if t > 1.0 else 'down')
    x = 500 + 90 * t / d
    draw_joseph(ctx, x, 880, 0.54, t, facing=1, emotion='calme', look=(0.7, -0.1) if t < fr_ else (-0.7, 0.0), pose='down', ph=0.7, tunique=False)
    staff(ctx, x + 104, 1045, 0.95, 0.1)
    for k, (x_, s) in enumerate(((60, 0.85), (1010, 0.8))):
        agneau(ctx, x_ + cam * 0.3, 1150, s, t, ph=k * 3, facing=1 if k == 0 else -1)
    ground_cover(ctx, 1230, t, 'grass')

# P03 Israël aime Joseph
def shot_P03(ctx, t, d):
    camp_bg(ctx, t, dusk=0.3, sun_hi=True)
    draw_jacob(ctx, 350, 850, 0.6, t, age='vieux', facing=1, emotion='joie', look=(0.8, 0.1), pose=(-0.16, 0.12, 1.35, 0.3), ph=1.9)
    draw_joseph(ctx, 720, 880, 0.53, t, facing=-1, emotion='joie', look=(0.7, -0.2), pose='down', ph=0.7, tunique=False)
    for k in range(5):
        u = (t * 0.35 + k / 5.0) % 1.0
        heart_x = 540 + 60 * math.sin(k * 2.1 + t); heart_y = 760 - 260 * u
        ctx.save(); ctx.translate(heart_x, heart_y); ctx.scale(1.0 - 0.3 * u, 1.0 - 0.3 * u)
        ctx.move_to(0, 16); ctx.curve_to(-42, -10, -26, -42, 0, -20); ctx.curve_to(26, -42, 42, -10, 0, 16); ctx.close_path()
        ctx.set_source_rgba(*hx('#ff6f8a', 0.9 * min(1.0, (1 - u) * 2) * min(1.0, u * 6))); ctx.fill(); ctx.restore()
    ground_cover(ctx, 1225, t, 'grass', dusk=0.3)

# P04 la tunique de plusieurs couleurs
def shot_P04(ctx, t, d):
    k_ = AT('n04', 'P04', 0.45)
    camp_bg(ctx, t, dusk=0.15)
    on = t > k_
    cols = ['#e0483a', '#f08c28', '#f5c93a', '#4aa85a', '#3f7fd0', '#8a55b8']
    if on:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 640, 900, 420, '#ffe39a', 0.55 * (1 - 0.4 * clamp((t - k_) / 1.5))); ctx.set_operator(cairo.OPERATOR_OVER)
        for i, c in enumerate(cols):
            u = clamp((t - k_) / 1.0)
            ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hx(c, 0.75))
            ctx.arc(640, 900, 250 + i * 26, PI * 1.05, PI * (1.05 + 0.9 * ease(u))); ctx.stroke()
    draw_jacob(ctx, 270, 860, 0.56, t, age='vieux', facing=1, emotion='joie', look=(0.8, 0.0), pose=(-0.16, 0.12, 1.45, 0.25), ph=1.9)
    hop = abs(math.sin(t * 8)) * 22 if (on and t < k_ + 1.6) else 0
    draw_joseph(ctx, 660, 860 - hop, 0.6, t, facing=-1, emotion='joie' if on else 'surprise', look=(0.6, 0.0), pose='open' if on else 'down', ph=0.7, tunique=on)
    if on: burst(ctx, 660, 900, (t - k_) / 0.8, 330); sparkles(ctx, t, k_, n=34, seed=41, region=(340, 500, 980, 1150), decay=0.1)
    ground_cover(ctx, 1225, t, 'grass', dusk=0.15)

# P05 les frères le prennent en haine
def shot_P05(ctx, t, d):
    champ(ctx, t, dusk=0.55)
    g = AT('n05', 'P05', 0.42)
    mad = t > g
    ctx.set_source_rgba(0.12, 0.08, 0.2, 0.16 * ease(clamp((t - g) / 1.0))); ctx.rectangle(-20, -100, W + 40, H); ctx.fill()
    les_freres(ctx, t, 860, 0.38, emotion='triste' if not mad else 'peur', pose='rest' if mad else 'down', xs=(120, 280, 810, 965), ks=(0, 1, 2, 5))
    draw_joseph(ctx, 545, 870, 0.54, t, facing=1 if (t % 3.0) < 1.6 else -1, emotion='joie' if not mad else 'triste', look=(0.7, 0.0), pose='down', ph=0.7)
    ground_cover(ctx, 1230, t, 'grass', dusk=0.55)

# P06 « Écoutez donc ce songe ! »
def shot_P06(ctx, t, d):
    champ(ctx, t, dusk=0.25)
    k_ = AT('n06', 'P06', 0.45)
    les_freres(ctx, t, 890, 0.36, pose='rest', xs=(110, 270, 820, 970), ks=(0, 1, 2, 3))
    draw_joseph(ctx, 545, 860, 0.58, t, facing=1, emotion='joie', look=(0.3 * math.sin(t * 2), 0.0), pose='open' if t > k_ else 'hand', talk=talk_at(t, k_, LE('n06', 'P06')), ph=0.7)
    b = back(clamp((t - 0.5) / 0.6))
    if b > 0:
        ctx.save(); ctx.translate(540, 470); ctx.scale(b, b)
        ctx.set_source_rgba(1, 0.98, 0.92, 0.95)
        ellipse_path(ctx, 0, 0, 180, 140); ctx.fill(); ctx.arc(-20, 180, 30, 0, 2 * PI); ctx.fill(); ctx.arc(-6, 238, 17, 0, 2 * PI); ctx.fill()
        gerbe(ctx, 0, 100, 0.6, t)
        ctx.restore()
    ground_cover(ctx, 1230, t, 'grass', dusk=0.25)

# P07 le songe des gerbes
def shot_P07(ctx, t, d):
    champ(ctx, t, cam=200, dusk=0.1)
    sun(ctx, 880, 250, 70, t)
    ctx.set_source(lg(0, 900, 0, 1200, [(0, '#e8c765', 1), (1, '#b89438', 1)])); ctx.move_to(-20, 960); ctx.curve_to(300, 920, 760, 990, W + 20, 930); ctx.line_to(W + 20, 1240); ctx.line_to(-20, 1240); ctx.close_path(); ctx.fill()
    rise = AT('n07', 'P07', 0.62)
    bow = ease(clamp((t - AT('n08', 'P07', 0.45)) / 1.2))
    u = back(clamp((t - rise) / 0.9))
    # onze gerbes autour : au fond puis devant
    pos = [(150, 940), (290, 900), (430, 880), (650, 880), (790, 900), (930, 940), (110, 1080), (260, 1140), (540, 1175), (820, 1140), (970, 1080)]
    ring = ease(clamp((t - AT('n08', 'P07', 0.05)) / 1.0))
    def one(x, y):
        x2, y2 = lerp(x, 540 + (x - 540) * 0.82, ring), y
        side = 1 if x < 540 else (-1 if x > 540 else 0)
        lean = side * 0.95 * bow
        sy = 1.0 - (0.35 * bow if side == 0 else 0.0)
        ctx.save(); ctx.translate(x2, y2); ctx.scale(1, sy); gerbe(ctx, 0, 0, 0.55, t, lean=lean); ctx.restore()
    for x, y in pos[:6]: one(x, y)
    gerbe(ctx, 540, 1070 - 20 * u, 0.55 + 0.45 * u, t, lean=1.35 * (1 - clamp((t - rise) / 0.9)), halo=clamp(u))
    for x, y in pos[6:]: one(x, y)
    if t > rise: burst(ctx, 540, 820, (t - rise) / 0.9, 260)
    if bow >= 1: sparkles(ctx, t, AT('n08', 'P07', 0.45) + 1.2, n=20, seed=71, region=(220, 620, 860, 940))
    ground_cover(ctx, 1235, t, 'grass', dusk=0.1)

# P08 « Est-ce que tu régneras sur nous ? »
def shot_P08(ctx, t, d):
    champ(ctx, t, dusk=0.6)
    ctx.set_source_rgba(0.12, 0.08, 0.2, 0.2); ctx.rectangle(-20, -100, W + 40, H); ctx.fill()
    g = AT('n09', 'P08', 0.2)
    j = AT('n09', 'P08', 0.66)
    q = back(clamp((t - g) / 0.5))
    if q > 0:   # une couronne barrée d'un point d'interrogation dessiné
        ctx.save(); ctx.translate(540, 480); ctx.scale(q, q); ctx.rotate(0.05 * math.sin(t * 3))
        ctx.move_to(-120, 60); ctx.line_to(-140, -70); ctx.line_to(-62, -10); ctx.line_to(0, -100); ctx.line_to(62, -10); ctx.line_to(140, -70); ctx.line_to(120, 60); ctx.close_path()
        ctx.set_source(lg(0, -100, 0, 60, [(0, '#ffe07a', 1), (1, '#d99a1e', 1)])); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INKB, 0.7)); ctx.set_line_width(6); ctx.stroke()
        ctx.restore()
    les_freres(ctx, t, 850, 0.42, emotion='surprise' if t < j else 'peur', pose='open' if g < t < j else 'rest', xs=(130, 310, 760, 940), ks=(2, 0, 1, 5), talk=talk_at(t, g, j - 0.4))
    draw_joseph(ctx, 540, 940, 0.46, t, facing=1 if (t % 2.4) < 1.2 else -1, emotion='surprise' if t < j else 'triste', look=(0.7, -0.3), pose='down', ph=0.7)
    ground_cover(ctx, 1230, t, 'grass', dusk=0.6)

# P09 le second songe
def shot_P09(ctx, t, d):
    nuit(ctx, t)
    a0 = AT('n10', 'P09', 0.28)
    bow = clamp((t - AT('n10', 'P09', 0.72)) / 1.4)
    astres(ctx, t, clamp((t - a0) / 1.6), bow, cy=840)
    draw_joseph(ctx, 540, 860, 0.56, t, facing=1, emotion='surprise' if t < a0 + 1.5 else 'joie', look=(0.5 * math.sin(t * 1.3), -0.7), pose='open' if bow > 0 else 'hand', ph=0.7)
    if bow >= 1: burst(ctx, 540, 700, (t - AT('n10', 'P09', 0.72) - 1.4) / 0.9, 260)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.9)

# P10 son père le réprimande
def shot_P10(ctx, t, d):
    camp_bg(ctx, t, dusk=0.4)
    g = AT('n11', 'P10', 0.2)
    draw_jacob(ctx, 350, 850, 0.6, t, age='vieux', facing=1, emotion='surprise', look=(0.8, 0.1), pose=(-0.3, 1.5, 1.9, 0.6) if t > g else 'rest', talk=talk_at(t, g, LE('n11', 'P10')), tilt=0.04 * math.sin(t * 3), ph=1.9)
    draw_joseph(ctx, 740, 890, 0.5, t, facing=-1, emotion='surprise' if t < g + 2.0 else 'triste', look=(0.6, -0.3), pose='down', ph=0.7)
    draw_frere(ctx, 1, 960, 930, 0.32, t, facing=-1, emotion='calme', ph=2.0, pose='rest', look=(0.7, 0.0))
    draw_frere(ctx, 3, 90, 940, 0.32, t, facing=1, emotion='calme', ph=3.0, pose='rest', look=(0.7, 0.0))
    for k in range(3):
        t0 = g + 0.6 + 1.6 * k
        if t > t0: burst(ctx, 470, 700, (t - t0) / 0.6, 80)
    ground_cover(ctx, 1225, t, 'grass', dusk=0.4)

# P11 l'envie des frères ; le père garde le souvenir
def shot_P11(ctx, t, d):
    g = AT('n12', 'P11', 0.5)
    camp_bg(ctx, t, dusk=0.75, lit=0.6, sun_hi=False)
    a = ease(clamp((t - g) / 0.8))
    les_freres(ctx, t, 930, 0.34, emotion='peur', pose='rest', xs=(640, 780, 910, 1010), ks=(0, 2, 1, 4), look_to=0)
    draw_jacob(ctx, 300, 860, 0.62, t, age='vieux', facing=1, emotion='calme', look=(0.2, -0.6) if a > 0.3 else (0.8, 0.0), pose='hand' if a > 0.3 else 'down', ph=1.9)
    if a > 0:
        ctx.save(); ctx.push_group()
        ctx.set_source_rgba(0.13, 0.17, 0.36, 0.95); ellipse_path(ctx, 420, 470, 210, 170); ctx.fill()
        ctx.arc(330, 670, 30, 0, 2 * PI); ctx.fill(); ctx.arc(312, 728, 17, 0, 2 * PI); ctx.fill()
        sun(ctx, 310, 450, 40, t); moon(ctx, 535, 450, 36, t, 1.0)
        for k in range(11):
            an = PI * (1.05 + 0.9 * k / 10.0)
            star(ctx, 420 + math.cos(an) * 150, 500 + math.sin(an) * 140, 16, t, ph=k)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()
    ground_cover(ctx, 1225, t, 'grass', dusk=0.75)

# P12 quiz gratuit
def shot_P12(ctx, t, d):
    quiz_shot(ctx, t, d, 'P12', 'n13', lambda c, tt: camp_bg(c, tt, dusk=0.6, sun_hi=False, lit=0.6),
              hero=lambda c, tt, pose: draw_joseph(c, 140, 900, 0.32, tt, facing=1, emotion='joie', pose=pose, look=(0.6, -0.1), ph=0.7))

# P13 abonne-toi ; et toi ?
def shot_P13(ctx, t, d):
    ans = MK('answer', 'P13')
    champ(ctx, t, cam=220, dusk=0.55)
    sun(ctx, 850, 640, 76, t)
    agneau(ctx, 830, 1100, 0.9, t, ph=1.0, facing=-1)
    draw_joseph(ctx, 450, 860, 0.58, t, facing=1, emotion='joie' if t > ans else 'calme', look=(0.4, -0.3), pose='down' if t < ans else blend_pose('down', 'open', clamp((t - ans) / 0.8)), ph=0.7)
    if t > ans: sparkles(ctx, t, ans, n=22, seed=9, region=(200, 300, 880, 900))
    for k in range(3):
        t0 = 0.8 + 2.0 * k
        if t > t0: burst(ctx, 200 + 340 * k, 420 + 60 * (k % 2), (t - t0) / 0.8, 60)
    ground_cover(ctx, 1235, t, 'grass', dusk=0.55)

SHOT_FN = {n: globals()['shot_' + n] for n in ['P%02d' % i for i in range(1, 14)]}
