"""Épisode 3 — Genèse 1.24 – 2.3 : plans dessinés (P01..P12).
Style « viral » : animaux terrestres (mouton, lézard, lion, lapin) et l'homme et la femme (draw_adam, draw_eve,
plans taille, tunique de feuilles) de characters.py, toujours en mouvement ; Dieu jamais représenté (lumière dorée) ;
soleil et lune sans visage ; aucun zoom (plans fixes, panoramiques, montées et descentes lentes)."""
from characters import *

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

# ================================================================ plans
def shot_P01(ctx, t, d):
    """Accroche : un rugissement (le lion surgit), un bêlement (le mouton surgit)… qui Dieu a-t-il créé en dernier ?"""
    def sky(ctx):
        sky_fill(ctx, 980, ('#3d7fc8', '#f2b979', '#ffe3a8'))
        sun(ctx, 860, 640, 70, t)
    meadow(ctx, t, gy=1060, sky=sky, trees=((120, 950, 0.8), (1010, 965, 0.7)), flowers=False)
    n1 = LT('n01', 'P01'); D1 = SP('n01'); n2 = LT('n02', 'P01')
    tl_, ts_ = n1 + 0.36 * D1, n1 + 0.72 * D1
    # lueur dorée au sommet de la colline (sans silhouette) : « qui ? »
    q = t - (n2 + 0.3)
    if q > 0:
        a = clamp(q / 0.8) * (0.75 + 0.25 * math.sin(t * 3))
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 560, 900, 300, '#ffe39a', 0.55 * a); ctx.set_operator(cairo.OPERATOR_OVER)
        swirl(ctx, 560, 860, t, a * 0.8, r=120)
    turned = clamp((t - (n2 + 0.4)) / 0.4)
    # lion
    lu = back((t - tl_) / 0.55)
    roar = bump(t, tl_ + 0.1, 1.4)
    draw_lion(ctx, 270, lerp(1250, 905, lu) + 6 * math.sin(t * 1.4), 0.92, t, facing=1, roar=roar,
              emotion='surprise' if turned > 0.5 and q < 1.5 else 'joie')
    # mouton
    su = back((t - ts_) / 0.55)
    draw_mouton(ctx, 810, lerp(1240, 935, su) - 18 * bump(t, ts_ + 0.5, 0.5), 0.95, t, facing=-1,
                emotion='surprise' if (ts_ < t < ts_ + 0.9) or (turned > 0.5 and q < 1.5) else 'joie')
    # lapin qui sort la tête
    ru = back((t - (n2 - 0.2)) / 0.5)
    draw_lapin(ctx, 560, lerp(1180, 985, ru), 0.66, t, facing=-1 if turned < 0.5 else 1, emotion='surprise' if turned > 0.5 else 'joie')
    tall_grass(ctx, 1000, t)
    burst(ctx, 375, 800, (t - tl_) / 0.7, 170, n=10)
    burst(ctx, 730, 880, (t - ts_) / 0.7, 130, n=8)
    # oiseaux qui passent
    for k, (col, y0, sp) in enumerate([('ciel', 520, 260), ('soleil', 610, 220)]):
        x = 1250 - (t - 0.3 - k * 0.6) * sp
        if -200 < x < 1300: draw_oiseau(ctx, x, y0 + 20 * math.sin(t * 2 + k), 0.42, t, col=col, facing=-1, ph=k)

def shot_P02(ctx, t, d):
    """Le monde est déjà plein de plantes, de poissons et d'oiseaux… panoramique vers la terre ferme encore vide."""
    n4 = LT('n04', 'P02')
    cam = lerp(760, 0, ease((t - (n4 - 0.6)) / 3.4)) + 20 * math.sin(t * 0.3)
    landscape(ctx, t, cam, green=2400, trees=lambda c, tt: [fruit_tree(c, x, y, s_, tt, kind='round' if i % 2 == 0 else 'olive', ph=i)
                                                             for i, (x, y, s_) in enumerate([(130, 960, 0.8), (420, 900, 0.75), (720, 940, 0.85), (300, 1100, 1.0), (880, 1090, 0.95)])])
    ctx.save(); ctx.translate(-cam, 0)
    n3 = LT('n03', 'P02'); D3 = SP('n03')
    for k, (x, y, c) in enumerate([(90, 1150, '#ff8fab'), (250, 1125, '#ffd23f'), (470, 1160, '#ffffff'), (610, 1120, '#ff8fab'), (200, 1035, '#ffffff'), (560, 1040, '#ffd23f')]):
        flower(ctx, x, y, 1.2, (t - (n3 + 0.25 * D3) - k * 0.15) / 0.4 if t < n3 + 0.25 * D3 + 2 else 1.0, c, t, ph=k)
    # poissons qui sautent dans la mer, oiseaux dans le ciel
    for (t0, x0, x1, col) in [(n3 + 0.45 * D3, 1250, 1500, 'corail'), (n3 + 0.62 * D3, 1580, 1360, 'lagon'), (0.4, 1400, 1640, 'citron')]:
        fish_jump(ctx, t, t0, x0, x1, 1120, 150, col, 0.32)
    for k, (col, x0, y0, sp) in enumerate([('cardinal', 1900, 520, -120), ('ciel', 1500, 640, -90), ('olive', 1100, 470, -110)]):
        tt0 = n3 + (0.75 + 0.05 * k) * D3 if k < 2 else 0
        x = x0 + (t - tt0) * sp
        if t > tt0: draw_oiseau(ctx, x, y0 + 30 * math.sin(t * 2 + k), 0.45, t, col=col, facing=-1, ph=k)
    ctx.restore()
    # une feuille portée par le vent sur la terre vide
    lf = (t - (n4 + 1.2)) / 3.2
    if 0 < lf < 1:
        fig_leaf(ctx, lerp(1150, -80, lf), 800 + 110 * math.sin(lf * 7) + lf * 160, 0.8, t * 3, '#4fae5a')

