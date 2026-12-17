"""Épisode 11 — Genèse 8.1-22 : plans dessinés (P01..P14).
Style « viral » : Noé et les siens, l'arche posée sur les montagnes d'Ararat, la colombe (draw_colombe), le corbeau (draw_corbeau),
la feuille d'olivier ; Dieu jamais représenté (lumière dorée seulement) ; soleil et lune sans visage ; aucun zoom (plans fixes)."""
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


# ================================================================ épisode 11 (Genèse 8) : décors et aides
def hexmix(a, b, u):
    c = mixc(a, b, clamp(u)); return '#%02x%02x%02x' % tuple(int(round(v * 255)) for v in c[:3])

def sky_k(ctx, k=1.0, dusk=0.0, night=0.0):
    """Ciel : k = 0 tempête … 1 ciel clair ; dusk = soir ; night = nuit."""
    c = [hexmix(hexmix(a, b, k), d, dusk) for a, b, d in (('#1e2234', '#4fa6df', '#2c3a7a'), ('#3a4256', '#9fd4ee', '#c4708a'), ('#5a6272', '#fff1d0', '#ffc08a'))]
    if night > 0: c = [hexmix(x, y, night) for x, y in zip(c, ('#0b1230', '#16204a', '#2a3566'))]
    sky_fill(ctx, 1000, tuple(c))

def calm_sea(ctx, t, level, k=1.0, amp=6):
    sea(ctx, level, -100, W + 100, t, deep=hexmix('#16304a', '#1d5f88', k), top=hexmix('#3a6a8a', '#5bb4d4', k), crest=hexmix('#bcd8e8', '#effaff', k), amp=amp)

def peak(ctx, x, top, base, w):
    h = base - top
    ctx.move_to(x - w, base); ctx.curve_to(x - w * 0.55, base - h * 0.45, x - w * 0.2, top + h * 0.14, x, top)
    ctx.curve_to(x + w * 0.2, top + h * 0.16, x + w * 0.6, base - h * 0.4, x + w, base); ctx.close_path()
    ctx.set_source(lg(0, top, 0, base, [(0, '#a5a2ad', 1), (1, '#6c6a78', 1)])); ctx.fill_preserve(); _outline(ctx, 3)

PEAKS = ((110, 950, 190), (975, 962, 200), (300, 992, 170), (790, 978, 170))   # (x, pointe, demi-largeur) : se découvrent quand l'eau baisse
YP = 930      # replat rocheux où l'arche s'arrête

def plateau(ctx, x, y):
    ctx.move_to(x - 460, 1700); ctx.curve_to(x - 420, y + 200, x - 360, y + 50, x - 270, y + 8)
    ctx.curve_to(x - 130, y - 6, x + 130, y - 6, x + 270, y + 8)
    ctx.curve_to(x + 360, y + 50, x + 420, y + 200, x + 460, 1700); ctx.close_path()
    ctx.set_source(lg(0, y, 0, y + 420, [(0, '#aaa296', 1), (1, '#6b6358', 1)])); ctx.fill_preserve(); _outline(ctx, 3)
    for dx, dy, rw, rh in ((-250, 40, 40, 14), (230, 46, 46, 15), (-90, 60, 30, 10), (310, 110, 36, 13), (-330, 120, 40, 13)):
        rock(ctx, x + dx, y + dy, rw, rh)

def ararat_back(ctx, t, k=1.0, dusk=0.0, night=0.0, clouds_a=0.9, show_peaks=True, hills=0.0):
    """Ciel, nuages, sommets lointains et replat de l'arche (la mer et l'arche se dessinent après)."""
    sky_k(ctx, k, dusk, night)
    if night > 0.2: stars_field(ctx, t, 26, 31, (0, 240, W, 760), a=clamp(night * 1.3))
    if clouds_a > 0: clouds(ctx, [(120, 380, 0.8, 6), (700, 470, 0.65, 5), (1150, 330, 0.7, 7)], t, a=clouds_a * (1 - 0.6 * night))
    if hills > 0: ctx.push_group(); far_hills(ctx, dy=90, col='#8fbb88'); ctx.pop_group_to_source(); ctx.paint_with_alpha(hills)
    if show_peaks:
        for (x, top, w) in PEAKS: peak(ctx, x, top, 1500, w)
    plateau(ctx, 540, YP)

def ripple(ctx, x, y, t, a=1.0, n=3):
    """Cercles sur l'eau sous un oiseau qui rase la mer."""
    for i in range(n):
        u = (t * 0.8 + i / n) % 1.0
        ctx.set_source_rgba(1, 1, 1, 0.5 * a * (1 - u)); ctx.set_line_width(3); ellipse_path(ctx, x, y, 30 + 70 * u, 8 + 18 * u); ctx.stroke()

def crossing(fn, y, t0=0.0, t1=14.0):
    """Premier instant où fn(t) >= y (pour déclencher un effet quand l'eau découvre un sommet)."""
    t_ = t0
    while t_ < t1:
        if fn(t_) >= y: return t_
        t_ += 0.05
    return t1

def ark_pt(x, y, s, rot, px, py):
    c, sn = math.cos(rot), math.sin(rot)
    return x + (px * c - py * sn) * s, y + (px * sn + py * c) * s

