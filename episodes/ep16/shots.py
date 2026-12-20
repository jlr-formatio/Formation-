"""Épisode 16 — Genèse 18.1-15 : plans dessinés (P01..P13).
Les trois visiteurs aux chênes de Mamré, le repas, la promesse d'un fils, le rire de Sara.
Les visiteurs ont le visage caché dans la capuche (aucun trait) ; Dieu jamais représenté (lumière dorée et voix) ; aucun texte ; aucun zoom.
Aides de décor reprises des épisodes 13 à 15, puis aides propres à cet épisode."""
from characters import *
from characters import _outline

def LT(i, shot): return TL.place[i] - TL.M[shot]          # début d'une réplique, en temps local du plan
def LE(i, shot): return TL.end(i) - TL.M[shot]            # fin d'une réplique, en temps local
def SP(i): return TL.SPEECH[i]
def AT(i, shot, fr): return LT(i, shot) + fr * SP(i)      # instant à une fraction de la réplique

def back(u):
    """Apparition « pop » avec léger rebond (0 avant, 1 après)."""
    if u <= 0: return 0.0
    if u >= 1: return 1.0
    c1 = 1.70158; c3 = c1 + 1; v = u - 1
    return 1 + c3 * v ** 3 + c1 * v ** 2

def bump(t, t0, d=0.6):
    """0 -> 1 -> 0 (petit saut, réaction)."""
    return max(0.0, math.sin(clamp((t - t0) / d) * PI))

# ---------------------------------------------------------------- astres (jamais de visage) — repris de l'épisode 2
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

def moon(ctx, x, y, r, t, a=1.0):
    if a <= 0 or r <= 0: return
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, y, r * 3.2, '#cfe0ff', 0.30 * a); ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.push_group()
    ctx.set_source(rg(x - r * 0.3, y - r * 0.3, r * 0.1, r * 1.05, [(0, '#fffbe8', 1), (1, '#e3dcbc', 1)])); ctx.arc(x, y, r, 0, 2 * PI); ctx.fill()
    for (ox, oy, q) in [(-0.3, -0.2, 0.18), (0.25, 0.3, 0.14), (0.35, -0.35, 0.1), (-0.12, 0.45, 0.09)]:
        ctx.set_source_rgba(*hx('#cdc4a0', 0.75)); ctx.arc(x + ox * r, y + oy * r, q * r, 0, 2 * PI); ctx.fill()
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

def burst(ctx, x, y, u, r=60, col='#fff1b8', n=8):
    if not (0 < u < 1): return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        ang = i * 2 * PI / n + 0.3
        r0 = r * (0.35 + 0.9 * u); r1 = r * (0.6 + 1.3 * u)
        ctx.set_line_width(6 * (1 - u) + 1); ctx.set_source_rgba(*hx(col, 0.9 * (1 - u)))
        ctx.move_to(x + math.cos(ang) * r0, y + math.sin(ang) * r0); ctx.line_to(x + math.cos(ang) * r1, y + math.sin(ang) * r1); ctx.stroke()

def stars_field(ctx, t, n, seed, region, a=1.0, rmin=3, rmax=9):
    x0, y0, x1, y1 = region; v = seeded(n * 4, seed)
    for i in range(n):
        p, q, c, e = v[i * 4:i * 4 + 4]
        star(ctx, x0 + p * (x1 - x0), y0 + q * (y1 - y0), rmin + (rmax - rmin) * c * c, t, ph=e, a=a)

def sparkles(ctx, t, t0, n=18, seed=5, region=(80, 420, 1000, 1150), decay=0.5):
    """Étincelles « cela était bon »."""
    if t < t0: return
    v = seeded(n * 3, seed); x0, y0, x1, y1 = region
    ctx.set_operator(cairo.OPERATOR_ADD)
    for i in range(n):
        a, b, c = v[i * 3:i * 3 + 3]
        al = math.exp(-(t - t0) * decay) * (0.5 + 0.5 * math.sin(t * 4 + i * 2)) * clamp((t - t0 - c * 0.6) / 0.2)
        glow(ctx, x0 + a * (x1 - x0), y0 + b * (y1 - y0), 18, '#ffffff', 0.5 * al)
    ctx.set_operator(cairo.OPERATOR_OVER)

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

def gold_motes(ctx, t, a, n=50, seed=8, region=(0, 380, W, 1150), up=True):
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

def swirl(ctx, x, y, t, a, r=160, n=26, seed=4):
    """Tourbillon d'étincelles dorées (sans silhouette)."""
    if a <= 0: return
    v = seeded(n * 3, seed)
    ctx.set_operator(cairo.OPERATOR_ADD)
    for i in range(n):
        p, q, c = v[i * 3:i * 3 + 3]
        ang = t * (1.2 + c) + p * 2 * PI; rr_ = r * (0.3 + 0.7 * q) * (0.8 + 0.2 * math.sin(t * 2 + i))
        px, py = x + math.cos(ang) * rr_, y + math.sin(ang) * rr_ * 0.6 - (t * 30 * c) % 60
        glow(ctx, px, py, 18, '#ffe39a', 0.6 * a); ctx.set_source_rgba(1, 0.97, 0.85, a); ctx.arc(px, py, 3.5, 0, 2 * PI); ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER)

# ---------------------------------------------------------------- décors
def flower(ctx, x, y, s, u, col, t, ph=0.0):
    if u <= 0: return
    sw = math.sin(t * 1.8 + ph) * 3
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(5 * s); ctx.set_source_rgba(*hx('#2f8a3e'))
    ctx.move_to(x, y); ctx.curve_to(x, y - 20 * s, x + sw, y - 34 * s, x + sw, y - 44 * s); ctx.stroke()
    o = back(u); cx, cy = x + sw, y - 46 * s
    for k in range(5):
        ang = k * 2 * PI / 5 + t * 0.2
        ctx.set_source_rgba(*hx(col)); ellipse_path(ctx, cx + math.cos(ang) * 11 * s * o, cy + math.sin(ang) * 11 * s * o, 10 * s * o, 7 * s * o, ang); ctx.fill()
    ctx.set_source_rgba(*hx('#f6a623')); ctx.arc(cx, cy, 6 * s * o, 0, 2 * PI); ctx.fill()

def sky_fill(ctx, y1, cols=('#4fa6df', '#8fcdef', '#dff3fb'), a=1.0):
    rect(ctx, -400, -900, 3200, 3000, lg(0, 0, 0, y1, [(0, cols[0], a), (0.6, cols[1], a), (1, cols[2], a)]))

def meadow(ctx, t, cam=0.0, gy=1080, sky=None, trees=((150, 960, 0.9), (1000, 975, 0.8), (1380, 960, 0.9)), cloud=True, lake=False, flowers=True, camy=0.0):
    """Prairie du 6e jour (coordonnées monde ; cam = panoramique horizontal, camy = vertical)."""
    ctx.save(); ctx.translate(-cam, camy)
    if sky: sky(ctx)
    else: sky_fill(ctx, gy - 120)
    if cloud: clouds(ctx, [(180, 470, 0.8, 7), (760, 610, 0.6, 5), (1300, 520, 0.7, 6)], t, a=0.9)
    far_hills(ctx, dy=30, col='#9fb09a')
    if lake:
        rect(ctx, -400, gy - 200, 3200, 120, lg(0, gy - 200, 0, gy - 80, [(0, '#5fd0d4', 1), (1, '#2bb3b8', 1)]))
        ctx.set_line_width(3); ctx.set_source_rgba(1, 1, 1, 0.35)
        for k in range(10):
            xs = (k * 230 + t * 14) % 2400 - 300; ctx.move_to(xs, gy - 160 + (k % 3) * 22); ctx.line_to(xs + 70, gy - 160 + (k % 3) * 22); ctx.stroke()
    ctx.set_source(lg(0, gy - 120, 0, gy + 40, [(0, '#8ad374', 1), (1, '#67bf5e', 1)]))
    ctx.move_to(-400, H); ctx.line_to(-400, gy - 40)
    x = -400
    while x <= 2800: ctx.line_to(x, gy - 70 + 26 * math.sin(x / 330) + 14 * math.sin(x / 130 + 1)); x += 40
    ctx.line_to(2800, H); ctx.close_path(); ctx.fill()
    for i, (x, y, s) in enumerate(trees): fruit_tree(ctx, x, y + 20, s, t, kind='round' if i % 2 == 0 else 'olive', ph=i)
    rect(ctx, -400, gy, 3200, H - gy + 10, lg(0, gy, 0, H, [(0, '#74c96b', 1), (0.4, '#58b257', 1), (1, '#3a8a40', 1)]))
    grass_tufts(ctx, [-300 + i * 115 for i in range(28)], [gy + 4 + 10 * math.sin(i * 1.7) for i in range(28)], t)
    if flowers:
        for k in range(16):
            col = ['#ff8fab', '#ffd23f', '#ffffff'][k % 3]
            flower(ctx, -200 + k * 170, gy + 34 + 18 * math.sin(k * 2.3), 1.0, 1.0, col, t, ph=k)
    ctx.restore()

def bushes(ctx, y, t, cam=0.0, x0=-300, x1=2600, seed=3, flowers=True):
    """Rangée de buissons au premier plan (cache le bas des personnages : plans taille)."""
    ctx.save(); ctx.translate(-cam, 0)
    v = seeded(200, seed); x = x0; k = 0
    blobs = []
    while x < x1:
        r = 70 + 40 * v[k % 200]; blobs.append((x, y + 10 * math.sin(k * 1.3), r, k)); x += r * 1.1; k += 1
    for (bx, by, r, k) in blobs:
        sw = math.sin(t * 1.2 + k) * 3
        ctx.arc(bx + sw, by + 30, r, 0, 2 * PI); ctx.set_source_rgba(*hx('#3f8a3a')); ctx.fill()
    for (bx, by, r, k) in blobs:
        sw = math.sin(t * 1.2 + k) * 3
        ctx.arc(bx + sw, by + 10, r * 0.9, 0, 2 * PI); ctx.set_source(rg(bx - r * 0.3, by - r * 0.4, 4, r * 1.2, [(0, '#6cc66a', 1), (1, '#47994a', 1)])); ctx.fill()
        if flowers and k % 2 == 0:
            for j in range(3):
                fx = bx + sw + (j - 1) * r * 0.45; fy = by - r * 0.35 + (j % 2) * 26
                ctx.set_source_rgba(*hx(['#ffffff', '#ffd23f', '#ff8fab'][(k + j) % 3])); ctx.arc(fx, fy, 7, 0, 2 * PI); ctx.fill()
    rect(ctx, x0, y + 60, x1 - x0, H, lg(0, y + 60, 0, H, [(0, '#47994a', 1), (1, '#2f7a38', 1)]))
    ctx.restore()

def tall_grass(ctx, y, t, x0=-50, x1=1130, a=1.0, seed=2):
    v = seeded(400, seed); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(120):
        p, q, c = v[i * 3:i * 3 + 3]
        x = x0 + p * (x1 - x0); h = 70 + 80 * q; sw = math.sin(t * 1.5 + x * 0.01) * 14 + (c - 0.5) * 30
        bw = 9 + 6 * c
        ctx.set_source_rgba(*hx(['#4fae5a', '#3e9a4e', '#6cc66a', '#5dbb63'][i % 4], a))
        ctx.move_to(x - bw, y + 110); ctx.curve_to(x - bw * 0.8, y + 30, x + sw * 0.5 - 3, y - h * 0.5, x + sw, y - h)
        ctx.curve_to(x + sw * 0.5 + 3, y - h * 0.5, x + bw * 0.8, y + 30, x + bw, y + 110); ctx.close_path(); ctx.fill()
    rect(ctx, x0, y + 100, x1 - x0, H, lg(0, y + 100, 0, H, [(0, '#4fae5a', a), (1, '#2f7a38', a)]))

def mound(ctx, x, y, u, t, g=0.0, s=1.0):
    """Petite bosse de terre qui gonfle (u) et luit (g) : « Que la terre produise… »."""
    if u <= 0 and g <= 0: return
    sh = math.sin(t * 28) * 3 * u * (1 - clamp(g - 1))
    w = (70 + 30 * u) * s; h = 46 * u * s
    if g > 0:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, y - h, 170 * s, '#ffd877', 0.45 * min(g, 1)); ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.move_to(x - w + sh, y); ctx.curve_to(x - w * 0.6 + sh, y - h * 1.6, x + w * 0.6 + sh, y - h * 1.6, x + w + sh, y); ctx.close_path()
    ctx.set_source(lg(0, y - h * 1.3, 0, y, [(0, '#9a6b3f', 1), (1, '#6e4a2a', 1)])); ctx.fill()
    ctx.set_line_width(3); ctx.set_source_rgba(*hx('#4a2f1a', 0.7))
    if u > 0.5:
        ctx.move_to(x - 10 + sh, y - h * 1.1); ctx.line_to(x + 4 + sh, y - h * 0.7); ctx.line_to(x - 6 + sh, y - h * 0.4); ctx.stroke()
    for k in range(5):   # brins d'herbe sur la bosse
        gx = x - w * 0.5 + k * w * 0.25 + sh
        ctx.set_line_width(4); ctx.set_source_rgba(*hx('#3e9a4e')); ctx.move_to(gx, y - h * 0.9); ctx.line_to(gx + 4, y - h * 0.9 - 16 * s); ctx.stroke()

def dirt_burst(ctx, x, y, u, s=1.0):
    if not (0 < u < 1): return
    for i in range(12):
        ang = -PI / 2 + (i - 5.5) * 0.25
        px = x + math.cos(ang) * 160 * u * s; py = y + math.sin(ang) * 170 * u * s + 300 * u * u * s
        ctx.set_source_rgba(*hx('#8a5a34', 0.9 * (1 - u))); ctx.arc(px, py, (9 - 4 * u) * s, 0, 2 * PI); ctx.fill()
    burst(ctx, x, y - 40 * s, u, 110 * s, n=10)

def rock(ctx, x, y, w, h):
    ctx.set_source(lg(x, y - h, x, y + h, [(0, '#b3a493', 1), (1, '#7a6b5c', 1)])); ellipse_path(ctx, x, y, w, h); ctx.fill_preserve(); ctx.set_line_width(3); ctx.set_source_rgba(*hx(INK, 0.3)); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.2); ellipse_path(ctx, x - w * 0.25, y - h * 0.5, w * 0.4, h * 0.18, -0.1); ctx.fill()

def splash(ctx, x, sy, u, s=1.0):
    if not (0 <= u <= 1): return
    for i in range(10):
        ang = -PI / 2 + (i - 4.5) * 0.22
        px = x + math.cos(ang) * 120 * u * s; py = sy + math.sin(ang) * 150 * u * s + 280 * u * u * s
        ctx.set_source_rgba(0.93, 0.99, 1, 0.9 * (1 - u)); ctx.arc(px, py, (10 - 5 * u) * s, 0, 2 * PI); ctx.fill()

def fish_jump(ctx, t, t0, x0, x1, sy, h, col, s, dur=1.3, ph=0.0):
    u = (t - t0) / dur
    splash(ctx, lerp(x0, x1, 0.12), sy, (t - t0 - 0.12 * dur) / 0.9, 0.6 * s / 0.36)
    splash(ctx, lerp(x0, x1, 0.88), sy, (t - t0 - 0.88 * dur) / 0.9, 0.6 * s / 0.36)
    if 0 <= u <= 1:
        x = lerp(x0, x1, u); y = sy + 40 - (h + 40) * 4 * u * (1 - u)
        vx = x1 - x0; vy = -(h + 40) * 4 * (1 - 2 * u); a = math.atan2(vy, vx)
        ctx.save(); ctx.translate(x, y)
        if vx >= 0: ctx.rotate(a); draw_poisson(ctx, 0, 0, s, t, col=col, facing=1, ph=ph)
        else: ctx.rotate(a - PI); draw_poisson(ctx, 0, 0, s, t, col=col, facing=-1, ph=ph)
        ctx.restore()

def fig(ctx, x, y, r, a=1.0):
    if a <= 0 or r <= 0: return
    ctx.set_source(rg(x - r * 0.3, y - r * 0.3, 1, r * 1.1, [(0, '#9a5a9a', a), (1, '#5a2a5e', a)]))
    ctx.move_to(x, y - r * 1.25); ctx.curve_to(x + r * 0.5, y - r, x + r * 1.05, y - r * 0.2, x + r, y + r * 0.3)
    ctx.curve_to(x + r * 0.9, y + r * 1.0, x - r * 0.9, y + r * 1.0, x - r, y + r * 0.3)
    ctx.curve_to(x - r * 1.05, y - r * 0.2, x - r * 0.5, y - r, x, y - r * 1.25); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.3 * a); ellipse_path(ctx, x - r * 0.35, y - r * 0.2, r * 0.2, r * 0.35, -0.3); ctx.fill()
    ctx.set_line_width(3); ctx.set_source_rgba(*hx('#4a6a2a', a)); ctx.move_to(x, y - r * 1.25); ctx.line_to(x + 2, y - r * 1.6); ctx.stroke()

def wheat(ctx, x, y, s, t, a=1.0, n=5):
    """Gerbe d'épis (plantes à graines), base en (x, y)."""
    if a <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        ang = (k - (n - 1) / 2) * 0.16 + 0.03 * math.sin(t * 2 + k)
        tx, ty = x + math.sin(ang) * 230 * s, y - math.cos(ang) * 230 * s
        ctx.set_line_width(5 * s); ctx.set_source_rgba(*hx('#c9a24a', a)); ctx.move_to(x, y); ctx.line_to(tx, ty); ctx.stroke()
        for j in range(6):
            u = 0.62 + j * 0.065; gx, gy = x + (tx - x) * u, y + (ty - y) * u
            for sd in (-1, 1):
                ctx.set_source_rgba(*hx('#e8c25a', a)); ellipse_path(ctx, gx + sd * 8 * s, gy, 7 * s, 12 * s, ang + sd * 0.5); ctx.fill()
        ctx.set_source_rgba(*hx('#f2d77a', a)); ellipse_path(ctx, tx, ty, 6 * s, 12 * s, ang); ctx.fill()

def butterfly(ctx, x, y, t, col='#ffb3c7', s=1.0, ph=0.0):
    f = abs(math.sin(t * 9 + ph))
    for sd in (-1, 1):
        ctx.save(); ctx.translate(x, y); ctx.scale(sd * (0.25 + 0.75 * f) * s, s)
        ellipse_path(ctx, 14, -10, 16, 13, -0.4); ctx.set_source_rgba(*hx(col)); ctx.fill()
        ellipse_path(ctx, 11, 9, 10, 9, 0.4); ctx.set_source_rgba(*hx(shade(col, 0.15))); ctx.fill()
        ctx.restore()
    ctx.set_source_rgba(*hx('#4a3a30')); ellipse_path(ctx, x, y, 3 * s, 12 * s); ctx.fill()

def birds_flying(ctx, t, items):
    for k, (col, cx, cy, rx, ry, sp, s) in enumerate(items):
        ang = t * sp + k * 2.1
        x = cx + math.cos(ang) * rx; y = cy + math.sin(ang) * ry
        draw_oiseau(ctx, x, y, s, t, col=col, facing=-1 if math.sin(ang) * sp > 0 else 1, emotion='joie', ph=k)

def warm_sky(ctx, y1):
    sky_fill(ctx, y1, ('#5aa9e0', '#a9d8f0', '#ffe7b8'))

# ---------------------------------------------------------------- décors propres à l'épisode 4
def barren(ctx, t, wet=0.0, cam=0.0):
    """Terre sans plantes (Genèse 2.5) ; wet (0..1) : la vapeur l'a arrosée (2.6)."""
    ctx.save(); ctx.translate(-cam, 0)
    sky_fill(ctx, 980, ('#7fb6de', '#c9e2ee', '#f3e6cc'))
    ctx.set_source(lg(0, 820, 0, 1000, [(0, '#b9a58c', 1), (1, '#a89277', 1)]))
    hill_path(ctx, HILL_FAR, 30, 1100); ctx.fill()
    dry0, dry1 = '#cfa56a', '#a8763f'; wet0, wet1 = '#8a6a44', '#5e4127'
    c0 = mixc(dry0, wet0, wet); c1 = mixc(dry1, wet1, wet)
    ctx.set_source(lg(0, 940, 0, H, [(0, '#%02x%02x%02x' % tuple(int(v * 255) for v in c0), 1), (1, '#%02x%02x%02x' % tuple(int(v * 255) for v in c1), 1)]))
    ctx.move_to(-400, H); ctx.line_to(-400, 980)
    x = -400
    while x <= 2800: ctx.line_to(x, 960 + 22 * math.sin(x / 300) + 10 * math.sin(x / 120 + 2)); x += 40
    ctx.line_to(2800, H); ctx.close_path(); ctx.fill()
    v = seeded(200, 77)
    ctx.set_line_width(3); ctx.set_source_rgba(*hx('#7a5534', 0.55 * (1 - wet)))
    for i in range(26):   # craquelures
        a, b, c, e = v[i * 4:i * 4 + 4]
        x0, y0 = -200 + a * 1800, 1000 + b * 200
        ctx.move_to(x0, y0); ctx.line_to(x0 + 30 + 30 * c, y0 + 10 * e); ctx.line_to(x0 + 50 + 40 * c, y0 - 6); ctx.stroke()
    if wet > 0:
        for i in range(9):   # flaques qui brillent
            a, b, c = v[100 + i * 3:103 + i * 3]
            px, py = -100 + a * 1500, 1010 + b * 150
            ctx.set_source_rgba(*hx('#bfe6f2', 0.6 * wet)); ellipse_path(ctx, px, py, 40 + 40 * c, 9 + 5 * c); ctx.fill()
            ctx.set_source_rgba(1, 1, 1, 0.5 * wet * (0.5 + 0.5 * math.sin(t * 3 + i))); ellipse_path(ctx, px - 10, py - 2, 14, 3); ctx.fill()
    ctx.restore()

