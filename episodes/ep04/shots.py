"""Épisode 4 — Genèse 2.4-17 : plans dessinés (P01..P13).
Style « viral » : l'homme (draw_adam, plans taille, tunique de feuilles ; la femme n'est créée qu'au v. 22) et les animaux
de characters.py, toujours en mouvement ; Dieu jamais représenté (lumière dorée, souffle lumineux breath()) ;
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

# ================================================================ plans
def shot_P01(ctx, t, d):
    """Accroche : le jardin, le fleuve qui brille, deux arbres spéciaux ; l'homme regarde l'un puis l'autre."""
    n1 = LT('n01', 'P01'); D1 = SP('n01'); n2 = LT('n02', 'P01')
    garden(ctx, t, cam=60 + 30 * math.sin(t * 0.3))
    gl, gk = n1 + 0.70 * D1, n1 + 0.84 * D1
    tree_of_life(ctx, 215, 1060, 1.55, t, glo=0.4 + 0.6 * bump(t, gl, 1.6) + 0.5 * clamp((t - n2) / 0.4) * (0.5 + 0.5 * math.sin(t * 4)))
    tree_knowledge(ctx, 870, 1060, 1.55, t, glo=0.2 + 0.8 * bump(t, gk, 1.6) + 0.5 * clamp((t - n2) / 0.4) * (0.5 - 0.5 * math.sin(t * 4)))
    sh = t - (n1 + 0.25 * D1)
    if 0 < sh < 1.4:   # le fleuve brille
        x = lerp(-200, 1300, sh / 1.4)
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, 1035, 140, '#ffffff', 0.5); ctx.set_operator(cairo.OPERATOR_OVER)
    look = (-0.8, -0.3) if gl < t < gk else ((0.8, -0.3) if gk < t < n2 + 0.3 else (0.8 * math.sin(t * 2.5), -0.2))
    draw_adam(ctx, 545, 690, 0.66, t, facing=1 if look[0] > 0 else -1, emotion='surprise' if t > n2 else 'joie', look=(abs(look[0]), look[1]),
              pose='down', tilt=0.08 * math.sin(t * 2.5) * clamp((t - n2) / 0.4))
    bushes(ctx, 1085, t, seed=21)
    birds_flying(ctx, t, [('ciel', 540, 470, 260, 50, 0.7, 0.34), ('soleil', 540, 560, 200, 40, -0.9, 0.3)])
    butterfly(ctx, 540 + 300 * math.sin(t * 0.7), 560 + 40 * math.sin(t * 1.3), t, col='#ffb3c7', s=0.9)

def shot_P02(ctx, t, d):
    """Les origines : la terre est encore nue, sans arbuste ni herbe, sans pluie, sans homme pour la cultiver."""
    n4 = LT('n04', 'P02'); D4 = SP('n04')
    cam = lerp(0, 300, ease(t / d))
    barren(ctx, t, cam=cam)
    ctx.save(); ctx.translate(-cam, 0)
    clouds(ctx, [(300 + t * 20, 520, 0.7, 0), (1000 + t * 14, 440, 0.6, 0)], 0, a=0.85)
    # « il n'avait pas plu » : un nuage passe… sans une goutte
    # « aucun arbuste, aucune herbe » : petites places vides, en pointillé
    for k, (x, fr) in enumerate([(250, 0.12), (560, 0.20), (880, 0.28)]):
        ta = n4 + fr * D4; u = back((t - ta) / 0.4)
        a = clamp((t - ta) / 0.3) * (1 - ease((t - (d - 0.6)) / 0.6))
        if a > 0:
            ctx.set_line_width(4); ctx.set_dash([10, 9], t * 20); ctx.set_source_rgba(1, 1, 1, 0.75 * a)
            ctx.move_to(x + cam * 0.0, 1040); ctx.line_to(x, 1040 - 90 * u); ctx.stroke()
            ellipse_path(ctx, x, 1040 - 110 * u, 46 * u, 30 * u); ctx.stroke(); ctx.set_dash([])
    ctx.restore()
    # tourbillon de poussière qui traverse
    dt = (t - (n4 + 0.55 * D4)) / 3.0
    if 0 < dt < 1:
        x = lerp(-150, 1250, dt)
        for i in range(26):
            a = t * 6 + i * 0.6; r = 20 + i * 4
            ctx.set_source_rgba(*hx('#c9a06a', 0.5 * math.sin(dt * PI))); ctx.arc(x + math.cos(a) * r, 1040 - i * 9 + math.sin(a) * 6, 4, 0, 2 * PI); ctx.fill()
    # « point d'homme pour cultiver le sol » : un sillon vide
    sl = ease((t - (n4 + 0.80 * D4)) / 0.8)
    if sl > 0:
        ctx.set_line_width(6); ctx.set_dash([16, 12], 0); ctx.set_source_rgba(1, 1, 1, 0.6 * sl)
        ctx.move_to(180, 1120); ctx.line_to(180 + 700 * sl, 1105); ctx.stroke(); ctx.set_dash([])

