"""Épisode 2 — Genèse 1.14-23 : plans dessinés (P01..P14).
Style « viral » : poissons, grand poisson et oiseaux de characters.py, toujours en mouvement ;
soleil, lune et étoiles sans visage ; aucun zoom (plans fixes, panoramiques, montées lentes)."""
from characters import *

def LT(i, shot): return TL.place[i] - TL.M[shot]          # début d'une réplique, en temps local du plan
def LE(i, shot): return TL.end(i) - TL.M[shot]            # fin d'une réplique, en temps local
def SP(i): return TL.SPEECH[i]

def back(u):
    """Apparition « pop » avec léger rebond (0 avant, 1 après)."""
    if u <= 0: return 0.0
    if u >= 1: return 1.0
    c1 = 1.70158; c3 = c1 + 1; v = u - 1
    return 1 + c3 * v ** 3 + c1 * v ** 2

# ---------------------------------------------------------------- astres (jamais de visage)
def sun(ctx, x, y, r, t, a=1.0):
    if a <= 0 or r <= 0: return
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, y, r * 4.2, '#ffd36b', 0.42 * a); ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * 0.12)
    for i in range(14):
        ctx.save(); ctx.rotate(i * 2 * PI / 14)
        l = r * (1.5 + 0.14 * math.sin(t * 2.4 + i * 1.7))
        ctx.move_to(r * 0.92, -r * 0.15); ctx.line_to(l, 0); ctx.line_to(r * 0.92, r * 0.15); ctx.close_path()
        ctx.set_source_rgba(*hx('#ffd66b', 0.8 * a)); ctx.fill()
        ctx.restore()
    ctx.restore()
    ctx.set_source(rg(x - r * 0.3, y - r * 0.3, r * 0.1, r * 1.05, [(0, '#fff7cf', a), (0.6, '#ffd23f', a), (1, '#f6a623', a)]))
    ctx.arc(x, y, r, 0, 2 * PI); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.35 * a); ellipse_path(ctx, x - r * 0.35, y - r * 0.42, r * 0.34, r * 0.16, -0.5); ctx.fill()

def moon(ctx, x, y, r, t, phase=1.0, a=1.0, wane=False):
    """phase 1 = pleine lune, ~0.1 = fin croissant. wane=True : croissant éclairé à gauche."""
    if a <= 0 or r <= 0: return
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, y, r * 3.2, '#cfe0ff', 0.30 * a * max(phase, 0.35)); ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.push_group()
    ctx.set_source(rg(x - r * 0.3, y - r * 0.3, r * 0.1, r * 1.05, [(0, '#fffbe8', 1), (1, '#e3dcbc', 1)])); ctx.arc(x, y, r, 0, 2 * PI); ctx.fill()
    for (ox, oy, q) in [(-0.3, -0.2, 0.18), (0.25, 0.3, 0.14), (0.35, -0.35, 0.1), (-0.12, 0.45, 0.09)]:
        ctx.set_source_rgba(*hx('#cdc4a0', 0.75)); ctx.arc(x + ox * r, y + oy * r, q * r, 0, 2 * PI); ctx.fill()
    if phase < 0.999:
        ctx.set_operator(cairo.OPERATOR_DEST_OUT)
        off = phase * 2.0 * r * (1 if wane else -1)
        ctx.set_source_rgba(0, 0, 0, 1); ctx.arc(x + off, y, r * 1.03, 0, 2 * PI); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)

def star(ctx, x, y, r, t, ph=0.0, a=1.0, col='#fff6d0'):
    if a <= 0 or r <= 0.3: return
    tw = 0.78 + 0.22 * math.sin(t * 3.1 + ph * 9)
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, y, r * 3.4, '#ffeaa8', 0.30 * a * tw); ctx.set_operator(cairo.OPERATOR_OVER)
    R = r * tw; k = 0.22
    ctx.move_to(x, y - R * 1.7)
    ctx.curve_to(x + R * k, y - R * k, x + R * k, y - R * k, x + R * 1.7, y)
    ctx.curve_to(x + R * k, y + R * k, x + R * k, y + R * k, x, y + R * 1.7)
    ctx.curve_to(x - R * k, y + R * k, x - R * k, y + R * k, x - R * 1.7, y)
    ctx.curve_to(x - R * k, y - R * k, x - R * k, y - R * k, x, y - R * 1.7)
    ctx.close_path(); ctx.set_source_rgba(*hx(col, a)); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, a); ctx.arc(x, y, R * 0.3, 0, 2 * PI); ctx.fill()

def burst(ctx, x, y, u, r=60, col='#fff1b8', n=8):
    if not (0 < u < 1): return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        ang = i * 2 * PI / n + 0.3
        r0 = r * (0.35 + 0.9 * u); r1 = r * (0.6 + 1.3 * u)
        ctx.set_line_width(6 * (1 - u) + 1); ctx.set_source_rgba(*hx(col, 0.9 * (1 - u)))
        ctx.move_to(x + math.cos(ang) * r0, y + math.sin(ang) * r0); ctx.line_to(x + math.cos(ang) * r1, y + math.sin(ang) * r1); ctx.stroke()

def stars_field(ctx, t, n, seed, region, t0=None, dt=0.06, a=1.0, rmin=3.5, rmax=11):
    x0, y0, x1, y1 = region
    v = seeded(n * 4, seed)
    for i in range(n):
        p, q, c, e = v[i * 4:i * 4 + 4]
        x = x0 + p * (x1 - x0); y = y0 + q * (y1 - y0); r = rmin + (rmax - rmin) * c * c
        s = 1.0
        if t0 is not None:
            ta = t0 + i * dt; s = back((t - ta) / 0.35)
            if c > 0.55: burst(ctx, x, y, (t - ta) / 0.5, r * 4.5, n=6)
        star(ctx, x, y, r * s, t, ph=e, a=a)

def glitter(ctx, x, y0, y1, t, a, w=120, seed=3):
    """Reflet scintillant d'un astre sur l'eau."""
    if a <= 0: return
    v = seeded(120, seed)
    for i in range(26):
        p, q, c = v[i * 3:i * 3 + 3]
        yy = y0 + (y1 - y0) * q ** 1.3; ww = (0.3 + q) * w
        xx = x + (p - 0.5) * ww * 1.4
        tw = 0.5 + 0.5 * math.sin(t * 3 + i * 1.9)
        ctx.set_line_width(3 + 4 * q); ctx.set_source_rgba(1, 0.95, 0.8, a * tw * 0.8)
        ctx.move_to(xx - 18 - 30 * c, yy); ctx.line_to(xx + 18 + 30 * c, yy); ctx.stroke()

# ---------------------------------------------------------------- décors
TREES = [(130, 960, 0.8), (420, 900, 0.75), (720, 940, 0.85), (1000, 930, 0.7), (1260, 960, 0.8), (300, 1100, 1.0), (880, 1090, 0.95), (1480, 1100, 0.9)]
FLOWERS = [(90, 1150, '#ff8fab'), (250, 1125, '#ffd23f'), (470, 1160, '#ffffff'), (610, 1120, '#ff8fab'), (790, 1150, '#ffd23f'),
           (1010, 1175, '#ffffff'), (1160, 1140, '#ff8fab'), (560, 1040, '#ffd23f'), (200, 1035, '#ffffff'), (1330, 1160, '#ffd23f')]

