"""Épisode 21 — Genèse 27.1-29 : plans dessinés (P01..P14). La bénédiction d'Isaac.
Aucun texte dans les dessins, aucun zoom."""
from scenes import *
from characters import draw_isaac, draw_rebecca, draw_esau, draw_jacob, draw_arc, draw_chevreau, _fur

def interieur(ctx, t, dusk=0.0):
    """Sous la tente d'Isaac : toile brune à rayures, ouverture sur le ciel, lampe à huile, tapis."""
    rect(ctx, -10, -10, W + 20, H + 20, lg(0, 0, 0, H, [(0, '#3a281e', 1), (0.5, '#5e4230', 1), (1, '#4a3224', 1)]))
    for k in range(9):
        x = -40 + 150 * k
        ctx.move_to(x, -10); ctx.line_to(x + 36, -10); ctx.line_to(x + 36 + (x - 540) * 0.12, 1120); ctx.line_to(x + (x - 540) * 0.12, 1120); ctx.close_path()
        ctx.set_source_rgba(0, 0, 0, 0.16); ctx.fill()
    ctx.move_to(800, 1090); ctx.line_to(800, 560); ctx.curve_to(850, 420, 990, 420, 1040, 560); ctx.line_to(1040, 1090); ctx.close_path()
    ctx.set_source(lg(0, 450, 0, 1090, [(0, hexmix('#9fd0f0', '#e8a070', dusk), 1), (0.65, hexmix('#e8f4e0', '#f4c890', dusk), 1), (1, hexmix('#8ab060', '#8a7a48', dusk), 1)])); ctx.fill_preserve()
    ctx.set_source_rgba(*hx('#2a1c12')); ctx.set_line_width(16); ctx.stroke()
    rect(ctx, -10, 1090, W + 20, H, lg(0, 1090, 0, 1500, [(0, '#8a5a38', 1), (1, '#4a3020', 1)]))
    ellipse_path(ctx, 500, 1160, 470, 90); ctx.set_source_rgba(*hx('#a8483a')); ctx.fill()
    ellipse_path(ctx, 500, 1160, 400, 70); ctx.set_source_rgba(*hx('#e0b060')); ctx.set_line_width(10); ctx.stroke()
    fl = 1 + 0.12 * math.sin(t * 11)
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 130, 560, 320 * fl, '#ffb050', 0.35); ctx.set_operator(cairo.OPERATOR_OVER)
    ellipse_path(ctx, 130, 610, 54, 20); ctx.set_source_rgba(*hx('#b0683a')); ctx.fill()
    ctx.move_to(116, 596); ctx.curve_to(106, 566, 132, 552, 132, 596 - 70 * fl); ctx.curve_to(146, 556, 158, 570, 146, 596); ctx.close_path()
    ctx.set_source_rgba(*hx('#ffcf50')); ctx.fill()

def coussin(ctx, x, y, w=330):
    ellipse_path(ctx, x, y, w / 2, 62); ctx.set_source_rgba(*hx('#c8763a')); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INKB, 0.6)); ctx.set_line_width(3.5); ctx.stroke()
    ctx.set_line_width(7); ctx.set_source_rgba(*hx('#ecdcb4')); ctx.move_to(x - w * 0.4, y); ctx.curve_to(x - w * 0.2, y + 22, x + w * 0.2, y + 22, x + w * 0.4, y); ctx.stroke()

def vieux(ctx, x, y, s, t, facing=1, pose='down', talk=0.0, emotion='calme', tilt=0.0, coussins=True):
    """Isaac vieux, assis sur ses coussins, les yeux fermés."""
    draw_isaac(ctx, x, y, s, t, age='vieux', facing=facing, emotion=emotion, pose=pose, talk=talk, tilt=tilt, ph=0.7)
    if coussins: coussin(ctx, x, y + 520 * s, 640 * s)