def shot_P03(ctx, t, d):
    """« Que la terre produise… » : lumière dorée sur la prairie vide ; la terre frémit et gonfle à trois endroits."""
    meadow(ctx, t, gy=1080)
    n5 = LT('n05', 'P03'); g1 = LT('g01', 'P03'); Dg = SP('g01')
    G = ease((t - n5) / 1.8)
    # l'herbe ondule (« que la terre produise »)
    rip = (t - (g1 + 0.05 * Dg)) / 2.2
    if 0 < rip < 1:
        x = lerp(-200, 1300, rip)
        ctx.set_operator(cairo.OPERATOR_ADD)
        ctx.set_source(lg(x - 200, 0, x + 200, 0, [(0, '#fff3c4', 0), (0.5, '#fff3c4', 0.30 * math.sin(rip * PI)), (1, '#fff3c4', 0)]))
        ctx.rectangle(x - 200, 960, 400, 240); ctx.fill(); ctx.set_operator(cairo.OPERATOR_OVER)
    MOUNDS = [(260, 1095, 0.40), (560, 1110, 0.55), (840, 1095, 0.72)]
    for k, (x, y, fr) in enumerate(MOUNDS):
        ta = g1 + fr * Dg
        mound(ctx, x, y, ease((t - ta) / 0.6), t, g=clamp((t - ta) / 0.5) * (0.7 + 0.3 * math.sin(t * 5 + k)))
        burst(ctx, x, y - 40, (t - ta) / 0.7, 120, n=8)
    gold_light(ctx, G * 0.85, t=t)
    gold_motes(ctx, t, G, n=44, seed=12, region=(0, 420, W, 1120))
    # oiseaux posés sur l'arbre de gauche, qui regardent
    for k, (x, y, col) in enumerate([(108, 860, 'ciel'), (196, 850, 'cardinal')]):
        hopb = bump(t, g1 + (0.40 + 0.16 * k) * Dg, 0.5) * 22
        draw_oiseau(ctx, x, y - hopb, 0.34, t, col=col, facing=1, emotion='surprise' if t > g1 + 0.38 * Dg else 'joie', ph=k, flying=hopb > 1)
    # oiseau qui traverse
    x = lerp(1250, -200, clamp((t - 1.0) / 6.0))
    draw_oiseau(ctx, x, 560 + 30 * math.sin(t * 2), 0.4, t, col='soleil', facing=-1, ph=2)

def shot_P04(ctx, t, d):
    """« Et cela fut ainsi ! » : lapins, moutons, lézard, lion surgissent ; panoramique : chacun selon son espèce."""
    n6 = LT('n06', 'P04'); n7 = LT('n07', 'P04'); D7 = SP('n07'); n8 = LT('n08', 'P04'); D8 = SP('n08')
    cam = lerp(0, 300, ease((t - (n8 - 0.3)) / (D8 * 0.8)))
    meadow(ctx, t, cam=cam, gy=1080)
    ctx.save(); ctx.translate(-cam, 0)
    happy = n8 + 0.72 * D8
    jump = bump(t, happy, 0.55) * 30
    # nouveaux venus de droite (révélés par le panoramique) : lionne, brebis, lapins
    draw_lion(ctx, 1240, 1000 + 6 * math.sin(t), 0.5, t, facing=-1, mane=False, ph=1.5, lying=True)
    draw_mouton(ctx, 1150, 1050 - jump, 0.5, t, facing=-1, ph=2.2, graze=0.6 + 0.4 * math.sin(t * 0.5))
    # bosses de terre qui éclatent
    tl_ = [n7 + 0.10 * D7, n7 + 0.46 * D7, n7 + 0.80 * D7]
    for k, (x, y) in enumerate([(260, 1095), (560, 1110), (840, 1095)]):
        u = 1 - ease((t - tl_[k]) / 0.25)
        if u > 0: mound(ctx, x, y, u, t, g=u)
        dirt_burst(ctx, x, y - 20, (t - tl_[k]) / 0.8)
    # lapins (« Et cela fut ainsi ! »)
    for k, (x0, x1, ph) in enumerate([(420, 520, 0.0), (660, 600, 1.0)]):
        ta = n6 + 0.15 + k * 0.35
        if t > ta:
            u = (t - ta) / 0.7; hp = (t - ta) % 1.6 / 0.6
            x = lerp(x0, x1, clamp(u)) + (40 * math.sin((t - ta) * 0.8 + k) if u > 1 else 0)
            draw_lapin(ctx, x, 1060 - 90 * (1 - back(clamp(u))), 0.42, t, facing=1 if k == 0 else -1, hop=hp if hp < 1 else 0, ph=ph,
                       emotion='surprise' if u < 1.2 else 'joie')
            burst(ctx, x0, 1040, u, 70, n=6)
    # moutons (« le bétail »)
    su = back((t - tl_[0]) / 0.5)
    if su > 0:
        draw_mouton(ctx, 230, 1000 - 40 * (1 - su) - jump, 0.62, t, facing=1, emotion='surprise' if t < tl_[0] + 1.0 else 'joie')
        lu = back((t - tl_[0] - 0.6) / 0.5)
        if lu > 0: draw_mouton(ctx, 110, 1040 - jump - 16 * bump(t, tl_[0] + 1.4, 0.5), 0.40 * lu, t, facing=1, ph=1.1)
    # lézard sur un rocher (« les reptiles »)
    rock(ctx, 560, 1080, 110, 40)
    zu = back((t - tl_[1]) / 0.5)
    if zu > 0:
        draw_lezard(ctx, 560, 1040 - 60 * (1 - zu) - jump * 0.6, 0.55, t, facing=1 if t < tl_[1] + 2.5 else -1,
                    tongue=bump(t, tl_[1] + 0.8, 0.5) + bump(t, tl_[1] + 3.6, 0.4), emotion='joie')
    # lion (« les bêtes sauvages »)
    lu = back((t - tl_[2]) / 0.5)
    if lu > 0:
        draw_lion(ctx, 860, 990 - 60 * (1 - lu) - jump, 0.62, t, facing=-1, roar=bump(t, tl_[2] + 0.3, 1.1))
    ctx.restore()
    sparkles(ctx, t, n8 + 0.65 * D8, n=22, seed=31, region=(60, 820, 1020, 1120))