def shot_P03(ctx, t, d):
    """« Une vapeur s'éleva de la terre, et arrosa toute la surface du sol. »"""
    n5 = LT('n05', 'P03'); D5 = SP('n05')
    wet = ease((t - (n5 + 0.45 * D5)) / 2.5)
    barren(ctx, t, wet=wet)
    mist(ctx, t, ease((t - (n5 + 0.1 * D5)) / 1.2))
    # gouttelettes qui scintillent
    v = seeded(120, 15)
    for i in range(30):
        a, b, c = v[i * 3:i * 3 + 3]
        ta = n5 + 0.5 * D5 + c * 2.5
        if t > ta:
            al = math.exp(-(t - ta) * 0.8)
            ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, a * W, 1000 + b * 140, 14, '#e8ffff', 0.6 * al); ctx.set_operator(cairo.OPERATOR_OVER)

def shot_P04(ctx, t, d):
    """« L'Éternel Dieu forma l'homme de la poussière de la terre » : la poussière se rassemble, l'homme est formé (encore sans vie)."""
    n6 = LT('n06', 'P04'); D6 = SP('n06')
    barren(ctx, t, wet=1.0)
    gold_light(ctx, 0.55 * ease((t - n6) / 1.5), t=t, cx=540)
    u = clamp((t - (n6 + 0.15 * D6)) / (0.45 * D6))
    dust_cloud(ctx, t, u, 560, 640)
    a = ease((u - 0.55) / 0.45)
    dust_adam(ctx, 560, 640, 0.78, t, 1.0, a=a, facing=-1, emotion='calme', lid=0.0, blink=False, pose='down')
    soil_ridge(ctx, 1080, t)
    gold_motes(ctx, t, 0.6 * ease((t - n6) / 1.5), n=30, seed=41, region=(150, 420, 950, 1050))

def shot_P05(ctx, t, d):
    """« Il souffla dans ses narines un souffle de vie » : souffle lumineux, les couleurs reviennent, il respire, ouvre les yeux."""
    n7 = LT('n07', 'P05'); D7 = SP('n07'); n8 = LT('n08', 'P05')
    barren(ctx, t, wet=1.0)
    mist(ctx, t, 0.4)
    gold_light(ctx, 0.5, t=t, cx=540)
    br = ease((t - (n7 + 0.25 * D7)) / 0.8) * (1 - ease((t - (n7 + 0.80 * D7)) / 1.0))
    life = ease((t - (n7 + 0.62 * D7)) / 1.2)
    breathe = bump(t, n7 + 0.70 * D7, 1.4)
    lid = ease((t - (n7 + 0.85 * D7)) / 0.5)
    em = 'surprise' if n7 + 0.85 * D7 < t < n8 + 0.6 else 'joie'
    dust_adam(ctx, 560, 640 - 10 * breathe, 0.78, t, 1 - life, facing=-1, emotion=em if lid > 0.5 else 'calme', lid=lid, blink=lid > 0.99,
              look=(0.4, -0.2) if t < n8 + 1.5 else (0.2, 0.1), pose=blend_pose('down', 'open', bump(t, n8 + 0.4, 2.2)))
    if br > 0: breath(ctx, 532, 668, t, br)
    soil_ridge(ctx, 1080, t)
    if life > 0:
        sparkles(ctx, t, n7 + 0.65 * D7, n=20, seed=55, region=(360, 480, 760, 1000), decay=0.7)
        burst(ctx, 560, 640, (t - (n7 + 0.70 * D7)) / 0.9, 260, n=12)
    # un premier brin vert pousse près de lui (signe de vie)
    if t > n8:
        sprout(ctx, 820, 1075, clamp((t - n8) / 1.2), 1.2); sprout(ctx, 300, 1078, clamp((t - n8 - 0.5) / 1.2), 1.0)