def ark_rest(ctx, t, x, y, s, rot=0.0, faces=0, shutter=1.0, em='calme', wave=0.0, look=(0.0, 0.2), door=0.0, held=0.0, pose=None, glow_a=0.4, held_leaf=0.0):
    """L'arche posée (sans tangage) ; fenêtre qui s'ouvre (shutter 0..1) ; held : une colombe dans les mains de Noé."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    draw_arche(ctx, 0, 0, s, t, door=door)
    ctx.save(); ctx.scale(s, s)
    rr(ctx, -133, -500, 267, 123, 16); ctx.set_source_rgba(*hx('#2a1c10')); ctx.fill_preserve(); ctx.save(); ctx.clip()
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 0, -440, 160, '#ffd877', glow_a * clamp(shutter * 2)); ctx.set_operator(cairo.OPERATOR_OVER)
    if faces and shutter > 0.05:
        if faces > 1: draw_femme_noe(ctx, 62, -428, 0.29, t, facing=-1, emotion=em, look=(0.3, 0.2), ph=0.7)
        if pose is None: pose = blend_pose('down', 'hold', held) if held > 0 else blend_pose('down', 'wave_out', wave)
        draw_noe(ctx, -50 if faces > 1 else 0, -433, 0.32, t, facing=1, emotion=em, look=look, pose=pose)
    if held > 0: draw_colombe(ctx, 46, -402, 0.4 * back(held), t, facing=-1, flying=False, emotion='joie', leaf=held_leaf)
    if shutter < 1:
        oy = -shutter * 130
        rr(ctx, -133, -500 + oy, 267, 123, 12); ctx.set_source(lg(0, -500 + oy, 0, -377 + oy, [(0, '#b8844e', 1), (1, '#8a5a30', 1)])); ctx.fill_preserve(); _outline(ctx, 3)
        ctx.set_line_width(3); ctx.set_source_rgba(0, 0, 0, 0.25)
        for j in range(1, 4): ctx.move_to(-133, -500 + oy + j * 31); ctx.line_to(134, -500 + oy + j * 31); ctx.stroke()
        ctx.arc(0, -440 + oy, 7, 0, 2 * PI); ctx.set_source_rgba(*hx('#4a3420')); ctx.fill()
    ctx.restore()
    rr(ctx, -133, -500, 267, 123, 16); ctx.set_line_width(8); ctx.set_source_rgba(*hx('#6a4220')); ctx.stroke()
    ctx.restore(); ctx.restore()

def cr(p0, p1, p2, p3, u):
    return 0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3)

def track(t, keys):
    """Trajectoire lisse par points (t, x, y, s) ; renvoie (x, y, s, vx)."""
    if t <= keys[0][0]: k = keys[0]; return k[1], k[2], k[3], 0.0
    if t >= keys[-1][0]: k = keys[-1]; return k[1], k[2], k[3], 0.0
    i = 0
    while keys[i + 1][0] < t: i += 1
    k0, k1, k2, k3 = keys[max(i - 1, 0)], keys[i], keys[i + 1], keys[min(i + 2, len(keys) - 1)]
    u = (t - k1[0]) / (k2[0] - k1[0])
    v = [cr(k0[j], k1[j], k2[j], k3[j], u) for j in (1, 2, 3)]
    vx = cr(k0[1], k1[1], k2[1], k3[1], min(u + 0.03, 1.0)) - cr(k0[1], k1[1], k2[1], k3[1], max(u - 0.03, 0.0))
    return v[0], v[1], v[2], vx

def fly_bird(ctx, t, keys, kind='colombe', leaf=0.0, ph=0.0, em='joie', face=None):
    """Colombe ou corbeau qui vole le long de `keys` (visible seulement entre la première et la dernière clé)."""
    if t < keys[0][0] or t > keys[-1][0]: return None
    x, y, s, vx = track(t, keys); y += 5 * math.sin(t * 6 + ph)
    f = face if face is not None else (1 if vx >= 0 else -1)
    if kind == 'colombe': draw_colombe(ctx, x, y, s, t, facing=f, emotion=em, ph=ph, leaf=leaf)
    else: draw_corbeau(ctx, x, y, s, t, facing=f, emotion='calme', ph=ph)
    return x, y, s

def wind_streaks(ctx, t, a, seed=11, region=(0, 300, W, 900)):
    """« Dieu fit passer un vent sur la terre » : traînées de vent qui balayent le ciel."""
    if a <= 0: return
    x0, y0, x1, y1 = region; v = seeded(60, seed); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    span = x1 - x0 + 700
    for i in range(14):
        p, q, c, e = v[i * 4:i * 4 + 4]
        sp = 700 + 500 * c; L = 170 + 170 * e
        x = x0 + (p * span + t * sp) % span - 350; y = y0 + q * (y1 - y0)
        al = a * 0.6 * math.sin(clamp((x - x0 + 350) / span) * PI)
        ctx.set_line_width(4 + 3 * c); ctx.set_source_rgba(1, 1, 1, al)
        ctx.move_to(x - L, y + 8 * math.sin(t * 2 + i)); ctx.curve_to(x - L * 0.5, y - 22, x - L * 0.2, y + 16, x, y); ctx.stroke()
        ctx.arc(x + 12, y - 9, 11, PI * 0.55, PI * 2.1); ctx.stroke()

def day_phase(u):
    """Phase 0..1 d'un jour : (crépuscule, nuit)."""
    n = 0.5 - 0.5 * math.cos(u * 2 * PI); return clamp(4 * n * (1 - n)) * 0.9, n * n