def shot_P05(ctx, t, d):
    """« Faisons l'homme… » : tous les animaux lèvent les yeux ; la lumière dorée se rassemble au sommet de la colline."""
    n9 = LT('n09', 'P05'); g2 = LT('g02', 'P05'); Dg = SP('g02')
    def sky(ctx):
        sky_fill(ctx, 980, ('#4f9fdc', '#a9d8f0', '#fff1c8'))
    meadow(ctx, t, gy=1100, sky=sky, trees=((160, 960, 1.6),), flowers=False)
    G = ease((t - n9) / 1.2) * (0.8 + 0.2 * math.sin(t * 2))
    gold_light(ctx, G, t=t, cx=600)
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 640, 880, 360, '#ffd877', 0.28 * ease((t - g2) / 2.0)); ctx.set_operator(cairo.OPERATOR_OVER)
    swirl(ctx, 640, 860, t, ease((t - (g2 + 0.3 * Dg)) / 1.0), r=190, n=34)
    up = clamp((t - (n9 + 0.3)) / 0.4)
    look = (0.1, -0.9 * up)
    em = 'surprise' if up > 0.5 else 'joie'
    # oiseaux qui se posent sur l'arbre
    for k, (x, y, col) in enumerate([(70, 790, 'olive'), (230, 770, 'ciel'), (150, 700, 'soleil')]):
        ta = n9 + 0.6 + k * 0.5; u = ease((t - ta) / 1.2)
        bx = lerp(1150, x, u); by = lerp(450, y, u) - math.sin(u * PI) * 100
        if t > ta: draw_oiseau(ctx, bx, by, 0.34, t, col=col, facing=-1, emotion=em, ph=k, flying=u < 0.97)
    draw_lion(ctx, 820, 1030 + 4 * math.sin(t), 0.6, t, facing=-1, lying=True, emotion=em, roar=0.0)
    draw_mouton(ctx, 380, 1035 - 20 * bump(t, n9 + 0.4, 0.5), 0.58, t, facing=1, emotion=em)
    draw_lapin(ctx, 560, 1080 - 50 * bump(t, n9 + 0.9, 0.6), 0.42, t, facing=1, emotion=em)
    rock(ctx, 210, 1110, 80, 30)
    draw_lezard(ctx, 210, 1080, 0.38, t, facing=1, emotion=em, tongue=bump(t, g2 + 1.0, 0.4))

def _couple_bg(ctx, t, glowa=0.0, sky=None, lights=None):
    def sk(ctx):
        sky_fill(ctx, 980, ('#4f9fdc', '#a9d8f0', '#fff1c8'))
    meadow(ctx, t, gy=1110, sky=sky or sk, trees=((80, 900, 1.3), (1010, 930, 1.0)), flowers=False)
    if lights: lights(ctx)

