"""Épisode 18 — Genèse 22.1-19 : plans dessinés (P01..P15). « Dieu pourvoira ».
Dieu jamais représenté (lumière dorée). Retenue : ni couteau dessiné, ni l'enfant sur l'autel. Aucun texte dans les dessins, aucun zoom."""
from scenes import *
from characters import draw_isaac, draw_frere, draw_ane, draw_belier, draw_mouton

def mont(ctx, t, cx=720, peak=470, base=1080, w=620, dusk=0.0, night=0.0, glow_a=0.0, path=True):
    """La montagne de Morija, avec un sentier qui monte."""
    if glow_a > 0:
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, cx, peak + 20, 280, '#ffe39a', 0.6 * glow_a); ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.move_to(cx - w, base); ctx.curve_to(cx - w * 0.55, base - 120, cx - w * 0.28, peak + 60, cx - 60, peak)
    ctx.curve_to(cx - 20, peak - 14, cx + 30, peak - 10, cx + 70, peak + 8)
    ctx.curve_to(cx + w * 0.34, peak + 110, cx + w * 0.6, base - 140, cx + w, base); ctx.close_path()
    ctx.set_source(lg(0, peak, 0, base, [(0, TN('#b8a08a', dusk, night), 1), (0.55, TN('#9a8a64', dusk, night), 1), (1, TN('#6f9a4e', dusk, night), 1)])); ctx.fill_preserve()
    ctx.set_source_rgba(*hx(INKB, 0.35)); ctx.set_line_width(3); ctx.stroke()
    if path:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(20); ctx.set_source_rgba(*hx(TN('#e8d0a0', dusk, night), 0.9))
        ctx.move_to(cx - w * 0.55, base); ctx.curve_to(cx - 40, base - 180, cx - 300, base - 300, cx - 90, peak + 190)
        ctx.curve_to(cx + 40, peak + 130, cx - 90, peak + 80, cx + 5, peak + 8); ctx.stroke()

def hill_bg(ctx, t, cam=0.0, dusk=0.0, night=0.0, sol=1150, **kw):
    canaan_bg(ctx, t, cam=cam, dusk=dusk, night=night, cl=0.2 if night > 0.4 else 0.6, olives=False)
    mont(ctx, t, dusk=dusk, night=night, **kw)

def porteur(ctx, x, y, s, t, facing=1, emotion='calme', look=(0.4, 0.0), pose='down', talk=0.0, walk=0.0, bois=True, ph=0.7):
    """Isaac, le bois sur le dos."""
    dy = -abs(math.sin(t * 5.5 + ph)) * 9 * walk
    if bois: fagot(ctx, x - facing * 150 * s, y + 215 * s + dy, 1.75 * s, -1.0 * facing)
    draw_isaac(ctx, x, y + dy, s, t, age='jeune', facing=facing, emotion=emotion, look=look, pose=pose, talk=talk, ph=ph)

def pere(ctx, x, y, s, t, facing=1, emotion='calme', look=(0.4, 0.0), pose='down', talk=0.0, walk=0.0, feu=False, tilt=0.0, ph=1.3):
    """Abraham, avec le feu à la main si demandé."""
    dy = -abs(math.sin(t * 5.5 + ph)) * 9 * walk
    p = (-0.16, 0.12, 0.75, 1.15) if feu else pose
    draw_abram(ctx, x, y + dy, s, t, facing=facing, emotion=emotion, look=look, pose=p, talk=talk, tilt=tilt, ph=ph)
    if feu:
        hx_, hy_ = main_pos(x, y + dy, s, t, p, facing=facing, ph=ph)
        torche(ctx, hx_, hy_ - 14 * s, 1.5 * s, t)

def appel(ctx, t, a, cx=540):
    if a <= 0: return
    gold_light(ctx, 0.7 * a, cx=cx, cy=-240, t=t)
    gold_motes(ctx, t, 0.7 * a, n=36, seed=5, region=(100, 100, 980, 900), up=False)