def sun_moon_phase(u):
    """Un jour entier calé sur day_arcs : le soleil fait sa demi-arche (u 0..0.5), la lune la sienne (0.5..1).
    Retourne (crépuscule, nuit) : jour clair au début, crépuscule au coucher du soleil, nuit pleine à la lune, aube à la fin."""
    up = ease(clamp((u - 0.38) / 0.17)); down = ease(clamp((u - 0.82) / 0.18))
    tri = lambda c, w: max(0.0, 1 - abs(u - c) / w)
    return 0.9 * clamp(tri(0.47, 0.14) + tri(0.93, 0.10)), up * (1 - down)

def day_arcs(ctx, t, u, y0=560, hgt=320):
    """u = jours écoulés : soleil le jour, lune la nuit (sans visage)."""
    if u <= 0: return
    h = u * 2; k = int(h); f = h - k
    al = math.sin(f * PI) ** 0.4
    (sun if k % 2 == 0 else moon)(ctx, lerp(100, 980, f), y0 - hgt * math.sin(f * PI), 40 if k % 2 == 0 else 34, t, a=al)

def altar_stones(ctx, x, y, s, u):
    """Les pierres de l'autel s'empilent une à une (u 0..1)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k, (ox, oy, w, h) in enumerate([(-80, -40, 80, 50), (0, -40, 80, 50), (80, -40, 80, 50), (-40, -90, 80, 50), (40, -90, 80, 50)]):
        q = back(clamp(u * 5 - k))
        if q <= 0: continue
        yy = oy - 260 * (1 - q)
        rr(ctx, ox - w / 2, yy - h / 2, w, h, 16); ctx.set_source(lg(0, yy - h / 2, 0, yy + h / 2, [(0, '#b3a493', 1), (1, '#857565', 1)])); ctx.fill_preserve(); _outline(ctx, 2.5)
    ctx.restore()

def ark_open_top(ctx, t, x, y, s, u, noe_u=0.0, em='surprise', look=(0.7, -0.15)):
    """Noé ôte la couverture (le toit) de l'arche : u 0..1 pour le toit, noe_u pour Noé qui se dresse dans l'ouverture."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save()
    if u > 0: ctx.rectangle(-1000, -450, 2000, 1500); ctx.clip()
    draw_arche(ctx, 0, 0, 1.0, t, door=0.0)
    ctx.restore()
    if u > 0:
        rr(ctx, -384, -462, 768, 22, 6); ctx.set_source_rgba(*hx('#2a1c10')); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 0, -450, 300, '#ffd877', 0.35 * clamp(u * 2)); ctx.set_operator(cairo.OPERATOR_OVER)
        if noe_u > 0:
            ctx.save(); ctx.rectangle(-420, -800, 840, 350); ctx.clip()
            draw_noe(ctx, 0, lerp(-360, -535, ease(noe_u)), 0.5, t, facing=1, emotion=em, look=look, pose='down')
            ctx.restore()
        v = ease(u); a = 1 - clamp((u - 0.7) / 0.3)
        if a > 0:
            ctx.save(); ctx.translate(560 * v, -260 * v); ctx.rotate(0.55 * v)
            ctx.move_to(-420, -450); ctx.line_to(0, -560); ctx.line_to(420, -450); ctx.close_path()
            ctx.set_source_rgba(*hx('#7a4f28', a)); ctx.fill_preserve(); ctx.set_line_width(3); ctx.set_source_rgba(*hx(INK, 0.35 * a)); ctx.stroke()
            ctx.restore()
    ctx.restore()

def person_out(ctx, t, ta, who, x0, y0, x1, y1, s=0.24, dur=3.4, em='joie'):
    """Une personne sort de l'arche et s'éloigne en marchant (apparaît à la porte, disparaît au loin)."""
    u = (t - ta) / dur
    if u <= 0 or u >= 1.2: return
    x = lerp(x0, x1, clamp(u)); y = lerp(y0, y1, clamp(u)); a = clamp(u / 0.1) * (1 - clamp((u - 1.0) / 0.2))
    ctx.push_group()
    if who == 'noe': draw_noe(ctx, x, y, s, t, facing=1, emotion=em)
    elif who == 'femme': draw_femme_noe(ctx, x, y, s, t, facing=1, emotion=em)
    elif isinstance(who, str): draw_fils_noe(ctx, who, x, y, s, t, facing=1, emotion=em)
    else: draw_belle_fille(ctx, who, x, y, s, t, facing=1, emotion=em)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)

def pair_out(ctx, t, t0, kind, y, s, speed=170, x0=620):
    """Deux animaux sortent de l'arche et marchent vers la droite."""
    x = x0 + (t - t0) * speed
    if t < t0 or x > 1500: return
    ctx.push_group()
    for k in range(2):
        xx = x - k * 170 * s
        if kind == 'mouton': draw_mouton(ctx, xx, y, s * (1 - 0.15 * k), t, facing=1, walk=1.0, ph=k)
        elif kind == 'lion': draw_lion(ctx, xx, y, s, t, facing=1, walk=1.0, mane=k == 0, ph=k)
        elif kind == 'lapin': draw_lapin(ctx, xx, y, s, t, facing=1, hop=((t * 1.6 + k * 0.4) % 1.0), ph=k)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(clamp((t - t0) / 0.5))

