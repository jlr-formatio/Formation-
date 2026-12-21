"""Moteur de rendu des shorts « La Bible racontée » (Le Fil des Alliances).
Usage par build.py. Les épisodes importent tout depuis ce module : `from core import *`.
Règles : 1080x1920, 30 fps, AUCUN zoom (plans fixes, panoramiques et montées lentes seulement)."""
import cairo, math, random, sys, os, re, subprocess, importlib.util, types, json
import numpy as np

W, H, FPS = 1080, 1920, 30
PI = math.pi
EP = None   # épisode chargé (voir load_episode)

def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x

def ease(x):
    x = clamp(x); return x * x * (3 - 2 * x)

def lerp(a, b, x): return a + (b - a) * x

def hx(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)

def mixc(c1, c2, x):
    a, b = hx(c1), hx(c2); return tuple(lerp(a[i], b[i], x) for i in range(3))

def lg(x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, c, a in stops: g.add_color_stop_rgba(o, *hx(c, a))
    return g

def rg(cx, cy, r0, r1, stops, cx1=None, cy1=None):
    g = cairo.RadialGradient(cx, cy, r0, cx if cx1 is None else cx1, cy if cy1 is None else cy1, r1)
    for o, c, a in stops: g.add_color_stop_rgba(o, *hx(c, a))
    return g

def paint(ctx, src, alpha=1.0):
    ctx.set_source(src)
    if alpha >= 0.999: ctx.paint()
    else: ctx.paint_with_alpha(alpha)

def rect(ctx, x, y, w, h, src):
    ctx.set_source(src); ctx.rectangle(x, y, w, h); ctx.fill()

def glow(ctx, x, y, r, c, a):
    ctx.set_source(rg(x, y, 0, r, [(0, c, a), (0.45, c, a * 0.45), (1, c, 0)]))
    ctx.arc(x, y, r, 0, 2 * PI); ctx.fill()

def ellipse_path(ctx, x, y, rx, ry, ang=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * PI); ctx.restore()

def wave_poly(ctx, x0, x1, ybase, amp, wl, ph, to_y, step=12):
    ctx.move_to(x0, to_y)
    x = x0
    while x <= x1 + step:
        ctx.line_to(x, ybase + amp * math.sin(x / wl * 2 * PI + ph) + amp * 0.4 * math.sin(x / (wl * 0.53) * 2 * PI - ph * 1.3))
        x += step
    ctx.line_to(x1 + step, to_y); ctx.close_path()

def wave_line(ctx, x0, x1, ybase, amp, wl, ph, step=12):
    x = x0; ctx.move_to(x, ybase + amp * math.sin(x / wl * 2 * PI + ph))
    while x <= x1:
        x += step; ctx.line_to(x, ybase + amp * math.sin(x / wl * 2 * PI + ph))

def rr(ctx, x, y, w, h, r):
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -PI / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, PI / 2)
    ctx.arc(x + r, y + h - r, r, PI / 2, PI); ctx.arc(x + r, y + r, r, PI, 1.5 * PI); ctx.close_path()

RNG = random.Random(7)

def seeded(n, seed):
    r = random.Random(seed); return [r.random() for _ in range(n)]

