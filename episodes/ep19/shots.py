"""Épisode 19 — Genèse 24.1-27 : plans dessinés (P01..P16). Rebecca au puits.
Dieu jamais représenté (lumière dorée). Aucun texte dans les dessins, aucun zoom, personnages toujours habillés."""
from scenes import *
from characters import draw_isaac, draw_rebecca, draw_serviteur, draw_chameau, draw_cruche, draw_frere

def aram_bg(ctx, t, dusk=0.4, night=0.0, cam=0.0, town=True):
    """La Mésopotamie, près de la ville de Nachor : sable doré, palmiers, maisons de briques."""
    sky_s(ctx, dusk, night)
    if night > 0.3: stars_field(ctx, t, 90, 23, (0, -200, W, 700), a=night, rmin=2, rmax=5)
    dune(ctx, 880, (TN('#e6c590', dusk, night), TN('#c9a066', dusk, night)), t, amp=26, wl=640, ph=1.0, cam=cam * 0.15)
    if town:
        for k, (x, wd, hg) in enumerate(((90, 150, 150), (230, 120, 200), (370, 170, 130), (900, 160, 180), (1040, 130, 140))):
            house(ctx, x - cam * 0.25, 930, wd, hg, t, dusk=dusk, night=night, lit=0.5 * dusk, ph=k)
    palm(ctx, 480 - cam * 0.3, 950, 0.55, t, 0.3, 0.1, dusk, night); palm(ctx, 1010 - cam * 0.35, 975, 0.7, t, 2.0, -0.12, dusk, night)
    dune(ctx, 1000, (TN('#ecca8e', dusk, night), TN('#d0a668', dusk, night)), t, amp=10, wl=520, ph=2.6, cam=cam * 0.6)

def sable(ctx, t, y=1225, dusk=0.4, night=0.0, cam=0.0):
    dune(ctx, y, (TN('#d6ad70', dusk, night), TN('#a98048', dusk, night)), t, amp=12, wl=430, ph=0.4, cam=cam)

def puits(ctx, x, y, s, t, dusk=0.0, night=0.0, ripple=0.0):
    """Puits de pierres. (x, y) = le sol."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse_path(ctx, 0, -150, 150, 34); ctx.set_source_rgba(*hx('#23384a')); ctx.fill()
    ctx.move_to(-150, -150); ctx.line_to(-150, -16); ctx.curve_to(-80, 20, 80, 20, 150, -16); ctx.line_to(150, -150)
    ctx.curve_to(80, -104, -80, -104, -150, -150); ctx.close_path()
    ctx.set_source(lg(-150, 0, 150, 0, [(0, TN('#c2b29e', dusk, night), 1), (1, TN('#8a7a68', dusk, night), 1)])); ctx.fill_preserve()
    ctx.set_source_rgba(*hx(INKB, 0.6)); ctx.set_line_width(3.5); ctx.stroke()
    ctx.set_line_width(3); ctx.set_source_rgba(*hx(INKB, 0.3))
    for row, yy in enumerate((-86, -40)):
        ctx.move_to(-150, yy - 22); ctx.curve_to(-70, yy + 14, 70, yy + 14, 150, yy - 22); ctx.stroke()
        for k in range(4):
            xx = -110 + 74 * k + 34 * row
            ctx.move_to(xx, yy - 8); ctx.line_to(xx, yy + 34); ctx.stroke()
    ellipse_path(ctx, 0, -150, 150, 34); ctx.set_line_width(20); ctx.set_source_rgba(*hx(TN('#d8cab6', dusk, night))); ctx.stroke()
    if ripple > 0:
        ctx.set_line_width(4); ctx.set_source_rgba(0.75, 0.9, 1.0, 0.7)
        u = (t * 0.9) % 1.0
        ellipse_path(ctx, 0, -148, 30 + 90 * u, 6 + 20 * u); ctx.stroke()
    ctx.restore()

def auge(ctx, x, y, w, level, t, dusk=0.0, night=0.0):
    """Abreuvoir de pierre ; level (0..1) : eau."""
    rr(ctx, x - w / 2, y - 70, w, 70, 18); ctx.set_source(lg(0, y - 70, 0, y, [(0, TN('#bfae98', dusk, night), 1), (1, TN('#86745f', dusk, night), 1)])); ctx.fill_preserve()
    ctx.set_source_rgba(*hx(INKB, 0.6)); ctx.set_line_width(3.5); ctx.stroke()
    ellipse_path(ctx, x, y - 66, w / 2 - 16, 17); ctx.set_source_rgba(*hx('#4a3a2c')); ctx.fill()
    if level > 0:
        ellipse_path(ctx, x, y - 66 + 9 * (1 - level), (w / 2 - 20) * (0.75 + 0.25 * level), 13 * level + 2); ctx.set_source_rgba(*hx('#69c3da', 0.95)); ctx.fill()
        ctx.set_line_width(3); ctx.set_source_rgba(1, 1, 1, 0.65)
        for k in range(4):
            px = x - w * 0.34 + w * 0.22 * k + 10 * math.sin(t * 3 + k)
            ctx.move_to(px, y - 66); ctx.line_to(px + 26, y - 66); ctx.stroke()

def rebecca_cruche(ctx, x, y, s, t, facing=1, emotion='joie', look=(0.4, 0.0), talk=0.0, walk=0.0, ph=2.1):
    """Rebecca, la cruche sur l'épaule."""
    dy = -abs(math.sin(t * 5.5 + ph)) * 9 * walk
    p = (-0.16, 0.12, 2.1, 0.9)
    draw_rebecca(ctx, x, y + dy, s, t, facing=facing, emotion=emotion, look=look, pose=p, talk=talk, ph=ph)
    draw_cruche(ctx, x + facing * 225 * s, y + dy + 70 * s, 1.2 * s, 0.08 * facing, 0.0, t)
    hx_, hy_ = main_pos(x, y + dy, s, t, p, facing=facing, ph=ph)
    ctx.arc(hx_, hy_ + 16 * s, 24 * s, 0, 2 * PI); ctx.set_source_rgba(*hx('#a86b45')); ctx.fill()

