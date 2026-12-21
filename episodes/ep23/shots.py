"""Épisode 23 — Genèse 32.22-32 : plans dessinés (P01..P14). Jacob lutte jusqu'à l'aurore.
L'« homme » : silhouette à capuche, visage sans aucun trait. Lutte sans violence (les deux se tiennent). Aucun texte, aucun zoom."""
from scenes import *
from characters import draw_jacob, draw_esau

def ciel(ctx, t, night=0.9, dawn=0.0, cam=0.0):
    """Nuit au bord du Jabbok ; dawn (0..1) : l'aurore se lève à l'horizon."""
    canaan_bg(ctx, t, cam=cam, cl=0.15, dusk=1.0 - 0.4 * dawn, night=night, olives=False)
    if night > 0.2:
        stars_field(ctx, t, int(100 * clamp(night)), 44, (0, -100, W, 760), a=clamp(night), rmin=2, rmax=6)
        moon(ctx, 900, 230, 58, t, clamp(night * 1.3))
    if dawn > 0:
        ctx.set_operator(cairo.OPERATOR_ADD)
        ctx.save(); ctx.translate(540, 930); ctx.scale(2.6, 1.0); glow(ctx, 0, 0, 380, '#ff9a4a', 0.5 * dawn); ctx.restore()
        glow(ctx, 540, 930, 200, '#ffd98a', 0.45 * dawn)
        ctx.set_operator(cairo.OPERATOR_OVER)

def rive(ctx, t, night=0.9, y=1012, h=56):
    river_band(ctx, t, y=y, h=h)
    if night > 0.3:
        ctx.set_source_rgba(0.05, 0.07, 0.2, 0.4 * night); ctx.rectangle(-20, y - h / 2, W + 40, h); ctx.fill()
    for x, y, w, h in ((60, 1190, 80, 40), (1000, 1185, 96, 46), (880, 1215, 40, 20)):
        rock(ctx, x, y, w, h)

def poussiere(ctx, t, x, y, a=1.0, seed=1):
    r = np.random.RandomState(seed)
    for k in range(14):
        ph, dx, sp = r.rand(), r.uniform(-230, 230), r.uniform(0.7, 1.3)
        u = (t * sp + ph) % 1.0
        ctx.set_source_rgba(*hx('#d9c3a0', 0.5 * a * (1 - u)))
        ctx.arc(x + dx * (0.5 + u), y - 70 * u + 10 * math.sin(k), 12 + 34 * u, 0, 2 * PI); ctx.fill()

LUTTE = (1.15, 0.45, 1.75, 0.15)

def lutte(ctx, t, cx=540, y=860, s=0.6, amp=1.0, man_a=1.0, jacob_emotion='peur', talk=0.0):
    """Jacob et l'homme se tiennent et se poussent, balancement lent."""
    sway = (math.sin(t * 2.1) * 46 + math.sin(t * 3.7) * 16) * amp
    push = math.sin(t * 4.3) * 0.035 * amp
    x = cx + sway
    foot = y + 500 * s
    ctx.save(); ctx.translate(x + 120, foot); ctx.rotate(-0.11 + push); ctx.translate(-(x + 120), -foot)
    visitor(ctx, x + 112, y - 6, s * 1.06, t, ph=2.0, facing=-1, col=('#e9e4f0', '#bfb6cf'), walk=0.6 * amp, a=man_a, baton=False, tend=1.0)
    ctx.restore()
    ctx.save(); ctx.translate(x - 110, foot); ctx.rotate(0.11 + push); ctx.translate(-(x - 110), -foot)
    draw_jacob(ctx, x - 96, y + 10 * abs(math.sin(t * 4.3)) * amp, s, t, age='adulte', facing=1, emotion=jacob_emotion, look=(0.8, 0.0), pose=LUTTE, talk=talk, ph=1.9)
    ctx.restore()

