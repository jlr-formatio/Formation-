"""Épisode 25 — Genèse 37.23-28 : plans dessinés (P01..P09). Joseph est vendu par ses frères. Aucun texte dans les dessins, aucun zoom, pudeur (Joseph garde un vêtement de dessous)."""
from scenes import *
from characters import draw_joseph, draw_frere, draw_ismaelite, draw_chameau

POSE_TEND = (-0.16, 0.12, 1.45, 0.12)     # bras droit tendu vers l'avant

def champ(ctx, t, cam=0.0, dusk=0.0, night=0.0):
    canaan_bg(ctx, t, cam=cam, dusk=dusk, night=night, olives=True)

def piece(ctx, x, y, r, t=0.0, a=1.0, spin=0.0):
    """Pièce d'argent (un sicle) : disque argenté, rebord, éclat ; spin : tourne sur elle-même."""
    ctx.save(); ctx.translate(x, y); ctx.scale(max(0.18, abs(math.cos(spin))), 1.0)
    ctx.set_source(rg(-r * 0.3, -r * 0.3, r * 0.1, r * 1.25, [(0, '#ffffff', a), (0.5, '#d6dbe2', a), (1, '#8d96a3', a)]))
    ctx.arc(0, 0, r, 0, 2 * PI); ctx.fill_preserve(); ctx.set_source_rgba(*hx('#5d6673', 0.9 * a)); ctx.set_line_width(max(2.0, r * 0.12)); ctx.stroke()
    ctx.set_source_rgba(*hx('#aeb6c2', 0.9 * a)); ctx.arc(0, 0, r * 0.62, 0, 2 * PI); ctx.set_line_width(max(1.5, r * 0.08)); ctx.stroke()
    g = (math.sin(t * 5 + x * 0.05) + 1) / 2
    ctx.set_source_rgba(1, 1, 1, 0.6 * g * a); ellipse_path(ctx, -r * 0.35, -r * 0.4, r * 0.3, r * 0.12, -0.6); ctx.fill()
    ctx.restore()

def pile(ctx, x, y, n, r=34, step=9):
    """Pile de n pièces vues de côté ; (x, y) = le dessous."""
    for j in range(n):
        yy = y - j * step
        ellipse_path(ctx, x, yy, r, r * 0.3); ctx.set_source(lg(x - r, yy, x + r, yy, [(0, '#8d96a3', 1), (0.45, '#f4f6f9', 1), (1, '#9aa3b0', 1)])); ctx.fill_preserve()
        ctx.set_source_rgba(*hx('#5d6673', 0.8)); ctx.set_line_width(2.5); ctx.stroke()

def tunique_obj(ctx, x, y, s, t, ang=0.0, a=1.0):
    """La tunique de plusieurs couleurs, tenue en l'air (six bandes de couleur) ; (x, y) = le col."""
    cols = ['#d9433a', '#f08a24', '#f6c43a', '#4aa85a', '#3f8ad6', '#7a5ac0']
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang + 0.06 * math.sin(t * 7)); ctx.scale(s, s)
    def shape():
        ctx.move_to(-60, 0); ctx.curve_to(-20, 26, 20, 26, 60, 0); ctx.line_to(190, 34); ctx.line_to(170, 118); ctx.line_to(112, 96)
        ctx.line_to(106, 330); ctx.curve_to(40, 352, -40, 352, -106, 330); ctx.line_to(-112, 96); ctx.line_to(-170, 118); ctx.line_to(-190, 34); ctx.close_path()
    ctx.save(); shape(); ctx.clip()
    for i, c in enumerate(cols): ctx.rectangle(-200, i * 60, 400, 62); ctx.set_source_rgba(*hx(c, a)); ctx.fill()
    ctx.restore()
    shape(); ctx.set_source_rgba(*hx(INKB, 0.55 * a)); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()