def shot_P06(ctx, t, d):
    """« Dieu créa l'homme… l'homme et la femme » : ils apparaissent dans la lumière, ouvrent les yeux, se sourient ;
    « aucun animal n'a reçu cet honneur » : les animaux s'approchent, curieux."""
    n10 = LT('n10', 'P06'); D10 = SP('n10'); n11 = LT('n11', 'P06')
    _couple_bg(ctx, t)
    gold_light(ctx, 0.7 * (1 - 0.5 * ease((t - n11) / 2.0)), t=t, cx=560)
    tm, tf = n10 + 0.02 * D10, n10 + 0.70 * D10
    om, of = n10 + 0.36 * D10, n10 + 0.92 * D10
    for (x, ta) in [(330, tm), (760, tf)]:
        a = ease((t - ta + 0.4) / 1.2) * (1 - ease((t - ta - 1.6) / 1.0))
        swirl(ctx, x, 700, t, a, r=200, n=30, seed=int(x))
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, 720, 330, '#fff0b8', 0.6 * a); ctx.set_operator(cairo.OPERATOR_OVER)
    each = clamp((t - (n11 - 0.2)) / 0.6)   # ils se regardent
    am = ease((t - tm) / 1.2)
    if am > 0:
        ctx.push_group()
        lidm = ease((t - om) / 0.5)
        lk = (0.1, -0.6) if t < om + 1.2 else ((0.6, 0.0) if each > 0.5 else (-0.3, 0.1))
        draw_adam(ctx, 330, 600, 0.78, t, facing=1, emotion='surprise' if om < t < om + 1.4 else 'joie', lid=lidm, blink=lidm > 0.99,
                  look=lk, pose=blend_pose('down', 'wave_out', clamp((t - (n11 + 2.6)) / 0.5)) if t < n11 + 4.2 else blend_pose('wave_out', 'down', (t - n11 - 4.2) / 0.5))
        ctx.pop_group_to_source(); ctx.paint_with_alpha(am)
    af = ease((t - tf) / 1.2)
    if af > 0:
        ctx.push_group()
        lidf = ease((t - of) / 0.5)
        lk = (0.1, -0.6) if t < of + 1.0 else (0.6, 0.0)
        draw_eve(ctx, 760, 600, 0.78, t, facing=-1, emotion='surprise' if of < t < of + 1.3 else 'joie', lid=lidf, blink=lidf > 0.99, ph=1.3,
                 look=lk, pose=blend_pose('down', (-0.16, 0.12, 1.2, 1.0), clamp((t - (n11 + 0.9)) / 0.6)))
        ctx.pop_group_to_source(); ctx.paint_with_alpha(af)
    # un oiseau se pose sur la main de la femme
    tb = n11 + 1.0; u = ease((t - tb) / 1.3)
    if t > tb:
        hxp, hyp = 760 - 388 * 0.78, 600 + 151 * 0.78 - 46
        draw_oiseau(ctx, lerp(1200, hxp, u), lerp(420, hyp, u) - math.sin(u * PI) * 90, 0.3, t, col='cardinal', facing=-1, flying=u < 0.97, ph=2)
    bushes(ctx, 1080, t)
    # les animaux s'approchent, curieux
    ru = back((t - (n11 + 0.2)) / 0.5)
    if ru > 0: draw_lapin(ctx, 520, 1060 - 90 * (1 - ru) - 40 * bump(t, n11 + 2.0, 0.6), 0.44, t, facing=-1, emotion='joie', ph=0.5)
    su = back((t - (n11 + 1.6)) / 0.5)
    if su > 0: draw_mouton(ctx, 600 + 30 * su, 1100 - 80 * su, 0.45, t, facing=1, emotion='joie', ph=1.4)
    lu = back((t - (n11 + 2.8)) / 0.6)
    if lu > 0: draw_lion(ctx, lerp(-120, 90, lu), 1070, 0.5, t, facing=1, emotion='joie', ph=0.4)

def shot_P07(ctx, t, d):
    """Dieu les bénit : lumière dorée sur eux ; « remplissez la terre » : de petites lumières chaleureuses s'allument sur les collines."""
    n12 = LT('n12', 'P07'); g3 = LT('g03', 'P07'); n13 = LT('n13', 'P07'); D13 = SP('n13')
    def lights(ctx):
        v = seeded(80, 71)
        for i in range(22):
            a, b, c = v[i * 3:i * 3 + 3]
            ta = n13 + 0.1 + i * (D13 * 0.85 / 22)
            u = back((t - ta) / 0.4)
            if u <= 0: continue
            x = 40 + (i * 0.618 % 1.0) * 1000; y = 860 + 90 * b
            ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, y, 40 * u, '#ffcf7a', 0.7 * (0.8 + 0.2 * math.sin(t * 4 + i))); ctx.set_operator(cairo.OPERATOR_OVER)
            ctx.set_source_rgba(1, 0.92, 0.7, 1); ctx.arc(x, y, 6 * u, 0, 2 * PI); ctx.fill()
    def sky(ctx):
        sky_fill(ctx, 980, ('#5b8fd0', '#f0b98a', '#ffe0a8'))
    _couple_bg(ctx, t, sky=sky, lights=lights)
    G = ease((t - n12) / 1.2) * (1 - 0.6 * ease((t - n13) / 1.5))
    gold_light(ctx, G, t=t, cx=540)
    gold_motes(ctx, t, G, n=40, seed=22, region=(150, 380, 950, 1050), up=False)
    lookup = clamp((t - (n12 + 0.4)) / 0.5) * (1 - clamp((t - (n13 + 0.3)) / 0.5))
    lk = (0.2, -0.9 * lookup)
    jo = clamp((t - (g3 + 0.3)) / 0.6) * (1 - clamp((t - (n13 + 0.4)) / 0.6))
    draw_adam(ctx, 320, 610, 0.78, t, facing=1, emotion='joie', look=lk, pose=blend_pose('down', 'joy', jo), tilt=-0.05 * lookup)
    draw_eve(ctx, 760, 610, 0.78, t, facing=-1, emotion='joie', look=lk, pose=blend_pose('down', 'joy', jo), ph=1.3, tilt=-0.05 * lookup)
    bushes(ctx, 1080, t, seed=5)
    # couples d'oiseaux qui passent (« multipliez »)
    for k, (col, y0) in enumerate([('ciel', 470), ('soleil', 520), ('cardinal', 430)]):
        ta = g3 + 0.4 + k * 0.5; x = 1220 - (t - ta) * 260
        if t > ta and x > -200:
            draw_oiseau(ctx, x, y0 + 20 * math.sin(t * 3 + k), 0.32, t, col=col, facing=-1, ph=k)
            draw_oiseau(ctx, x + 70, y0 + 40 + 20 * math.sin(t * 3 + k + 1), 0.22, t, col=col, facing=-1, ph=k + 0.5)