# P01 accroche
def shot_P01(ctx, t, d):
    ciel(ctx, t, night=0.85)
    rive(ctx, t, 0.85)
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 540, 850, 380, '#8fa8ff', 0.25); ctx.set_operator(cairo.OPERATOR_OVER)
    lutte(ctx, t * 1.25, y=830, s=0.66)
    poussiere(ctx, t, 540, 1150, 0.9)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.85)
    for k in range(3):
        t0 = 0.5 + 1.5 * k
        if t > t0: burst(ctx, 540, 640, (t - t0) / 0.7, 150)

# P02 il rentre au pays, il a peur
def shot_P02(ctx, t, d):
    fr = lambda f: AT('n02', 'P02', f)
    cam = 200 * t / d
    canaan_bg(ctx, t, cam=cam, olives=True, dusk=0.6)
    sun(ctx, 170, 760 + 60 * t / d, 60, t)
    a = ease(clamp((t - fr(0.5)) / 0.8))
    if a > 0:   # le souvenir d'Ésaü
        ctx.save(); ctx.push_group()
        ctx.set_source_rgba(1, 0.97, 0.9, 0.92)
        ellipse_path(ctx, 790, 520, 190, 190); ctx.fill()
        ctx.arc(640, 700, 34, 0, 2 * PI); ctx.fill(); ctx.arc(590, 760, 18, 0, 2 * PI); ctx.fill()
        ctx.save(); ellipse_path(ctx, 790, 520, 180, 180); ctx.clip()
        draw_esau(ctx, 790, 470, 0.45, t, facing=-1, emotion='triste', pose='down', look=(0.6, 0.0))
        ctx.restore()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()
    x = 260 + 130 * t / d
    draw_jacob(ctx, x, 860 - 12 * abs(math.sin(t * 5)), 0.56, t, age='adulte', facing=1, emotion='peur' if t > fr(0.35) else 'triste', look=(0.7, -0.4), pose='rest' if t > fr(0.6) else 'down', ph=1.9)
    ground_cover(ctx, 1235, t, 'grass', dusk=0.6)

# P03 la famille passe le gué, la nuit
def shot_P03(ctx, t, d):
    ciel(ctx, t, night=0.75)
    u = t / d
    # les deux femmes et les deux servantes, puis les onze enfants, traversent vers la droite
    adultes = [('#b05a4a', '#a86b45'), ('#5a7a8a', '#c68a5e'), ('#c9a24a', '#8d5a3b'), ('#7a8a4a', '#a86b45')]
    for k, (robe, skin) in enumerate(adultes):
        x = 90 + 200 * k + 210 * ease(u)
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x + 60, 960, 120, '#ffb347', 0.45 + 0.1 * math.sin(t * 5 + k)); ctx.set_operator(cairo.OPERATOR_OVER)
        voisin(ctx, x, 1078 + 8 * (k % 2), 2.6, t, ph=k * 1.4, facing=1, robe=robe, skin=skin, walk=0.7, voile='#f1e6cf')
    cols = ['#d97a3a', '#7a62b0', '#3f9a78', '#c65a6a', '#5f8ad6', '#b58a2a']
    for k in range(11):
        x = -10 + 90 * k + 140 * ease(u)
        voisin(ctx, x, 1128 + 16 * (k % 2), 1.45, t, ph=k * 2.1, facing=1, robe=cols[k % 6], skin=['#a86b45', '#c68a5e'][k % 2], walk=0.7)
    rive(ctx, t, 0.6, y=1112, h=76)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.75)