def flower(ctx, x, y, s, u, col, t, ph=0.0):
    if u <= 0: return
    sw = math.sin(t * 1.8 + ph) * 3
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(5 * s); ctx.set_source_rgba(*hx('#2f8a3e'))
    ctx.move_to(x, y); ctx.curve_to(x, y - 20 * s, x + sw, y - 34 * s, x + sw, y - 44 * s); ctx.stroke()
    o = back(u)
    cx, cy = x + sw, y - 46 * s
    for k in range(5):
        ang = k * 2 * PI / 5 + t * 0.2
        ctx.set_source_rgba(*hx(col)); ellipse_path(ctx, cx + math.cos(ang) * 11 * s * o, cy + math.sin(ang) * 11 * s * o, 10 * s * o, 7 * s * o, ang); ctx.fill()
    ctx.set_source_rgba(*hx('#f6a623')); ctx.arc(cx, cy, 6 * s * o, 0, 2 * PI); ctx.fill()

def land_scene(ctx, t, cam, sky_fn=None, flowers_t0=None, flowers_dt=0.35, trees=TREES, flower_u=None):
    """Paysage du 3e jour (terre verte, arbres, mer). sky_fn(ctx) dessine le ciel (coordonnées monde)."""
    ctx.save(); ctx.translate(-cam, 0)
    if sky_fn: sky_fn(ctx)
    else: day_sky(ctx, 0, 900)
    rect(ctx, -300, 860, 2400, 200, lg(0, 860, 0, 1000, [(0, '#2bb3b8', 1), (1, '#1fa2a8', 1)]))
    far_hills(ctx, col='#9fb09a')
    draw_land(ctx, 0, green=2200, t=t)
    for i, (x, y, s) in enumerate(trees): fruit_tree(ctx, x, y, s, t, kind='round' if i % 2 == 0 else 'olive', ph=i)
    grass_tufts(ctx, [60 + i * 120 for i in range(14)], [1170 + 20 * math.sin(i) for i in range(14)], t)
    for k, (x, y, c) in enumerate(FLOWERS):
        if flower_u is not None: u = flower_u
        elif flowers_t0 is None: u = 1.0
        else: u = (t - flowers_t0 - k * flowers_dt) / 0.4
        flower(ctx, x, y, 1.2, u, c, t, ph=k)
    draw_shore_sea(ctx, 0, t)
    ctx.restore()

def surf_y(x, sy, t, amp=9):
    return sy + amp * math.sin(x / 260 * 2 * PI + t * 1.3) + amp * 0.4 * math.sin(x / (260 * 0.53) * 2 * PI - t * 1.69)

def cross_section(ctx, t, sy, sky=('#4fa6df', '#dff3fb'), water=('#40c4ca', '#1f9bb0', '#0d4a66')):
    """Coupe ciel / mer : surface en y = sy."""
    rect(ctx, 0, 0, W, sy + 40, lg(0, 0, 0, sy, [(0, sky[0], 1), (1, sky[1], 1)]))
    ctx.set_source(lg(0, sy, 0, H, [(0, water[0], 1), (0.35, water[1], 1), (1, water[2], 1)]))
    wave_poly(ctx, -50, W + 50, sy, 9, 260, t * 1.3, H + 50); ctx.fill()

def surface_line(ctx, sy, t, a=0.9):
    ctx.set_line_width(6); ctx.set_source_rgba(*hx('#d2fbfb', a))
    x = -50; ctx.move_to(x, surf_y(x, sy, t))
    while x < W + 50: x += 12; ctx.line_to(x, surf_y(x, sy, t))
    ctx.stroke()

def under_details(ctx, t, sy, seed=5, rays=0.16):
    ctx.save(); ctx.rectangle(0, sy + 8, W, H); ctx.clip()
    ctx.set_operator(cairo.OPERATOR_ADD)
    for i in range(7):
        x = 60 + i * 170 + 40 * math.sin(t * 0.35 + i * 1.3)
        ctx.set_source(lg(0, sy, 0, sy + 950, [(0, '#e8ffff', rays), (1, '#e8ffff', 0)]))
        ctx.move_to(x - 26, sy); ctx.line_to(x + 26, sy); ctx.line_to(x + 160, sy + 950); ctx.line_to(x + 30, sy + 950); ctx.close_path(); ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER)
    v = seeded(240, seed); hh = H - sy - 30
    for i in range(55):
        a, b, c, e = v[i * 4:i * 4 + 4]
        x = (a * W + t * (6 + 10 * c)) % W; y = sy + 30 + ((b * hh) - t * (5 + 8 * e)) % hh
        ctx.set_source_rgba(0.85, 1, 1, 0.22 + 0.25 * c); ctx.arc(x, y, 1.5 + 2 * c, 0, 2 * PI); ctx.fill()
    ctx.restore()

def seaweed(ctx, x, yb, h, t, ph=0.0, col='#3f9a4b'):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for k, (dx, hh, w) in enumerate([(0, 1.0, 16), (18, 0.75, 12), (-16, 0.6, 11)]):
        ctx.set_line_width(w); ctx.set_source_rgba(*hx(shade(col, k * 0.12)))
        ctx.move_to(x + dx, yb)
        for j in range(1, 10):
            u = j / 9; ctx.line_to(x + dx + math.sin(t * 1.3 + ph + u * 3 + k) * 24 * u, yb - h * hh * u)
        ctx.stroke()

def seabed(ctx, t, y=1185, weeds=((60, 260, '#3f9a4b'), (150, 190, '#5dbb63'), (900, 230, '#3f9a4b'), (1000, 300, '#5dbb63'))):
    for i, (x, h, c) in enumerate(weeds): seaweed(ctx, x, y + 30, h, t, ph=i * 1.7, col=c)
    ctx.set_source(lg(0, y - 30, 0, H, [(0, '#dcb874', 1), (1, '#8c6b3a', 1)]))
    ctx.move_to(-50, H + 50); ctx.line_to(-50, y)
    x = -50
    while x <= W + 50: ctx.line_to(x, y + 14 * math.sin(x / 210) + 8 * math.sin(x / 77)); x += 20
    ctx.line_to(W + 50, H + 50); ctx.close_path(); ctx.fill()
    v = seeded(90, 17)
    for i in range(30):
        a, b, c = v[i * 3:i * 3 + 3]
        ctx.set_source_rgba(1, 0.95, 0.8, 0.25); ctx.arc(a * W, y + 40 + b * 300, 2 + 3 * c, 0, 2 * PI); ctx.fill()

def splash(ctx, x, sy, u, s=1.0):
    if not (0 <= u <= 1): return
    for i in range(10):
        ang = -PI / 2 + (i - 4.5) * 0.22
        px = x + math.cos(ang) * 120 * u * s; py = sy + math.sin(ang) * 150 * u * s + 280 * u * u * s
        ctx.set_source_rgba(0.93, 0.99, 1, 0.9 * (1 - u)); ctx.arc(px, py, (10 - 5 * u) * s, 0, 2 * PI); ctx.fill()
    ctx.set_line_width(4); ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - u)); ellipse_path(ctx, x, sy, (30 + 150 * u) * s, (8 + 26 * u) * s); ctx.stroke()

def ring(ctx, x, y, u, s=1.0):
    if not (0 <= u <= 1): return
    for k in range(2):
        uu = u - k * 0.25
        if 0 <= uu <= 1:
            ctx.set_line_width(4); ctx.set_source_rgba(1, 1, 1, 0.6 * (1 - uu)); ellipse_path(ctx, x, y, (20 + 160 * uu) * s, (5 + 30 * uu) * s); ctx.stroke()