# P01 accroche : ils montent, la question de l'enfant
def shot_P01(ctx, t, d):
    hill_bg(ctx, t, cam=30 * ease(t / d), dusk=0.35, cx=640, peak=420)
    u = t / d
    porteur(ctx, 300 + 110 * u, 940 - 40 * u, 0.42, t, walk=1.0, emotion='calme', look=(0.6, -0.3), talk=talk_at(t, 0.2, LT('n01', 'P01') + 2.6))
    pere(ctx, 620 + 100 * u, 850 - 40 * u, 0.5, t, walk=1.0, feu=True, emotion='calme', look=(0.4, -0.2))
    ub = clamp((t - 0.5) / 0.5)
    if thought(ctx, 290, 520, 340, 230, ub, trail=(300, 860)):
        ctx.save(); thought_clip(ctx, 290, 520, 340, 230, back(ub))
        draw_mouton(ctx, 290, 540, 0.72, t, emotion='joie', walk=0.3)
        ctx.restore()
    for k in range(3):
        t0 = 1.4 + 1.6 * k
        if t > t0: burst(ctx, 430 + 160 * k, 640 - 60 * k, (t - t0) / 0.7, 60)
    ground_cover(ctx, 1225, t, 'grass', dusk=0.35)

# P02 l'épreuve : « Abraham ! » — « Me voici ! » — la parole de Dieu
def shot_P02(ctx, t, d):
    g = LT('g01', 'P02')
    night = 0.55
    camp_bg(ctx, t, cam=0, dusk=1.0, night=night, lit=0.7)
    appel(ctx, t, clamp((t - AT('n02', 'P02', 0.35)) / 0.8))
    if t > g:
        a = clamp((t - g - (LE('g01', 'P02') - g) * 0.4) / 1.2)
        mont(ctx, t, cx=900, peak=640, base=1090, w=300, night=0.5, dusk=1.0, glow_a=a, path=False)
    em = 'surprise' if AT('n02', 'P02', 0.35) < t < g else ('triste' if t > g + (LE('g01', 'P02') - g) * 0.25 else 'calme')
    look = (0.3, -0.6) if t < g + 3 else (0.6, -0.1)
    draw_abram(ctx, 420, 820, 0.56, t, facing=1, emotion=em, look=look, pose='open' if AT('n02', 'P02', 0.78) < t < g + 1.0 else 'down',
               talk=talk_at(t, AT('n02', 'P02', 0.82), LE('n02', 'P02')), tilt=0.06 * clamp((t - g - 4) / 1.0), ph=1.3)
    for k in range(3):
        t0 = g + 1.2 + 2.2 * k
        if t > t0: burst(ctx, 700 + 90 * k, 480 - 60 * (k % 2), (t - t0) / 0.8, 60)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=night)

# P03 quelle épreuve pour un père
def shot_P03(ctx, t, d):
    camp_bg(ctx, t, cam=60, dusk=1.0, night=0.7, lit=0.9, tents=((800, 360, 250),), tree=True)
    draw_abram(ctx, 330, 850, 0.54, t, facing=1, emotion='triste', look=(0.4, 0.4), pose='rest', tilt=0.07, ph=1.3)
    ub = clamp((t - 0.6) / 0.5)
    if thought(ctx, 700, 500, 380, 280, ub, trail=(440, 760)):
        ctx.save(); thought_clip(ctx, 700, 500, 380, 280, back(ub))
        rect(ctx, 490, 340, 420, 320, lg(0, 340, 0, 660, [(0, '#bfe3f7', 1), (1, '#fdf0c8', 1)]))
        draw_isaac(ctx, 700, 470, 0.34, t, age='jeune', facing=1, emotion='joie', pose='joy' if (t % 2.4) < 1.2 else 'open', ph=0.7)
        ctx.restore()
    campfire(ctx, 560, 1110, 0.7, t)
    gold_motes(ctx, t, 0.35, n=16, seed=31)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.7)