# P04 Jacob demeura seul
def shot_P04(ctx, t, d):
    ciel(ctx, t, night=0.88)
    rive(ctx, t, 0.88)
    for k in range(5):   # les lumières de la famille, au loin, s'éloignent
        u = clamp(t / d)
        x = 720 + 70 * k + 120 * u; y = 960 - 8 * (k % 2)
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, x, y, 40, '#ffb347', 0.8 * (1 - 0.6 * u)); ctx.set_operator(cairo.OPERATOR_OVER)
    look = (0.8, 0.0) if t < d * 0.5 else (-0.6, -0.2)
    draw_jacob(ctx, 440, 860, 0.56, t, age='adulte', facing=1, emotion='triste' if t < d * 0.5 else 'peur', look=look, pose='down', ph=1.9)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.88)
    b = clamp((t - d * 0.62) / 0.5)
    if b > 0: burst(ctx, 800, 700, (t - d * 0.62) / 0.9, 130)

# P05 la lutte jusqu'à l'aurore : la lune descend, les étoiles tournent
def shot_P05(ctx, t, d):
    u = clamp(t / d)
    canaan_bg(ctx, t, cl=0.15, dusk=1.0 - 0.2 * u, night=0.9 - 0.2 * u, olives=False)
    rive(ctx, t, 0.8)
    stars_field(ctx, t * 4, 100, 44, (-60 + int(60 * u), -100, W + 60, 760), a=1 - 0.4 * u, rmin=2, rmax=6)
    moon(ctx, lerp(200, 930, u), 420 - 220 * math.sin(PI * u) + 260 * u * u, 58, t, 1.0)
    enter = ease(clamp(t / 0.8))
    lutte(ctx, t * 1.3, cx=540 + 160 * (1 - enter), y=840, s=0.62, amp=enter, man_a=enter)
    poussiere(ctx, t, 540, 1150, enter, seed=5)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.8)

# P06 l'emboîture de la hanche
def shot_P06(ctx, t, d):
    k_ = AT('n06', 'P06', 0.55)
    ciel(ctx, t, night=0.72, dawn=0.1)
    rive(ctx, t, 0.72)
    hit = t > k_
    lutte(ctx, t * (1.3 if not hit else 0.8), y=840 + (26 * ease(clamp((t - k_) / 0.3))), s=0.62, amp=1.0 if not hit else 0.45, jacob_emotion='peur' if not hit else 'triste')
    poussiere(ctx, t, 540, 1150, 0.8, seed=6)
    if hit:
        v = clamp((t - k_) / 0.6)
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 450, 1060, 260, '#ffe39a', 0.9 * (1 - 0.7 * v)); ctx.set_operator(cairo.OPERATOR_OVER)
        burst(ctx, 450, 1060, (t - k_) / 0.8, 230)
        sparkles(ctx, t, k_, n=18, seed=61, region=(330, 940, 600, 1150))
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.7)

# P07 « Laisse-moi aller » / « Je ne te laisserai point aller »
def shot_P07(ctx, t, d):
    dawn = 0.25 + 0.45 * ease(clamp((t - 0.3) / 3.0))
    ciel(ctx, t, night=0.62 - 0.3 * ease(clamp(t / d)), dawn=dawn)
    rive(ctx, t, 0.5)
    g = AT('n08', 'P07', 0.22)
    lutte(ctx, t * 1.1, y=850, s=0.62, amp=0.8, jacob_emotion='peur' if t < g else 'joie', talk=talk_at(t, g, LE('n08', 'P07')))
    poussiere(ctx, t, 540, 1150, 0.5, seed=7)
    if t > g: sparkles(ctx, t, g, n=16, seed=71, region=(200, 560, 880, 900), decay=0.15)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.5)

def face_a_face(ctx, t, talk_j=0.0, emotion='calme', tend=0.0, look=(0.7, -0.1), pose='rest', jy=870):
    visitor(ctx, 770, 866, 0.64, t, ph=2.0, facing=-1, col=('#e9e4f0', '#bfb6cf'), baton=False, tend=tend)
    draw_jacob(ctx, 320, jy, 0.6, t, age='adulte', facing=1, emotion=emotion, look=look, pose=pose, talk=talk_j, ph=1.9)