def make_grain():
    rs = np.random.RandomState(3)
    n = rs.randint(0, 255, (H, W)).astype(np.uint8)
    a = 13
    arr = np.zeros((H, W, 4), np.uint8)
    v = (n.astype(np.uint16) * a // 255).astype(np.uint8)
    arr[..., 0] = v; arr[..., 1] = v; arr[..., 2] = v; arr[..., 3] = a
    s = cairo.ImageSurface.create_for_data(memoryview(arr.copy()), cairo.FORMAT_ARGB32, W, H)
    return s, arr

GRAIN_S, _GA = make_grain()

def overlay_finish(ctx):
    ctx.set_source_surface(GRAIN_S, 0, 0); ctx.paint()
    ctx.set_source(rg(540, 900, 600, 1350, [(0, '#000000', 0), (1, '#000000', 0.28)])); ctx.paint()

def day_sky(ctx, y0, y1, a=1.0):
    rect(ctx, -400, y0 - 2000, W + 1600, (y1 - y0) + 2000, lg(0, y0, 0, y1, [(0, '#4fa6df', a), (0.6, '#8fcdef', a), (1, '#dff3fb', a)]))

def clouds(ctx, items, t, a=1.0, dx=0):
    for (x, y, s, sp) in items:
        xx = x + t * sp + dx
        for (ox, oy, r) in [(-60, 10, 46), (0, -12, 62), (64, 6, 50), (120, 16, 36), (-110, 20, 30)]:
            ctx.set_source_rgba(1, 1, 1, 0.85 * a)
            ellipse_path(ctx, xx + ox * s, y + oy * s, r * s * 1.15, r * s * 0.8); ctx.fill()
        ctx.set_source_rgba(0.78, 0.88, 0.95, 0.5 * a)
        ellipse_path(ctx, xx + 20 * s, y + 34 * s, 150 * s, 20 * s); ctx.fill()

def sea(ctx, ytop, x0, x1, t, deep='#0f6f7a', top='#2bb3b8', crest='#8fe0e3', amp=7):
    ctx.set_source(lg(0, ytop, 0, H, [(0, top, 1), (1, deep, 1)]))
    wave_poly(ctx, x0, x1, ytop, amp, 220, t * 1.1, H + 50); ctx.fill()
    ctx.set_line_width(4); ctx.set_source_rgba(*hx(crest, 0.7))
    wave_line(ctx, x0, x1, ytop, amp, 220, t * 1.1); ctx.stroke()
    for i in range(1, 9):
        yy = ytop + i * i * 9 + 14
        ctx.set_line_width(2 + i * 0.4); ctx.set_source_rgba(*hx(crest, 0.18))
        for k in range(5):
            xs = (k * 260 + (i * 97) + t * (8 + i)) % (x1 - x0 + 400) + x0 - 200
            ctx.move_to(xs, yy); ctx.line_to(xs + 70 + i * 8, yy); ctx.stroke()

HILL_FAR = [(-200, 900), (60, 830), (300, 870), (560, 810), (820, 860), (1100, 820), (1400, 870), (1700, 840), (1800, 900)]

def far_hills(ctx, dy=0, col='#b7a7a0'):
    ctx.set_source(lg(0, 800 + dy, 0, 920 + dy, [(0, col, 1), (1, '#c9b8a6', 1)]))
    ctx.move_to(-200, 950 + dy)
    for i in range(len(HILL_FAR) - 1):
        (x0, y0), (x1, y1) = HILL_FAR[i], HILL_FAR[i + 1]
        mx = (x0 + x1) / 2
        ctx.curve_to(mx, y0 + dy, mx, y1 + dy, x1, y1 + dy)
    ctx.line_to(1800, 950 + dy); ctx.close_path(); ctx.fill()

def land_layers():
    # (fill top colour, fill bottom colour, shadow colour, list of crest points)
    return [
        ('#d6a560', '#b97f3c', '#a8693a', [(-200, 1010), (120, 930), (380, 985), (640, 905), (900, 975), (1150, 930), (1450, 990), (1750, 950)]),
        ('#e0b46c', '#c7893f', '#b0703a', [(-200, 1120), (180, 1040), (460, 1100), (760, 1060), (1060, 1130), (1350, 1080), (1750, 1140)]),
    ]

def hill_path(ctx, pts, dy, bottom):
    ctx.move_to(pts[0][0], bottom)
    ctx.line_to(pts[0][0], pts[0][1] + dy)
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        mx = (x0 + x1) / 2
        ctx.curve_to(mx, y0 + dy, mx, y1 + dy, x1, y1 + dy)
    ctx.line_to(pts[-1][0], bottom); ctx.close_path()

def draw_land(ctx, dy=0, green=None, t=0):
    """green: None or reveal x (world) for grass."""
    for li, (c0, c1, sh, pts) in enumerate(land_layers()):
        ctx.set_source(lg(0, 900 + dy, 0, 1500 + dy, [(0, c0, 1), (1, c1, 1)]))
        hill_path(ctx, pts, dy, 2000); ctx.fill_preserve()
        if green is not None:
            ctx.save(); ctx.clip_preserve()
            gx = green
            ctx.new_path(); ctx.move_to(-300, -100)
            y = -100
            while y < 2100:
                ctx.line_to(gx + 40 * math.sin(y / 70 + li), y); y += 30
            ctx.line_to(-300, 2100); ctx.close_path()
            ctx.set_source(lg(0, 900 + dy, 0, 1500 + dy, [(0, '#6cc66a' if li == 0 else '#5dbb63', 1), (1, '#3f9a4b', 1)]))
            ctx.fill()
            ctx.restore()
        ctx.new_path()
        # shadow planes on the right faces of crests
        for i in range(1, len(pts) - 1):
            x, y = pts[i]
            ctx.set_source(rg(x + 160, y + dy + 140, 10, 260, [(0, '#000000', 0.10), (1, '#000000', 0)]))
            ctx.arc(x + 160, y + dy + 140, 260, 0, 2 * PI); ctx.fill()
        # light edge
        ctx.set_line_width(5); ctx.set_source_rgba(1, 0.95, 0.8, 0.35)
        ctx.move_to(pts[0][0], pts[0][1] + dy)
        for i in range(len(pts) - 1):
            (x0, y0), (x1, y1) = pts[i], pts[i + 1]
            mx = (x0 + x1) / 2
            ctx.curve_to(mx, y0 + dy, mx, y1 + dy, x1, y1 + dy)
        ctx.stroke()

def shore_path(ctx, sx, t):
    # sea in the lower-right part; sx shifts the shoreline horizontally (world)
    ctx.move_to(2000, 960)
    ctx.line_to(1150 + sx, 1000)
    ctx.curve_to(860 + sx, 1080, 700 + sx, 1180, 560 + sx, 1300)
    ctx.curve_to(400 + sx, 1430, 250 + sx, 1560, -300, 1640)
    ctx.line_to(-300, 2100); ctx.line_to(2000, 2100); ctx.close_path()

def draw_shore_sea(ctx, sx, t, a=1.0):
    ctx.save()
    shore_path(ctx, sx, t)
    ctx.set_source(lg(0, 960, 0, 1900, [(0, '#33bcc0', a), (0.5, '#1fa2a8', a), (1, '#0f6f7a', a)])); ctx.fill_preserve()
    ctx.clip()
    for i in range(14):
        yy = 1060 + i * 62
        ctx.set_line_width(3); ctx.set_source_rgba(*hx('#a8ecee', 0.22 * a))
        for k in range(4):
            xs = (k * 380 + i * 133 + t * (10 + i % 3 * 5)) % 1900 - 200
            ctx.move_to(xs, yy); ctx.line_to(xs + 90, yy); ctx.stroke()
    ctx.restore()
    # beach and foam
    ctx.set_line_width(26); ctx.set_source_rgba(*hx('#f2d79a', 0.85 * a)); shore_line(ctx, sx - 8); ctx.stroke()
    for k in range(2):
        ph = (t * 0.35 + k * 0.5) % 1.0
        ctx.set_line_width(7); ctx.set_source_rgba(1, 1, 1, (0.75 * (1 - ph)) * a)
        shore_line(ctx, sx + 14 + ph * 40); ctx.stroke()

def shore_line(ctx, sx):
    ctx.move_to(1150 + sx, 1000)
    ctx.curve_to(860 + sx, 1080, 700 + sx, 1180, 560 + sx, 1300)
    ctx.curve_to(400 + sx, 1430, 250 + sx, 1560, -300, 1640)

def sprout(ctx, x, y, g, sc=1.0):
    if g <= 0: return
    h = 70 * sc * ease(g)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*hx('#3f9a4b')); ctx.set_line_width(7 * sc)
    ctx.move_to(x, y); ctx.curve_to(x - 6 * sc, y - h * 0.5, x + 6 * sc, y - h * 0.8, x, y - h); ctx.stroke()
    lf = ease((g - 0.35) / 0.65)
    if lf > 0:
        for s in (-1, 1):
            ctx.save(); ctx.translate(x, y - h); ctx.rotate(s * (0.9 - 0.4 * lf))
            ctx.set_source_rgba(*hx('#6cc66a'))
            ellipse_path(ctx, s * 22 * sc * lf, -8 * sc, 24 * sc * lf, 11 * sc * lf, 0); ctx.fill(); ctx.restore()

