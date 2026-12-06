"""Épisode 1 — Genèse 1.1-13 : plans dessinés (voir PRODUCTION.md, P01..P14)."""
from core import *

def shot_P01(ctx, t, d):
    rect(ctx, 0, 0, W, H, lg(0, 0, 0, H, [(0, '#02040c', 1), (0.42, '#060b20', 1), (1, '#0b1431', 1)]))
    for i in range(1, 30):
        f = (i / 30) ** 1.6; y = 640 + f * 1300
        ctx.set_line_width(1 + f * 3); ctx.set_source_rgba(0.4, 0.6, 0.9, 0.035 + 0.025 * f)
        x = ((i * 173 + t * (4 + 14 * f)) % 1400) - 200
        ctx.move_to(x, y); ctx.line_to(x + 80 + 200 * f, y); ctx.stroke()
    for (ti, x0, y0) in [(0.55, 540, 860), (8.0, 420, 960)]:
        if t < ti:
            k = clamp(t / ti) ** 2
            y = lerp(-60, y0, k)
            glow(ctx, x0, y, 40, '#7fd6da', 0.25 * k)
            ctx.set_source_rgba(0.75, 0.95, 1, 0.85 * k)
            ctx.move_to(x0, y - 22); ctx.curve_to(x0 + 12, y - 4, x0 + 10, y + 10, x0, y + 10)
            ctx.curve_to(x0 - 10, y + 10, x0 - 12, y - 4, x0, y - 22); ctx.fill()
        else:
            for k in range(5):
                tk = t - ti - k * 0.42
                if tk <= 0: continue
                rx = 40 + tk * 190; a = 0.6 * math.exp(-tk * 0.5)
                ctx.set_line_width(3.5); ctx.set_source_rgba(0.5, 0.85, 0.9, a)
                ellipse_path(ctx, x0, y0, rx, rx * 0.2); ctx.stroke()
            glow(ctx, x0, y0, 140, '#7fd6da', 0.22 * math.exp(-(t - ti) * 0.6))
            if t - ti < 0.45:
                for j in range(6):
                    u = (t - ti) / 0.45; ang = -PI / 2 + (j - 2.5) * 0.35
                    ctx.set_source_rgba(0.75, 0.95, 1, 0.8 * (1 - u))
                    ctx.arc(x0 + math.cos(ang) * 70 * u, y0 + math.sin(ang) * 90 * u + 120 * u * u, 4, 0, 2 * PI); ctx.fill()

def shot_P03(ctx, t, d):
    cam = lerp(440, 0, ease(t / d))
    ctx.save(); ctx.translate(0, -cam)
    hz = 1150
    rect(ctx, 0, -100, W, hz + 100, lg(0, 0, 0, hz, [(0, '#03050d', 1), (1, '#0b1331', 1)]))
    rect(ctx, 0, hz, W, 1400, lg(0, hz, 0, hz + 1300, [(0, '#0b1433', 1), (1, '#02040a', 1)]))
    for i in range(1, 30):
        f = (i / 30) ** 1.7; y = hz + f * 1250
        ctx.set_line_width(1 + 3 * f); ctx.set_source_rgba(0.4, 0.58, 0.9, 0.04 + 0.03 * f)
        x = ((i * 161 - t * (5 + 25 * f)) % 1500) - 200
        ctx.move_to(x, y); ctx.line_to(x + 70 + 220 * f, y); ctx.stroke()
    ctx.set_source(lg(0, hz - 60, 0, hz + 60, [(0, '#3a4f8f', 0), (0.5, '#3a4f8f', 0.35), (1, '#3a4f8f', 0)])); ctx.rectangle(0, hz - 60, W, 120); ctx.fill()
    v = seeded(60, 21)
    for i in range(12):
        a, b, c, e, f_ = v[i * 5:i * 5 + 5]
        x = a * W + math.sin(t * 0.25 + i) * 80
        y = 500 + b * 1200 + math.cos(t * 0.2 + i * 1.7) * 40
        r = 260 + 200 * c + 50 * math.sin(t * 0.4 + i)
        ctx.save(); ctx.translate(x, y); ctx.rotate(t * 0.05 * (1 if i % 2 else -1) + e * 3); ctx.scale(1.6, 0.6)
        ctx.set_source(rg(0, 0, 0, r, [(0, '#3a4f8f', 0.30 + 0.14 * f_), (1, '#3a4f8f', 0)])); ctx.arc(0, 0, r, 0, 2 * PI); ctx.fill()
        ctx.restore()
    ctx.restore()