# P08 « Quel est ton nom ? — Jacob. »
def shot_P08(ctx, t, d):
    ciel(ctx, t, night=0.35, dawn=0.65)
    rive(ctx, t, 0.35)
    g = AT('n09', 'P08', 0.72)
    ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 770, 880, 260 + 30 * math.sin(t * 3), '#fff0c0', 0.45 * (1 - ease(clamp((t - g) / 0.6)))); glow(ctx, 320, 890, 280, '#ffe39a', 0.55 * ease(clamp((t - g) / 0.6))); ctx.set_operator(cairo.OPERATOR_OVER)
    face_a_face(ctx, t, talk_j=talk_at(t, g, LE('n09', 'P08')), tend=0.5 * (0.5 + 0.5 * math.sin(t * 3)), pose='hand' if t > g else 'rest')
    if t > g: burst(ctx, 320, 760, (t - g) / 0.8, 170)
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.3)

# P09 le nouveau nom : Israël
def shot_P09(ctx, t, d):
    ciel(ctx, t, night=0.3, dawn=0.75)
    rive(ctx, t, 0.3)
    k_ = AT('n10', 'P09', 0.34)
    a = ease(clamp((t - k_) / 0.8))
    if a > 0:
        gold_light(ctx, 0.7 * a, cx=320, cy=-200, t=t)
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 320, 850, 320, '#ffd36b', 0.6 * a); ctx.set_operator(cairo.OPERATOR_OVER)
        for k in range(12):
            an = k * PI / 6 + t * 0.9
            star(ctx, 320 + math.cos(an) * 230, 880 + math.sin(an) * 250, 16 * a, t, ph=k)
    face_a_face(ctx, t, emotion='surprise' if t < k_ + 3.0 else 'joie', tend=0.9, look=(0.3, -0.5) if a > 0.5 else (0.7, -0.1), pose='open' if t > k_ else 'rest')
    burst(ctx, 320, 700, (t - k_) / 0.9, 300)
    w_ = AT('n10', 'P09', 0.86)
    if t > w_: burst(ctx, 320, 700, (t - w_) / 0.9, 260); sparkles(ctx, t, w_, n=30, seed=91, region=(100, 380, 980, 1000))
    ground_cover(ctx, 1225, t, 'grass', dusk=1.0, night=0.25)

# P10 « Pourquoi demandes-tu mon nom ? » ; il le bénit
def shot_P10(ctx, t, d):
    ciel(ctx, t, night=0.18, dawn=0.85)
    rive(ctx, t, 0.15)
    b = AT('n11', 'P10', 0.76)
    u = ease(clamp((t - b) / 0.7))
    if u > 0:
        gold_light(ctx, 0.6 * u, cx=320, cy=-220, t=t)
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 320, 840, 300, '#fff0c0', 0.7 * u); ctx.set_operator(cairo.OPERATOR_OVER)
    face_a_face(ctx, t, talk_j=talk_at(t, 0.3, AT('n11', 'P10', 0.28)), emotion='joie' if u > 0 else 'surprise', tend=0.2 + 1.05 * u, look=(0.6, 0.4) if u > 0 else (0.7, -0.1), pose='rest', jy=870 + 40 * u)
    gold_motes(ctx, t, 0.9 * u, n=26, seed=101, region=(150, 300, 520, 1000), up=False)
    ground_cover(ctx, 1225, t, 'grass', dusk=0.9, night=0.1)