# P04 de bon matin : l'âne, les serviteurs, Isaac, le bois
def shot_P04(ctx, t, d):
    fr = lambda f: AT('n04', 'P04', f)
    dawn = ease(clamp(t / 2.5))
    camp_bg(ctx, t, cam=0, dusk=1.0 - 0.75 * dawn, night=0.4 * (1 - dawn), tents=((940, 260, 180),), tree=False, sun_hi=False)
    sun(ctx, 160, 700 - 330 * dawn, 66, t)
    for k, (x, kk, tk) in enumerate(((140, 1, 0.34), (930, 3, 0.42))):
        u = ease(clamp((t - fr(tk) + 0.2) / 0.7))
        if u > 0: draw_frere(ctx, kk, lerp(-160 if k == 0 else 1240, x, u), 890, 0.38, t, facing=1 if k == 0 else -1, emotion='calme', ph=k)
    if t > fr(0.18):
        u = ease(clamp((t - fr(0.18)) / 0.7))
        draw_ane(ctx, lerp(-260, 390, u), 1130, 0.85, t, facing=1, walk=1.0 if u < 1 else 0.0, sac=t > fr(0.14))
    ui = ease(clamp((t - fr(0.5)) / 0.8))
    if ui > 0: draw_isaac(ctx, lerp(1240, 650, ui), 920, 0.4, t, facing=-1, emotion='joie', pose='wave' if ui >= 1 else 'down', ph=0.7)
    pere(ctx, 800, 870, 0.46, t, facing=-1, emotion='calme', look=(0.4, 0.2), pose='reach' if fr(0.68) < t < fr(0.9) else 'down')
    for k in range(3):
        u = back(clamp((t - fr(0.68) - 0.3 * k) / 0.4))
        if u > 0: fagot(ctx, 600 + 90 * k, 1140 - 30 * (k % 2), 0.55 * u, 0.15 * (k - 1)); burst(ctx, 600 + 90 * k, 1130, (t - fr(0.68) - 0.3 * k) / 0.5, 50)
    ground_cover(ctx, 1235, t, 'grass', dusk=1.0 - 0.75 * dawn)

# P05 le troisième jour : il voit le lieu de loin
def shot_P05(ctx, t, d):
    fr = lambda f: AT('n05', 'P05', f)
    canaan_bg(ctx, t, cam=220 * ease(t / d), olives=True)
    a = clamp((t - fr(0.62)) / 0.8)
    mont(ctx, t, cx=800, peak=640, base=1080, w=330, glow_a=a, path=False)
    for k in range(3):
        t0 = fr(0.05) + 0.42 * k
        u = back(clamp((t - t0) / 0.4))
        if u > 0: sun(ctx, 250 + 230 * k, 420 - 50 * (k == 1), 52 * u, t); burst(ctx, 250 + 230 * k, 420 - 50 * (k == 1), (t - t0) / 0.6, 110)
    draw_ane(ctx, 130, 1130, 0.62, t, facing=1, walk=0.6 if t < fr(0.45) else 0.0)
    x = 260 + 120 * ease(clamp(t / fr(0.45)))
    porteur(ctx, x, 960, 0.34, t, walk=1.0 if t < fr(0.45) else 0.0, bois=False)
    pere(ctx, x + 180, 900, 0.42, t, walk=1.0 if t < fr(0.45) else 0.0, look=(0.7, -0.5) if t > fr(0.45) else (0.4, 0.0),
         pose='hand' if t > fr(0.5) else 'down', emotion='surprise' if fr(0.6) < t < fr(0.9) else 'calme')
    if a > 0: burst(ctx, 800, 660, (t - fr(0.62)) / 0.8, 120)
    ground_cover(ctx, 1235, t, 'grass')

