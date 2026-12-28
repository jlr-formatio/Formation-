"""Épisode 26 — Genèse 40.1-23 : plans dessinés (P01..P10). Joseph en prison, le songe de l'échanson, l'oubli. Aucun texte dans les dessins, aucun zoom, Dieu jamais représenté."""
from scenes import *
from characters import draw_joseph, draw_officier

def tinte(c0, c1, u):
    a = hx(c0); b = hx(c1)
    return tuple(lerp(a[i], b[i], u) for i in range(3))

# ---------------------------------------------------------------- décor : la prison (mur de pierre, fenêtre à barreaux, torche)
def prison_bg(ctx, t, night=0.0, torch=True, floor_y=1165, win=(830, 470)):
    ctx.set_source(lg(0, -100, 0, floor_y, [(0, '#5a5468', 1), (1, '#2e2a3a', 1)])); ctx.rectangle(-20, -100, W + 40, floor_y + 100); ctx.fill()
    ctx.set_source_rgba(*hx('#1e1a28', 0.55)); ctx.set_line_width(5)
    for r in range(0, 11):
        y = r * 120 - 20
        ctx.move_to(-20, y); ctx.line_to(W + 20, y); ctx.stroke()
        off = 110 if r % 2 else 0
        for k in range(-1, 6):
            x = off + k * 220 + (r * 37) % 40; ctx.move_to(x, y); ctx.line_to(x, y + 120); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.05)
    for r in range(0, 11, 2): ctx.rectangle(-20, r * 120 - 20, W + 40, 60); ctx.fill()
    # fenêtre à barreaux : l'arche laisse voir le ciel (jour -> nuit)
    wx, wy = win; ww, wh = 210, 330
    ctx.move_to(wx - ww / 2, wy + wh / 2); ctx.line_to(wx - ww / 2, wy - wh / 2 + ww / 2); ctx.arc(wx, wy - wh / 2 + ww / 2, ww / 2, PI, 2 * PI); ctx.line_to(wx + ww / 2, wy + wh / 2); ctx.close_path()
    ctx.set_source(lg(0, wy - wh / 2, 0, wy + wh / 2, [(0, '#%02x%02x%02x' % tuple(int(255 * c) for c in tinte('#7fc4ee', '#0e1438', night)), 1), (1, '#%02x%02x%02x' % tuple(int(255 * c) for c in tinte('#dff3fb', '#2a2f66', night)), 1)])); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    if night > 0.2:
        for k in range(9): star(ctx, wx - 80 + (k * 53) % 160, wy - 150 + (k * 71) % 280, 4 + k % 3, t, ph=k, a=clamp((night - 0.2) * 1.6))
    ctx.restore()
    ctx.set_source_rgba(*hx('#1e1a28', 0.95)); ctx.set_line_width(14); ctx.stroke()
    ctx.set_line_width(9); ctx.set_source_rgba(*hx('#2a2530'))
    for k in range(-2, 3): ctx.move_to(wx + k * 40, wy - wh / 2 - 6); ctx.line_to(wx + k * 40, wy + wh / 2); ctx.stroke()
    ctx.move_to(wx - ww / 2, wy - 20); ctx.line_to(wx + ww / 2, wy - 20); ctx.stroke()
    # faisceau de lumière du jour
    lt = 1.0 - night
    if lt > 0.05:
        ctx.set_operator(cairo.OPERATOR_ADD)
        ctx.move_to(wx - 90, wy + wh / 2); ctx.line_to(wx + 90, wy + wh / 2); ctx.line_to(wx - 120, floor_y + 40); ctx.line_to(wx - 520, floor_y + 40); ctx.close_path()
        ctx.set_source(lg(wx, wy, wx - 300, floor_y, [(0, '#fff3c0', 0.24 * lt), (1, '#fff3c0', 0.04 * lt)])); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_OVER)
    if torch: torche(ctx, 110, 640, 0.95, t, a=0.95)
    # sol de dalles et de paille
    ctx.set_source(lg(0, floor_y, 0, H, [(0, '#463e50', 1), (1, '#1c1823', 1)])); ctx.rectangle(-20, floor_y, W + 40, H - floor_y + 20); ctx.fill()
    ctx.set_source_rgba(*hx('#1a1620', 0.7)); ctx.set_line_width(5)
    ctx.move_to(-20, floor_y + 110); ctx.line_to(W + 20, floor_y + 110); ctx.stroke()
    ctx.set_source_rgba(*hx('#b8975a', 0.8)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(5)
    for k in range(26):
        sx = (k * 211) % (W + 100) - 30; sy = floor_y + 24 + (k * 67) % 70
        ctx.move_to(sx, sy); ctx.line_to(sx + 40 + (k % 4) * 8, sy - 8 + (k % 3) * 6); ctx.stroke()
    if torch:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 110, 640, 420, '#ff9a3c', 0.16 + 0.03 * math.sin(t * 9)); ctx.set_operator(cairo.OPERATOR_OVER)