def mist(ctx, t, a, region=(-50, 1130), base=1060, n=26, seed=5):
    if a <= 0: return
    v = seeded(n * 3, seed)
    for i in range(n):
        p, q, c = v[i * 3:i * 3 + 3]
        per = 5 + 3 * c; ph = (t / per + q) % 1.0
        x = region[0] + p * (region[1] - region[0]) + math.sin(t * 0.6 + i) * 30
        y = base - ph * 420
        al = math.sin(ph * PI) * a * 0.35
        ctx.set_source(rg(x, y, 0, 90 + 60 * ph, [(0, '#ffffff', al), (1, '#ffffff', 0)])); ellipse_path(ctx, x, y, 110 + 80 * ph, 50 + 30 * ph); ctx.fill()

def tree(ctx, x, y, s, t, canopy=('#3e9a4e', '#4fae5a', '#5dbb63'), fruit=None, fr=10, kind='round', ph=0.0, grow=1.0, nfruit=7):
    """Arbre du jardin ; grow (0..1) : il pousse (sans zoom de caméra)."""
    if grow <= 0: return
    g = back(grow); s = s * g
    ctx.save(); ctx.translate(x, y)
    ctx.set_source(lg(-12 * s, 0, 12 * s, 0, [(0, '#6b4a2e', 1), (1, '#8a6038', 1)])); rr(ctx, -13 * s, -110 * s, 26 * s, 112 * s, 8 * s); ctx.fill()
    ctx.rotate(math.sin(t * 1.1 + ph) * 0.02)
    if kind == 'palm':
        for k in range(7):
            a = -PI / 2 + (k - 3) * 0.42 + math.sin(t * 1.3 + k) * 0.04
            ctx.save(); ctx.translate(0, -120 * s); ctx.rotate(a)
            ctx.move_to(0, 0); ctx.curve_to(40 * s, -26 * s, 90 * s, -10 * s, 120 * s, 30 * s); ctx.curve_to(80 * s, 6 * s, 40 * s, 10 * s, 0, 0)
            ctx.set_source_rgba(*hx(canopy[k % 2])); ctx.fill(); ctx.restore()
        for k in range(5):
            ctx.arc((k - 2) * 9 * s, -108 * s + abs(k - 2) * 4 * s, 7 * s, 0, 2 * PI); ctx.set_source_rgba(*hx(fruit or '#c9772a')); ctx.fill()
        ctx.restore(); return
    blobs = [(0, -160, 78, 0), (-58, -126, 56, 1), (58, -128, 58, 1), (0, -212, 54, 2), (-34, -190, 40, 2), (40, -192, 42, 2)]
    for (ox, oy, r, c) in blobs:
        ctx.arc(ox * s, oy * s, r * s, 0, 2 * PI); ctx.set_source_rgba(*hx(canopy[c])); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.12); ellipse_path(ctx, -20 * s, -200 * s, 40 * s, 14 * s, -0.3); ctx.fill()
    if fruit:
        v = seeded(nfruit * 2, int(x) % 97 + 3)
        for k in range(nfruit):
            fx = (v[k * 2] - 0.5) * 150 * s; fy = (-120 - v[k * 2 + 1] * 100) * s
            if fruit == 'fig': fig(ctx, fx, fy + 2 * math.sin(t * 2 + k), fr * s)
            else:
                ctx.arc(fx, fy + 2 * math.sin(t * 2 + k), fr * s, 0, 2 * PI); ctx.set_source_rgba(*hx(fruit)); ctx.fill()
                ctx.set_source_rgba(1, 1, 1, 0.35); ctx.arc(fx - fr * s * 0.3, fy - fr * s * 0.3, fr * s * 0.3, 0, 2 * PI); ctx.fill()
    ctx.restore()

def tree_of_life(ctx, x, y, s, t, glo=0.6):
    """L'arbre de la vie : feuillage lumineux, fruits dorés qui scintillent."""
    if glo > 0:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, y - 170 * s, 260 * s, '#ffd877', 0.35 * glo); ctx.set_operator(cairo.OPERATOR_OVER)
    tree(ctx, x, y, s, t, canopy=('#3fae6a', '#58c47a', '#7fd68f'), fruit=None)
    v = seeded(30, 7)
    for k in range(9):
        fx = x + (v[k * 2] - 0.5) * 150 * s; fy = y + (-120 - v[k * 2 + 1] * 100) * s
        tw = 0.7 + 0.3 * math.sin(t * 3 + k)
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, fx, fy, 26 * s, '#ffe39a', 0.5 * tw); ctx.set_operator(cairo.OPERATOR_OVER)
        ctx.arc(fx, fy, 10 * s, 0, 2 * PI); ctx.set_source(rg(fx - 3 * s, fy - 3 * s, 1, 11 * s, [(0, '#fff6c8', 1), (1, '#f0b429', 1)])); ctx.fill()

def tree_knowledge(ctx, x, y, s, t, glo=0.0):
    """L'arbre de la connaissance du bien et du mal : feuillage profond, fruits ronds corail (pas une pomme)."""
    if glo > 0:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, y - 170 * s, 260 * s, '#c9b6ff', 0.32 * glo); ctx.set_operator(cairo.OPERATOR_OVER)
    tree(ctx, x, y, s, t, canopy=('#2f7a52', '#3a8f60', '#4fa070'), fruit=None)
    v = seeded(30, 9)
    for k in range(8):
        fx = x + (v[k * 2] - 0.5) * 150 * s; fy = y + (-120 - v[k * 2 + 1] * 100) * s + 2 * math.sin(t * 2 + k)
        ctx.arc(fx, fy, 11 * s, 0, 2 * PI); ctx.set_source(rg(fx - 3 * s, fy - 3 * s, 1, 12 * s, [(0, '#ffc2a8', 1), (1, '#e0604a', 1)])); ctx.fill()

def river_band(ctx, t, y=1000, h=60, x0=-400, x1=2800):
    ctx.set_source(lg(0, y - h / 2, 0, y + h / 2, [(0, '#7fe0e6', 1), (1, '#2bb3b8', 1)])); ctx.rectangle(x0, y - h / 2, x1 - x0, h); ctx.fill()
    ctx.set_line_width(3); ctx.set_source_rgba(1, 1, 1, 0.5)
    for k in range(14):
        xs = (k * 210 + t * 60) % (x1 - x0) + x0; yy = y - h / 3 + (k % 3) * h / 3
        ctx.move_to(xs, yy); ctx.line_to(xs + 50, yy); ctx.stroke()

def garden(ctx, t, cam=0.0, gy=1100, sky=None, river=True, trees_u=None, flowers=True):
    """Le jardin d'Éden : arbres variés, fleuve, fleurs (coordonnées monde)."""
    ctx.save(); ctx.translate(-cam, 0)
    if sky: sky(ctx)
    else: sky_fill(ctx, 980)
    clouds(ctx, [(220, 470, 0.7, 6), (900, 560, 0.6, 5), (1500, 500, 0.7, 6)], t, a=0.9)
    far_hills(ctx, dy=30, col='#8fb48a')
    ctx.set_source(lg(0, 900, 0, gy, [(0, '#8ad374', 1), (1, '#67bf5e', 1)]))
    ctx.move_to(-400, H); ctx.line_to(-400, 960)
    x = -400
    while x <= 2800: ctx.line_to(x, 950 + 20 * math.sin(x / 280) + 10 * math.sin(x / 110 + 1)); x += 40
    ctx.line_to(2800, H); ctx.close_path(); ctx.fill()
    TREES = [(60, 990, 0.8, 'fig'), (260, 975, 0.75, '#f39c34'), (520, 985, 0.7, 'palm'), (760, 975, 0.8, '#d2558a'), (1000, 990, 0.85, 'fig'),
             (1240, 975, 0.75, '#f39c34'), (1480, 985, 0.75, 'palm'), (1720, 975, 0.8, '#d2558a')]
    for k, (tx, ty, s, f) in enumerate(TREES):
        u = 1.0 if trees_u is None else trees_u(k, tx)
        if f == 'palm': tree(ctx, tx, ty, s, t, canopy=('#4fae5a', '#3e9a4e'), kind='palm', grow=u, ph=k)
        else: tree(ctx, tx, ty, s, t, fruit=f, fr=9 if f != 'fig' else 11, grow=u, ph=k)
    if river: river_band(ctx, t, y=1035, h=50)
    rect(ctx, -400, 1060, 3200, H, lg(0, 1060, 0, H, [(0, '#6cc66a', 1), (0.4, '#58b257', 1), (1, '#3a8a40', 1)]))
    if flowers:
        for k in range(18):
            col = ['#ff8fab', '#ffd23f', '#ffffff', '#c9a0ff'][k % 4]
            u = 1.0 if trees_u is None else trees_u(k * 0.45, -200 + k * 150)
            flower(ctx, -200 + k * 150, 1090 + 16 * math.sin(k * 2.3), 1.0, u, col, t, ph=k)
    ctx.restore()

def dust_adam(ctx, x, y, s, t, dust, a=1.0, **kw):
    """L'homme formé de la poussière : teinte de terre (dust 1) qui disparaît quand il reçoit le souffle de vie."""
    if a <= 0: return
    ctx.push_group()
    draw_adam(ctx, x, y, s, t, **kw)
    if dust > 0:
        ctx.set_operator(cairo.OPERATOR_ATOP); ctx.set_source_rgba(*hx('#a88a68', 0.85 * dust)); ctx.paint(); ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)

def dust_cloud(ctx, t, u, cx, cy, n=90, seed=3, spread=600):
    """Grains de poussière qui se rassemblent vers (cx, cy) (u : 0 dispersés -> 1 rassemblés)."""
    v = seeded(n * 4, seed)
    for i in range(n):
        a, b, c, e = v[i * 4:i * 4 + 4]
        sx, sy = cx + (a - 0.5) * spread * 2, 1060 - b * 120
        tx, ty = cx + (c - 0.5) * 220, cy - 120 + e * 440
        k = ease(clamp(u * 1.3 - c * 0.3))
        px = lerp(sx, tx, k) + math.sin(t * 3 + i) * 10 * (1 - k); py = lerp(sy, ty, k) - math.sin(k * PI) * 120
        al = 0.8 * (1 - clamp((u - 0.85) / 0.15))
        ctx.set_source_rgba(*hx(['#b08a5e', '#c9a06a', '#8a6a44'][i % 3], al)); ctx.arc(px, py, 3 + 4 * e, 0, 2 * PI); ctx.fill()

def soil_ridge(ctx, y, t):
    ctx.set_source(lg(0, y - 40, 0, H, [(0, '#8a6a44', 1), (0.3, '#6e5034', 1), (1, '#4a3420', 1)]))
    ctx.move_to(-50, H); ctx.line_to(-50, y)
    x = -50
    while x <= W + 50: ctx.line_to(x, y - 18 * math.sin(x / 160) - 10 * math.sin(x / 70 + 1)); x += 30
    ctx.line_to(W + 50, H); ctx.close_path(); ctx.fill()

# ---------------------------------------------------------------- aides propres à l'épisode 5
HOLD_IN = (-0.16, 0.12, 0.6, -0.9)   # bras intérieur tendu vers l'autre (main dans la main)

def name_star(ctx, x, y, t, t0):
    """Petite étoile qui apparaît au-dessus d'un animal quand l'homme lui donne un nom (sans texte)."""
    u = back((t - t0) / 0.45)
    if u <= 0: return
    a = 1 - clamp((t - t0 - 2.2) / 0.6)
    if a <= 0: return
    burst(ctx, x, y, (t - t0) / 0.6, 60, n=8)
    star(ctx, x, y - 10 * math.sin(t * 3), 14 * u, t, a=a, col='#fff1a8')

def serpent_tail(ctx, x, y, t, a=1.0):
    """Seulement une queue verte qui glisse derrière un arbre (le serpent apparaît à l'épisode 6)."""
    if a <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    pts = [(x + k * 14, y + 16 * math.sin(k * 0.6 - t * 4)) for k in range(14)]
    for wdt, col in [(26, '#2f6a3a'), (20, '#4f9a44'), (6, '#9fd86a')]:
        ctx.set_line_width(wdt * 1.0); ctx.set_source_rgba(*hx(col, a)); ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.stroke()

def pair_walk(ctx, t, t0, kind, y, s, speed=150, x0=1250, col=None):
    x = x0 - (t - t0) * speed
    if t < t0 or x < -300: return
    for k in range(2):
        xx = x + k * 170 * s
        if kind == 'mouton': draw_mouton(ctx, xx, y, s * (1 - 0.15 * k), t, facing=-1, walk=1.0, ph=k)
        elif kind == 'lion': draw_lion(ctx, xx, y, s, t, facing=-1, walk=1.0, mane=k == 0, ph=k)
        elif kind == 'lapin': draw_lapin(ctx, xx, y, s, t, facing=-1, hop=((t * 1.6 + k * 0.4) % 1.0), ph=k)

def coral(ctx, x, y, r, a=1.0, bite=False):
    """Le fruit de l'arbre de la connaissance : rond, corail (pas une pomme)."""
    if a <= 0: return
    ctx.arc(x, y, r, 0, 2 * PI); ctx.set_source(rg(x - r * 0.3, y - r * 0.3, 1, r * 1.1, [(0, '#ffc2a8', a), (1, '#e0604a', a)])); ctx.fill()
    if bite:
        ctx.set_source_rgba(*hx('#fff0d8', a)); ctx.arc(x + r * 0.8, y - r * 0.2, r * 0.45, 0, 2 * PI); ctx.fill()

def talking(t, t0, d):
    """Ouverture de bouche pendant une parole citée (t0..t0+d)."""
    if not (t0 < t < t0 + d): return 0.0
    return 0.5 + 0.5 * abs(math.sin((t - t0) * 9))

def knowledge_tree_big(ctx, t, x=760, y=1000, s=1.6, glo=0.2):
    tree_knowledge(ctx, x, y, s, t, glo=glo)

def mood(ctx, a, col='#1a2350'):
    if a > 0: ctx.set_source_rgba(*hx(col, a)); ctx.paint()

def evening_sky(ctx):
    sky_fill(ctx, 980, ('#2c3a7a', '#c4708a', '#ffc08a'))

def walking_light(ctx, t, x, y, a=1.0):
    """La voix de l'Éternel Dieu qui parcourt le jardin : lumière dorée sans source ni silhouette."""
    if a <= 0: return
    ctx.set_operator(cairo.OPERATOR_ADD)
    glow(ctx, x, y, 380, '#ffe39a', 0.32 * a)
    ctx.set_operator(cairo.OPERATOR_OVER)
    gold_motes(ctx, t, a * 0.8, n=18, seed=int(x) % 50 + 3, region=(x - 220, y - 260, x + 220, y + 200))

def thorns(ctx, x, y, s, t, g=1.0):
    """Épines et ronces (Genèse 3.18)."""
    if g <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(5):
        a = -PI / 2 + (k - 2) * 0.35 + 0.05 * math.sin(t + k)
        L = 120 * s * ease(g)
        x1, y1 = x + math.cos(a) * L, y + math.sin(a) * L
        ctx.set_line_width(7 * s); ctx.set_source_rgba(*hx('#6a4a2a')); ctx.move_to(x, y); ctx.curve_to(x + math.cos(a) * L * 0.4 + 10, y + math.sin(a) * L * 0.4, x1 - 10, y1 + 10, x1, y1); ctx.stroke()
        for j in range(4):
            u = (j + 1) / 5; px, py = x + (x1 - x) * u, y + (y1 - y) * u
            ctx.set_line_width(3 * s); ctx.move_to(px, py); ctx.line_to(px + 12 * s, py - 8 * s); ctx.move_to(px, py); ctx.line_to(px - 12 * s, py - 6 * s); ctx.stroke()
    ctx.arc(x, y - 110 * s * ease(g), 12 * s * ease(g), 0, 2 * PI); ctx.set_source_rgba(*hx('#a070c0')); ctx.fill()

def cherub(ctx, x, y, s, t, a=1.0, ph=0.0):
    """Chérubin (Genèse 3.24) : forme de lumière ailée, sans visage."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_operator(cairo.OPERATOR_ADD)
    glow(ctx, 0, 0, 260, '#cfe8ff', 0.4 * a)
    for sd in (-1, 1):
        for k in range(4):
            ang = sd * (0.5 + k * 0.32) + math.sin(t * 2 + ph + k) * 0.06 * sd
            ctx.save(); ctx.rotate(ang - PI / 2 * 0)
            ellipse_path(ctx, sd * (70 + k * 18), -40 - k * 30, 120 - k * 14, 26, sd * (0.4 + 0.25 * k))
            ctx.set_source_rgba(0.85, 0.93, 1, 0.22 * a); ctx.fill(); ctx.restore()
    ctx.set_source(rg(0, -20, 10, 160, [(0, '#ffffff', 0.85 * a), (1, '#bcd8ff', 0)])); ellipse_path(ctx, 0, 0, 70, 170); ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.restore()

def flaming_sword(ctx, x, y, t, a=1.0, r=110):
    """L'épée flamboyante qui tourne (Genèse 3.24) : un cercle de flamme."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * 3.0)
    ctx.set_operator(cairo.OPERATOR_ADD)
    glow(ctx, 0, 0, r * 2.0, '#ff9a3c', 0.35 * a)
    for k in range(18):
        ang = k * 2 * PI / 18; fl = 1 + 0.25 * math.sin(t * 12 + k * 2)
        ctx.save(); ctx.rotate(ang)
        ctx.move_to(r * 0.8, 0); ctx.curve_to(r * 0.95, -14, r * 1.15 * fl, -6, r * 1.3 * fl, 0); ctx.curve_to(r * 1.15 * fl, 6, r * 0.95, 14, r * 0.8, 0)
        ctx.set_source_rgba(1, 0.6 + 0.3 * (k % 2), 0.2, 0.75 * a); ctx.fill(); ctx.restore()
    ctx.set_line_width(10); ctx.set_source_rgba(1, 0.85, 0.5, 0.9 * a); ctx.move_to(-r * 0.85, 0); ctx.line_to(r * 0.85, 0); ctx.stroke()
    ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.restore()

def field(ctx, t, cam=0.0, sky=None, crops=True, flock=True):
    """Hors du jardin : champs cultivés à gauche, pâturage à droite (coordonnées monde)."""
    ctx.save(); ctx.translate(-cam, 0)
    if sky: sky(ctx)
    else: sky_fill(ctx, 980, ('#5aa0dc', '#b8dcf0', '#fff0d0'))
    clouds(ctx, [(200, 480, 0.7, 6), (900, 560, 0.6, 5)], t, a=0.9)
    far_hills(ctx, dy=40, col='#a8a890')
    ctx.set_source(lg(0, 930, 0, 1100, [(0, '#a8c070', 1), (1, '#88a858', 1)]))
    ctx.move_to(-400, H); ctx.line_to(-400, 960)
    x = -400
    while x <= 2800: ctx.line_to(x, 955 + 16 * math.sin(x / 260)); x += 40
    ctx.line_to(2800, H); ctx.close_path(); ctx.fill()
    if crops:
        for row in range(4):
            yy = 990 + row * 22
            for k in range(14):
                cx = -300 + k * 60 + (row % 2) * 30
                ctx.set_line_width(4); ctx.set_source_rgba(*hx('#c9a24a')); ctx.move_to(cx, yy + 20); ctx.line_to(cx + 3 * math.sin(t * 2 + k), yy - 14); ctx.stroke()
                ctx.set_source_rgba(*hx('#e8c25a')); ellipse_path(ctx, cx + 3 * math.sin(t * 2 + k), yy - 18, 5, 10); ctx.fill()
    rect(ctx, -400, 1070, 3200, H, lg(0, 1070, 0, H, [(0, '#7ab860', 1), (1, '#3f7a40', 1)]))
    ctx.restore()