# P06 « nous reviendrons auprès de vous »
def shot_P06(ctx, t, d):
    fr = lambda f: AT('n06', 'P06', f)
    hill_bg(ctx, t, cx=830, peak=520, glow_a=0.4)
    draw_ane(ctx, 180, 1130, 0.72, t, facing=1, graze=ease(clamp((t - 0.5) / 1.0)))
    draw_frere(ctx, 1, 90, 880, 0.34, t, facing=1, emotion='calme', ph=0.2)
    draw_frere(ctx, 3, 330, 900, 0.34, t, facing=1, emotion='calme', ph=2.2, pose='wave' if t > fr(0.55) else 'down')
    go = ease(clamp((t - fr(0.6)) / (d - fr(0.6))))
    porteur(ctx, 560 + 130 * go, 930 - 40 * go, 0.36, t, walk=1.0 if go > 0 else 0.0, facing=1)
    pere(ctx, 740 + 130 * go, 860 - 50 * go, 0.44, t, facing=-1 if t < fr(0.6) else 1, walk=1.0 if go > 0 else 0.0,
         look=(0.5, 0.2), talk=talk_at(t, fr(0.2), LE('n06', 'P06')), pose='open' if fr(0.6) > t > fr(0.25) else 'down')
    ground_cover(ctx, 1235, t, 'grass')

# P07 ils montent ensemble
def shot_P07(ctx, t, d):
    cam = 200 * t / d
    canaan_bg(ctx, t, cam=cam, olives=True, gy=1000)
    ctx.move_to(-20, 1160); ctx.curve_to(300, 1100, 640, 940, W + 20, 760); ctx.line_to(W + 20, 1300); ctx.line_to(-20, 1300); ctx.close_path()
    ctx.set_source(lg(0, 760, 0, 1250, [(0, '#b8a878', 1), (1, '#6f9a4e', 1)])); ctx.fill()
    ctx.set_line_width(26); ctx.set_source_rgba(*hx('#e8d0a0', 0.9)); ctx.move_to(-20, 1190); ctx.curve_to(300, 1130, 640, 970, W + 20, 790); ctx.stroke()
    for k in range(9):
        px = (k * 190 - cam * 2.4) % 1500 - 150
        py = 1150 - 0.34 * px
        rock(ctx, px, py + 60 + 20 * (k % 2), 34 + 12 * (k % 3), 22 + 6 * (k % 3))
    u = ease(clamp(t / d))
    porteur(ctx, 290 + 150 * u, 900 - 60 * u, 0.44, t, walk=1.0, look=(0.6, -0.2))
    pere(ctx, 610 + 150 * u, 750 - 60 * u, 0.5, t, walk=1.0, feu=True, look=(0.4, -0.1))
    butterfly(ctx, 200 + 400 * u, 560 + 40 * math.sin(t * 3), t, s=1.0)
    for k in range(2):
        t0 = 1.0 + 2.4 * k
        if t > t0: burst(ctx, 820 - 400 * k, 420 + 80 * k, (t - t0) / 0.7, 60)

# P08 « Mon père ! » « Voici le feu et le bois, mais où est l'agneau ? »
def shot_P08(ctx, t, d):
    fr = lambda f: AT('n08', 'P08', f)
    hill_bg(ctx, t, cx=760, peak=430, dusk=0.2)
    porteur(ctx, 320, 900, 0.5, t, facing=1, look=(0.7, -0.5), emotion='calme' if t < fr(0.6) else 'surprise',
            talk=max(talk_at(t, fr(0.08), fr(0.22)), talk_at(t, fr(0.45), LE('n08', 'P08'))), pose='reach' if fr(0.47) < t < fr(0.68) else 'down')
    pere(ctx, 720, 820, 0.54, t, facing=-1, look=(0.5, 0.4), feu=True, emotion='calme' if t < fr(0.65) else 'triste',
         talk=talk_at(t, fr(0.24), fr(0.42)))
    ub = clamp((t - fr(0.72)) / 0.5)
    if thought(ctx, 300, 500, 340, 230, ub, trail=(330, 800)):
        ctx.save(); thought_clip(ctx, 300, 500, 340, 230, back(ub))
        draw_mouton(ctx, 300, 520, 0.72, t)
        ctx.restore()
    ground_cover(ctx, 1225, t, 'grass', dusk=0.2)