def grass_tufts(ctx, xs, ys, t, a=1.0, seedheads=True):
    for i, (x, y) in enumerate(zip(xs, ys)):
        sway = math.sin(t * 1.6 + i) * 4
        ctx.set_line_width(4); ctx.set_source_rgba(*hx('#2f8a3e', 0.8 * a))
        for k in range(-2, 3):
            ctx.move_to(x + k * 7, y); ctx.curve_to(x + k * 9, y - 22, x + k * 12 + sway, y - 34, x + k * 14 + sway, y - 44 - abs(k) * -4)
            ctx.stroke()
        if seedheads and i % 2 == 0:
            ctx.set_source_rgba(*hx('#d9c27a', 0.9 * a))
            ellipse_path(ctx, x + 2 + sway, y - 56, 6, 12, 0.2); ctx.fill()

def fruit_tree(ctx, x, y, s, t, kind='round', ph=0):
    ctx.set_source_rgba(*hx('#7a5534')); ctx.rectangle(x - 9 * s, y - 70 * s, 18 * s, 70 * s); ctx.fill()
    sw = math.sin(t * 1.2 + ph) * 0.02
    ctx.save(); ctx.translate(x, y - 70 * s); ctx.rotate(sw)
    cols = ('#3e9a4e', '#4fae5a') if kind == 'round' else ('#8aa27a', '#a5b893')
    for (ox, oy, r, c) in [(0, -40, 58, 0), (-42, -16, 40, 1), (44, -18, 42, 1), (0, -70, 38, 1)]:
        ctx.set_source_rgba(*hx(cols[c])); ctx.arc(ox * s, oy * s, r * s, 0, 2 * PI); ctx.fill()
    fc = '#6b3a6b' if kind == 'round' else '#3b4a26'
    for (ox, oy) in [(-20, -30), (18, -48), (30, -10), (-36, -4), (4, -6)]:
        ctx.set_source_rgba(*hx(fc)); ctx.arc(ox * s, oy * s, (6 if kind == 'round' else 4) * s, 0, 2 * PI); ctx.fill()
    ctx.restore()

def dark_ocean(ctx, t, hz=780, warm=0.0):
    rect(ctx, 0, 0, W, hz, lg(0, 0, 0, hz, [(0, '#03050e', 1), (1, '#0d1736', 1)]))
    rect(ctx, 0, hz, W, H - hz, lg(0, hz, 0, H, [(0, '#0c1736', 1), (1, '#03050c', 1)]))
    for i in range(1, 34):
        f = (i / 34) ** 1.7
        y = hz + f * (H - hz)
        ctx.set_line_width(1 + f * 4); ctx.set_source_rgba(0.45, 0.62, 0.9, 0.05 + 0.03 * f)
        for k in range(3):
            x = ((k * 420 + i * 151 - t * (6 + f * 30)) % 1500) - 200
            ctx.move_to(x, y); ctx.line_to(x + 60 + f * 220, y); ctx.stroke()