def altar(ctx, x, y, s, t, fire=1.0, smoke='up', accepted=0.0):
    """Autel de pierres ; fumée qui monte (« up ») ou s'étale (« side »)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k, (ox, oy, w, h) in enumerate([(-80, -40, 80, 50), (0, -40, 80, 50), (80, -40, 80, 50), (-40, -90, 80, 50), (40, -90, 80, 50)]):
        rr(ctx, ox - w / 2, oy - h / 2, w, h, 16); ctx.set_source(lg(0, oy - h / 2, 0, oy + h / 2, [(0, '#b3a493', 1), (1, '#857565', 1)])); ctx.fill_preserve(); _outline(ctx, 2.5)
    if fire > 0:
        for k in range(5):
            fl = 1 + 0.25 * math.sin(t * 12 + k * 2)
            fx = (k - 2) * 22
            ctx.move_to(fx - 16, -116); ctx.curve_to(fx - 14, -150 * fl, fx + 4, -170 * fl, fx, -190 * fl); ctx.curve_to(fx + 10, -160 * fl, fx + 16, -140, fx + 16, -116); ctx.close_path()
            ctx.set_source_rgba(1, 0.55 + 0.25 * (k % 2), 0.15, 0.85 * fire); ctx.fill()
        v = seeded(40, 3 if smoke == 'up' else 7)
        for i in range(10):
            a, b, c = v[i * 3:i * 3 + 3]
            u = (t * 0.25 + a) % 1.0
            if smoke == 'up': px, py = 10 * math.sin(u * 6 + i), -190 - u * 700
            else: px, py = u * 420 * (1 if i % 2 else 0.7), -170 - u * 160 + 30 * math.sin(u * 5)
            col = '#e8e4dc' if smoke == 'up' else '#8a8a8a'
            ctx.set_source(rg(px, py, 0, 40 + 60 * u, [(0, col, 0.5 * (1 - u) * fire), (1, col, 0)])); ctx.arc(px, py, 40 + 60 * u, 0, 2 * PI); ctx.fill()
    ctx.restore()
    if accepted > 0:
        ctx.set_operator(cairo.OPERATOR_ADD)
        ctx.set_source(lg(x, 0, x, y, [(0, '#fff3c4', 0.0), (0.5, '#fff3c4', 0.35 * accepted), (1, '#ffd877', 0.5 * accepted)]))
        ctx.move_to(x - 90 * s, 0); ctx.line_to(x + 90 * s, 0); ctx.line_to(x + 160 * s, y); ctx.line_to(x - 160 * s, y); ctx.close_path(); ctx.fill()
        glow(ctx, x, y - 120 * s, 200 * s, '#ffe39a', 0.5 * accepted)
        ctx.set_operator(cairo.OPERATOR_OVER)

def basket(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for (fx, fy, r, c) in [(-30, -30, 18, '#f39c34'), (0, -38, 20, '#d2558a'), (28, -30, 18, '#8aa83a'), (-12, -52, 15, '#f39c34'), (16, -54, 15, '#e8c25a')]:
        ctx.arc(fx, fy, r, 0, 2 * PI); ctx.set_source_rgba(*hx(c)); ctx.fill()
    ctx.move_to(-60, -24); ctx.line_to(60, -24); ctx.line_to(46, 30); ctx.line_to(-46, 30); ctx.close_path()
    ctx.set_source(lg(0, -24, 0, 30, [(0, '#c9a06a', 1), (1, '#9a7040', 1)])); ctx.fill_preserve(); _outline(ctx, 2.5)
    ctx.set_line_width(3); ctx.set_source_rgba(*hx('#7a5232', 0.7))
    for k in range(4): ctx.move_to(-56 + k * 4, -10 + k * 12); ctx.line_to(56 - k * 4, -10 + k * 12); ctx.stroke()
    ctx.restore()

def shadow_beast(ctx, x, y, t, a=1.0, push=0.0):
    """« Le péché se couche à la porte » : une ombre fumeuse tapie au sol (sans visage), que la lumière repousse."""
    if a <= 0: return
    v = seeded(60, 9)
    for i in range(16):
        p, q, c = v[i * 3:i * 3 + 3]
        px = x + (p - 0.5) * 260 + 40 * push + 10 * math.sin(t * 2 + i); py = y - q * 90 + 6 * math.sin(t * 3 + i)
        r = 40 + 40 * c
        ctx.set_source(rg(px, py, 0, r, [(0, '#1a1428', 0.55 * a * (1 - push)), (1, '#1a1428', 0)])); ctx.arc(px, py, r, 0, 2 * PI); ctx.fill()

def hill_scene(ctx, t, cam=0.0, sky=None, dark=0.0):
    """Colline de Noé : ciel, collines lointaines, prairie (coordonnées monde)."""
    ctx.save(); ctx.translate(-cam, 0)
    if sky: sky(ctx)
    else: sky_fill(ctx, 980, ('#5aa0dc', '#b8dcf0', '#fff0d0'))
    if dark > 0: rect(ctx, -400, -900, 3200, 3000, lg(0, 0, 0, 980, [(0, '#3a3a4a', dark), (1, '#8a8478', dark)]))
    clouds(ctx, [(200, 470, 0.7, 6), (900, 540, 0.6, 5), (1500, 500, 0.7, 6)], t, a=0.9 * (1 - 0.5 * dark))
    far_hills(ctx, dy=40, col='#9aa890')
    ctx.set_source(lg(0, 930, 0, 1100, [(0, '#8ac070', 1), (1, '#68a858', 1)]))
    ctx.move_to(-400, H); ctx.line_to(-400, 960)
    x = -400
    while x <= 2800: ctx.line_to(x, 960 + 18 * math.sin(x / 300)); x += 40
    ctx.line_to(2800, H); ctx.close_path(); ctx.fill()
    rect(ctx, -400, 1070, 3200, H, lg(0, 1070, 0, H, [(0, '#6cb85a', 1), (1, '#3a7a40', 1)]))
    ctx.restore()

def town(ctx, t, dark=1.0):
    """Une ville des hommes, grise et triste (Genèse 6.5, 6.11 : méchanceté, violence) — sans scène violente."""
    v = seeded(120, 81)
    for i in range(22):
        a, b, c, e = v[i * 4:i * 4 + 4]
        x = 40 + a * 1000; y = 950 + b * 90; w = 70 + 60 * c; h = 60 + 60 * e
        ctx.set_source_rgba(*hx(['#8a7a6a', '#7a6a5a', '#9a8a7a'][i % 3])); ctx.rectangle(x - w / 2, y - h, w, h); ctx.fill()
        ctx.set_source_rgba(*hx('#4a3a2a')); ctx.rectangle(x - 8, y - 24, 16, 24); ctx.fill()
        if i % 3 == 0:   # fumée grise
            u = (t * 0.2 + a) % 1.0
            ctx.set_source(rg(x, y - h - u * 200, 0, 40 + 40 * u, [(0, '#6a6a6a', 0.4 * (1 - u)), (1, '#6a6a6a', 0)])); ctx.arc(x, y - h - u * 200, 40 + 40 * u, 0, 2 * PI); ctx.fill()

def blueprint(ctx, x, y, s, t, u_out=1.0, u_cells=0.0, u_pitch=0.0, a=1.0):
    """Plan lumineux de l'arche qui se dessine dans le ciel."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_line_width(5); ctx.set_source_rgba(1, 0.92, 0.6, 0.9 * a); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    L, Hh = 450, 300
    n = int(60 * u_out)
    pts = [(-L - 60, -Hh + 40), (-L + 140, 0), (L - 140, 0), (L + 60, -Hh + 40), (-L - 60, -Hh + 40)]
    tot = len(pts) - 1
    seg = u_out * tot
    ctx.move_to(*pts[0])
    for k in range(tot):
        if seg <= 0: break
        f = min(1.0, seg); x0, y0 = pts[k]; x1, y1 = pts[k + 1]
        ctx.line_to(x0 + (x1 - x0) * f, y0 + (y1 - y0) * f); seg -= 1
    ctx.stroke()
    if u_cells > 0:
        ctx.set_line_width(3); ctx.set_source_rgba(1, 0.92, 0.6, 0.7 * a * u_cells)
        for k in range(1, 7):
            xx = -L + 60 + k * (2 * L - 120) / 7; ctx.move_to(xx, -Hh + 40); ctx.line_to(xx, -10); ctx.stroke()
        for k in range(1, 3):
            yy = -Hh + 40 + k * (Hh - 40) / 3; ctx.move_to(-L + 40, yy); ctx.line_to(L - 40, yy); ctx.stroke()
    if u_pitch > 0:
        ctx.move_to(-L - 60, -Hh + 40); ctx.line_to(-L + 140, 0); ctx.line_to(L - 140, 0); ctx.line_to(L + 60, -Hh + 40); ctx.close_path()
        ctx.set_source_rgba(0.16, 0.11, 0.06, 0.6 * a * u_pitch); ctx.fill()
    ctx.restore()

def golden_thread(ctx, t, x0, y0, x1, y1, u, a=1.0, width=6):
    """Le fil doré de l'alliance (sans source visible) qui descend du ciel."""
    if u <= 0 or a <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    pts = []
    for k in range(41):
        f = k / 40 * u
        pts.append((lerp(x0, x1, f) + 40 * math.sin(f * 8 + t * 1.5) * (1 - f), lerp(y0, y1, f)))
    for wdt, al in [(width * 5, 0.12), (width * 2.5, 0.3), (width, 0.95)]:
        ctx.set_line_width(wdt); ctx.set_source_rgba(1, 0.86, 0.45, al * a); ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.stroke()
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, pts[-1][0], pts[-1][1], 60, '#ffe39a', 0.6 * a); ctx.set_operator(cairo.OPERATOR_OVER)

def hammer_pose(t, k=0.0):
    h = math.sin(t * 6 + k)
    return (-0.16, 0.12, 2.0 + 0.5 * h, 0.6 + 0.4 * h)

def family_row(ctx, t, show, s=0.32, y=760, xs=(120, 240, 360, 480, 600, 720, 840, 960), emotion='joie'):
    """Les huit : Noé, sa femme, Sem, Cham, Japhet et leurs femmes. show[k] (0..1) : apparition."""
    who = [('noe',), ('femme',), ('fils', 'sem'), ('fils', 'cham'), ('fils', 'japhet'), ('bf', 0), ('bf', 1), ('bf', 2)]
    for k, w in enumerate(who):
        u = back(show[k]) if k < len(show) else 1.0
        if u <= 0: continue
        x = xs[k]; yy = y + 40 * (1 - u)
        ctx.push_group()
        f = 1 if x < 540 else -1
        if w[0] == 'noe': draw_noe(ctx, x, yy, s, t, facing=f, emotion=emotion, ph=k * 0.3)
        elif w[0] == 'femme': draw_femme_noe(ctx, x, yy, s, t, facing=f, emotion=emotion, ph=k * 0.3)
        elif w[0] == 'fils': draw_fils_noe(ctx, w[1], x, yy, s, t, facing=f, emotion=emotion, ph=k * 0.3)
        else: draw_belle_fille(ctx, w[1], x, yy, s, t, facing=f, emotion=emotion, ph=k * 0.3)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(clamp(show[k] * 3) if k < len(show) else 1.0)

def storm_sky(ctx, k=1.0):
    rect(ctx, -400, -900, 3200, 3000, lg(0, 0, 0, 1000, [(0, '#1e2234', k), (0.6, '#3a4256', k), (1, '#5a6272', k)]))

def rain(ctx, t, a=1.0, n=160, seed=7, slant=0.25, region=(0, 0, W, 1200)):
    if a <= 0: return
    x0, y0, x1, y1 = region; v = seeded(n * 3, seed)
    ctx.set_line_width(3); ctx.set_source_rgba(0.8, 0.88, 1, 0.45 * a); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        p, q, c = v[i * 3:i * 3 + 3]
        sp = 1500 + 600 * c; L = 40 + 30 * c
        y = y0 + ((q * (y1 - y0)) + t * sp) % (y1 - y0); x = x0 + (p * (x1 - x0) - (y - y0) * slant) % (x1 - x0)
        ctx.move_to(x, y); ctx.line_to(x - L * slant, y + L); ctx.stroke()

def lightning(ctx, t, t0, x=300):
    u = (t - t0)
    if not (0 <= u < 0.35): return
    ctx.set_source_rgba(1, 1, 1, 0.35 * (1 - u / 0.35)); ctx.paint()
    ctx.set_line_width(6); ctx.set_source_rgba(1, 1, 0.9, 0.9 * (1 - u / 0.35))
    pts = [(x, 380), (x - 30, 460), (x + 20, 520), (x - 20, 620), (x + 10, 700)]
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.stroke()

def flood_sea(ctx, t, level, cam=0.0, k=1.0):
    """Les eaux du déluge, de niveau `level` (y de la surface)."""
    sea(ctx, level, -100 + cam, W + 100 + cam, t, deep='#16304a', top='#3a6a8a', crest='#bcd8e8', amp=12)

def floating_ark(ctx, t, x, y, s, door=0.0, faces=0, wave=0.0, em='calme'):
    """L'arche qui flotte ; faces = 1 (Noé) ou 2 (Noé et sa femme) à une grande fenêtre éclairée."""
    ctx.save(); ctx.translate(x, y + 8 * math.sin(t * 1.2)); ctx.rotate(0.03 * math.sin(t * 0.9))
    draw_arche(ctx, 0, 0, s, t, door=door)
    if faces:
        ctx.save(); ctx.scale(s, s)
        rr(ctx, -133, -500, 267, 123, 16); ctx.set_source_rgba(*hx('#2a1c10')); ctx.fill_preserve(); ctx.save(); ctx.clip()
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 0, -440, 160, '#ffd877', 0.4); ctx.set_operator(cairo.OPERATOR_OVER)
        if faces > 1: draw_femme_noe(ctx, 62, -428, 0.29, t, facing=-1, emotion=em, look=(0.3, 0.2), ph=0.7)
        draw_noe(ctx, -50 if faces > 1 else 0, -433, 0.32, t, facing=1, emotion=em, look=(0.0, 0.2), pose=blend_pose('down', 'wave_out', wave))
        ctx.restore()
        rr(ctx, -133, -500, 267, 123, 16); ctx.set_line_width(8); ctx.set_source_rgba(*hx('#6a4220')); ctx.stroke()
        ctx.restore()
    ctx.restore()

def mountains(ctx, t, base=1050, cols=('#7a7a8a', '#5a5a6a')):
    for (x, h, w) in [(120, 420, 260), (420, 560, 320), (760, 480, 300), (1000, 380, 240)]:
        ctx.move_to(x - w, base); ctx.line_to(x, base - h); ctx.line_to(x + w, base); ctx.close_path()
        ctx.set_source(lg(0, base - h, 0, base, [(0, cols[0], 1), (1, cols[1], 1)])); ctx.fill()
        ctx.move_to(x - w * 0.22, base - h * 0.78); ctx.line_to(x, base - h); ctx.line_to(x + w * 0.22, base - h * 0.78); ctx.close_path()
        ctx.set_source_rgba(0.95, 0.96, 1, 0.9); ctx.fill()

def fountains(ctx, t, u):
    if u <= 0: return
    for k, x in enumerate([150, 420, 700, 950]):
        h = 260 * ease(u) * (0.8 + 0.2 * math.sin(t * 6 + k))
        for i in range(14):
            ph = (t * 1.5 + i / 14) % 1.0
            ang = -PI / 2 + (i - 6.5) * 0.06
            px = x + math.cos(ang) * h * ph * 0.5; py = 1050 - math.sin(-ang) * h * ph + 300 * ph * ph * 0.3
            ctx.set_source_rgba(0.75, 0.88, 1, 0.8 * (1 - ph)); ctx.arc(px, py, 9 - 4 * ph, 0, 2 * PI); ctx.fill()

# ================================================================ épisode 13 (Genèse 11.1-9) : décors et aides
from characters import _human

def hexmix(a, b, u):
    c = mixc(a, b, clamp(u)); return '#%02x%02x%02x' % tuple(int(round(v * 255)) for v in c[:3])

SKY_DAY = ('#5fb3e8', '#b9e0f2', '#ffe7bf')
SKY_DUSK = ('#2b3678', '#b86a8c', '#ffb98a')
SKY_NIGHT = ('#080d2a', '#18265a', '#34457a')
INKB = '#4a2c18'

def TN(c, dusk=0.0, night=0.0):
    """Teinte une couleur selon le soir / la nuit."""
    return hexmix(hexmix(c, '#7b5a86', dusk * 0.5), '#1b2142', night * 0.78)

def sky_s(ctx, dusk=0.0, night=0.0):
    cols = [hexmix(hexmix(d0, d1, dusk), d2, night) for d0, d1, d2 in zip(SKY_DAY, SKY_DUSK, SKY_NIGHT)]
    rect(ctx, -400, -2600, 3200, 5400, lg(0, -1100, 0, 1010, [(0, cols[0], 1), (0.55, cols[1], 1), (1, cols[2], 1)]))

def cloud_blob(ctx, x, y, s, a=1.0, col=(1, 1, 1), shade=(0.78, 0.88, 0.95)):
    for (ox, oy, r) in [(-60, 10, 46), (0, -12, 62), (64, 6, 50), (120, 16, 36), (-110, 20, 30)]:
        ctx.set_source_rgba(col[0], col[1], col[2], 0.92 * a)
        ellipse_path(ctx, x + ox * s, y + oy * s, r * s * 1.15, r * s * 0.8); ctx.fill()
    ctx.set_source_rgba(shade[0], shade[1], shade[2], 0.5 * a)
    ellipse_path(ctx, x + 20 * s, y + 34 * s, 150 * s, 20 * s); ctx.fill()

def cumulus(ctx, x, y, s, a=1.0, tint=0.0, t=0.0, ph=0.0):
    """Un gros nuage rond (deux tons) ; tint 0 = jour, 1 = soir rosé."""
    top = hexmix('#ffffff', '#ffd9d0', tint); low = hexmix('#cfe0ee', '#b7a0c4', tint)
    pf = [(-150, 18, 62), (-85, -8, 80), (0, -30, 96), (88, -6, 78), (150, 20, 60), (40, 22, 70), (-60, 24, 66)]
    dx = 8 * math.sin(t * 0.3 + ph)
    for (ox, oy, r) in pf:
        ctx.arc(x + (ox + dx) * s, y + (oy + 18) * s, r * s, 0, 2 * PI); ctx.set_source_rgba(*hx(low, 0.96 * a)); ctx.fill()
    for (ox, oy, r) in pf:
        ctx.arc(x + (ox + dx) * s, y + oy * s, r * s, 0, 2 * PI); ctx.set_source_rgba(*hx(top, 0.97 * a)); ctx.fill()

# ---------------------------------------------------------------- palmiers, roseaux, maisons
def palm(ctx, x, y, s, t, ph=0.0, lean=0.12, dusk=0.0, night=0.0):
    sw = math.sin(t * 1.1 + ph) * 0.05
    tx, ty = x + lean * 330 * s, y - 330 * s
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*hx(TN('#7a5a38', dusk, night))); ctx.set_line_width(24 * s)
    ctx.move_to(x, y); ctx.curve_to(x + 14 * s, y - 120 * s, tx - 22 * s, y - 230 * s, tx, ty); ctx.stroke()
    ctx.set_source_rgba(*hx(TN('#5a3e22', dusk, night), 0.5)); ctx.set_line_width(3 * s)
    for k in range(1, 12):
        f = k / 12.0; bx = lerp(x, tx, f * f * 0.9 + f * 0.1); by = lerp(y, ty, f)
        ctx.move_to(bx - 11 * s, by); ctx.line_to(bx + 11 * s, by - 3 * s); ctx.stroke()
    for k in range(9):
        ang = -PI + 0.18 + k * (PI - 0.36) / 8 + sw
        L = (150 + 22 * math.sin(k * 2.1)) * s
        ex, ey = tx + math.cos(ang) * L, ty + math.sin(ang) * L * 0.55 + 70 * s * abs(math.cos(ang))
        mx, my = tx + math.cos(ang) * L * 0.5, ty + math.sin(ang) * L * 0.9 - 30 * s
        ctx.set_source_rgba(*hx(TN('#3f8f4a' if k % 2 else '#4fa456', dusk, night))); ctx.set_line_width(13 * s)
        ctx.move_to(tx, ty); ctx.curve_to(mx, my, mx + (ex - mx) * 0.5, my + (ey - my) * 0.4, ex, ey); ctx.stroke()
    ctx.set_source_rgba(*hx(TN('#d9b560', dusk, night)))
    for (ox, oy) in ((-10, 12), (10, 14), (0, 22)):
        ctx.arc(tx + ox * s, ty + oy * s, 9 * s, 0, 2 * PI); ctx.fill()