def palais_bg(ctx, t):
    """La cour de Pharaon : mur ocre, colonnes à chapiteau de lotus, rideau rouge, dallage, lumière chaude."""
    ctx.set_source(lg(0, -100, 0, 1165, [(0, '#f0d9a0', 1), (1, '#c9a35a', 1)])); ctx.rectangle(-20, -100, W + 40, 1265); ctx.fill()
    ctx.set_source_rgba(*hx('#2aa6a0', 0.9)); ctx.rectangle(-20, 300, W + 40, 46); ctx.fill()
    ctx.set_source_rgba(*hx('#c0392b', 0.9)); ctx.rectangle(-20, 346, W + 40, 18); ctx.fill()
    for k in range(-1, 11):
        ctx.move_to(k * 120, 300); ctx.line_to(k * 120 + 60, 346); ctx.line_to(k * 120 + 120, 300); ctx.close_path(); ctx.set_source_rgba(*hx('#f6d86a', 0.9)); ctx.fill()
    for cx in (110, 970):
        ctx.set_source(lg(cx - 70, 0, cx + 70, 0, [(0, '#c8a05c', 1), (0.5, '#f4e2b4', 1), (1, '#b88a44', 1)])); ctx.rectangle(cx - 70, 120, 140, 1060); ctx.fill()
        ctx.set_source_rgba(*hx('#9a7438', 0.5)); ctx.set_line_width(4)
        for k in (-35, 0, 35): ctx.move_to(cx + k, 200); ctx.line_to(cx + k, 1170); ctx.stroke()
        ctx.move_to(cx - 100, 200); ctx.curve_to(cx - 90, 100, cx - 40, 80, cx, 60); ctx.curve_to(cx + 40, 80, cx + 90, 100, cx + 100, 200); ctx.close_path()
        ctx.set_source(lg(0, 60, 0, 200, [(0, '#2aa6a0', 1), (1, '#1f7f7a', 1)])); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INK, 0.35)); ctx.set_line_width(4); ctx.stroke()
    ctx.set_source(lg(0, 400, 0, 1000, [(0, '#a8281e', 1), (1, '#7a1a14', 1)]))
    ctx.move_to(250, 380); ctx.curve_to(300, 700, 220, 900, 260, 1160); ctx.line_to(330, 1160); ctx.curve_to(290, 900, 360, 700, 320, 380); ctx.close_path(); ctx.fill()
    ctx.move_to(750, 380); ctx.curve_to(710, 700, 790, 900, 750, 1160); ctx.line_to(820, 1160); ctx.curve_to(860, 900, 780, 700, 830, 380); ctx.close_path(); ctx.fill()
    ctx.set_source(lg(0, 1165, 0, H, [(0, '#b88a4a', 1), (1, '#7a5428', 1)])); ctx.rectangle(-20, 1165, W + 40, H - 1145); ctx.fill()
    ctx.set_source_rgba(*hx('#5a3a1a', 0.5)); ctx.set_line_width(4)
    for k in range(0, 9): ctx.move_to(k * 140 - 20, 1165); ctx.line_to(k * 200 - 400, H); ctx.stroke()
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 540, 380, 700, '#fff0b0', 0.22); ctx.set_operator(cairo.OPERATOR_OVER)