def land_sky(k=1.0, dusk=0.0, night=0.0):
    return lambda c: sky_k(c, k, dusk, night)

def sun_beam(ctx, a, x=760, t=0):
    """Rayon de soleil qui perce les nuages (ciel qui s'éclaircit)."""
    if a <= 0: return
    ctx.set_operator(cairo.OPERATOR_ADD)
    ctx.set_source(lg(x, 0, x - 160, 980, [(0, '#ffeeb0', 0.4 * a), (1, '#ffeeb0', 0)]))
    ctx.move_to(x - 70, 0); ctx.line_to(x + 90, 0); ctx.line_to(x - 40, 980); ctx.line_to(x - 330, 980); ctx.close_path(); ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER)

# ================================================================ plans
AX, AY, AS = 540, YP + 8, 0.72          # l'arche posée sur le replat d'Ararat (bas de la coque, échelle)
WX, WY = AX, AY - 440 * AS              # centre de la fenêtre à l'écran

def geysers(ctx, t, u, L):
    """Les sources de l'abîme qui jaillissent de la mer (elles se referment)."""
    if u <= 0: return
    for k, x in enumerate([90, 330, 760, 990]):
        h = 260 * ease(u) * (0.8 + 0.2 * math.sin(t * 6 + k))
        for i in range(14):
            ph = (t * 1.5 + i / 14) % 1.0; ang = -PI / 2 + (i - 6.5) * 0.06
            px = x + math.cos(ang) * h * ph * 0.5; py = L - math.sin(-ang) * h * ph + 300 * ph * ph * 0.3
            ctx.set_source_rgba(0.75, 0.88, 1, 0.8 * (1 - ph)); ctx.arc(px, py, 9 - 4 * ph, 0, 2 * PI); ctx.fill()

def L4(t):
    """Niveau de l'eau dans le plan P04 : l'arche descend, se pose, puis les sommets se découvrent."""
    if t < 4.4: return 760 + 175 * (t / 4.4)
    if t < 6.4: return 935 + 25 * ((t - 4.4) / 2.0)
    return 960 + 92 * ease((t - 6.4) / 3.2)

def shot_P01(ctx, t, d):
    """Accroche : au soir, une colombe revient vers l'arche avec une feuille verte dans le bec."""
    n1 = LT('n01', 'P01'); D1 = SP('n01'); n2 = LT('n02', 'P01')
    ararat_back(ctx, t, k=1.0, dusk=0.9, night=0.1)
    ark_rest(ctx, t, AX, AY, AS, faces=1, em='surprise' if t > n1 + 0.75 * D1 else 'calme', look=(0.7, -0.1), glow_a=0.6)
    calm_sea(ctx, t, 1060, k=0.8)
    keys = [(0.0, 940, 380, 0.85), (1.5, 880, 430, 0.75), (3.0, 780, 490, 0.62), (4.4, 720, 540, 0.52), (5.6, 700, 548, 0.5), (8.7, 696, 546, 0.5)]
    pos = fly_bird(ctx, t, keys, leaf=1.0, face=-1, em='joie')
    if pos:
        x, y, s = pos
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x - 130 * s, y - 8 * s, 70 * (0.7 + 0.3 * math.sin(t * 5)), '#d6f08a', 0.55); ctx.set_operator(cairo.OPERATOR_OVER)
        if t > n2: sparkles(ctx, t, n2, n=12, seed=7, region=(x - 240 * s, y - 90, x - 60 * s, y + 50), decay=0.7)

def shot_P02(ctx, t, d):
    """« Dieu se souvint de Noé » : lumière dorée sur l'arche ; il fit passer un vent : le ciel se dégage."""
    n3 = LT('n03', 'P02'); D3 = SP('n03')
    k = 0.15 + 0.4 * ease((t - (n3 + 3.4)) / 3.4)
    sky_k(ctx, k)
    clouds(ctx, [(100, 360, 0.9, 20), (650, 440, 0.8, 26), (1150, 320, 0.9, 18)], t, a=0.5 + 0.35 * k, dx=-160 * ease((t - 3.5) / 4.0))
    gold_light(ctx, 0.7 * ease((t - (n3 + 1.0)) / 1.0) * (1 - 0.45 * ease((t - (n3 + 4.4)) / 1.6)), t=t)
    wind_streaks(ctx, t, ease((t - (n3 + 3.5)) / 0.6) * (1 - ease((t - (d - 1.3)) / 1.0)))
    bob = 8 * math.sin(t * 1.2); rot = 0.03 * math.sin(t * 0.9)
    ark_rest(ctx, t, AX, 710 + bob, AS, rot=rot, faces=2, em='joie' if t > n3 + 1.6 else 'calme', glow_a=0.5)
    calm_sea(ctx, t, 700, k=0.15 + 0.5 * ease((t - (n3 + 3.4)) / 3.4), amp=lerp(14, 6, ease((t - (n3 + 3.5)) / 3.0)))
    rain(ctx, t, a=0.5 * (1 - ease((t - 0.2) / 1.4)), n=90)
    if t > n3 + 1.0: sparkles(ctx, t, n3 + 1.0, n=16, seed=21, region=(300, 380, 800, 640), decay=0.5)