def draw_book(ctx, cx, cy, t, flip_t0=0.5, flip_d=1.3, glow_a=1.0):
    # cover
    ctx.set_source(lg(cx - 440, 0, cx + 440, 0, [(0, '#5a3220', 1), (0.5, '#7a4a2b', 1), (1, '#5a3220', 1)]))
    ctx.move_to(cx, cy - 120); ctx.curve_to(cx - 200, cy - 160, cx - 380, cy - 130, cx - 450, cy - 90)
    ctx.line_to(cx - 450, cy + 230); ctx.curve_to(cx - 380, cy + 190, cx - 200, cy + 180, cx, cy + 230)
    ctx.curve_to(cx + 200, cy + 180, cx + 380, cy + 190, cx + 450, cy + 230); ctx.line_to(cx + 450, cy - 90)
    ctx.curve_to(cx + 380, cy - 130, cx + 200, cy - 160, cx, cy - 120); ctx.close_path(); ctx.fill()
    ctx.set_line_width(4); ctx.set_source_rgba(*hx('#e8b84f', 0.8))
    ctx.move_to(cx - 438, cy + 214); ctx.curve_to(cx - 370, cy + 176, cx - 200, cy + 166, cx, cy + 214)
    ctx.curve_to(cx + 200, cy + 166, cx + 370, cy + 176, cx + 438, cy + 214); ctx.stroke()
    # pages
    for s in (-1, 1):
        ctx.set_source(lg(cx, 0, cx + s * 420, 0, [(0, '#d9c49a', 1), (0.12, '#f8ecd0', 1), (1, '#fbf1da', 1)]))
        ctx.move_to(cx, cy - 104); ctx.curve_to(cx + s * 180, cy - 150, cx + s * 350, cy - 120, cx + s * 420, cy - 82)
        ctx.line_to(cx + s * 420, cy + 200); ctx.curve_to(cx + s * 350, cy + 166, cx + s * 180, cy + 160, cx, cy + 204)
        ctx.close_path(); ctx.fill()
        ctx.set_line_width(4); ctx.set_source_rgba(0.55, 0.45, 0.3, 0.22)
        for i in range(7):
            yy = cy - 70 + i * 34
            ctx.move_to(cx + s * 70, yy - 8 + i * 0.5); ctx.curve_to(cx + s * 160, yy - 24, cx + s * 280, yy - 16, cx + s * 360, yy - 6); ctx.stroke()
    # turning page
    u = ease((t - flip_t0) / flip_d)
    if 0 < u < 1:
        ex = math.cos(PI * u) * 420
        lift = math.sin(PI * u) * 70
        ctx.set_source_rgba(*hx('#fff6e2', 0.97))
        ctx.move_to(cx, cy - 104); ctx.curve_to(cx + ex * 0.45, cy - 150 - lift, cx + ex * 0.85, cy - 130 - lift, cx + ex, cy - 90 - lift * 0.6)
        ctx.line_to(cx + ex, cy + 196 - lift * 0.6); ctx.curve_to(cx + ex * 0.85, cy + 160 - lift, cx + ex * 0.45, cy + 156 - lift, cx, cy + 204)
        ctx.close_path(); ctx.fill()
    # glow and sparkles
    ga = glow_a * (0.55 + 0.45 * ease((t - flip_t0) / 1.2))
    ctx.set_operator(cairo.OPERATOR_ADD)
    glow(ctx, cx, cy - 160, 520, '#f6c453', 0.30 * ga)
    ctx.set_operator(cairo.OPERATOR_OVER)
    vals = seeded(160, 11)
    for i in range(40):
        a, b, c, e = vals[i * 4:i * 4 + 4]
        per = 3.5 + 2 * c
        ph = (t / per + a) % 1.0
        x = cx + (b - 0.5) * 520 + math.sin(t * 1.3 + i) * 14
        y = cy - 120 - ph * 620
        al = math.sin(ph * PI) * 0.9 * ga
        glow(ctx, x, y, 10 + 8 * e, '#ffe39a', al * 0.6)
        ctx.set_source_rgba(1, 0.95, 0.75, al); ctx.arc(x, y, 2.5 + 2 * e, 0, 2 * PI); ctx.fill()

def text_center(ctx, txt, y, size, color, family='Fredoka', stroke=None, sw=0, alpha=1.0):
    ctx.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    xb, yb, tw, th, xa, ya = ctx.text_extents(txt)
    x = (W - tw) / 2 - xb
    ctx.move_to(x, y); ctx.text_path(txt)
    if stroke:
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_width(sw); ctx.set_source_rgba(*hx(stroke, alpha)); ctx.stroke_preserve()
    ctx.set_source_rgba(*hx(color, alpha)); ctx.fill()
    return tw

