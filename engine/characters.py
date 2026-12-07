"""Personnages récurrents (animaux dès l'épisode 2, humains dès l'épisode 3). Voir PRODUCTION.md § 3.
Chaque personnage = une fonction draw_<nom>(ctx, x, y, s, t, ...) avec une fiche couleurs en docstring.
Créer la fonction à la première apparition, puis la réutiliser telle quelle (même dessin, mêmes couleurs).
Importer depuis shots.py : `from characters import *`.

Style « viral » commun : grands yeux brillants (deux reflets), clignements, sourcils mobiles, joues rosées,
contour léger, formes rondes, mouvement permanent (nage, battement d'ailes, respiration). Aucun zoom :
le personnage se déplace dans le cadre, la caméra reste fixe ou panote lentement.
Émotions : 'joie', 'calme', 'surprise', 'triste', 'peur'. talk (0..1) n'ouvre la bouche que pour une parole citée.
"""
from core import *

INK = '#24170f'          # contour léger (alpha 0.35)
IRIS = '#1b1f3b'

def shade(c, k):
    """Assombrit (k > 0) ou éclaircit (k < 0) une couleur hexadécimale."""
    r, g, b = mixc(c, '#000000', k) if k >= 0 else mixc(c, '#ffffff', -k)
    return '#%02x%02x%02x' % (int(r * 255), int(g * 255), int(b * 255))

# ---------------------------------------------------------------- briques communes
def openness(t, ph=0.0, period=3.3):
    """1 = œil ouvert, 0 = fermé. Un clignement de 0,18 s toutes les ~3,3 s (décalé par ph)."""
    b = (t + ph * period) % period
    return abs(b - 0.09) / 0.09 if b < 0.18 else 1.0

def eye(ctx, x, y, r, t, ph=0.0, look=(0.25, 0.0), emotion='joie', blink=True):
    """Grand œil de dessin animé : blanc, iris profond, deux reflets. Se ferme pour cligner."""
    o = openness(t, ph) if blink else 1.0
    if emotion == 'surprise': r *= 1.1
    if o < 0.22:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(r * 0.2); ctx.set_source_rgba(*hx(IRIS))
        ctx.move_to(x - r * 0.8, y); ctx.curve_to(x - r * 0.3, y + r * 0.32, x + r * 0.3, y + r * 0.32, x + r * 0.8, y); ctx.stroke()
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(1, o)
    ctx.set_source_rgba(1, 1, 1, 1); ellipse_path(ctx, 0, 0, r * 0.9, r); ctx.fill_preserve()
    ctx.set_line_width(r * 0.08); ctx.set_source_rgba(*hx(INK, 0.45)); ctx.stroke()
    ix, iy = look[0] * r * 0.32, look[1] * r * 0.32 + r * 0.06
    ir = r * (0.5 if emotion == 'surprise' else 0.64)
    ctx.set_source(rg(ix, iy - ir * 0.3, 0, ir, [(0, '#3d4a8a', 1), (0.7, IRIS, 1), (1, '#0d0f22', 1)])); ctx.arc(ix, iy, ir, 0, 2 * PI); ctx.fill()
    ctx.set_source_rgba(0.02, 0.02, 0.06, 1); ctx.arc(ix, iy, ir * 0.55, 0, 2 * PI); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.97); ctx.arc(ix - ir * 0.34, iy - ir * 0.38, ir * 0.32, 0, 2 * PI); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.85); ctx.arc(ix + ir * 0.32, iy + ir * 0.3, ir * 0.14, 0, 2 * PI); ctx.fill()
    ctx.restore()

def brow(ctx, x, y, w, emotion, side=1, col=IRIS):
    """Sourcil mobile (side = +1 : le personnage regarde vers la droite)."""
    tilt = {'joie': -0.12, 'calme': 0.0, 'surprise': -0.05, 'triste': 0.35, 'peur': 0.3}.get(emotion, 0)
    dy = {'surprise': -w * 0.35, 'peur': -w * 0.2}.get(emotion, 0)
    ctx.save(); ctx.translate(x, y + dy); ctx.rotate(tilt * side)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(w * 0.22); ctx.set_source_rgba(*hx(col, 0.9))
    ctx.move_to(-w / 2, w * 0.06); ctx.curve_to(-w / 4, -w * 0.12, w / 4, -w * 0.12, w / 2, w * 0.06); ctx.stroke()
    ctx.restore()