def reeds(ctx, x, y, s, t, ph=0.0, n=7, dusk=0.0, night=0.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        sw = math.sin(t * 1.4 + ph + k) * 6 * s; hh = (70 + 40 * ((k * 37) % 5) / 4.0) * s; dx = (k - n / 2.0) * 9 * s
        ctx.set_source_rgba(*hx(TN('#5a9a4a' if k % 2 else '#7ab45a', dusk, night))); ctx.set_line_width(4.5 * s)
        ctx.move_to(x + dx, y); ctx.curve_to(x + dx, y - hh * 0.5, x + dx + sw, y - hh * 0.8, x + dx + sw * 1.4, y - hh); ctx.stroke()
        if k % 3 == 0:
            ctx.set_source_rgba(*hx(TN('#8a5a30', dusk, night))); ellipse_path(ctx, x + dx + sw * 1.4, y - hh - 8 * s, 4 * s, 11 * s); ctx.fill()

def dry_tufts(ctx, xs, ys, t, dusk=0.0, night=0.0, s=1.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, (x, y) in enumerate(zip(xs, ys)):
        sway = math.sin(t * 1.5 + i) * 3 * s
        ctx.set_line_width(3.5 * s); ctx.set_source_rgba(*hx(TN('#a89a52' if i % 2 else '#8f9a4a', dusk, night), 0.9))
        for k in range(-2, 3):
            ctx.move_to(x + k * 6 * s, y); ctx.curve_to(x + k * 8 * s, y - 16 * s, x + k * 10 * s + sway, y - 26 * s, x + k * 12 * s + sway, y - 34 * s + abs(k) * 4 * s); ctx.stroke()

def house(ctx, x, y, w, h, t=0.0, dusk=0.0, night=0.0, col=('#e2b57c', '#c58f58'), lit=0.0, door=True, ph=0.0):
    """Maison de briques (toit plat) ; (x, y) = milieu du bas."""
    x0 = x - w / 2
    ctx.set_source(lg(x0, 0, x0 + w, 0, [(0, TN(col[0], dusk, night), 1), (1, TN(col[1], dusk, night), 1)]))
    ctx.rectangle(x0, y - h, w, h); ctx.fill()
    ctx.set_source_rgba(*hx(TN('#f2cf9a', dusk, night)))
    ctx.move_to(x0 - 4, y - h); ctx.line_to(x0 + w + 4, y - h); ctx.line_to(x0 + w - 8, y - h - 10); ctx.line_to(x0 + 8, y - h - 10); ctx.close_path(); ctx.fill()
    ctx.set_line_width(1.2); ctx.set_source_rgba(*hx(INKB, 0.22))
    for k in range(1, int(h / 14)):
        ctx.move_to(x0, y - k * 14); ctx.line_to(x0 + w, y - k * 14)
    ctx.stroke()
    if door:
        dw = min(w * 0.3, 34); dh = min(h * 0.62, 56)
        ctx.set_source_rgba(*hx(TN('#3b2416', dusk, night)))
        ctx.move_to(x - dw / 2, y); ctx.line_to(x - dw / 2, y - dh + dw / 2); ctx.arc(x, y - dh + dw / 2, dw / 2, PI, 0); ctx.line_to(x + dw / 2, y); ctx.close_path(); ctx.fill()
        if lit > 0:
            ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, y - dh * 0.4, dw * 1.2, '#ffcf70', 0.7 * lit); ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.set_source_rgba(*hx(INKB, 0.5)); ctx.set_line_width(2.5); ctx.rectangle(x0, y - h, w, h); ctx.stroke()

def city(ctx, t, x0, x1, y, seed=4, dusk=0.0, night=0.0, scale=1.0, lit=0.0, smoke=True, show=1.0):
    """Une rangée de maisons (la ville)."""
    v = seeded(60, seed); x = x0; k = 0
    while x < x1:
        w = (62 + 50 * v[k % 60]) * scale; h = (50 + 62 * v[(k + 17) % 60]) * scale
        if True:
            house(ctx, x + w / 2, y + 6 * math.sin(k * 1.9) * scale, w, h, t, dusk, night, col=[('#e2b57c', '#c58f58'), ('#dba46c', '#bd8450'), ('#ebc690', '#cf9d66')][k % 3], lit=lit, ph=k)
            if smoke and k % 3 == 1:
                u = (t * 0.18 + v[(k + 5) % 60]) % 1.0
                ctx.set_source(rg(x + w / 2, y - h - u * 120 * scale, 0, (22 + 22 * u) * scale, [(0, '#e6e0d8', 0.4 * (1 - u)), (1, '#e6e0d8', 0)]))
                ctx.arc(x + w / 2, y - h - u * 120 * scale, (22 + 22 * u) * scale, 0, 2 * PI); ctx.fill()
        x += w + (10 + 22 * v[(k + 31) % 60]) * scale; k += 1

# ---------------------------------------------------------------- la plaine de Schinear
HILLS_FAR_X = [(-200, 900), (60, 850), (300, 885), (560, 835), (820, 880), (1100, 840), (1400, 885), (1700, 855), (1900, 905)]

def plain(ctx, t, cam=0.0, camy=0.0, dusk=0.0, night=0.0, cl=0.9, gy=1060, river=True, palms=(), clouds_hi=False, sun_at=None):
    """Plaine plate au pays de Schinear : ciel, collines basses, dunes, fleuve, sable (coordonnées monde ; cam = panoramique ;
    les plans éloignés bougent moins vite). camy > 0 : on regarde plus haut."""
    ctx.save(); ctx.translate(0, camy)
    sky_s(ctx, dusk, night)
    if night > 0: stars_field(ctx, t, 90, 13, (0, -1100, W, 760), a=night, rmin=2, rmax=6)
    if cl > 0:
        items = [(60, 470, 0.8, 7), (700, 600, 0.6, 5), (1180, 520, 0.7, 6)]
        if clouds_hi: items += [(200, -80, 1.1, 5), (820, -330, 1.0, 6), (330, -560, 1.2, 4), (900, -820, 1.0, 5)]
        clouds(ctx, items, t, a=cl * (1 - 0.75 * night), dx=-cam * 0.1)
    if sun_at is not None:
        sx, sy, sr = sun_at
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, sx - cam * 0.05, sy, sr * 5, '#ffd27a', 0.55); ctx.set_operator(cairo.OPERATOR_OVER)
        sun(ctx, sx - cam * 0.05, sy, sr, t, 1.0)
    ctx.save(); ctx.translate(-cam * 0.3, 0)
    ctx.set_source(lg(0, 820 + 40, 0, 960 + 40, [(0, TN('#cdbb98', dusk, night), 1), (1, TN('#e4d3ac', dusk, night), 1)]))
    ctx.move_to(-200, 990)
    for i in range(len(HILLS_FAR_X) - 1):
        (xa, ya), (xb, yb_) = HILLS_FAR_X[i], HILLS_FAR_X[i + 1]
        mx = (xa + xb) / 2; ctx.curve_to(mx, ya + 40, mx, yb_ + 40, xb, yb_ + 40)
    ctx.line_to(1900, 990); ctx.close_path(); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(-cam * 0.6, 0)
    ctx.set_source(lg(0, gy - 110, 0, gy + 10, [(0, TN('#e8d6aa', dusk, night), 1), (1, TN('#dfc895', dusk, night), 1)]))
    ctx.move_to(-600, H); ctx.line_to(-600, gy - 50); x = -600
    while x <= 3200: ctx.line_to(x, gy - 62 + 24 * math.sin(x / 390 + 0.8) + 10 * math.sin(x / 140)); x += 40
    ctx.line_to(3200, H); ctx.close_path(); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(-cam, 0)
    if river:
        ry = gy - 66
        ctx.set_source(lg(0, ry - 8, 0, ry + 30, [(0, TN('#8fd0de', dusk, night), 1), (1, TN('#5fa9bf', dusk, night), 1)]))
        ctx.move_to(-600, ry - 6); x = -600
        while x <= 3200: ctx.line_to(x, ry - 6 + 6 * math.sin(x / 260)); x += 40
        x = 3200
        while x >= -600: ctx.line_to(x, ry + 26 + 6 * math.sin(x / 210 + 1.3)); x -= 40
        ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.35 * (1 - 0.7 * night)); ctx.set_line_width(2.4)
        for k in range(14):
            xs = (k * 230 + t * 16) % 3600 - 600; yy = ry + 4 + (k % 3) * 8
            ctx.move_to(xs, yy); ctx.line_to(xs + 60, yy); ctx.stroke()
    rect(ctx, -600, gy + 44, 3800, H - gy, lg(0, gy + 44, 0, H, [(0, TN('#dcc08a', dusk, night), 1), (0.4, TN('#cdab72', dusk, night), 1), (1, TN('#b58c56', dusk, night), 1)]))
    for k in range(9): reeds(ctx, -200 + k * 410 + 60 * math.sin(k * 3.1), gy + 46 + 4 * math.sin(k), 0.85, t, ph=k, dusk=dusk, night=night)
    for (px, py, ps) in palms: palm(ctx, px, py, ps, t, ph=px * 0.01, dusk=dusk, night=night)
    dry_tufts(ctx, [-300 + i * 150 for i in range(26)], [gy + 70 + 22 * math.sin(i * 1.7) for i in range(26)], t, dusk, night)
    ctx.restore()
    ctx.restore()

def dune(ctx, y, col, t=0.0, amp=16, wl=330, ph=0.0, cam=0.0, x0=-500, x1=2800):
    """Dune de premier plan : cache le bas des personnages (plans taille)."""
    ctx.save(); ctx.translate(-cam, 0)
    ctx.move_to(x0, H + 20); ctx.line_to(x0, y); x = x0
    while x <= x1: ctx.line_to(x, y + amp * math.sin(x / wl + ph) + 0.5 * amp * math.sin(x / (wl * 0.37) + ph * 2)); x += 30
    ctx.line_to(x1, H + 20); ctx.close_path()
    ctx.set_source(lg(0, y - amp, 0, y + 160, [(0, col[0], 1), (1, col[1], 1)])); ctx.fill()
    ctx.restore()

# ---------------------------------------------------------------- briques, mur, four, bitume
def brick(ctx, x, y, w=46, h=22, rot=0.0, fired=1.0, a=1.0):
    """Une brique (x, y = centre) : argile crue (beige) -> cuite (rouge brique)."""
    c0 = hexmix('#d8b684', '#d2653a', fired); c1 = hexmix('#bf9462', '#a8452a', fired)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rr(ctx, -w / 2, -h / 2, w, h, 4)
    ctx.set_source(lg(0, -h / 2, 0, h / 2, [(0, c0, a), (1, c1, a)])); ctx.fill_preserve()
    ctx.set_source_rgba(*hx(INKB, 0.75 * a)); ctx.set_line_width(2.2); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.22 * a); ctx.rectangle(-w / 2 + 5, -h / 2 + 3, w - 10, 3); ctx.fill()
    ctx.restore()

def cell_col(xx, r): return hexmix('#dd7a4a', '#c8602f', ((int(round(xx)) * 7 + r * 13) % 10) / 10.0)

def draw_cell(ctx, xx, yy, bw, row_h, r, a=1.0, dusk=0.0, night=0.0):
    col0 = cell_col(xx, r)
    ctx.rectangle(xx + 2, yy + 2, bw - 4, row_h - 4)
    ctx.set_source(lg(0, yy, 0, yy + row_h, [(0, TN(col0, dusk, night), a), (1, TN(hexmix(col0, '#8a3a1c', 0.5), dusk, night), a)])); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.16 * a); ctx.rectangle(xx + 6, yy + 4, bw - 12, 3); ctx.fill()

def wall(ctx, x0, x1, ytop, ybot, rows_done=1.0, row_h=34, bw=78, bit=None, dusk=0.0, night=0.0):
    """Mur de briques vu de face ; les rangées sont comptées depuis le bas ; bit = indice de la première rangée posée sur du bitume noir."""
    n = int((ybot - ytop) / row_h)
    ctx.save(); ctx.rectangle(x0, ytop - 6, x1 - x0, ybot - ytop + 6); ctx.clip()
    ctx.set_source_rgba(*hx('#8a3a1c')); ctx.rectangle(x0, ytop, x1 - x0, ybot - ytop); ctx.fill()
    for r in range(n):
        yy = ybot - (r + 1) * row_h
        if r >= rows_done: break
        off = (bw / 2) if r % 2 else 0
        xx = x0 - off
        while xx < x1:
            draw_cell(ctx, xx, yy, bw, row_h, r, 1.0, dusk, night); xx += bw
        if bit is not None and r >= bit:
            ctx.set_source_rgba(*hx('#1b1612', 0.95)); ctx.rectangle(x0, yy + row_h - 3, x1 - x0, 5); ctx.fill()
            ctx.set_source_rgba(1, 1, 1, 0.22); ctx.rectangle(x0, yy + row_h - 2, x1 - x0, 1.6); ctx.fill()
    ctx.restore()

def cascade(ctx, t, tc, r, ybot, row_h, bw, x0, x1, step=0.05, fall=0.38):
    """Une rangée de briques qui tombent l'une après l'autre (de gauche à droite) ; renvoie l'instant où elles sont toutes posées."""
    off = (bw / 2) if r % 2 else 0; xx = x0 - off; i = 0; yy = ybot - (r + 1) * row_h
    ctx.save(); ctx.rectangle(x0, yy - 400, x1 - x0, 400 + row_h); ctx.clip()
    while xx < x1:
        u = (t - (tc + step * i)) / fall
        if u > 0:
            dy = -260 * (1 - clamp(u)) ** 2
            draw_cell(ctx, xx, yy + dy, bw, row_h, r, clamp(u * 4))
        xx += bw; i += 1
    ctx.restore()
    return tc + step * i + fall

def kiln(ctx, x, y, s, t, fire=1.0, smoke=1.0, dusk=0.0, night=0.0):
    """Four à briques : dôme d'argile, bouche voûtée, flammes ; (x, y) = milieu du bas."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-170, 0); ctx.curve_to(-170, -250, 170, -250, 170, 0); ctx.close_path()
    ctx.set_source(lg(-170, 0, 170, 0, [(0, TN('#c98d5a', dusk, night), 1), (0.6, TN('#b0703f', dusk, night), 1), (1, TN('#8a5230', dusk, night), 1)])); ctx.fill_preserve()
    ctx.set_source_rgba(*hx(INKB, 0.8)); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(*hx(INKB, 0.18)); ctx.set_line_width(2.5)
    for r in range(1, 6):
        yy = -r * 36; hw = 170 * math.sqrt(max(0.0, 1 - (r * 36 / 188.0) ** 2))
        ctx.move_to(-hw, yy); ctx.line_to(hw, yy)
    ctx.stroke()
    ctx.move_to(-62, 0); ctx.line_to(-62, -70); ctx.arc(0, -70, 62, PI, 0); ctx.line_to(62, 0); ctx.close_path()
    ctx.set_source(lg(0, -130, 0, 0, [(0, '#2a1208', 1), (1, '#4a1c08', 1)])); ctx.fill()
    if fire > 0:
        ctx.save(); ctx.move_to(-62, 0); ctx.line_to(-62, -70); ctx.arc(0, -70, 62, PI, 0); ctx.line_to(62, 0); ctx.close_path(); ctx.clip()
        for k in range(7):
            fx = -44 + k * 15; hh = (60 + 38 * math.sin(t * 9 + k * 2.3) + 18 * math.sin(t * 5 + k)) * fire
            ctx.move_to(fx - 16, 6); ctx.curve_to(fx - 14, -hh * 0.5, fx + 4, -hh * 0.7, fx + 2, -hh); ctx.curve_to(fx + 14, -hh * 0.6, fx + 20, -hh * 0.3, fx + 16, 6); ctx.close_path()
            ctx.set_source(lg(0, 6, 0, -hh, [(0, '#ffe36a', 0.95 * fire), (0.5, '#ff9a2a', 0.95 * fire), (1, '#e0481a', 0.85 * fire)])); ctx.fill()
        ctx.restore()
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 0, -50, 230, '#ff8a2a', 0.5 * fire * (0.85 + 0.15 * math.sin(t * 11))); ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.restore()
    if smoke > 0:
        for k in range(5):
            u = (t * 0.22 + k / 5.0) % 1.0; sx = x + (math.sin(u * 6 + k) * 26 + u * 40) * s; sy = y - (230 + u * 360) * s; r = (24 + 56 * u) * s
            ctx.set_source(rg(sx, sy, 0, r, [(0, '#5a5048', 0.42 * (1 - u) * smoke), (1, '#5a5048', 0)])); ctx.arc(sx, sy, r, 0, 2 * PI); ctx.fill()

def clay_pit(ctx, x, y, w, t, dusk=0.0, night=0.0, a=1.0):
    """Fosse d'argile humide (mare brune), reflets ; (x, y) = centre."""
    ellipse_path(ctx, x, y + 6, w / 2 + 10, w * 0.17 + 8); ctx.set_source_rgba(*hx(TN('#8a6a44', dusk, night), a)); ctx.fill()
    ellipse_path(ctx, x, y, w / 2, w * 0.17)
    ctx.set_source(lg(0, y - w * 0.17, 0, y + w * 0.17, [(0, TN('#a8784a', dusk, night), a), (1, TN('#7e5434', dusk, night), a)])); ctx.fill_preserve()
    ctx.set_source_rgba(*hx(INKB, 0.5 * a)); ctx.set_line_width(3); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.28 * a)
    for k in range(4):
        ellipse_path(ctx, x - w * 0.2 + k * w * 0.13 + 6 * math.sin(t * 1.5 + k), y - 6 + (k % 2) * 10, 14, 3.4); ctx.fill()

def bitumen_pot(ctx, x, y, s, t, steam=1.0, dusk=0.0, night=0.0):
    """Marmite de bitume noir qui bout ; (x, y) = milieu du bas."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-70, -20); ctx.curve_to(-92, -100, -64, -140, -52, -140); ctx.line_to(52, -140); ctx.curve_to(64, -140, 92, -100, 70, -20); ctx.curve_to(60, 4, -60, 4, -70, -20); ctx.close_path()
    ctx.set_source(lg(-90, 0, 90, 0, [(0, TN('#7a5a3c', dusk, night), 1), (0.6, TN('#5a4028', dusk, night), 1), (1, TN('#3a2a1a', dusk, night), 1)])); ctx.fill_preserve()
    ctx.set_source_rgba(*hx(INKB, 0.9)); ctx.set_line_width(5); ctx.stroke()
    ellipse_path(ctx, 0, -138, 56, 14); ctx.set_source_rgba(*hx('#14100c')); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INKB, 0.9)); ctx.set_line_width(4); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.3); ellipse_path(ctx, -18, -141, 18, 3.2, -0.1); ctx.fill()
    for k in range(3):
        u = (t * 0.8 + k / 3.0) % 1.0
        ctx.set_source_rgba(0.1, 0.08, 0.06, 0.95 * (1 - u * 0.4)); ctx.arc(-26 + k * 26, -140 - 6 * math.sin(u * PI), 6 + 9 * math.sin(u * PI), 0, 2 * PI); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.35 * math.sin(u * PI)); ctx.arc(-29 + k * 26, -144 - 6 * math.sin(u * PI), 2.6, 0, 2 * PI); ctx.fill()
    ctx.restore()
    if steam > 0:
        for k in range(4):
            u = (t * 0.3 + k / 4.0) % 1.0; sx = x + (math.sin(u * 5 + k * 2) * 18 - 20 + k * 14) * s; sy = y - (150 + u * 220) * s; r = (16 + 40 * u) * s
            ctx.set_source(rg(sx, sy, 0, r, [(0, '#8a8278', 0.4 * (1 - u) * steam), (1, '#8a8278', 0)])); ctx.arc(sx, sy, r, 0, 2 * PI); ctx.fill()

def trowel(ctx, x, y, s, rot=0.0):
    """Spatule de bois : (x, y) = pointe de la lame ; la lame va vers la gauche, le manche vers le haut."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(-90, -14); ctx.line_to(-90, 6); ctx.close_path(); ctx.set_source_rgba(*hx('#8a8a92')); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INKB, 0.85)); ctx.set_line_width(3); ctx.stroke()
    rr(ctx, -230, -22, 140, 20, 8); ctx.set_source_rgba(*hx('#8a5a32')); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INKB, 0.85)); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

# ---------------------------------------------------------------- le zigurat (la tour)
TW = [690, 585, 490, 405, 325, 255, 190]
TH = 240

def tier_geom(prog=5.3, th=TH, yb=1050):
    """(index, largeur, bas, haut) de chaque étage construit."""
    out = []
    for i in range(int(math.ceil(prog))):
        f = clamp(prog - i); out.append((i, TW[i], yb - i * th, yb - i * th - th * f))
    return out

def arch(ctx, x, y, w, h, col='#3b2416'):
    ctx.move_to(x - w / 2, y); ctx.line_to(x - w / 2, y - h + w / 2); ctx.arc(x, y - h + w / 2, w / 2, PI, 0); ctx.line_to(x + w / 2, y); ctx.close_path()
    ctx.set_source_rgba(*hx(col)); ctx.fill()

