"""Épisode 9 — Genèse 6.5-22 : plans dessinés (P01..P11).
Style « viral » : Noé, sa femme, ses fils et leurs femmes (draw_noe, draw_femme_noe, draw_fils_noe, draw_belle_fille ; plans taille), l'arche (draw_arche), les animaux (draw_serpent, jamais effrayant) et les animaux
de characters.py, toujours en mouvement ; Dieu jamais représenté (lumière dorée, souffle lumineux breath()) ;
soleil et lune sans visage ; aucun zoom (plans fixes, panoramiques, montées et descentes lentes)."""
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

# ================================================================ plans
def shot_P01(ctx, t, d):
    """Accroche : l'arche presque finie sur la colline ; Noé tape du marteau, ses fils travaillent sur le toit."""
    n1 = LT('n01', 'P01'); D1 = SP('n01'); n2 = LT('n02', 'P01')
    hill_scene(ctx, t)
    draw_arche(ctx, 600, 1060, 0.62, t, build=lerp(0.86, 1.0, ease(t / d)), pitch=1.0, door=1.0)
    for k, nom in enumerate(['sem', 'cham', 'japhet']):
        draw_fils_noe(ctx, nom, 420 + k * 170, 720 + 3 * math.sin(t * 6 + k), 0.18, t, facing=1 if k < 2 else -1, pose=hammer_pose(t, k * 1.3), ph=k)
    draw_noe(ctx, 210, 720, 0.66, t, facing=1, emotion='joie' if t > n2 else 'calme', look=(0.6, -0.2) if t < n2 else (0.0, 0.15), pose=hammer_pose(t) if t < n2 else 'wave_out')
    bushes(ctx, 1110, t, seed=131)
    for k in range(3):
        tk = 0.6 + k * 1.3
        burst(ctx, 420 + k * 170 + 60, 700, ((t - tk) % 2.6) / 0.6, 50, n=6)
    birds_flying(ctx, t, [('ciel', 600, 470, 260, 50, 0.7, 0.3), ('soleil', 600, 540, 200, 40, -0.9, 0.28)])

def shot_P02(ctx, t, d):
    """Les hommes nombreux ; la méchanceté grandit : la ville devient grise ; l'Éternel est affligé."""
    n3 = LT('n03', 'P02'); n4 = LT('n04', 'P02'); D4 = SP('n04'); n5 = LT('n05', 'P02')
    dark = ease((t - (n4 + 0.2 * D4)) / 3.0)
    hill_scene(ctx, t, dark=dark)
    town(ctx, t, dark)
    if dark > 0:
        for k in range(5):   # nuages gris qui s'amassent
            cx = (k * 260 + t * 12) % 1400 - 150
            ctx.set_source_rgba(0.35, 0.35, 0.4, 0.55 * dark); ellipse_path(ctx, cx, 520 + 40 * math.sin(k), 200, 60); ctx.fill()
    mood(ctx, 0.3 * dark, col='#2a2a3a')
    sad = ease((t - n5) / 1.0)
    if sad > 0:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 540, 300, 600, '#ffe39a', 0.15 * (1 - sad) + 0.05); ctx.set_operator(cairo.OPERATOR_OVER)

def shot_P03(ctx, t, d):
    """Noé trouve grâce : une lumière dorée l'entoure au milieu du monde gris ; il marche avec Dieu (lumière à ses côtés)."""
    n6 = LT('n06', 'P03'); n7 = LT('n07', 'P03'); n8 = LT('n08', 'P03'); D8 = SP('n08')
    walk = ease((t - (n8 - 0.3)) / (D8 + 0.5))
    cam = 300 * walk
    hill_scene(ctx, t, cam=cam, dark=0.6 * (1 - ease((t - n6) / 2.0)))
    G = ease((t - n6) / 1.0)
    x = 480 + 150 * walk
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, 760, 380, '#ffe39a', 0.45 * G); ctx.set_operator(cairo.OPERATOR_OVER)
    draw_noe(ctx, x, 700 + 5 * abs(math.sin(t * 4)) * (1 if 0 < walk < 1 else 0), 0.72, t, facing=1, emotion='joie' if t > n6 + 0.5 else 'calme', look=(0.5, -0.5), pose='down')
    walking_light(ctx, t, x + 260, 720, a=ease((t - n7) / 0.8) * 0.8)
    bushes(ctx, 1095, t, seed=133, cam=cam)
    gold_motes(ctx, t, G, n=24, seed=41, region=(x - 300, 450, x + 300, 1050))