def shot_P03(ctx, t, d):
    """Les sources de l'abîme et les écluses des cieux se ferment ; la pluie cesse ; les eaux se retirent peu à peu."""
    n4 = LT('n04', 'P03'); D4 = SP('n04')
    L = 700 + 60 * ease((t - 4.0) / 3.8)
    k = 0.2 + 0.7 * ease((t - 2.4) / 3.6)
    sky_k(ctx, k)
    clouds(ctx, [(60, 360, 0.9, 14), (640, 450, 0.8, 17), (1160, 330, 0.9, 12)], t, a=0.9 - 0.4 * ease((t - 3.0) / 3.0), dx=-200 * ease((t - 2.5) / 5.0))
    sun_beam(ctx, ease((t - 3.2) / 1.4) * 0.9, t=t)
    ark_rest(ctx, t, AX, L + 10 + 8 * math.sin(t * 1.2), AS, rot=0.03 * math.sin(t * 0.9), faces=2, em='joie')
    calm_sea(ctx, t, L, k=0.4 + 0.5 * ease((t - 2.4) / 3.6), amp=7)
    geysers(ctx, t, 1 - ease((t - (n4 + 0.9)) / 1.4), L)
    rain(ctx, t, a=0.8 * (1 - ease((t - (n4 + 2.2)) / 1.6)), n=140)
    if 2.0 < t < 3.4: splash(ctx, 90, L, (t - 2.0) / 1.4, 0.6); splash(ctx, 990, L, (t - 2.1) / 1.4, 0.6)

def shot_P04(ctx, t, d):
    """« L'arche s'arrêta sur les montagnes d'Ararat » ; puis les sommets des montagnes apparaissent."""
    n6 = LT('n06', 'P04'); D6 = SP('n06')
    L = L4(t); tl = crossing(lambda q: L4(q) + 10, AY, 0.0, 6.0)
    ararat_back(ctx, t, k=0.9, clouds_a=0.85)
    ph = t - tl; fl = 1 - ease(ph / 0.5) if ph > 0 else 1.0
    bump_ = math.exp(-max(ph, 0) * 4) * math.sin(max(ph, 0) * 20) if ph > 0 else 0.0
    ay = min(L + 10, AY) + 8 * math.sin(t * 1.2) * fl + 4 * bump_
    ark_rest(ctx, t, AX, ay, AS, rot=0.03 * math.sin(t * 0.9) * fl + 0.018 * bump_, faces=2, em='surprise' if 0 < ph < 1.4 else 'joie')
    calm_sea(ctx, t, L, k=0.9, amp=6)
    if ph > 0: dirt_burst(ctx, AX - 190, AY, (ph - 0.05) / 0.9, 0.7); dirt_burst(ctx, AX + 200, AY, (ph - 0.1) / 0.9, 0.7)
    for (px, top, w) in PEAKS:
        te = crossing(L4, top, 0.0, 14.0)
        if te < 13.0: burst(ctx, px, top - 10, (t - te) / 0.9, 90, n=10); sparkles(ctx, t, te, n=6, seed=int(px), region=(px - 80, top - 120, px + 80, top - 10), decay=0.9)

def shot_P05(ctx, t, d):
    """Quarante jours après (jours qui passent), Noé ouvre la fenêtre de l'arche ; il lâche un corbeau, qui part et revient."""
    ph = 1.9 * clamp(t / 3.0); fade = 1 - ease((t - 2.7) / 0.6)
    dus, ngt = day_phase(ph % 1.0); dus *= fade; ngt *= fade
    ararat_back(ctx, t, k=1.0, dusk=dus, night=ngt)
    if t < 3.0: day_arcs(ctx, t, ph)
    sh = ease((t - 3.0) / 0.9)
    ark_rest(ctx, t, AX, AY, AS, faces=1, shutter=sh, em='calme', look=(0.7, -0.1))
    calm_sea(ctx, t, 1050, k=0.9, amp=5)
    keys = [(4.3, 540, 628, 0.22), (4.9, 650, 570, 0.4), (6.0, 860, 440, 0.48), (7.0, 990, 480, 0.36), (7.7, 850, 530, 0.4), (8.5, 690, 560, 0.44), (9.0, 760, 520, 0.42)]
    fly_bird(ctx, t, keys, kind='corbeau')

def sev_suns(ctx, t, t0, step, hold, fade=0.4):
    """Sept petits soleils qui s'allument un à un (sept jours)."""
    for k in range(7):
        ta = t0 + k * step; u = back((t - ta) / 0.35)
        a = clamp((t - ta) / 0.2) * (1 - clamp((t - (t0 + hold)) / fade))
        if a > 0: sun(ctx, 150 + k * 130, 330, 26 * u, t, a=a)