def ziggurat(ctx, t, cx, yb, prog=5.3, dusk=0.0, night=0.0, scaf=1.0, th=TH, stair=True, lit=0.0):
    """La tour de briques : étages en gradins (prog = nombre d'étages construits, fractionnaire pour l'étage en cours)."""
    for (i, w, ybot, ytop) in tier_geom(prog, th, yb):
        h = ybot - ytop
        if h <= 1: continue
        x0 = cx - w / 2
        ctx.set_source(lg(x0, 0, x0 + w, 0, [(0, TN('#e6aa6e', dusk, night), 1), (0.55, TN('#cd8a54', dusk, night), 1), (1, TN('#a56a3e', dusk, night), 1)]))
        ctx.rectangle(x0, ytop, w, h); ctx.fill()
        ctx.set_source_rgba(*hx(INKB, 0.2)); ctx.set_line_width(1.5)
        r = 0; yy = ybot - 17
        while yy > ytop + 4:
            ctx.move_to(x0, yy); ctx.line_to(x0 + w, yy)
            xx = x0 + (26 if r % 2 else 0) + 52
            while xx < x0 + w - 6: ctx.move_to(xx, yy); ctx.line_to(xx, yy + 17); xx += 52
            yy -= 17; r += 1
        ctx.stroke()
        ctx.set_source(lg(0, ytop, 0, ybot, [(0, '#000000', 0.0), (1, '#2a1208', 0.30)])); ctx.rectangle(x0, ytop, w, h); ctx.fill()
        ctx.set_source(lg(x0 + w * 0.7, 0, x0 + w, 0, [(0, '#2a1208', 0.0), (1, '#2a1208', 0.28)])); ctx.rectangle(x0 + w * 0.7, ytop, w * 0.3, h); ctx.fill()
        if i < 2:
            for sd in (-1, 1): arch(ctx, cx + sd * w * 0.33, ybot, 62 - 10 * i, 104 - 14 * i, TN('#3b2416', dusk, night))
        else:
            for sd in (-1, 1):
                if h > th * 0.5: ctx.set_source_rgba(*hx(TN('#3b2416', dusk, night))); ctx.rectangle(cx + sd * w * 0.3 - 7, ybot - 150, 14, 44); ctx.fill()
        if lit > 0 and i >= 1 and h > th * 0.5:
            ctx.set_operator(cairo.OPERATOR_ADD)
            for sd in (-1, 1): glow(ctx, cx + sd * w * 0.3, ybot - 128, 30, '#ffcf70', 0.6 * lit)
            ctx.set_operator(cairo.OPERATOR_OVER)
        ctx.set_source_rgba(*hx(INKB, 0.6)); ctx.set_line_width(4.5); ctx.rectangle(x0, ytop, w, h); ctx.stroke()
        if h >= th - 1:   # replat : le dessus de l'étage est visible
            ctx.set_source_rgba(*hx(TN('#f3d19c', dusk, night))); ctx.move_to(x0, ytop); ctx.line_to(x0 + w, ytop); ctx.line_to(x0 + w - 20, ytop - 14); ctx.line_to(x0 + 20, ytop - 14); ctx.close_path(); ctx.fill()
            ctx.set_source_rgba(*hx(INKB, 0.5)); ctx.set_line_width(3); ctx.move_to(x0 + w, ytop); ctx.line_to(x0 + w - 20, ytop - 14); ctx.line_to(x0 + 20, ytop - 14); ctx.line_to(x0, ytop); ctx.stroke()
        if stair:
            ws0 = 92 - 9 * i; ws1 = ws0 - 8
            ctx.move_to(cx - ws0 / 2, ybot); ctx.line_to(cx - ws1 / 2, ytop); ctx.line_to(cx + ws1 / 2, ytop); ctx.line_to(cx + ws0 / 2, ybot); ctx.close_path()
            ctx.set_source(lg(0, ytop, 0, ybot, [(0, TN('#f2d9a8', dusk, night), 1), (1, TN('#dcb67c', dusk, night), 1)])); ctx.fill_preserve()
            ctx.set_source_rgba(*hx(INKB, 0.5)); ctx.set_line_width(2.5); ctx.stroke()
            ctx.set_source_rgba(*hx(INKB, 0.28)); ctx.set_line_width(2)
            yy = ybot - 12
            while yy > ytop + 4:
                f = (ybot - yy) / max(1.0, ybot - ytop); wd = lerp(ws0, ws1, f) / 2
                ctx.move_to(cx - wd, yy); ctx.line_to(cx + wd, yy); yy -= 14
            ctx.stroke()
    if scaf > 0: scaffold(ctx, t, cx, yb, prog, dusk, night, scaf, th)

def scaffold(ctx, t, cx, yb, prog, dusk=0.0, night=0.0, a=1.0, th=TH):
    """Échafaudage de bois autour de l'étage en cours, avec un monte-charge (corde + panier de briques)."""
    i = min(int(prog), len(TW) - 1); f = clamp(prog - i)
    if f <= 0.001 and i > 0: i -= 1; f = 1.0
    w = TW[i]; ybot = yb - i * th; ytop = ybot - th * f; rise = 200 * a
    xl, xr = cx - w / 2 - 20, cx + w / 2 + 20
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*hx(TN('#7a4e2a', dusk, night), 0.95)); ctx.set_line_width(7)
    nx = max(3, int(w / 120)); top_y = ytop - rise
    for k in range(nx + 1):
        px = lerp(xl, xr, k / nx); ctx.move_to(px, ybot); ctx.line_to(px, top_y)
    ctx.stroke()
    ctx.set_line_width(5); yy = ybot - 70
    row = 0
    while yy > top_y:
        ctx.move_to(xl, yy); ctx.line_to(xr, yy)
        for k in range(nx):
            x_a, x_b = lerp(xl, xr, k / nx), lerp(xl, xr, (k + 1) / nx)
            if (k + row) % 2: ctx.move_to(x_a, yy); ctx.line_to(x_b, yy - 70)
            else: ctx.move_to(x_a, yy - 70); ctx.line_to(x_b, yy)
        yy -= 70; row += 1
    ctx.stroke()
    for (py, ww) in ((ytop - 6, w + 40), (ytop - 6 - 130, w + 40)):
        if py > top_y:
            ctx.set_source_rgba(*hx(TN('#b07a44', dusk, night))); ctx.rectangle(cx - ww / 2, py, ww, 9); ctx.fill()
    # monte-charge : poulie en haut, panier qui monte et descend
    px = xr + 34; ptop = top_y - 20
    ctx.set_source_rgba(*hx(TN('#7a4e2a', dusk, night))); ctx.set_line_width(9); ctx.move_to(px, ybot + 6); ctx.line_to(px, ptop); ctx.stroke()
    ctx.set_line_width(7); ctx.move_to(px, ptop); ctx.line_to(px - 56, ptop + 6); ctx.stroke()
    ctx.arc(px - 56, ptop + 12, 9, 0, 2 * PI); ctx.set_source_rgba(*hx('#5a3a20')); ctx.fill()
    per = 9.0; u = (t % per) / per; tri = 1 - abs(2 * u - 1); by = lerp(ybot - 10, ptop + 90, ease(tri))
    ctx.set_source_rgba(*hx('#3a2a18', 0.9)); ctx.set_line_width(2.5); ctx.move_to(px - 56, ptop + 20); ctx.line_to(px - 56, by - 30); ctx.stroke()
    ctx.set_line_width(2.2); ctx.move_to(px - 56 - 22, by); ctx.line_to(px - 56, by - 30); ctx.line_to(px - 56 + 22, by); ctx.stroke()
    ctx.move_to(px - 82, by); ctx.line_to(px - 74, by + 26); ctx.line_to(px - 38, by + 26); ctx.line_to(px - 30, by); ctx.close_path()
    ctx.set_source_rgba(*hx(TN('#a8743f', dusk, night))); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INKB, 0.9)); ctx.set_line_width(3); ctx.stroke()
    for k in range(3): brick(ctx, px - 70 + k * 16, by - 3, 18, 10, 0, 1.0)

def tiny(ctx, x, y, s, t, ph=0.0, facing=1, carry='brick', tun='#c96a3a', skin='#a86b45', walk=1.0, a=1.0, dusk=0.0, night=0.0):
    """Petit ouvrier en pied (≈ 70 px de haut à s = 1). carry : 'brick' (sur l'épaule), 'basket' (sur la tête), None."""
    ctx.save(); ctx.translate(x, y); ctx.scale(facing * s, s)
    st = math.sin(t * 7 + ph) * walk; bob = abs(math.sin(t * 7 + ph)) * 2.5 * walk
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hx(TN(skin, dusk, night), a)); ctx.set_line_width(7)
    ctx.move_to(-4, -24 - bob); ctx.line_to(-4 + 9 * st, 0); ctx.stroke(); ctx.move_to(4, -24 - bob); ctx.line_to(4 - 9 * st, 0); ctx.stroke()
    rr(ctx, -10, -54 - bob, 20, 34, 8); ctx.set_source_rgba(*hx(TN(tun, dusk, night), a)); ctx.fill()
    ctx.set_line_width(6); ctx.set_source_rgba(*hx(TN(skin, dusk, night), a))
    if carry == 'brick':
        ctx.move_to(8, -46 - bob); ctx.line_to(14, -58 - bob); ctx.stroke()
        brick(ctx, 10, -66 - bob, 22, 11, -0.2, 1.0, a)
    elif carry == 'basket':
        ctx.move_to(-8, -46 - bob); ctx.line_to(-11, -66 - bob); ctx.stroke(); ctx.move_to(8, -46 - bob); ctx.line_to(11, -66 - bob); ctx.stroke()
    else:
        ctx.move_to(-8, -46 - bob); ctx.line_to(-12 - 5 * st, -30 - bob); ctx.stroke(); ctx.move_to(8, -46 - bob); ctx.line_to(12 + 5 * st, -30 - bob); ctx.stroke()
    ctx.arc(0, -63 - bob, 9, 0, 2 * PI); ctx.set_source_rgba(*hx(TN(skin, dusk, night), a)); ctx.fill()
    ctx.arc(0, -66 - bob, 9.2, PI * 1.05, PI * 1.95); ctx.set_source_rgba(*hx('#2a1a12', a)); ctx.fill()
    if carry == 'basket':
        ctx.move_to(-14, -73 - bob); ctx.line_to(-11, -88 - bob); ctx.line_to(11, -88 - bob); ctx.line_to(14, -73 - bob); ctx.close_path()
        ctx.set_source_rgba(*hx('#a8743f', a)); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INKB, 0.9 * a)); ctx.set_line_width(2); ctx.stroke()
        for k in range(3): brick(ctx, -8 + k * 8, -92 - bob, 11, 7, 0, 1.0, a)
    ctx.restore()

def site_workers(ctx, t, cx, yb, prog, n=9, s=1.0, dusk=0.0, night=0.0, a=1.0, ph0=0.0):
    """Des ouvriers minuscules qui montent et descendent l'escalier central."""
    g = tier_geom(prog)
    if not g: return
    ytop_all = g[-1][3]; hh = yb - ytop_all
    for k in range(n):
        up = (k % 2 == 0); u = (t * (0.05 + 0.006 * (k % 3)) + k / float(n) + ph0) % 1.0
        f = u if up else 1 - u
        y = yb - 6 - f * (hh - 20); x = cx + 6 * math.sin(f * 40 + k)
        tiny(ctx, x, y, s * (0.95 + 0.12 * ((k * 7) % 3) / 2.0), t, ph=k * 1.3, facing=1 if (k % 4 < 2) else -1, carry='brick' if up else None, tun=['#c96a3a', '#5f8a9a', '#d9a35b', '#b05a7a'][k % 4], skin=['#a86b45', '#8d5a3b', '#c68a5e'][k % 3], a=a, dusk=dusk, night=night)

# ---------------------------------------------------------------- personnages variés (les « fils des hommes »)
BPAL = [('#a86b45', ('#3a2418', '#1e120c'), ('#c96a3a', '#a04a2a', '#e8d8b0'), False, 'court', None),
        ('#8d5a3b', ('#2a1a12', '#140c08'), ('#d9a35b', '#b07a3a', '#6a4a2a'), False, 'boucles', None),
        ('#c68a5e', ('#5a3a28', '#3a2418'), ('#5f8a9a', '#3f6a7a', '#e8d8b0'), False, 'court', None),
        ('#a86b45', ('#3a2418', '#1e120c'), ('#b05a7a', '#8a3a5a', '#f2e0c0'), True, 'court', None),
        ('#7a4a30', ('#1e120c', '#0e0804'), ('#e8e0d0', '#c8bfa8', '#8a5a3a'), False, 'bandeau', ('#2a1a12', '#140c08')),
        ('#c68a5e', ('#5a3a28', '#3a2418'), ('#6aa060', '#4a7a40', '#f2e0c0'), True, 'court', None),
        ('#b57a52', ('#4a2a18', '#2e1a0e'), ('#8a6a9a', '#6a4a7a', '#e8d8b0'), False, 'court', ('#3a2418', '#1e120c')),
        ('#8d5a3b', ('#2a1a12', '#140c08'), ('#e0b040', '#b88a20', '#6a4a2a'), True, 'court', None),
        ('#a86b45', ('#4a2a18', '#2e1a0e'), ('#4a8a8a', '#2f6a6a', '#e8d8b0'), False, 'boucles', None),
        ('#c68a5e', ('#2a1a12', '#140c08'), ('#d98a7a', '#b0604f', '#f2e0c0'), True, 'court', None)]

def bat(ctx, k, x, y, s, t, facing=1, em='joie', ph=0.0, pose='down', look=(0.3, 0.0), talk=0.0, tilt=0.0):
    """Un bâtisseur (ou une bâtisseuse) : k = numéro dans BPAL. Plans taille."""
    skin, hair, cl, fem, style, beard = BPAL[k % len(BPAL)]
    _human(ctx, x, y, s, t, facing, em, ph, pose, look, 1.0, True, talk, skin, hair, (cl[0], cl[1], cl[2], cl[0], cl[0]), fem, tilt, 'tissu', style, beard)

# ---------------------------------------------------------------- bulles et pictogrammes (aucun texte)
def icon(ctx, kind, x, y, r, t=0.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ink = hx(INKB, 0.85 * a)
    if kind == 'sun':
        ctx.set_source_rgba(*hx('#f5a000', a)); ctx.set_line_width(r * 0.16)
        for k in range(8):
            ang = k * PI / 4 + t * 0.6; ctx.move_to(math.cos(ang) * r * 0.64, math.sin(ang) * r * 0.64); ctx.line_to(math.cos(ang) * r * 0.95, math.sin(ang) * r * 0.95); ctx.stroke()
        ctx.arc(0, 0, r * 0.46, 0, 2 * PI); ctx.set_source_rgba(*hx('#ffd23f', a)); ctx.fill_preserve(); ctx.set_source_rgba(*ink); ctx.set_line_width(r * 0.07); ctx.stroke()
    elif kind == 'house':
        ctx.rectangle(-r * 0.58, -r * 0.1, r * 1.16, r * 0.8); ctx.set_source_rgba(*hx('#e2b57c', a)); ctx.fill_preserve(); ctx.set_source_rgba(*ink); ctx.set_line_width(r * 0.07); ctx.stroke()
        ctx.move_to(-r * 0.75, -r * 0.1); ctx.line_to(0, -r * 0.8); ctx.line_to(r * 0.75, -r * 0.1); ctx.close_path(); ctx.set_source_rgba(*hx('#c0502a', a)); ctx.fill_preserve(); ctx.set_source_rgba(*ink); ctx.stroke()
        ctx.rectangle(-r * 0.14, r * 0.22, r * 0.28, r * 0.48); ctx.set_source_rgba(*hx('#6a4020', a)); ctx.fill()
    elif kind == 'tree':
        ctx.rectangle(-r * 0.1, r * 0.1, r * 0.2, r * 0.62); ctx.set_source_rgba(*hx('#8a5a30', a)); ctx.fill()
        ctx.arc(0, -r * 0.25, r * 0.52, 0, 2 * PI); ctx.set_source_rgba(*hx('#4faa55', a)); ctx.fill_preserve(); ctx.set_source_rgba(*ink); ctx.set_line_width(r * 0.07); ctx.stroke()
    elif kind == 'drop':
        ctx.move_to(0, -r * 0.85); ctx.curve_to(r * 0.7, -r * 0.05, r * 0.6, r * 0.78, 0, r * 0.78); ctx.curve_to(-r * 0.6, r * 0.78, -r * 0.7, -r * 0.05, 0, -r * 0.85)
        ctx.set_source_rgba(*hx('#3f9ff5', a)); ctx.fill_preserve(); ctx.set_source_rgba(*ink); ctx.set_line_width(r * 0.07); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.6 * a); ellipse_path(ctx, -r * 0.2, r * 0.2, r * 0.1, r * 0.22, 0.4); ctx.fill()
    elif kind == 'star':
        for k in range(10):
            ang = -PI / 2 + k * PI / 5; rad = r * (0.92 if k % 2 == 0 else 0.4)
            (ctx.move_to if k == 0 else ctx.line_to)(math.cos(ang) * rad, math.sin(ang) * rad)
        ctx.close_path(); ctx.set_source_rgba(*hx('#ffd23f', a)); ctx.fill_preserve(); ctx.set_source_rgba(*ink); ctx.set_line_width(r * 0.07); ctx.stroke()
    elif kind == 'brick':
        for (bx, by_) in ((-r * 0.3, r * 0.3), (r * 0.3, r * 0.3), (0, -r * 0.18)):
            rr(ctx, bx - r * 0.5, by_ - r * 0.22, r, r * 0.44, r * 0.06); ctx.set_source_rgba(*hx('#d2653a', a)); ctx.fill_preserve(); ctx.set_source_rgba(*ink); ctx.set_line_width(r * 0.07); ctx.stroke()
    elif kind == 'fire':
        ctx.move_to(0, r * 0.8); ctx.curve_to(-r * 0.75, r * 0.7, -r * 0.7, -r * 0.1, -r * 0.2, -r * 0.55); ctx.curve_to(-r * 0.2, -r * 0.2, 0, -r * 0.2, r * 0.05, -r * 0.9)
        ctx.curve_to(r * 0.4, -r * 0.4, r * 0.8, r * 0.1, r * 0.55, r * 0.55); ctx.curve_to(r * 0.4, r * 0.75, r * 0.2, r * 0.8, 0, r * 0.8)
        ctx.set_source_rgba(*hx('#ff7a1a', a)); ctx.fill_preserve(); ctx.set_source_rgba(*ink); ctx.set_line_width(r * 0.07); ctx.stroke()
        ctx.move_to(0, r * 0.7); ctx.curve_to(-r * 0.35, r * 0.6, -r * 0.3, r * 0.1, 0, -r * 0.1); ctx.curve_to(r * 0.3, r * 0.1, r * 0.35, r * 0.6, 0, r * 0.7); ctx.set_source_rgba(*hx('#ffd23f', a)); ctx.fill()
    elif kind == 'tower':
        for k, (ww, yy) in enumerate(((1.0, 0.45), (0.74, 0.0), (0.5, -0.4), (0.3, -0.76))):
            ctx.rectangle(-r * ww * 0.5, r * yy - r * 0.2, r * ww, r * 0.4); ctx.set_source_rgba(*hx('#cd8a54', a)); ctx.fill_preserve(); ctx.set_source_rgba(*ink); ctx.set_line_width(r * 0.06); ctx.stroke()
    elif kind == 'wave':
        ctx.set_source_rgba(*hx('#3f9ff5', a)); ctx.set_line_width(r * 0.16)
        for k in range(3):
            yy = -r * 0.45 + k * r * 0.45; ctx.move_to(-r * 0.8, yy)
            for j in range(1, 9): ctx.line_to(-r * 0.8 + j * r * 0.2, yy + math.sin(j * 1.3 + k) * r * 0.12)
            ctx.stroke()
    elif kind == 'moon':
        ctx.arc(0, 0, r * 0.7, 0, 2 * PI); ctx.set_source_rgba(*hx('#ffe9a0', a)); ctx.fill()
        ctx.arc(r * 0.32, -r * 0.1, r * 0.6, 0, 2 * PI); ctx.set_operator(cairo.OPERATOR_DEST_OUT); ctx.fill(); ctx.set_operator(cairo.OPERATOR_OVER)
    elif kind == 'bird':
        ctx.set_source_rgba(*hx('#3a5a8a', a)); ctx.set_line_width(r * 0.18)
        ctx.move_to(-r * 0.8, -r * 0.1); ctx.curve_to(-r * 0.4, -r * 0.6, -r * 0.1, -r * 0.4, 0, r * 0.1); ctx.curve_to(r * 0.1, -r * 0.4, r * 0.4, -r * 0.6, r * 0.8, -r * 0.1); ctx.stroke()
    elif kind == 'zig':
        ctx.set_source_rgba(*hx('#8a4fd0', a)); ctx.set_line_width(r * 0.18); ctx.move_to(-r * 0.8, r * 0.3)
        for j in range(1, 6): ctx.line_to(-r * 0.8 + j * r * 0.32, r * (0.3 if j % 2 == 0 else -0.35))
        ctx.stroke()
    elif kind == 'spiral':
        ctx.set_source_rgba(*hx('#d04a8a', a)); ctx.set_line_width(r * 0.15); ctx.move_to(0, 0)
        for j in range(1, 40): ang = j * 0.4; rad = r * 0.025 * j; ctx.line_to(math.cos(ang) * rad, math.sin(ang) * rad)
        ctx.stroke()
    elif kind == 'dots':
        for k, col in enumerate(('#e0481a', '#4faa55', '#3f9ff5')):
            ctx.arc(-r * 0.5 + k * r * 0.5, 0, r * 0.2, 0, 2 * PI); ctx.set_source_rgba(*hx(col, a)); ctx.fill()
    elif kind == 'tri':
        ctx.move_to(0, -r * 0.8); ctx.line_to(r * 0.75, r * 0.6); ctx.line_to(-r * 0.75, r * 0.6); ctx.close_path(); ctx.set_source_rgba(*hx('#2fb0a0', a)); ctx.fill_preserve(); ctx.set_source_rgba(*ink); ctx.set_line_width(r * 0.07); ctx.stroke()
    elif kind == 'stone':
        ctx.move_to(-r * 0.8, r * 0.5); ctx.line_to(-r * 0.6, -r * 0.3); ctx.line_to(-r * 0.1, -r * 0.7); ctx.line_to(r * 0.5, -r * 0.5); ctx.line_to(r * 0.85, r * 0.1); ctx.line_to(r * 0.6, r * 0.6); ctx.close_path()
        ctx.set_source_rgba(*hx('#9a9aa2', a)); ctx.fill_preserve(); ctx.set_source_rgba(*ink); ctx.set_line_width(r * 0.07); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.35 * a); ellipse_path(ctx, -r * 0.2, -r * 0.3, r * 0.25, r * 0.1, -0.3); ctx.fill()
    elif kind == 'sq':
        ctx.rectangle(-r * 0.6, -r * 0.6, r * 1.2, r * 1.2); ctx.set_source_rgba(*hx('#e0481a', a)); ctx.fill_preserve(); ctx.set_source_rgba(*ink); ctx.set_line_width(r * 0.07); ctx.stroke()
    ctx.restore()