def shot_P04(ctx, t, d):
    """La famille de Noé : sa femme, puis Sem, Cham et Japhet apparaissent à l'appel de leur nom."""
    n9 = LT('n09', 'P04'); D9 = SP('n09')
    hill_scene(ctx, t)
    xs = [170, 350, 540, 710, 880]
    draw_noe(ctx, xs[0], 700, 0.5, t, facing=1, emotion='joie', look=(0.7, 0.0))
    fu = back((t - 0.3) / 0.5)
    if fu > 0: draw_femme_noe(ctx, xs[1], 710 + 40 * (1 - fu), 0.46, t, facing=1, emotion='joie', look=(-0.5, 0.0), ph=0.7)
    for k, (nom, fr) in enumerate([('sem', 0.55), ('cham', 0.72), ('japhet', 0.88)]):
        ta = n9 + fr * D9; u = back((t - ta) / 0.5)
        if u <= 0: continue
        draw_fils_noe(ctx, nom, xs[2 + k], 720 + 40 * (1 - u), 0.42, t, facing=-1 if k > 0 else 1, emotion='joie', look=(0.5, 0.1), ph=k)
        name_star(ctx, xs[2 + k], 560, t, ta + 0.1)
    bushes(ctx, 1085, t, seed=135)
    draw_mouton(ctx, 980, 1060, 0.36, t, facing=-1, graze=0.6)

def shot_P05(ctx, t, d):
    """« Fais-toi une arche… en cellules… enduite de poix » : un plan lumineux de l'arche se dessine dans le ciel."""
    n10 = LT('n10', 'P05'); g1 = LT('g01', 'P05'); D = SP('g01')
    hill_scene(ctx, t)
    G = ease((t - n10) / 1.0)
    gold_light(ctx, 0.7 * G, t=t)
    blueprint(ctx, 560, 700, 0.55, t, u_out=ease((t - (g1 + 0.05 * D)) / 1.6), u_cells=ease((t - (g1 + 0.40 * D)) / 0.8), u_pitch=ease((t - (g1 + 0.70 * D)) / 0.8), a=G)
    draw_noe(ctx, 300, 760, 0.62, t, facing=1, emotion='surprise' if g1 < t < g1 + 1.5 else 'joie', look=(0.5, -0.7))
    bushes(ctx, 1090, t, seed=137)

def shot_P06(ctx, t, d):
    """La construction : l'arche monte planche après planche, la poix, les trois étages, la fenêtre, la porte."""
    n11 = LT('n11', 'P06'); D11 = SP('n11'); n12 = LT('n12', 'P06'); D12 = SP('n12')
    hill_scene(ctx, t)
    b = ease((t - 0.2) / (n12 - 0.4))
    pitch = ease((t - (n11 + 0.55 * D11)) / 1.5)
    floors = [n12 + 0.15 * D12, n12 + 0.40 * D12]
    draw_arche(ctx, 560, 1060, 0.62, t, build=b, pitch=pitch, door=ease((t - (n12 + 0.75 * D12)) / 0.6), window=ease((t - (n12 + 0.55 * D12)) / 0.5))
    for k in range(3):   # les trois étages s'illuminent
        tk = n12 + (0.10 + 0.08 * k) * D12
        y = 1060 - 0.62 * (40 + k * 130)
        g = bump(t, tk, 1.0)
        if g > 0:
            ctx.set_line_width(8); ctx.set_source_rgba(1, 0.9, 0.5, 0.8 * g); ctx.move_to(560 - 240, y); ctx.line_to(560 + 240, y); ctx.stroke()
    for k, nom in enumerate(['sem', 'cham', 'japhet']):
        draw_fils_noe(ctx, nom, 300 + k * 260, 840 + 4 * math.sin(t * 6 + k), 0.22, t, facing=1 if k < 2 else -1, pose=hammer_pose(t, k * 1.3), ph=k)
    draw_noe(ctx, 160, 730, 0.6, t, facing=1, emotion='joie', look=(0.7, -0.2), pose=hammer_pose(t, 0.7))
    bushes(ctx, 1110, t, seed=139)
    for k in range(4):
        tk = 0.4 + k * 0.9
        burst(ctx, 330 + k * 180, 860, ((t - tk) % 3.6) / 0.6, 50, n=6)