def breath(ctx, xh, yh, t, a=1.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for j in range(7):
        pts = []
        for k in range(0, 61):
            u = k / 60
            x = xh - 560 * (1 - u)
            y = yh + math.sin(x * 0.011 + t * 1.4 + j * 0.8) * (18 + j * 5) * (0.4 + 0.6 * (1 - u)) + (j - 3) * 13 * (1 - u * 0.6)
            pts.append((x, y))
        for wdt, al in [(34, 0.05), (18, 0.10), (8, 0.22), (2.5, 0.8)]:
            g = cairo.LinearGradient(xh - 560, 0, xh + 10, 0)
            g.add_color_stop_rgba(0, 1, 0.9, 0.65, 0); g.add_color_stop_rgba(0.7, 1, 0.92, 0.7, 0.9 * a * al); g.add_color_stop_rgba(1, 1, 0.95, 0.85, 0)
            ctx.set_line_width(wdt); ctx.set_source(g)
            ctx.move_to(*pts[0])
            for p in pts[1:]: ctx.line_to(*p)
            ctx.stroke()
    ctx.set_operator(cairo.OPERATOR_ADD)
    glow(ctx, xh - 80, yh, 240, '#ffd98a', 0.30 * a)
    ctx.set_operator(cairo.OPERATOR_OVER)

CLOUDS = [(200, 520, 1.1, 6), (760, 700, 0.9, 4), (430, 900, 0.7, 5), (900, 430, 0.8, 3), (120, 1020, 0.6, 4)]

def landscape(ctx, t, cam, green=None, sprouts=None, trees=None):
    ctx.save(); ctx.translate(-cam, 0)
    day_sky(ctx, 0, 900)
    clouds(ctx, [(c[0] + 200, c[1] - 80, c[2], c[3]) for c in CLOUDS[:4]], t, a=0.95)
    rect(ctx, -300, 860, 2200, 200, lg(0, 860, 0, 1000, [(0, '#2bb3b8', 1), (1, '#1fa2a8', 1)]))
    far_hills(ctx, col='#9fb09a' if green is not None and green > 1600 else '#b7a7a0')
    draw_land(ctx, 0, green=green, t=t)
    if trees: trees(ctx, t)
    draw_shore_sea(ctx, 0, t)
    if sprouts: sprouts(ctx, t)
    ctx.restore()

def fig_leaf(ctx, x, y, s, ang, col):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.set_source_rgba(*hx(col))
    for (ox, oy, rx, ry, a) in [(0, -30, 18, 34, 0), (-24, -14, 16, 28, -0.9), (24, -14, 16, 28, 0.9), (-14, 6, 12, 18, -1.9), (14, 6, 12, 18, 1.9)]:
        ellipse_path(ctx, ox * s, oy * s, rx * s, ry * s, a); ctx.fill()
    ctx.set_line_width(2 * s); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.move_to(0, 10 * s); ctx.line_to(0, -50 * s); ctx.stroke()
    ctx.restore()

# ================= générique : titres, frise, refrains, sous-titres =================
def text_fit(ctx, txt, y, size, color, family='Fredoka', stroke='#0b1028', sw=8, alpha=1.0, maxw=960):
    ctx.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    s = size
    while s > 24:
        ctx.set_font_size(s)
        if ctx.text_extents(txt)[2] <= maxw: break
        s -= 2
    return text_center(ctx, txt, y, s, color, family=family, stroke=stroke, sw=sw, alpha=alpha)

def title_bg(ctx):
    rect(ctx, 0, 0, W, H, rg(540, 1150, 0, 1350, [(0, '#24356f', 1), (0.55, '#10183a', 1), (1, '#060a1a', 1)]))

def shot_TITLE(ctx, t, d):
    title_bg(ctx)
    draw_book(ctx, 540, 1180, t)
    a = ease((t - 0.4) / 0.8)
    text_fit(ctx, 'Le Fil des Alliances', 360, 40, '#c9d0f0', family='Nunito', sw=6, alpha=a)
    text_fit(ctx, 'La Bible racontée', 490, 104, '#fff3d6', sw=10, alpha=a)
    b = ease((t - 1.0) / 0.8)
    text_fit(ctx, f'Épisode {EP.NUM}', 590, 46, '#fff3d6', family='Nunito', sw=7, alpha=b)
    text_fit(ctx, EP.TITLE, 690, 66, '#f6c453', sw=9, alpha=b)

def shot_ENDCARD(ctx, t, d):
    title_bg(ctx)
    draw_book(ctx, 540, 1080, t, flip_t0=0.3, flip_d=1.3)
    a = ease(t / 0.8)
    text_fit(ctx, 'La Bible racontée', 430, 96, '#fff3d6', sw=10, alpha=a)
    text_fit(ctx, 'Le Fil des Alliances', 525, 46, '#c9d0f0', family='Nunito', sw=6, alpha=a)
    b = ease((t - 0.8) / 0.8)
    text_fit(ctx, 'Prochain épisode :', 1370, 42, '#fff3d6', family='Nunito', sw=7, alpha=b)
    text_fit(ctx, EP.NEXT, 1438, 50, '#f6c453', family='Nunito', sw=8, alpha=b)
    c = ease((t - 1.4) / 0.6)
    if c > 0:
        rr(ctx, 540 - 190, 1475, 380, 100, 50); ctx.set_source_rgba(*hx('#e3262b', c)); ctx.fill()
        text_center(ctx, "S'abonner", 1543, 52, '#ffffff', family='Nunito', alpha=c)
    fade = ease((t - (d - 0.9)) / 0.9)
    if fade > 0: ctx.set_source_rgba(0, 0, 0, fade); ctx.paint()

# Refrain « Il y eut un soir… » : étalonnage ambre -> indigo -> aube
GRADE_KEYS = [(-0.05, '#ff9a3c', 0.0), (0.14, '#ff9a3c', 0.26), (0.33, '#0b1230', 0.55), (0.45, '#0b1230', 0.5), (0.62, '#ffb38a', 0.28), (0.85, '#ffb38a', 0.0)]
def grade(ctx, T):
    for (rs, rd) in EP.TL.REFRAINS:
        u = (T - rs) / rd
        if u < GRADE_KEYS[0][0] or u > GRADE_KEYS[-1][0]: continue
        for k in range(len(GRADE_KEYS) - 1):
            u0, c0, a0 = GRADE_KEYS[k]; u1, c1, a1 = GRADE_KEYS[k + 1]
            if u0 <= u <= u1:
                x = (u - u0) / (u1 - u0); col = mixc(c0, c1, x)
                ctx.set_source_rgba(col[0], col[1], col[2], lerp(a0, a1, x)); ctx.paint(); break

# Frise des 7 jours de la Création (épisodes 1 à 3). Icônes 0..6 = jours 1..7.
MX = [156 + i * 128 for i in range(7)]; MY = 288; MR = 44
def medallion_icon(ctx, i, cx):
    sky = lg(0, MY - MR, 0, MY + MR, [(0, '#5fb3e6', 1), (1, '#cdeefa', 1)])
    if i == 0:
        rect(ctx, cx - MR, MY - MR, MR, 2 * MR, lg(0, MY - MR, 0, MY + MR, [(0, '#ffe08a', 1), (1, '#f6c453', 1)]))
        rect(ctx, cx, MY - MR, MR, 2 * MR, lg(0, MY - MR, 0, MY + MR, [(0, '#0b1230', 1), (1, '#1b2759', 1)]))
    elif i == 1:
        rect(ctx, cx - MR, MY - MR, 2 * MR, 2 * MR, sky)
        ctx.set_source_rgba(*hx('#7fd6da')); ctx.rectangle(cx - MR, MY - MR, 2 * MR, 18); ctx.fill()
        ctx.set_source_rgba(*hx('#1fa2a8')); wave_poly(ctx, cx - MR, cx + MR, MY + 22, 5, 30, 0, MY + MR + 5, step=4); ctx.fill()
    elif i == 2:
        rect(ctx, cx - MR, MY - MR, 2 * MR, 2 * MR, sky)
        ctx.set_source_rgba(*hx('#1fa2a8')); ctx.rectangle(cx - MR, MY + 18, 2 * MR, 40); ctx.fill()
        ctx.set_source_rgba(*hx('#5dbb63')); ctx.move_to(cx - MR, MY + 34); ctx.curve_to(cx - 20, MY - 6, cx + 20, MY + 4, cx + MR, MY + 14); ctx.line_to(cx + MR, MY + MR); ctx.line_to(cx - MR, MY + MR); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*hx('#7a5534')); ctx.rectangle(cx + 8, MY - 6, 6, 18); ctx.fill()
        ctx.set_source_rgba(*hx('#3e9a4e')); ctx.arc(cx + 11, MY - 12, 14, 0, 2 * PI); ctx.fill()
    elif i == 3:  # astres : soleil + lune
        rect(ctx, cx - MR, MY - MR, MR, 2 * MR, lg(0, MY - MR, 0, MY + MR, [(0, '#5fb3e6', 1), (1, '#cdeefa', 1)]))
        rect(ctx, cx, MY - MR, MR, 2 * MR, lg(0, MY - MR, 0, MY + MR, [(0, '#0b1230', 1), (1, '#1b2759', 1)]))
        ctx.set_source_rgba(*hx('#ffd23f')); ctx.arc(cx - 20, MY - 4, 14, 0, 2 * PI); ctx.fill()
        ctx.set_source_rgba(*hx('#f3f0dc')); ctx.arc(cx + 20, MY - 6, 11, 0, 2 * PI); ctx.fill()
        ctx.set_source_rgba(*hx('#1b2759')); ctx.arc(cx + 25, MY - 10, 9, 0, 2 * PI); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.arc(cx + 12, MY + 20, 2, 0, 2 * PI); ctx.fill(); ctx.arc(cx + 30, MY + 12, 1.6, 0, 2 * PI); ctx.fill()
    elif i == 4:  # poissons et oiseaux
        rect(ctx, cx - MR, MY - MR, 2 * MR, 2 * MR, sky)
        ctx.set_source_rgba(*hx('#1fa2a8')); ctx.rectangle(cx - MR, MY + 6, 2 * MR, 40); ctx.fill()
        ctx.set_source_rgba(*hx('#ff8c42')); ellipse_path(ctx, cx - 6, MY + 24, 13, 7); ctx.fill()
        ctx.move_to(cx + 6, MY + 24); ctx.line_to(cx + 16, MY + 16); ctx.line_to(cx + 16, MY + 32); ctx.close_path(); ctx.fill()
        ctx.set_line_width(3.5); ctx.set_source_rgba(*hx('#2b2b3a'))
        ctx.move_to(cx - 18, MY - 18); ctx.curve_to(cx - 12, MY - 24, cx - 6, MY - 24, cx, MY - 16); ctx.curve_to(cx + 6, MY - 24, cx + 12, MY - 24, cx + 18, MY - 18); ctx.stroke()
    elif i == 5:  # animaux terrestres et humains
        rect(ctx, cx - MR, MY - MR, 2 * MR, 2 * MR, sky)
        ctx.set_source_rgba(*hx('#5dbb63')); ctx.rectangle(cx - MR, MY + 16, 2 * MR, 40); ctx.fill()
        for (ox, c) in [(-12, '#8a5a3c'), (12, '#6b4a2f')]:
            ctx.set_source_rgba(*hx(c)); ctx.arc(cx + ox, MY - 10, 8, 0, 2 * PI); ctx.fill()
            rr(ctx, cx + ox - 9, MY, 18, 22, 8); ctx.fill()
    elif i == 6:  # repos : soir paisible
        rect(ctx, cx - MR, MY - MR, 2 * MR, 2 * MR, lg(0, MY - MR, 0, MY + MR, [(0, '#f7b267', 1), (1, '#f4845f', 1)]))
        ctx.set_source_rgba(*hx('#5dbb63')); ctx.move_to(cx - MR, MY + 24); ctx.curve_to(cx - 10, MY + 6, cx + 10, MY + 6, cx + MR, MY + 24); ctx.line_to(cx + MR, MY + MR); ctx.line_to(cx - MR, MY + MR); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.arc(cx, MY - 10, 9, 0, 2 * PI); ctx.fill()