def shot_P08(ctx, t, d):
    """Dominer = diriger et prendre soin : poissons qui sautent dans le lac, oiseaux, lion caressé, agneau dans les bras."""
    n14 = LT('n14', 'P08'); D = SP('n14')
    tp, to, ta, tc = n14 + 0.30 * D, n14 + 0.40 * D, n14 + 0.50 * D, n14 + 0.70 * D
    meadow(ctx, t, gy=1110, lake=True, trees=((60, 900, 1.0), (1040, 920, 0.9)), flowers=False)
    for (t0, x0, x1, col) in [(tp - 0.2, 380, 620, 'corail'), (tp + 0.5, 760, 540, 'lagon'), (tp + 3.6, 300, 480, 'citron')]:
        fish_jump(ctx, t, t0, x0, x1, 960, 120, col, 0.26)
    # oiseaux qui arrivent et tournent
    if t > to - 0.3:
        u = ease((t - (to - 0.3)) / 1.2)
        for k, (col, cx, cy) in enumerate([('ciel', 420, 520), ('soleil', 680, 470), ('olive', 560, 600)]):
            ang = t * 0.9 + k * 2.1
            x = lerp(1250 + k * 100, cx + math.cos(ang) * 140, u); y = lerp(380, cy + math.sin(ang) * 50, u)
            draw_oiseau(ctx, x, y, 0.34, t, col=col, facing=-1 if math.sin(ang) > 0 or u < 1 else 1, ph=k)
    pet = clamp((t - tc) / 0.6)
    draw_adam(ctx, 300, 610, 0.78, t, facing=1, emotion='joie', look=(0.6, 0.5 * pet), pose=blend_pose('down', 'pet', pet))
    lion_in = ease((t - (ta - 0.4)) / 1.4)
    draw_lion(ctx, lerp(1250, 655, lion_in), 948 + 4 * math.sin(t), 0.6, t, facing=-1, lying=lion_in > 0.98, walk=1.0 if lion_in < 0.98 else 0.0,
              emotion='joie', lid=1 - 0.8 * clamp((t - tc - 0.5) / 0.4), blink=t < tc + 0.5)
    draw_eve(ctx, 830, 610, 0.74, t, facing=-1, emotion='joie', look=(0.4, 0.5), pose='hold', ph=1.3)
    lb = ease((t - (ta + 0.2)) / 0.5)
    if lb > 0: draw_mouton(ctx, 815, 880 - 30 * (1 - lb), 0.36 * back(lb), t, facing=-1, emotion='joie', ph=0.8)
    bushes(ctx, 1080, t, seed=7)
    sparkles(ctx, t, n14 + 0.88 * D, n=16, seed=81, region=(200, 450, 900, 1000), decay=0.8)

def shot_P09(ctx, t, d):
    """Nourriture : la femme cueille une figue, l'homme tient une gerbe d'épis ; les animaux broutent l'herbe verte."""
    n15 = LT('n15', 'P09'); D15 = SP('n15'); n16 = LT('n16', 'P09')
    tw, tf = n15 + 0.50 * D15, n15 + 0.78 * D15
    def sky(ctx):
        sky_fill(ctx, 980, ('#4fa6df', '#8fcdef', '#e9f7fb'))
        sun(ctx, 900, 430, 56, t)
    meadow(ctx, t, gy=1110, sky=sky, trees=((1060, 940, 0.8),), flowers=False)
    # grand figuier au centre
    sw = math.sin(t * 1.0) * 0.015
    ctx.set_source(lg(520, 700, 600, 700, [(0, '#6b4a2e', 1), (1, '#8a6038', 1)])); ctx.rectangle(520, 640, 60, 460); ctx.fill()
    ctx.save(); ctx.translate(550, 560); ctx.rotate(sw)
    for (ox, oy, r, c) in [(0, -10, 190, '#3e9a4e'), (-150, 40, 120, '#4fae5a'), (150, 30, 130, '#4fae5a'), (-60, -120, 120, '#5dbb63'), (90, -110, 110, '#5dbb63')]:
        ctx.arc(ox, oy, r, 0, 2 * PI); ctx.set_source_rgba(*hx(c)); ctx.fill()
    FIGS = [(-120, 60), (-40, 110), (60, 70), (130, 120), (-170, -20), (20, -60), (110, -10)]
    for k, (fx, fy) in enumerate(FIGS):
        if k == 1 and t > tf: continue
        fig(ctx, fx, fy + 2 * math.sin(t * 2 + k), 17)
    ctx.restore()
    # la figue cueillie
    hxp, hyp = 760 - 313 * 0.78, 610 - 45 * 0.78
    if t > tf:
        u = ease((t - tf) / 0.6)
        fx = lerp(550 - 40, hxp, u); fy = lerp(560 + 110, hyp - 18, u)
        if t > tf + 1.6:   # elle la ramène vers elle
            v = ease((t - tf - 1.6) / 0.8); fx = lerp(hxp, 700, v); fy = lerp(hyp - 18, 900, v)
        fig(ctx, fx, fy, 17)
        burst(ctx, hxp, hyp, (t - tf) / 0.6, 60, n=6)
    reach = clamp((t - (tf - 0.6)) / 0.6) * (1 - clamp((t - (tf + 1.6)) / 0.8))
    draw_eve(ctx, 760, 610, 0.78, t, facing=-1, emotion='surprise' if tf < t < tf + 0.8 else 'joie', look=(0.5, -0.6 * reach), pose=blend_pose('down', 'reach', reach), ph=1.3)
    hold = clamp((t - (tw - 0.5)) / 0.5)
    draw_adam(ctx, 320, 610, 0.78, t, facing=1, emotion='joie', look=(0.2, 0.3 * hold), pose=blend_pose('down', 'hold', hold))
    if t > tw:
        wheat(ctx, 320, 610 + 330 * 0.78, 0.8, t, a=ease((t - tw) / 0.4))
        burst(ctx, 320, 610 + 150, (t - tw) / 0.7, 110, n=8)
        # les mains par-dessus la gerbe
        for sd in (-1, 1):
            ctx.arc(320 + sd * 45 * 0.78, 610 + 312 * 0.78, 46 * 0.6 * 0.78, 0, 2 * PI); ctx.set_source_rgba(*hx('#a86b45')); ctx.fill()
    bushes(ctx, 1080, t, seed=9)
    # « Et aux animaux, toute herbe verte » : ils broutent devant les buissons
    gz = clamp((t - (n16 + 0.2)) / 0.5)
    draw_mouton(ctx, 170, 1050, 0.5, t, facing=1, graze=gz, emotion='joie')
    draw_lapin(ctx, 900, 1075, 0.42, t, facing=-1, nibble=gz, emotion='joie', ph=0.7)
    if gz > 0:
        for k, x in enumerate([235, 845]):
            pu = ((t - n16) * 1.6 + k * 0.5) % 1.0
            ctx.set_source_rgba(*hx('#6cc66a', 0.9 * (1 - pu))); ctx.arc(x + 20 * pu, 1060 - 50 * pu, 6, 0, 2 * PI); ctx.fill()