def plat(ctx, x, y, s, t):
    ellipse_path(ctx, x, y, 92 * s, 24 * s); ctx.set_source_rgba(*hx('#d8a060')); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INKB, 0.6)); ctx.set_line_width(3); ctx.stroke()
    for dx, dy, r, c in ((-40, -10, 24, '#9a5a2a'), (0, -18, 28, '#b06a30'), (40, -10, 22, '#8a4a22')):
        ellipse_path(ctx, x + dx * s, y + dy * s, r * s, r * 0.7 * s); ctx.set_source_rgba(*hx(c)); ctx.fill()
    ellipse_path(ctx, x + 112 * s, y - 6 * s, 46 * s, 26 * s); ctx.set_source_rgba(*hx('#e8b868')); ctx.fill_preserve(); ctx.set_source_rgba(*hx(INKB, 0.5)); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9 * s)
    for k in range(2):
        u = (t * 0.5 + k * 0.5) % 1.0
        px = x - 20 * s + 40 * k * s; py = y - 40 * s - u * 70 * s
        ctx.set_source_rgba(1, 1, 1, 0.6 * (1 - u)); ctx.move_to(px, py); ctx.curve_to(px - 18 * s, py - 20 * s, px + 18 * s, py - 38 * s, px, py - 60 * s); ctx.stroke()

def onde(ctx, x, y, t, t0, col, n=3, d=1):
    """Ondes de la voix."""
    for k in range(n):
        u = ((t - t0) * 0.9 - k / n)
        if u < 0: continue
        u %= 1.0
        ctx.set_line_width(12 * (1 - u) + 2); ctx.set_source_rgba(*hx(col, 1 - u))
        ctx.new_sub_path(); ctx.arc(x, y, 30 + 120 * u, (-0.6 if d > 0 else PI - 0.6), (0.6 if d > 0 else PI + 0.6)); ctx.stroke()

def grappe(ctx, x, y, s):
    if s <= 0: return
    for row, n in enumerate((4, 3, 2, 1)):
        for k in range(n):
            ctx.arc(x + (k - (n - 1) / 2) * 30 * s, y + row * 26 * s, 17 * s, 0, 2 * PI); ctx.set_source_rgba(*hx('#7a3a8a')); ctx.fill_preserve(); ctx.set_source_rgba(*hx('#3a1a48')); ctx.set_line_width(3); ctx.stroke()
    ellipse_path(ctx, x + 14 * s, y - 28 * s, 34 * s, 16 * s, -0.4); ctx.set_source_rgba(*hx('#5fa046')); ctx.fill()

# P01 accroche : les mains couvertes de peau, le père qui tâtonne
def shot_P01(ctx, t, d):
    interieur(ctx, t)
    vieux(ctx, 300, 790, 0.56, t, facing=1, pose=blend_pose('down', 'reach', ease(clamp((t - 0.6) / 1.2))), emotion='calme')
    draw_jacob(ctx, 790, 850, 0.54, t, age='jeune', facing=-1, emotion='peur', look=(0.7, 0.1), pose='reach', poil=clamp(0.3 + t / 1.2), habit=True, ph=1.9)
    for k in range(3):
        t0 = 1.0 + 1.3 * k
        if t > t0: burst(ctx, 540, 940, (t - t0) / 0.7, 100)
    for k in range(3):
        v = (t * 1.1 + k * 0.33) % 1.0
        ctx.arc(880 + 26 * k, 790 + 70 * v, 10 * (1 - v), 0, 2 * PI); ctx.set_source_rgba(0.6, 0.85, 1.0, 0.9); ctx.fill()
    gold_motes(ctx, t, 0.4, n=16, seed=1, region=(100, 300, 980, 1100))

# P02 il ne voit plus
def shot_P02(ctx, t, d):
    fr = lambda f: AT('n02', 'P02', f)
    interieur(ctx, t)
    vieux(ctx, 500, 770, 0.66, t, facing=1, pose='hand' if t > fr(0.45) else 'down', emotion='calme', tilt=0.05 * math.sin(t * 1.4))
    dark = ease(clamp((t - fr(0.3)) / (d - fr(0.3))))
    ctx.set_source(rg(540, 760, 120, 1000 - 380 * dark, [(0, '#05040a', 0.0), (1, '#05040a', 0.85)])); ctx.rectangle(0, 0, W, H); ctx.fill()
    for k in range(6):
        v = (t * 0.25 + k / 6.0) % 1.0
        star(ctx, 180 + 140 * k, 380 + 200 * v, 8 * (1 - v), t, ph=k)