def shot_P07(ctx, t, d):
    """Le déluge est annoncé (nuages au loin) ; « j'établis mon alliance avec toi » : le fil doré descend sur la famille."""
    n13 = LT('n13', 'P07'); g2 = LT('g02', 'P07'); D = SP('g02')
    clouds_a = ease((t - (n13 + 0.1)) / 2.0)
    def sky(ctx):
        sky_fill(ctx, 980, ('#5a8ac0', '#b0c8d8', '#f0e8d0'))
        for k in range(6):
            cx = 100 + k * 190 + 10 * math.sin(t * 0.3 + k)
            ctx.set_source_rgba(0.3, 0.32, 0.4, 0.7 * clouds_a); ellipse_path(ctx, cx, 470 + 30 * math.sin(k * 2), 170, 60); ctx.fill()
    hill_scene(ctx, t, sky=sky)
    draw_arche(ctx, 560, 1000, 0.5, t, build=1.0, pitch=1.0, door=1.0)
    gold_light(ctx, 0.7 * ease((t - g2) / 0.8), t=t)
    golden_thread(ctx, t, 540, 380, 540, 700, ease((t - (g2 + 0.1 * D)) / 1.2))
    show = [1.0, (t - (g2 + 0.62 * D)) / 0.4, (t - (g2 + 0.40 * D)) / 0.4, (t - (g2 + 0.43 * D)) / 0.4, (t - (g2 + 0.46 * D)) / 0.4,
            (t - (g2 + 0.78 * D)) / 0.4, (t - (g2 + 0.81 * D)) / 0.4, (t - (g2 + 0.84 * D)) / 0.4]
    family_row(ctx, t, show, s=0.3, y=800)
    bushes(ctx, 1095, t, seed=141)

def shot_P08(ctx, t, d):
    """« Une alliance, c'est une promesse solennelle » : le fil doré fait un nœud de lumière autour de la famille et de l'arche."""
    n14 = LT('n14', 'P08'); D = SP('n14')
    hill_scene(ctx, t)
    draw_arche(ctx, 560, 1000, 0.5, t)
    family_row(ctx, t, [1.0] * 8, s=0.3, y=800)
    rb = ease((t - (n14 + 0.1 * D)) / 1.6)
    if rb > 0:
        ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        n = int(120 * rb)
        for k in range(n):
            a0 = k / 120 * 2 * PI - PI / 2; a1 = (k + 1) / 120 * 2 * PI - PI / 2
            ctx.set_source_rgba(1, 0.86, 0.45, 0.9)
            ctx.move_to(540 + math.cos(a0) * 470, 780 + math.sin(a0) * 260); ctx.line_to(540 + math.cos(a1) * 470, 780 + math.sin(a1) * 260); ctx.stroke()
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 540, 520, 90, '#ffe39a', 0.7 * rb); ctx.set_operator(cairo.OPERATOR_OVER)
    golden_thread(ctx, t, 540, 330, 540, 520, 1.0, a=1.0)
    bushes(ctx, 1095, t, seed=143)
    sparkles(ctx, t, n14 + 0.7 * D, n=22, seed=171, region=(100, 500, 980, 1000), decay=0.6)