def shot_P10(ctx, t, d):
    """« Cela était très bon ! » : toute la création, tous sautent de joie ; refrain : soir, nuit, matin."""
    cam = lerp(0, 220, ease(t / d))
    n17 = LT('n17', 'P10'); D17 = SP('n17')
    rs = LT('n18', 'P10'); rd = SP('n18'); u = (t - rs) / rd
    def sunpos():
        if u < 0: return 470
        if u < 0.32: return lerp(470, 1020, ease(u / 0.32))
        if u < 0.6: return 1100
        return lerp(1020, 560, ease((u - 0.6) / 0.35))
    night = ease((u - 0.18) / 0.18) * (1 - ease((u - 0.55) / 0.15))
    mu = ease((u - 0.3) / 0.16) * (1 - ease((u - 0.56) / 0.12))
    def sky(ctx):
        sky_fill(ctx, 980)
        if night > 0: rect(ctx, -400, -900, 3200, 3000, lg(0, 0, 0, 980, [(0, '#060b20', night), (1, '#1c2858', night)]))
        stars_field(ctx, t, 30, 88, (40, 390, 1340, 860), a=night)
        sun(ctx, 460, sunpos(), 70, t)
        moon(ctx, 980, lerp(1050, 520, mu), 52, t, a=mu)
    meadow(ctx, t, cam=cam, gy=1090, sky=sky, lake=True, trees=((120, 940, 0.8), (1350, 950, 0.8)), flowers=True)
    ctx.save(); ctx.translate(-cam, 0)
    vb = n17 + 0.78 * D17
    J = lambda k: bump(t, vb + 0.08 * k, 0.6) * 40
    draw_grand_poisson(ctx, 1150, 925 + 4 * math.sin(t), 0.22, t, facing=-1, spout=t > vb - 0.2, ph=0.6)
    for (t0, x0, x1, col) in [(vb, 420, 600, 'corail'), (vb + 0.3, 820, 640, 'lagon')]:
        fish_jump(ctx, t, t0, x0, x1, 940, 110, col, 0.22)
    birds_flying(ctx, t, [('ciel', 400, 560, 160, 40, 0.8, 0.3), ('soleil', 900, 500, 140, 50, -0.7, 0.3), ('cardinal', 1250, 600, 120, 40, 0.9, 0.28)])
    # le couple, au loin derrière un buisson (plan taille)
    draw_adam(ctx, 600, 930 - J(0) * 0.5, 0.26, t, facing=1, emotion='joie', pose='wave' if t > vb else 'down')
    draw_eve(ctx, 720, 930 - J(1) * 0.5, 0.26, t, facing=-1, emotion='joie', pose='down', ph=1.3)
    for k, bx in enumerate([548, 610, 672, 734, 790]):
        ctx.arc(bx, 1080, 46, 0, 2 * PI); ctx.set_source_rgba(*hx('#3f8a3a')); ctx.fill()
        ctx.arc(bx - 4, 1072, 40, 0, 2 * PI); ctx.set_source(rg(bx - 16, 1050, 3, 50, [(0, '#6cc66a', 1), (1, '#47994a', 1)])); ctx.fill()
        ctx.set_source_rgba(*hx(['#ffffff', '#ffd23f', '#ff8fab'][k % 3])); ctx.arc(bx + 8, 1056, 5, 0, 2 * PI); ctx.fill()
    draw_mouton(ctx, 230, 1040 - J(2), 0.5, t, facing=1, ph=0.3)
    draw_mouton(ctx, 120, 1060 - J(3), 0.32, t, facing=1, ph=1.2)
    rock(ctx, 420, 1110, 70, 26)
    draw_lezard(ctx, 420, 1085 - J(4), 0.34, t, facing=1, tongue=bump(t, vb + 0.5, 0.4))
    draw_lapin(ctx, 920, 1080, 0.38, t, facing=-1, hop=clamp((t - vb) / 0.6) if vb < t < vb + 0.6 else 0, ph=0.2)
    draw_lapin(ctx, 1000, 1085, 0.30, t, facing=-1, hop=clamp((t - vb - 0.15) / 0.6) if vb + 0.15 < t < vb + 0.75 else 0, ph=0.9)
    draw_lion(ctx, 1180, 1020 - J(5), 0.5, t, facing=-1, roar=bump(t, vb, 0.9) * 0.7)
    draw_lion(ctx, 1320, 1050, 0.42, t, facing=-1, mane=False, ph=1.1, lying=True)
    ctx.restore()
    sparkles(ctx, t, vb - 0.1, n=30, seed=61, region=(40, 420, 1040, 1130), decay=0.6)
    if 0 < (t - vb) < 1.2:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 540, 800, 900, '#fff3c4', 0.25 * math.sin(clamp((t - vb) / 1.2) * PI)); ctx.set_operator(cairo.OPERATOR_OVER)