def fish_at(ctx, x, y, ang, s, t, col, facing=1, emotion='joie', ph=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    draw_poisson(ctx, 0, 0, s, t, col=col, facing=facing, emotion=emotion, ph=ph)
    ctx.restore()

def fish_jump(ctx, t, t0, x0, x1, sy, h, col, s, dur=1.3, ph=0.0):
    """Poisson qui saute hors de l'eau (arc), avec éclaboussures à la sortie et à l'entrée."""
    u = (t - t0) / dur
    splash(ctx, lerp(x0, x1, 0.12), sy, (t - t0 - 0.12 * dur) / 0.9, 0.7)
    splash(ctx, lerp(x0, x1, 0.88), sy, (t - t0 - 0.88 * dur) / 0.9, 0.7)
    if 0 <= u <= 1:
        x = lerp(x0, x1, u); y = sy + 60 - (h + 60) * 4 * u * (1 - u)
        vx = x1 - x0; vy = -(h + 60) * 4 * (1 - 2 * u)
        a = math.atan2(vy, vx)
        if vx >= 0: fish_at(ctx, x, y, a, s, t, col, 1, 'joie', ph)
        else: fish_at(ctx, x, y, a - PI, s, t, col, -1, 'joie', ph)

def school(ctx, t, t0, n, col, x_from, x_to, y, s, dur=2.2, spacing=95, ph=0.0, drift=40, emotion='joie'):
    """Banc de n poissons de la même espèce qui entre dans le cadre puis continue de nager doucement."""
    facing = 1 if x_to > x_from else -1
    for i in range(n):
        u = ease((t - t0 - i * 0.18) / dur)
        if t - t0 - i * 0.18 < 0: continue
        x = lerp(x_from, x_to, u) - facing * i * spacing + facing * math.sin(t * 0.6 + ph + i) * drift * u
        yy = y + (i % 2) * 54 - (i % 3) * 20 + math.sin(t * 1.4 + i * 1.3 + ph) * 14
        draw_poisson(ctx, x, yy, s * (1 - 0.06 * (i % 2)), t, col=col, facing=facing, emotion=emotion, ph=ph + i * 0.37)

def branch(ctx, x0, y0, x1, y1, t, leaves=True):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source(lg(x0, y0, x1, y1, [(0, '#5e3c22', 1), (1, '#8a5a34', 1)])); ctx.set_line_width(34)
    ctx.move_to(x0, y0); ctx.curve_to(x0 + (x1 - x0) * 0.4, y0 - 30, x0 + (x1 - x0) * 0.7, y1 + 20, x1, y1); ctx.stroke()
    ctx.set_line_width(16); ctx.move_to(x0 + (x1 - x0) * 0.55, y0 - 6); ctx.curve_to(x0 + (x1 - x0) * 0.6, y0 - 70, x0 + (x1 - x0) * 0.72, y0 - 110, x0 + (x1 - x0) * 0.8, y0 - 140); ctx.stroke()
    if leaves:
        v = seeded(80, 33)
        for i in range(16):
            a, b, c, e = v[i * 4:i * 4 + 4]
            px = lerp(x0, x1, a); py = lerp(y0, y1, a) - 20 - 120 * b + math.sin(t * 1.2 + i) * 3
            fig_leaf(ctx, px, py, 0.9 + 0.5 * c, e * 6.28 + math.sin(t + i) * 0.08, '#3e9a4e' if i % 3 else '#4fae5a')

def nest_back(ctx, x, y, s):
    ctx.set_source_rgba(*hx('#4a2f1a')); ellipse_path(ctx, x, y, 110 * s, 34 * s); ctx.fill()

def nest_front(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(-118 * s, -4 * s); ctx.curve_to(-110 * s, 70 * s, 110 * s, 70 * s, 118 * s, -4 * s); ctx.curve_to(60 * s, 22 * s, -60 * s, 22 * s, -118 * s, -4 * s)
    ctx.set_source(lg(0, -10 * s, 0, 60 * s, [(0, '#a8763f', 1), (1, '#6b4526', 1)])); ctx.fill()
    ctx.set_line_width(3 * s); ctx.set_source_rgba(*hx('#d9a35b', 0.7))
    for k in range(9):
        ctx.move_to(-100 * s + k * 24 * s, 4 * s); ctx.curve_to(-80 * s + k * 24 * s, 30 * s, -60 * s + k * 20 * s, 40 * s, -40 * s + k * 18 * s, 44 * s); ctx.stroke()
    ctx.restore()

def gold_light(ctx, a, cx=540, cy=-300, rays=True, t=0):
    """Parole de Dieu : lumière dorée sans source visible."""
    if a <= 0: return
    ctx.set_operator(cairo.OPERATOR_ADD)
    ctx.set_source(rg(cx, cy, 0, 2000, [(0, '#fff3c0', 0.7 * a), (0.4, '#ffd877', 0.32 * a), (1, '#f6c453', 0)])); ctx.paint()
    if rays:
        for i in range(14):
            ang = PI / 2 + (i - 6.5) * 0.12 + math.sin(t * 0.2 + i) * 0.02
            ctx.set_source(lg(cx, cy, cx + math.cos(ang) * 2200, cy + math.sin(ang) * 2200, [(0, '#fff3c4', 0.16 * a), (1, '#fff3c4', 0)]))
            ctx.move_to(cx, cy)
            ctx.line_to(cx + math.cos(ang - 0.025) * 2400, cy + math.sin(ang - 0.025) * 2400)
            ctx.line_to(cx + math.cos(ang + 0.025) * 2400, cy + math.sin(ang + 0.025) * 2400); ctx.close_path(); ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER)

def gold_motes(ctx, t, a, n=50, seed=8, region=(0, 380, W, 1180), up=True):
    if a <= 0: return
    x0, y0, x1, y1 = region; v = seeded(n * 4, seed)
    for i in range(n):
        p, q, c, e = v[i * 4:i * 4 + 4]
        per = 4 + 3 * c; ph = (t / per + q) % 1.0
        y = (y1 - ph * (y1 - y0)) if up else (y0 + ph * (y1 - y0))
        x = x0 + p * (x1 - x0) + math.sin(t * 1.1 + i) * 18
        al = math.sin(ph * PI) * a
        glow(ctx, x, y, 12 + 8 * e, '#ffe39a', al * 0.55)
        ctx.set_source_rgba(1, 0.95, 0.75, al); ctx.arc(x, y, 2.5 + 2 * e, 0, 2 * PI); ctx.fill()

def dashed_ring(ctx, x, y, r, a, wob):
    if a <= 0: return
    ctx.set_line_width(5); ctx.set_dash([14, 12], wob * 30); ctx.set_source_rgba(1, 1, 1, 0.75 * a)
    ctx.arc(x, y, r * (1 + 0.04 * math.sin(wob * 4)), 0, 2 * PI); ctx.stroke(); ctx.set_dash([])

def dashed_star(ctx, x, y, r, a, wob):
    if a <= 0: return
    ctx.set_line_width(4); ctx.set_dash([10, 9], wob * 20); ctx.set_source_rgba(1, 1, 1, 0.7 * a)
    R = r; k = 0.22
    ctx.move_to(x, y - R * 1.7)
    ctx.curve_to(x + R * k, y - R * k, x + R * k, y - R * k, x + R * 1.7, y)
    ctx.curve_to(x + R * k, y + R * k, x + R * k, y + R * k, x, y + R * 1.7)
    ctx.curve_to(x - R * k, y + R * k, x - R * k, y + R * k, x - R * 1.7, y)
    ctx.curve_to(x - R * k, y - R * k, x - R * k, y - R * k, x, y - R * 1.7)
    ctx.close_path(); ctx.stroke(); ctx.set_dash([])

# ================================================================ plans
def shot_P01(ctx, t, d):
    """Accroche : le soleil, la lune, des milliers d'étoiles… qui les a placés là ?"""
    hz = 1030
    rect(ctx, 0, 0, W, hz + 20, lg(0, 0, 0, hz, [(0, '#0a1236', 1), (0.45, '#2b2f78', 1), (0.8, '#c4607a', 1), (1, '#ffb36b', 1)]))
    n1 = LT('n01', 'P01'); D1 = SP('n01')
    ts, tm, tst = n1 + 0.30 * D1, n1 + 0.50 * D1, n1 + 0.66 * D1
    stars_field(ctx, t, 44, 202, (40, 390, 1000, 860), t0=tst, dt=0.05)
    mu = back((t - tm) / 0.6)
    moon(ctx, 770, 560, 68 * mu, t, phase=1.0, a=clamp((t - tm) / 0.3))
    burst(ctx, 770, 560, (t - tm) / 0.7, 150)
    su = ease((t - ts) / 1.4)
    sun(ctx, 270, lerp(1140, 905, su), 92, t, a=clamp((t - ts) / 0.3))
    sea(ctx, hz, -50, W + 50, t, deep='#0a1430', top='#3b4a8a', crest='#ffc58a', amp=6)
    glitter(ctx, 270, hz + 14, hz + 170, t, 0.9 * su, w=160)
    glitter(ctx, 770, hz + 14, hz + 120, t, 0.45 * clamp((t - tm) / 0.6), w=90, seed=5)
    # colline sombre à gauche
    ctx.set_source_rgba(*hx('#141a3d')); ctx.move_to(-50, hz + 40); ctx.curve_to(80, hz - 70, 200, hz - 60, 330, hz + 40); ctx.close_path(); ctx.fill()
    # « qui les a placés là ? » : une vague de lumière parcourt le ciel
    q = t - LT('n02', 'P01')
    if q > 0:
        y = lerp(1000, 300, ease(q / 1.4)); a = 0.35 * math.sin(clamp(q / 1.4) * PI)
        ctx.set_operator(cairo.OPERATOR_ADD)
        ctx.set_source(lg(0, y - 120, 0, y + 120, [(0, '#ffe7a8', 0), (0.5, '#ffe7a8', a), (1, '#ffe7a8', 0)])); ctx.rectangle(0, y - 120, W, 240); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_OVER)