def citerne_scene(ctx, t, fall_u, gy=640):
    """Coupe de terre : la citerne (col étroit, chambre large et sèche) sous un sol d'herbe. Rien dans les dessins qui soit du texte."""
    canaan_bg(ctx, t, cam=0.0, dusk=0.2, gy=gy, cl=0.5, olives=True)
    # terre
    ctx.set_source(lg(0, gy, 0, H, [(0, '#8a5d3a', 1), (1, '#4a2f1e', 1)])); ctx.rectangle(-20, gy, W + 40, H - gy + 20); ctx.fill()
    # strates
    ctx.set_source_rgba(*hx('#6a4328', 0.5)); ctx.set_line_width(5)
    for k in range(6):
        yy = gy + 90 + k * 110; ctx.move_to(-20, yy); ctx.curve_to(260, yy + 14, 700, yy - 14, W + 20, yy + 6); ctx.stroke()
    # chambre de la citerne
    ctx.move_to(450, gy - 2); ctx.line_to(630, gy - 2); ctx.curve_to(634, gy + 120, 850, gy + 150, 850, gy + 400)
    ctx.curve_to(850, gy + 540, 700, gy + 590, 540, gy + 590); ctx.curve_to(380, gy + 590, 230, gy + 540, 230, gy + 400)
    ctx.curve_to(230, gy + 150, 446, gy + 120, 450, gy - 2); ctx.close_path()
    ctx.set_source(lg(0, gy, 0, gy + 590, [(0, '#3a2a22', 1), (0.5, '#2a1d17', 1), (1, '#4a3526', 1)])); ctx.fill_preserve()
    ctx.set_source_rgba(*hx('#1a100c', 0.8)); ctx.set_line_width(8); ctx.stroke()
    # sol sec et craquelé (la citerne est vide)
    ctx.save(); ctx.rectangle(0, gy + 440, W, 200); ctx.clip()
    ctx.set_source_rgba(*hx('#7a5a3a', 0.9)); ellipse_path(ctx, 540, gy + 585, 330, 70); ctx.fill()
    ctx.set_source_rgba(*hx('#3a281a', 0.9)); ctx.set_line_width(4)
    for (x0, y0, x1, y1) in ((380, 1140, 470, 1180), (470, 1180, 520, 1140), (520, 1140, 620, 1190), (620, 1190, 700, 1150), (700, 1150, 760, 1175), (440, 1200, 400, 1230), (610, 1190, 640, 1235)):
        ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
    ctx.restore()
    # poussière en suspension
    for k in range(14):
        px = 300 + (k * 97) % 480 + 12 * math.sin(t * 1.3 + k); py = gy + 150 + ((k * 61 + t * 14) % 380)
        ctx.set_source_rgba(1, 0.9, 0.7, 0.18); ctx.arc(px, py, 3 + k % 3, 0, 2 * PI); ctx.fill()
    # herbe au bord + pierres de la margelle
    ctx.set_source(lg(0, gy - 14, 0, gy + 26, [(0, '#6cc066', 1), (1, '#3f8a40', 1)]))
    ctx.move_to(-20, gy + 26); ctx.line_to(-20, gy - 10); ctx.line_to(446, gy - 10); ctx.line_to(446, gy + 22); ctx.close_path(); ctx.fill()
    ctx.move_to(634, gy + 22); ctx.line_to(634, gy - 10); ctx.line_to(W + 20, gy - 10); ctx.line_to(W + 20, gy + 26); ctx.close_path(); ctx.fill()
    rock(ctx, 440, gy - 8, 34, 20); rock(ctx, 640, gy - 8, 34, 20)

# P01 accroche : « Vendu par ses propres frères ! »
def shot_P01(ctx, t, d):
    champ(ctx, t, cam=40 * t / d, dusk=0.05)
    sun(ctx, 890, 250, 64, t)
    j = bump(t, 0.9, 0.45)
    draw_joseph(ctx, 290, 880 - 26 * j, 0.58, t, facing=1, emotion='surprise' if t < 0.9 else 'peur', look=(0.8, 0.0), pose='open' if t > 0.9 else 'down', ph=0.7)
    draw_frere(ctx, 2, 800, 890, 0.56, t, facing=-1, emotion='calme', ph=1.3, pose=POSE_TEND, look=(-0.7, 0.0))
    hxx, hyy = main_pos(800, 890, 0.56, t, POSE_TEND, facing=-1, right=True, ph=1.3)
    n_in = 0
    for k in range(20):
        t0 = 0.15 + 0.065 * k; u = (t - t0) / 0.34
        if u >= 1: n_in += 1
        elif u > 0:
            piece(ctx, hxx + 10 * math.sin(k * 2.3), lerp(hyy - 420, hyy - 20 - n_in * 9, u * u), 24, t, spin=u * 9 + k)
    pile(ctx, hxx, hyy - 12, n_in)
    if n_in >= 20: burst(ctx, hxx, hyy - 120, (t - 1.6) / 0.7, 130); sparkles(ctx, t, 1.5, n=14, seed=25, region=(600, 560, 960, 900))
    ground_cover(ctx, 1230, t, 'grass', dusk=0.05)