# P03 « chasse-moi du gibier »
def shot_P03(ctx, t, d):
    fr = lambda f: AT('n03', 'P03', f)
    interieur(ctx, t)
    vieux(ctx, 300, 780, 0.56, t, facing=1, pose='reach' if fr(0.15) < t < fr(0.55) else 'down', talk=talk_at(t, fr(0.2), LE('n03', 'P03')))
    come = ease(clamp(t / 1.2)); leave = ease(clamp((t - fr(0.78)) / 1.4))
    x = lerp(1240, 700, come) + 220 * leave
    bob = -10 * abs(math.sin(t * 6)) if (come < 1 or leave > 0) else 0
    draw_esau(ctx, x, 850 + bob, 0.54, t, facing=1 if leave > 0 else -1, emotion='joie', look=(0.6, 0.0), pose='down', ph=0.3)
    draw_arc(ctx, x + (150 if leave > 0 else -150), 960 + bob, 0.95, 0.12 * math.sin(t * 2), carquois=False)

# P04 Rebecca a entendu ; les chevreaux
def shot_P04(ctx, t, d):
    fr = lambda f: AT('n04', 'P04', f)
    camp_bg(ctx, t, cam=60 * t / d, dusk=0.25, tents=((180, 420, 300),), tree=True)
    draw_rebecca(ctx, 330, 850, 0.5, t, age='mere', facing=1, emotion='surprise' if t < fr(0.25) else 'calme', look=(0.6, 0.0), pose='hand' if t < fr(0.3) else 'reach', talk=talk_at(t, fr(0.3), LE('n04', 'P04')), ph=2.1)
    draw_jacob(ctx, 690, 870, 0.5, t, age='jeune', facing=-1, emotion='calme' if t < fr(0.5) else 'surprise', look=(0.6, 0.0), pose='down', ph=1.9)
    for k, (x, ph) in enumerate(((850, 0.0), (970, 1.7))):
        u = ease(clamp((t - fr(0.55) - 0.4 * k) / 0.8))
        if u > 0: draw_chevreau(ctx, lerp(1250, x, u), 1150 - 10 * k, 0.95, t, facing=-1, ph=ph, hop=1.0 if u < 1 else 0.5)
    ground_cover(ctx, 1235, t, 'grass', dusk=0.25)

# P05 « je n'ai point de poil »
def shot_P05(ctx, t, d):
    fr = lambda f: AT('n05', 'P05', f)
    camp_bg(ctx, t, cam=120, dusk=0.35, tents=((900, 420, 300),), tree=False)
    worried = t > fr(0.1)
    draw_jacob(ctx, 380, 850, 0.58, t, age='jeune', facing=1, emotion='peur' if worried else 'calme', look=(0.5, 0.5) if t < fr(0.6) else (0.3, -0.4), pose=blend_pose('down', 'open', ease(clamp((t - fr(0.15)) / 0.7))), talk=talk_at(t, fr(0.15), LE('n05', 'P05')), ph=1.9)
    draw_rebecca(ctx, 830, 870, 0.46, t, age='mere', facing=-1, emotion='calme', look=(0.6, 0.0), pose='down', ph=2.1)
    ub = clamp((t - fr(0.72)) / 0.5)
    if thought(ctx, 680, 480, 420, 290, ub, trail=(490, 760)):
        ctx.save(); thought_clip(ctx, 680, 480, 420, 290, back(ub))
        rect(ctx, 450, 320, 470, 340, lg(0, 320, 0, 660, [(0, '#f6dcae', 1), (1, '#dcae6a', 1)]))
        draw_isaac(ctx, 610, 430, 0.3, t, age='vieux', facing=1, emotion='colere', pose='reach', ph=0.7)
        draw_jacob(ctx, 790, 450, 0.26, t, age='jeune', facing=-1, emotion='peur', pose='down', ph=1.9)
        ctx.restore()
    ground_cover(ctx, 1235, t, 'grass', dusk=0.35)