def shot_P03(ctx, t, d):
    """Le monde du 3e jour… mais le ciel est vide (montée lente vers le ciel)."""
    up = lerp(0, 430, ease(t / d))
    ctx.save(); ctx.translate(0, up)
    def sky(ctx):
        rect(ctx, -400, -800, 2600, 1700, lg(0, -800, 0, 900, [(0, '#3f8fd0', 1), (0.6, '#7fc3ea', 1), (1, '#e2f5fb', 1)]))
        clouds(ctx, [(150, 260, 0.9, 10), (820, 60, 0.7, 7), (520, -300, 0.8, 9), (960, 600, 0.6, 6)], t)
    land_scene(ctx, t, 0, sky_fn=sky, flowers_t0=LT('n03', 'P03') + 0.55 * SP('n03'), flowers_dt=0.22)
    ctx.restore()
    # lumière diffuse, sans source
    ctx.set_operator(cairo.OPERATOR_ADD); ctx.set_source(rg(540, 700, 0, 1100, [(0, '#ffffff', 0.12), (1, '#ffffff', 0)])); ctx.paint(); ctx.set_operator(cairo.OPERATOR_OVER)
    # « ni soleil, ni lune, ni étoiles » : des places vides dans le ciel
    n4 = LT('n04', 'P03'); D4 = SP('n04')
    for k, (fr, kind, x, y, r) in enumerate([(0.52, 'ring', 280, 560, 85), (0.70, 'ring', 790, 470, 58), (0.86, 'star', 560, 760, 26)]):
        ta = n4 + fr * D4; u = back((t - ta) / 0.45)
        a = clamp((t - ta) / 0.3) * (1 - ease((t - (d - 0.5)) / 0.5))
        if kind == 'ring': dashed_ring(ctx, x, y, r * u, a, t)
        else:
            for (dx, dy, s) in [(0, 0, 1.0), (-90, 50, 0.6), (80, 70, 0.7)]:
                dashed_star(ctx, x + dx, y + dy, r * s * u, a, t)

def shot_P04(ctx, t, d):
    """« Qu'il y ait des luminaires… » : lumière dorée sans source, puis séparation jour / nuit et étincelles."""
    hz = 1080
    rect(ctx, 0, 0, W, hz + 20, lg(0, 0, 0, hz, [(0, '#4f9fdc', 1), (1, '#c4e8f7', 1)]))
    clouds(ctx, [(160, 470, 0.8, 8), (760, 640, 0.6, 6)], t, a=0.9)
    sea(ctx, hz, -50, W + 50, t)
    g1 = LT('g01', 'P04'); Dg = SP('g01')
    # moitié droite qui devient nuit (« séparer le jour d'avec la nuit »)
    nu = ease((t - (g1 + 0.6 * Dg)) / 1.6)
    if nu > 0:
        ctx.push_group()
        rect(ctx, 0, 0, W, hz + 20, lg(0, 0, 0, hz, [(0, '#080d24', 1), (1, '#1c2858', 1)]))
        sea(ctx, hz, -50, W + 50, t, deep='#050a1c', top='#1c2858', crest='#9fb4ff')
        ctx.pop_group_to_source()
        m = cairo.LinearGradient(520, 0, 760, 0); m.add_color_stop_rgba(0, 0, 0, 0, 0); m.add_color_stop_rgba(1, 0, 0, 0, nu)
        ctx.mask(m)
    G = ease((t - LT('n05', 'P04')) / 2.0) * (1 - 0.4 * ease((t - (d - 1.0)) / 1.0))
    gold_light(ctx, G, t=t)
    gold_motes(ctx, t, G, n=46, seed=12)
    lt = TL.M['lights'] - TL.M['P04']
    for k, (x, y, r) in enumerate([(300, 600, 34), (800, 540, 24), (650, 420, 12), (900, 700, 10), (720, 760, 9)]):
        ta = lt + k * 0.22; u = back((t - ta) / 0.4)
        burst(ctx, x, y, (t - ta) / 0.6, r * 4)
        star(ctx, x, y, r * u, t, ph=k)