def shot_P06(ctx, t, d):
    """« L'Éternel Dieu planta un jardin en Éden, du côté de l'orient, et il y mit l'homme. »"""
    n9 = LT('n09', 'P06'); D9 = SP('n09')
    cam = lerp(0, 700, ease((t - 0.2) / (D9 * 0.75)))
    t_plant = n9 + 0.10 * D9
    def sky(ctx):
        sky_fill(ctx, 980, ('#5aa9e0', '#a9d8f0', '#ffe7b8'))
        sun(ctx, 1500, 620, 66, t)   # l'orient, à droite
    garden(ctx, t, cam=cam, sky=sky, trees_u=lambda k, tx: (t - t_plant - (tx + 200) / 2000 * D9 * 0.7) / 0.6)
    ta = n9 + 0.72 * D9; u = ease((t - ta) / 1.0)
    if u > 0:
        swirl(ctx, 560, 700, t, 1 - u, r=180)
        ctx.push_group()
        draw_adam(ctx, 560, 680 + 30 * (1 - u), 0.72, t, facing=1, emotion='surprise' if t < ta + 1.6 else 'joie', look=(0.7 * math.sin(t * 1.5), -0.3), pose=blend_pose('down', 'open', clamp((t - ta - 0.8) / 0.6)))
        ctx.pop_group_to_source(); ctx.paint_with_alpha(u)
    bushes(ctx, 1085, t, seed=23)
    birds_flying(ctx, t, [('cardinal', 300, 480, 200, 40, 0.8, 0.3), ('ciel', 800, 540, 150, 40, -0.7, 0.3)])

def shot_P07(ctx, t, d):
    """« Des arbres de toute espèce, agréables à voir et bons à manger » : il cueille une figue et la goûte."""
    n10 = LT('n10', 'P07'); D = SP('n10')
    garden(ctx, t, cam=300, river=False)
    tree(ctx, 900, 1000, 1.5, t, fruit='fig', fr=11, ph=1.0)
    tree(ctx, 170, 1000, 1.4, t, fruit='#f39c34', fr=10, ph=2.0)
    sparkles(ctx, t, n10 + 0.50 * D, n=18, seed=71, region=(40, 560, 1040, 880), decay=0.8)
    tp = n10 + 0.70 * D
    reach = clamp((t - (tp - 0.6)) / 0.5) * (1 - clamp((t - (tp + 0.6)) / 0.5))
    hold = clamp((t - (tp + 0.6)) / 0.5)
    draw_adam(ctx, 520, 650, 0.78, t, facing=1, emotion='joie', look=(0.7, -0.5 * reach), pose=blend_pose(blend_pose('down', 'reach', reach), 'hold', hold))
    if t > tp:
        u = ease((t - tp) / 0.6)
        if t < tp + 0.6: fx, fy = 520 + 313 * 0.78, 650 - 45 * 0.78 - 18
        else:
            v = ease((t - tp - 0.6) / 0.5); fx, fy = lerp(520 + 313 * 0.78, 520 + 40, v), lerp(650 - 53, 650 + 75 * 0.78 + 20, v)
        fig(ctx, fx, fy, 15)
        if t > tp + 1.6:   # une bouchée : la figue est croquée
            ctx.set_source_rgba(*hx('#f2c2a8')); ctx.arc(fx + 11, fy - 6, 8, 0, 2 * PI); ctx.fill()
        burst(ctx, 520 + 313 * 0.78, 597, (t - tp) / 0.6, 60, n=6)
    bushes(ctx, 1085, t, seed=25)
    draw_lapin(ctx, 230, 1075, 0.36, t, facing=1, hop=clamp((t - n10 - 1.0) / 0.6) if n10 + 1.0 < t < n10 + 1.6 else 0, ph=0.3)
    draw_oiseau(ctx, 950, 760 + 4 * math.sin(t * 2), 0.3, t, col='soleil', facing=-1, flying=False, ph=1)