# P06 les vêtements d'Ésaü, la peau des chevreaux, le mets et le pain
def shot_P06(ctx, t, d):
    s7 = LT('n07', 'P06')
    camp_bg(ctx, t, cam=0, dusk=0.5, lit=0.4, tents=((150, 320, 220), (950, 300, 200)))
    hab = t > AT('n06', 'P06', 0.25)
    poil = clamp((t - AT('n06', 'P06', 0.62)) / 0.9)
    draw_rebecca(ctx, 290, 850, 0.52, t, age='mere', facing=1, emotion='calme', look=(0.6, 0.1), pose='reach', ph=2.1)
    draw_jacob(ctx, 710, 850, 0.56, t, age='jeune', facing=-1, emotion='surprise' if AT('n06', 'P06', 0.3) < t < s7 else 'peur', look=(0.5, 0.3), pose='open' if t < s7 else 'hold', poil=poil, habit=hab, ph=1.9)
    if hab:
        burst(ctx, 710, 1000, (t - AT('n06', 'P06', 0.25)) / 0.8, 220)
        sparkles(ctx, t, AT('n06', 'P06', 0.25), n=18, seed=61, region=(560, 700, 880, 1100))
    if poil > 0:
        sparkles(ctx, t, AT('n06', 'P06', 0.62), n=16, seed=62, region=(560, 850, 880, 1100))
    u = ease(clamp((t - s7) / 1.0))
    if t > s7: plat(ctx, lerp(440, 690, u), 1030, 1.1, t)
    ground_cover(ctx, 1235, t, 'grass', dusk=0.5)

# P07 « Qui es-tu, mon fils ? » — « Je suis Ésaü » (ce n'était pas vrai)
def shot_P07(ctx, t, d):
    s9 = LT('n09', 'P07')
    interieur(ctx, t, dusk=0.6)
    vieux(ctx, 300, 780, 0.56, t, facing=1, pose='down', talk=talk_at(t, AT('n08', 'P07', 0.45), LE('n08', 'P07')), emotion='surprise' if t > AT('n08', 'P07', 0.45) and t < s9 else 'calme')
    come = ease(clamp(t / 1.4))
    x = lerp(1240, 780, come)
    draw_jacob(ctx, x, 840 - (8 * abs(math.sin(t * 5)) if come < 1 else 0), 0.55, t, age='jeune', facing=-1, emotion='peur', look=(0.6, 0.1) if t < s9 + 2.2 else (0.2, 0.6), pose='hold', poil=1.0, habit=True,
               talk=max(talk_at(t, AT('n08', 'P07', 0.18), AT('n08', 'P07', 0.4)), talk_at(t, s9 + 0.6, s9 + 2.4)), ph=1.9)
    plat(ctx, x - 30, 1030, 1.05, t)
    if t > s9 + 2.2:
        for k in range(4):
            v = ((t - s9) * 0.9 + k * 0.25) % 1.0
            ctx.arc(x + 90 + 22 * k, 770 + 90 * v, 11 * (1 - v), 0, 2 * PI); ctx.set_source_rgba(0.6, 0.85, 1.0, 0.9); ctx.fill()

# P08 « La voix est la voix de Jacob, mais les mains… »
def shot_P08(ctx, t, d):
    s11 = LT('n11', 'P08')
    interieur(ctx, t, dusk=0.7)
    near = ease(clamp((t - 0.4) / 1.4))
    draw_jacob(ctx, lerp(840, 720, near), 850, 0.56, t, age='jeune', facing=-1, emotion='peur', look=(0.6, 0.0), pose='reach', poil=1.0, habit=True, ph=1.9)
    vieux(ctx, 320, 780, 0.58, t, facing=1, pose=blend_pose('down', 'reach', near), talk=max(talk_at(t, 0.1, LE('n10', 'P08')), talk_at(t, s11, LE('n11', 'P08'))), emotion='calme', tilt=0.08 * ease(clamp((t - s11) / 0.8)))
    mid = s11 + (LE('n11', 'P08') - s11) * 0.5
    if s11 < t < mid: onde(ctx, 690, 850, t, s11, '#b89cff', d=-1)
    if t > mid:
        for k in range(3):
            burst(ctx, 530, 975, ((t - mid) - 0.45 * k) / 0.9, 130)
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 530, 975, 150, '#8fd070', 0.6 * clamp((t - mid) / 0.4)); ctx.set_operator(cairo.OPERATOR_OVER)