def serviteur(ctx, x, y, s, t, facing=-1, emotion='calme', look=(0.4, 0.0), pose='down', talk=0.0, walk=0.0, ph=0.9, tilt=0.0):
    dy = -abs(math.sin(t * 6 + ph)) * 10 * walk
    draw_serviteur(ctx, x, y + dy, s, t, facing=facing, emotion=emotion, look=look, pose=pose, talk=talk, ph=ph, tilt=tilt)

def chameaux(ctx, t, items, walk=0.0, kneel=0.0, drink=0.0):
    for k, (x, y, s, f) in enumerate(items):
        draw_chameau(ctx, x, y, s, t, facing=f, ph=k * 1.7, walk=walk, kneel=kneel, drink=drink, charge=True)

def troupe(ctx, t, x0=0.0, y=1015, s=0.2, n=10, facing=1, kneel=1.0, walk=0.0, dx=105):
    """Les dix chameaux, au loin."""
    for k in range(n):
        draw_chameau(ctx, x0 + dx * k, y + 14 * (k % 2), s, t, facing=facing, ph=k * 0.9, walk=walk, kneel=kneel)

# P01 accroche : elle puise, les chameaux boivent
def shot_P01(ctx, t, d):
    aram_bg(ctx, t, dusk=0.55)
    troupe(ctx, t, 90, 1010, 0.2, 10, facing=1, kneel=0.0, dx=100)
    puits(ctx, 170, 1150, 0.9, t, dusk=0.55, ripple=1.0)
    chameaux(ctx, t, [(900, 1175, 0.74, -1)], drink=1.0)
    cyc = (t * 0.55) % 1.0
    pour = 1.0 if 0.45 < cyc < 0.95 else 0.0
    x = lerp(300, 450, ease(clamp(cyc / 0.4))) if cyc < 0.95 else 300
    auge(ctx, 620, 1170, 260, min(1.0, 0.25 + 0.12 * t), t, dusk=0.55)
    draw_rebecca(ctx, x, 850, 0.48, t, facing=1, emotion='joie', look=(0.6, 0.4), pose='reach', ph=2.1)
    draw_cruche(ctx, x + 130, 1000, 0.62, 1.25 * pour + 0.1, pour, t)
    if pour: splash(ctx, 600, 1105, (t * 2.2) % 1.0, 0.6)
    for k in range(10):
        u = back(clamp((t - 0.5 - 0.22 * k) / 0.3))
        if u > 0:
            px = 180 + 80 * k
            ctx.arc(px, 450, 20 * u, 0, 2 * PI); ctx.set_source_rgba(*hx('#ffc53d')); ctx.fill_preserve(); ctx.set_source_rgba(*hx('#a86b10')); ctx.set_line_width(4); ctx.stroke()
    sable(ctx, t, 1240, dusk=0.55)