def shot_P11(ctx, t, d):
    """Les cieux et la terre sont achevés : descente lente du ciel vers la terre ; le 7e jour, tout se repose."""
    n19 = LT('n19', 'P11'); n20 = LT('n20', 'P11'); D20 = SP('n20'); n21 = LT('n21', 'P11'); D21 = SP('n21')
    camy = lerp(650, 0, ease((t - 0.2) / 5.0))
    ctx.save(); ctx.translate(0, camy)
    def sky(ctx):
        rect(ctx, -400, -900, 3200, 3000, lg(0, -700, 0, 980, [(0, '#2c4f9a', 1), (0.45, '#6fa8de', 1), (0.8, '#f6c98a', 1), (1, '#ffe2a8', 1)]))
        stars_field(ctx, t, 26, 120, (40, -640, 1040, 200), a=0.8, rmin=2.5, rmax=7)
        sun(ctx, 820, 700, 60, t)
    meadow(ctx, t, gy=1100, sky=sky, trees=((1020, 950, 0.8),), flowers=True, cloud=True)
    # grand arbre à gauche : le couple se repose à son ombre
    ctx.set_source(lg(120, 600, 200, 600, [(0, '#6b4a2e', 1), (1, '#8a6038', 1)])); ctx.rectangle(110, 560, 70, 540); ctx.fill()
    for (ox, oy, r, c) in [(140, 470, 200, '#3e9a4e'), (20, 540, 130, '#4fae5a'), (290, 520, 140, '#4fae5a'), (160, 330, 130, '#5dbb63')]:
        ctx.arc(ox, oy + 4 * math.sin(t * 0.8), r, 0, 2 * PI); ctx.set_source_rgba(*hx(c)); ctx.fill()
    # oiseau posé sur une branche, qui s'endort
    sl = ease((t - (n20 + 0.75 * D20)) / 0.6)
    draw_oiseau(ctx, 300, 430, 0.3, t, col='ciel', facing=-1, flying=False, emotion='joie' if sl < 0.5 else 'calme', blink=sl < 0.5, ph=1)
    rest = ease((t - (n20 + 0.6 * D20)) / 1.0)
    draw_adam(ctx, 300, 760, 0.6, t, facing=1, emotion='repos' if rest > 0.5 else 'joie', lid=1 - rest, blink=rest < 0.05, pose=blend_pose('down', 'rest', rest), tilt=0.1 * rest)
    draw_eve(ctx, 560, 770, 0.6, t, facing=-1, emotion='repos' if rest > 0.5 else 'joie', lid=1 - rest, blink=rest < 0.05, pose=blend_pose('down', 'rest', rest), tilt=0.1 * rest, ph=1.3)
    bushes(ctx, 1110, t, seed=11)
    # lion qui bâille puis dort ; mouton et lapins couchés
    yawn = bump(t, n20 + 0.15 * D20, 1.6)
    lz = ease((t - (n20 + 0.5 * D20)) / 0.8)
    draw_lion(ctx, 780, 1070, 0.55, t, facing=-1, lying=True, roar=yawn * 0.8, lid=max(1 - lz, 0.0) if yawn < 0.2 else 0.15, blink=False,
              emotion='repos' if lz > 0.5 else 'joie')
    shz = ease((t - (n21 + 0.1)) / 0.8)
    draw_mouton(ctx, 220, 1110, 0.45, t, facing=1, lying=True, lid=1 - shz, blink=shz < 0.05, emotion='repos' if shz > 0.5 else 'joie', ph=0.5)
    for k, x in enumerate([470, 530]):
        draw_lapin(ctx, x, 1110, 0.3, t, facing=1 if k == 0 else -1, lid=1 - shz, blink=shz < 0.05, emotion='repos' if shz > 0.5 else 'joie', ph=k)
    # papillon qui vient se poser sur le nez du lion
    bt = (t - (n21 + 0.6)) / 2.4
    if bt > 0:
        bx, by = lerp(1100, 715, ease(clamp(bt))), lerp(800, 1022, ease(clamp(bt))) + (1 - clamp(bt)) * 60 * math.sin(t * 3)
        butterfly(ctx, bx, by, t, col='#ffb3c7', s=0.9)
    butterfly(ctx, 600 + 200 * math.sin(t * 0.4), 880 + 50 * math.sin(t * 0.9), t, col='#ffe08a', s=0.8, ph=1)
    # feuille qui tombe doucement
    lf = (t - (n21 + 2.4)) / 4.0
    if 0 < lf < 1: fig_leaf(ctx, 260 + 120 * math.sin(lf * 6), lerp(560, 1050, lf), 0.7, math.sin(t * 2) * 0.8, '#5dbb63')
    ctx.restore()
    ctx.set_operator(cairo.OPERATOR_ADD); ctx.set_source(rg(540, 800, 0, 1300, [(0, '#ffcf7a', 0.10), (1, '#ffcf7a', 0)])); ctx.paint(); ctx.set_operator(cairo.OPERATOR_OVER)