# ---------------------------------------------------------------- objets : coupe d'or, vigne à trois branches, couronne
def coupe(ctx, x, y, s, t, lum=0.0, juice=0.0, a=1.0):
    """Coupe de Pharaon (gobelet d'or) ; (x, y) = le milieu du pied ; juice (0..1) : elle se remplit de jus de raisin."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if lum > 0: ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 0, -110, 190, '#ffe39a', 0.5 * lum * a); ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.move_to(-60, -150); ctx.curve_to(-62, -70, -30, -48, -10, -40); ctx.line_to(-10, -14); ctx.curve_to(-40, -10, -50, -4, -52, 0)
    ctx.line_to(52, 0); ctx.curve_to(50, -4, 40, -10, 10, -14); ctx.line_to(10, -40); ctx.curve_to(30, -48, 62, -70, 60, -150); ctx.close_path()
    ctx.set_source(lg(-60, 0, 60, 0, [(0, '#b8841c', a), (0.45, '#ffe28a', a), (1, '#c98f1e', a)])); ctx.fill_preserve(); ctx.set_source_rgba(*hx('#6a4a0a', 0.7 * a)); ctx.set_line_width(5); ctx.stroke()
    if juice > 0:
        ctx.save(); ctx.move_to(-60, -150); ctx.curve_to(-62, -70, -30, -48, -10, -40); ctx.line_to(10, -40); ctx.curve_to(30, -48, 62, -70, 60, -150); ctx.close_path(); ctx.clip()
        ctx.rectangle(-70, -150 + (1 - juice) * 100, 140, 120); ctx.set_source_rgba(*hx('#7a2a8a', 0.95 * a)); ctx.fill(); ctx.restore()
    ellipse_path(ctx, 0, -150, 60, 12); ctx.set_source_rgba(*hx('#ffe9a8', a)); ctx.fill_preserve(); ctx.set_source_rgba(*hx('#8a5f10', 0.8 * a)); ctx.set_line_width(4); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.5 * a); ellipse_path(ctx, -34, -100, 8, 30, 0.2); ctx.fill()
    ctx.restore()

def raisin(ctx, x, y, s, a=1.0):
    """Une grappe de raisins mûrs ; (x, y) = l'attache."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for (px, py) in ((0, 18), (-18, 38), (18, 38), (-34, 60), (0, 60), (34, 60), (-18, 82), (18, 82), (0, 104)):
        ctx.arc(px, py, 19, 0, 2 * PI); ctx.set_source(rg(px - 6, py - 6, 2, 20, [(0, '#c77ad8', a), (1, '#6a2a8a', a)])); ctx.fill_preserve(); ctx.set_source_rgba(*hx('#3a1250', 0.5 * a)); ctx.set_line_width(2); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.45 * a); ctx.arc(px - 6, py - 7, 4, 0, 2 * PI); ctx.fill()
    ctx.restore()