def shot_P09(ctx, t, d):
    """Les animaux viennent deux par deux vers l'arche ; les fils montent des paniers de provisions."""
    n15 = LT('n15', 'P09'); D = SP('n15')
    hill_scene(ctx, t)
    draw_arche(ctx, 460, 1000, 0.55, t, door=1.0)
    for k, col in enumerate(['cardinal', 'ciel']):
        ta = n15 + (0.15 + 0.1 * k) * D; u = ease((t - ta) / 2.5)
        if t > ta:
            for j in range(2): draw_oiseau(ctx, lerp(1200, 560 + 60 * j, u), lerp(420, 640 - 30 * j, u) + 14 * math.sin(t * 3 + j), 0.24, t, col=col, facing=-1, ph=k + j)
    tp = n15 + 0.75 * D
    for k, nom in enumerate(['sem', 'japhet']):
        u = ease((t - tp - k * 0.4) / 2.0)
        if t > tp:
            x = lerp(900, 700, u); y = lerp(860, 760, u)
            draw_fils_noe(ctx, nom, x, y, 0.24, t, facing=-1, pose='hold', ph=k)
            basket(ctx, x, y + 70, 0.5)
    bushes(ctx, 1110, t, seed=145)
    pair_walk(ctx, t, n15 + 0.05 * D, 'lion', 1050, 0.44, speed=130, x0=1300)
    pair_walk(ctx, t, n15 + 0.22 * D, 'mouton', 1075, 0.42, speed=120, x0=1300)
    pair_walk(ctx, t, n15 + 0.40 * D, 'lapin', 1100, 0.32, speed=150, x0=1300)

def shot_P10(ctx, t, d):
    """« Noé exécuta tout ce que Dieu lui avait ordonné » : l'arche achevée au soleil couchant, la famille devant."""
    n16 = LT('n16', 'P10'); D = SP('n16')
    def sky(ctx):
        sky_fill(ctx, 980, ('#4a6ab0', '#f0a87a', '#ffd8a0'))
        sun(ctx, 860, 820, 66, t)
    hill_scene(ctx, t, sky=sky)
    draw_arche(ctx, 540, 1000, 0.55, t)
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 540, 860, 500, '#ffd877', 0.3 * bump(t, n16 + 0.6 * D, 2.5)); ctx.set_operator(cairo.OPERATOR_OVER)
    family_row(ctx, t, [1.0] * 8, s=0.3, y=820)
    bushes(ctx, 1100, t, seed=147)
    sparkles(ctx, t, n16 + 0.6 * D, n=24, seed=181, region=(150, 480, 930, 1000), decay=0.5)

def shot_P11(ctx, t, d):
    """Fin : abonnement ; questions (les trois fils ; pourquoi l'arche) ; réponse : étoiles sur Sem, Cham, Japhet, nuages au loin."""
    n17 = LT('n17', 'P11'); n18 = LT('n18', 'P11'); n19 = LT('n19', 'P11')
    ans = TL.M['answer'] - TL.M['P11']
    hill_scene(ctx, t)
    draw_arche(ctx, 560, 1000, 0.5, t)
    wave = clamp((t - (n17 + 0.2)) / 0.4) * (1 - clamp((t - (n18 + 0.2)) / 0.4))
    draw_noe(ctx, 200, 720, 0.6, t, facing=1, emotion='joie', look=(0.0, 0.15), pose=blend_pose('down', 'wave_out', wave))
    for k, nom in enumerate(['sem', 'cham', 'japhet']):
        draw_fils_noe(ctx, nom, 480 + k * 180, 800, 0.36, t, facing=-1 if k else 1, emotion='joie', look=(0.0, 0.15), ph=k)
        name_star(ctx, 480 + k * 180, 680, t, n18 + 0.8 + 0.3 * k)
    bushes(ctx, 1095, t, seed=149)
    if t > ans:
        for k in range(5):
            ctx.set_source_rgba(0.3, 0.32, 0.4, 0.6 * ease((t - ans) / 1.0)); ellipse_path(ctx, 100 + k * 220, 470, 150, 50); ctx.fill()
    sparkles(ctx, t, ans + 0.1, n=20, seed=191, region=(300, 600, 1000, 1000), decay=0.7)

SHOT_FN = {n: globals()['shot_' + n] for n in ['P01', 'P02', 'P03', 'P04', 'P05', 'P06', 'P07', 'P08', 'P09', 'P10', 'P11']}