# P02 Abraham âgé pense à son fils Isaac
def shot_P02(ctx, t, d):
    fr = lambda f: AT('n02', 'P02', f)
    camp_bg(ctx, t, cam=40 * t / d, dusk=0.1, tents=((200, 380, 260), (980, 240, 160)))
    draw_abram(ctx, 360, 830, 0.54, t, facing=1, emotion='calme', look=(0.5, -0.3), pose='hand' if t > fr(0.35) else 'down', ph=1.3)
    ub = clamp((t - fr(0.3)) / 0.5)
    if thought(ctx, 720, 500, 420, 300, ub, trail=(470, 760)):
        ctx.save(); thought_clip(ctx, 720, 500, 420, 300, back(ub))
        rect(ctx, 490, 330, 470, 360, lg(0, 330, 0, 690, [(0, '#bfe3f7', 1), (1, '#fdf0c8', 1)]))
        draw_isaac(ctx, 720, 455, 0.36, t, age='adulte', facing=-1, emotion='joie', pose='wave' if (t % 2.0) < 1.0 else 'down', ph=0.7)
        ctx.restore()
    for k in range(3):
        t0 = fr(0.6) + 0.35 * k
        u = back(clamp((t - t0) / 0.4))
        if u > 0: flower(ctx, 650 + 110 * k, 1130, 1.6 * u, 1.0, ['#ff8fa3', '#ffd23f', '#ffffff'][k], t, ph=k)
    ground_cover(ctx, 1225, t, 'grass', dusk=0.1)

# P03 le serviteur ; « l'Éternel enverra son ange devant toi »
def shot_P03(ctx, t, d):
    fr = lambda f: AT('n03', 'P03', f)
    camp_bg(ctx, t, cam=100, dusk=0.15, tents=((140, 300, 190),))
    go = ease(clamp((t - fr(0.05)) / 1.2))
    draw_abram(ctx, 300, 830, 0.52, t, facing=1, emotion='joie', look=(0.6, 0.0), pose='open' if t > fr(0.6) else 'hand', talk=talk_at(t, fr(0.55), LE('n03', 'P03')), ph=1.3)
    serviteur(ctx, lerp(1220, 720, go), 850, 0.5, t, walk=1.0 if go < 1 else 0.0, look=(0.6, 0.0), pose='rest' if t > fr(0.5) else 'down')
    a = clamp((t - fr(0.62)) / 0.8)
    if a > 0:
        gold_light(ctx, 0.45 * a, cx=900, cy=-240, t=t)
        for k in range(16):
            u = clamp((t - fr(0.62) - 0.09 * k) / 0.3)
            if u <= 0: continue
            px = 420 + 40 * k; py = 560 - 90 * math.sin(k / 15.0 * PI) - 6 * k
            ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, px, py, 34, '#ffe39a', 0.6 * u); ctx.set_operator(cairo.OPERATOR_OVER)
            star(ctx, px, py, 9 * back(u), t, ph=k)
    ground_cover(ctx, 1225, t, 'grass', dusk=0.15)

# P04 dix chameaux sur la route
def shot_P04(ctx, t, d):
    cam = 420 * t / d
    sky_s(ctx, 0.05, 0.0); sun(ctx, 860, 300, 76, t)
    dune(ctx, 760, ('#eed3a0', '#d7b47a'), t, amp=50, wl=900, ph=0.5, cam=cam * 0.15)
    dune(ctx, 900, ('#e6c283', '#cba05e'), t, amp=34, wl=640, ph=2.0, cam=cam * 0.4)
    for k in range(5): palm(ctx, (260 + 420 * k - cam * 0.6) % 2100 - 300, 930, 0.45, t, k)
    troupe(ctx, t, -40 + 140 * t / d, 985, 0.19, 7, facing=1, kneel=0.0, walk=1.0, dx=150)
    dune(ctx, 1080, ('#dcb470', '#bd9050'), t, amp=14, wl=430, ph=1.1, cam=cam)
    chameaux(ctx, t, [(120 + 120 * t / d, 1175, 0.66, 1), (480 + 120 * t / d, 1200, 0.7, 1)], walk=1.0)
    serviteur(ctx, 800 + 120 * t / d, 900, 0.46, t, facing=1, walk=1.0, emotion='calme', look=(0.6, 0.0))
    staff(ctx, 800 + 120 * t / d + 92, 1050, 0.9, 0.08 * math.sin(t * 6))
    sable(ctx, t, 1230, dusk=0.0, cam=cam * 1.4)