def vigne(ctx, x, y, s, t, grow, fruit=1.0, drop=0.0):
    """Le cep et ses trois sarments (Genèse 40.9-10) ; (x, y) = le pied ; grow (0..1) : il pousse ; fruit (0..1) : les raisins mûrissent ; drop (0..1) : la grappe du milieu se détache."""
    g = ease(clamp(grow))
    if g <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    sw = math.sin(t * 1.5) * 5
    ctx.set_line_width(34); ctx.set_source_rgba(*hx('#6a4326')); ctx.move_to(0, 0); ctx.curve_to(-10, -90 * g, 10, -170 * g, 0, -230 * g); ctx.stroke()
    ctx.set_line_width(22); ctx.set_source_rgba(*hx('#7e5430')); ctx.move_to(0, 0); ctx.curve_to(-10, -90 * g, 10, -170 * g, 0, -230 * g); ctx.stroke()
    ends = ((-250, -330), (0, -420), (250, -330))
    for k, (ex, ey) in enumerate(ends):
        ex *= g; ey = -230 + (ey + 230) * g
        ctx.set_line_width(20); ctx.set_source_rgba(*hx('#7e5430')); ctx.move_to(0, -230 * g); ctx.curve_to(ex * 0.3, -230 * g - 50 * g, ex * 0.8 + sw, ey + 30, ex + sw, ey); ctx.stroke()
        for j in range(4):
            u = 0.25 + 0.22 * j; lx = lerp(0, ex + sw, u); ly = lerp(-230 * g, ey, u)
            for sd in (-1, 1):
                if g * 4 < j + sd * 0.1 + 1: continue
                ctx.save(); ctx.translate(lx, ly); ctx.rotate(sd * 0.9 + 0.12 * math.sin(t * 2 + j + k)); ctx.scale(g, g)
                ellipse_path(ctx, sd * 30, 0, 36, 20); ctx.set_source(lg(0, -20, 0, 20, [(0, '#76c85a', 1), (1, '#3f9a40', 1)])); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INK, 0.3)); ctx.set_line_width(3); ctx.stroke(); ctx.restore()
        f = ease(clamp(fruit * 3 - k * 0.6))
        if f > 0:
            dy = 0.0
            if k == 1 and drop > 0: dy = 360 * drop * drop; 
            raisin(ctx, ex + sw, ey + 8 + dy, 0.9 * f, a=1.0 - (0.0 if k != 1 else clamp(drop * 1.2 - 0.2)))
    ctx.restore()