def blush(ctx, x, y, r, a=0.5):
    ctx.set_source(rg(x, y, 0, r, [(0, '#ff7f9a', a), (1, '#ff7f9a', 0)])); ellipse_path(ctx, x, y, r, r * 0.62); ctx.fill()

def mouth(ctx, x, y, w, emotion, talk=0.0, col='#5a2a22'):
    """Bouche : sourire, petit « o » de surprise, moue triste. talk (0..1) l'ouvre (seulement pour une parole citée)."""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if emotion in ('surprise', 'peur') or talk > 0.05:
        h = w * (0.45 if emotion in ('surprise', 'peur') else 0.15 + 0.4 * talk)
        ctx.set_source_rgba(*hx(col)); ellipse_path(ctx, x, y + h * 0.3, w * 0.28, h); ctx.fill()
        ctx.set_source_rgba(*hx('#e86a7a')); ellipse_path(ctx, x, y + h * 0.75, w * 0.18, h * 0.35); ctx.fill()
        return
    ctx.set_line_width(w * 0.13); ctx.set_source_rgba(*hx(col))
    if emotion == 'triste':
        ctx.arc(x, y + w * 0.45, w * 0.4, 1.2 * PI, 1.8 * PI); ctx.stroke()
    else:
        k = 0.55 if emotion == 'joie' else 0.35
        ctx.move_to(x - w / 2, y); ctx.curve_to(x - w / 4, y + w * k, x + w / 4, y + w * k, x + w / 2, y); ctx.stroke()

def bubbles(ctx, x0, y0, t, n=6, seed=1, spread=60, rise=90, a=0.6):
    """Bulles qui montent depuis (x0, y0)."""
    v = seeded(n * 3, seed)
    for i in range(n):
        u = (t * (0.35 + 0.3 * v[i * 3]) + v[i * 3 + 1]) % 1.0
        x = x0 + (v[i * 3 + 2] - 0.5) * spread + math.sin(t * 2 + i) * 8
        y = y0 - u * rise * 4
        r = 5 + 9 * v[i * 3]
        ctx.set_line_width(2.5); ctx.set_source_rgba(0.85, 0.97, 1, a * (1 - u)); ctx.arc(x, y, r, 0, 2 * PI); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, a * 0.8 * (1 - u)); ctx.arc(x - r * 0.35, y - r * 0.35, r * 0.25, 0, 2 * PI); ctx.fill()

def _outline(ctx, w):
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_width(w); ctx.set_source_rgba(*hx(INK, 0.35)); ctx.stroke()

# ---------------------------------------------------------------- jour 5 : poissons
FISH_COLORS = {   # corps, ventre, nageoires, rayures
    'corail': ('#f7a24f', '#ffd79a', '#e8743b', '#fff3dc'),
    'lagon':  ('#4fb6e8', '#c4ecfb', '#2e86c1', '#eafaff'),
    'rose':   ('#f47c8c', '#ffd0d6', '#d8566b', '#fff0f2'),
    'citron': ('#f6c453', '#fff0b8', '#e0a12a', '#fffbe8'),
}