# P09 « Dieu se pourvoira lui-même »
def shot_P09(ctx, t, d):
    fr = lambda f: AT('n09', 'P09', f)
    a = clamp((t - fr(0.3)) / 1.0)
    hill_bg(ctx, t, cx=600, peak=470, dusk=0.55, glow_a=a)
    appel(ctx, t, 0.6 * a)
    ub = clamp((t - fr(0.55)) / 1.0)
    if ub > 0:
        ctx.push_group(); draw_mouton(ctx, 540, 400 + 8 * math.sin(t * 2), 0.8, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.55 * ub)
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 540, 390, 190, '#ffe39a', 0.45 * ub); ctx.set_operator(cairo.OPERATOR_OVER)
    u = ease(clamp(t / d))
    porteur(ctx, 300 + 60 * u, 920 - 20 * u, 0.46, t, walk=1.0, look=(0.5, -0.4), emotion='calme')
    pere(ctx, 660 + 60 * u, 840 - 20 * u, 0.52, t, walk=1.0, facing=1 if t > fr(1.0) else -1, look=(0.5, 0.3), emotion='calme',
         talk=talk_at(t, fr(0.22), LE('n09', 'P09')))
    ground_cover(ctx, 1225, t, 'grass', dusk=0.55)

# P10 l'autel : pierres, bois ; Abraham seul devant, sous un ciel qui s'assombrit
def shot_P10(ctx, t, d):
    fr = lambda f: AT('n10', 'P10', f)
    dark = ease(clamp((t - fr(0.45)) / (d - fr(0.45) + 0.01)))
    canaan_bg(ctx, t, dusk=0.4 + 0.6 * dark, night=0.35 * dark, olives=False, gy=1000)
    for k, (cx_, cy_, sc) in enumerate(((160, 340, 1.0), (560, 260, 1.3), (930, 380, 0.9))):
        x = cx_ + 60 * ease(clamp(t / d)) * (1 if k % 2 else -1)
        ctx.push_group()
        for ox, oy, r in ((-110, 14, 52), (-48, -18, 72), (38, -28, 82), (108, 6, 60), (0, 22, 70)):
            ctx.arc(x + ox * sc, cy_ + oy * sc, r * sc, 0, 2 * PI); ctx.set_source_rgb(0.42, 0.37, 0.50); ctx.fill()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(0.75 * dark)
    ctx.move_to(-20, 1120); ctx.curve_to(260, 1060, 800, 1060, W + 20, 1130); ctx.line_to(W + 20, 1300); ctx.line_to(-20, 1300); ctx.close_path()
    ctx.set_source(lg(0, 1050, 0, 1260, [(0, TN('#b8a878', 0.5, 0.3 * dark), 1), (1, TN('#6f9a4e', 0.5, 0.3 * dark), 1)])); ctx.fill()
    autel_pierres(ctx, 660, 1120, 1.25, t, t0=fr(0.08), bois=clamp((t - fr(0.4)) / (fr(0.62) - fr(0.4))))
    pere(ctx, 270, 860, 0.5, t, facing=1, look=(0.6, 0.3), emotion='triste', tilt=0.1 * clamp((t - fr(0.65)) / 1.0),
         pose='reach' if t < fr(0.45) else 'rest')
    gold_motes(ctx, t, 0.3 * dark, n=14, seed=101)