def medallion(ctx, i, lit, flash):
    cx = MX[i]
    if lit > 0:
        ctx.save(); ctx.arc(cx, MY, MR, 0, 2 * PI); ctx.clip()
        ctx.push_group(); medallion_icon(ctx, i, cx); ctx.pop_group_to_source(); ctx.paint_with_alpha(lit); ctx.restore()
        ctx.set_line_width(4); ctx.set_source_rgba(1, 0.96, 0.85, 0.9 * lit); ctx.arc(cx, MY, MR, 0, 2 * PI); ctx.stroke()
    if lit < 1:
        ctx.set_line_width(3); ctx.set_dash([7, 8]); ctx.set_source_rgba(1, 1, 1, 0.6 * (1 - lit)); ctx.arc(cx, MY, MR, 0, 2 * PI); ctx.stroke(); ctx.set_dash([])
    if flash > 0:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, cx, MY, 110, '#ffd977', 0.55 * flash); ctx.set_operator(cairo.OPERATOR_OVER)
        ctx.set_line_width(5); ctx.set_source_rgba(1, 0.85, 0.4, 0.9 * flash); ctx.arc(cx, MY, MR + 8, 0, 2 * PI); ctx.stroke()

def frise(ctx, T):
    F = getattr(EP, 'FRISE', None)
    if not F: return
    TL = EP.TL
    vis = 0.0
    for (rs, rd) in TL.REFRAINS:
        vis = max(vis, ease((T - (rs - 0.4)) / 0.4) * (1 - ease((T - (rs + rd + 1.4)) / 0.5)))
    if F.get('on_from'):
        vis = max(vis, ease((T - (TL.M[F['on_from']] + 0.3)) / 0.5) * (1 - ease((T - TL.M['ENDCARD'] + 0.3) / 0.5)))
    if vis <= 0.001: return
    ctx.push_group()
    rr(ctx, 92, 222, 896, 132, 66); ctx.set_source_rgba(*hx('#0b1028', 0.42)); ctx.fill()
    for i in range(7):
        lit, flash = (1.0 if i < F.get('already', 0) else 0.0), 0.0
        if i in F['days']:
            k = F['days'].index(i)
            if k < len(TL.DINGS):
                dt = T - TL.DINGS[k]; lit = ease(dt / 0.45); flash = math.exp(-dt * 2.2) if dt > 0 else 0
        for k, qi in enumerate(F.get('quiz', [])):
            if qi == i and k < len(TL.QDINGS):
                qt = T - TL.QDINGS[k]
                if qt > 0: flash = max(flash, math.exp(-qt * 1.8))
        medallion(ctx, i, lit, flash)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(vis)