# P02 ses frères le dépouillent de sa tunique de plusieurs couleurs
def shot_P02(ctx, t, d):
    champ(ctx, t, dusk=0.12)
    sun(ctx, 890, 250, 62, t)
    k_ = AT('n02', 'P02', 0.52)
    off = t > k_ + 0.1
    pull = bump(t, k_ - 0.5, 0.6)
    for (kk, x, fc, emo) in ((0, 120, 1, 'colere'), (3, 960, -1, 'colere')):
        draw_frere(ctx, kk, x, 900, 0.44, t, facing=fc, emotion=emo, ph=1.1 * kk, pose='down', look=(0.7, 0.0))
    draw_frere(ctx, 1, 300, 880, 0.52, t, facing=1, emotion='colere' if t < k_ + 0.6 else 'calme', ph=2.2, pose=(-0.16, 0.12, 2.35, 0.25) if off else POSE_TEND, look=(0.8, 0.0))
    draw_joseph(ctx, 620 + 10 * math.sin(t * 20) * pull, 890, 0.58, t, facing=-1, emotion='peur', look=(-0.7, 0.0), pose='open', ph=0.7, tunique=not off)
    hxx, hyy = main_pos(300, 880, 0.52, t, (-0.16, 0.12, 2.35, 0.25), facing=1, right=True, ph=2.2)
    if off:
        u = clamp((t - k_ - 0.1) / 0.5)
        tunique_obj(ctx, lerp(640, hxx + 10, ease(u)), lerp(1000, hyy - 30, ease(u)) - 150 * math.sin(ease(u) * PI), 0.46 - 0.04 * u, t, ang=-0.4 + 0.5 * u)
        burst(ctx, 620, 860, (t - k_ - 0.1) / 0.7, 190)
    ground_cover(ctx, 1230, t, 'grass', dusk=0.12)

# P03 jeté dans une citerne vide
def shot_P03(ctx, t, d):
    fu = clamp(t / 0.9)
    citerne_scene(ctx, t, fu)
    land = 0.9
    yj = lerp(420, 1020, fu * fu) if t < land else 1020 - 10 * bump(t, land, 0.35)
    # frères penchés au bord, derrière la terre : dessinés avant la coupe ?  -> dessinés ici, la terre les cache jusqu'à la taille
    for (kk, x, fc, ph_) in ((0, 250, 1, 0.5), (3, 830, -1, 1.7), (2, 120, 1, 2.6), (5, 960, -1, 3.1)):
        pass
    draw_joseph(ctx, 540, yj, 0.5, t, facing=1, emotion='peur' if t < land + 1.4 else 'triste', look=(0.0, -0.8), pose='open' if t < land else 'down', ph=0.7, tunique=False)
    # brothers peek over the rim (after the earth so they show above the ground line, bodies cut by the grass strip)
    for (kk, x, fc, ph_) in ((0, 270, 1, 0.5), (3, 810, -1, 1.7)):
        draw_frere(ctx, kk, x, 470, 0.4, t, facing=fc, emotion='calme', ph=ph_, pose='down', look=(0.55 * fc, 0.8))
    ground_cover_strip(ctx, 640, t)
    if t >= land: dirt_burst(ctx, 540, 1090, clamp((t - land) / 0.7), 0.9)

def ground_cover_strip(ctx, gy, t):
    """Bande de terre et d'herbe au bord de la citerne qui cache le bas des frères (laisse l'ouverture libre)."""
    ctx.set_source(lg(0, gy, 0, gy + 70, [(0, '#8a5d3a', 1), (1, '#6a4328', 1)]))
    ctx.rectangle(-20, gy + 8, 470, 180); ctx.fill(); ctx.rectangle(630, gy + 8, W - 610, 180); ctx.fill()
    ctx.set_source(lg(0, gy - 14, 0, gy + 26, [(0, '#6cc066', 1), (1, '#3f8a40', 1)]))
    ctx.move_to(-20, gy + 26); ctx.line_to(-20, gy - 10); ctx.line_to(446, gy - 10); ctx.line_to(446, gy + 22); ctx.close_path(); ctx.fill()
    ctx.move_to(634, gy + 22); ctx.line_to(634, gy - 10); ctx.line_to(W + 20, gy - 10); ctx.line_to(W + 20, gy + 26); ctx.close_path(); ctx.fill()
    rock(ctx, 440, gy - 8, 34, 20); rock(ctx, 640, gy - 8, 34, 20)