def shot_P06(ctx, t, d):
    """Première colombe : elle sort, ne trouve où se poser (de l'eau partout), revient ; Noé la prend et la fait rentrer."""
    ararat_back(ctx, t, k=1.0)
    held = max(ease(t / 0.4) * (1 - ease((t - 1.1) / 0.3)), ease((t - 11.6) / 0.5))
    pz = blend_pose('down', 'reach', ease((t - 10.2) / 0.6)) if 10.2 < t < 11.6 else None
    ark_rest(ctx, t, AX, AY, AS, faces=1, em='calme' if t < 11.5 else 'joie', look=(0.7, -0.1), held=held, pose=pz)
    calm_sea(ctx, t, 1055, k=0.9, amp=5)
    keys = [(1.3, 540, 628, 0.22), (2.0, 640, 570, 0.4), (3.0, 820, 450, 0.5), (4.2, 980, 560, 0.46), (5.2, 900, 840, 0.5), (6.0, 760, 1130, 0.58),
            (6.9, 500, 1090, 0.58), (7.8, 220, 1130, 0.56), (8.7, 120, 900, 0.46), (9.4, 200, 700, 0.42), (10.2, 380, 640, 0.4), (10.9, 480, 625, 0.36), (11.5, 548, 618, 0.24)]
    if t < 11.5: fly_bird(ctx, t, keys, em='surprise' if 6.2 < t < 7.4 else 'joie')
    for rx, rt in ((700, 6.0), (440, 6.9), (250, 7.6)):
        if abs(t - rt) < 0.9: ripple(ctx, rx, 1175, t, a=1 - abs(t - rt) / 0.9)

def shot_P07(ctx, t, d):
    """Seconde colombe : sept jours ; elle sort, puis revient le soir avec une feuille d'olivier ; Noé comprend."""
    dus = 0.9 * ease((t - 3.8) / 2.0) * (1 - ease((t - 9.5) / 2.0) * 0.0)
    ararat_back(ctx, t, k=1.0, dusk=dus, night=0.08 * dus)
    sev_suns(ctx, t, 0.3, 0.3, 2.7)
    held = max(ease((t - 2.7) / 0.4) * (1 - ease((t - 3.2) / 0.3)), ease((t - 8.4) / 0.5))
    pz = blend_pose('down', 'reach', ease((t - 6.8) / 0.6)) if 6.8 < t < 8.4 else None
    ark_rest(ctx, t, AX, AY, AS, faces=1, em='joie' if t > 8.4 else 'calme', look=(0.7, -0.1), held=held, pose=pz, held_leaf=1.0, glow_a=0.4 + 0.3 * dus)
    calm_sea(ctx, t, 1075, k=0.9 - 0.2 * dus, amp=5)
    fly_bird(ctx, t, [(3.1, 540, 628, 0.22), (3.8, 650, 570, 0.4), (4.6, 900, 470, 0.46), (5.4, 1150, 430, 0.4)])
    pos = fly_bird(ctx, t, [(5.0, 1150, 360, 0.6), (6.0, 900, 430, 0.6), (7.0, 720, 520, 0.52), (7.8, 600, 585, 0.4), (8.4, 548, 618, 0.24)], leaf=1.0, face=-1)
    if pos:
        x, y, s = pos
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x - 130 * s, y - 8 * s, 70, '#d6f08a', 0.55); ctx.set_operator(cairo.OPERATOR_OVER)
    if t > 8.6:
        sparkles(ctx, t, 8.6, n=22, seed=33, region=(340, 420, 740, 760), decay=0.45)
        burst(ctx, WX, WY, (t - 8.6) / 0.9, 150, n=12)

def shot_P08(ctx, t, d):
    """Troisième envol : sept jours encore ; elle part et ne revient plus ; au loin, des collines vertes."""
    ararat_back(ctx, t, k=1.0, hills=0.85 * ease((t - 3.5) / 3.0))
    sev_suns(ctx, t, 0.2, 0.24, 1.9, 0.3)
    held = ease((t - 1.6) / 0.4) * (1 - ease((t - 2.2) / 0.3))
    ark_rest(ctx, t, AX, AY, AS, faces=1, em='calme', look=(0.8, -0.1) if t > 2.5 else (0.0, 0.2), held=held)
    calm_sea(ctx, t, 1100, k=0.95, amp=4)
    fly_bird(ctx, t, [(2.3, 540, 628, 0.22), (3.0, 650, 560, 0.4), (4.0, 860, 470, 0.4), (5.2, 1000, 440, 0.3), (6.4, 1160, 420, 0.2)])

def shot_P09(ctx, t, d):
    """Noé ôte la couverture de l'arche et regarde : la surface de la terre avait séché."""
    n13 = LT('n13', 'P09'); D = SP('n13')
    ararat_back(ctx, t, k=1.0, hills=0.85)
    ark_open_top(ctx, t, AX, AY, AS, ease((t - 0.3) / 1.3), noe_u=ease((t - 1.5) / 0.8), em='surprise' if t < 2.8 else 'joie')
    calm_sea(ctx, t, 1100, k=0.95, amp=4)
    a = ease((t - 2.9) / 0.9)
    if a > 0:
        ctx.push_group()
        meadow(ctx, t, sky=land_sky(1.0, 0.0), flowers=False, lake=False)
        sun(ctx, 820, 400, 46, t, a=0.95)
        birds_flying(ctx, t, [('ciel', 300, 520, 160, 40, 0.5, 0.2), ('soleil', 760, 640, 150, 30, -0.45, 0.2)])
        for k in range(3): butterfly(ctx, 200 + 330 * k + 40 * math.sin(t * 1.3 + k), 1020 + 30 * math.sin(t * 1.1 + k * 2), t, col=['#ffb3c7', '#ffd23f', '#ffffff'][k], s=1.3, ph=k)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
        sparkles(ctx, t, 2.9, n=22, seed=41, region=(80, 500, 1000, 1100), decay=0.5)