def wrap(ctx, text, maxw):
    words = text.split(' '); lines = []; cur = ''
    for w in words:
        c = (cur + ' ' + w).strip()
        if ctx.text_extents(c)[4] <= maxw or not cur: cur = c
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

SUB_SIZE = 60
def build_subs():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10); c = cairo.Context(surf)
    c.select_font_face('Fredoka', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(SUB_SIZE)
    out = []
    for (i, v, t) in EP.LINES:
        txt = EP.SUB.get(i, t)
        sents = [s for s in re.split(r'(?<=[.!?…:»])[ \t\n]+', txt) if s.strip()]   # les espaces insécables ne coupent pas
        chunks = []
        for s in sents:
            ls = wrap(c, s, 900)
            for k in range(0, len(ls), 2): chunks.append(ls[k:k + 2])
        merged = []
        for ch in chunks:
            if merged and len(merged[-1]) == 1 and len(ch) == 1 and c.text_extents(merged[-1][0] + ' ' + ch[0])[4] <= 900 and len(merged[-1][0]) < 14:
                merged[-1] = [merged[-1][0] + ' ' + ch[0]]
            else: merged.append(ch)
        start = EP.TL.place[i]; dur = EP.TL.SPEECH[i]
        tot = sum(len(' '.join(ch)) for ch in merged); tcur = start
        for n_, ch in enumerate(merged):
            dd = dur * len(' '.join(ch)) / tot
            out.append((tcur, tcur + dd, ch, v, n_ == len(merged) - 1)); tcur += dd
    return out

def subtitles(ctx, T):
    for (s, e, ch, v, last) in EP.SUBS:
        if s <= T < e + (0.18 if last else 0):
            a = ease((T - s) / 0.08) * ((1 - ease((T - e) / 0.18)) if last else 1)
            ctx.select_font_face('Fredoka', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(SUB_SIZE)
            lh = 76; y0 = 1395 - (len(ch) - 1) * lh / 2
            for k, ln in enumerate(ch):
                xb, yb, tw, th, xa, ya = ctx.text_extents(ln)
                x = (W - tw) / 2 - xb; y = y0 + k * lh + 20
                ctx.move_to(x + 3, y + 6); ctx.text_path(ln); ctx.set_source_rgba(0, 0, 0, 0.35 * a); ctx.fill()
                ctx.move_to(x, y); ctx.text_path(ln)
                ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_width(12); ctx.set_source_rgba(*hx('#0b1028', 0.92 * a)); ctx.stroke_preserve()
                ctx.set_source_rgba(*hx({'G': '#ffd877', 'S': '#bff0a8'}.get(v, '#ffffff'), a)); ctx.fill()

# ================= compositeur et encodage =================
XF = 0.6
def shot_at(T):
    act = []; ST = EP.TL.SHOT_TIMES
    for k, (n, s, e) in enumerate(ST):
        a0 = s - (XF / 2 if k > 0 else 0); a1 = e + (XF / 2 if k < len(ST) - 1 else 0)
        if a0 <= T < a1: act.append((k, n, s, e))
    return act

def frame(T, surf=None):
    if surf is None: surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    ctx.set_source_rgb(0, 0, 0); ctx.paint()
    for j, (k, n, s, e) in enumerate(shot_at(T)):
        fn = EP.SHOT_FN[n]
        if j == 0: fn(ctx, T - s, e - s)
        else:
            x = clamp((T - (s - XF / 2)) / XF)
            ctx.push_group(); fn(ctx, T - s, e - s); ctx.pop_group_to_source(); ctx.paint_with_alpha(ease(x))
    grade(ctx, T)
    overlay_finish(ctx)
    frise(ctx, T)
    subtitles(ctx, T)
    surf.flush()
    return surf

def render_range(f0, f1, out):
    tmp = out[:-4] + '.part.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-threads', '1', tmp], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    for f in range(f0, f1):
        frame(f / FPS, surf); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); rc = p.wait()
    if rc == 0: os.replace(tmp, out)
    return rc