# P11 Péniel : face à face
def shot_P11(ctx, t, d):
    ciel(ctx, t, night=0.05, dawn=1.0)
    sun(ctx, 790, 930 - 190 * ease(clamp(t / d)), 90, t)
    canaan_front(ctx, t)
    rive(ctx, t, 0.0)
    a = ease(clamp((t - AT('n12', 'P11', 0.45)) / 0.9))
    gold_light(ctx, 0.35 + 0.3 * a, cx=540, cy=-260, t=t)
    draw_jacob(ctx, 470, 860, 0.62, t, age='adulte', facing=1, emotion='joie' if a > 0.5 else 'surprise', look=(0.4, -0.7), pose=blend_pose('rest', 'open', clamp((t - AT('n12', 'P11', 0.6)) / 0.9)), talk=talk_at(t, AT('n12', 'P11', 0.4), LE('n12', 'P11')), ph=1.9)
    sparkles(ctx, t, AT('n12', 'P11', 0.45), n=20, seed=111, region=(180, 420, 900, 900), decay=0.12)
    ground_cover(ctx, 1225, t, 'grass', dusk=0.6)

def canaan_front(ctx, t):
    """Une colline devant le soleil levant."""
    ctx.move_to(-20, 990); ctx.curve_to(260, 900, 520, 1000, 760, 950); ctx.curve_to(900, 920, 1020, 960, W + 20, 940)
    ctx.line_to(W + 20, 1240); ctx.line_to(-20, 1240); ctx.close_path()
    ctx.set_source(lg(0, 900, 0, 1200, [(0, '#8aa85c', 1), (1, '#5c7a3c', 1)])); ctx.fill()

# P12 le soleil se lève, Jacob boite
def shot_P12(ctx, t, d):
    cam = 220 * t / d
    canaan_bg(ctx, t, cam=cam, olives=True, dusk=0.35 - 0.3 * clamp(t / d))
    sun(ctx, 860, 640 - 300 * ease(clamp(t / (d * 0.8))), 84, t)
    step = max(0.0, math.sin(t * 4.2))
    x = 250 + 300 * t / d
    draw_jacob(ctx, x, 855 + 38 * step, 0.58, t, age='adulte', facing=1, emotion='joie', look=(0.7, -0.2), pose=(-0.16, 0.12, 0.75, 0.35), tilt=0.07 * step, ph=1.9)
    staff(ctx, x + 108, 1030, 1.0, 0.1 - 0.12 * step)
    for k in range(3):
        butterfly(ctx, 180 + 320 * k + 50 * math.sin(t * 1.4 + k), 520 + 40 * math.sin(t * 2 + k * 2), t, col=['#ffd23f', '#9ad0ff', '#ff8fa3'][k], s=0.9, ph=k)
    ground_cover(ctx, 1230, t, 'grass', dusk=0.1)

# P13 quiz gratuit
def shot_P13(ctx, t, d):
    quiz_shot(ctx, t, d, 'P13', 'n14', lambda c, tt: camp_bg(c, tt, dusk=0.6, sun_hi=False, lit=0.6),
              hero=lambda c, tt, pose: draw_jacob(c, 140, 900, 0.32, tt, age='adulte', facing=1, emotion='joie', pose=pose, look=(0.6, -0.1), ph=1.9))

# P14 abonne-toi ; et toi ?
def shot_P14(ctx, t, d):
    ans = MK('answer', 'P14')
    canaan_bg(ctx, t, cam=220, olives=True, dusk=0.55)
    sun(ctx, 830, 620, 80, t)
    draw_jacob(ctx, 420, 860, 0.58, t, age='adulte', facing=1, emotion='joie', look=(0.5, -0.3), pose='down' if t < ans else blend_pose('down', 'open', clamp((t - ans) / 0.8)), ph=1.9)
    staff(ctx, 528, 1035, 1.0, 0.1)
    if t > ans: sparkles(ctx, t, ans, n=22, seed=9, region=(200, 300, 880, 900))
    for k in range(3):
        t0 = 0.8 + 2.0 * k
        if t > t0: burst(ctx, 200 + 340 * k, 420 + 60 * (k % 2), (t - t0) / 0.8, 60)
    ground_cover(ctx, 1235, t, 'grass', dusk=0.55)

SHOT_FN = {n: globals()['shot_' + n] for n in ['P%02d' % i for i in range(1, 15)]}