SAME = ['sun', 'house', 'tree', 'drop']
MIXED = ['zig', 'spiral', 'tri', 'wave', 'dots', 'moon', 'bird', 'sq', 'star']

def bubble(ctx, x, y, s, u, kind, a=1.0, tx=None, ty=None, t=0.0, tint=None):
    """Bulle de parole avec un pictogramme ; (x, y) = centre ; (tx, ty) = bouche du locuteur (pointe de la queue)."""
    k = back(clamp(u))
    if k <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k)
    ctx.set_line_width(5); ctx.set_source_rgba(*hx(INKB, 0.85 * a))
    if tx is not None:
        dx, dy = (tx - x) / (s * k), (ty - y) / (s * k); L = math.hypot(dx, dy) or 1.0; nx, ny = -dy / L, dx / L
        ctx.move_to(nx * 24, ny * 24 + 20 * (dy / L)); ctx.line_to(dx, dy); ctx.line_to(-nx * 14, -ny * 14 + 20 * (dy / L)); ctx.close_path()
        ctx.stroke_preserve(); ctx.set_source_rgba(1, 1, 1, 0.97 * a); ctx.fill()
    rr(ctx, -72, -54, 144, 108, 46); ctx.set_source_rgba(*hx(INKB, 0.85 * a)); ctx.set_line_width(6); ctx.stroke_preserve()
    ctx.set_source_rgba(*(hx(tint, 0.97 * a) if tint else (1, 1, 1, 0.97 * a))); ctx.fill()
    icon(ctx, kind, 0, 0, 36, t, a)
    ctx.restore()

def thought_path(ctx, x, y, w, h):
    ctx.new_path()
    n = 11
    for i in range(n):
        ang = i * 2 * PI / n
        ctx.new_sub_path(); ctx.arc(x + math.cos(ang) * w * 0.40, y + math.sin(ang) * h * 0.38, h * 0.26, 0, 2 * PI)
    ctx.new_sub_path(); ellipse_path(ctx, x, y, w * 0.42, h * 0.40)

def thought(ctx, x, y, w, h, u, a=1.0, trail=None):
    """Grande bulle de pensée (nuage) ; trail = (x, y) du penseur : petites bulles qui montent vers elle. Renvoie True si dessinée."""
    k = back(clamp(u))
    if k <= 0.01 or a <= 0: return False
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.translate(-x, -y)
    if trail is not None:
        for j in range(3):
            f = (j + 1) / 4.0; px = lerp(trail[0], x, f * 0.55); py = lerp(trail[1], y + h * 0.36, f * 0.9); r = 10 + 9 * j
            ctx.arc(px, py, r, 0, 2 * PI); ctx.set_source_rgba(*hx(INKB, 0.85 * a)); ctx.set_line_width(5); ctx.stroke_preserve(); ctx.set_source_rgba(1, 1, 1, 0.97 * a); ctx.fill()
    thought_path(ctx, x, y, w, h); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    ctx.set_source_rgba(*hx(INKB, 0.85 * a)); ctx.set_line_width(10); ctx.stroke_preserve(); ctx.set_source_rgba(1, 1, 1, 0.98 * a); ctx.fill()
    ctx.restore()
    return True

def thought_clip(ctx, x, y, w, h, u):
    k = back(clamp(u))
    ctx.translate(x, y); ctx.scale(k, k); ctx.translate(-x, -y)
    thought_path(ctx, x, y, w, h); ctx.set_fill_rule(cairo.FILL_RULE_WINDING); ctx.clip()

def flying_icon(ctx, kind, x, y, r, t, a=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.arc(0, 0, r * 1.25, 0, 2 * PI); ctx.set_source_rgba(1, 1, 1, 0.9 * a); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INKB, 0.75 * a)); ctx.set_line_width(4); ctx.stroke()
    icon(ctx, kind, 0, 0, r, t, a)
    ctx.restore()

def light_column(ctx, cx, y0, y1, w0, w1, a, t=0.0, col='#fff1b8'):
    """Colonne de lumière dorée (sans source visible) qui descend de y0 à y1."""
    if a <= 0: return
    ctx.set_operator(cairo.OPERATOR_ADD)
    for (k, al) in ((1.0, 0.22), (0.62, 0.30), (0.3, 0.42)):
        ctx.move_to(cx - w0 * k / 2, y0); ctx.line_to(cx + w0 * k / 2, y0); ctx.line_to(cx + w1 * k / 2, y1); ctx.line_to(cx - w1 * k / 2, y1); ctx.close_path()
        ctx.set_source(lg(0, y0, 0, y1, [(0, col, al * a), (1, col, al * a * 0.25)])); ctx.fill()
    glow(ctx, cx, y0, 320, '#fff3c0', 0.55 * a)
    ctx.set_operator(cairo.OPERATOR_OVER)

def globe(ctx, x, y, r, t=0.0, a=1.0):
    ctx.save(); ctx.translate(x, y)
    ctx.arc(0, 0, r, 0, 2 * PI); ctx.set_source(rg(-r * 0.3, -r * 0.3, r * 0.1, r * 1.1, [(0, '#8fd0f5', a), (1, '#2f78c8', a)])); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INKB, 0.85 * a)); ctx.set_line_width(6); ctx.stroke()
    ctx.save(); ctx.arc(0, 0, r - 3, 0, 2 * PI); ctx.clip()
    ctx.set_source_rgba(*hx('#4faa55', a))
    for (ox, oy, rx, ry, an) in ((-0.35, -0.2, 0.42, 0.26, 0.5), (0.3, 0.2, 0.36, 0.3, -0.4), (-0.1, 0.55, 0.3, 0.14, 0.2), (0.45, -0.5, 0.2, 0.12, 0.0)):
        ellipse_path(ctx, ox * r, oy * r, rx * r, ry * r, an); ctx.fill()
    ctx.restore()
    ctx.restore()

def arrow(ctx, x0, y0, x1, y1, col='#e0481a', a=1.0, w=9, head=26):
    ang = math.atan2(y1 - y0, x1 - x0)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(w); ctx.set_source_rgba(*hx(col, a))
    ctx.move_to(x0, y0); ctx.line_to(x1 - math.cos(ang) * head * 0.6, y1 - math.sin(ang) * head * 0.6); ctx.stroke()
    ctx.move_to(x1, y1); ctx.line_to(x1 - math.cos(ang - 0.45) * head, y1 - math.sin(ang - 0.45) * head); ctx.line_to(x1 - math.cos(ang + 0.45) * head, y1 - math.sin(ang + 0.45) * head); ctx.close_path(); ctx.fill()

def red_x(ctx, x, y, r, u, a=1.0):
    if u <= 0: return
    k = back(clamp(u)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hx('#d82a2a', a)); ctx.set_line_width(20 * k)
    ctx.move_to(x - r * k, y - r * k); ctx.line_to(x + r * k, y + r * k); ctx.move_to(x + r * k, y - r * k); ctx.line_to(x - r * k, y + r * k); ctx.stroke()

def mini_scene(ctx, cx, cy, t, u_city=1.0, u_tower=1.0, u_cloud=1.0, u_star=1.0, fear=0.0):
    """Ce qu'ils imaginent : la ville, la tour qui touche les nuages, un nom ; puis la crainte d'être dispersés."""
    rect(ctx, cx - 520, cy - 340, 1040, 700, lg(0, cy - 260, 0, cy + 140, [(0, '#8fcdf0', 1), (1, '#ffe9c4', 1)]))
    gy_ = cy + 130
    rect(ctx, cx - 520, gy_, 1040, 300, lg(0, gy_, 0, gy_ + 200, [(0, '#e6d3a2', 1), (1, '#c9a86e', 1)]))
    for q, (dx, w, h) in enumerate(((-330, 80, 60), (-240, 66, 48), (-150, 88, 66), (150, 88, 64), (250, 70, 50), (345, 82, 62))):
        u = back(clamp(u_city * 1.7 - q * 0.14))
        if u > 0:
            ctx.save(); ctx.translate(cx + dx, gy_ + 4); ctx.scale(u, u); house(ctx, 0, 0, w, h, t, ph=q); ctx.restore()
    if u_tower > 0:
        ctx.save(); ctx.translate(cx, gy_ + 10); ctx.scale(0.2, 0.2)
        ziggurat(ctx, t, 0, 0, prog=5.0 * ease(u_tower), scaf=0.0, stair=True)
        ctx.restore()
    if u_cloud > 0:
        for q, (dx, dy, s_) in enumerate(((-110, -178, 0.34), (95, -190, 0.38), (0, -215, 0.3))):
            cumulus(ctx, cx + dx, cy + dy, s_ * (0.5 + 0.5 * ease(u_cloud)), clamp(u_cloud * 2), t=t, ph=q)
    if u_star > 0:
        k = back(clamp(u_star)); ctx.save(); ctx.translate(cx, cy - 162); ctx.scale(k, k)
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 0, 0, 120, '#fff0a0', 0.8); ctx.set_operator(cairo.OPERATOR_OVER)
        icon(ctx, 'star', 0, 0, 34, t); ctx.restore()
    if fear > 0:
        ctx.set_source_rgba(*hx('#fff4dc', 0.96 * clamp(fear * 2.2))); ctx.rectangle(cx - 520, cy - 340, 1040, 700); ctx.fill()
        globe(ctx, cx, cy, 108, t, clamp(fear * 2.2))
        for q in range(10):
            ang = q * 2 * PI / 10 + 0.3; r0 = 128; r1 = 128 + 78 * ease(clamp(fear * 1.5 - 0.1))
            arrow(ctx, cx + math.cos(ang) * r0, cy + math.sin(ang) * r0, cx + math.cos(ang) * r1, cy + math.sin(ang) * r1, a=clamp(fear * 2), w=8, head=22)

def panel(ctx, x, y, w, h, u, draw, a=1.0):
    k = back(clamp(u))
    if k <= 0.01: return
    ctx.save(); ctx.translate(x + w / 2, y + h / 2); ctx.scale(k, k); ctx.translate(-w / 2, -h / 2)
    rr(ctx, 0, 0, w, h, 34); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.save(); ctx.translate(0, 8); ctx.fill(); ctx.restore()
    ctx.save(); rr(ctx, 0, 0, w, h, 34); ctx.clip(); draw(ctx, w, h); ctx.restore()
    rr(ctx, 0, 0, w, h, 34); ctx.set_source_rgba(*hx(INKB, 0.9)); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()
# ================================================================ P01 accroche : la tour qui doit toucher le ciel
def top_clouds(ctx, t, a=1.0, y0=-360):
    """Nuages qui enveloppent le sommet de la tour (coordonnées monde)."""
    for k, (x, y, s) in enumerate(((110, 40, 1.3), (610, 70, 1.5), (1010, 30, 1.2), (330, -60, 1.4), (790, -90, 1.5), (-30, -120, 1.1), (1090, -150, 1.2))):
        cumulus(ctx, x + 18 * math.sin(t * 0.25 + k), y0 + y + 6 * math.sin(t * 0.4 + k * 2), s, a, t=t, ph=k)

def ground_crowd(ctx, t, y=1100, n=12, a=1.0, x0=-40, x1=1120, dusk=0.0, night=0.0, s=1.5, seed=3):
    """Des ouvriers minuscules qui portent des briques vers l'escalier."""
    v = seeded(n * 3, seed)
    for k in range(n):
        sp = 22 + 14 * v[k * 3]; dirn = -1 if k % 2 == 0 else 1
        x = (x0 + (v[k * 3 + 1] * (x1 - x0) + dirn * sp * t) % (x1 - x0))
        yy = y + 22 * v[k * 3 + 2]
        tiny(ctx, x, yy, s * (0.9 + 0.3 * v[k * 3 + 2]), t, ph=k * 1.7, facing=dirn, carry='basket' if dirn < 0 else 'brick', tun=['#c96a3a', '#5f8a9a', '#d9a35b', '#b05a7a', '#6aa060'][k % 5], skin=['#a86b45', '#8d5a3b', '#c68a5e'][k % 3], a=a, dusk=dusk, night=night, walk=1.0)

def dust_trail(ctx, x, y, s, dirn, t, a=1.0):
    for i in range(4):
        u = (t * 1.6 - i * 0.22) % 1.0
        ctx.set_source_rgba(*hx('#d8c4a0', 0.5 * (1 - u) * a)); ctx.arc(x - dirn * (8 + 34 * u + 12 * i) * s, y - 4 * s - 14 * u * s, (6 + 14 * u) * s, 0, 2 * PI); ctx.fill()


def campfire(ctx, x, y, s, t, a=1.0):
    if a <= 0: return
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, y - 20 * s, 190 * s, '#ff9a3c', 0.45 * a * (0.85 + 0.15 * math.sin(t * 9 + x)))
    ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hx('#4a2c18', a)); ctx.set_line_width(9 * s)
    ctx.move_to(x - 28 * s, y + 4 * s); ctx.line_to(x + 28 * s, y - 6 * s); ctx.move_to(x + 28 * s, y + 4 * s); ctx.line_to(x - 28 * s, y - 6 * s); ctx.stroke()
    for k in range(3):
        fl = 1 + 0.25 * math.sin(t * 11 + k * 2 + x)
        ctx.move_to(x + (k - 1) * 12 * s - 12 * s, y - 4 * s); ctx.curve_to(x + (k - 1) * 12 * s - 10 * s, y - 40 * fl * s, x + (k - 1) * 12 * s + 3 * s, y - 52 * fl * s, x + (k - 1) * 12 * s, y - 70 * fl * s * (1 - 0.15 * (k == 1)))
        ctx.curve_to(x + (k - 1) * 12 * s + 10 * s, y - 46 * s, x + (k - 1) * 12 * s + 14 * s, y - 24 * s, x + (k - 1) * 12 * s + 12 * s, y - 4 * s); ctx.close_path()
        ctx.set_source_rgba(1, 0.5 + 0.25 * (k % 2), 0.12, 0.9 * a); ctx.fill()

CAMPS = [(125, 1160, 1.0, 'wave'), (955, 1140, 1.0, 'bird'), (330, 1070, 0.62, 'tri'), (760, 1060, 0.62, 'moon'), (545, 1010, 0.4, 'dots')]

# ================================================================ aides propres à l'épisode 14 (Abram)
def TNs(c, dusk=0.0, night=0.0): return TN(c, dusk, night)

def canaan_bg(ctx, t, cam=0.0, dusk=0.0, night=0.0, gy=1060, cl=0.9, olives=True):
    """Le pays de Canaan : collines vertes et douces, oliviers épars (coordonnées monde ; cam = panoramique)."""
    sky_s(ctx, dusk, night)
    if night > 0: stars_field(ctx, t, 90, 17, (0, -200, W, 760), a=night, rmin=2, rmax=6)
    if cl > 0: clouds(ctx, [(120, 430, 0.8, 7), (760, 560, 0.6, 5), (1300, 480, 0.7, 6)], t, a=cl * (1 - 0.8 * night), dx=-cam * 0.1)
    ctx.save(); ctx.translate(-cam * 0.25, 0)
    ctx.set_source(lg(0, 760, 0, 980, [(0, TN('#9fb3a6', dusk, night), 1), (1, TN('#b9c7a6', dusk, night), 1)]))
    ctx.move_to(-500, 1000); x = -500
    while x <= 3000: ctx.line_to(x, 880 - 70 * math.sin(x / 260 + 0.6) - 40 * math.sin(x / 120)); x += 30
    ctx.line_to(3000, 1000); ctx.close_path(); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(-cam * 0.55, 0)
    ctx.set_source(lg(0, 880, 0, 1060, [(0, TN('#86bb6c', dusk, night), 1), (1, TN('#6aa458', dusk, night), 1)]))
    ctx.move_to(-600, H); ctx.line_to(-600, 960); x = -600
    while x <= 3200: ctx.line_to(x, 965 - 46 * math.sin(x / 300 + 1.9) - 16 * math.sin(x / 110)); x += 30
    ctx.line_to(3200, H); ctx.close_path(); ctx.fill()
    if olives:
        for k in range(14):
            ox = -500 + k * 260 + 40 * math.sin(k * 2.7); oy = 965 - 46 * math.sin(ox / 300 + 1.9) - 16 * math.sin(ox / 110) + 18
            olive(ctx, ox, oy, 0.32 + 0.06 * (k % 3), t, dusk, night, ph=k)
    ctx.restore()
    ctx.save(); ctx.translate(-cam, 0)
    rect(ctx, -600, gy, 4000, H - gy + 20, lg(0, gy, 0, H, [(0, TN('#79bf62', dusk, night), 1), (0.4, TN('#5aa650', dusk, night), 1), (1, TN('#3d8040', dusk, night), 1)]))
    ctx.set_source(lg(0, gy - 30, 0, gy + 30, [(0, TN('#7fc468', dusk, night), 1), (1, TN('#79bf62', dusk, night), 1)]))
    ctx.move_to(-600, gy + 30); x = -600
    while x <= 3400: ctx.line_to(x, gy - 8 + 12 * math.sin(x / 210 + 0.3)); x += 30
    ctx.line_to(3400, gy + 30); ctx.close_path(); ctx.fill()
    ctx.restore()

def olive(ctx, x, y, s, t, dusk=0.0, night=0.0, ph=0.0):
    """Petit olivier (feuillage gris-vert)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_source_rgba(*hx(TN('#6b5236', dusk, night))); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, 0); ctx.curve_to(-6, -40, 10, -70, 0, -110); ctx.stroke()
    sw = math.sin(t * 1.1 + ph) * 4
    for (ox, oy, r, c) in [(0, -150, 70, '#8aa577'), (-60, -120, 52, '#7a9868'), (60, -124, 54, '#7a9868'), (0, -196, 50, '#9bb487')]:
        ctx.arc(ox + sw, oy, r, 0, 2 * PI); ctx.set_source_rgba(*hx(TN(c, dusk, night))); ctx.fill()
    ctx.restore()

def oak(ctx, x, y, s, t, dusk=0.0, night=0.0, ph=0.0):
    """Grand chêne (les chênes de Moré, Genèse 12.6)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_source(lg(-40, 0, 40, 0, [(0, TN('#5e4128', dusk, night), 1), (1, TN('#7d5835', dusk, night), 1)]))
    ctx.move_to(-46, 0); ctx.curve_to(-30, -120, -40, -200, -70, -280); ctx.line_to(-20, -260); ctx.curve_to(0, -300, 20, -300, 30, -270)
    ctx.line_to(80, -300); ctx.curve_to(40, -200, 30, -120, 46, 0); ctx.close_path(); ctx.fill()
    sw = math.sin(t * 0.9 + ph) * 5
    blobs = [(0, -380, 170, 0), (-150, -320, 120, 1), (150, -330, 126, 1), (-80, -470, 120, 2), (90, -470, 124, 2), (0, -540, 100, 0), (-210, -400, 90, 2), (220, -410, 90, 0)]
    cols = ['#3f7d3c', '#356f35', '#4b8a44']
    for (ox, oy, r, c) in blobs:
        ctx.arc(ox + sw * (1 + oy / -500), oy + 14, r, 0, 2 * PI); ctx.set_source_rgba(*hx(TN('#2c5a2c', dusk, night))); ctx.fill()
    for (ox, oy, r, c) in blobs:
        ctx.arc(ox + sw * (1 + oy / -500), oy, r * 0.95, 0, 2 * PI); ctx.set_source_rgba(*hx(TN(cols[c], dusk, night))); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.08 * (1 - night)); ellipse_path(ctx, -40, -500, 90, 26, -0.3); ctx.fill()
    ctx.restore()