# P09 « C'est moi. »
def shot_P09(ctx, t, d):
    interieur(ctx, t, dusk=0.8)
    vieux(ctx, 280, 790, 0.54, t, facing=1, talk=talk_at(t, 0.2, AT('n12', 'P09', 0.45)), pose='down', emotion='calme', tilt=0.06)
    swallow = bump(t, AT('n12', 'P09', 0.55), 0.8)
    draw_jacob(ctx, 760, 830, 0.64, t, age='jeune', facing=-1, emotion='peur', look=(0.2 + 0.5 * math.sin(t * 2.0), 0.3), pose='rest', poil=1.0, habit=True, tilt=0.12 * swallow, talk=talk_at(t, AT('n12', 'P09', 0.8), LE('n12', 'P09')), ph=1.9)
    for k in range(5):
        v = (t * 1.0 + k * 0.2) % 1.0
        ctx.arc(870 + 24 * (k % 3), 740 + 100 * v, 11 * (1 - v), 0, 2 * PI); ctx.set_source_rgba(0.6, 0.85, 1.0, 0.9); ctx.fill()
    plat(ctx, 450, 1150, 0.9, t)

# P10 il mange, il sent l'odeur des vêtements
def shot_P10(ctx, t, d):
    fr = lambda f: AT('n13', 'P10', f)
    interieur(ctx, t, dusk=0.9)
    eat = t < fr(0.25)
    vieux(ctx, 340, 780, 0.6, t, facing=1, pose='hold' if eat else 'hand', emotion='joie', tilt=0.1 * ease(clamp((t - fr(0.3)) / 0.7)), talk=talk_at(t, 0, fr(0.25)))
    if eat: plat(ctx, 340, 1030, 0.9, t)
    draw_jacob(ctx, 790, 850, 0.54, t, age='jeune', facing=-1, emotion='calme', look=(0.6, 0.0), pose='rest', poil=1.0, habit=True, ph=1.9)
    a = clamp((t - fr(0.3)) / 0.8)
    if a > 0:
        for k in range(14):
            u = ((t * 0.28 + k / 14.0) % 1.0)
            px = lerp(780, 380, u); py = 900 - 190 * math.sin(u * PI) - 120 * u + 20 * math.sin(k * 2 + t * 3)
            if k % 2: flower(ctx, px, py + 40, 0.8 * a, 1.0 - u * 0.4, ['#ff8fa3', '#ffd23f', '#ffffff'][k % 3], t, ph=k)
            else:
                ellipse_path(ctx, px, py, 18 * a, 8 * a, k + t); ctx.set_source_rgba(*hx('#7cc04a', 0.95 * (1 - u * 0.5))); ctx.fill()

# P11 la bénédiction : rosée, blé, vin
def shot_P11(ctx, t, d):
    s15 = LT('n15', 'P11')
    canaan_bg(ctx, t, olives=True, gy=1000, dusk=0.3)
    a = ease(clamp(t / 1.0))
    gold_light(ctx, 0.6 * a, cx=540, cy=-240, t=t)
    for k in range(34):
        u = (t * 0.45 + (k * 0.618) % 1.0) % 1.0
        px = 60 + (k * 137) % 960; py = 250 + 720 * u
        ellipse_path(ctx, px, py, 8, 13); ctx.set_source_rgba(*hx('#bfe8ff', 0.95 * a)); ctx.fill()
    tb = AT('n14', 'P11', 0.55)
    for k in range(9):
        u = back(clamp((t - tb - 0.12 * k) / 0.45))
        if u > 0: wheat(ctx, 50 + 36 * k, 1150 + 8 * (k % 2), 1.3 * u, t, 1.0, k)
    for k, (gx, gy) in enumerate(((760, 930), (880, 870), (990, 940))):
        grappe(ctx, gx, gy, 1.25 * back(clamp((t - AT('n14', 'P11', 0.75) - 0.25 * k) / 0.45)))
    draw_jacob(ctx, 540, 850 + 60 * ease(clamp((t - s15) / 0.8)) * 0, 0.54, t, age='jeune', facing=1, emotion='joie', look=(0.3, -0.5), pose='rest' if t < s15 else blend_pose('rest', 'open', clamp((t - s15) / 0.8)), poil=1.0, habit=True, ph=1.9)
    if t > s15: sparkles(ctx, t, s15, n=30, seed=111, region=(120, 420, 960, 1000))
    ground_cover(ctx, 1225, t, 'grass', dusk=0.3)