def shot_P04(ctx, t, d):
    rect(ctx, 0, 0, W, H, rg(540, 1150, 0, 1500, [(0, '#000000', 1), (0.3, '#031029', 1), (0.72, '#0b2a5e', 1), (1, '#164286', 1)]))
    for k in range(4):
        ctx.set_line_width(60); ctx.set_source_rgba(0.1, 0.25, 0.5, 0.06)
        ctx.arc(540, 1150, 380 + k * 260, 0, 2 * PI); ctx.stroke()
    for i in range(6):
        x = 220 + i * 130 + math.sin(t * 0.5 + i) * 30
        ctx.set_source(lg(0, 0, 0, 900, [(0, '#9fd3ff', 0.10), (1, '#9fd3ff', 0)]))
        ctx.move_to(x - 30, 0); ctx.line_to(x + 30, 0); ctx.line_to(x + 120 + i * 10, 900); ctx.line_to(x - 60, 900); ctx.close_path(); ctx.fill()
    v = seeded(600, 31)
    for i in range(140):
        a, b, c, e = v[i * 4:i * 4 + 4]
        sp = 25 + 70 * c
        y = ((b * (H + 200)) - t * sp) % (H + 200) - 100
        x = a * W + math.sin(t * 0.7 + i) * 10
        dist = math.hypot(x - 540, y - 1150) / 1200
        al = clamp(0.15 + 0.55 * dist) * (0.4 + 0.6 * e)
        ctx.set_source_rgba(0.62, 0.83, 1.0, al); ctx.arc(x, y, 1.5 + 3 * e * dist + 1, 0, 2 * PI); ctx.fill()

def shot_P05(ctx, t, d):
    dark_ocean(ctx, t)
    xh = lerp(380, 860, t / d)
    yh = 700
    for k in range(6):
        te = t - k * 0.9
        if te < 0: continue
        ex = lerp(380, 860, max(0, (t - k * 0.9 - 0.2)) / d) - 160
        age = k * 0.9
        al = 0.35 * math.exp(-age * 0.45)
        ctx.set_line_width(3); ctx.set_source_rgba(1, 0.85, 0.55, al)
        ellipse_path(ctx, ex, 860 + age * 8, 90 + age * 60, 12 + age * 5); ctx.stroke()
    ctx.set_operator(cairo.OPERATOR_ADD)
    ctx.save(); ctx.translate(xh - 140, 900); ctx.scale(2.4, 0.35)
    ctx.set_source(rg(0, 0, 0, 160, [(0, '#ffcf70', 0.35), (1, '#ffcf70', 0)])); ctx.arc(0, 0, 160, 0, 2 * PI); ctx.fill(); ctx.restore()
    ctx.set_operator(cairo.OPERATOR_OVER)
    breath(ctx, xh, yh, t)

def shot_P06(ctx, t, d):
    ls = TL.M['light'] - TL.M['P06']
    L = ease((t - ls) / 2.3)
    dark_ocean(ctx, t)
    pre = clamp((t - (ls - 3.0)) / 3.0) * (1 - L)
    if pre > 0:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 540, 120, 160, '#ffd98a', 0.25 * pre); ctx.set_operator(cairo.OPERATOR_OVER)
    if L > 0:
        rect(ctx, 0, 0, W, 780, lg(0, 0, 0, 780, [(0, '#fff3d0', L), (0.6, '#ffd97a', L), (1, '#f6c453', L)]))
        rect(ctx, 0, 780, W, H - 780, lg(0, 780, 0, H, [(0, '#f1bb4c', L * 0.95), (1, '#8d5f22', L * 0.95)]))
        ctx.set_operator(cairo.OPERATOR_ADD)
        r1 = lerp(150, 2400, L)
        ctx.set_source(rg(540, -250, 0, r1, [(0, '#fff6d8', 0.9 * L), (0.35, '#ffd977', 0.5 * L), (1, '#f6c453', 0)])); ctx.paint()
        for i in range(16):
            ang = PI / 2 + (i - 7.5) * 0.11 + math.sin(t * 0.15 + i) * 0.02
            ctx.set_source(lg(540, -250, 540 + math.cos(ang) * 2200, -250 + math.sin(ang) * 2200, [(0, '#fff3c4', 0.16 * L), (1, '#fff3c4', 0)]))
            ctx.move_to(540, -250)
            ctx.line_to(540 + math.cos(ang - 0.025) * 2400, -250 + math.sin(ang - 0.025) * 2400)
            ctx.line_to(540 + math.cos(ang + 0.025) * 2400, -250 + math.sin(ang + 0.025) * 2400); ctx.close_path(); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_OVER)
        v = seeded(240, 41)
        for i in range(70):
            a, b, c = v[i * 3:i * 3 + 3]
            y = 790 + (b ** 1.5) * 1100; x = a * W
            tw = 0.5 + 0.5 * math.sin(t * 3 + i * 1.3)
            ctx.set_line_width(2 + 4 * b); ctx.set_source_rgba(1, 0.96, 0.8, 0.75 * L * tw)
            ctx.move_to(x, y); ctx.line_to(x + 20 + 60 * b, y); ctx.stroke()
        ctx.set_source(rg(540, 800, lerp(100, 1500, L), lerp(500, 2200, L), [(0, '#000000', 0), (1, '#000000', 0.85 * (1 - L))])); ctx.paint()