# P04 ils s'assoient pour manger ; une caravane d'Ismaélites passe
def shot_P04(ctx, t, d):
    champ(ctx, t, cam=60 * t / d, dusk=0.2)
    sun(ctx, 160, 260, 60, t)
    k_ = AT('n04', 'P04', 0.58)
    ground_cover(ctx, 985, t, 'dune', dusk=0.2)      # petite dune : les chameaux marchent derrière
    sx = lerp(1250, 40, clamp(t / (d + 1.2)))
    for i in range(3):
        cx = sx + 330 * i
        draw_chameau(ctx, cx, 960, 0.4, t, facing=-1, ph=0.8 * i, walk=1.0, charge=True)
        dust_trail(ctx, cx + 100, 962, 1.2, -1, t)
    draw_ismaelite(ctx, sx - 210, 790, 0.28, t, facing=-1, emotion='calme', ph=0.4, look=(-0.7, 0.0))
    up = t > k_
    for (kk, x, fc, ph_) in ((0, 140, 1, 0.2), (1, 330, 1, 1.1), (4, 820, -1, 2.0), (3, 990, -1, 2.9)):
        draw_frere(ctx, kk, x, 1010, 0.46, t, facing=fc, emotion='surprise' if up else 'calme', ph=ph_, pose='hand' if (up and kk in (1, 4)) else 'rest', look=(0.5 * fc, -0.7 if up else 0.4))
    mat_meal(ctx, 560, 1175, t, u=clamp(t / 0.8))
    if up: burst(ctx, 330, 850, (t - k_) / 0.6, 90); burst(ctx, 820, 850, (t - k_ - 0.15) / 0.6, 90)
    ground_cover(ctx, 1235, t, 'grass', cam=0.0, dusk=0.2)

# P05 Juda propose de le vendre
def shot_P05(ctx, t, d):
    champ(ctx, t, dusk=0.3)
    g = AT('n05', 'P05', 0.2); e = LE('n05', 'P05') - 0.15
    draw_frere(ctx, 0, 140, 930, 0.46, t, facing=1, emotion='surprise', ph=0.3, pose='down', look=(0.8, 0.0))
    draw_frere(ctx, 3, 950, 930, 0.46, t, facing=-1, emotion='surprise' if t < AT('n05', 'P05', 0.6) else 'calme', ph=1.9, pose='down', look=(-0.8, 0.0))
    draw_frere(ctx, 1, 540, 870, 0.72, t, facing=1, emotion='calme', ph=0.9, pose='open' if g < t < e else 'hand', look=(0.15 * math.sin(t * 1.5), 0.0), talk=talk_at(t, g, e))
    b = back(clamp((t - AT('n05', 'P05', 0.42)) / 0.5))
    if b > 0:     # bulle : des pièces d'argent
        ctx.save(); ctx.translate(540, 470); ctx.scale(b, b)
        ctx.set_source_rgba(1, 0.98, 0.92, 0.96); ellipse_path(ctx, 0, 0, 170, 120); ctx.fill(); ctx.arc(-30, 150, 26, 0, 2 * PI); ctx.fill(); ctx.arc(-12, 200, 15, 0, 2 * PI); ctx.fill()
        pile(ctx, -50, 50, 6, r=44, step=14); pile(ctx, 55, 60, 9, r=44, step=14)
        ctx.restore()
    ground_cover(ctx, 1235, t, 'grass', dusk=0.3)

# P06 vendu pour vingt sicles d'argent
def shot_P06(ctx, t, d):
    champ(ctx, t, dusk=0.35)
    t1 = AT('n06', 'P06', 0.12)
    draw_ismaelite(ctx, 830, 890, 0.6, t, facing=-1, emotion='calme', ph=0.5, pose=POSE_TEND, look=(-0.6, 0.1))
    draw_frere(ctx, 1, 240, 890, 0.6, t, facing=1, emotion='calme', ph=0.9, pose=POSE_TEND, look=(0.6, 0.1))
    draw_joseph(ctx, 540, 1000, 0.46, t, facing=1 if (t % 4) < 2 else -1, emotion='triste', look=(0.0, 0.5), pose='down', ph=0.7, tunique=False)
    ax, ay = main_pos(830, 890, 0.6, t, POSE_TEND, facing=-1, right=True, ph=0.5)
    bx, by = main_pos(240, 890, 0.6, t, POSE_TEND, facing=1, right=True, ph=0.9)
    n_in = 0
    for k in range(20):
        t0 = t1 + 0.09 * k; u = (t - t0) / 0.38
        if u >= 1: n_in += 1
        elif u > 0:
            px = lerp(ax, bx, u); py = lerp(ay, by, u) - 190 * math.sin(u * PI)
            piece(ctx, px, py, 22, t, spin=u * 7 + k)
        if u >= 1 and u < 1.3 and k % 5 == 4: burst(ctx, bx, by - 40, (u - 1) / 0.3, 70)
    pile(ctx, bx, by - 10, n_in, r=30, step=8)
    ground_cover(ctx, 1235, t, 'grass', dusk=0.35)