def shot_P08(ctx, t, d):
    """Au milieu du jardin : l'arbre de la vie et l'arbre de la connaissance du bien et du mal."""
    n11 = LT('n11', 'P08'); D = SP('n11')
    tl_, tk = n11 + 0.30 * D, n11 + 0.62 * D
    garden(ctx, t, cam=120 + 60 * math.sin(t * 0.2), river=False, flowers=True)
    tree_of_life(ctx, 290, 1000, 1.4, t, glo=0.3 + 0.7 * ease((t - tl_) / 0.6))
    tree_knowledge(ctx, 800, 1000, 1.4, t, glo=0.1 + 0.8 * ease((t - tk) / 0.6))
    burst(ctx, 290, 760, (t - tl_) / 0.8, 200, n=12); burst(ctx, 800, 760, (t - tk) / 0.8, 200, n=12, col='#e6dcff')
    look = (-0.8, -0.5) if tl_ < t < tk else ((0.8, -0.5) if t >= tk else (0.0, -0.3))
    draw_adam(ctx, 545, 760, 0.58, t, facing=1 if look[0] >= 0 else -1, emotion='surprise' if (tl_ < t < tl_ + 1) or (tk < t < tk + 1) else 'joie', look=(abs(look[0]), look[1]))
    bushes(ctx, 1090, t, seed=27)
    butterfly(ctx, 300 + 120 * math.sin(t * 0.8), 700 + 60 * math.sin(t * 1.4), t, col='#ffe08a', s=0.8)
    birds_flying(ctx, t, [('olive', 800, 520, 120, 40, 0.9, 0.28)])