def shot_P07(ctx, t, d):
    cam = lerp(0, 520, ease(t / d)); hz = 860
    ctx.save(); ctx.translate(-cam, 0)
    def day():
        rect(ctx, -100, 0, 1800, hz, lg(0, 0, 0, hz, [(0, '#ffe3a0', 1), (1, '#fff4d6', 1)]))
        rect(ctx, -100, hz, 1800, H - hz, lg(0, hz, 0, H, [(0, '#f2bf55', 1), (1, '#a8732a', 1)]))
    def night():
        rect(ctx, -100, 0, 1800, hz, lg(0, 0, 0, hz, [(0, '#080d24', 1), (1, '#1c2858', 1)]))
        rect(ctx, -100, hz, 1800, H - hz, lg(0, hz, 0, H, [(0, '#16245a', 1), (1, '#050a1c', 1)]))
    day()
    ctx.push_group(); night(); ctx.pop_group_to_source()
    m = cairo.LinearGradient(640, 0, 980, 0); m.add_color_stop_rgba(0, 0, 0, 0, 0); m.add_color_stop_rgba(1, 0, 0, 0, 1)
    ctx.mask(m)
    ctx.set_operator(cairo.OPERATOR_ADD)
    ctx.set_source(lg(650, 0, 970, 0, [(0, '#fff3c4', 0), (0.5, '#fff3c4', 0.28), (1, '#fff3c4', 0)])); ctx.rectangle(650, 0, 320, H); ctx.fill()
    for k in range(5):
        x = 700 + k * 55 + math.sin(t * 0.6 + k) * 10
        ctx.set_source(lg(0, 0, 0, H, [(0, '#ffffff', 0.10), (1, '#ffffff', 0.0)])); ctx.rectangle(x, 0, 6, H); ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER)
    v = seeded(300, 51)
    for i in range(90):
        a, b, c = v[i * 3:i * 3 + 3]
        x = a * 1700 - 100; y = hz + 12 + (b ** 1.5) * 1000
        tw = 0.5 + 0.5 * math.sin(t * 2.6 + i)
        day_side = clamp((900 - x) / 250)
        ctx.set_line_width(2 + 4 * b); ctx.set_source_rgba(1, 0.96, 0.8, (0.7 * day_side + 0.12 * (1 - day_side)) * tw)
        ctx.move_to(x, y); ctx.line_to(x + 20 + 50 * b, y); ctx.stroke()
    ctx.restore()

def upper_waters(ctx, ye, t, a=1.0):
    ctx.set_source(lg(0, ye - 1100, 0, ye, [(0, '#167f8a', a), (1, '#47bcc1', a)]))
    ctx.move_to(-50, -50); ctx.line_to(W + 50, -50)
    x = W + 50
    while x >= -60:
        ctx.line_to(x, ye + 14 * math.sin(x / 140 + t * 1.2) + 8 * math.sin(x / 61 - t)); x -= 12
    ctx.close_path(); ctx.fill()
    ctx.set_line_width(5); ctx.set_source_rgba(*hx('#b8f0f2', 0.8 * a))
    x = -60; ctx.move_to(x, ye + 14 * math.sin(x / 140 + t * 1.2) + 8 * math.sin(x / 61 - t))
    while x <= W + 50:
        x += 12; ctx.line_to(x, ye + 14 * math.sin(x / 140 + t * 1.2) + 8 * math.sin(x / 61 - t))
    ctx.stroke()
    for i in range(1, 12):
        yy = ye - i * i * 10 - 20
        if yy < -20: break
        ctx.set_line_width(3); ctx.set_source_rgba(*hx('#b8f0f2', 0.2 * a))
        for k in range(4):
            xs = (k * 330 + i * 117 - t * (12 + i)) % 1500 - 200
            ctx.move_to(xs, yy); ctx.line_to(xs + 80, yy); ctx.stroke()