def shot_P12(ctx, t, d):
    """Dieu bénit le 7e jour (lumière dorée, médaillon du 7e jour) ; puis abonnement et question finale."""
    n22 = LT('n22', 'P12'); D22 = SP('n22'); n23 = LT('n23', 'P12'); n24 = LT('n24', 'P12'); n25 = LT('n25', 'P12')
    ans = TL.M['answer'] - TL.M['P12']
    def sky(ctx):
        rect(ctx, -400, -900, 3200, 3000, lg(0, 0, 0, 980, [(0, '#5aa0dc', 1), (0.6, '#f3c79a', 1), (1, '#ffe7b8', 1)]))
    meadow(ctx, t, gy=1100, sky=sky, trees=((90, 940, 1.0), (1000, 950, 0.9)), flowers=True)
    G = ease((t - 0.3) / 1.6) * (1 - 0.5 * ease((t - (n23 - 0.5)) / 1.5))
    gold_light(ctx, G, t=t)
    gold_motes(ctx, t, G, n=40, seed=91, region=(0, 400, W, 1100), up=False)
    wave = clamp((t - (n24 + 0.2)) / 0.4) * (1 - clamp((t - (n25 + 0.6)) / 0.4))
    draw_adam(ctx, 370, 640, 0.66, t, facing=1, emotion='joie', look=(0.0, 0.15), pose=blend_pose('down', 'wave_out', wave))
    draw_eve(ctx, 690, 645, 0.66, t, facing=-1, emotion='joie', look=(0.0, 0.15), pose=blend_pose('down', 'wave_out', clamp((t - (n24 + 0.5)) / 0.4) * (1 - clamp((t - (n25 + 0.8)) / 0.4))), ph=1.3)
    bushes(ctx, 1085, t, seed=13)
    # animaux : le lion se réveille et s'étire, les oiseaux s'envolent, sauts de joie
    wake = clamp((t - (n23 + 0.2)) / 0.4)
    draw_lion(ctx, 140, 1045, 0.5, t, facing=1, lying=wake < 0.5, roar=bump(t, n23 + 0.5, 1.0) * 0.8, lid=0.15 + 0.85 * wake, blink=wake > 0.9,
              emotion='repos' if wake < 0.5 else 'joie')
    hp = bump(t, n25 + 0.1, 0.55) * 40 + bump(t, ans + 0.3, 0.55) * 40
    draw_mouton(ctx, 930, 1060 - hp, 0.45, t, facing=-1, ph=0.4)
    draw_lapin(ctx, 520, 1085, 0.36, t, facing=1, hop=clamp((t - n24) / 0.6) if n24 < t < n24 + 0.6 else (clamp((t - ans - 0.6) / 0.6) if ans + 0.6 < t < ans + 1.2 else 0), ph=0.4)
    rock(ctx, 760, 1120, 60, 22)
    draw_lezard(ctx, 760, 1098, 0.3, t, facing=-1, tongue=bump(t, n25 + 0.5, 0.4) + bump(t, ans + 1.2, 0.4))
    for k, (col, x0, y0) in enumerate([('ciel', 150, 820), ('soleil', 1000, 830), ('cardinal', 70, 860)]):
        ta = n23 + 0.6 + k * 0.4; u = ease((t - ta) / 2.4)
        if t < ta: draw_oiseau(ctx, x0, y0, 0.28, t, col=col, facing=1 if k != 1 else -1, flying=False, ph=k)
        else: draw_oiseau(ctx, lerp(x0, 540 + (k - 1) * 260, u), lerp(y0, 470 + 40 * k, u) + 20 * math.sin(t * 2 + k), 0.32, t, col=col, facing=1 if k != 1 else -1, ph=k)
    sparkles(ctx, t, n22 + 0.85 * D22, n=20, seed=101, region=(100, 430, 980, 1050), decay=0.5)
    sparkles(ctx, t, ans + 0.2, n=24, seed=111, region=(60, 420, 1020, 1100), decay=0.7)

SHOT_FN = {n: globals()['shot_' + n] for n in ['P01', 'P02', 'P03', 'P04', 'P05', 'P06', 'P07', 'P08', 'P09', 'P10', 'P11', 'P12']}