def shot_P09(ctx, t, d):
    """Vue du ciel : un fleuve sort d'Éden et se divise en quatre bras (Pischon, Guihon, Hiddékel, Euphrate)."""
    n12 = LT('n12', 'P09'); D12 = SP('n12'); n13 = LT('n13', 'P09'); D13 = SP('n13')
    rect(ctx, 0, 0, W, H, lg(0, 0, 0, H, [(0, '#7fc96e', 1), (0.6, '#5aae55', 1), (1, '#3f8f45', 1)]))
    v = seeded(300, 61)
    for i in range(70):   # arbres vus d'en haut
        a, b, c, e = v[i * 4:i * 4 + 4]
        x, y = a * W, 380 + b * 820
        ctx.set_source_rgba(*hx('#2f7a38', 0.35)); ctx.arc(x + 6, y + 8, 16 + 12 * c, 0, 2 * PI); ctx.fill()
        ctx.set_source_rgba(*hx(['#3e9a4e', '#4fae5a', '#5dbb63'][i % 3])); ctx.arc(x, y, 16 + 12 * c, 0, 2 * PI); ctx.fill()
    # Éden : le jardin lumineux en haut
    ex, ey = 540, 440
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, ex, ey, 220, '#fff0b8', 0.5 + 0.1 * math.sin(t * 2)); ctx.set_operator(cairo.OPERATOR_OVER)
    grow = ease((t - (n12 + 0.1 * D12)) / 1.6)
    BR = [((540, 520), (300, 700), (110, 980)), ((540, 520), (470, 780), (420, 1180)), ((540, 520), (640, 800), (700, 1180)), ((540, 520), (800, 700), (1000, 960))]
    def stem(u):
        ctx.move_to(ex, ey); ctx.line_to(ex, lerp(ey, 520, u))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for wdt, col in [(40, '#1f8f94'), (28, '#3fc4ca'), (8, '#bff4f6')]:
        ctx.set_line_width(wdt); ctx.set_source_rgba(*hx(col)); stem(grow); ctx.stroke()
    div = ease((t - (n12 + 0.62 * D12)) / 1.4)
    names = [n13 + 0.02 * D13, n13 + 0.50 * D13, n13 + 0.66 * D13, n13 + 0.86 * D13]
    for k, (p0, p1, p2) in enumerate(BR):
        if div <= 0: break
        # courbe tracée progressivement
        pts = []
        for j in range(31):
            u = j / 30 * div
            x = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0]; y = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1]
            pts.append((x, y))
        hl = bump(t, names[k], 1.6)
        for wdt, col in [(34, '#1f8f94'), (24, '#3fc4ca'), (6, '#bff4f6')]:
            ctx.set_line_width(wdt + 10 * hl); ctx.set_source_rgba(*hx(col)); ctx.move_to(*pts[0])
            for p in pts[1:]: ctx.line_to(*p)
            ctx.stroke()
        if hl > 0:
            ctx.set_operator(cairo.OPERATOR_ADD)
            for p in pts[::5]: glow(ctx, p[0], p[1], 40, '#ffffff', 0.35 * hl)
            ctx.set_operator(cairo.OPERATOR_OVER)
        # le courant : petites lueurs qui descendent
        for m in range(4):
            q = ((t * 0.25 + m / 4) % 1.0) * div
            idx = min(int(q / max(div, 1e-6) * 30), 30)
            px, py = pts[idx]; ctx.set_source_rgba(1, 1, 1, 0.8); ctx.arc(px, py, 4, 0, 2 * PI); ctx.fill()
    # Pischon : le pays de Havila, plein d'or
    if t > names[0] + 0.4:
        a = ease((t - names[0] - 0.4) / 0.6)
        for i in range(10):
            gx = 150 + (i % 5) * 45 + 20 * math.sin(i); gy = 900 + (i // 5) * 40 + 15 * math.cos(i * 1.7)
            ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, gx, gy, 22, '#ffd23f', 0.6 * a * (0.6 + 0.4 * math.sin(t * 5 + i))); ctx.set_operator(cairo.OPERATOR_OVER)
            ctx.set_source_rgba(*hx('#f6c453', a)); ctx.move_to(gx, gy - 8); ctx.line_to(gx + 8, gy); ctx.line_to(gx, gy + 8); ctx.line_to(gx - 8, gy); ctx.close_path(); ctx.fill()
    for k, (col, ph) in enumerate([('ciel', 0), ('cardinal', 2.1)]):
        x = (t * 90 + k * 600) % 1400 - 200
        draw_oiseau(ctx, x, 620 + 140 * k + 20 * math.sin(t * 2 + ph), 0.3, t, col=col, facing=1, ph=ph)

def shot_P10(ctx, t, d):
    """Cultiver et garder : il arrose les jeunes pousses qui fleurissent, puis protège un jeune arbre."""
    n14 = LT('n14', 'P10'); D14 = SP('n14'); n15 = LT('n15', 'P10'); D15 = SP('n15')
    garden(ctx, t, cam=500, river=True)
    tw = n14 + 0.55 * D14
    water = clamp((t - (tw - 0.4)) / 0.5) * (1 - clamp((t - (n15 + 0.45 * D15)) / 0.5))
    protect = clamp((t - (n15 + 0.50 * D15)) / 0.6)
    pose = blend_pose(blend_pose('down', 'hold', water), 'pet', protect)
    draw_adam(ctx, 400, 640, 0.78, t, facing=1, emotion='joie', look=(0.5, 0.6 * water + 0.3 * protect), pose=pose)
    # jeune arbre à protéger (à droite)
    sway = math.sin(t * 2.2) * 0.12 * (1 - protect)
    ctx.save(); ctx.translate(780, 1060); ctx.rotate(sway)
    ctx.set_source_rgba(*hx('#7a5534')); rr(ctx, -6, -170, 12, 172, 5); ctx.fill()
    for (ox, oy, r) in [(0, -190, 46), (-30, -165, 30), (30, -168, 32)]:
        ctx.arc(ox, oy, r, 0, 2 * PI); ctx.set_source_rgba(*hx('#6cc66a')); ctx.fill()
    ctx.restore()
    if protect > 0:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 760, 900, 160, '#fff3c4', 0.35 * protect); ctx.set_operator(cairo.OPERATOR_OVER)
    soil_ridge(ctx, 1065, t)
    # pousses qui fleurissent sous l'eau
    for k, x in enumerate([280, 360, 440, 520, 600]):
        g = clamp((t - (tw + 0.3 + k * 0.35)) / 0.8)
        sprout(ctx, x, 1060, 0.3 + 0.7 * g, 1.1)
        if g > 0.8: flower(ctx, x, 1000, 1.0, (g - 0.8) / 0.2, ['#ff8fab', '#ffd23f', '#ffffff', '#c9a0ff', '#ff8fab'][k], t, ph=k)
    if water > 0:   # gouttes d'eau qui tombent des mains
        for i in range(12):
            ph = (t * 1.4 + i / 12) % 1.0
            x = 400 + (i % 4 - 1.5) * 26 + ph * 90; y = 640 + 312 * 0.78 + ph * 200
            ctx.set_source_rgba(*hx('#7fe0f0', 0.9 * water * (1 - ph))); ellipse_path(ctx, x, y, 5, 8); ctx.fill()
    # un petit oiseau se pose sur le jeune arbre protégé
    tb = n15 + 0.70 * D15; u = ease((t - tb) / 1.2)
    if t > tb: draw_oiseau(ctx, lerp(1200, 790, u), lerp(500, 845, u) - math.sin(u * PI) * 80, 0.26, t, col='cardinal', facing=-1, flying=u < 0.97, ph=1)