def tent(ctx, x, y, w, h, t=0.0, dusk=0.0, night=0.0, col=('#4a3a32', '#2e241f'), stripe='#8a6a4a', lit=0.0, u=1.0):
    """Tente nomade en poil de chèvre (rayée) ; (x, y) = milieu du bas ; u : elle se dresse (0..1)."""
    if u <= 0: return
    k = back(u); hh = h * k
    ctx.save(); ctx.translate(x, y)
    ctx.set_source_rgba(*hx(INKB, 0.5)); ctx.set_line_width(2)
    for sd in (-1, 1):
        ctx.move_to(sd * w * 0.42, -hh * 0.78); ctx.line_to(sd * w * 0.72, 0); ctx.stroke()
    ctx.move_to(-w / 2, 0); ctx.line_to(-w * 0.44, -hh * 0.82); ctx.curve_to(-w * 0.2, -hh * 1.02, w * 0.2, -hh * 1.02, w * 0.44, -hh * 0.82); ctx.line_to(w / 2, 0); ctx.close_path()
    ctx.set_source(lg(0, -hh, 0, 0, [(0, TN(col[0], dusk, night), 1), (1, TN(col[1], dusk, night), 1)])); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    ctx.set_source_rgba(*hx(TN(stripe, dusk, night), 0.55)); ctx.set_line_width(5)
    for j in range(-5, 6):
        ctx.move_to(j * w / 10.0, -hh * 1.1); ctx.line_to(j * w / 9.0, 0); ctx.stroke()
    ctx.restore()
    ctx.set_source_rgba(*hx(INKB, 0.6)); ctx.set_line_width(2.5); ctx.stroke()
    dw = w * 0.22
    ctx.move_to(-dw / 2, 0); ctx.line_to(-dw * 0.35, -hh * 0.55); ctx.line_to(dw * 0.35, -hh * 0.55); ctx.line_to(dw / 2, 0); ctx.close_path()
    ctx.set_source_rgba(*hx(TN('#1e1612', dusk, night))); ctx.fill()
    if lit > 0:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 0, -hh * 0.25, dw * 1.6, '#ffb860', 0.7 * lit); ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.restore()

def road(ctx, t, x0, y0, x1, y1, w0=260, w1=18, dusk=0.0, night=0.0, glow_u=0.0):
    """Chemin qui serpente du premier plan (x0, y0) vers l'horizon (x1, y1)."""
    n = 30; L = []; R = []
    for i in range(n + 1):
        u = i / float(n); x = lerp(x0, x1, u) + 90 * math.sin(u * 5.5) * (1 - u); y = lerp(y0, y1, u ** 0.8)
        w = lerp(w0, w1, u ** 0.7); L.append((x - w / 2, y)); R.append((x + w / 2, y))
    ctx.move_to(*L[0])
    for p in L[1:]: ctx.line_to(*p)
    for p in reversed(R): ctx.line_to(*p)
    ctx.close_path(); ctx.set_source(lg(0, y1, 0, y0, [(0, TN('#e8d3a0', dusk, night), 1), (1, TN('#d6b27a', dusk, night), 1)])); ctx.fill()
    if glow_u > 0:
        ctx.set_operator(cairo.OPERATOR_ADD)
        for k in range(10):
            u = ((t * 0.18 + k / 10.0) % 1.0)
            if u > glow_u: continue
            x = lerp(x0, x1, u) + 90 * math.sin(u * 5.5) * (1 - u); y = lerp(y0, y1, u ** 0.8)
            glow(ctx, x, y, lerp(46, 10, u), '#ffe39a', 0.7 * (1 - u))
        ctx.set_operator(cairo.OPERATOR_OVER)

def staff(ctx, x, y, s, ang=0.0, a=1.0):
    """Bâton de marche (droit, noueux)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(16); ctx.set_source_rgba(*hx('#6e4b2c', a))
    ctx.move_to(0, 520); ctx.line_to(4, -60); ctx.stroke()
    ctx.arc(4, -66, 13, 0, 2 * PI); ctx.set_source_rgba(*hx('#5a3c22', a)); ctx.fill()
    ctx.restore()

def walker(ctx, who, x, y, s, t, facing=-1, emotion='joie', ph=0.0, look=None, pose='down', step=1.0, talk=0.0, with_staff=False):
    """Un personnage (plan taille) qui marche : léger balancement vertical."""
    bob = abs(math.sin(t * 5.5 + ph)) * 10 * s * step
    lk = look or (0.5 * facing, 0.0)
    if with_staff: staff(ctx, x + facing * 175 * s, y + 160 * s - bob, s, 0.05 * facing + 0.04 * math.sin(t * 5.5 + ph) * step)
    fn = {'abram': draw_abram, 'sarai': draw_sarai, 'lot': draw_lot}[who]
    fn(ctx, x, y - bob, s, t, facing=facing, emotion=emotion, ph=ph, pose=pose, look=lk, talk=talk)

def ground_cover(ctx, y, t, kind='grass', cam=0.0, dusk=0.0, night=0.0):
    """Premier plan qui cache le bas des personnages : herbe (Canaan) ou dune (désert)."""
    if kind == 'dune': dune(ctx, y, (TN('#d5b27a', dusk, night), TN('#bd915b', dusk, night)), t, amp=10, cam=cam)
    else:
        ctx.save(); ctx.translate(-cam, 0)
        ctx.move_to(-600, H + 20); ctx.line_to(-600, y); x = -600
        while x <= 3400: ctx.line_to(x, y + 10 * math.sin(x / 170) + 6 * math.sin(x / 61)); x += 24
        ctx.line_to(3400, H + 20); ctx.close_path()
        ctx.set_source(lg(0, y - 10, 0, y + 200, [(0, TN('#6cc066', dusk, night), 1), (1, TN('#3f8a40', dusk, night), 1)])); ctx.fill()
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(70):
            gx = -500 + i * 55; sw = math.sin(t * 1.6 + i) * 6
            ctx.set_line_width(5); ctx.set_source_rgba(*hx(TN(['#5aae56', '#7ccc6c', '#4c9a4a'][i % 3], dusk, night)))
            ctx.move_to(gx, y + 30); ctx.curve_to(gx, y + 10, gx + sw, y - 6, gx + sw * 1.3, y - 24 - 10 * (i % 3)); ctx.stroke()
        ctx.restore()

def flock(ctx, t, items, walk=1.0):
    for k, (x, y, s, f) in enumerate(items):
        draw_mouton(ctx, x, y, s, t, facing=f, emotion='joie', ph=k * 1.3, walk=walk)

def spring(ctx, x, y, t, u, a=1.0):
    """« Une source de bénédiction » : des ruisseaux de lumière dorée qui coulent dans toutes les directions."""
    if u <= 0: return
    ctx.set_operator(cairo.OPERATOR_ADD)
    glow(ctx, x, y, 120 + 60 * math.sin(t * 3), '#ffe39a', 0.6 * a)
    for k in range(8):
        ang = PI + k * PI / 7
        for j in range(7):
            v = ((t * 0.7 + j / 7.0 + k * 0.13) % 1.0)
            if v > u: continue
            px = x + math.cos(ang) * 600 * v; py = y + 40 * v + abs(math.sin(ang)) * 120 * v
            glow(ctx, px, py, 26 * (1 - v) + 6, '#fff1b8', 0.55 * a * (1 - v))
    ctx.set_operator(cairo.OPERATOR_OVER)

def check_badge(ctx, x, y, r, u, ok=True, a=1.0):
    """Pastille ronde : coche verte (bonne réponse) ou neutre."""
    k = back(u)
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.arc(0, 0, r, 0, 2 * PI); ctx.set_source_rgba(*hx('#3fae5a' if ok else '#e6e0d4', a)); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INKB, 0.6 * a)); ctx.set_line_width(4); ctx.stroke()
    if ok:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_width(r * 0.24); ctx.set_source_rgba(1, 1, 1, a)
        ctx.move_to(-r * 0.45, 0); ctx.line_to(-r * 0.1, r * 0.35); ctx.line_to(r * 0.5, -r * 0.35); ctx.stroke()
    ctx.restore()

def quiz_card(ctx, x, y, t, u, picked=0.0, a=1.0):
    """Une carte de quiz SANS texte : trois réponses (pastilles colorées), la bonne devient verte avec une coche."""
    k = back(clamp(u))
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.rotate(0.03 * math.sin(t * 1.3))
    rr(ctx, -300, -250, 600, 500, 46); ctx.set_source(lg(0, -250, 0, 250, [(0, '#fff8e6', a), (1, '#f2e2bd', a)])); ctx.fill_preserve()
    ctx.set_source_rgba(*hx('#d9a23a', a)); ctx.set_line_width(10); ctx.stroke()
    # en-tête : un livre ouvert (la Bible) qui brille
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 0, -160, 110, '#ffe39a', 0.5 * a); ctx.set_operator(cairo.OPERATOR_OVER)
    for sd in (-1, 1):
        ctx.move_to(0, -120); ctx.curve_to(sd * 40, -140, sd * 90, -140, sd * 120, -126); ctx.line_to(sd * 120, -196); ctx.curve_to(sd * 90, -210, sd * 40, -210, 0, -190); ctx.close_path()
        ctx.set_source_rgba(*hx('#ffffff', a)); ctx.fill_preserve(); ctx.set_source_rgba(*hx('#8a5a2a', a)); ctx.set_line_width(4); ctx.stroke()
        for j in range(3):
            ctx.move_to(sd * 24, -176 + j * 16); ctx.line_to(sd * 100, -180 + j * 16); ctx.set_source_rgba(*hx('#c9b48a', a)); ctx.set_line_width(4); ctx.stroke()
    cols = ['#5f8ad6', '#e0884a', '#b06ac8']
    for j in range(3):
        yy = -40 + j * 100; good = (j == 1)
        hl = picked if good else 0.0
        rr(ctx, -230, yy - 36, 460, 72, 36); ctx.set_source_rgba(*hx(hexmix('#ffffff', '#c9f0cf', hl), a)); ctx.fill_preserve()
        ctx.set_source_rgba(*hx(hexmix('#c9b48a', '#3fae5a', hl), a)); ctx.set_line_width(5); ctx.stroke()
        ctx.arc(-180, yy, 22, 0, 2 * PI); ctx.set_source_rgba(*hx(cols[j], a)); ctx.fill()
        for q in range(3):
            rr(ctx, -130 + q * 112, yy - 9, 92 - 20 * ((q + j) % 2), 18, 9); ctx.set_source_rgba(*hx('#d8cbb0', a)); ctx.fill()
        if good: check_badge(ctx, 190, yy, 30, picked * 1.0, True, a)
    ctx.restore()

def comment_arrow(ctx, t, u, x=900, y=1160):
    """Une bulle de commentaire (icône, sans texte) qui rebondit, et une flèche vers les boutons de droite."""
    k = back(clamp(u))
    if k <= 0: return
    b = 10 * math.sin(t * 6)
    ctx.save(); ctx.translate(x + b, y); ctx.scale(k, k)
    rr(ctx, -70, -54, 140, 96, 30); ctx.set_source_rgba(*hx('#ffffff')); ctx.fill_preserve(); ctx.set_source_rgba(*hx('#1b1f3b')); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(-20, 40); ctx.line_to(-40, 74); ctx.line_to(10, 42); ctx.close_path(); ctx.set_source_rgba(*hx('#ffffff')); ctx.fill_preserve(); ctx.set_source_rgba(*hx('#1b1f3b')); ctx.set_line_width(7); ctx.stroke()
    for j in range(3):
        ctx.arc(-34 + j * 34, -6, 9, 0, 2 * PI); ctx.set_source_rgba(*hx('#1b1f3b')); ctx.fill()
    ctx.restore()

def caravan_tiny(ctx, t, x0, y, s, n=9, speed=60, facing=-1, dusk=0.0, night=0.0, walk=1.0, sheep=True, seed=0):
    """La caravane en plan large : serviteurs (paniers sur la tête), et moutons."""
    for i in range(n):
        x = x0 + i * 74 * s + facing * speed * t
        if i % 3 == 2 and sheep:
            draw_mouton(ctx, x, y - 10 * s, 0.16 * s, t, facing=facing, walk=walk, ph=i)
        else:
            tiny(ctx, x, y, 1.25 * s, t, ph=i * 1.7 + seed, facing=facing, carry='basket' if i % 3 == 1 else None,
                 tun=['#a8483a', '#3f8a8a', '#c9a24a', '#5f8a9a', '#b05a7a'][(i + seed) % 5], skin=['#a86b45', '#8d5a3b', '#c68a5e'][i % 3], walk=walk, dusk=dusk, night=night)

def traveler(ctx, x, y, s, t, ph=0.0, facing=1, bundle=True, tun='#c96a3a', skin='#a86b45', walk=1.0, a=1.0, dusk=0.0, night=0.0, bcol='#d9c9a0'):
    """Petit voyageur en pied (comme tiny) ; bundle : un ballot de tissu sur la tête."""
    ctx.save(); ctx.translate(x, y); ctx.scale(facing * s, s)
    st = math.sin(t * 7 + ph) * walk; bob = abs(math.sin(t * 7 + ph)) * 2.5 * walk
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hx(TN(skin, dusk, night), a)); ctx.set_line_width(7)
    ctx.move_to(-4, -24 - bob); ctx.line_to(-4 + 9 * st, 0); ctx.stroke(); ctx.move_to(4, -24 - bob); ctx.line_to(4 - 9 * st, 0); ctx.stroke()
    rr(ctx, -11, -56 - bob, 22, 38, 8); ctx.set_source_rgba(*hx(TN(tun, dusk, night), a)); ctx.fill()
    ctx.set_line_width(6); ctx.set_source_rgba(*hx(TN(skin, dusk, night), a))
    if bundle:
        ctx.move_to(-8, -46 - bob); ctx.line_to(-11, -68 - bob); ctx.stroke(); ctx.move_to(8, -46 - bob); ctx.line_to(11, -68 - bob); ctx.stroke()
    else:
        ctx.move_to(-8, -46 - bob); ctx.line_to(-12 - 5 * st, -30 - bob); ctx.stroke(); ctx.move_to(8, -46 - bob); ctx.line_to(12 + 5 * st, -30 - bob); ctx.stroke()
    ctx.arc(0, -63 - bob, 9, 0, 2 * PI); ctx.set_source_rgba(*hx(TN(skin, dusk, night), a)); ctx.fill()
    ctx.arc(0, -66 - bob, 9.2, PI * 1.05, PI * 1.95); ctx.set_source_rgba(*hx('#2a1a12', a)); ctx.fill()
    if bundle:
        ellipse_path(ctx, 0, -84 - bob, 17, 11); ctx.set_source_rgba(*hx(TN(bcol, dusk, night), a)); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INKB, 0.7 * a)); ctx.set_line_width(2); ctx.stroke()
        ctx.move_to(0, -95 - bob); ctx.line_to(-4, -100 - bob); ctx.move_to(0, -95 - bob); ctx.line_to(4, -100 - bob); ctx.stroke()
    ctx.restore()

def caravan(ctx, t, x0, y, s, n=9, speed=60, facing=-1, dusk=0.0, night=0.0, walk=1.0, sheep=True, seed=0):
    for i in range(n):
        x = x0 - facing * i * 70 * s + facing * speed * t
        if i % 3 == 2 and sheep:
            draw_mouton(ctx, x, y - 14 * s, 0.17 * s, t, facing=facing, walk=walk, ph=i)
        else:
            traveler(ctx, x, y, 1.3 * s, t, ph=i * 1.7 + seed, facing=facing, bundle=(i % 3 == 1),
                     tun=['#a8483a', '#3f8a8a', '#c9a24a', '#5f8a9a', '#b05a7a'][(i + seed) % 5], skin=['#a86b45', '#8d5a3b', '#c68a5e'][i % 3],
                     walk=walk, dusk=dusk, night=night, bcol=['#d9c9a0', '#c98a5a', '#9ab0c0'][i % 3])

# ================================================================ aides propres à l'épisode 15 (les étoiles)
def shield(ctx, x, y, r, t, u=1.0, a=1.0):
    """Le bouclier doré (image de la protection de Dieu ; aucun visage)."""
    k = back(clamp(u))
    if k <= 0: return
    ctx.save(); ctx.translate(x, y + 4 * math.sin(t * 2)); ctx.scale(k * r / 100.0, k * r / 100.0)
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 0, 0, 190, '#ffe39a', 0.55 * a); ctx.set_operator(cairo.OPERATOR_OVER)
    def path():
        ctx.move_to(0, -110); ctx.curve_to(40, -92, 70, -90, 92, -92); ctx.curve_to(96, 10, 70, 80, 0, 118)
        ctx.curve_to(-70, 80, -96, 10, -92, -92); ctx.curve_to(-70, -90, -40, -92, 0, -110); ctx.close_path()
    path(); ctx.set_source(lg(-90, -110, 90, 118, [(0, '#fff2b8', a), (0.5, '#f6c453', a), (1, '#c98a1a', a)])); ctx.fill_preserve()
    ctx.set_source_rgba(*hx('#8a5a12', a)); ctx.set_line_width(8); ctx.stroke()
    ctx.save(); ctx.scale(0.72, 0.72); path(); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.set_line_width(5); ctx.stroke()
    star(ctx, 0, 0, 22, t, ph=0.3, a=a, col='#fffbe8')
    ctx.set_source_rgba(1, 1, 1, 0.35 * a); ellipse_path(ctx, -36, -50, 22, 46, 0.3); ctx.fill()
    ctx.restore()

def dome(ctx, x, y, r, t, a=1.0):
    """Dôme de lumière protectrice autour d'Abram."""
    if a <= 0: return
    ctx.set_operator(cairo.OPERATOR_ADD)
    ctx.set_source(rg(x, y, r * 0.6, r, [(0, '#ffe39a', 0.0), (0.85, '#ffe39a', 0.22 * a), (1, '#fff4c8', 0.0)]))
    ctx.arc(x, y, r, 0, 2 * PI); ctx.fill()
    ctx.set_source_rgba(1, 0.93, 0.7, 0.5 * a); ctx.set_line_width(4)
    ctx.arc(x, y, r * 0.98, PI, 2 * PI); ctx.stroke()
    ctx.set_operator(cairo.OPERATOR_OVER)

def night_camp(ctx, t, cam=0.0, night=0.9, tents=True, fire=True):
    canaan_bg(ctx, t, cam=cam, cl=0.25, dusk=1.0, night=night)
    stars_field(ctx, t, 120, 55, (0, -100, W, 820), a=night, rmin=2, rmax=6)
    if tents:
        ctx.save(); ctx.translate(-cam * 0.8, 0)
        tent(ctx, 160, 1060, 280, 180, t, dusk=1.0, night=night, lit=0.8)
        tent(ctx, 960, 1060, 240, 150, t, dusk=1.0, night=night, lit=0.5)
        ctx.restore()
    if fire: campfire(ctx, 560 - cam * 0.8, 1080, 0.9, t)

def possessions(ctx, t, x, y, a=1.0):
    """Ce que possède Abram : une tente, des moutons, des jarres."""
    ctx.push_group()
    tent(ctx, x, y, 200, 130, t, dusk=0.6)
    for k in range(3): draw_mouton(ctx, x - 160 + k * 60, y + 10, 0.16, t, facing=1, ph=k)
    for k in range(2):
        jx = x + 140 + k * 46; ellipse_path(ctx, jx, y - 30, 20, 30); ctx.set_source_rgba(*hx('#c97a42')); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INKB, 0.6)); ctx.set_line_width(2); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)

def count_sparks(ctx, t, t0, n, region=(60, 120, 1020, 760), seed=71, grow=1.0):
    """Des étoiles qui apparaissent de plus en plus vite (on essaie de compter)."""
    v = seeded(n * 3, seed); x0, y0, x1, y1 = region
    for i in range(n):
        p, q, c = v[i * 3:i * 3 + 3]
        ti = t0 + 2.2 * (i / float(n)) ** 0.5 * grow
        if t < ti: continue
        u = clamp((t - ti) / 0.35)
        star(ctx, x0 + p * (x1 - x0), y0 + q * (y1 - y0), (3 + 7 * c * c) * back(u), t, ph=c)
        if u < 1 and i % 4 == 0: burst(ctx, x0 + p * (x1 - x0), y0 + q * (y1 - y0), u, 30)


# ================================================================ aides propres à l'épisode 16 (les trois visiteurs, Mamré)
def visitor(ctx, x, y, s, t, ph=0.0, facing=1, col=('#f4efe2', '#d9cfba'), sit=False, walk=0.0, eat=0.0, a=1.0):
    """Un des trois visiteurs (Genèse 18.2, « trois hommes ») : voyageur en long manteau à capuche claire, bâton ;
    le visage reste dans l'ombre douce de la capuche (aucun trait), pour ne jamais donner de visage à Dieu."""
    bob = abs(math.sin(t * 5 + ph)) * 8 * s * walk + math.sin(t * 1.4 + ph) * 2 * s
    ctx.save(); ctx.translate(x, y - bob); ctx.scale(facing * s, s)
    ctx.push_group()
    h = 380 if sit else 540
    # manteau
    ctx.move_to(-70, 40); ctx.curve_to(-120, 140, -150, 300, -160, h); ctx.line_to(160, h); ctx.curve_to(150, 300, 120, 140, 70, 40); ctx.close_path()
    ctx.set_source(lg(-150, 40, 150, h, [(0, col[0], 1), (1, col[1], 1)])); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.set_source_rgba(*hx(col[1], 0.8)); ctx.set_line_width(4)
    for xx in (-60, 0, 60):
        ctx.move_to(xx, 120); ctx.curve_to(xx + 6, 240, xx - 6, 360, xx + 4, h); ctx.stroke()
    # ceinture
    ctx.set_line_width(10); ctx.set_source_rgba(*hx('#b08a50')); ctx.move_to(-130, 230); ctx.curve_to(-40, 248, 40, 248, 130, 230); ctx.stroke()
    # bras (manche) : il mange ou tient le bâton
    arm = -0.4 + 0.4 * math.sin(t * 4 + ph) * eat
    ctx.save(); ctx.translate(110, 120); ctx.rotate(arm)
    rr(ctx, -26, 0, 52, 150, 24); ctx.set_source_rgba(*hx(col[0])); ctx.fill_preserve(); _outline(ctx, 2.5)
    ctx.arc(0, 156, 18, 0, 2 * PI); ctx.set_source_rgba(*hx('#a8784e')); ctx.fill()
    ctx.restore()
    if not sit:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(14); ctx.set_source_rgba(*hx('#7a5232'))
        ctx.move_to(-150, -40); ctx.line_to(-170, h + 40); ctx.stroke()
    # capuche et ombre du visage (sans aucun trait)
    ctx.move_to(-96, 60); ctx.curve_to(-120, -40, -80, -130, 0, -134); ctx.curve_to(80, -130, 120, -40, 96, 60); ctx.curve_to(40, 90, -40, 90, -96, 60); ctx.close_path()
    ctx.set_source(lg(0, -134, 0, 80, [(0, col[0], 1), (1, col[1], 1)])); ctx.fill_preserve(); _outline(ctx, 3)
    ellipse_path(ctx, 6, -10, 58, 66); ctx.set_source(rg(6, -14, 4, 70, [(0, '#fff4d6', 1), (0.55, '#f0d8a8', 1), (1, '#c9a878', 1)])); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()