def shot_P05(ctx, t, d):
    """Un luminaire = une grande lampe : le soleil s'allume et éclaire la terre ; puis le calendrier des lunes."""
    a0 = LT('n06', 'P05'); D6 = SP('n06'); b0 = LT('n07', 'P05'); D7 = SP('n07')
    on = ease((t - (a0 + 0.30 * D6)) / 0.7)
    dusk = ease((t - (b0 - 0.3)) / 2.2)
    def sky(ctx):
        rect(ctx, -400, -100, 2600, 1000, lg(0, 0, 0, 900, [(0, '#4fa6df', 1), (0.6, '#8fcdef', 1), (1, '#dff3fb', 1)]))
        if dusk > 0: rect(ctx, -400, -100, 2600, 1000, lg(0, 0, 0, 900, [(0, '#0b1230', dusk * 0.92), (0.7, '#2b2f78', dusk * 0.85), (1, '#f08a5d', dusk * 0.6)]))
        clouds(ctx, [(140, 700, 0.6, 6), (900, 760, 0.5, 5)], t, a=0.8 * (1 - 0.7 * dusk))
        sun(ctx, lerp(540, 170, dusk), lerp(560, 930, dusk), 92 * (0.55 + 0.45 * back(on)), t, a=0.35 + 0.65 * on)   # se couche derrière les collines
    land_scene(ctx, t, 0, sky_fn=sky)
    # avant l'allumage : tout est terne
    dim = (1 - on) * 0.55 + dusk * 0.35
    if dim > 0: ctx.set_source_rgba(*hx('#14204a', dim)); ctx.paint()
    if on < 1: sun(ctx, 540, 560, 92 * (0.55 + 0.45 * back(on)), t, a=(0.35 + 0.65 * on) * (1 - on))   # le disque reste visible pendant l'allumage
    if on > 0:
        burst(ctx, 540, 560, (t - (a0 + 0.30 * D6)) / 0.8, 230, n=12)
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 540, 900, 900, '#ffe9a8', 0.18 * on * (1 - dusk)); ctx.set_operator(cairo.OPERATOR_OVER)
    # calendrier : les phases de la lune apparaissent une à une
    PH = [(0.18, False), (0.4, False), (0.65, False), (0.85, False), (1.0, False), (0.85, True), (0.6, True), (0.38, True)]
    tt0 = b0 + 0.22 * D7
    stars_field(ctx, t, 26, 55, (40, 390, 1000, 820), a=dusk * 0.9, rmin=2.5, rmax=7)
    pts = []
    for k, (ph, wn) in enumerate(PH):
        x = 160 + k * 108; y = 470 + 0.00055 * (x - 540) ** 2 * 1.0
        pts.append((x, y))
        u = back((t - tt0 - k * 0.42) / 0.4)
        moon(ctx, x, y, 34 * u, t, phase=ph, a=clamp((t - tt0 - k * 0.42) / 0.2), wane=wn)
        burst(ctx, x, y, (t - tt0 - k * 0.42) / 0.5, 70, n=6)
    # « les années » : un fil doré relie les lunes
    ly = ease((t - (b0 + 0.62 * D7)) / 1.2)
    if ly > 0:
        ctx.set_line_width(4); ctx.set_dash([6, 10], -t * 20); ctx.set_source_rgba(1, 0.85, 0.45, 0.8 * ly)
        n = 1 + int(ly * (len(pts) - 1))
        ctx.move_to(*pts[0])
        for p in pts[1:n + 1]: ctx.line_to(*p)
        ctx.stroke(); ctx.set_dash([])

def shot_P06(ctx, t, d):
    """Les deux grands luminaires : le plus grand pour le jour (gauche), le plus petit pour la nuit (droite)."""
    cam = lerp(0, 110, ease(t / d)); hz = 1010
    n8 = LT('n08', 'P06'); D8 = SP('n08')
    tsun = n8 + 0.36 * D8; tmoon = n8 + 0.70 * D8
    ctx.save(); ctx.translate(-cam, 0)
    rect(ctx, -100, 0, 1400, hz + 20, lg(0, 0, 0, hz, [(0, '#5fb3e6', 1), (0.7, '#a8dcf2', 1), (1, '#fff1c8', 1)]))
    clouds(ctx, [(120, 520, 0.7, 6), (420, 760, 0.5, 5)], t, a=0.9)
    su = ease((t - tsun) / 1.8)
    sun(ctx, 300, lerp(1150, 640, su), 105, t, a=clamp((t - tsun) / 0.3))
    sea(ctx, hz, -150, 1400, t)
    glitter(ctx, 300, hz + 14, hz + 180, t, 0.9 * su, w=170)
    ctx.push_group()
    rect(ctx, -100, 0, 1400, hz + 20, lg(0, 0, 0, hz, [(0, '#060b20', 1), (1, '#1c2858', 1)]))
    mu = ease((t - tmoon) / 1.8)
    stars_field(ctx, t, 22, 66, (620, 390, 1220, 900), t0=tmoon + 0.9, dt=0.09, rmin=3, rmax=9)
    moon(ctx, 860, lerp(1120, 600, mu), 62, t, a=clamp((t - tmoon) / 0.3))
    sea(ctx, hz, -150, 1400, t, deep='#050a1c', top='#1c2858', crest='#9fb4ff')
    glitter(ctx, 860, hz + 14, hz + 150, t, 0.55 * mu, w=110, seed=9)
    ctx.pop_group_to_source()
    m = cairo.LinearGradient(560, 0, 740, 0); m.add_color_stop_rgba(0, 0, 0, 0, 0); m.add_color_stop_rgba(1, 0, 0, 0, 1)
    ctx.mask(m)
    ctx.set_operator(cairo.OPERATOR_ADD)
    ctx.set_source(lg(560, 0, 740, 0, [(0, '#fff3c4', 0), (0.5, '#fff3c4', 0.22), (1, '#fff3c4', 0)])); ctx.rectangle(560, 0, 180, H); ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.restore()

def shot_P07(ctx, t, d):
    """Le soleil se couche, la lune se lève… et Dieu fit aussi les étoiles !"""
    hz = 1060
    n9 = LT('n09', 'P07'); D9 = SP('n09'); n10 = LT('n10', 'P07')
    N = ease((t - (n9 + 0.55 * D9)) / 1.6)
    rect(ctx, 0, 0, W, hz + 20, lg(0, 0, 0, hz, [(0, '#4f9fdc', 1), (1, '#ffe0a0', 1)]))
    rect(ctx, 0, 0, W, hz + 20, lg(0, 0, 0, hz, [(0, '#060b20', N), (0.75, '#1c2858', N), (1, '#4a3f7a', N)]))
    stars_field(ctx, t, 70, 77, (30, 380, 1050, 980), t0=n10 + 0.1, dt=0.025, rmin=3, rmax=12)
    su = ease((t - (n9 + 0.42 * D9)) / 2.0)
    sun(ctx, lerp(260, 150, su), lerp(560, 1160, su), 88, t)
    mu = ease((t - (n9 + 0.62 * D9)) / 1.8)
    moon(ctx, 790, lerp(1180, 560, mu), 60, t, a=clamp((t - (n9 + 0.62 * D9)) / 0.3))
    sea(ctx, hz, -50, W + 50, t)
    ctx.set_source_rgba(*hx('#060b20', 0.75 * N)); ctx.rectangle(0, hz - 20, W, H); ctx.fill()
    glitter(ctx, 790, hz + 14, hz + 150, t, 0.6 * mu, w=110, seed=4)
    # collines et arbres en silhouette
    ctx.set_source(lg(0, 960, 0, 1200, [(0, '#2f6e3a', 1), (1, '#1c4a28', 1)]))
    ctx.move_to(-60, 1250); ctx.curve_to(60, 1000, 240, 990, 420, 1100); ctx.curve_to(520, 1160, 600, 1220, 640, 1260); ctx.close_path(); ctx.fill()
    fruit_tree(ctx, 160, 1040, 0.9, t, kind='olive', ph=1)
    if N > 0: ctx.set_source_rgba(*hx('#060b20', 0.55 * N)); ctx.move_to(-60, 1250); ctx.curve_to(60, 1000, 240, 990, 420, 1100); ctx.curve_to(520, 1160, 600, 1220, 640, 1260); ctx.close_path(); ctx.fill()