def shot_P11(ctx, t, d):
    """L'ordre de l'Éternel Dieu : tous les arbres permis… sauf l'arbre de la connaissance du bien et du mal."""
    n16 = LT('n16', 'P11'); g1 = LT('g01', 'P11'); Dg = SP('g01')
    tall, tbut, tdie = g1 + 0.05 * Dg, g1 + 0.40 * Dg, g1 + 0.82 * Dg
    garden(ctx, t, cam=200, river=False)
    allg = ease((t - tall) / 0.8) * (1 - ease((t - tbut) / 0.8))
    for k, (x, kind) in enumerate([(120, '#f39c34'), (960, 'fig')]):
        tree(ctx, x, 1000, 1.2, t, fruit=kind, fr=10 if kind != 'fig' else 12, ph=k)
    sparkles(ctx, t, tall + 0.2, n=24, seed=81, region=(40, 500, 1040, 950), decay=0.6)
    tree_knowledge(ctx, 760, 990, 1.15, t, glo=ease((t - tbut) / 0.6) * (0.7 + 0.3 * math.sin(t * 2)))
    G = ease((t - n16) / 1.2) * (1 - 0.5 * ease((t - (d - 1.2)) / 1.2))
    gold_light(ctx, G * 0.9, t=t, cx=380)
    look = (0.2, -0.9) if t < tbut else (0.9, -0.4)
    em = 'surprise' if tbut < t < tbut + 1.2 else ('calme' if t > tdie else 'joie')
    draw_adam(ctx, 380, 650, 0.78, t, facing=1, emotion=em, look=look, pose=blend_pose('down', 'open', allg), tilt=0.06 * bump(t, tdie + 1.2, 1.2))
    bushes(ctx, 1085, t, seed=29)
    if t > tdie:   # la lumière baisse doucement : un avertissement sérieux
        ctx.set_source_rgba(*hx('#1a2350', 0.18 * ease((t - tdie) / 1.0))); ctx.paint()