def shot_P10(ctx, t, d):
    """Dieu parle à Noé (lumière dorée) : « Sors de l'arche… » ; la porte s'ouvre ; la famille et les animaux sortent."""
    n14 = LT('n14', 'P10'); g1 = LT('g01', 'P10'); e1 = LE('g01', 'P10')
    hill_scene(ctx, t, sky=land_sky(1.0, 0.0))
    ark_rest(ctx, t, 420, 1010, 0.62, faces=2, em='calme', door=ease((t - 4.2) / 1.0), glow_a=0.5)
    gold_light(ctx, 0.7 * ease((t - (n14 + 0.2)) / 0.8) * (1 - 0.55 * ease((t - e1) / 1.2)), t=t, cx=640)
    gold_motes(ctx, t, 0.8 * ease((t - g1) / 1.0), n=30, seed=12, region=(200, 450, 900, 1050))
    bushes(ctx, 1110, t, seed=161)
    for k, w in enumerate(['noe', 'femme', 'sem', 'cham', 'japhet', 0, 1, 2]): person_out(ctx, t, 9.4 + 0.4 * k, w, 590, 800, 1060, 905, dur=3.0)
    pair_out(ctx, t, 10.0, 'lion', 1050, 0.44, speed=150, x0=700); pair_out(ctx, t, 11.0, 'mouton', 1075, 0.42, speed=160, x0=700); pair_out(ctx, t, 12.0, 'lapin', 1100, 0.32, speed=190, x0=700)
    for k, col in enumerate(['cardinal', 'ciel', 'soleil']):
        for j in range(2):
            ta = 10.6 + 0.35 * k + 0.1 * j
            if t > ta:
                x, y, s, vx = track(t, [(ta, 420, 740, 0.12), (ta + 1.2, 640, 560, 0.2), (ta + 3.0, 1150, 340 + 40 * j, 0.22)])
                draw_oiseau(ctx, x, y, s, t, col=col, facing=1, emotion='joie', ph=k + j)

def snow_fall(ctx, t, a, n=90, seed=5):
    if a <= 0: return
    v = seeded(n * 3, seed)
    for i in range(n):
        p, q, c = v[i * 3:i * 3 + 3]
        y = (q * 1500 + t * (90 + 80 * c)) % 1500 + 100; x = (p * 1180 + 40 * math.sin(t * 1.3 + i)) % 1180 - 50
        ctx.set_source_rgba(1, 1, 1, 0.9 * a); ctx.arc(x, y, 3 + 4 * c, 0, 2 * PI); ctx.fill()

def snow_ground(ctx, a):
    if a <= 0: return
    ctx.move_to(-60, H)
    x = -60
    while x <= 1140: ctx.line_to(x, 1050 + 16 * math.sin(x / 90) + 8 * math.sin(x / 37)); x += 30
    ctx.line_to(1140, H); ctx.close_path()
    ctx.set_source(lg(0, 1040, 0, H, [(0, '#ffffff', 0.95 * a), (1, '#cfe0f4', 0.95 * a)])); ctx.fill()

def shot_P11(ctx, t, d):
    """Noé bâtit un autel à l'Éternel (pierres), offre des holocaustes (seulement de la fumée) ; l'Éternel sentit une odeur agréable."""
    n17 = LT('n17', 'P11')
    meadow(ctx, t, sky=land_sky(1.0, 0.45), flowers=False, trees=((130, 960, 0.9), (1010, 975, 0.8)))
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 540, 1000, 700, '#ffb870', 0.18); ctx.set_operator(cairo.OPERATOR_OVER)
    u = ease((t - 0.8) / 2.8)
    acc = ease((t - (n17 + 0.5)) / 1.2)
    if t < 3.7: altar_stones(ctx, 700, 1130, 1.2, u)
    else: altar(ctx, 700, 1130, 1.2, t, fire=ease((t - 3.9) / 0.6), smoke='up', accepted=0.5 * acc)
    pz = blend_pose('down', 'hold', bump(t, 0.9, 2.4)) if t < 4.5 else 'down'
    draw_noe(ctx, 250, 800, 0.6, t, facing=1, emotion='joie' if t > n17 else 'calme', look=(0.5, -0.5) if t > 4.5 else (0.5, 0.2), pose=pz)
    gold_motes(ctx, t, 0.7 * acc, n=36, seed=14, region=(520, 280, 860, 1000))
    bushes(ctx, 1230, t, seed=165)

def shot_P12(ctx, t, d):
    """« Je ne maudirai plus la terre… je ne frapperai plus tout ce qui est vivant » : la terre fleurit, les vivants s'ébattent."""
    meadow(ctx, t, sky=land_sky(1.0, 0.1), flowers=False)
    gold_light(ctx, 0.55 * ease((t - 0.4) / 1.2) * (1 - 0.6 * ease((t - 5.0) / 3.0)), t=t, cx=540)
    for k in range(15):
        flower(ctx, 40 + k * 72, 1130 + (k % 3) * 34 + 14 * math.sin(k * 2.3), 1.7, ease((t - (2.0 + 0.28 * k)) / 0.5), ['#ff8fab', '#ffd23f', '#ffffff'][k % 3], t, ph=k)
    draw_mouton(ctx, 250, 1030, 0.55, t, facing=1, graze=0.5 + 0.5 * math.sin(t * 1.4), ph=0.2)
    draw_mouton(ctx, 380, 1048, 0.34, t, facing=1, graze=0.4, ph=1.1)
    draw_lapin(ctx, 800, 1060, 0.42, t, facing=-1, hop=(t * 1.1) % 1.0, ph=0.5)
    draw_lapin(ctx, 900, 1085, 0.32, t, facing=-1, hop=(t * 1.1 + 0.45) % 1.0, ph=1.3)
    if t > 5.0: birds_flying(ctx, t, [('ciel', 300, 520, 200, 50, 0.5, 0.22), ('soleil', 780, 600, 180, 40, -0.45, 0.22), ('cardinal', 540, 440, 240, 40, 0.4, 0.2)])
    if t > 6.5:
        for k in range(4): butterfly(ctx, 150 + 250 * k + 40 * math.sin(t * 1.3 + k), 900 + 40 * math.sin(t * 1.1 + k * 2), t, col=['#ffb3c7', '#ffd23f', '#ffffff', '#b3c7ff'][k], s=1.4, ph=k)
    gold_motes(ctx, t, 0.6 * ease((t - 3.0) / 1.5), n=40, seed=19, region=(0, 600, W, 1300))
    bushes(ctx, 1300, t, seed=167)