def shot_P08(ctx, t, d):
    """« Pour éclairer la terre » : rayons sur la terre, fleurs qui s'ouvrent ; refrain : coucher, lune, aube."""
    cam = lerp(0, 260, ease(t / d))
    rs = TL.place['n13'] - TL.M['P08']; rd = SP('n13'); u = (t - rs) / rd
    def sunpos():
        if u < 0: return 430
        if u < 0.32: return lerp(430, 1020, ease(u / 0.32))
        if u < 0.6: return 1100
        return lerp(1020, 520, ease((u - 0.6) / 0.35))
    night = ease((u - 0.18) / 0.18) * (1 - ease((u - 0.55) / 0.15))
    mu = ease((u - 0.3) / 0.16) * (1 - ease((u - 0.56) / 0.12))
    def sky(ctx):
        day_sky(ctx, 0, 900)
        if night > 0: rect(ctx, -400, -100, 2600, 1000, lg(0, 0, 0, 900, [(0, '#060b20', night), (1, '#1c2858', night)]))
        clouds(ctx, [(c[0] + 200, c[1] - 80, c[2], c[3]) for c in CLOUDS[:3]], t, a=0.9 * (1 - night))
        stars_field(ctx, t, 30, 88, (cam + 40, 390, cam + 1040, 840), a=night, rmin=3, rmax=9)
        sun(ctx, cam + 420, sunpos(), 84, t)
        moon(ctx, cam + 790, lerp(1050, 520, mu), 56, t, a=mu)
    fl0 = LT('n11', 'P08') + 0.45 * SP('n11')
    land_scene(ctx, t, cam, sky_fn=sky, flowers_t0=fl0, flowers_dt=0.18)
    # rayons qui balaient la terre (« pour éclairer la terre »)
    sw = (t - LT('n11', 'P08')) / 3.0
    if 0 < sw < 1:
        x = lerp(-300, 1300, ease(sw))
        ctx.set_operator(cairo.OPERATOR_ADD)
        ctx.set_source(lg(x - 220, 0, x + 220, 0, [(0, '#fff3c4', 0), (0.5, '#fff3c4', 0.28 * math.sin(sw * PI)), (1, '#fff3c4', 0)]))
        ctx.move_to(x - 120, 380); ctx.line_to(x + 120, 380); ctx.line_to(x + 320, 1250); ctx.line_to(x - 320, 1250); ctx.close_path(); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_OVER)
    # « Dieu vit que cela était bon » : étincelles sur la terre
    gb = t - LT('n12', 'P08')
    if gb > 0:
        v = seeded(90, 102)
        ctx.set_operator(cairo.OPERATOR_ADD)
        for i in range(18):
            a, b, c = v[i * 3:i * 3 + 3]
            al = math.exp(-gb * 0.5) * (0.5 + 0.5 * math.sin(t * 4 + i * 2))
            glow(ctx, a * W, 1000 + b * 180, 16, '#ffffff', 0.45 * al)
        ctx.set_operator(cairo.OPERATOR_OVER)

def shot_P09(ctx, t, d):
    """« Que les eaux produisent… » : la mer encore vide frémit sous la lumière dorée."""
    sy = 640
    cross_section(ctx, t, sy)
    sun(ctx, 210, 430, 64, t)
    clouds(ctx, [(620, 470, 0.6, 7)], t, a=0.9)
    under_details(ctx, t, sy, seed=9)
    seabed(ctx, t)
    surface_line(ctx, sy, t)
    g2 = LT('g02', 'P09'); Dg = SP('g02')
    G = ease((t - LT('n14', 'P09')) / 1.8)
    gold_light(ctx, G * 0.8, t=t)
    # l'eau frémit : bulles de plus en plus nombreuses
    for k, x in enumerate([180, 380, 560, 760, 900]):
        if t > g2 + k * 0.8: bubbles(ctx, x, 1150, t - g2, n=6, seed=k + 3, spread=80, rise=140, a=0.6)
    for k in range(4):
        ring(ctx, 200 + k * 230, sy + 4, (t - (g2 + 0.8 + k * 1.7)) / 1.6)
    # « … et que des oiseaux volent … vers l'étendue du ciel » : spirale dorée qui monte
    sp = t - (g2 + 0.58 * Dg)
    if sp > 0:
        v = seeded(90, 19)
        for i in range(30):
            a, b, c = v[i * 3:i * 3 + 3]
            ph = (sp * 0.5 + a) % 1.0
            y = lerp(sy + 60, 380, ph); x = 540 + math.sin(ph * 9 + b * 6) * (80 + 200 * ph)
            al = math.sin(ph * PI) * clamp(sp / 0.6)
            glow(ctx, x, y, 16, '#ffe39a', 0.6 * al); ctx.set_source_rgba(1, 0.96, 0.8, al); ctx.arc(x, y, 3.5, 0, 2 * PI); ctx.fill()

def shot_P10(ctx, t, d):
    """Les grands poissons, puis les bancs de poissons de toutes les espèces."""
    sy = 330
    cross_section(ctx, t, sy)
    under_details(ctx, t, sy, seed=21)
    seabed(ctx, t)
    surface_line(ctx, sy, t)
    n15 = LT('n15', 'P10'); n16 = LT('n16', 'P10'); D16 = SP('n16')
    # grand poisson du fond (plus petit, bleuté)
    gx = lerp(1300, -300, clamp((t - 2.6) / 14.0))
    ctx.push_group(); draw_grand_poisson(ctx, gx, 470, 0.34, t, facing=-1, emotion='joie', ph=1.3); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.55)
    # grand poisson principal
    e = (t - (n15 - 0.4)) / 3.6
    x = lerp(-420, 470, ease(e)) + 50 * math.sin(t * 0.4) * clamp(e)
    em = 'surprise' if n16 + 0.3 < t < n16 + 1.5 else 'joie'
    draw_grand_poisson(ctx, x, 700 + 22 * math.sin(t * 0.9), 0.92, t, facing=1, emotion=em)
    if t > n15 + 2.5: bubbles(ctx, x + 200, 640, t, n=5, seed=4, spread=30, rise=70, a=0.7)
    # « tous les animaux vivants… chacun selon son espèce » : quatre bancs
    school(ctx, t, n16 + 0.05 * D16, 3, 'corail', 1250, 420, 950, 0.42, ph=0.0)
    school(ctx, t, n16 + 0.22 * D16, 3, 'lagon', -250, 720, 1060, 0.40, ph=1.1)
    school(ctx, t, n16 + 0.40 * D16, 2, 'rose', 1250, 700, 470, 0.40, ph=2.2)
    school(ctx, t, n16 + 0.58 * D16, 3, 'citron', -250, 380, 510, 0.36, ph=3.3, spacing=80)