# ================= chargement d'un épisode =================
def _load(path, name, extra=None):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    if extra: m.__dict__.update(extra)
    spec.loader.exec_module(m); return m

def load_episode(epdir):
    global EP
    epdir = os.path.abspath(epdir)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from timeline_lib import Timeline
    L = _load(os.path.join(epdir, 'lines.py'), 'ep_lines')
    dur = json.load(open(os.path.join(epdir, 'vo', 'durations.json')))
    tl = Timeline(dur)
    P = _load(os.path.join(epdir, 'plan.py'), 'ep_plan')
    P.plan(tl); tl.finalize()
    EP = types.SimpleNamespace(DIR=epdir, LINES=L.LINES, SUB=getattr(L, 'SUB', {}), TL=tl, NUM=P.NUM, TITLE=P.TITLE, NEXT=P.NEXT,
                               FRISE=getattr(P, 'FRISE', None))
    S = _load(os.path.join(epdir, 'shots.py'), 'ep_shots', {'TL': tl})
    EP.SHOT_FN = {'TITLE': shot_TITLE, 'ENDCARD': shot_ENDCARD}
    EP.SHOT_FN.update(S.SHOT_FN)
    EP.SUBS = build_subs()
    return EP

if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import core as C   # une seule instance du module, partagée avec shots.py
    C.load_episode(sys.argv[2])
    if sys.argv[1] == 'seg':
        sys.exit(C.render_range(int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]))