# P05 au soir, les chameaux s'agenouillent près du puits
def shot_P05(ctx, t, d):
    fr = lambda f: AT('n05', 'P05', f)
    ev = ease(clamp(t / 2.5))
    aram_bg(ctx, t, dusk=0.15 + 0.6 * ev)
    sun(ctx, 640, 640 + 160 * ev, 60, t)
    dune(ctx, 1000, (TN('#ecca8e', 0.15 + 0.6 * ev, 0), TN('#d0a668', 0.15 + 0.6 * ev, 0)), t, amp=10, wl=520, ph=2.6)
    k_ = ease(clamp((t - fr(0.2)) / 1.4))
    troupe(ctx, t, 60, 1010, 0.2, 7, facing=1, kneel=k_, dx=95)
    puits(ctx, 800, 1140, 0.9, t, dusk=0.75)
    chameaux(ctx, t, [(200, 1180, 0.66, 1), (520, 1200, 0.62, 1)], kneel=k_)
    go = ease(clamp(t / 2.0))
    serviteur(ctx, lerp(1180, 990, go), 890, 0.46, t, walk=1.0 if go < 1 else 0.0, look=(0.5, 0.0), pose='open' if fr(0.3) < t < fr(0.6) else 'down')
    sable(ctx, t, 1235, dusk=0.75)

# P06 la prière
def shot_P06(ctx, t, d):
    aram_bg(ctx, t, dusk=0.85)
    a = ease(clamp(t / 1.2))
    gold_light(ctx, 0.5 * a, cx=540, cy=-260, t=t)
    gold_motes(ctx, t, 0.6 * a, n=34, seed=6, region=(140, 120, 940, 900), up=True)
    puits(ctx, 830, 1140, 0.85, t, dusk=0.85)
    chameaux(ctx, t, [(150, 1190, 0.58, 1)], kneel=1.0)
    serviteur(ctx, 470, 830, 0.56, t, facing=1, emotion='calme', look=(0.3, -0.7), pose='rest', talk=talk_at(t, AT('n06', 'P06', 0.1), LE('n06', 'P06')), tilt=-0.05)
    sable(ctx, t, 1235, dusk=0.85)

# P07 le signe demandé
def shot_P07(ctx, t, d):
    fr = lambda f: AT('n07', 'P07', f)
    aram_bg(ctx, t, dusk=0.8)
    puits(ctx, 860, 1140, 0.85, t, dusk=0.8)
    serviteur(ctx, 290, 870, 0.5, t, facing=1, look=(0.6, -0.5), emotion='calme', pose='hand' if t < fr(0.5) else 'down')
    ub = clamp((t - fr(0.15)) / 0.5)
    if thought(ctx, 600, 510, 640, 380, ub, trail=(360, 790)):
        ctx.save(); thought_clip(ctx, 600, 510, 640, 380, back(ub))
        rect(ctx, 240, 290, 730, 450, lg(0, 290, 0, 740, [(0, '#f8d9a6', 1), (1, '#e3b877', 1)]))
        a2 = back(clamp((t - fr(0.65)) / 0.5))
        draw_rebecca(ctx, 470 - 40 * min(1, a2), 450, 0.36, t, facing=1, emotion='joie', look=(0.6, 0.2), pose='reach', ph=2.1)
        draw_cruche(ctx, 560 - 40 * min(1, a2), 560, 0.5, 1.1, 1.0 if t > fr(0.35) else 0.0, t)
        if a2 > 0.01: draw_chameau(ctx, 760, 700, 0.42 * a2, t, facing=-1, drink=1.0)
        ctx.restore()
    if t > fr(0.65): sparkles(ctx, t, fr(0.65), n=16, seed=71, region=(300, 320, 900, 700))
    sable(ctx, t, 1235, dusk=0.8)