def shot_P12(ctx, t, d):
    """« Tous les arbres… sauf un seul ! » ; puis le soir : l'homme est encore seul, il regarde passer des oiseaux deux par deux."""
    n17 = LT('n17', 'P12'); D17 = SP('n17'); n18 = LT('n18', 'P12')
    dusk = ease((t - (n18 - 0.4)) / 2.0)
    def sky(ctx):
        sky_fill(ctx, 980)
        if dusk > 0: rect(ctx, -400, -900, 3200, 3000, lg(0, 0, 0, 980, [(0, '#3b3f8a', dusk), (0.6, '#e98a6a', dusk), (1, '#ffd09a', dusk)]))
        sun(ctx, 860, lerp(470, 820, dusk), 60, t)
    garden(ctx, t, cam=420, sky=sky, river=True)
    # rangée d'arbres qui s'illuminent un à un… sauf un
    for k, x in enumerate([110, 330, 760, 970]):
        g = ease((t - (n17 + 0.05 * D17 + k * 0.25)) / 0.4) * (1 - dusk)
        if g > 0:
            ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, 820, 120, '#fff3c4', 0.35 * g); ctx.set_operator(cairo.OPERATOR_OVER)
    tree_knowledge(ctx, 545, 990, 0.9, t, glo=0.6 * bump(t, n17 + 0.35 * D17, 2.0))
    alone = clamp((t - n18) / 0.6)
    draw_adam(ctx, 545, 760, 0.56, t, facing=1, emotion='calme' if alone > 0.5 else 'joie', look=(0.8, -0.6) if alone > 0.5 else (0.3, -0.2), ph=0.4)
    bushes(ctx, 1090, t, seed=31)
    # des oiseaux passent deux par deux
    for k, (col, y0) in enumerate([('ciel', 480), ('soleil', 560)]):
        ta = n18 + 0.3 + k * 1.0; x = -150 + (t - ta) * 230
        if t > ta and x < 1250:
            draw_oiseau(ctx, x, y0 + 18 * math.sin(t * 3 + k), 0.3, t, col=col, facing=1, ph=k)
            draw_oiseau(ctx, x - 80, y0 + 30 + 18 * math.sin(t * 3 + k + 1), 0.3, t, col=col, facing=1, ph=k + 0.5)
    if dusk > 0: ctx.set_source_rgba(*hx('#2a1f4a', 0.2 * dusk)); ctx.paint()

def shot_P13(ctx, t, d):
    """Fin : abonnement, question « lequel était interdit ? » ; réponse : l'arbre de la connaissance du bien et du mal."""
    n19 = LT('n19', 'P13'); n20 = LT('n20', 'P13'); n21 = LT('n21', 'P13')
    ans = TL.M['answer'] - TL.M['P13']
    garden(ctx, t, cam=80, river=True)
    q1 = clamp((t - (n20 + 0.3)) / 0.3)
    alt = 0.5 + 0.5 * math.sin(t * 5) if n21 < t < ans else 0.5
    tree_of_life(ctx, 210, 1000, 1.15, t, glo=0.3 + 0.5 * q1 * alt * (1 - clamp((t - ans) / 0.4)))
    tree_knowledge(ctx, 880, 1000, 1.15, t, glo=0.1 + 0.5 * q1 * (1 - alt) + 0.9 * clamp((t - ans) / 0.4))
    if t > ans:
        u = (t - ans) % 1.4 / 1.4
        ctx.set_line_width(6); ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - u)); ctx.arc(880, 820, 120 + 80 * u, 0, 2 * PI); ctx.stroke()
    wave = clamp((t - (n20 + 0.2)) / 0.4) * (1 - clamp((t - (n21 + 0.4)) / 0.4))
    look = (0.0, 0.15) if t < n21 else ((-0.8, -0.3) if math.sin(t * 5) > 0 else (0.8, -0.3)) if t < ans else (0.9, -0.3)
    draw_adam(ctx, 545, 700, 0.66, t, facing=1 if look[0] >= 0 else -1, emotion='joie', look=(abs(look[0]), look[1]), pose=blend_pose('down', 'wave_out', wave))
    bushes(ctx, 1085, t, seed=33)
    draw_lapin(ctx, 330, 1075, 0.34, t, facing=1, hop=clamp((t - n19 - 0.4) / 0.6) if n19 + 0.4 < t < n19 + 1.0 else (clamp((t - ans - 0.5) / 0.6) if ans + 0.5 < t < ans + 1.1 else 0))
    birds_flying(ctx, t, [('ciel', 540, 480, 280, 50, 0.7, 0.3), ('cardinal', 540, 560, 220, 40, -0.8, 0.28)])
    sparkles(ctx, t, ans + 0.1, n=22, seed=121, region=(700, 600, 1040, 1000), decay=0.7)

SHOT_FN = {n: globals()['shot_' + n] for n in ['P01', 'P02', 'P03', 'P04', 'P05', 'P06', 'P07', 'P08', 'P09', 'P10', 'P11', 'P12', 'P13']}