def shot_P08(ctx, t, d):
    rect(ctx, 0, 0, W, H, lg(0, 0, 0, H, [(0, '#d9efe9', 1), (1, '#a6dcd6', 1)]))
    heave = math.sin(t * 0.8) * 14
    glow(ctx, 540, 1180, 700, '#fff2c4', 0.55)
    upper_waters(ctx, 1110 + heave, t)
    sea(ctx, 1250 - heave * 0.5, -50, W + 50, t)
    v = seeded(60, 61)
    for i in range(14):
        a, b, c = v[i * 3:i * 3 + 3]
        x = (a * W + t * 15 * (0.5 + c)) % (W + 400) - 200
        ctx.save(); ctx.translate(x, 1180 + (b - 0.5) * 40); ctx.scale(3, 0.5)
        ctx.set_source(rg(0, 0, 0, 90, [(0, '#ffffff', 0.35), (1, '#ffffff', 0)])); ctx.arc(0, 0, 90, 0, 2 * PI); ctx.fill(); ctx.restore()

def shot_P09(ctx, t, d):
    r = ease((t - 0.4) / 6.0)
    ye = lerp(1110, 240, r); ys = lerp(1250, 1330, r)
    rect(ctx, 0, 0, W, H, lg(0, 0, 0, H, [(0, '#d9efe9', 1), (1, '#a6dcd6', 1)]))
    rect(ctx, 0, ye - 40, W, ys - ye + 80, lg(0, ye, 0, ys, [(0, '#4fa6df', 1), (0.65, '#9bd3f0', 1), (1, '#e3f5fb', 1)]))
    clouds(ctx, CLOUDS, t, a=ease((t - 2.0) / 3.0) * clamp((ys - 60 - 400) / 800 + 0.5))
    upper_waters(ctx, ye, t)
    for i in range(10):
        x = (i * 113 + t * 30) % W; y = ye + 4 + math.sin(t * 2 + i) * 4
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, y, 22, '#ffffff', 0.25); ctx.set_operator(cairo.OPERATOR_OVER)
    sea(ctx, ys, -50, W + 50, t)

def shot_P10(ctx, t, d):
    r = ease((t - 0.2) / 6.0)
    day_sky(ctx, 0, 900)
    clouds(ctx, CLOUDS[:4], t, a=0.9)
    rect(ctx, 0, 880, W, H, lg(0, 880, 0, H, [(0, '#2bb3b8', 1), (1, '#0f6f7a', 1)]))
    far_hills(ctx, dy=lerp(160, 0, r))
    draw_land(ctx, dy=lerp(700, 0, r))
    # wet shine on freshly risen land
    if r < 1:
        ctx.set_line_width(6); ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - ease((t - 4) / 3)))
        for li, (_, _, _, pts) in enumerate(land_layers()):
            for (x, y) in pts[1:-1]:
                ctx.move_to(x - 60, y + lerp(700, 0, r) + 30); ctx.curve_to(x - 20, y + lerp(700, 0, r) + 10, x + 20, y + lerp(700, 0, r) + 10, x + 60, y + lerp(700, 0, r) + 30)
                ctx.stroke()
    sx = lerp(-1500, 0, ease((t - 0.8) / 5.5))
    ctx.save(); shore_path(ctx, sx, t)
    ctx.set_source(lg(0, 900, 0, H, [(0, '#2bb3b8', 1), (1, '#0f6f7a', 1)])); ctx.fill(); ctx.restore()
    ctx.set_line_width(10); ctx.set_source_rgba(1, 1, 1, 0.75); shore_line(ctx, sx); ctx.stroke()
    if t > 0.8:
        for k in range(10):
            yy = 1050 + k * 80
            ctx.set_line_width(4); ctx.set_source_rgba(1, 1, 1, 0.25)
            xx = 700 + sx * 0.8 + k * 40 + (t * 120) % 200
            ctx.move_to(xx, yy); ctx.line_to(xx + 120, yy + 4); ctx.stroke()