# P08 Rebecca sort, la cruche sur l'épaule
def shot_P08(ctx, t, d):
    fr = lambda f: AT('n08', 'P08', f)
    aram_bg(ctx, t, dusk=0.7)
    puits(ctx, 620, 1150, 0.85, t, dusk=0.7, ripple=1.0)
    go = ease(clamp((t - fr(0.35)) / (d - fr(0.35) - 0.2)))
    if t > fr(0.35):
        rebecca_cruche(ctx, lerp(-140, 340, go), 850, 0.5, t, facing=1, walk=1.0 if go < 1 else 0.0, emotion='joie')
        sparkles(ctx, t, fr(0.45), n=22, seed=81, region=(80, 560, 640, 1100), decay=0.2)
    serviteur(ctx, 910, 870, 0.46, t, facing=-1, emotion='calme' if t < fr(0.55) else 'surprise', look=(0.5, -0.4) if t < fr(0.55) else (0.7, 0.0),
              pose='rest' if t < fr(0.55) else 'down', talk=talk_at(t, 0, fr(0.3)))
    sable(ctx, t, 1235, dusk=0.7)

# P09 « Laisse-moi boire » ; « Bois, mon seigneur »
def shot_P09(ctx, t, d):
    a10 = LT('n10', 'P09')
    aram_bg(ctx, t, dusk=0.65)
    puits(ctx, 130, 1160, 0.75, t, dusk=0.65)
    go = ease(clamp(t / 1.3))
    lower = ease(clamp((t - a10 - (LE('n10', 'P09') - a10) * 0.45) / 0.8))
    x = lerp(1240, 760, go)
    serviteur(ctx, x, 850, 0.52, t, facing=-1, walk=1.0 if go < 1 else 0.0, emotion='joie' if t > a10 else 'calme', look=(0.6, 0.0),
              pose=blend_pose('down', 'reach', lower) if t > a10 else ('open' if go >= 1 else 'down'), talk=talk_at(t, AT('n09', 'P09', 0.4), LE('n09', 'P09')))
    if lower <= 0:
        rebecca_cruche(ctx, 340, 850, 0.5, t, facing=1, emotion='joie', talk=talk_at(t, a10 + 0.8, a10 + (LE('n10', 'P09') - a10) * 0.45))
    else:
        draw_rebecca(ctx, 340, 850, 0.5, t, facing=1, emotion='joie', look=(0.7, 0.0), pose='reach', ph=2.1)
        cx_, cy_ = lerp(480, 610, lower), lerp(880, 930, lower)
        draw_cruche(ctx, cx_, cy_, 0.62, 1.2 * lower, 1.0 if lower > 0.9 else 0.0, t)
        sparkles(ctx, t, a10 + (LE('n10', 'P09') - a10) * 0.45, n=14, seed=91, region=(380, 700, 820, 1000))
    sable(ctx, t, 1235, dusk=0.65)

# P10 « Je puiserai aussi pour tes chameaux » : va-et-vient entre le puits et l'abreuvoir
def shot_P10(ctx, t, d):
    a12 = LT('n12', 'P10')
    aram_bg(ctx, t, dusk=0.6)
    level = clamp((t - a12) / max(1.0, d - a12 - 0.8))
    troupe(ctx, t, 90, 1000, 0.19, 10, facing=1, kneel=1.0, dx=100)
    puits(ctx, 160, 1145, 0.85, t, dusk=0.6, ripple=1.0)
    k_ = 1.0 - ease(clamp((t - 0.6) / 1.2))
    chameaux(ctx, t, [(900, 1190, 0.7, -1)], kneel=k_, drink=ease(clamp((t - a12) / 1.0)))
    auge(ctx, 610, 1180, 300, level, t, dusk=0.6)
    if t < a12:
        rebecca_cruche(ctx, 420, 850, 0.48, t, facing=1, emotion='joie', talk=talk_at(t, AT('n11', 'P10', 0.2), LE('n11', 'P10')))
    else:
        cyc = ((t - a12) / 1.7) % 1.0
        if cyc < 0.45:      # vers l'abreuvoir, et elle verse
            u = ease(cyc / 0.3); pour = 1.0 if cyc > 0.22 else 0.0
            draw_rebecca(ctx, lerp(270, 440, u), 850, 0.48, t, facing=1, emotion='joie', look=(0.6, 0.4), pose='reach', ph=2.1)
            draw_cruche(ctx, lerp(270, 440, u) + 125, 1000, 0.6, 1.25 * pour + 0.1, pour, t)
            if pour: splash(ctx, 590, 1115, (t * 2.4) % 1.0, 0.6)
        else:               # retour au puits, en courant
            u = ease((cyc - 0.45) / 0.5)
            rebecca_cruche(ctx, lerp(440, 270, u), 850, 0.48, t, facing=-1, walk=1.0, emotion='joie')
        for k in range(1, 10):
            t0 = a12 + k * (d - a12 - 1.0) / 10.0
            if 0 <= t - t0 <= 0.6: burst(ctx, 180 + 80 * k, 450, (t - t0) / 0.6, 50)
        for k in range(10):
            u = back(clamp((t - a12 - k * (d - a12 - 1.0) / 10.0) / 0.3))
            if u > 0:
                ctx.arc(180 + 80 * k, 450, 20 * u, 0, 2 * PI); ctx.set_source_rgba(*hx('#69c3da')); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(4); ctx.stroke()
    sable(ctx, t, 1240, dusk=0.6)