# P07 les Ismaélites emmènent Joseph en Égypte
def shot_P07(ctx, t, d):
    cam = 220 * t / d
    champ(ctx, t, cam=cam, dusk=0.5)
    u = clamp(t / max(d, 0.1))
    # pyramides à l'horizon (Égypte), qui apparaissent peu à peu
    a = ease(clamp((t - 0.4) / 1.5))
    for (x, w, h) in ((800, 400, 270), (1010, 260, 170)):
        xx = x - cam * 0.15
        ctx.move_to(xx - w / 2, 1000); ctx.line_to(xx, 1000 - h); ctx.line_to(xx + w / 2, 1000); ctx.close_path()
        ctx.set_source_rgba(*hx('#d7a96a', 0.75 * a)); ctx.fill()
        ctx.move_to(xx, 1000 - h); ctx.line_to(xx + w / 2, 1000); ctx.line_to(xx + w * 0.1, 1000); ctx.close_path(); ctx.set_source_rgba(*hx('#b4814a', 0.75 * a)); ctx.fill()
    sun(ctx, 190, 330, 58, t)
    ground_cover(ctx, 985, t, 'dune', dusk=0.5)
    bx = lerp(130, 620, ease(u))
    for i in range(3):
        cx = bx + 70 + 300 * i
        draw_chameau(ctx, cx, 960, 0.4, t, facing=1, ph=0.8 * i, walk=1.0, charge=True)
        dust_trail(ctx, cx - 110, 962, 1.2, 1, t)
    draw_ismaelite(ctx, bx + 880 - 300, 800, 0.28, t, facing=1, emotion='calme', ph=0.4, look=(0.7, 0.0))
    # les frères, petits, sur la colline derrière (tournés vers la caravane) — ils restent
    for (kk, x) in ((0, 60), (3, 150), (2, 240)):
        draw_frere(ctx, kk, x - cam * 0.5, 850, 0.17, t, facing=1, emotion='triste', ph=kk, pose='rest', look=(0.8, 0.0))
    draw_joseph(ctx, bx + 330, 960 - abs(math.sin(t * 5.5)) * 8, 0.46, t, facing=1, emotion='triste', look=(-0.8, 0.2) if (t % 3.2) < 1.6 else (0.7, 0.0), pose='down', ph=0.7, tunique=False)
    ground_cover(ctx, 1235, t, 'dune', dusk=0.5)

# P08 quiz gratuit
def shot_P08(ctx, t, d):
    quiz_shot(ctx, t, d, 'P08', 'n07', lambda c, tt: camp_bg(c, tt, dusk=0.6, sun_hi=False, lit=0.6),
              hero=lambda c, tt, pose: draw_joseph(c, 140, 900, 0.32, tt, facing=1, emotion='joie', pose=pose, look=(0.6, -0.1), ph=0.7, tunique=False))

# P09 abonne-toi ; et toi ?
def shot_P09(ctx, t, d):
    ans = MK('answer', 'P09')
    champ(ctx, t, cam=220, dusk=0.55)
    sun(ctx, 850, 640, 76, t)
    draw_joseph(ctx, 450, 860, 0.58, t, facing=1, emotion='joie' if t > ans else 'calme', look=(0.4, -0.3), pose='down' if t < ans else blend_pose('down', 'open', clamp((t - ans) / 0.8)), ph=0.7, tunique=False)
    if t > ans: sparkles(ctx, t, ans, n=22, seed=9, region=(200, 300, 880, 900))
    for k in range(3):
        t0 = 0.8 + 2.0 * k
        if t > t0: burst(ctx, 200 + 340 * k, 420 + 60 * (k % 2), (t - t0) / 0.8, 60)
    ground_cover(ctx, 1235, t, 'grass', dusk=0.55)

SHOT_FN = {n: globals()['shot_' + n] for n in ['P%02d' % i for i in range(1, 10)]}