def draw_poisson(ctx, x, y, s, t, col='corail', facing=1, emotion='joie', ph=0.0, blink=True, talk=0.0):
    """Petit poisson rond (Genèse 1.20-21).
    Fiche : corps arrondi (corail #F7A24F / lagon #4FB6E8 / rose #F47C8C / citron #F6C453), ventre clair,
    deux rayures crème, nageoires plus foncées, grand œil bleu nuit à deux reflets, sourcil, joue rosée,
    petit sourire. Mouvement : queue qui frétille, nageoires qui battent, léger roulis.
    Taille : ~250*s px de long (centre du corps en x, y)."""
    body, belly, fin, stripe = FISH_COLORS[col]
    ctx.save(); ctx.translate(x, y); ctx.scale(facing * s, s); ctx.rotate(math.sin(t * 2.2 + ph * 6) * 0.05)
    wag = math.sin(t * 8 + ph * 6) * 0.32
    # queue
    ctx.save(); ctx.translate(-82, 0); ctx.rotate(wag)
    ctx.move_to(4, 0); ctx.curve_to(-30, -18, -52, -58, -66, -54); ctx.curve_to(-52, -20, -52, 20, -66, 54); ctx.curve_to(-52, 58, -30, 18, 4, 0)
    ctx.set_source_rgba(*hx(fin)); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.restore()
    # nageoire dorsale
    ctx.move_to(-38, -58); ctx.curve_to(-20, -112 + math.sin(t * 5 + ph) * 6, 26, -100, 34, -60); ctx.close_path()
    ctx.set_source_rgba(*hx(fin)); ctx.fill_preserve(); _outline(ctx, 3)
    # corps
    ellipse_path(ctx, 0, 0, 100, 72)
    ctx.set_source(lg(0, -72, 0, 72, [(0, shade(body, -0.08), 1), (1, shade(body, 0.12), 1)])); ctx.fill()
    ctx.save(); ellipse_path(ctx, 0, 0, 100, 72); ctx.clip()
    ctx.set_source_rgba(*hx(belly, 0.95)); ellipse_path(ctx, 14, 46, 92, 36); ctx.fill()
    for sx in (-18, -50):
        ctx.set_source_rgba(*hx(stripe, 0.85))
        ctx.move_to(sx - 7, -80); ctx.curve_to(sx + 8, -30, sx + 8, 30, sx - 7, 80); ctx.line_to(sx + 9, 80)
        ctx.curve_to(sx + 24, 30, sx + 24, -30, sx + 9, -80); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.22); ellipse_path(ctx, 20, -42, 50, 14, -0.15); ctx.fill()
    ctx.restore()
    ellipse_path(ctx, 0, 0, 100, 72); _outline(ctx, 3.5)
    # nageoire latérale
    ctx.save(); ctx.translate(-14, 26); ctx.rotate(0.5 + math.sin(t * 6 + ph * 3) * 0.35)
    ellipse_path(ctx, -16, 0, 22, 11); ctx.set_source_rgba(*hx(fin)); ctx.fill_preserve(); _outline(ctx, 2.5)
    ctx.restore()
    # visage
    eye(ctx, 48, -14, 31, t, ph=ph, look=(0.35, 0.05), emotion=emotion, blink=blink)
    brow(ctx, 50, -54, 26, emotion, col=shade(fin, 0.35))
    blush(ctx, 58, 24, 16, 0.55)
    mouth(ctx, 86, 14, 22, emotion, talk)
    ctx.restore()