def shot_P11(ctx, t, d):
    landscape(ctx, t, lerp(0, 300, ease(t / d)))

def shot_P12(ctx, t, d):
    g = lerp(-250, 1900, ease((t - 0.6) / 9.0))
    v = seeded(200, 71)
    SP = [(160 + i * 95, 1050 + 26 * math.sin(i * 1.7), 1.0 + 0.3 * v[i]) for i in range(9)]
    def spr(ctx, t):
        xs = [x for (x, y, s) in SP]; ys = [y + 30 for (x, y, s) in SP]
        grass_tufts(ctx, [x + 300 + 40 for x in xs], [y + 120 for y in ys], t, a=clamp((g - 600) / 400))
        for i, (x, y, s) in enumerate(SP):
            ts = 1.2 + i * 0.85
            sprout(ctx, x + 300, y, clamp((t - ts) / 1.1), s)
    landscape(ctx, t, 300, green=g, sprouts=spr)

def shot_P13(ctx, t, d):
    cam = lerp(0, 320, ease(t / d))
    ctx.save(); ctx.translate(-cam, 0)
    day_sky(ctx, 0, 1150)
    clouds(ctx, [(300, 360, 0.9, 4), (1100, 520, 0.8, 3)], t)
    ctx.set_source(lg(0, 1000, 0, 1250, [(0, '#8fcf7e', 1), (1, '#6cc66a', 1)]))
    hill_path(ctx, [(-200, 1150), (300, 1080), (800, 1140), (1300, 1070), (1800, 1130)], 0, 2000); ctx.fill()
    for i, x in enumerate([160, 640, 1240, 1500]):
        fruit_tree(ctx, x, 1150, 0.7, t, kind='round' if i % 2 == 0 else 'olive', ph=i)
    ctx.set_source(lg(0, 1200, 0, H, [(0, '#5dbb63', 1), (1, '#3f8f45', 1)]))
    hill_path(ctx, [(-200, 1290), (400, 1250), (900, 1300), (1500, 1240), (1800, 1280)], 0, 2100); ctx.fill()
    # fig tree
    sw = math.sin(t * 1.1) * 0.025
    ctx.set_source(lg(300, 0, 420, 0, [(0, '#6b4528', 1), (1, '#8a5a34', 1)]))
    ctx.move_to(330, 1290); ctx.curve_to(340, 1100, 300, 950, 360, 760); ctx.line_to(400, 770)
    ctx.curve_to(360, 960, 410, 1110, 420, 1290); ctx.close_path(); ctx.fill()
    ctx.set_line_width(22); ctx.set_source_rgba(*hx('#7a5032'))
    ctx.move_to(370, 900); ctx.curve_to(300, 830, 230, 800, 180, 760); ctx.stroke()
    ctx.move_to(385, 860); ctx.curve_to(450, 800, 520, 770, 590, 730); ctx.stroke()
    ctx.save(); ctx.translate(380, 760); ctx.rotate(sw); ctx.translate(-380, -760)
    v = seeded(400, 81)
    for i in range(48):
        a, b, c, e = v[i * 4:i * 4 + 4]
        ang = a * 2 * PI; rad = 70 + 230 * math.sqrt(b)
        x = 380 + math.cos(ang) * rad * 1.25; y = 640 + math.sin(ang) * rad * 0.8
        fig_leaf(ctx, x, y, 1.1 + 0.6 * c, e * 6.28, '#3e9a4e' if i % 3 else '#4fae5a')
    for i in range(16):
        a, b, c, e = v[200 + i * 4:204 + i * 4]
        ang = a * 2 * PI; rad = 60 + 200 * math.sqrt(b)
        x = 380 + math.cos(ang) * rad * 1.2; y = 670 + math.sin(ang) * rad * 0.7
        ctx.set_source(rg(x - 6, y - 4, 2, 26, [(0, '#a7609f', 1), (1, '#5a2d5a', 1)]))
        ctx.move_to(x, y - 30); ctx.curve_to(x + 26, y - 10, x + 22, y + 22, x, y + 24); ctx.curve_to(x - 22, y + 22, x - 26, y - 10, x, y - 30); ctx.fill()
    ctx.restore()
    # olive tree
    ctx.set_source_rgba(*hx('#7d6a55'))
    ctx.move_to(990, 1300); ctx.curve_to(1020, 1150, 960, 1050, 1010, 900); ctx.line_to(1050, 905); ctx.curve_to(1020, 1060, 1080, 1160, 1050, 1300); ctx.close_path(); ctx.fill()
    ctx.save(); ctx.translate(1030, 820); ctx.rotate(-sw); ctx.translate(-1030, -820)
    for i in range(90):
        a, b, c, e = v[i * 4 % 380:(i * 4 % 380) + 4]
        ang = a * 2 * PI; rad = 40 + 200 * math.sqrt(b)
        x = 1030 + math.cos(ang) * rad * 1.3; y = 780 + math.sin(ang) * rad * 0.62
        ctx.set_source_rgba(*hx('#8aa27a' if i % 2 else '#a9bc96'))
        ellipse_path(ctx, x, y, 26, 9, e * 3); ctx.fill()
    for i in range(12):
        a, b = v[300 + i * 2:302 + i * 2]
        ang = a * 2 * PI; rad = 30 + 120 * math.sqrt(b)
        ctx.set_source_rgba(*hx('#3b4426')); ellipse_path(ctx, 1030 + math.cos(ang) * rad * 1.2, 790 + math.sin(ang) * rad * 0.55, 7, 10); ctx.fill()
    ctx.restore()
    # open fig in the foreground
    fx, fy, R = 1110, 1165, 130
    ctx.set_source_rgba(0, 0, 0, 0.18); ellipse_path(ctx, fx + 10, fy + R * 0.95, R * 1.05, 26); ctx.fill()
    ctx.set_source(rg(fx - 40, fy - 40, 10, R * 1.1, [(0, '#9a5592', 1), (1, '#4e244e', 1)])); ctx.arc(fx, fy, R, 0, 2 * PI); ctx.fill()
    ctx.set_source_rgba(*hx('#f4ead2')); ctx.arc(fx, fy, R * 0.86, 0, 2 * PI); ctx.fill()
    ctx.set_source(rg(fx, fy, 5, R * 0.8, [(0, '#f7b7a8', 1), (0.55, '#e0596b', 1), (1, '#b8324c', 1)])); ctx.arc(fx, fy, R * 0.76, 0, 2 * PI); ctx.fill()
    vv = seeded(300, 91)
    for i in range(70):
        a, b = vv[i * 2:i * 2 + 2]
        ang = a * 2 * PI; rr_ = R * 0.12 + R * 0.6 * math.sqrt(b)
        x = fx + math.cos(ang) * rr_; y = fy + math.sin(ang) * rr_
        ctx.set_source_rgba(*hx('#fff1c9')); ellipse_path(ctx, x, y, 5, 3, ang); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.25); ellipse_path(ctx, fx - 50, fy - 60, 40, 18, -0.6); ctx.fill()
    ctx.restore()