# P11 « Abraham ! Abraham ! » — « N'avance pas ta main sur l'enfant »
def shot_P11(ctx, t, d):
    g = LT('g02', 'P11')
    call = AT('n11', 'P11', 0.45)
    light = ease(clamp((t - 0.2) / 0.9))
    canaan_bg(ctx, t, dusk=1.0 - 0.75 * light, night=0.35 * (1 - light), olives=False, gy=1000)
    appel(ctx, t, light)
    for tk in (call, call + 0.9):
        if t > tk: burst(ctx, 540, 300, (t - tk) / 0.8, 260)
    ctx.move_to(-20, 1120); ctx.curve_to(260, 1060, 800, 1060, W + 20, 1130); ctx.line_to(W + 20, 1300); ctx.line_to(-20, 1300); ctx.close_path()
    ctx.set_source(lg(0, 1050, 0, 1260, [(0, '#c8b880', 1), (1, '#6f9a4e', 1)])); ctx.fill()
    autel_pierres(ctx, 840, 1120, 0.85, t, t0=-9, bois=1.0)
    hug = ease(clamp((t - g - (LE('g02', 'P11') - g) * 0.45) / 1.2))
    if t > g:
        ui = ease(clamp((t - g) / 1.2))
        draw_isaac(ctx, lerp(760, 540 - 0 * hug, ui) - 30 * hug, 930, 0.44, t, age='jeune', facing=-1, emotion='joie' if hug > 0.5 else 'surprise',
                   pose=blend_pose('down', 'open', hug), ph=0.7)
    pere(ctx, 330 + 40 * hug, 850, 0.52, t, facing=1, look=(0.2, -0.7) if t < g + 1.5 else (0.6, 0.3),
         emotion='surprise' if t < g + 1.5 else 'joie', pose=blend_pose('open' if t > call + 0.8 else 'down', 'reach', hug), talk=talk_at(t, AT('n11', 'P11', 0.8), LE('n11', 'P11')))
    if hug > 0:
        sparkles(ctx, t, g + (LE('g02', 'P11') - g) * 0.45, n=26, seed=111, region=(140, 400, 940, 1050), decay=0.15)

# P12 « Isaac est sauvé ! » — le bélier retenu par les cornes ; offert à la place
def shot_P12(ctx, t, d):
    ram = AT('n13', 'P12', 0.18); offer = AT('n13', 'P12', 0.62)
    canaan_bg(ctx, t, olives=False, gy=1000, dusk=0.1)
    ctx.move_to(-20, 1120); ctx.curve_to(260, 1060, 800, 1060, W + 20, 1130); ctx.line_to(W + 20, 1300); ctx.line_to(-20, 1300); ctx.close_path()
    ctx.set_source(lg(0, 1050, 0, 1260, [(0, '#c8b880', 1), (1, '#6f9a4e', 1)])); ctx.fill()
    if t < offer:
        draw_belier(ctx, 800 + 8 * math.sin(t * 9) * (1 if t > ram else 0), 1000, 1.05, t, facing=-1, emotion='surprise', walk=0.25)
        for k, (bx, by, r) in enumerate(((640, 920, 54), (600, 990, 62), (690, 1050, 58), (800, 1090, 64), (920, 1060, 60), (965, 975, 50), (700, 880, 34))):
            for j in range(4):
                ctx.arc(bx + 26 * math.cos(j * 1.7 + k), by + 22 * math.sin(j * 1.7 + k), r * 0.55, 0, 2 * PI)
                ctx.set_source_rgba(*hx(['#4f8a3a', '#5fa046', '#42782f'][(j + k) % 3], 0.92 if by > 940 else 0.8)); ctx.fill()
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(8); ctx.set_source_rgba(*hx('#5a3a20'))
        for x0, y0, x1, y1 in ((620, 1120, 650, 900), (640, 960, 700, 860), (960, 1120, 930, 930)):
            ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
        if t > ram: burst(ctx, 700, 920, (t - ram) / 0.7, 120)
    else:
        u = clamp((t - offer) / 0.8)
        altar(ctx, 800, 1110, 1.05, t, fire=u, smoke='up', accepted=u)
    joy = t < ram
    porteur(ctx, 140, 940, 0.4, t, facing=1, bois=False, emotion='joie', pose='joy' if joy else 'down', look=(0.6, 0.0))
    pere(ctx, 340, 860, 0.48, t, facing=1, emotion='joie' if joy or t > offer else 'surprise', look=(0.6, 0.1),
         pose='open' if joy else ('reach' if t < offer else 'open'))
    if joy: sparkles(ctx, t, 0.1, n=26, seed=121, region=(80, 450, 700, 1000), decay=0.3)
    butterfly(ctx, 460 + 60 * math.sin(t * 1.4), 560 + 40 * math.sin(t * 2.3), t, col='#9ad0ff', s=1.0)