def shot_P13(ctx, t, d):
    """Les saisons : semailles et moisson, froid et chaleur, été et hiver, jour et nuit ne cesseront point."""
    uday = clamp((t - 8.8) / 2.0); dus, ngt = sun_moon_phase(uday) if t > 8.8 else (0.0, 0.0)
    def skyf(c):
        sky_k(c, 1.0, dus, ngt)
        if ngt > 0.2: stars_field(c, t, 22, 17, (0, 200, W, 800), a=clamp(ngt * 1.3))
        if t < 8.8: sun(c, 540, lerp(930, 430, ease(t / 3.0)), 52 * (1 + 0.45 * bump(t, 6.5, 1.6)), t, a=1.0)
        else: day_arcs(c, t, uday, y0=720, hgt=330)
    meadow(ctx, t, sky=skyf, flowers=t < 3.0, lake=False)
    if 3.0 < t < 8.0:
        if t < 4.2:
            for j in range(40):
                px = 30 + j * 27 + 9 * math.sin(j * 1.7); py = 520 + ((t * 650 + j * 53) % 560)
                ctx.set_source_rgba(*hx('#7a5230', 0.9)); ctx.arc(px, py, 5, 0, 2 * PI); ctx.fill()
        for row, (ry, rs) in enumerate(((1190, 0.55), (1270, 0.75), (1350, 0.95))):
            for k in range(11):
                g = ease((t - (3.9 + 0.07 * k + 0.12 * row)) / 1.2)
                if g > 0: wheat(ctx, -10 + k * 112 + 56 * (row % 2), ry, (0.15 + 0.85 * g) * rs, t, a=1.0, n=4)
    cold = bump(t, 4.9, 1.4); heat = bump(t, 6.0, 1.4)
    mood(ctx, 0.3 * cold, '#8fb6e8'); mood(ctx, 0.22 * heat, '#ff9a3c')
    snow_fall(ctx, t, cold)
    wi = ease((t - 7.9) / 0.5) * (1 - ease((t - 8.7) / 0.4))
    snow_ground(ctx, wi); snow_fall(ctx, t, wi, seed=9)
    if 7.0 < t < 8.8 and wi < 0.2:
        for k in range(3): butterfly(ctx, 200 + 330 * k + 40 * math.sin(t * 1.3 + k), 980 + 30 * math.sin(t * 1.1 + k * 2), t, col=['#ffb3c7', '#ffd23f', '#ffffff'][k], s=1.3, ph=k)

def shot_P14(ctx, t, d):
    """Fin : Noé salue à la fenêtre ; la colombe tient sa feuille ; réponse : trois colombes (la deuxième tient la feuille)."""
    n18 = LT('n18', 'P14'); n19 = LT('n19', 'P14'); ans = TL.M['answer'] - TL.M['P14']
    hill_scene(ctx, t, sky=land_sky(1.0, 0.0))
    wave = clamp((t - (n18 + 0.2)) / 0.4) * (1 - clamp((t - (n19 + 0.2)) / 0.4))
    ark_rest(ctx, t, 420, 1010, 0.62, faces=2, wave=wave, em='joie', glow_a=0.4)
    if t < ans: fly_bird(ctx, t, [(0.0, 900, 520, 0.58), (3.0, 760, 420, 0.6), (6.0, 880, 500, 0.58), (9.0, 700, 440, 0.6), (ans, 800, 470, 0.58)], leaf=1.0, face=-1)
    for k in range(3):
        ta = ans + 0.1 + 0.35 * k; u = back((t - ta) / 0.45)
        if u > 0:
            burst(ctx, 640 + 190 * k, 470, (t - ta) / 0.7, 90, n=8)
            draw_colombe(ctx, 640 + 190 * k, 470 + 14 * math.sin(t * 3 + k), 0.5 * u, t, facing=-1 if k < 1 else 1, emotion='joie', ph=k, leaf=1.0 if k == 1 else 0.0)
    if t > ans: sparkles(ctx, t, ans + 0.1, n=22, seed=77, region=(560, 330, 1040, 620), decay=0.5)
    bushes(ctx, 1110, t, seed=169)

SHOT_FN = {n: globals()['shot_' + n] for n in ['P01', 'P02', 'P03', 'P04', 'P05', 'P06', 'P07', 'P08', 'P09', 'P10', 'P11', 'P12', 'P13', 'P14']}