# P12 Ésaü revient ; Jacob devra s'enfuir
def shot_P12(ctx, t, d):
    fr = lambda f: AT('n16', 'P12', f)
    dk = ease(clamp((t - fr(0.2)) / 1.2))
    canaan_bg(ctx, t, cam=140 * t / d, olives=True, dusk=0.3 + 0.7 * dk, night=0.3 * dk)
    ex = lerp(-200, 230, ease(clamp((t - fr(0.2)) / 1.6)))
    draw_esau(ctx, ex, 860, 0.5, t, facing=1, emotion='colere' if t > fr(0.5) else 'joie', look=(0.6, 0.0), pose='open' if t > fr(0.6) else 'down', ph=0.3)
    if t < fr(0.5): draw_arc(ctx, ex + 130, 970, 0.85, 0.1, carquois=False)
    run = ease(clamp((t - fr(0.72)) / (d - fr(0.72))))
    jx = lerp(720, 1180, run)
    draw_jacob(ctx, jx, 880 - 12 * abs(math.sin(t * 8)) * (1 if run > 0 else 0), 0.46, t, age='jeune', facing=1 if run > 0 else -1, emotion='peur' if t > fr(0.45) else 'joie', look=(0.6, 0.0), pose='down', ph=1.9)
    ground_cover(ctx, 1235, t, 'grass', dusk=0.3 + 0.7 * dk, night=0.3 * dk)

# P13 quiz gratuit
def shot_P13(ctx, t, d):
    quiz_shot(ctx, t, d, 'P13', 'n17', lambda c, tt: camp_bg(c, tt, dusk=0.6, sun_hi=False, lit=0.6),
              hero=lambda c, tt, pose: draw_jacob(c, 140, 900, 0.32, tt, age='jeune', facing=1, emotion='joie', pose=pose, look=(0.6, -0.1), ph=1.9))

# P14 la nuit : abonne-toi ; et toi ?
def shot_P14(ctx, t, d):
    ans = MK('answer', 'P14')
    camp_bg(ctx, t, cam=0, dusk=1.0, night=0.7, lit=0.9, tents=((150, 320, 220), (950, 300, 200)))
    stars_field(ctx, t, 110, 33, (0, -100, W, 760), a=0.5 + 0.5 * clamp((t - ans) / 1.0), rmin=2, rmax=6)
    campfire(ctx, 540, 1110, 0.9, t)
    draw_rebecca(ctx, 270, 880, 0.44, t, age='mere', facing=1, emotion='calme', look=(0.5, -0.4), pose='down', ph=2.1)
    draw_jacob(ctx, 790, 870, 0.46, t, age='jeune', facing=-1, emotion='calme' if t < ans else 'joie', look=(0.5, -0.4), pose='down' if t < ans else blend_pose('down', 'open', clamp((t - ans) / 0.8)), ph=1.9)
    if t > ans: sparkles(ctx, t, ans, n=22, seed=9, region=(200, 300, 880, 900))
    for k in range(3):
        t0 = 0.8 + 2.0 * k
        if t > t0: burst(ctx, 200 + 340 * k, 380 + 60 * (k % 2), (t - t0) / 0.8, 60)
    ground_cover(ctx, 1235, t, 'grass', dusk=1.0, night=0.7)

SHOT_FN = {n: globals()['shot_' + n] for n in ['P%02d' % i for i in range(1, 15)]}