def shot_P14(ctx, t, d):
    cam = lerp(0, 260, ease(t / d))
    def trees(ctx, t):
        for i, (x, y, s) in enumerate([(130, 960, 0.8), (420, 900, 0.75), (720, 940, 0.85), (1000, 930, 0.7), (1260, 960, 0.8), (300, 1100, 1.0), (880, 1090, 0.95), (1480, 1100, 0.9)]):
            fruit_tree(ctx, x, y, s, t, kind='round' if i % 2 == 0 else 'olive', ph=i)
        grass_tufts(ctx, [60 + i * 120 for i in range(14)], [1170 + 20 * math.sin(i) for i in range(14)], t)
    landscape(ctx, t, cam, green=2200, trees=trees)
    v = seeded(120, 101)
    ctx.set_operator(cairo.OPERATOR_ADD)
    for i in range(18):
        a, b, c = v[i * 3:i * 3 + 3]
        al = 0.5 + 0.5 * math.sin(t * 2 + i * 2)
        glow(ctx, a * W, 1180 + b * 300, 14, '#ffffff', 0.35 * al)
    ctx.set_operator(cairo.OPERATOR_OVER)
SHOT_FN = {n: globals()['shot_' + n] for n in ['P01','P03','P04','P05','P06','P07','P08','P09','P10','P11','P12','P13','P14']}