def couronne(ctx, x, y, s, t, lum=0.0):
    """Couronne d'or (Pharaon, sans visage) ; (x, y) = le centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if lum > 0: ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 0, 0, 200, '#ffe39a', 0.5 * lum); ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.move_to(-120, 60); ctx.line_to(-140, -70); ctx.line_to(-62, -10); ctx.line_to(0, -100); ctx.line_to(62, -10); ctx.line_to(140, -70); ctx.line_to(120, 60); ctx.close_path()
    ctx.set_source(lg(0, -100, 0, 60, [(0, '#ffe07a', 1), (1, '#d99a1e', 1)])); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INKB, 0.7)); ctx.set_line_width(6); ctx.stroke()
    for gx_, col in ((-60, '#c0392b'), (0, '#2aa6a0'), (60, '#c0392b')): ctx.arc(gx_, 30, 13, 0, 2 * PI); ctx.set_source_rgba(*hx(col)); ctx.fill()
    ctx.restore()

def jours(ctx, x, y, t, t0, step=0.35):
    number_dots(ctx, x, y, t, t0, 3, 3, 110, 28, step=step)

def deux_officiers(ctx, t, y=930, s=0.56, emo='triste', pose='rest', xs=(260, 820), talk=(0.0, 0.0), look=(0.7, 0.0)):
    draw_officier(ctx, xs[0], y, s, t, kind='echanson', facing=1, emotion=emo, ph=0.4, pose=pose, look=look, talk=talk[0])
    draw_officier(ctx, xs[1], y + 10, s, t, kind='panetier', facing=-1, emotion=emo, ph=1.7, pose=pose, look=(-look[0], look[1]), talk=talk[1])

# P01 accroche : « Trois jours pour changer de vie ! »
def shot_P01(ctx, t, d):
    prison_bg(ctx, t)
    jours(ctx, 540, 600, t, 0.35, step=0.45)
    k = ease(clamp((t - 1.5) / 0.5))
    draw_officier(ctx, 270, 930 - 18 * bump(t, 1.7, 0.4), 0.58, t, kind='echanson', facing=1, emotion='surprise' if t < 1.6 else 'joie', ph=0.4, pose='open' if t > 1.6 else 'down', look=(0.7, -0.3))
    draw_joseph(ctx, 810, 945, 0.52, t, facing=-1, emotion='calme', look=(-0.7, -0.2), pose='down', ph=0.7, tunique=False)
    coupe(ctx, 540, 1090, 0.8 * (0.6 + 0.4 * k), t, lum=k, a=k)
    if t > 1.7: burst(ctx, 540, 960, (t - 1.7) / 0.7, 140)

# P02 deux officiers de Pharaon ont fait un songe
def shot_P02(ctx, t, d):
    prison_bg(ctx, t)
    e = AT('n02', 'P02', 0.55)
    deux_officiers(ctx, t, y=950, s=0.56, emo='triste')
    for (bx, who) in ((270, 'e'), (810, 'p')):
        if thought(ctx, bx, 560, 400, 300, (t - e) / 0.6, trail=(bx, 760)):
            ctx.arc(bx - 60, 565, 58, 0, 2 * PI); ctx.set_source_rgba(*hx('#f6c453')); ctx.fill()
            ctx.arc(bx - 28, 548, 52, 0, 2 * PI); ctx.set_source_rgba(1, 0.98, 0.92, 1); ctx.fill()
            star(ctx, bx + 70, 520, 24, t, ph=bx, col='#f6c453'); star(ctx, bx + 40, 610, 15, t, ph=bx + 1, col='#f6c453')
    draw_joseph(ctx, 540, 1000, 0.42, t, facing=1 if (t % 4) < 2 else -1, emotion='calme', look=(0.0, 0.1), pose='down', ph=0.7, tunique=False)

# P03 « N'est-ce pas à Dieu qu'appartiennent les explications ? »
def shot_P03(ctx, t, d):
    prison_bg(ctx, t)
    g = AT('n03', 'P03', 0.1); e = LE('n03', 'P03') - 0.15
    deux_officiers(ctx, t, y=950, s=0.44, emo='surprise' if t < g + 2.0 else 'calme', pose='rest', xs=(130, 950), look=(0.8, 0.0))
    draw_joseph(ctx, 540, 900, 0.72, t, facing=1, emotion='calme', look=(0.1 * math.sin(t * 1.5), -0.3), pose='open' if g < t < e else 'hand', talk=talk_at(t, g, e), ph=0.7, tunique=False)
    if t > g + 1.5:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 540, 700, 520, '#fff3c0', 0.18 * ease(clamp((t - g - 1.5) / 1.0))); ctx.set_operator(cairo.OPERATOR_OVER)
        sparkles(ctx, t, g + 1.6, n=14, seed=26, region=(240, 420, 840, 900), decay=0.4)

# P04 le songe de l'échanson : la vigne, les trois branches, la coupe de Pharaon
def shot_P04(ctx, t, d):
    prison_bg(ctx, t)
    a0 = AT('n04', 'P04', 0.05)
    deux_officiers(ctx, t, y=1000, s=0.5, emo='calme', pose='rest', xs=(250, 830), look=(0.5, -0.4))
    draw_joseph(ctx, 540, 1040, 0.4, t, facing=1, emotion='calme', look=(0.0, -0.4), pose='down', ph=0.7, tunique=False)
    u = (t - a0) / 0.6
    if thought(ctx, 540, 560, 920, 620, u, trail=(260, 830)):
        ctx.save(); thought_clip(ctx, 540, 560, 920, 620, u)
        ctx.set_source(lg(0, 250, 0, 880, [(0, '#bfe6ff', 1), (1, '#fff3d6', 1)])); ctx.paint()
        vg = AT('n04', 'P04', 0.12); vf = AT('n04', 'P04', 0.32); cp = AT('n04', 'P04', 0.56)
        dr = clamp((t - AT('n04', 'P04', 0.66)) / 0.9)
        vigne(ctx, 370, 800, 0.88, t, (t - vg) / 1.2, fruit=clamp((t - vf) / 1.0), drop=dr)
        k = back(clamp((t - cp) / 0.5))
        fill = ease(clamp((dr - 0.55) / 0.45)) if dr > 0 else 0.0
        coupe(ctx, 770, lerp(900, 790, ease(clamp((t - cp) / 0.6))), 1.05 * k, t, lum=fill, juice=fill, a=k)
        if t > AT('n04', 'P04', 0.82): 
            cr = back(clamp((t - AT('n04', 'P04', 0.82)) / 0.5)); couronne(ctx, 770, 430, 0.62 * cr, t, lum=cr)
        ctx.restore()

# P05 « Encore trois jours, et Pharaon relèvera ta tête… »
def shot_P05(ctx, t, d):
    prison_bg(ctx, t, torch=True)
    g = AT('n05', 'P05', 0.04); e = LE('n05', 'P05') - 0.15
    up = ease(clamp((t - AT('n05', 'P05', 0.5)) / 0.5))
    jours(ctx, 540, 470, t, AT('n05', 'P05', 0.1), step=0.5)
    draw_joseph(ctx, 290, 930, 0.66, t, facing=1, emotion='calme', look=(0.8, -0.1), pose='open' if g < t < e else 'down', talk=talk_at(t, g, e), ph=0.7, tunique=False)
    draw_officier(ctx, 800, 960 - 38 * up, 0.62, t, kind='echanson', facing=-1, emotion='joie' if up > 0.2 else 'surprise', ph=0.4, pose='down' if up < 0.5 else 'joy', look=(-0.7, -0.2), tilt=-0.08 * up)
    if up > 0:
        burst(ctx, 800, 820, (t - AT('n05', 'P05', 0.5)) / 0.7, 150)
        coupe(ctx, 800, 640, 0.55 * back(clamp((t - AT('n05', 'P05', 0.78)) / 0.5)), t, lum=1.0, a=clamp((t - AT('n05', 'P05', 0.78)) / 0.3))
        sparkles(ctx, t, AT('n05', 'P05', 0.78), n=16, seed=5, region=(560, 500, 1000, 900), decay=0.4)

# P06 « Mais souviens-toi de moi… »
def shot_P06(ctx, t, d):
    prison_bg(ctx, t)
    g = AT('n06', 'P06', 0.05); e = LE('n06', 'P06') - 0.1
    draw_officier(ctx, 840, 970, 0.5, t, kind='echanson', facing=-1, emotion='joie', ph=0.4, pose='down', look=(-0.7, 0.0), tilt=0.05 * math.sin(t * 2.4))
    draw_joseph(ctx, 330, 900, 0.7, t, facing=1, emotion='triste', look=(0.8, -0.1), pose='hand', talk=talk_at(t, g, e), ph=0.7, tunique=False)
    for k in range(4):
        u = (t * 0.3 + k / 4.0) % 1.0
        ctx.save(); ctx.translate(560 + 40 * math.sin(k * 2 + t), 700 - 240 * u); ctx.scale(1 - 0.3 * u, 1 - 0.3 * u)
        ctx.move_to(0, 14); ctx.curve_to(-36, -8, -22, -36, 0, -18); ctx.curve_to(22, -36, 36, -8, 0, 14); ctx.close_path()
        ctx.set_source_rgba(*hx('#8ab4ff', 0.9 * min(1.0, (1 - u) * 2) * min(1.0, u * 6))); ctx.fill(); ctx.restore()

# P07 trois jours plus tard : l'échanson retrouve sa place (la cour de Pharaon)
def shot_P07(ctx, t, d):
    palais_bg(ctx, t)
    k = AT('n07', 'P07', 0.4)
    couronne(ctx, 540, 520, 0.9, t, lum=0.7 + 0.2 * math.sin(t * 3))
    draw_officier(ctx, 540, 930 - 20 * bump(t, k, 0.4), 0.68, t, kind='echanson', facing=1, emotion='joie', ph=0.4, pose='joy' if t > k else 'down', look=(0.2 * math.sin(t * 1.4), -0.2))
    if t > k:
        coupe(ctx, 540, 640, 0.6 * back(clamp((t - k) / 0.5)), t, lum=1.0, juice=1.0, a=clamp((t - k) / 0.3))
        sparkles(ctx, t, k, n=22, seed=26, region=(160, 380, 920, 900), decay=0.3)
        burst(ctx, 540, 700, (t - k) / 0.8, 200)

# P08 il ne pensa plus à Joseph, il l'oublia : Joseph attend, seul, à la tombée de la nuit
def shot_P08(ctx, t, d):
    nt = ease(clamp(t / d))
    prison_bg(ctx, t, night=0.15 + 0.7 * nt)
    ctx.set_source_rgba(0.06, 0.05, 0.14, 0.18 + 0.3 * nt); ctx.rectangle(-20, -100, W + 40, H + 200); ctx.fill()
    g = AT('n08', 'P08', 0.5)
    look = (0.8, -0.2) if (t % 3.6) < 1.8 else (-0.2, 0.7)
    draw_joseph(ctx, 400, 930, 0.7, t, facing=1, emotion='triste', look=look if t < g + 1.0 else (0.1, 0.8), pose='rest', ph=0.7, tunique=False, tilt=0.03 * math.sin(t * 1.5))
    # la porte de la cellule, fermée (barreaux)
    ctx.set_source(lg(800, 0, 1000, 0, [(0, '#3a2e24', 1), (1, '#241a14', 1)])); rr(ctx, 790, 640, 220, 540, 20); ctx.fill_preserve(); ctx.set_source_rgba(*hx('#16100c', 0.9)); ctx.set_line_width(8); ctx.stroke()
    ctx.set_line_width(10); ctx.set_source_rgba(*hx('#16100c'))
    for k in range(5): ctx.move_to(822 + k * 40, 660); ctx.line_to(822 + k * 40, 900); ctx.stroke()
    ctx.set_line_width(6); ctx.set_source_rgba(*hx('#16100c', 0.5)); ctx.move_to(795, 900); ctx.line_to(1005, 900); ctx.stroke()
    ctx.set_source_rgba(*hx('#d9a23a', 0.9)); ctx.arc(840, 1000, 14, 0, 2 * PI); ctx.fill()

# P09 quiz gratuit
def shot_P09(ctx, t, d):
    quiz_shot(ctx, t, d, 'P09', 'n09', lambda c, tt: prison_bg(c, tt, night=0.0), ground=False,
              hero=lambda c, tt, pose: draw_joseph(c, 140, 900, 0.34, tt, facing=1, emotion='joie', pose=pose, look=(0.6, -0.1), ph=0.7, tunique=False))

# P10 abonne-toi ; et toi ?
def shot_P10(ctx, t, d):
    ans = MK('answer', 'P10')
    prison_bg(ctx, t, night=0.0)
    draw_joseph(ctx, 450, 910, 0.62, t, facing=1, emotion='joie' if t > ans else 'calme', look=(0.4, -0.3), pose='down' if t < ans else blend_pose('down', 'open', clamp((t - ans) / 0.8)), ph=0.7, tunique=False)
    if t > ans: sparkles(ctx, t, ans, n=22, seed=9, region=(180, 300, 880, 900))
    for k in range(3):
        t0 = 0.8 + 2.0 * k
        if t > t0: burst(ctx, 200 + 340 * k, 420 + 60 * (k % 2), (t - t0) / 0.8, 60)

SHOT_FN = {n: globals()['shot_' + n] for n in ['P%02d' % i for i in range(1, 11)]}