def shot_P11(ctx, t, d):
    """« Tout oiseau ailé, selon son espèce » : les oiseaux arrivent ; l'un se pose sur l'arbre."""
    def sky(ctx):
        day_sky(ctx, 0, 900)
        clouds(ctx, [(c[0] + 200, c[1] - 80, c[2], c[3]) for c in CLOUDS[:3]], t, a=0.9)
        sun(ctx, 830, 470, 62, t)
    land_scene(ctx, t, 120, sky_fn=sky, trees=TREES[2:])
    # grand arbre à gauche (perchoir)
    fruit_tree(ctx, 190, 1190, 2.1, t, kind='round', ph=0.5)
    n17 = LT('n17', 'P11'); n18 = LT('n18', 'P11')
    hop = max(0.0, math.sin(clamp((t - n18) / 1.2) * PI)) * 26
    def hover(tx, ty, ph): return tx + 34 * math.sin(t * 1.1 + ph), ty + 22 * math.sin(t * 1.7 + ph) - hop
    BIRDS = [('ciel', 0.2, (1250, 480), (640, 520), -1), ('soleil', 1.5, (-200, 700), (420, 640), 1), ('cardinal', 2.9, (900, 1300), (780, 760), -1)]
    for k, (col, t0, p0, p1, f) in enumerate(BIRDS):
        u = ease((t - t0) / 1.6)
        if t < t0: continue
        hx_, hy_ = hover(p1[0], p1[1], k * 2)
        x = lerp(p0[0], hx_, u); y = lerp(p0[1], hy_, u)
        em = 'surprise' if t0 + 1.4 < t < t0 + 2.2 else 'joie'
        draw_oiseau(ctx, x, y, 0.62, t, col=col, facing=f, emotion=em, ph=k)
    # l'oiseau olive se pose sur le grand arbre
    t0 = n17 + 0.55 * SP('n17'); u = ease((t - t0) / 1.8)
    if t > t0:
        x = lerp(1200, 205, u); y = lerp(380, 790, u) - math.sin(u * PI) * 120 - (hop if u >= 1 else 0)
        draw_oiseau(ctx, x, y, 0.55, t, col='olive', facing=-1, emotion='joie', ph=3, flying=u < 0.97)
    if t > n18:
        v = seeded(60, 44)
        ctx.set_operator(cairo.OPERATOR_ADD)
        for i in range(14):
            a, b, c = v[i * 3:i * 3 + 3]
            al = math.exp(-(t - n18) * 0.6) * (0.5 + 0.5 * math.sin(t * 5 + i * 2))
            glow(ctx, 200 + a * 700, 420 + b * 520, 14, '#ffffff', 0.5 * al)
        ctx.set_operator(cairo.OPERATOR_OVER)

def shot_P12(ctx, t, d):
    """Dieu les bénit : lumière dorée ; les poissons et les oiseaux se multiplient."""
    sy = 760
    cross_section(ctx, t, sy)
    under_details(ctx, t, sy, seed=31)
    seabed(ctx, t)
    surface_line(ctx, sy, t)
    g3 = LT('g03', 'P12'); Dg = SP('g03'); n19 = LT('n19', 'P12')
    G = ease((t - n19) / 1.5)
    # poissons : 3 au départ, puis « multipliez », puis « remplissez les eaux des mers »
    F = [(0.0, 'corail', 300, 930, 1), (0.0, 'lagon', 760, 1010, -1), (0.0, 'citron', 520, 1110, 1),
         (0.18, 'rose', 160, 1040, 1), (0.24, 'corail', 880, 900, -1), (0.30, 'lagon', 420, 860, 1),
         (0.40, 'citron', 680, 880, -1), (0.45, 'rose', 900, 1100, -1), (0.50, 'corail', 120, 880, 1),
         (0.55, 'lagon', 300, 1120, 1), (0.60, 'rose', 620, 1000, -1), (0.62, 'citron', 980, 990, -1)]
    for k, (fr, col, x, y, f) in enumerate(F):
        ta = -9 if fr == 0 else g3 + fr * Dg
        u = back((t - ta) / 0.5)
        if u <= 0: continue
        xx = x + f * 40 * math.sin(t * 0.5 + k) + f * 18 * t * 0.3
        yy = y + 14 * math.sin(t * 1.3 + k)
        em = 'surprise' if (fr == 0 and n19 + 0.3 < t < n19 + 1.6) else 'joie'
        draw_poisson(ctx, xx, yy, 0.34 * u, t, col=col, facing=f, emotion=em, ph=k * 0.41)
        if fr > 0: burst(ctx, xx, yy, (t - ta) / 0.6, 60, n=6)
    # oiseaux : 2 au départ, puis « que les oiseaux multiplient sur la terre »
    B = [(0.0, 'ciel', 300, 520), (0.0, 'soleil', 760, 600), (0.70, 'cardinal', 180, 650), (0.76, 'olive', 560, 450),
         (0.82, 'ciel', 880, 470), (0.88, 'soleil', 440, 690)]
    for k, (fr, col, x, y) in enumerate(B):
        ta = -9 if fr == 0 else g3 + fr * Dg
        u = back((t - ta) / 0.5)
        if u <= 0: continue
        xx = x + 60 * math.sin(t * 0.7 + k * 1.3); yy = y + 26 * math.sin(t * 1.3 + k)
        f = 1 if math.cos(t * 0.7 + k * 1.3) > 0 else -1
        draw_oiseau(ctx, xx, yy, 0.42 * u, t, col=col, facing=f, emotion='joie', ph=k)
        if fr > 0: burst(ctx, xx, yy, (t - ta) / 0.6, 60, n=6)
    gold_light(ctx, G * 0.75, t=t)
    gold_motes(ctx, t, G * 0.9, n=40, seed=14, up=False)

def shot_P13(ctx, t, d):
    """Avoir beaucoup de petits : une maman poisson et ses petits, un nid d'oisillons ; refrain du 5e jour."""
    sy = 720
    rs = TL.place['n21'] - TL.M['P13']; rd = SP('n21'); u = (t - rs) / rd
    cross_section(ctx, t, sy)
    night = ease((u - 0.18) / 0.18) * (1 - ease((u - 0.55) / 0.15))
    if night > 0: rect(ctx, 0, 0, W, sy + 20, lg(0, 0, 0, sy, [(0, '#060b20', night), (1, '#2b2f78', night)]))
    stars_field(ctx, t, 22, 91, (420, 390, 1040, 640), a=night, rmin=3, rmax=8)
    sh = 600 if u < 0 else (lerp(600, 760, ease(u / 0.3)) if u < 0.6 else lerp(760, 560, ease((u - 0.6) / 0.35)))
    ctx.save(); ctx.rectangle(0, 0, W, sy - 4); ctx.clip()
    sun(ctx, 820, sh, 60, t)
    moon(ctx, 640, lerp(760, 470, ease((u - 0.28) / 0.18)) if u < 0.55 else lerp(470, 760, ease((u - 0.55) / 0.15)), 44, t, a=clamp((u - 0.25) / 0.1) * (1 - clamp((u - 0.62) / 0.1)))
    ctx.restore()
    under_details(ctx, t, sy, seed=41)
    seabed(ctx, t)
    surface_line(ctx, sy, t)
    # nid sur une branche (en haut à gauche)
    branch(ctx, -40, 650, 470, 610, t)
    nx, ny = 250, 595
    nest_back(ctx, nx, ny, 0.9)
    n20 = LT('n20', 'P13')
    for k, (dx, col) in enumerate([(-55, 'cardinal'), (0, 'soleil'), (55, 'ciel')]):
        ta = n20 + 0.35 + k * 0.45; pu = back((t - ta) / 0.45)
        cy_ = ny + 40 - 62 * pu + math.sin(t * 3 + k) * 4
        if pu > 0: draw_oiseau(ctx, nx + dx, cy_, 0.30, t, col=col, facing=1 if k < 2 else -1, emotion='joie', ph=k, flying=False)
    nest_front(ctx, nx, ny, 0.9)
    draw_oiseau(ctx, 390, 555 + math.sin(t * 2) * 3, 0.5, t, col='cardinal', facing=-1, emotion='joie', ph=2.2, flying=False)
    # maman poisson et ses petits
    mx = lerp(-200, 1250, clamp((t + 0.5) / (d + 2.0)))
    my = 930 + 30 * math.sin(t * 0.9)
    draw_poisson(ctx, mx, my, 0.55, t, col='lagon', facing=1, emotion='joie')
    for k in range(5):
        ta = n20 + 0.3 + k * 0.2
        if t < ta - 0.6: continue
        bx = mx - 150 - k * 70; by = my + 30 + 22 * math.sin(t * 3 + k * 1.1)
        draw_poisson(ctx, bx, by, 0.2 * back((t - ta + 0.6) / 0.5), t, col='lagon', facing=1, emotion='joie', ph=k * 0.3)
    m2 = lerp(1250, -200, clamp((t - 2.0) / (d + 1.0)))
    draw_poisson(ctx, m2, 1090 + 20 * math.sin(t), 0.45, t, col='corail', facing=-1, emotion='joie', ph=0.7)
    for k in range(4):
        draw_poisson(ctx, m2 + 125 + k * 60, 1110 + 18 * math.sin(t * 3 + k), 0.18, t, col='corail', facing=-1, emotion='joie', ph=k * 0.5)