# ---------------------------------------------------------------- jour 5 : grands poissons (תַּנִּינִם)
def draw_grand_poisson(ctx, x, y, s, t, facing=1, emotion='joie', ph=0.0, spout=False, blink=True):
    """Grand animal marin paisible (« les grands poissons », Genèse 1.21) — jamais un monstre effrayant.
    Fiche : dos bleu océan #2A639A → #3F86C4, ventre crème #D8EEF6 à sillons, petit œil brillant, sourcil,
    joue rosée, long sourire paisible, nageoire qui ondule, queue à deux lobes qui monte et descend.
    spout=True : jet d'eau joyeux au-dessus de la tête. Taille : ~560*s px de long (centre du corps en x, y)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(facing * s, s); ctx.rotate(math.sin(t * 0.9 + ph) * 0.03)
    up = math.sin(t * 1.6 + ph) * 0.22
    # queue
    ctx.save(); ctx.translate(-178, -6); ctx.rotate(-0.15 + up)
    ctx.move_to(10, 10); ctx.curve_to(-40, 0, -60, -10, -76, -6)
    ctx.curve_to(-120, -60, -150, -40, -168, -58); ctx.curve_to(-150, -10, -110, 10, -90, 8)
    ctx.curve_to(-110, 20, -150, 50, -164, 74); ctx.curve_to(-132, 70, -110, 46, -76, 18); ctx.curve_to(-50, 30, -10, 34, 10, 30); ctx.close_path()
    ctx.set_source_rgba(*hx('#2a639a')); ctx.fill_preserve(); _outline(ctx, 4)
    ctx.restore()
    # corps
    def body_path():
        ctx.move_to(205, 20)
        ctx.curve_to(205, -80, 90, -120, -10, -110)
        ctx.curve_to(-120, -100, -190, -50, -196, 0)
        ctx.curve_to(-190, 40, -120, 96, -10, 100)
        ctx.curve_to(110, 104, 205, 90, 205, 20); ctx.close_path()
    body_path(); ctx.set_source(lg(0, -110, 0, 100, [(0, '#2a639a', 1), (0.5, '#3f86c4', 1), (1, '#4a93cf', 1)])); ctx.fill()
    ctx.save(); body_path(); ctx.clip()
    ctx.set_source_rgba(*hx('#d8eef6')); ellipse_path(ctx, 40, 92, 190, 62); ctx.fill()
    ctx.set_line_width(3); ctx.set_source_rgba(*hx('#9fc6d8', 0.9))
    for k in range(5):
        yy = 52 + k * 11; ctx.move_to(-60 + k * 10, yy + 20); ctx.curve_to(20, yy + 6, 120, yy - 4, 190, yy - 10); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.18); ellipse_path(ctx, 30, -70, 110, 22, -0.08); ctx.fill()
    for (ox, oy, r) in [(-40, -60, 9), (-70, -40, 6), (-10, -78, 6)]:
        ctx.set_source_rgba(1, 1, 1, 0.16); ctx.arc(ox, oy, r, 0, 2 * PI); ctx.fill()
    ctx.restore()
    body_path(); _outline(ctx, 4.5)
    # nageoire
    ctx.save(); ctx.translate(30, 62); ctx.rotate(0.45 + math.sin(t * 2.2 + ph) * 0.25)
    ctx.move_to(0, 0); ctx.curve_to(-20, 30, -70, 70, -96, 66); ctx.curve_to(-70, 40, -40, 10, 0, 0)
    ctx.set_source_rgba(*hx('#2f6fa8')); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.restore()
    # visage
    eye(ctx, 118, -14, 24, t, ph=ph, look=(0.3, 0.0), emotion=emotion, blink=blink)
    brow(ctx, 120, -48, 24, emotion, col='#1d4670')
    blush(ctx, 136, 26, 20, 0.5)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(5.5); ctx.set_source_rgba(*hx('#173a5c'))
    ctx.move_to(198, 26); ctx.curve_to(176, 50, 140, 52, 112, 40); ctx.stroke()
    if spout:
        for i in range(16):
            u = (t * 0.9 + i / 16) % 1.0
            ang = -PI / 2 + (i % 8 - 3.5) * 0.13
            px = 60 + math.cos(ang) * 240 * u; py = -110 + math.sin(ang) * 240 * u + 220 * u * u
            ctx.set_source_rgba(0.93, 0.99, 1, 0.95 * (1 - u)); ctx.arc(px, py, 14 - 6 * u, 0, 2 * PI); ctx.fill()
    ctx.restore()

# ---------------------------------------------------------------- jour 5 : oiseaux
BIRD_COLORS = {   # corps, ventre, ailes, bec
    'ciel':     ('#5fb3e6', '#fff1d6', '#3d8cc4', '#f6c453'),
    'soleil':   ('#f6c453', '#fff6dc', '#e39a2d', '#f08a3c'),
    'cardinal': ('#e8604c', '#ffe2d2', '#c2413a', '#f6c453'),
    'olive':    ('#8fbf5a', '#f4f7dc', '#5f9a3c', '#f6c453'),
}

def draw_oiseau(ctx, x, y, s, t, col='ciel', facing=1, emotion='joie', ph=0.0, flying=True, blink=True, talk=0.0):
    """Oiseau tout rond (Genèse 1.20-22).
    Fiche : corps-boule (ciel #5FB3E6 / soleil #F6C453 / cardinal #E8604C / olive #8FBF5A), ventre crème,
    ailes plus foncées, huppe de deux plumes, bec doré, deux grands yeux (vue de trois-quarts), sourcil,
    joue rosée. En vol : battement d'ailes rapide et petit rebond ; posé (flying=False) : pattes orange.
    Taille : ~190*s px (centre du corps en x, y)."""
    body, belly, wing, beak = BIRD_COLORS[col]
    bob = math.sin(t * 7 + ph * 5) * 6 if flying else math.sin(t * 2 + ph) * 2
    flap = math.sin(t * 15 + ph * 7) if flying else 0.15 * math.sin(t * 1.5 + ph)
    ctx.save(); ctx.translate(x, y + bob * s); ctx.scale(facing * s, s)
    # aile arrière
    ctx.save(); ctx.translate(-8, -10); ctx.rotate(-0.9 - flap * 0.8)
    ellipse_path(ctx, -40, 0, 46, 20); ctx.set_source_rgba(*hx(shade(wing, 0.15))); ctx.fill()
    ellipse_path(ctx, -40, 0, 46, 20); _outline(ctx, 2.5)
    ctx.restore()
    # queue
    for a in (-0.35, 0, 0.35):
        ctx.save(); ctx.translate(-62, 4); ctx.rotate(PI + a * 0.8 - 0.25)
        ellipse_path(ctx, 26, 0, 28, 9); ctx.set_source_rgba(*hx(wing)); ctx.fill()
        ellipse_path(ctx, 26, 0, 28, 9); _outline(ctx, 2.2)
        ctx.restore()
    # pattes
    if not flying:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(5); ctx.set_source_rgba(*hx('#e98a3a'))
        for lx in (-10, 16):
            ctx.move_to(lx, 60); ctx.line_to(lx, 80); ctx.move_to(lx - 9, 82); ctx.line_to(lx + 9, 82); ctx.stroke()
    # huppe
    for a, l in ((-0.35, 30), (0.05, 24)):
        ctx.save(); ctx.translate(8, -62); ctx.rotate(a + math.sin(t * 3 + ph) * 0.08)
        ellipse_path(ctx, 0, -l / 2, 8, l / 2); ctx.set_source_rgba(*hx(wing)); ctx.fill()
        ellipse_path(ctx, 0, -l / 2, 8, l / 2); _outline(ctx, 2)
        ctx.restore()
    # corps
    ctx.arc(0, 0, 66, 0, 2 * PI)
    ctx.set_source(rg(-18, -24, 4, 80, [(0, shade(body, -0.08), 1), (1, shade(body, 0.14), 1)])); ctx.fill()
    ctx.save(); ctx.arc(0, 0, 66, 0, 2 * PI); ctx.clip()
    ctx.set_source_rgba(*hx(belly)); ellipse_path(ctx, 22, 34, 50, 40); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.22); ellipse_path(ctx, -10, -40, 30, 12, -0.3); ctx.fill()
    ctx.restore()
    ctx.arc(0, 0, 66, 0, 2 * PI); _outline(ctx, 3.2)
    # aile avant
    ctx.save(); ctx.translate(-10, 4); ctx.rotate(-0.25 - flap * 0.9)
    ctx.move_to(4, 0); ctx.curve_to(-10, -26, -60, -30, -74, -6); ctx.curve_to(-56, 10, -20, 20, 4, 0); ctx.close_path()
    ctx.set_source_rgba(*hx(wing)); ctx.fill_preserve(); _outline(ctx, 2.6)
    ctx.restore()
    # bec
    o = talk * 6
    ctx.move_to(56, -6); ctx.curve_to(74, -6, 88, 0, 96, 6 - o * 0.2); ctx.curve_to(84, 10, 70, 12, 56, 10); ctx.close_path()
    ctx.set_source_rgba(*hx(beak)); ctx.fill_preserve(); _outline(ctx, 2.2)
    if o > 0.5:
        ctx.move_to(58, 12); ctx.curve_to(70, 14 + o, 84, 14 + o, 92, 12); ctx.close_path(); ctx.set_source_rgba(*hx(beak)); ctx.fill()
    # yeux (trois-quarts)
    eye(ctx, 52, -22, 13, t, ph=ph, look=(0.4, 0), emotion=emotion, blink=blink)
    eye(ctx, 24, -22, 20, t, ph=ph, look=(0.4, 0), emotion=emotion, blink=blink)
    brow(ctx, 24, -48, 20, emotion, col=shade(wing, 0.35))
    blush(ctx, 26, 10, 14, 0.55)
    ctx.restore()