# P11 il la regarde sans rien dire
def shot_P11(ctx, t, d):
    aram_bg(ctx, t, dusk=0.75)
    puits(ctx, 170, 1140, 0.8, t, dusk=0.75)
    chameaux(ctx, t, [(270, 1185, 0.6, 1)], drink=1.0)
    x = 330 + 110 * math.sin(t * 2.2)
    rebecca_cruche(ctx, x, 880, 0.38, t, facing=1 if math.cos(t * 2.2) > 0 else -1, walk=1.0, emotion='joie')
    serviteur(ctx, 760, 800, 0.62, t, facing=-1, emotion='surprise', look=(0.8 * (0.5 + 0.5 * math.sin(t * 2.2)) - 0.1, 0.1), pose='hand')
    ub = clamp((t - AT('n13', 'P11', 0.6)) / 0.5)
    if thought(ctx, 560, 460, 260, 200, ub, trail=(720, 700)):
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 560, 460, 110, '#ffd36b', 0.6 * clamp(ub)); ctx.set_operator(cairo.OPERATOR_OVER)
        star(ctx, 560, 460, 44 * back(ub), t, ph=0.3)
    sable(ctx, t, 1235, dusk=0.75)

# P12 l'anneau d'or et les bracelets
def shot_P12(ctx, t, d):
    fr = lambda f: AT('n14', 'P12', f)
    aram_bg(ctx, t, dusk=0.7)
    puits(ctx, 930, 1150, 0.7, t, dusk=0.7)
    draw_rebecca(ctx, 280, 850, 0.52, t, facing=1, emotion='surprise' if t > fr(0.2) else 'joie', look=(0.6, -0.2), pose='hand' if t > fr(0.25) else 'down', ph=2.1)
    serviteur(ctx, 800, 850, 0.52, t, facing=-1, emotion='joie', look=(0.6, -0.1), pose='reach', talk=talk_at(t, fr(0.62), LE('n14', 'P12')))
    u = back(clamp((t - fr(0.08)) / 0.6))
    if u > 0:
        y0 = 560 + 10 * math.sin(t * 3)
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 540, y0, 230 * u, '#ffd36b', 0.55); ctx.set_operator(cairo.OPERATOR_OVER)
        for dx_, r, w_ in ((-130, 58, 18), (0, 34, 12), (130, 58, 18)):
            ctx.arc(540 + dx_, y0, r * u, 0, 2 * PI); ctx.set_line_width(w_ * u + 6); ctx.set_source_rgba(*hx('#8a5a10')); ctx.stroke()
            ctx.arc(540 + dx_, y0, r * u, 0, 2 * PI); ctx.set_line_width(w_ * u); ctx.set_source_rgba(*hx('#ffcb3d')); ctx.stroke()
        for k in range(3): burst(ctx, 410 + 130 * k, y0 - 30, ((t - fr(0.1) - 0.3 * k) % 1.6) / 0.7, 80)
    sable(ctx, t, 1235, dusk=0.7)