# P13 Jehova Jiré : la montagne dans la lumière du matin
def shot_P13(ctx, t, d):
    a = clamp(t / 1.0)
    hill_bg(ctx, t, cx=540, peak=520, base=1100, w=640, glow_a=a, dusk=0.1)
    appel(ctx, t, 0.55 * a)
    swirl(ctx, 540, 420, t, clamp((t - 0.6) / 0.6), r=150)
    pere(ctx, 500, 535 - 8, 0.2, t, emotion='joie', look=(0.3, -0.6), pose='open')
    draw_isaac(ctx, 640, 565, 0.17, t, facing=-1, emotion='joie', pose='joy', ph=0.7)
    for k in range(7):
        flower(ctx, 120 + 140 * k, 1140 + 12 * (k % 2), 1.4, clamp((t - 0.5 - 0.3 * k) / 0.5), ['#ff8fa3', '#ffd23f', '#ffffff'][k % 3], t, ph=k)
    for k in range(3):
        t0 = 1.0 + 1.3 * k
        if t > t0: burst(ctx, 260 + 280 * k, 380 + 70 * (k % 2), (t - t0) / 0.8, 80)
    ground_cover(ctx, 1225, t, 'grass', dusk=0.1)

# P14 quiz gratuit
def shot_P14(ctx, t, d):
    quiz_shot(ctx, t, d, 'P14', 'n16', lambda c, tt: camp_bg(c, tt, dusk=0.6, sun_hi=False, lit=0.6),
              hero=lambda c, tt, pose: draw_isaac(c, 140, 900, 0.32, tt, facing=1, emotion='joie', pose=pose, look=(0.6, -0.1), ph=0.7))

# P15 le retour, le soir : abonne-toi ; et toi ?
def shot_P15(ctx, t, d):
    ans = MK('answer', 'P15')
    camp_bg(ctx, t, cam=0, dusk=1.0, night=0.65, lit=0.9)
    stars_field(ctx, t, 110, 33, (0, -100, W, 760), a=0.5 + 0.5 * clamp((t - ans) / 1.0), rmin=2, rmax=6)
    draw_ane(ctx, 170, 1130, 0.6, t, facing=1, graze=0.0)
    draw_isaac(ctx, 500, 930, 0.4, t, facing=1, emotion='joie', look=(0.5, -0.4), pose='down' if t < ans else blend_pose('down', 'open', clamp((t - ans) / 0.8)), ph=0.7)
    draw_abram(ctx, 760, 850, 0.48, t, facing=-1, emotion='joie', look=(0.5, -0.3), pose='down', ph=1.3)
    if t > ans: sparkles(ctx, t, ans, n=22, seed=9, region=(200, 300, 880, 900))
    for k in range(3):
        t0 = 0.8 + 2.0 * k
        if t > t0: burst(ctx, 200 + 340 * k, 380 + 60 * (k % 2), (t - t0) / 0.8, 60)
    ground_cover(ctx, 1235, t, 'grass', dusk=1.0, night=0.65)

SHOT_FN = {n: globals()['shot_' + n] for n in ['P%02d' % i for i in range(1, 16)]}