def shot_P14(ctx, t, d):
    """La terre ferme encore sans animaux… puis le rivage plein de vie : fin et question."""
    cam = lerp(0, 760, ease((t - 0.9) / 6.5))
    ctx.save(); ctx.translate(-cam, 0)
    rect(ctx, -200, -100, 2400, 960, lg(0, 0, 0, 860, [(0, '#4fa6df', 1), (0.6, '#8fcdef', 1), (1, '#dff3fb', 1)]))
    sun(ctx, 300 + cam * 0.9, 480, 64, t)
    clouds(ctx, [(300, 600, 0.8, 7), (1100, 520, 0.7, 6), (1700, 700, 0.6, 5)], t, a=0.9)
    sy0 = 850
    ctx.set_source(lg(0, sy0, 0, H, [(0, '#2bb3b8', 1), (0.5, '#1fa2a8', 1), (1, '#0f6f7a', 1)])); ctx.rectangle(-200, sy0, 2400, H); ctx.fill()
    for i in range(14):
        yy = sy0 + 30 + i * i * 6
        ctx.set_line_width(3); ctx.set_source_rgba(*hx('#a8ecee', 0.25))
        for k in range(5):
            xs = (k * 420 + i * 133 + t * (10 + i % 3 * 5)) % 2400 - 200
            ctx.move_to(xs, yy); ctx.line_to(xs + 90, yy); ctx.stroke()
    # grand poisson au large, qui souffle
    ctx.save(); ctx.rectangle(-200, -100, 2400, sy0 + 62 + 100); ctx.clip()
    draw_grand_poisson(ctx, 1540, sy0 + 45 + 6 * math.sin(t), 0.42, t, facing=-1, emotion='joie', spout=t > 7.0)
    ctx.restore()
    # terre ferme (à gauche), plage et écume
    def land():
        ctx.move_to(-300, 2000); ctx.line_to(-300, 880); ctx.curve_to(100, 840, 400, 900, 700, 900)
        ctx.curve_to(950, 900, 1100, 1060, 1180, 1240); ctx.curve_to(1260, 1420, 1300, 1700, 1340, 2000); ctx.close_path()
    def shore():
        ctx.move_to(700, 900); ctx.curve_to(950, 900, 1100, 1060, 1180, 1240); ctx.curve_to(1260, 1420, 1300, 1700, 1340, 2000)
    ctx.set_source_rgba(*hx('#f2d79a')); ctx.save(); ctx.translate(40, 20); land(); ctx.fill(); ctx.restore()
    for k in range(2):
        ph = (t * 0.35 + k * 0.5) % 1.0
        ctx.save(); ctx.translate(48 + ph * 40, 24); shore(); ctx.set_line_width(7); ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - ph)); ctx.stroke(); ctx.restore()
    land(); ctx.set_source(lg(0, 840, 0, 1500, [(0, '#6cc66a', 1), (1, '#3f8f45', 1)])); ctx.fill()
    for i, (x, y, s) in enumerate([(80, 900, 0.95), (380, 890, 0.8), (640, 920, 0.9)]):
        fruit_tree(ctx, x, y, s, t, kind='round' if i % 2 == 0 else 'olive', ph=i)
    grass_tufts(ctx, [40 + i * 110 for i in range(9)], [1010 + 16 * math.sin(i) for i in range(9)], t)
    for k, (x, y, c) in enumerate([(120, 1060, '#ff8fab'), (300, 1100, '#ffd23f'), (520, 1050, '#ffffff'), (700, 1090, '#ff8fab'), (860, 1040, '#ffd23f')]):
        flower(ctx, x, y, 1.2, 1.0, c, t, ph=k)
    # une feuille portée par le vent sur la terre encore vide
    lf = (t - 0.8) / 4.0
    if 0 < lf < 1:
        fig_leaf(ctx, lerp(-60, 900, lf), 760 + 120 * math.sin(lf * 7) + lf * 200, 0.8, t * 3, '#4fae5a')
    # rocher au bord de l'eau et oiseau qui s'y pose
    ctx.set_source(lg(1260, 1060, 1260, 1170, [(0, '#9a8a7a', 1), (1, '#6b5d50', 1)])); ellipse_path(ctx, 1300, 1120, 110, 48); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.18); ellipse_path(ctx, 1270, 1094, 60, 14, -0.1); ctx.fill()
    n23 = LT('n23', 'P14'); n24 = LT('n24', 'P14'); n25 = LT('n25', 'P14'); ans = TL.M['answer'] - TL.M['P14']
    tl_ = 4.6; u = ease((t - tl_) / 1.8)
    if t > tl_:
        x = lerp(1900, 1300, u); y = lerp(420, 1025, u) - math.sin(u * PI) * 140
        hopb = max(0.0, math.sin(clamp((t - ans) / 0.8) * PI)) * 30 + max(0.0, math.sin(clamp((t - n24) / 0.7) * PI)) * 18
        draw_oiseau(ctx, x, y - hopb, 0.55, t, col='cardinal', facing=-1, emotion='surprise' if n25 < t < n25 + 1.2 else 'joie', flying=u < 0.97)
    # oiseaux qui volent au-dessus du rivage
    for k, (col, cx, cy, r) in enumerate([('ciel', 1420, 560, 150), ('soleil', 1660, 700, 120)]):
        ang = t * 0.6 + k * 2.5
        x = cx + math.cos(ang) * r; y = cy + math.sin(ang) * r * 0.45
        draw_oiseau(ctx, x, y, 0.4, t, col=col, facing=-1 if math.sin(ang) > 0 else 1, emotion='joie', ph=k + 1)
    # poisson qui sort la tête de l'eau
    pk = back((t - (n23 + 1.6)) / 0.6)
    if pk > 0:
        px, py = 1560, 1080
        ctx.save(); ctx.rectangle(px - 200, py - 300, 400, 300); ctx.clip()
        draw_poisson(ctx, px, py + 70 - 80 * pk, 0.42, t, col='citron', facing=-1, emotion='joie')
        ctx.restore()
        ring(ctx, px, py, ((t - (n23 + 1.6)) % 2.0) / 2.0, 0.8)
    # sauts de poissons
    for (t0, x0, x1, col) in [(n23 + 0.4, 1440, 1700, 'corail'), (n24 + 0.3, 1720, 1460, 'rose'), (ans + 0.2, 1400, 1650, 'lagon'), (ans + 1.4, 1760, 1520, 'corail')]:
        fish_jump(ctx, t, t0, x0, x1, 990, 170, col, 0.36)
    ctx.restore()

SHOT_FN = {n: globals()['shot_' + n] for n in ['P01', 'P03', 'P04', 'P05', 'P06', 'P07', 'P08', 'P09', 'P10', 'P11', 'P12', 'P13', 'P14']}