# P13 la famille d'Abraham : un fil d'or
def shot_P13(ctx, t, d):
    fr = lambda f: AT('n15', 'P13', f)
    aram_bg(ctx, t, dusk=0.9, night=0.35)
    ua = back(clamp((t - 0.1) / 0.5))
    if ua > 0:
        ellipse_path(ctx, 270, 500, 190 * ua, 190 * ua); ctx.set_source_rgba(*hx('#fdf0c8')); ctx.fill_preserve(); ctx.set_line_width(9); ctx.set_source_rgba(*hx('#e8b23a')); ctx.stroke()
        ctx.save(); ellipse_path(ctx, 270, 500, 180 * ua, 180 * ua); ctx.clip()
        draw_abram(ctx, 270, 455, 0.4, t, facing=1, emotion='joie', ph=1.3)
        ctx.restore()
    golden_thread(ctx, t, 420, 600, 690, 830, ease(clamp((t - fr(0.3)) / 1.2)), 1.0, 9)
    draw_rebecca(ctx, 770, 840, 0.52, t, facing=-1, emotion='joie', look=(0.5, -0.4), pose='joy' if t > fr(0.75) else 'down', ph=2.1)
    if t > fr(0.6): sparkles(ctx, t, fr(0.6), n=26, seed=131, region=(120, 320, 980, 1050))
    sable(ctx, t, 1235, dusk=0.9, night=0.35)

# P14 il se prosterne
def shot_P14(ctx, t, d):
    aram_bg(ctx, t, dusk=1.0, night=0.4)
    a = ease(clamp(t / 1.0))
    gold_light(ctx, 0.7 * a, cx=540, cy=-240, t=t)
    gold_motes(ctx, t, 0.7 * a, n=38, seed=14, region=(100, 100, 980, 900), up=True)
    puits(ctx, 860, 1140, 0.7, t, dusk=1.0, night=0.4)
    bow = ease(clamp((t - 0.4) / 1.0))
    ctx.save(); ctx.translate(480, 1140); ctx.rotate(0.42 * bow); ctx.translate(-480, -1140)
    serviteur(ctx, 480, 840 + 70 * bow, 0.56, t, facing=1, emotion='joie', look=(0.3, 0.6), pose='rest', tilt=0.12 * bow, talk=talk_at(t, AT('n16', 'P14', 0.2), LE('n16', 'P14')))
    ctx.restore()
    draw_rebecca(ctx, 190, 890, 0.4, t, facing=1, emotion='surprise' if t < 3 else 'joie', look=(0.6, 0.1), pose='down', ph=2.1)
    sable(ctx, t, 1235, dusk=1.0, night=0.4)

# P15 quiz gratuit
def shot_P15(ctx, t, d):
    quiz_shot(ctx, t, d, 'P15', 'n17', lambda c, tt: (aram_bg(c, tt, dusk=0.75), sable(c, tt, 1240, dusk=0.75)), ground=False,
              hero=lambda c, tt, pose: draw_rebecca(c, 140, 900, 0.34, tt, facing=1, emotion='joie', pose=pose, look=(0.6, -0.1), ph=2.1))

# P16 la nuit : abonne-toi ; et toi ?
def shot_P16(ctx, t, d):
    ans = MK('answer', 'P16')
    aram_bg(ctx, t, dusk=1.0, night=0.7)
    stars_field(ctx, t, 100, 33, (0, -100, W, 700), a=0.5 + 0.5 * clamp((t - ans) / 1.0), rmin=2, rmax=6)
    puits(ctx, 540, 1140, 0.85, t, dusk=1.0, night=0.7, ripple=1.0)
    chameaux(ctx, t, [(940, 1195, 0.56, -1)], kneel=1.0)
    rebecca_cruche(ctx, 240, 860, 0.48, t, facing=1, emotion='joie', look=(0.5, -0.3))
    serviteur(ctx, 770, 850, 0.46, t, facing=-1, emotion='joie', look=(0.5, -0.3), pose='down' if t < ans else blend_pose('down', 'open', clamp((t - ans) / 0.8)))
    if t > ans: sparkles(ctx, t, ans, n=22, seed=9, region=(200, 300, 880, 900))
    for k in range(3):
        t0 = 0.8 + 2.0 * k
        if t > t0: burst(ctx, 200 + 340 * k, 380 + 60 * (k % 2), (t - t0) / 0.8, 60)
    sable(ctx, t, 1240, dusk=1.0, night=0.7)

SHOT_FN = {n: globals()['shot_' + n] for n in ['P%02d' % i for i in range(1, 17)]}