def heat_waves(ctx, t, a=1.0, y0=700, y1=1050):
    ctx.set_line_width(3)
    for k in range(10):
        y = y0 + (y1 - y0) * k / 10.0
        ctx.set_source_rgba(1, 1, 1, 0.10 * a)
        ctx.move_to(-20, y)
        for x in range(-20, 1120, 30): ctx.line_to(x, y + 6 * math.sin(x / 40.0 + t * 3 + k))
        ctx.stroke()

def mamre(ctx, t, cam=0.0, dusk=0.0, night=0.0, sun_hi=True, tent_x=820, tent_lit=0.0):
    """Les chênes de Mamré à midi : grand chêne, tente d'Abraham."""
    canaan_bg(ctx, t, cam=cam, cl=0.6 if not night else 0.2, dusk=dusk, night=night)
    if sun_hi and dusk < 0.3: sun(ctx, 860 - cam * 0.05, 230, 80, t, 1.0)
    ctx.save(); ctx.translate(-cam, 0)
    oak(ctx, 220, 1100, 1.05, t, dusk=dusk, night=night, ph=0.2)
    tent(ctx, tent_x, 1062, 330, 210, t, dusk=dusk, night=night, lit=tent_lit)
    ctx.restore()

def mat_meal(ctx, x, y, t, u=1.0):
    """Le repas sous l'arbre : galettes, crème, lait (aucune viande visible)."""
    if u <= 0: return
    ctx.save(); ctx.translate(x, y)
    rr(ctx, -260, -20, 520, 60, 20); ctx.set_source(lg(0, -20, 0, 40, [(0, '#c9784a', 1), (1, '#a05a34', 1)])); ctx.fill()
    ctx.set_source_rgba(*hx('#e8c070', 0.6)); ctx.set_line_width(4)
    for k in range(-4, 5): ctx.move_to(k * 56, -18); ctx.line_to(k * 56, 38)
    ctx.stroke()
    items = [(-180, 'bread'), (-80, 'cream'), (20, 'milk'), (120, 'bread'), (200, 'milk')]
    for k, (ix, kind) in enumerate(items):
        v = back(clamp(u * 5 - k))
        if v <= 0: continue
        ctx.save(); ctx.translate(ix, -24); ctx.scale(v, v)
        if kind == 'bread':
            for j in range(3):
                ellipse_path(ctx, (j - 1) * 14, -8 - j * 6, 34, 12); ctx.set_source_rgba(*hx('#e0b060')); ctx.fill_preserve(); ctx.set_source_rgba(*hx('#8a5a2a', 0.6)); ctx.set_line_width(2); ctx.stroke()
        else:
            ctx.move_to(-30, -10); ctx.curve_to(-30, 30, 30, 30, 30, -10); ctx.close_path(); ctx.set_source_rgba(*hx('#c97a42')); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INKB, 0.6)); ctx.set_line_width(2); ctx.stroke()
            ellipse_path(ctx, 0, -10, 30, 8); ctx.set_source_rgba(*hx('#fffaf0' if kind == 'milk' else '#f6e8c0')); ctx.fill()
        ctx.restore()
    ctx.restore()

def basin(ctx, x, y, s=1.0, water=1.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse_path(ctx, 0, 0, 80, 22); ctx.set_source_rgba(*hx('#a8683a')); ctx.fill()
    ctx.move_to(-80, 0); ctx.curve_to(-70, 40, 70, 40, 80, 0); ctx.set_source_rgba(*hx('#8a5230')); ctx.fill()
    if water > 0:
        ellipse_path(ctx, 0, 0, 70 * water, 16 * water); ctx.set_source_rgba(*hx('#7fd0e0')); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(2); ellipse_path(ctx, 10 * math.sin(t * 2), -2, 30, 6); ctx.stroke()
    ctx.restore()

def flour_puff(ctx, x, y, t, t0, n=12):
    if t < t0: return
    u = clamp((t - t0) / 1.2)
    v = seeded(n * 2, 3)
    for i in range(n):
        px = x + (v[i * 2] - 0.5) * 160 * u; py = y - v[i * 2 + 1] * 120 * u
        ctx.set_source_rgba(1, 1, 1, 0.55 * (1 - u)); ctx.arc(px, py, 10 + 20 * u, 0, 2 * PI); ctx.fill()

def laugh_notes(ctx, x, y, t, a=1.0):
    """Petites bulles de rire (sans lettres) qui montent."""
    if a <= 0: return
    for k in range(4):
        u = (t * 0.8 + k / 4.0) % 1.0
        ctx.set_source_rgba(1, 1, 1, 0.8 * a * (1 - u)); ctx.arc(x + 30 * math.sin(u * 6 + k), y - 140 * u, 8 + 6 * u, 0, 2 * PI); ctx.fill()
        ctx.set_source_rgba(*hx(INKB, 0.5 * a * (1 - u))); ctx.set_line_width(2); ctx.arc(x + 30 * math.sin(u * 6 + k), y - 140 * u, 8 + 6 * u, 0, 2 * PI); ctx.stroke()

def abraham(ctx, x, y, s, t, **kw): draw_abram(ctx, x, y, s, t, **kw)
def sara(ctx, x, y, s, t, **kw): draw_sarai(ctx, x, y, s, t, **kw)

VIS = [(('#f4efe2', '#d9cfba'), 0.0), (('#ece4d4', '#cfc2a8'), 1.3), (('#f6f0e6', '#ddd2bf'), 2.6)]

# ================================================================ P01 accroche : trois visiteurs dans la chaleur du jour
def shot_P01(ctx, t, d):
    cam = 60 * ease(t / d)
    mamre(ctx, t, cam=cam)
    heat_waves(ctx, t, 1.0)
    for k, (col, ph) in enumerate(VIS):
        visitor(ctx, 160 + 110 * k - cam * 0.6 + 40 * min(t, 4.0), 860 + 10 * k, 0.32, t, ph=ph, facing=1, col=col, walk=1.0 if t < 4.0 else 0.0)
    abraham(ctx, 820 - cam, 830, 0.46, t, facing=-1, emotion='surprise' if t > 2.5 else 'calme', look=(-0.6, 0.0))
    laugh_notes(ctx, 980 - cam, 780, t, a=clamp((t - LT('n01', 'P01') - 3.6) / 0.5))
    ground_cover(ctx, 1210, t, 'grass', cam=cam)

# ================================================================ P02 nouveaux noms : Abraham et Sara
def shot_P02(ctx, t, d):
    mamre(ctx, t, cam=0, dusk=0.1)
    gold_light(ctx, 0.45, cx=540, cy=-300, t=t)
    for (x_, t0) in ((400, AT('n03', 'P02', 0.05)), (690, AT('n03', 'P02', 0.42))):
        u = clamp((t - t0) / 1.0)
        if u > 0:
            swirl(ctx, x_, 560, t, (1 - clamp((t - t0 - 1.6) / 0.8)) * u, r=140)
            if u < 1: burst(ctx, x_, 560, u, 120)
    abraham(ctx, 400, 790, 0.5, t, facing=1, emotion='joie', look=(0.5, -0.2), pose='open' if AT('n03', 'P02', 0.05) < t < AT('n03', 'P02', 0.4) else 'down')
    sara(ctx, 690, 810, 0.46, t, facing=-1, emotion='joie', look=(-0.5, -0.2), pose='wave' if AT('n03', 'P02', 0.42) < t < AT('n03', 'P02', 0.75) else 'down')
    ground_cover(ctx, 1210, t, 'grass', dusk=0.1)

# ================================================================ P03 assis à l'entrée de sa tente, pendant la chaleur du jour
def shot_P03(ctx, t, d):
    mamre(ctx, t, cam=0)
    heat_waves(ctx, t, 1.0)
    fan = math.sin(t * 6) * 0.3
    abraham(ctx, 800, 900, 0.46, t, facing=-1, emotion='calme', look=(-0.5, 0.1), pose=(-0.16, 0.12, 1.9 + fan, -1.4), lid=0.7)
    ground_cover(ctx, 1210, t, 'grass')

# ================================================================ P04 il leva les yeux : trois hommes debout près de lui
def shot_P04(ctx, t, d):
    mamre(ctx, t, cam=0)
    heat_waves(ctx, t, 0.6)
    for k, (col, ph) in enumerate(VIS):
        u = back(clamp((t - (AT('n05', 'P04', 0.55) + 0.18 * k)) / 0.5))
        if u <= 0: continue
        visitor(ctx, 170 + 150 * k, 840 + 60 * (1 - u), 0.42, t, ph=ph, facing=1, col=col, a=clamp(u * 2))
        if u < 1: burst(ctx, 170 + 150 * k, 760, u, 80)
    em = 'surprise' if t > AT('n05', 'P04', 0.5) else 'calme'
    abraham(ctx, 820, 860, 0.46, t, facing=-1, emotion=em, look=(-0.7, -0.1), pose='down' if t < AT('n05', 'P04', 0.6) else 'open')
    ground_cover(ctx, 1210, t, 'grass')

# ================================================================ P05 il court au-devant d'eux, se prosterne ; de l'eau, du repos sous l'arbre
def shot_P05(ctx, t, d):
    fr = lambda f: AT('n06', 'P05', f)
    mamre(ctx, t, cam=0)
    for k, (col, ph) in enumerate(VIS):
        sit = t > fr(0.75)
        visitor(ctx, 150 + 140 * k, 860 if not sit else 930, 0.42, t, ph=ph, facing=1, col=col, sit=sit)
    run = clamp((t - fr(0.0)) / (fr(0.3) - fr(0.0)))
    x = lerp(820, 640, ease(run))
    bow = clamp((t - fr(0.3)) / 0.4) * (1 - clamp((t - fr(0.55)) / 0.4))
    abraham(ctx, x, 830 + 140 * bow, 0.46, t, facing=-1, emotion='joie', look=(-0.7, 0.3 * bow), tilt=-0.45 * bow, pose='open' if bow < 0.3 else 'down')
    if t > fr(0.55):
        basin(ctx, 560, 1150, 1.0, water=clamp((t - fr(0.55)) / 0.6), t=t)
    ground_cover(ctx, 1215, t, 'grass')

# ================================================================ P06 « Vite, trois mesures de fleur de farine, pétris, et fais des gâteaux »
def shot_P06(ctx, t, d):
    fr = lambda f: AT('n07', 'P06', f)
    mamre(ctx, t, cam=200, tent_x=820 + 200, tent_lit=0.3)
    talk = 0.5 + 0.5 * math.sin(t * 10) if fr(0.42) < t < LE('n07', 'P06') else 0.0
    abraham(ctx, 380, 820, 0.48, t, facing=1, emotion='joie', look=(0.6, 0.0), pose='open' if talk > 0 else 'down', talk=talk)
    knead = t > fr(0.6)
    sara(ctx, 720, 860, 0.46, t, facing=-1, emotion='joie' if knead else 'surprise', look=(-0.4, 0.4) if knead else (-0.6, 0.0),
         pose=(-0.6, 1.6 + 0.3 * math.sin(t * 7), 0.6, -1.6 - 0.3 * math.sin(t * 7)) if knead else 'down')
    if knead:
        ellipse_path(ctx, 720, 1080, 150, 34); ctx.set_source_rgba(*hx('#a8683a')); ctx.fill()
        ellipse_path(ctx, 720 + 8 * math.sin(t * 7), 1066, 90, 26); ctx.set_source_rgba(*hx('#f2e2c0')); ctx.fill()
        flour_puff(ctx, 720, 1050, t, fr(0.62)); flour_puff(ctx, 700, 1050, t, fr(0.85))
    ground_cover(ctx, 1215, t, 'grass')

# ================================================================ P07 le repas sous l'arbre ; Abraham se tient à leurs côtés
def shot_P07(ctx, t, d):
    fr = lambda f: AT('n08', 'P07', f)
    mamre(ctx, t, cam=0)
    for k, (col, ph) in enumerate(VIS):
        visitor(ctx, 150 + 150 * k, 940, 0.4, t, ph=ph, facing=1, col=col, sit=True, eat=1.0 if t > fr(0.8) else 0.0)
    mat_meal(ctx, 330, 1120, t, u=clamp((t - fr(0.05)) / 2.0))
    abraham(ctx, 820, 840, 0.46, t, facing=-1, emotion='joie', look=(-0.6, 0.2), pose='hold' if t < fr(0.6) else 'down')
    ground_cover(ctx, 1225, t, 'grass')

# ================================================================ P08 « Où est Sara ? — Dans la tente. » « Sara, ta femme, aura un fils »
def shot_P08(ctx, t, d):
    n10 = LT('n10', 'P08'); fr = lambda f: AT('n10', 'P08', f)
    mamre(ctx, t, cam=0, tent_lit=0.2)
    for k, (col, ph) in enumerate(VIS):
        visitor(ctx, 150 + 150 * k, 940, 0.4, t, ph=ph, facing=1, col=col, sit=True)
    mat_meal(ctx, 330, 1120, t, u=1.0)
    point = AT('n09', 'P08', 0.55) < t < n10
    abraham(ctx, 640, 840, 0.46, t, facing=-1 if not point else 1, emotion='joie' if t < fr(0.6) else 'surprise', look=(-0.6, 0.0) if not point else (0.6, 0.0), pose='reach' if point else 'down')
    ub = back(clamp((t - fr(0.62)) / 0.7))
    if ub > 0:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 830, 760, 180 * ub, '#ffe39a', 0.55); ctx.set_operator(cairo.OPERATOR_OVER)
        draw_bebe(ctx, 830, 760, 1.4 * ub, t)
        if ub < 1: burst(ctx, 830, 760, ub, 110)
    ground_cover(ctx, 1225, t, 'grass')

# ================================================================ P09 Sara écoutait ; elle rit en elle-même
def shot_P09(ctx, t, d):
    n12 = LT('n12', 'P09'); fr = lambda f: AT('n12', 'P09', f)
    mamre(ctx, t, cam=420, tent_x=820 - 260, tent_lit=0.25)
    laugh = n12 < t < fr(0.75)
    shake = math.sin(t * 14) * 0.04 if laugh else 0.0
    sara(ctx, 540, 860, 0.5, t, facing=1, emotion='joie' if laugh else ('calme' if t < n12 else 'triste'), look=(0.6, 0.0) if t < n12 else (0.2, 0.2),
         pose='hand' if laugh else 'down', tilt=shake, lid=0.6 if laugh else 1.0)
    laugh_notes(ctx, 640, 700, t, a=1.0 if laugh else 0.0)
    if t > fr(0.75):
        thought(ctx, 300, 500, 300, 200, back(clamp((t - fr(0.75)) / 0.4)), trail=(470, 700))
        ctx.save(); thought_clip(ctx, 300, 500, 300, 200, back(clamp((t - fr(0.75)) / 0.4)))
        abraham(ctx, 300, 480, 0.18, t, facing=1, emotion='calme', look=(0.2, 0.0))
        ctx.restore()
    ground_cover(ctx, 1215, t, 'grass')

# ================================================================ P10 l'Éternel dit : « Pourquoi donc Sara a-t-elle ri ? Y a-t-il rien qui soit étonnant… »
def shot_P10(ctx, t, d):
    fr = lambda f: AT('g01', 'P10', f)
    mamre(ctx, t, cam=0, tent_lit=0.3)
    gl = clamp((t - (LT('n13', 'P10') - 0.2)) / 1.2)
    gold_light(ctx, 0.8 * gl, cx=540, cy=-260, t=t)
    gold_motes(ctx, t, 0.6 * gl, n=36, seed=11, region=(0, 0, W, 1100), up=False)
    peek = clamp((t - fr(0.1)) / 0.6)
    sara(ctx, 900, 900 + 40 * (1 - peek), 0.38, t, facing=-1, emotion='surprise', look=(-0.6, 0.0), pose='hand')
    abraham(ctx, 470, 810, 0.52, t, facing=1, emotion='surprise' if t < fr(0.35) else 'joie', look=(0.0, -0.6) if t < fr(0.7) else (0.7, 0.0))
    if t > fr(0.35): sparkles(ctx, t, fr(0.35), n=26, seed=12, region=(120, 300, 960, 900))
    ub = back(clamp((t - fr(0.75)) / 0.7))
    if ub > 0:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 700, 520, 170 * ub, '#ffe39a', 0.55); ctx.set_operator(cairo.OPERATOR_OVER)
        draw_bebe(ctx, 700, 520, 1.3 * ub, t)
    ground_cover(ctx, 1215, t, 'grass')

# ================================================================ P11 « Je n'ai pas ri. » — « Au contraire, tu as ri. »
def shot_P11(ctx, t, d):
    g0 = LT('g02', 'P11'); fr = lambda f: AT('n14', 'P11', f)
    mamre(ctx, t, cam=0, tent_lit=0.3)
    gl = clamp((t - (g0 - 0.4)) / 0.8)
    gold_light(ctx, 0.6 * gl, cx=540, cy=-260, t=t)
    shake = math.sin(t * 9) * 0.08 if fr(0.0) < t < fr(0.4) else 0.0
    em = 'peur' if fr(0.3) < t < g0 + 0.8 else ('joie' if t > g0 + 1.4 else 'calme')
    sara(ctx, 650, 840, 0.5, t, facing=-1, emotion=em, look=(-0.4, 0.0) if t < g0 else (-0.2, 0.4), tilt=shake, pose='down' if t < g0 + 1.4 else 'hand')
    abraham(ctx, 330, 820, 0.48, t, facing=1, emotion='joie' if t > g0 + 1.4 else 'calme', look=(0.6, 0.0))
    if t > g0 + 1.4: laugh_notes(ctx, 720, 700, t, a=clamp((t - g0 - 1.4) / 0.5))
    ground_cover(ctx, 1215, t, 'grass')

# ================================================================ P12 le quiz gratuit (lien dans le commentaire)
def shot_P12(ctx, t, d):
    fr = lambda f: AT('n15', 'P12', f)
    mamre(ctx, t, cam=0, dusk=0.6, sun_hi=False, tent_lit=0.6)
    abraham(ctx, 140, 880, 0.34, t, facing=1, emotion='joie', pose='wave' if fr(0.0) < t < fr(0.25) else 'down', look=(0.6, -0.1))
    quiz_card(ctx, 560, 690, t, (t - fr(0.25)) / 0.6, picked=clamp((t - fr(0.6)) / 0.4))
    if t > fr(0.6): sparkles(ctx, t, fr(0.6), n=16, seed=3, region=(320, 520, 860, 900))
    comment_arrow(ctx, t, (t - fr(0.78)) / 0.5, x=880, y=1080)
    ground_cover(ctx, 1210, t, 'grass', dusk=0.6)

# ================================================================ P13 le soir à Mamré : abonne-toi… et toi, y a-t-il quelque chose de trop étonnant pour Dieu ?
def shot_P13(ctx, t, d):
    ans = TL.M['answer'] - TL.M['P13']
    mamre(ctx, t, cam=0, dusk=1.0, night=0.6, sun_hi=False, tent_lit=0.9)
    stars_field(ctx, t, 120, 33, (0, -100, W, 760), a=0.5 + 0.5 * clamp((t - ans) / 1.0), rmin=2, rmax=6)
    campfire(ctx, 540, 1080, 0.9, t)
    sara(ctx, 380, 860, 0.44, t, facing=1, emotion='joie', look=(0.5, -0.2))
    abraham(ctx, 700, 840, 0.46, t, facing=-1, emotion='joie', look=(-0.5, -0.2), pose='down' if t < ans else blend_pose('down', 'open', clamp((t - ans) / 0.8)))
    if t > ans: sparkles(ctx, t, ans, n=20, seed=9, region=(200, 400, 880, 900))
    ground_cover(ctx, 1215, t, 'grass', dusk=1.0, night=0.6)

SHOT_FN = {n: globals()['shot_' + n] for n in ['P%02d' % i for i in range(1, 14)]}
