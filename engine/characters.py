"""Personnages récurrents (animaux dès l'épisode 2, humains dès l'épisode 3). Voir PRODUCTION.md § 3.
Chaque personnage = une fonction draw_<nom>(ctx, x, y, s, t, ...) avec une fiche couleurs en docstring.
Créer la fonction à la première apparition, puis la réutiliser telle quelle (même dessin, mêmes couleurs).
Importer depuis shots.py : `from characters import *`.

Style « viral » commun : grands yeux brillants (deux reflets), clignements, sourcils mobiles, joues rosées,
contour léger, formes rondes, mouvement permanent (nage, battement d'ailes, respiration). Aucun zoom :
le personnage se déplace dans le cadre, la caméra reste fixe ou panote lentement.
Émotions : 'joie', 'calme', 'surprise', 'triste', 'peur', 'colere', 'repos'. talk (0..1) n'ouvre la bouche que pour une parole citée.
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

def eye(ctx, x, y, r, t, ph=0.0, look=(0.25, 0.0), emotion='joie', blink=True, iris=None, lid=1.0):
    """Grand œil de dessin animé : blanc, iris profond, deux reflets. Se ferme pour cligner.
    iris = (clair, moyen, sombre) pour changer la couleur de l'iris ; lid (0..1) ferme l'œil (sommeil, réveil)."""
    o = (openness(t, ph) if blink else 1.0) * lid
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
    c0, c1, c2 = iris or ('#3d4a8a', IRIS, '#0d0f22')
    ctx.set_source(rg(ix, iy - ir * 0.3, 0, ir, [(0, c0, 1), (0.7, c1, 1), (1, c2, 1)])); ctx.arc(ix, iy, ir, 0, 2 * PI); ctx.fill()
    ctx.set_source_rgba(0.02, 0.02, 0.06, 1); ctx.arc(ix, iy, ir * 0.55, 0, 2 * PI); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.97); ctx.arc(ix - ir * 0.34, iy - ir * 0.38, ir * 0.32, 0, 2 * PI); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.85); ctx.arc(ix + ir * 0.32, iy + ir * 0.3, ir * 0.14, 0, 2 * PI); ctx.fill()
    ctx.restore()

def brow(ctx, x, y, w, emotion, side=1, col=IRIS):
    """Sourcil mobile (side = +1 : le personnage regarde vers la droite)."""
    tilt = {'joie': -0.12, 'calme': 0.0, 'surprise': -0.05, 'triste': -0.35, 'peur': -0.3, 'colere': 0.45}.get(emotion, 0)   # > 0 : bout intérieur abaissé (colère)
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
    if emotion == 'repos':
        ctx.move_to(x - w / 3, y); ctx.curve_to(x - w / 6, y + w * 0.25, x + w / 6, y + w * 0.25, x + w / 3, y); ctx.stroke(); return
    if emotion in ('triste', 'colere'):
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
    'colombe':  ('#fbf8f1', '#ffffff', '#cfdbea', '#f2a25c'),   # la colombe de Noé (épisode 11)
    'corbeau':  ('#323654', '#5a6180', '#1e2136', '#4a4b5e'),   # le corbeau de Noé (épisode 11)
}

def _olive_leaf(ctx, x, y, u, t, ph=0.0):
    """Feuille d'olivier (Genèse 8.11). Fiche : fuseau vert-gris #9CC45E → #6F9A3C, nervure claire #D6E8A8, contour léger ; ~78 px de long à u = 1 ;
    elle tremble un peu avec le vol. Dessinée dans le repère de l'oiseau (bec en x ≈ 92)."""
    if u <= 0: return
    ctx.save(); ctx.translate(x - 10, y + 2); ctx.rotate(-0.55 + 0.12 * math.sin(t * 7 + ph * 5)); ctx.scale(u, u)
    L, Wd = 78, 17
    ctx.move_to(0, 0); ctx.curve_to(L * 0.25, -Wd * 1.25, L * 0.72, -Wd * 1.0, L, 0); ctx.curve_to(L * 0.72, Wd * 1.0, L * 0.25, Wd * 1.25, 0, 0); ctx.close_path()
    ctx.set_source(lg(0, -Wd, 0, Wd, [(0, '#9cc45e', 1), (1, '#6f9a3c', 1)])); ctx.fill_preserve(); _outline(ctx, 2.2)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(2.4); ctx.set_source_rgba(*hx('#d6e8a8', 0.9)); ctx.move_to(4, 0); ctx.line_to(L * 0.92, 0); ctx.stroke()
    ctx.restore()

def draw_oiseau(ctx, x, y, s, t, col='ciel', facing=1, emotion='joie', ph=0.0, flying=True, blink=True, talk=0.0, crest=True, leaf=0.0, beak_k=1.0):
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
    for a, l in (((-0.35, 30), (0.05, 24)) if crest else ()):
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
    if beak_k != 1.0: ctx.save(); ctx.translate(56, 2); ctx.scale(beak_k, beak_k); ctx.translate(-56, -2)
    ctx.move_to(56, -6); ctx.curve_to(74, -6, 88, 0, 96, 6 - o * 0.2); ctx.curve_to(84, 10, 70, 12, 56, 10); ctx.close_path()
    ctx.set_source_rgba(*hx(beak)); ctx.fill_preserve(); _outline(ctx, 2.2)
    if o > 0.5:
        ctx.move_to(58, 12); ctx.curve_to(70, 14 + o, 84, 14 + o, 92, 12); ctx.close_path(); ctx.set_source_rgba(*hx(beak)); ctx.fill()
    if beak_k != 1.0: ctx.restore()
    if leaf > 0: _olive_leaf(ctx, 92 * (1 + 0.3 * (beak_k - 1)), 6, leaf, t, ph)
    # yeux (trois-quarts)
    eye(ctx, 52, -22, 13, t, ph=ph, look=(0.4, 0), emotion=emotion, blink=blink)
    eye(ctx, 24, -22, 20, t, ph=ph, look=(0.4, 0), emotion=emotion, blink=blink)
    brow(ctx, 24, -48, 20, emotion, col=shade(wing, 0.35))
    blush(ctx, 26, 10, 14, 0.55)
    ctx.restore()

def draw_colombe(ctx, x, y, s, t, facing=1, emotion='joie', ph=0.0, flying=True, blink=True, talk=0.0, leaf=0.0):
    """La colombe de Noé (Genèse 8.8-12). Fiche : corps-boule blanc crème #FBF8F1, ventre blanc #FFFFFF, ailes gris-bleu clair #CFDBEA,
    bec orangé #F2A25C, pas de huppe, deux grands yeux brillants, joues rosées ; feuille d'olivier verte dans le bec quand leaf > 0 (0..1).
    Même gabarit que draw_oiseau (~190*s px)."""
    draw_oiseau(ctx, x, y, s, t, col='colombe', facing=facing, emotion=emotion, ph=ph, flying=flying, blink=blink, talk=talk, crest=False, leaf=leaf)

def draw_corbeau(ctx, x, y, s, t, facing=1, emotion='calme', ph=0.0, flying=True, blink=True, talk=0.0):
    """Le corbeau de Noé (Genèse 8.7), rond et attachant, jamais menaçant. Fiche : corps-boule bleu nuit #323654, ventre ardoise #5A6180,
    ailes bleu-noir #1E2136, gros bec gris foncé #4A4B5E (1,3 × plus long), pas de huppe, deux grands yeux brillants.
    Même gabarit que draw_oiseau (~190*s px)."""
    draw_oiseau(ctx, x, y, s, t, col='corbeau', facing=facing, emotion=emotion, ph=ph, flying=flying, blink=blink, talk=talk, crest=False, beak_k=1.3)

# ================================================================ jour 6 : animaux terrestres (épisode 3)
def _leg(ctx, x, y0, y1, w, col, swing=0.0, hoof=None):
    ctx.save(); ctx.translate(x, y0); ctx.rotate(swing)
    rr(ctx, -w / 2, 0, w, y1 - y0, w / 2); ctx.set_source_rgba(*hx(col)); ctx.fill_preserve(); _outline(ctx, 2.5)
    if hoof:
        rr(ctx, -w / 2 - 1, y1 - y0 - w * 0.55, w + 2, w * 0.6, w * 0.25); ctx.set_source_rgba(*hx(hoof)); ctx.fill()
    ctx.restore()

def draw_mouton(ctx, x, y, s, t, facing=1, emotion='joie', ph=0.0, walk=0.0, graze=0.0, blink=True, lid=1.0, lying=False):
    """Mouton tout rond (« le bétail », Genèse 1.24-25).
    Fiche : laine crème #F7F2E6 en boules (ombre #D9CFBC), visage beige rosé #F0DCC0 avec houppette de laine,
    oreilles tombantes #E2C4A0 (intérieur rose), pattes brun foncé #4A3A30, grands yeux bleu nuit, joues rosées.
    walk (0..1) : trot des pattes ; graze (0..1) : tête baissée vers l'herbe ; lying : couché (pattes cachées).
    Taille : ~260*s px de long (centre du corps en x, y)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(facing * s, s)
    br = math.sin(t * 2.0 + ph) * 2
    if not lying:
        for k, lx in enumerate((-52, -22, 30, 60)):
            sw = math.sin(t * 9 + ph + k * PI) * 0.35 * walk
            _leg(ctx, lx, 30, 98, 18, '#4a3a30' if k % 2 else '#5b4a3e', sw, hoof='#2a201a')
    # queue
    ctx.arc(-106, -8 + math.sin(t * 5 + ph) * 3, 20, 0, 2 * PI); ctx.set_source_rgba(*hx('#efe8d8')); ctx.fill_preserve(); _outline(ctx, 2.5)
    # laine
    oy = 28 if lying else 0
    puffs = [(-80, -10, 36), (-55, -42, 38), (-15, -55, 40), (28, -52, 38), (66, -30, 34), (72, 8, 30), (40, 34, 34), (0, 40, 36), (-42, 36, 34), (-82, 22, 30)]
    for (px, py, r) in puffs:
        ctx.arc(px, py + oy + br, r, 0, 2 * PI); ctx.set_source_rgba(*hx('#d9cfbc')); ctx.fill_preserve(); _outline(ctx, 2.5)
    ellipse_path(ctx, -6, oy - 4 + br, 92, 56); ctx.set_source(rg(-20, -40 + oy, 6, 110, [(0, '#fffdf6', 1), (1, '#e7dfcd', 1)])); ctx.fill()
    for (px, py, r) in puffs[:6]:
        ctx.arc(px * 0.8, py * 0.8 + oy + br, r * 0.75, 0, 2 * PI); ctx.set_source_rgba(1, 0.99, 0.95, 0.9); ctx.fill()
    # tête
    hy = -34 + oy + br + 34 * graze + (math.sin(t * 7 + ph) * 3 if graze > 0.5 else 0)
    ctx.save(); ctx.translate(92, hy); ctx.rotate(0.5 * graze)
    for sd in (-1, 1):
        ctx.save(); ctx.translate(sd * 36, -10); ctx.rotate(sd * (0.5 + 0.12 * math.sin(t * 2.5 + ph + sd)))
        ellipse_path(ctx, sd * 16, 0, 22, 10); ctx.set_source_rgba(*hx('#e2c4a0')); ctx.fill_preserve(); _outline(ctx, 2.2)
        ellipse_path(ctx, sd * 18, 0, 13, 5); ctx.set_source_rgba(*hx('#f4a7b0')); ctx.fill()
        ctx.restore()
    ellipse_path(ctx, 0, 0, 40, 46); ctx.set_source(lg(0, -46, 0, 46, [(0, '#f6e6cf', 1), (1, '#e6caa6', 1)])); ctx.fill_preserve(); _outline(ctx, 2.6)
    for (px, py, r) in [(-16, -42, 15), (2, -48, 16), (19, -41, 14)]:
        ctx.arc(px, py, r, 0, 2 * PI); ctx.set_source_rgba(*hx('#fbf7ec')); ctx.fill_preserve(); _outline(ctx, 2)
    eye(ctx, -15, -6, 13, t, ph=ph, look=(0.3, 0.1), emotion=emotion, blink=blink, lid=lid)
    eye(ctx, 16, -6, 13, t, ph=ph, look=(0.3, 0.1), emotion=emotion, blink=blink, lid=lid)
    brow(ctx, -15, -26, 14, emotion, col='#a8865e'); brow(ctx, 17, -26, 14, emotion, side=-1, col='#a8865e')
    blush(ctx, -26, 14, 11, 0.55); blush(ctx, 27, 14, 11, 0.55)
    ctx.set_source_rgba(*hx('#b0606a')); ellipse_path(ctx, 2, 18, 7, 4.5); ctx.fill()
    mouth(ctx, 2, 28, 16, emotion)
    ctx.restore()
    ctx.restore()

def draw_lion(ctx, x, y, s, t, facing=1, emotion='joie', ph=0.0, walk=0.0, roar=0.0, mane=True, blink=True, lid=1.0, lying=False):
    """Lion rond et attachant (« les animaux de la terre », Genèse 1.24-25) — jamais menaçant.
    Fiche : corps doré #E7AE57 (ventre #F6D9A0), crinière ronde à mèches #C4692B → #E08A3A, visage #EDB560,
    museau crème #FBE3B0, truffe brun rose #6B3A2A, oreilles rondes, queue à pompon. mane=False : lionne.
    roar (0..1) : rugissement joyeux (bouche ouverte) ; lying : couché. Taille : ~380*s px (centre du corps)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(facing * s, s)
    br = math.sin(t * 1.8 + ph) * 2.5
    oy = 34 if lying else 0
    # queue
    ctx.save(); ctx.translate(-118, -4 + oy); ctx.rotate(-0.6 + 0.35 * math.sin(t * 2.2 + ph))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(13); ctx.set_source_rgba(*hx('#d99a45'))
    ctx.move_to(0, 0); ctx.curve_to(-40, -10, -60, -50, -70, -84); ctx.stroke()
    ellipse_path(ctx, -72, -96, 15, 20, 0.3); ctx.set_source_rgba(*hx('#b5652a')); ctx.fill_preserve(); _outline(ctx, 2)
    ctx.restore()
    if not lying:
        for k, (lx, c) in enumerate([(-78, '#cf9447'), (54, '#cf9447'), (-48, '#e2a752'), (84, '#e2a752')]):
            sw = math.sin(t * 7 + ph + k * PI) * 0.3 * walk
            _leg(ctx, lx, 10, 100, 34, c, sw)
            ctx.save(); ctx.translate(lx, 10); ctx.rotate(sw); ellipse_path(ctx, 6, 92, 24, 13); ctx.set_source_rgba(*hx('#f2c77e')); ctx.fill_preserve(); _outline(ctx, 2); ctx.restore()
    else:
        for lx in (60, 100):
            ellipse_path(ctx, lx + 20, 70, 34, 15); ctx.set_source_rgba(*hx('#f2c77e')); ctx.fill_preserve(); _outline(ctx, 2)
    ellipse_path(ctx, 0, oy + br, 128, 64); ctx.set_source(lg(0, -64, 0, 64, [(0, '#f0bc66', 1), (1, '#d79a45', 1)])); ctx.fill_preserve(); _outline(ctx, 3.2)
    ctx.save(); ellipse_path(ctx, 0, oy + br, 128, 64); ctx.clip()
    ctx.set_source_rgba(*hx('#f6d9a0', 0.9)); ellipse_path(ctx, 10, 50 + oy, 110, 30); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.18); ellipse_path(ctx, -10, -36 + oy, 70, 14, -0.1); ctx.fill()
    ctx.restore()
    # tête
    hx0, hy0 = 112, -62 + oy * 0.6 + br * 1.2
    shake = math.sin(t * 30) * 4 * roar
    ctx.save(); ctx.translate(hx0 + shake, hy0); ctx.rotate(-0.12 * roar + 0.04 * math.sin(t * 1.3 + ph))
    if mane:
        n = 18
        for k in range(n):
            a = k * 2 * PI / n + 0.05 * math.sin(t * 2 + k)
            rr_ = 80 + 8 * math.sin(k * 1.7) + 6 * roar
            ctx.save(); ctx.rotate(a); ellipse_path(ctx, rr_ * 0.72, 0, 34, 22)
            ctx.set_source_rgba(*hx('#c4692b' if k % 2 else '#d97f36')); ctx.fill_preserve(); _outline(ctx, 2); ctx.restore()
        ctx.arc(0, 0, 72, 0, 2 * PI); ctx.set_source(rg(0, 0, 20, 80, [(0, '#e89a48', 1), (1, '#c9702f', 1)])); ctx.fill()
    for sd in (-1, 1):
        ctx.arc(sd * 38, -46, 17, 0, 2 * PI); ctx.set_source_rgba(*hx('#e2a752')); ctx.fill_preserve(); _outline(ctx, 2)
        ctx.arc(sd * 38, -44, 9, 0, 2 * PI); ctx.set_source_rgba(*hx('#f4a7b0')); ctx.fill()
    ctx.arc(0, 0, 56, 0, 2 * PI); ctx.set_source(rg(-10, -20, 6, 70, [(0, '#f6c977', 1), (1, '#e4a654', 1)])); ctx.fill_preserve(); _outline(ctx, 2.8)
    eye(ctx, -6, -12, 16, t, ph=ph, look=(0.35, 0.1), emotion='surprise' if roar > 0.3 else emotion, blink=blink and roar < 0.3, lid=lid)
    eye(ctx, 32, -12, 14, t, ph=ph, look=(0.35, 0.1), emotion='surprise' if roar > 0.3 else emotion, blink=blink and roar < 0.3, lid=lid)
    brow(ctx, -6, -34, 16, emotion, col='#a8542a'); brow(ctx, 33, -33, 14, emotion, side=-1, col='#a8542a')
    blush(ctx, -26, 16, 12, 0.5); blush(ctx, 46, 16, 11, 0.5)
    ellipse_path(ctx, 14, 22, 30, 21); ctx.set_source_rgba(*hx('#fbe3b0')); ctx.fill()
    ctx.move_to(4, 8); ctx.line_to(26, 8); ctx.curve_to(24, 16, 18, 20, 15, 20); ctx.curve_to(12, 20, 6, 16, 4, 8); ctx.close_path(); ctx.set_source_rgba(*hx('#6b3a2a')); ctx.fill()
    if roar > 0.05:
        h = 10 + 18 * roar
        ellipse_path(ctx, 15, 34 + h * 0.3, 16, h); ctx.set_source_rgba(*hx('#7a2e2a')); ctx.fill()
        ellipse_path(ctx, 15, 38 + h * 0.6, 10, h * 0.35); ctx.set_source_rgba(*hx('#e86a7a')); ctx.fill()
    else:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(3.2); ctx.set_source_rgba(*hx('#6b3a2a'))
        ctx.move_to(15, 20); ctx.line_to(15, 28); ctx.stroke()
        mouth(ctx, 15, 30, 26, emotion)
    ctx.restore()
    ctx.restore()

def draw_lezard(ctx, x, y, s, t, facing=1, emotion='joie', ph=0.0, walk=0.0, tongue=0.0, blink=True):
    """Petit lézard vert (« les reptiles », Genèse 1.24-25) — mignon, pas un serpent, pas un dragon.
    Fiche : corps vert pomme #7CCF4F (dos #5FB544), ventre #D9F2A0, taches jaunes #F6D34A, queue enroulée,
    doigts ronds, deux grands yeux sur le dessus de la tête, large sourire. tongue (0..1) : petite langue rose.
    Taille : ~260*s px (centre du corps en x, y)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(facing * s, s)
    # queue enroulée
    pts = []
    for k in range(40):
        u = k / 39
        if u < 0.6: px, py = -50 - 160 * u / 0.6, 14 + 10 * math.sin(u * 5 + t * 2 + ph)
        else:
            a = (u - 0.6) / 0.4 * 4.2; rr0 = 36 * (1 - (u - 0.6) / 0.4 * 0.6)
            px, py = -210 - math.sin(a) * rr0, 14 - rr0 + math.cos(a) * rr0
        pts.append((px, py, 22 * (1 - u) + 4))
    for (px, py, r) in pts:
        ctx.arc(px, py, r + 2, 0, 2 * PI); ctx.set_source_rgba(*hx(INK, 0.3)); ctx.fill()
    for (px, py, r) in pts:
        ctx.arc(px, py, r, 0, 2 * PI); ctx.set_source_rgba(*hx('#6cc04a')); ctx.fill()
    for k in range(4, 30, 6):
        px, py, r = pts[k]; ctx.arc(px, py - r * 0.3, r * 0.3, 0, 2 * PI); ctx.set_source_rgba(*hx('#f6d34a')); ctx.fill()
    # pattes
    for k, (lx, sd) in enumerate([(-30, -1), (40, 1), (-30, 1), (40, -1)]):
        sw = math.sin(t * 10 + ph + k * PI) * 10 * walk
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(14); ctx.set_source_rgba(*hx('#5fb544' if k < 2 else '#7ccf4f'))
        ctx.move_to(lx, 18); ctx.line_to(lx + 14 + sw, 44); ctx.line_to(lx + 30 + sw, 46); ctx.stroke()
        for d in (-8, 0, 8):
            ctx.arc(lx + 34 + sw + d * 0.5, 46 + d, 5.5, 0, 2 * PI); ctx.set_source_rgba(*hx('#9be06a')); ctx.fill()
    # corps
    ellipse_path(ctx, 0, 10, 78, 34); ctx.set_source(lg(0, -24, 0, 44, [(0, '#5fb544', 1), (1, '#86d659', 1)])); ctx.fill_preserve(); _outline(ctx, 2.6)
    ctx.save(); ellipse_path(ctx, 0, 10, 78, 34); ctx.clip()
    ctx.set_source_rgba(*hx('#d9f2a0')); ellipse_path(ctx, 6, 40, 70, 18); ctx.fill()
    for (sx_, sy_, r) in [(-40, -8, 7), (-12, -14, 8), (18, -12, 7), (46, -6, 6)]:
        ctx.arc(sx_, sy_, r, 0, 2 * PI); ctx.set_source_rgba(*hx('#f6d34a')); ctx.fill()
    ctx.restore()
    # tête
    ctx.save(); ctx.translate(88, -4 + math.sin(t * 2 + ph) * 3); ctx.rotate(0.06 * math.sin(t * 1.5 + ph))
    ellipse_path(ctx, 0, 0, 46, 32); ctx.set_source(lg(0, -32, 0, 32, [(0, '#6cc04a', 1), (1, '#8edc62', 1)])); ctx.fill_preserve(); _outline(ctx, 2.6)
    for (ex, r) in [(-8, 19), (22, 16)]:
        ctx.arc(ex, -26, r + 4, 0, 2 * PI); ctx.set_source_rgba(*hx('#6cc04a')); ctx.fill()
    eye(ctx, -8, -26, 18, t, ph=ph, look=(0.35, 0.05), emotion=emotion, blink=blink)
    eye(ctx, 22, -26, 15, t, ph=ph, look=(0.35, 0.05), emotion=emotion, blink=blink)
    blush(ctx, 18, 8, 11, 0.5)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(3.5); ctx.set_source_rgba(*hx('#2f6a22'))
    ctx.move_to(4, 10); ctx.curve_to(18, 20, 34, 18, 44, 6); ctx.stroke()
    if tongue > 0.02:
        L = 34 * tongue
        ctx.set_line_width(5); ctx.set_source_rgba(*hx('#ff7f9a')); ctx.move_to(44, 8); ctx.line_to(44 + L, 4); ctx.stroke()
        ctx.arc(44 + L, 4, 4.5, 0, 2 * PI); ctx.fill()
    ctx.restore()
    ctx.restore()

def draw_lapin(ctx, x, y, s, t, facing=1, emotion='joie', ph=0.0, hop=0.0, nibble=0.0, blink=True, lid=1.0):
    """Lapin brun clair (« les animaux de la terre », Genèse 1.24-25).
    Fiche : pelage #C9A27E (ombre #B08763), ventre et museau #F5E6D3, longues oreilles à intérieur rose #F4A7B0,
    queue pompon blanche, truffe rose qui remue, moustaches. hop (0..1) : position dans un bond ;
    nibble (0..1) : grignote. Taille : ~180*s px (centre du corps en x, y = sol - 50*s)."""
    lift = math.sin(clamp(hop) * PI) * 70
    ctx.save(); ctx.translate(x, y - lift * s); ctx.scale(facing * s, s); ctx.rotate(-0.15 * math.sin(clamp(hop) * PI))
    ctx.arc(-58, 6, 19, 0, 2 * PI); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); _outline(ctx, 2)
    ellipse_path(ctx, -22, 44, 38, 14); ctx.set_source_rgba(*hx('#b08763')); ctx.fill_preserve(); _outline(ctx, 2)
    ellipse_path(ctx, 0, 0, 62, 50); ctx.set_source(lg(0, -50, 0, 50, [(0, '#d4b08c', 1), (1, '#b89069', 1)])); ctx.fill_preserve(); _outline(ctx, 2.6)
    ctx.save(); ellipse_path(ctx, 0, 0, 62, 50); ctx.clip(); ellipse_path(ctx, 26, 30, 38, 26); ctx.set_source_rgba(*hx('#f5e6d3')); ctx.fill(); ctx.restore()
    ellipse_path(ctx, 34, 44, 14, 10); ctx.set_source_rgba(*hx('#e9d4bc')); ctx.fill_preserve(); _outline(ctx, 2)
    hb = math.sin(t * 9 + ph) * 3 * nibble
    ctx.save(); ctx.translate(48, -44 + hb)
    for k, (ex, a) in enumerate([(-12, -0.35), (10, -0.05)]):
        tw = 0.08 * math.sin(t * 3 + ph + k) + (0.25 * math.sin(clamp(hop) * PI) * (1 if k else -1))
        ctx.save(); ctx.translate(ex, -30); ctx.rotate(a + tw)
        ellipse_path(ctx, 0, -40, 15, 42); ctx.set_source_rgba(*hx('#c9a27e')); ctx.fill_preserve(); _outline(ctx, 2.2)
        ellipse_path(ctx, 0, -38, 7, 32); ctx.set_source_rgba(*hx('#f4a7b0')); ctx.fill()
        ctx.restore()
    ctx.arc(0, 0, 40, 0, 2 * PI); ctx.set_source(rg(-8, -14, 4, 48, [(0, '#dcbb98', 1), (1, '#c29b74', 1)])); ctx.fill_preserve(); _outline(ctx, 2.6)
    ellipse_path(ctx, 22, 14, 20, 15); ctx.set_source_rgba(*hx('#f5e6d3')); ctx.fill()
    eye(ctx, -4, -6, 13, t, ph=ph, look=(0.35, 0.05), emotion=emotion, blink=blink, lid=lid)
    eye(ctx, 22, -6, 11, t, ph=ph, look=(0.35, 0.05), emotion=emotion, blink=blink, lid=lid)
    blush(ctx, -12, 14, 9, 0.55)
    wig = math.sin(t * 12 + ph) * 1.5
    ctx.move_to(32, 6 + wig); ctx.line_to(42, 6 + wig); ctx.line_to(37, 13 + wig); ctx.close_path(); ctx.set_source_rgba(*hx('#e8708a')); ctx.fill()
    ctx.set_line_width(1.6); ctx.set_source_rgba(*hx('#7a5a40', 0.6))
    for d in (-5, 3):
        ctx.move_to(44, 14 + d); ctx.line_to(66, 10 + d * 1.8); ctx.stroke()
    mouth(ctx, 36, 20, 12, emotion)
    ctx.restore()
    ctx.restore()

# ================================================================ humains (dès l'épisode 3)
HUMAN_IRIS = ('#9a6a42', '#4a2c1a', '#1e120a')
POSES = {   # (bras gauche : angle haut, angle avant-bras ; bras droit : idem). 0 = vers le bas, + = vers +x
    'down':  (-0.16, 0.12, 0.16, -0.12),
    'open':  (-0.95, -0.35, 0.95, 0.35),
    'wave':  (-0.16, 0.12, 2.55, 0.45),
    'reach': (-0.16, 0.12, 2.35, 0.25),
    'hold':  (-0.32, 1.95, 0.32, -1.95),
    'pet':   (-0.16, 0.12, 0.75, 0.35),
    'hand':  (-0.55, -1.9, 0.16, -0.12),
    'rest':  (-0.28, 1.5, 0.28, -1.5),
    'joy':   (-0.35, -2.4, 0.35, 2.4),
    'wave_out': (-2.55, -0.45, 0.16, -0.12),
}

def _pose(p):
    return POSES[p] if isinstance(p, str) else p

def blend_pose(p0, p1, u):
    a, b = _pose(p0), _pose(p1); u = ease(u)
    return tuple(lerp(a[i], b[i], u) for i in range(4))

def _arm(ctx, sx, sy, a1, a2, l1, l2, w, skin):
    ex, ey = sx + math.sin(a1) * l1, sy + math.cos(a1) * l1
    hx2, hy2 = ex + math.sin(a1 + a2) * l2, ey + math.cos(a1 + a2) * l2
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgba(*hx(INK, 0.35)); ctx.set_line_width(w + 5)
    ctx.move_to(sx, sy); ctx.line_to(ex, ey); ctx.line_to(hx2, hy2); ctx.stroke()
    ctx.set_source_rgba(*hx(skin)); ctx.set_line_width(w)
    ctx.move_to(sx, sy); ctx.line_to(ex, ey); ctx.line_to(hx2, hy2); ctx.stroke()
    ctx.arc(hx2, hy2, w * 0.6, 0, 2 * PI); ctx.set_source_rgba(*hx(skin)); ctx.fill_preserve(); _outline(ctx, 2.5)
    return hx2, hy2

def _leaf(ctx, x, y, l, w, ang, col, vein=0.3):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.move_to(0, -l / 2); ctx.curve_to(w, -l * 0.25, w, l * 0.2, 0, l / 2); ctx.curve_to(-w, l * 0.2, -w, -l * 0.25, 0, -l / 2); ctx.close_path()
    ctx.set_source_rgba(*hx(col)); ctx.fill_preserve(); _outline(ctx, 1.8)
    if vein:
        ctx.set_line_width(2); ctx.set_source_rgba(1, 1, 1, vein); ctx.move_to(0, -l * 0.4); ctx.line_to(0, l * 0.42); ctx.stroke()
    ctx.restore()

def _leaf_tunic(ctx, t, cols, flowers=False, ph=0.0):
    """Vêtement de grandes feuilles (avant Genèse 3.21) : couvre du cou jusque sous la taille."""
    def path():
        ctx.move_to(-58, 112); ctx.curve_to(-20, 136, 20, 136, 58, 112)
        ctx.curve_to(110, 118, 150, 140, 156, 190); ctx.curve_to(150, 300, 136, 420, 130, 560)
        ctx.line_to(-130, 560); ctx.curve_to(-136, 420, -150, 300, -156, 190); ctx.curve_to(-150, 140, -110, 118, -58, 112); ctx.close_path()
    path(); ctx.set_source(lg(0, 110, 0, 560, [(0, cols[0], 1), (1, cols[1], 1)])); ctx.fill()
    ctx.save(); path(); ctx.clip()
    rows = [(540, 9, 0.0), (470, 8, 0.5), (400, 9, 0.0), (330, 8, 0.5), (262, 9, 0.0), (196, 8, 0.5), (140, 7, 0.0)]
    for ri, (yy, n, off) in enumerate(rows):
        for k in range(n):
            xx = -180 + (k + off) * 360 / (n - 1)
            c = cols[2 + (k + ri) % 3]
            _leaf(ctx, xx, yy + 6 * math.sin(k * 1.3 + ri), 92, 34, 0.25 * math.sin(k * 2.1 + ri) + PI, c)
    ctx.restore()
    path(); _outline(ctx, 3)
    # encolure festonnée
    for k in range(7):
        xx = -54 + k * 18
        _leaf(ctx, xx, 128 + 6 * math.sin(k / 6 * PI) * 1.2, 34, 12, PI + (k - 3) * 0.18, cols[3], vein=0)
    if flowers:
        for k, (fx, fy) in enumerate([(-70, 300), (60, 360), (-20, 450), (90, 220)]):
            for j in range(5):
                a = j * 2 * PI / 5 + t * 0.3
                ctx.set_source_rgba(*hx('#fff4f6')); ellipse_path(ctx, fx + math.cos(a) * 9, fy + math.sin(a) * 9, 8, 6, a); ctx.fill()
            ctx.arc(fx, fy, 5, 0, 2 * PI); ctx.set_source_rgba(*hx('#f6c453')); ctx.fill()

def _skin_tunic(ctx, t, cols, female=False):
    """Habits de peau donnés par l'Éternel Dieu (Genèse 3.21) : tunique de cuir souple, bordure de fourrure, cordelette."""
    def path():
        ctx.move_to(-58, 112); ctx.curve_to(-20, 140, 20, 140, 58, 112)
        ctx.curve_to(110, 118, 150, 140, 156, 190); ctx.curve_to(150, 300, 136, 420, 130, 560)
        ctx.line_to(-130, 560); ctx.curve_to(-136, 420, -150, 300, -156, 190); ctx.curve_to(-150, 140, -110, 118, -58, 112); ctx.close_path()
    path(); ctx.set_source(lg(-150, 110, 150, 560, [(0, cols[0], 1), (1, cols[1], 1)])); ctx.fill()
    ctx.save(); path(); ctx.clip()
    v = seeded(60, 23 if female else 29)
    for i in range(14):   # taches et plis du cuir
        a, b, c = v[i * 3:i * 3 + 3]
        ctx.set_source_rgba(*hx(cols[2], 0.35)); ellipse_path(ctx, -140 + a * 280, 160 + b * 400, 18 + 20 * c, 8 + 8 * c, a * 3); ctx.fill()
    ctx.set_line_width(3); ctx.set_dash([8, 7]); ctx.set_source_rgba(*hx(cols[3], 0.8))
    ctx.move_to(-110, 200); ctx.curve_to(-60, 230, 60, 230, 110, 200); ctx.stroke(); ctx.set_dash([])
    ctx.restore()
    path(); _outline(ctx, 3)
    for k in range(9):   # bordure de fourrure à l'encolure
        a = PI * (0.1 + 0.8 * k / 8)
        ctx.arc(-math.cos(a) * 62, 118 + math.sin(a) * 18, 13, 0, 2 * PI); ctx.set_source_rgba(*hx(cols[4])); ctx.fill()
    ctx.set_line_width(9); ctx.set_source_rgba(*hx('#6a4a2a')); ctx.move_to(-140, 400); ctx.curve_to(-50, 420, 50, 420, 140, 400); ctx.stroke()
    ctx.arc(60, 414, 10, 0, 2 * PI); ctx.set_source_rgba(*hx('#6a4a2a')); ctx.fill()

def _cloth_tunic(ctx, t, cols):
    """Tunique simple de tissu (couleurs terre) avec ceinture de corde."""
    def path():
        ctx.move_to(-58, 112); ctx.curve_to(-20, 140, 20, 140, 58, 112)
        ctx.curve_to(110, 118, 150, 140, 156, 190); ctx.curve_to(150, 300, 136, 420, 130, 560)
        ctx.line_to(-130, 560); ctx.curve_to(-136, 420, -150, 300, -156, 190); ctx.curve_to(-150, 140, -110, 118, -58, 112); ctx.close_path()
    path(); ctx.set_source(lg(-150, 110, 150, 560, [(0, cols[0], 1), (1, cols[1], 1)])); ctx.fill()
    ctx.save(); path(); ctx.clip()
    ctx.set_line_width(4); ctx.set_source_rgba(*hx(cols[1], 0.6))
    for x in (-80, -30, 30, 85):
        ctx.move_to(x, 230); ctx.curve_to(x + 6, 330, x - 6, 450, x + 4, 560); ctx.stroke()
    ctx.restore()
    path(); _outline(ctx, 3)
    ctx.set_line_width(10); ctx.set_source_rgba(*hx(cols[2])); ctx.move_to(-40, 118); ctx.line_to(0, 180); ctx.line_to(40, 118); ctx.stroke()
    ctx.set_line_width(9); ctx.set_source_rgba(*hx('#d9b878')); ctx.move_to(-140, 400); ctx.curve_to(-50, 420, 50, 420, 140, 400); ctx.stroke()
    ctx.set_line_width(5); ctx.move_to(50, 414); ctx.line_to(58, 470); ctx.move_to(64, 412); ctx.line_to(76, 466); ctx.stroke()

COAT_COLORS = ('#d9433a', '#f08a24', '#f6c43a', '#4aa85a', '#3f8ad6', '#7a5ac0')

def _coat_tunic(ctx, t, cols):
    """« Une tunique de plusieurs couleurs » (Genèse 37.3) : bandes verticales vives, col et ceinture clairs."""
    def path():
        ctx.move_to(-58, 112); ctx.curve_to(-20, 140, 20, 140, 58, 112)
        ctx.curve_to(110, 118, 150, 140, 156, 190); ctx.curve_to(150, 300, 136, 420, 130, 560)
        ctx.line_to(-130, 560); ctx.curve_to(-136, 420, -150, 300, -156, 190); ctx.curve_to(-150, 140, -110, 118, -58, 112); ctx.close_path()
    ctx.save(); path(); ctx.clip()
    for i in range(12):
        xx = -168 + i * 28
        ctx.set_source_rgba(*hx(COAT_COLORS[i % 6])); ctx.move_to(xx, 100); ctx.line_to(xx + 29, 100); ctx.line_to(xx + 29 - (i - 5.5) * -3, 570); ctx.line_to(xx - (i - 5.5) * -3, 570); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.12); ctx.rectangle(70, 100, 110, 470); ctx.fill()
    ctx.restore()
    path(); _outline(ctx, 3.5)
    ctx.set_line_width(13); ctx.set_source_rgba(*hx('#fff0c8')); ctx.move_to(-42, 118); ctx.line_to(0, 182); ctx.line_to(42, 118); ctx.stroke()
    ctx.set_line_width(14); ctx.set_source_rgba(*hx('#fff0c8')); ctx.move_to(-142, 400); ctx.curve_to(-50, 420, 50, 420, 142, 400); ctx.stroke()

def _face(ctx, t, skin, turn, emotion, ph, look, lid, blink, talk, beard=None):
    fx = 24 * turn
    ctx.set_source(rg(-20 + fx, -30, 10, 120, [(0, shade(skin, -0.12), 1), (1, shade(skin, 0.06), 1)]))
    ellipse_path(ctx, 0, 0, 90, 100); ctx.fill_preserve(); _outline(ctx, 3)
    # yeux (trois-quarts : l'œil du côté opposé un peu plus petit)
    eye(ctx, fx - 36 - 4 * turn, 12, 25 * (1 - 0.08 * turn), t, ph=ph, look=look, emotion=emotion, blink=blink, iris=HUMAN_IRIS, lid=lid)
    eye(ctx, fx + 36 - 4 * turn, 12, 25 * (1 + 0.04 * turn), t, ph=ph, look=look, emotion=emotion, blink=blink, iris=HUMAN_IRIS, lid=lid)
    blush(ctx, fx - 60, 52, 17, 0.45); blush(ctx, fx + 58, 52, 17, 0.45)
    if beard and len(beard) > 2:   # barbe courte (suit la mâchoire), moustache fine
        ctx.move_to(-86, 34); ctx.curve_to(-80, 92, -40, 118, fx, 122); ctx.curve_to(40, 118, 80, 92, 86, 34)
        ctx.curve_to(66, 72, 36, 92, fx + 2, 90); ctx.curve_to(-36, 92, -66, 72, -86, 34); ctx.close_path()
        ctx.set_source(lg(0, 34, 0, 122, [(0, beard[0], 1), (1, beard[1], 1)])); ctx.fill_preserve(); _outline(ctx, 2)
        for sd in (-1, 1):
            ellipse_path(ctx, fx * 1.4 + sd * 15, 61, 17, 6, sd * 0.25); ctx.set_source_rgba(*hx(beard[0])); ctx.fill()
    elif beard:   # barbe blanche (Noé) : du bas des joues au menton, moustache
        ctx.move_to(-88, 20); ctx.curve_to(-86, 90, -50, 150, fx, 168); ctx.curve_to(50, 150, 86, 90, 88, 20)
        ctx.curve_to(70, 60, 40, 84, fx + 2, 86); ctx.curve_to(-40, 84, -70, 60, -88, 20); ctx.close_path()
        ctx.set_source(lg(0, 20, 0, 168, [(0, beard[0], 1), (1, beard[1], 1)])); ctx.fill_preserve(); _outline(ctx, 2)
        for sd in (-1, 1):
            ellipse_path(ctx, fx * 1.4 + sd * 18, 60, 22, 9, sd * 0.25); ctx.set_source_rgba(*hx(beard[0])); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(3.5); ctx.set_source_rgba(*hx(shade(skin, 0.35)))
    ctx.move_to(fx * 1.5 + 2, 34); ctx.curve_to(fx * 1.5 + 8, 44, fx * 1.5 + 4, 50, fx * 1.5 - 4, 50); ctx.stroke()
    mouth(ctx, fx * 1.4, 70, 34, emotion, talk)

def _human(ctx, x, y, s, t, facing, emotion, ph, pose, look, lid, blink, talk, skin, hair, tunic, female, tilt, outfit='feuilles', style='court', beard=None):
    ctx.save(); ctx.translate(x, y + math.sin(t * 1.6 + ph) * 3 * s); ctx.scale(facing * s, s)
    turn = 0.55
    la1, la2, ra1, ra2 = _pose(pose)
    if female:   # cheveux longs, derrière
        ctx.move_to(-96, -40); ctx.curve_to(-130, 60, -150, 200, -128, 300); ctx.curve_to(-60, 330, 60, 330, 128, 300)
        ctx.curve_to(150, 200, 130, 60, 96, -40); ctx.close_path()
        ctx.set_source(lg(0, -40, 0, 320, [(0, hair[0], 1), (1, hair[1], 1)])); ctx.fill_preserve(); _outline(ctx, 2.5)
    else:
        ellipse_path(ctx, 0, -18, 98, 98); ctx.set_source_rgba(*hx(hair[1])); ctx.fill()
    # cou
    rr(ctx, -30, 70, 60, 70, 20); ctx.set_source_rgba(*hx(shade(skin, 0.12))); ctx.fill()
    # bras (derrière le corps quand ils pendent : dessinés après la tunique, pour les gestes)
    leather = ('#c9925a', '#9a6a3c', '#7a4f2a', '#f2dcb8', '#efe2c8') if female else ('#a8784a', '#7a5232', '#5e3c22', '#e8cfa8', '#e6d6bc')
    if outfit == 'peau': _skin_tunic(ctx, t, leather, female)
    elif outfit == 'tissu': _cloth_tunic(ctx, t, tunic)
    elif outfit == 'couleurs': _coat_tunic(ctx, t, tunic)
    else: _leaf_tunic(ctx, t, tunic, flowers=female, ph=ph)
    w = 46 if not female else 40
    _arm(ctx, -136, 178, la1, la2, 150, 138, w, skin)
    _arm(ctx, 136, 178, ra1, ra2, 150, 138, w, skin)
    for sd in (-1, 1):   # épaulettes de feuilles, ou manches courtes de cuir
        if outfit in ('tissu', 'couleurs'):
            ellipse_path(ctx, sd * 140, 192, 34, 40, sd * 0.3); ctx.set_source_rgba(*hx(tunic[0])); ctx.fill_preserve(); _outline(ctx, 2.5)
        elif outfit == 'peau':
            ellipse_path(ctx, sd * 140, 192, 34, 40, sd * 0.3); ctx.set_source_rgba(*hx(leather[1])); ctx.fill_preserve(); _outline(ctx, 2.5)
            ctx.arc(sd * 146, 228, 10, 0, 2 * PI); ctx.set_source_rgba(*hx(leather[4])); ctx.fill()
        else:
            _leaf(ctx, sd * 128, 170, 70, 26, sd * 1.1 + PI, tunic[3]); _leaf(ctx, sd * 146, 186, 62, 22, sd * 1.5 + PI, tunic[4])
    if female:   # mèches devant les épaules
        for sd in (-1, 1):
            ctx.move_to(sd * 70, 0); ctx.curve_to(sd * 108, 80, sd * 120, 180, sd * 108, 300); ctx.curve_to(sd * 90, 300, sd * 80, 200, sd * 76, 120); ctx.close_path()
            ctx.set_source(lg(0, 0, 0, 300, [(0, hair[0], 1), (1, hair[1], 1)])); ctx.fill_preserve(); _outline(ctx, 2)
    # tête
    ctx.save(); ctx.translate(0, 0); ctx.rotate(tilt + 0.03 * math.sin(t * 1.1 + ph))
    for sd in (-1, 1):
        ellipse_path(ctx, sd * 88, 14, 14, 20); ctx.set_source_rgba(*hx(shade(skin, 0.05))); ctx.fill_preserve(); _outline(ctx, 2)
    _face(ctx, t, skin, turn, emotion, ph, look, lid, blink, talk, beard)
    brow_col = shade(hair[1], 0.1)
    fx = 24 * turn
    brow(ctx, fx - 38, -24, 30 if not female else 26, emotion, col=brow_col); brow(ctx, fx + 38, -24, 30 if not female else 26, emotion, side=-1, col=brow_col)
    if female:
        ctx.move_to(-94, 10); ctx.curve_to(-104, -90, -40, -118, 10, -112); ctx.curve_to(70, -110, 104, -70, 94, 10)
        ctx.curve_to(80, -40, 60, -60, 40, -62); ctx.curve_to(10, -40, -40, -44, -60, -60); ctx.curve_to(-80, -40, -86, -20, -94, 10); ctx.close_path()
        ctx.set_source(lg(0, -118, 0, 10, [(0, hair[0], 1), (1, hair[1], 1)])); ctx.fill_preserve(); _outline(ctx, 2.5)
        ctx.set_source_rgba(1, 1, 1, 0.16); ellipse_path(ctx, -30, -92, 34, 9, -0.3); ctx.fill()
        fl_x, fl_y = -78, -54
        for j in range(5):
            a = j * 2 * PI / 5
            ctx.set_source_rgba(*hx('#ffd0dc')); ellipse_path(ctx, fl_x + math.cos(a) * 12, fl_y + math.sin(a) * 12, 11, 8, a); ctx.fill_preserve(); _outline(ctx, 1.5)
        ctx.arc(fl_x, fl_y, 7, 0, 2 * PI); ctx.set_source_rgba(*hx('#f6c453')); ctx.fill()
    else:
        ctx.move_to(-94, 4); ctx.curve_to(-106, -96, -30, -122, 20, -116); ctx.curve_to(80, -110, 108, -60, 94, 4)
        ctx.curve_to(86, -24, 74, -40, 60, -46); ctx.curve_to(40, -30, 20, -40, 10, -52); ctx.curve_to(-6, -36, -30, -40, -40, -52)
        ctx.curve_to(-60, -40, -80, -30, -94, 4); ctx.close_path()
        ctx.set_source(lg(0, -122, 0, 4, [(0, hair[0], 1), (1, hair[1], 1)])); ctx.fill_preserve(); _outline(ctx, 2.5)
        ctx.set_source_rgba(1, 1, 1, 0.14); ellipse_path(ctx, -20, -96, 34, 8, -0.2); ctx.fill()
        if style == 'boucles':
            for k in range(11):
                a_ = -PI + 0.15 + k * (PI - 0.3) / 10
                ctx.arc(math.cos(a_) * 92, -14 + math.sin(a_) * 96, 24, 0, 2 * PI); ctx.set_source_rgba(*hx(hair[1] if k % 2 else hair[0])); ctx.fill()
        elif style == 'bandeau':
            ctx.set_line_width(16); ctx.set_source_rgba(*hx('#a0382a')); ctx.move_to(-94, -30); ctx.curve_to(-40, -56, 40, -56, 94, -30); ctx.stroke()
            ctx.arc(-96, -28, 11, 0, 2 * PI); ctx.set_source_rgba(*hx('#8a2a20')); ctx.fill()
    ctx.restore()
    ctx.restore()

def draw_adam(ctx, x, y, s, t, facing=1, emotion='joie', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0, outfit='feuilles'):
    """L'homme (Adam), Genèse 1.27. Plans taille uniquement ; avant Genèse 3.21 : tunique de grandes feuilles.
    Fiche : peau #A86B45, cheveux courts brun très sombre #2A1A12 (reflet #4A3022) à frange ondulée,
    grands yeux bruns (#9A6A42 / #4A2C1A) à deux reflets, sourcils épais, joues rosées,
    tunique de feuilles vert olive (#4F7F3A, #3E6B2E, #6A9A48, #5C8C3E, #7FAF55), épaules larges.
    (x, y) = centre de la tête ; la tête (rayon ~100*s) fait environ un tiers de la hauteur visible (600*s jusqu'à la taille).
    pose : 'down', 'open', 'wave', 'reach', 'hold', 'pet', 'hand', 'rest' ou tuple (voir POSES / blend_pose).
    outfit : 'feuilles' (jusqu'à Genèse 3.20) ou 'peau' (habits de peau dès Genèse 3.21 : cuir brun #A8784A, fourrure #E6D6BC, cordelette)."""
    _human(ctx, x, y, s, t, facing, emotion, ph, pose, look, lid, blink, talk, '#a86b45', ('#4a3022', '#2a1a12'),
           ('#5c8c3e', '#3e6b2e', '#4f7f3a', '#6a9a48', '#7faf55'), False, tilt, outfit)

def draw_eve(ctx, x, y, s, t, facing=1, emotion='joie', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0, outfit='feuilles'):
    """La femme (Ève), Genèse 1.27. Plans taille uniquement ; avant Genèse 3.21 : tunique de feuilles fleurie.
    Fiche : peau #C68A5E, longs cheveux brun noir #2B1B14 (reflet #5A3A28) tombant dans le dos et devant les épaules,
    fleur rose #FFD0DC à cœur doré dans les cheveux (côté gauche), grands yeux bruns à deux reflets, joues rosées,
    tunique de feuilles vert tendre (#6FAF55, #4E8F3E, #5FA04A, #7DBE5E, #94CF6E) semée de petites fleurs blanches.
    (x, y) = centre de la tête ; mêmes proportions et poses que draw_adam."""
    _human(ctx, x, y, s, t, facing, emotion, ph, pose, look, lid, blink, talk, '#c68a5e', ('#5a3a28', '#2b1b14'),
           ('#7dbe5e', '#4e8f3e', '#5fa04a', '#6faf55', '#94cf6e'), True, tilt, outfit)

# ================================================================ Genèse 3 : le serpent (épisode 6)
SERPENT_IRIS = ('#ffe08a', '#e0a020', '#6a3a08')

def draw_serpent(ctx, x, y, s, t, facing=1, ph=0.0, talk=0.0, tongue=0.0, wink=0.0, sly=1.0, length=1.0, drop=260):
    """Le serpent « le plus rusé de tous les animaux des champs » (Genèse 3.1) — rusé, jamais effrayant : ni dragon, ni crocs.
    Fiche : corps vert feuille #4F9A44 → #6CC04A, ventre crème #E8F0B0, losanges or #E0B83A sur le dos, tête ronde,
    yeux ambre (#FFE08A / #E0A020) aux paupières mi-closes, un sourcil levé, sourire en coin, langue fourchue rose.
    (x, y) = centre de la tête ; le corps descend en S derrière elle (drop = hauteur). talk (0..1) : il parle
    (seulement les paroles du texte) ; wink : clin d'œil ; sly (0..1) : regard rusé (paupières mi-closes)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(facing * s, s)
    n = 46
    pts = []
    for k in range(n):
        u = k / (n - 1)
        px = -40 - 170 * u * length + 40 * math.sin(u * 5 + t * 1.3 + ph) * u
        py = 26 + drop * u * length + 30 * math.sin(u * 7 - t * 1.6 + ph) * u
        pts.append((px, py, 30 * (1 - 0.65 * u) + 5))
    for (px, py, r) in reversed(pts):
        ctx.arc(px, py, r + 2.5, 0, 2 * PI); ctx.set_source_rgba(*hx(INK, 0.32)); ctx.fill()
    for i, (px, py, r) in enumerate(reversed(pts)):
        ctx.arc(px, py, r, 0, 2 * PI); ctx.set_source(rg(px - r * 0.3, py - r * 0.4, 1, r * 1.1, [(0, '#7cd056', 1), (1, '#3f8a3a', 1)])); ctx.fill()
    for k in range(3, n - 4, 4):
        px, py, r = pts[k]
        ctx.save(); ctx.translate(px, py - r * 0.25); ctx.rotate(0.6)
        ctx.rectangle(-r * 0.28, -r * 0.28, r * 0.56, r * 0.56); ctx.set_source_rgba(*hx('#e0b83a', 0.9)); ctx.fill(); ctx.restore()
        ctx.set_source_rgba(*hx('#e8f0b0', 0.8)); ellipse_path(ctx, px + r * 0.2, py + r * 0.55, r * 0.6, r * 0.25); ctx.fill()
    # tête
    ctx.rotate(0.05 * math.sin(t * 1.7 + ph))
    ellipse_path(ctx, 0, 0, 66, 46); ctx.set_source(lg(0, -46, 0, 46, [(0, '#76cc52', 1), (1, '#4f9a44', 1)])); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.set_source_rgba(*hx('#e8f0b0')); ellipse_path(ctx, 14, 26, 46, 16); ctx.fill()
    ctx.set_source_rgba(*hx('#e0b83a', 0.85)); ellipse_path(ctx, -20, -30, 14, 7, -0.2); ctx.fill()
    lid = 1.0 - 0.45 * sly
    eye(ctx, 2, -12, 19, t, ph=ph, look=(0.5, 0.1), emotion='calme', blink=False, iris=SERPENT_IRIS, lid=lid)
    eye(ctx, 34, -14, 16, t, ph=ph, look=(0.5, 0.1), emotion='calme', blink=False, iris=SERPENT_IRIS, lid=lid * (1 - wink))
    brow(ctx, 2, -36, 20, 'calme', col='#2f6a2a'); brow(ctx, 36, -40, 18, 'surprise', side=-1, col='#2f6a2a')
    ctx.set_source_rgba(*hx('#2f6a2a')); ctx.arc(58, -2, 3, 0, 2 * PI); ctx.fill(); ctx.arc(64, 2, 3, 0, 2 * PI); ctx.fill()
    if talk > 0.05:
        h = 6 + 12 * talk
        ellipse_path(ctx, 44, 16 + h * 0.3, 14, h); ctx.set_source_rgba(*hx('#5a2a22')); ctx.fill()
    else:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(4); ctx.set_source_rgba(*hx('#2a4a20'))
        ctx.move_to(22, 16); ctx.curve_to(36, 22, 50, 20, 60, 8); ctx.stroke()
        ctx.move_to(60, 8); ctx.line_to(64, 2); ctx.stroke()
    if tongue > 0.02:
        L = 40 * tongue
        ctx.set_line_width(4); ctx.set_source_rgba(*hx('#ff6f8a')); ctx.move_to(64, 12); ctx.line_to(64 + L, 14); ctx.stroke()
        ctx.move_to(64 + L, 14); ctx.line_to(72 + L, 8); ctx.move_to(64 + L, 14); ctx.line_to(72 + L, 20); ctx.stroke()
    ctx.restore()

# ================================================================ Genèse 4 : Caïn et Abel (épisode 8)
def draw_cain(ctx, x, y, s, t, facing=1, emotion='calme', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0):
    """Caïn, fils aîné d'Adam et Ève, laboureur (Genèse 4.1-16). Plans taille.
    Fiche : peau #8D5A3B, cheveux courts noirs #1E120C avec bandeau rouge brique #A0382A noué sur le côté,
    sourcils épais, grands yeux bruns, tunique de tissu ocre (#C98A3A → #A0662A, col #7A4A1E), ceinture de corde."""
    _human(ctx, x, y, s, t, facing, emotion, ph, pose, look, lid, blink, talk, '#8d5a3b', ('#3a2418', '#1e120c'),
           ('#c98a3a', '#a0662a', '#7a4a1e', '#c98a3a', '#c98a3a'), False, tilt, 'tissu', 'bandeau')

def draw_abel(ctx, x, y, s, t, facing=1, emotion='joie', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0):
    """Abel, frère cadet de Caïn, berger (Genèse 4.2-8). Plans taille.
    Fiche : peau #C68A5E, cheveux bouclés brun foncé #3A2418 / #5A3A28, grands yeux bruns, joues rosées,
    tunique de tissu bleu indigo (#5A6AAA → #3E4C86, col #D9C9A0), ceinture de corde ; souvent avec son bâton de berger."""
    _human(ctx, x, y, s, t, facing, emotion, ph, pose, look, lid, blink, talk, '#c68a5e', ('#5a3a28', '#3a2418'),
           ('#5a6aaa', '#3e4c86', '#d9c9a0', '#5a6aaa', '#5a6aaa'), False, tilt, 'tissu', 'boucles')

def draw_baton(ctx, x, y, s, ang=0.0):
    """Bâton de berger (crosse)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(14); ctx.set_source_rgba(*hx('#7a5232'))
    ctx.move_to(0, 300); ctx.line_to(0, -200); ctx.curve_to(0, -260, 60, -270, 66, -220); ctx.stroke()
    ctx.restore()

def draw_bebe(ctx, x, y, s, t, ph=0.0, skin='#b07850'):
    """Bébé emmailloté (lange crème), yeux fermés, joues rosées."""
    ctx.save(); ctx.translate(x, y + math.sin(t * 2 + ph) * 2); ctx.scale(s, s); ctx.rotate(-0.3)
    ellipse_path(ctx, 0, 30, 46, 70); ctx.set_source(lg(0, -40, 0, 100, [(0, '#f6eedc', 1), (1, '#dccfb0', 1)])); ctx.fill_preserve(); _outline(ctx, 2.5)
    ctx.arc(0, -22, 30, 0, 2 * PI); ctx.set_source_rgba(*hx(skin)); ctx.fill_preserve(); _outline(ctx, 2.5)
    eye(ctx, -10, -22, 7, t, lid=0.0, blink=False); eye(ctx, 10, -22, 7, t, lid=0.0, blink=False)
    blush(ctx, -16, -10, 7, 0.6); blush(ctx, 16, -10, 7, 0.6)
    ctx.set_line_width(3); ctx.set_source_rgba(*hx('#5a2a22')); ctx.arc(0, -10, 5, 0.2 * PI, 0.8 * PI); ctx.stroke()
    ctx.restore()

# ================================================================ Noé et sa famille (épisodes 9 à 12)
def draw_noe(ctx, x, y, s, t, facing=1, emotion='calme', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0):
    """Noé, « homme juste et intègre » qui « marchait avec Dieu » (Genèse 6.9). Plans taille.
    Fiche : peau #A86B45, cheveux et longue barbe blancs (#F2F0EA → #D6D2C8), grands yeux bruns, sourcils blancs,
    tunique de tissu olive (#7A8A4A → #5A6A34, col #D9C9A0), ceinture de corde."""
    _human(ctx, x, y, s, t, facing, emotion, ph, pose, look, lid, blink, talk, '#a86b45', ('#f2f0ea', '#d6d2c8'),
           ('#7a8a4a', '#5a6a34', '#d9c9a0', '#7a8a4a', '#7a8a4a'), False, tilt, 'tissu', 'court', ('#f6f4ee', '#d6d2c8'))

def draw_femme_noe(ctx, x, y, s, t, facing=1, emotion='joie', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0):
    """La femme de Noé (Genèse 6.18). Plans taille.
    Fiche : peau #C68A5E, longs cheveux gris argent (#C9C4BC → #9A948A), fleur jaune dans les cheveux,
    tunique de tissu bleu indigo (#4A5A9A → #34407A, col #E8D8B0)."""
    _human(ctx, x, y, s, t, facing, emotion, ph, pose, look, lid, blink, talk, '#c68a5e', ('#c9c4bc', '#9a948a'),
           ('#4a5a9a', '#34407a', '#e8d8b0', '#4a5a9a', '#4a5a9a'), True, tilt, 'tissu')

FILS_NOE = {   # peau, cheveux, tunique (clair, sombre, col), coiffure
    'sem':    ('#a86b45', ('#3a2418', '#1e120c'), ('#c96a3a', '#a04a2a', '#e8d8b0'), 'court'),
    'cham':   ('#8d5a3b', ('#2a1a12', '#140c08'), ('#d9a35b', '#b07a3a', '#6a4a2a'), 'boucles'),
    'japhet': ('#c68a5e', ('#5a3a28', '#3a2418'), ('#5f8a9a', '#3f6a7a', '#e8d8b0'), 'court'),
}

def draw_fils_noe(ctx, nom, x, y, s, t, facing=1, emotion='joie', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0):
    """Les trois fils de Noé (Genèse 6.10) : nom = 'sem' (tunique rouge brique, cheveux courts noirs),
    'cham' (peau #8D5A3B, cheveux bouclés noirs, tunique sable), 'japhet' (peau #C68A5E, cheveux bruns, tunique bleu-vert)."""
    skin, hair, cl, style = FILS_NOE[nom]
    _human(ctx, x, y, s, t, facing, emotion, ph, pose, look, lid, blink, talk, skin, hair, (cl[0], cl[1], cl[2], cl[0], cl[0]), False, tilt, 'tissu', style)

BELLES_FILLES = [('#a86b45', ('#3a2418', '#1e120c'), ('#b05a7a', '#8a3a5a', '#f2e0c0')),
                 ('#8d5a3b', ('#2a1a12', '#140c08'), ('#e0b040', '#b88a20', '#6a4a2a')),
                 ('#c68a5e', ('#5a3a28', '#3a2418'), ('#6aa060', '#4a7a40', '#f2e0c0'))]

def draw_belle_fille(ctx, k, x, y, s, t, facing=1, emotion='joie', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0):
    """Les femmes des fils de Noé (Genèse 6.18) : k = 0 (tunique prune), 1 (tunique safran), 2 (tunique vert tendre)."""
    skin, hair, cl = BELLES_FILLES[k]
    _human(ctx, x, y, s, t, facing, emotion, ph, pose, look, lid, blink, talk, skin, hair, (cl[0], cl[1], cl[2], cl[0], cl[0]), True, tilt, 'tissu')

def draw_arche(ctx, x, y, s, t, build=1.0, pitch=1.0, door=1.0, window=1.0):
    """L'arche de bois de gopher (Genèse 6.14-16) : coque longue, trois étages, fenêtre en haut, porte sur le côté,
    enduite de poix (brun-noir). build (0..1) : construction (planches qui s'ajoutent de bas en haut) ;
    door (0..1) : porte ouverte (1) ou fermée (0). (x, y) = milieu du bas de la coque ; longueur ~900*s."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    L, Hh = 450, 300
    def hull():
        ctx.move_to(-L - 60, -Hh + 40); ctx.curve_to(-L - 20, -40, -L + 60, 0, -L + 140, 0)
        ctx.line_to(L - 140, 0); ctx.curve_to(L - 60, 0, L + 20, -40, L + 60, -Hh + 40); ctx.line_to(-L - 60, -Hh + 40); ctx.close_path()
    def house():
        rr(ctx, -L + 60, -Hh - 150, 2 * L - 120, 200, 14)
    ctx.save(); ctx.rectangle(-L - 100, -Hh - 330 + (1 - build) * (Hh + 330), 2 * L + 200, Hh + 400); ctx.clip()
    wood = lg(0, -Hh, 0, 0, [(0, '#a8743e', 1), (1, '#7a5028', 1)])
    tar = lg(0, -Hh, 0, 0, [(0, '#4a3420', 1), (1, '#2a1c10', 1)])
    house(); ctx.set_source(lg(0, -Hh - 150, 0, -Hh + 50, [(0, '#b8844e', 1), (1, '#8a5a30', 1)])); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.move_to(-L + 30, -Hh - 150); ctx.line_to(0, -Hh - 260); ctx.line_to(L - 30, -Hh - 150); ctx.close_path()
    ctx.set_source(lg(0, -Hh - 260, 0, -Hh - 150, [(0, '#8a5a30', 1), (1, '#6a4220', 1)])); ctx.fill_preserve(); _outline(ctx, 3)
    hull(); ctx.set_source(wood); ctx.fill_preserve(); _outline(ctx, 4)
    if pitch > 0:
        ctx.save(); hull(); ctx.clip(); ctx.rectangle(-L - 100, -Hh, 2 * L + 200, Hh * pitch + 40); ctx.set_source(tar); ctx.paint_with_alpha(0.85); ctx.new_path(); ctx.restore()
    ctx.set_line_width(3); ctx.set_source_rgba(0, 0, 0, 0.25)
    for k in range(1, 6):
        yy = -Hh + 40 + k * (Hh - 40) / 6; ctx.move_to(-L + 20, yy); ctx.line_to(L - 20, yy); ctx.stroke()
    ctx.set_line_width(5); ctx.set_source_rgba(1, 0.9, 0.7, 0.35)
    for yy in (-Hh + 40, -Hh - 50):
        ctx.move_to(-L + 60, yy); ctx.line_to(L - 60, yy); ctx.stroke()
    if window > 0:
        rr(ctx, -120, -Hh - 140, 240, 40, 8); ctx.set_source_rgba(*hx('#2a1c10', window)); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_ADD); glow(ctx, 0, -Hh - 120, 120, '#ffd877', 0.2 * window); ctx.set_operator(cairo.OPERATOR_OVER)
    # porte sur le côté
    rr(ctx, 150, -Hh - 110, 130, 150, 10); ctx.set_source_rgba(*hx('#2a1c10')); ctx.fill()
    ctx.save(); ctx.translate(150, -Hh + 40); ctx.rotate(-PI / 2 * door * 0)
    if door < 1:
        rr(ctx, 0, -150, 130, 150 * (1 - door), 10); ctx.set_source(lg(0, -150, 0, 0, [(0, '#a8743e', 1), (1, '#7a5028', 1)])); ctx.fill_preserve(); _outline(ctx, 2.5)
    ctx.restore()
    if door > 0:   # rampe
        ctx.move_to(150, -Hh + 40); ctx.line_to(280, -Hh + 40); ctx.line_to(420 + 120 * door, 40); ctx.line_to(330 + 120 * door, 40); ctx.close_path()
        ctx.set_source_rgba(*hx('#8a5a30', door)); ctx.fill_preserve(); _outline(ctx, 2.5)
    ctx.restore()
    ctx.restore()

# ================================================================ Abram, Saraï et Lot (épisodes 14 et suivants)
def draw_abram(ctx, x, y, s, t, facing=1, emotion='calme', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0):
    """Abram (Abraham), « âgé de soixante-quinze ans » quand il quitte Charan (Genèse 12.4). Plans taille.
    Fiche : peau #A86B45, cheveux poivre et sel (#9A948A → #5E5850), longue barbe grise (#D8D4CC → #A8A298),
    grands yeux bruns, tunique de tissu rouge garance (#A8483A → #823428, col #E8D8B0), ceinture de corde ; souvent avec son bâton."""
    _human(ctx, x, y, s, t, facing, emotion, ph, pose, look, lid, blink, talk, '#a86b45', ('#9a948a', '#5e5850'),
           ('#a8483a', '#823428', '#e8d8b0', '#a8483a', '#a8483a'), False, tilt, 'tissu', 'court', ('#d8d4cc', '#a8a298'))

def draw_sarai(ctx, x, y, s, t, facing=1, emotion='joie', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0):
    """Saraï (Sara), femme d'Abram (Genèse 12.5). Plans taille.
    Fiche : peau #C68A5E, longs cheveux brun sombre striés d'argent (#7A6A60 → #3A2A22), fleur dans les cheveux,
    tunique de tissu bleu sarcelle (#3F8A8A → #2A6A6A, col #F2E0C0)."""
    _human(ctx, x, y, s, t, facing, emotion, ph, pose, look, lid, blink, talk, '#c68a5e', ('#7a6a60', '#3a2a22'),
           ('#3f8a8a', '#2a6a6a', '#f2e0c0', '#3f8a8a', '#3f8a8a'), True, tilt, 'tissu')

def draw_lot(ctx, x, y, s, t, facing=1, emotion='joie', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0):
    """Lot, « fils du frère » d'Abram (Genèse 12.5), plus jeune. Plans taille.
    Fiche : peau #8D5A3B, cheveux bouclés noirs (#2A1A12 → #140C08), courte barbe noire, tunique de tissu sable (#C9A24A → #A07A2A, col #6A4A2A)."""
    _human(ctx, x, y, s, t, facing, emotion, ph, pose, look, lid, blink, talk, '#8d5a3b', ('#2a1a12', '#140c08'),
           ('#c9a24a', '#a07a2a', '#6a4a2a', '#c9a24a', '#c9a24a'), False, tilt, 'tissu', 'boucles', ('#2a1a12', '#140c08'))

# ================================================================ Isaac, Rebecca, leurs fils (épisodes 17 et suivants)
def _man(ctx, x, y, s, t, skin, hair, tun, facing, emotion, ph, pose, look, lid, blink, talk, tilt, style='court', beard=None, outfit='tissu'):
    _human(ctx, x, y, s, t, facing, emotion, ph, pose, look, lid, blink, talk, skin, hair, (tun[0], tun[1], tun[2], tun[0], tun[0]), False, tilt, outfit, style, beard)

def draw_isaac(ctx, x, y, s, t, age='jeune', facing=1, emotion='joie', ph=0.0, pose='down', look=(0.3, 0.0), lid=None, blink=True, tilt=0.0, talk=0.0):
    """Isaac, fils d'Abraham et de Sara (Genèse 21.3). Plans taille.
    Fiche : peau #C68A5E, tunique bleu ciel (#5F8AD6 → #3E5E9E, col #F2E0C0), ceinture de corde.
    age : 'jeune' (le jeune homme de Genèse 22 : cheveux bouclés brun foncé #4A3022 → #2A1A12, sans barbe),
    'adulte' (Genèse 24 : même chevelure, courte barbe brune), 'vieux' (Genèse 27-28 : cheveux et longue barbe
    blancs ; yeux fermés car « il ne voyait plus », Genèse 27.1)."""
    hair = ('#f0eee8', '#cfcac0') if age == 'vieux' else ('#4a3022', '#2a1a12')
    beard = {'jeune': None, 'adulte': ('#4a3022', '#2a1a12', 'court'), 'vieux': ('#f6f4ee', '#d6d2c8')}[age]
    if lid is None: lid = 0.0 if age == 'vieux' else 1.0
    if age == 'vieux': blink = False
    _man(ctx, x, y, s, t, '#c68a5e', hair, ('#5f8ad6', '#3e5e9e', '#f2e0c0'), facing, emotion, ph, pose, look, lid, blink, talk, tilt,
         'boucles' if age != 'vieux' else 'court', beard)

def draw_voile(ctx, x, y, s, u=1.0, col='#f6e8d0'):
    """Voile posé sur la tête (même repère que les personnages : (x, y) = centre de la tête). u : il descend (0..1)."""
    if u <= 0: return
    ctx.save(); ctx.translate(x, y - (1 - ease(u)) * 150 * s); ctx.scale(s, s)
    def path():
        ctx.move_to(-104, 40); ctx.curve_to(-132, -90, -60, -142, 4, -140); ctx.curve_to(74, -142, 134, -92, 106, 40)
        ctx.curve_to(150, 130, 160, 220, 148, 290); ctx.curve_to(112, 290, 96, 240, 94, 180); ctx.curve_to(96, 60, 92, -20, 76, -46)
        ctx.curve_to(40, -82, -40, -82, -74, -46); ctx.curve_to(-92, -20, -96, 60, -92, 180); ctx.curve_to(-96, 240, -112, 290, -148, 290)
        ctx.curve_to(-160, 220, -150, 130, -104, 40); ctx.close_path()
    path(); ctx.set_source_rgba(*hx(col, 0.93 * clamp(u * 2))); ctx.fill_preserve(); _outline(ctx, 2.5)
    ctx.set_line_width(9); ctx.set_source_rgba(*hx('#c9a24a', clamp(u * 2))); ctx.move_to(-78, -52); ctx.curve_to(-40, -92, 40, -92, 80, -52); ctx.stroke()
    ctx.restore()

def draw_rebecca(ctx, x, y, s, t, age='jeune', facing=1, emotion='joie', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0, voile=0.0):
    """Rebecca, femme d'Isaac (Genèse 24). Plans taille.
    Fiche : peau #A86B45, longs cheveux noirs (#2E1C14 → #160C08 ; striés de gris quand elle est mère, age='mere'),
    fleur dans les cheveux, tunique de tissu safran (#E8913A → #B86A24, col #FFF0D0). voile (0..1) : voile clair (24.65)."""
    hair = ('#2e1c14', '#160c08') if age == 'jeune' else ('#6a5a52', '#2e221c')
    _human(ctx, x, y, s, t, facing, emotion, ph, pose, look, lid, blink, talk, '#a86b45', hair,
           ('#e8913a', '#b86a24', '#fff0d0', '#e8913a', '#e8913a'), True, tilt, 'tissu')
    if voile > 0:
        draw_voile(ctx, x, y + math.sin(t * 1.6 + ph) * 3 * s, s, voile)

def draw_serviteur(ctx, x, y, s, t, facing=1, emotion='calme', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0):
    """Le serviteur d'Abraham, « le plus ancien de sa maison, l'intendant de tous ses biens » (Genèse 24.2 ; le chapitre ne le nomme pas).
    Fiche : peau #8D5A3B, cheveux courts gris (#8A847A → #55504A) avec bandeau, courte barbe grise,
    tunique brun olive (#8A7442 → #64522C, col #E8D8B0)."""
    _man(ctx, x, y, s, t, '#8d5a3b', ('#8a847a', '#55504a'), ('#8a7442', '#64522c', '#e8d8b0'), facing, emotion, ph, pose, look, lid, blink, talk, tilt,
         'bandeau', ('#c9c4bc', '#9a948a', 'court'))

def _fur(ctx, x, y, rx, ry, seed=2, col=('#8a6a4a', '#b8946a')):
    """Touffe de poil de chèvre (Genèse 27.16)."""
    v = seeded(36, seed)
    ellipse_path(ctx, x, y, rx, ry); ctx.set_source_rgba(*hx(col[0])); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(4)
    for i in range(18):
        a, b = v[i * 2], v[i * 2 + 1]; px = x + (a - 0.5) * 1.8 * rx; py = y + (b - 0.5) * 1.8 * ry
        ctx.set_source_rgba(*hx(col[i % 2])); ctx.move_to(px, py); ctx.line_to(px + (a - 0.5) * 16, py + 12); ctx.stroke()

def hand_pos(sx, a1, a2):
    """Position locale d'une main d'un personnage (sx = -136 ou +136 : épaule)."""
    ex, ey = sx + math.sin(a1) * 150, 178 + math.cos(a1) * 150
    return ex + math.sin(a1 + a2) * 138, ey + math.cos(a1 + a2) * 138

def draw_esau(ctx, x, y, s, t, facing=1, emotion='joie', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0):
    """Ésaü, fils aîné d'Isaac : « entièrement roux », « velu », « habile chasseur, un homme des champs » (Genèse 25.25-27 ; 27.11).
    Fiche : peau #C68A5E, cheveux bouclés et barbe courte roux (#C8602A → #8A3A18), bras velus (poils roux),
    tunique vert forêt (#6A7A3A → #4A5A24, col #D9C9A0)."""
    _man(ctx, x, y, s, t, '#c68a5e', ('#c8602a', '#8a3a18'), ('#6a7a3a', '#4a5a24', '#d9c9a0'), facing, emotion, ph, pose, look, lid, blink, talk, tilt,
         'boucles', ('#c8602a', '#8a3a18', 'court'))
    ctx.save(); ctx.translate(x, y + math.sin(t * 1.6 + ph) * 3 * s); ctx.scale(facing * s, s)
    p = _pose(pose); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(4); ctx.set_source_rgba(*hx('#a84a1c', 0.95))
    for sx, a1, a2 in ((-136, p[0], p[1]), (136, p[2], p[3])):
        ex, ey = sx + math.sin(a1) * 150, 178 + math.cos(a1) * 150; hx_, hy_ = hand_pos(sx, a1, a2)
        for i in range(9):
            u = 0.12 + 0.092 * i; px, py = lerp(ex, hx_, u), lerp(ey, hy_, u)
            d = 24 if i % 2 else -24
            ctx.move_to(px + d * 0.55, py); ctx.line_to(px + d * 1.15, py - 12); ctx.stroke()
    ctx.restore()

def draw_jacob(ctx, x, y, s, t, age='jeune', facing=1, emotion='joie', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0, poil=0.0, habit=False):
    """Jacob, frère jumeau d'Ésaü, « homme tranquille, qui restait sous les tentes » (Genèse 25.27). Plans taille.
    Fiche : peau #C68A5E, cheveux lisses brun noir (#3A2418 → #1E120C), tunique violet indigo (#7A62B0 → #54408A, col #F2E0C0).
    age : 'jeune' (sans barbe), 'adulte' (courte barbe brune), 'vieux' (cheveux et longue barbe gris blanc, Genèse 37).
    poil (0..1) : peaux de chevreaux sur les mains et le cou (Genèse 27.16)."""
    hair = ('#d8d4cc', '#a8a298') if age == 'vieux' else ('#3a2418', '#1e120c')
    beard = {'jeune': None, 'adulte': ('#3a2418', '#1e120c', 'court'), 'vieux': ('#eeece6', '#c8c2b6')}[age]
    tun = ('#6a7a3a', '#4a5a24', '#d9c9a0') if habit else ('#7a62b0', '#54408a', '#f2e0c0')   # habit : les vêtements d'Ésaü (27.15)
    _man(ctx, x, y, s, t, '#c68a5e', hair, tun, facing, emotion, ph, pose, look, lid, blink, talk, tilt, 'court', beard)
    if poil > 0:
        ctx.save(); ctx.translate(x, y + math.sin(t * 1.6 + ph) * 3 * s); ctx.scale(facing * s, s)
        p = _pose(pose); ctx.push_group()
        for k, (sx, a1, a2) in enumerate(((-136, p[0], p[1]), (136, p[2], p[3]))):
            hx_, hy_ = hand_pos(sx, a1, a2); _fur(ctx, hx_, hy_, 40, 34, seed=3 + k)
        _fur(ctx, 0, 112, 46, 24, seed=7)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(clamp(poil))
        ctx.restore()

def draw_joseph(ctx, x, y, s, t, facing=1, emotion='joie', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0, tunique=True):
    """Joseph, fils de Jacob (Israël), « âgé de dix-sept ans » (Genèse 37.2). Plans taille.
    Fiche : peau #C68A5E, cheveux bouclés brun (#5A3A22 → #2E1C10), sans barbe, grands yeux bruns,
    « tunique de plusieurs couleurs » (rouge, orange, jaune, vert, bleu, violet, col crème) ;
    tunique=False : simple vêtement de dessous en lin écru (après 37.23)."""
    _man(ctx, x, y, s, t, '#c68a5e', ('#5a3a22', '#2e1c10'), ('#e6d8bc', '#c4b292', '#a8967a'), facing, emotion, ph, pose, look, lid, blink, talk, tilt,
         'boucles', None, 'couleurs' if tunique else 'tissu')

FRERES = [   # peau, cheveux, tunique (clair, sombre, col), coiffure, barbe courte
    ('#a86b45', ('#3a2418', '#1e120c'), ('#a86a3a', '#7a4a24', '#e8d8b0'), 'court', True),
    ('#8d5a3b', ('#2a1a12', '#140c08'), ('#7a8a4a', '#566428', '#d9c9a0'), 'bandeau', True),
    ('#c68a5e', ('#5a3a28', '#3a2418'), ('#b05a4a', '#86382c', '#f2e0c0'), 'boucles', True),
    ('#a86b45', ('#4a3022', '#2a1a12'), ('#5a7a8a', '#3a5666', '#e8d8b0'), 'court', False),
    ('#c68a5e', ('#2a1a12', '#140c08'), ('#c9a24a', '#9a7a2a', '#6a4a2a'), 'boucles', False),
    ('#8d5a3b', ('#3a2418', '#1e120c'), ('#8a5a7a', '#66385a', '#f2e0c0'), 'bandeau', False),
]

def draw_frere(ctx, k, x, y, s, t, facing=1, emotion='calme', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0):
    """Les frères de Joseph (Genèse 37) : k = 0..5, tuniques de couleurs terre (brun, olive, brique, bleu gris, sable, prune)."""
    skin, hair, tun, style, barbe = FRERES[k % len(FRERES)]
    _man(ctx, x, y, s, t, skin, hair, tun, facing, emotion, ph, pose, look, lid, blink, talk, tilt, style, (hair[0], hair[1], 'court') if barbe else None)

# ---------------------------------------------------------------- accessoires : chameau, cruche, arc
def draw_cruche(ctx, x, y, s, ang=0.0, eau=0.0, t=0.0):
    """Cruche de terre cuite ; eau (0..1) : filet d'eau qui coule par le col (ang penche la cruche)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(-22, -62); ctx.curve_to(-26, -44, -62, -30, -62, 14); ctx.curve_to(-62, 58, -30, 72, 0, 72); ctx.curve_to(30, 72, 62, 58, 62, 14)
    ctx.curve_to(62, -30, 26, -44, 22, -62); ctx.close_path()
    ctx.set_source(lg(-60, -60, 60, 70, [(0, '#d8884a', 1), (1, '#9a5228', 1)])); ctx.fill_preserve(); _outline(ctx, 3.5)
    ctx.set_line_width(9); ctx.set_source_rgba(*hx('#a85c30')); ctx.move_to(22, -52); ctx.curve_to(66, -60, 76, -14, 52, -8); ctx.stroke()
    ellipse_path(ctx, 0, -64, 28, 9); ctx.set_source_rgba(*hx('#7a3c1c')); ctx.fill_preserve(); _outline(ctx, 3)
    ctx.set_line_width(6); ctx.set_source_rgba(*hx('#f2c890', 0.8)); ctx.move_to(-56, 4); ctx.curve_to(-20, 16, 20, 16, 56, 4); ctx.stroke()
    ctx.restore()
    if eau > 0:
        mx, my = x + math.sin(ang) * 64 * s, y - math.cos(ang) * 64 * s
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for w_, al, col in ((16, 0.55, '#7fd0e0'), (6, 0.9, '#e8fbff')):
            ctx.set_line_width(w_ * s); ctx.set_source_rgba(*hx(col, al * eau))
            ctx.move_to(mx, my); ctx.curve_to(mx + math.sin(ang) * 46 * s, my, mx + math.sin(ang) * 60 * s, my + 50 * s, mx + math.sin(ang) * 66 * s + 3 * math.sin(t * 23), my + 130 * s); ctx.stroke()

def draw_chameau(ctx, x, y, s, t, facing=1, ph=0.0, walk=0.0, kneel=0.0, drink=0.0, blink=True, emotion='calme', charge=True, col=('#d9a866', '#b6803f')):
    """Chameau (Genèse 24.10) : (x, y) = au sol sous le milieu du corps ; longueur ~520*s, hauteur ~470*s.
    kneel (0..1) : agenouillé (24.11) ; drink (0..1) : tête baissée vers l'abreuvoir ; charge : couverture colorée."""
    ctx.save(); ctx.translate(x, y); ctx.scale(facing * s, s)
    bob = abs(math.sin(t * 4 + ph)) * 7 * walk + math.sin(t * 1.3 + ph) * 3
    k = ease(kneel); by = -230 + 150 * k - bob
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    legs = [(-120, 0.0, 1), (100, PI, 1), (-76, PI, 0), (142, 0.0, 0)]
    for lx, phase, far in legs:
        sw = math.sin(t * 4 + ph + phase) * 26 * walk
        c = col[1] if far else col[0]
        kx, ky = lerp(lx + sw * 0.4, lx + 52, k), lerp((by + 0) * 0.5 + 20, -34, k)
        fx, fy = lerp(lx + sw, lx - 26, k), lerp(-10, -12, k)
        for w_, cc in ((40, INK), (33, c)):
            ctx.set_line_width(w_); ctx.set_source_rgba(*hx(cc, 0.45 if cc == INK else 1))
            ctx.move_to(lx, by + 40); ctx.line_to(kx, ky); ctx.line_to(fx, fy); ctx.stroke()
        ellipse_path(ctx, fx + 6, -8, 27, 13); ctx.set_source_rgba(*hx('#7a5430')); ctx.fill()
    ctx.set_line_width(12); ctx.set_source_rgba(*hx(col[1])); ctx.move_to(-168, by - 10)
    ctx.curve_to(-205, by + 10, -200 + 8 * math.sin(t * 2 + ph), by + 50, -206 + 10 * math.sin(t * 2 + ph), by + 76); ctx.stroke()
    # corps et bosse
    ctx.move_to(-180, by); ctx.curve_to(-178, by - 58, -132, by - 66, -100, by - 70); ctx.curve_to(-58, by - 156, 14, by - 156, 56, by - 72)
    ctx.curve_to(104, by - 58, 166, by - 52, 180, by - 8); ctx.curve_to(186, by + 62, 110, by + 78, 0, by + 76); ctx.curve_to(-116, by + 78, -186, by + 58, -180, by)
    ctx.close_path(); ctx.set_source(lg(0, by - 150, 0, by + 80, [(0, col[0], 1), (1, col[1], 1)])); ctx.fill_preserve(); _outline(ctx, 3.5)
    if charge:
        ctx.move_to(-96, by - 74); ctx.curve_to(-58, by - 160, 14, by - 160, 52, by - 74); ctx.line_to(66, by + 8); ctx.line_to(-108, by + 8); ctx.close_path()
        ctx.set_source_rgba(*hx('#a8483a')); ctx.fill_preserve(); _outline(ctx, 3)
        for i, cc in enumerate(('#f6c453', '#3f8a8a', '#f2e0c0')):
            ctx.set_line_width(9); ctx.set_source_rgba(*hx(cc)); ctx.move_to(-102 + 2 * i, by - 52 + i * 22); ctx.line_to(58 + i * 2, by - 52 + i * 22); ctx.stroke()
        for i in range(8):
            px = -100 + i * 22; ctx.arc(px, by + 22 + 3 * math.sin(t * 5 + i), 7, 0, 2 * PI); ctx.set_source_rgba(*hx('#f6c453')); ctx.fill()
    # cou et tête
    d = ease(drink)
    hx_, hy_ = lerp(268, 300, d), lerp(by - 168, -70, d) + 4 * math.sin(t * 1.5 + ph)
    for w_, cc in ((74, INK), (66, col[0])):
        ctx.set_line_width(w_); ctx.set_source_rgba(*hx(cc, 0.45 if cc == INK else 1))
        ctx.move_to(150, by - 6); ctx.curve_to(262, by + 40 + 40 * d, lerp(236, 300, d), lerp(by - 80, by + 20, d), hx_ - 8, hy_); ctx.stroke()
    ctx.save(); ctx.translate(hx_, hy_); ctx.rotate(0.5 * d)
    for ex in (-30, -6):
        ellipse_path(ctx, ex, -44, 10, 22, -0.4); ctx.set_source_rgba(*hx(col[1])); ctx.fill_preserve(); _outline(ctx, 2)
    ellipse_path(ctx, 0, -6, 52, 42); ctx.set_source_rgba(*hx(col[0])); ctx.fill_preserve(); _outline(ctx, 3)
    ellipse_path(ctx, 42, 8, 40, 28, 0.12); ctx.set_source_rgba(*hx('#ecc896')); ctx.fill_preserve(); _outline(ctx, 2.5)
    eye(ctx, 6, -16, 17, t, ph=ph, look=(0.5, 0.0), emotion=emotion, blink=blink, iris=HUMAN_IRIS)
    brow(ctx, 6, -40, 24, emotion, col=col[1])
    ctx.arc(62, 0, 4, 0, 2 * PI); ctx.set_source_rgba(*hx('#5a3a22')); ctx.fill()
    ctx.set_line_width(4); ctx.set_source_rgba(*hx('#5a3a22')); ctx.move_to(32, 20); ctx.curve_to(44, 28, 58, 26, 68, 18); ctx.stroke()
    blush(ctx, -10, 8, 14, 0.45)
    ctx.restore()
    ctx.restore()

def draw_arc(ctx, x, y, s, ang=0.0, carquois=True):
    """Arc et carquois d'Ésaü (Genèse 27.3)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if carquois:
        ctx.save(); ctx.translate(-70, 20); ctx.rotate(-0.4)
        rr(ctx, -26, -80, 52, 180, 18); ctx.set_source_rgba(*hx('#8a5a30')); ctx.fill_preserve(); _outline(ctx, 2.5)
        for i in (-12, 0, 12):
            ctx.set_line_width(6); ctx.set_source_rgba(*hx('#d9b878')); ctx.move_to(i, -80); ctx.line_to(i * 1.4, -140); ctx.stroke()
            ctx.move_to(i * 1.4, -148); ctx.line_to(i * 1.4 - 10, -122); ctx.line_to(i * 1.4 + 10, -122); ctx.close_path(); ctx.set_source_rgba(*hx('#c8482a')); ctx.fill()
        ctx.restore()
    ctx.set_line_width(14); ctx.set_source_rgba(*hx('#7a4f2a')); ctx.move_to(0, -170); ctx.curve_to(90, -110, 90, 110, 0, 170); ctx.stroke()
    ctx.set_line_width(3); ctx.set_source_rgba(*hx('#f2ead8')); ctx.move_to(0, -170); ctx.line_to(0, 170); ctx.stroke()
    ctx.restore()


def draw_ane(ctx, x, y, s, t, facing=1, ph=0.0, walk=0.0, graze=0.0, emotion='joie', sac=True):
    """Âne de voyage (Genèse 22.3 : « sella son âne »).
    Fiche : poil gris-brun #9A8A7C (ombre #7D6E62), museau et ventre crème #E6DACA, longues oreilles (intérieur rose brun),
    crinière courte et houppe de queue brun foncé #4A3A30, sabots #2A201A, tapis de selle rouge brique #B0503A à liseré crème.
    (x, y) = le sol sous le corps ; ≈ 330*s de long, 330*s de haut."""
    ctx.save(); ctx.translate(x, y); ctx.scale(facing * s, s)
    br = math.sin(t * 2.0 + ph) * 2.5
    for k, lx in enumerate((-86, -50, 46, 82)):
        sw = math.sin(t * 7 + ph + k * PI + (0.6 if k > 1 else 0)) * 0.3 * walk
        _leg(ctx, lx, -112, 0, 24, '#8a7b6e' if k % 2 else '#75665a', sw, hoof='#2a201a')
    ta = math.sin(t * 3.0 + ph) * 0.12
    ctx.save(); ctx.translate(-122, -165 + br); ctx.rotate(0.35 + ta)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(13); ctx.set_source_rgba(*hx('#8a7b6e')); ctx.move_to(0, 0); ctx.line_to(-6, 74); ctx.stroke()
    ellipse_path(ctx, -7, 88, 13, 22); ctx.set_source_rgba(*hx('#4a3a30')); ctx.fill(); ctx.restore()
    ellipse_path(ctx, -18, -150 + br, 118, 66); ctx.set_source(lg(0, -216, 0, -84, [(0, '#a6968a', 1), (1, '#7d6e62', 1)])); ctx.fill_preserve(); _outline(ctx, 3)
    ellipse_path(ctx, -10, -112 + br, 76, 22); ctx.set_source_rgba(*hx('#e6daca', 0.9)); ctx.fill()
    if sac:
        rr(ctx, -74, -222 + br, 110, 84, 18); ctx.set_source_rgba(*hx('#b0503a')); ctx.fill_preserve(); _outline(ctx, 2.6)
        ctx.set_line_width(7); ctx.set_source_rgba(*hx('#ecdcb4')); ctx.move_to(-70, -156 + br); ctx.line_to(32, -156 + br); ctx.stroke()
    nod = math.sin(t * 7 + ph) * 4 * walk + 70 * graze
    # encolure
    ctx.move_to(46, -196 + br); ctx.curve_to(86, -240, 104, -268 + nod, 128, -276 + nod)
    ctx.line_to(158, -226 + nod); ctx.curve_to(128, -190, 108, -140, 78, -128 + br); ctx.close_path()
    ctx.set_source_rgba(*hx('#94857a')); ctx.fill_preserve(); _outline(ctx, 2.8)
    ctx.set_line_width(14); ctx.set_source_rgba(*hx('#4a3a30')); ctx.move_to(58, -208 + br); ctx.curve_to(90, -246, 104, -272 + nod, 128, -282 + nod); ctx.stroke()
    ctx.save(); ctx.translate(146, -254 + nod); ctx.rotate(0.28 + 0.5 * graze)
    for k, (ex, a) in enumerate(((-22, -0.42), (10, 0.1))):
        ctx.save(); ctx.translate(ex, -30); ctx.rotate(a + 0.12 * math.sin(t * 2.3 + ph + 2 * k))
        ellipse_path(ctx, 0, -40, 15, 48); ctx.set_source_rgba(*hx('#94857a')); ctx.fill_preserve(); _outline(ctx, 2.5)
        ellipse_path(ctx, 0, -38, 7, 34); ctx.set_source_rgba(*hx('#c99a8c')); ctx.fill(); ctx.restore()
    ellipse_path(ctx, 6, 2, 44, 38); ctx.set_source_rgba(*hx('#9a8a7c')); ctx.fill_preserve(); _outline(ctx, 2.8)
    ellipse_path(ctx, 34, 20, 34, 25); ctx.set_source_rgba(*hx('#e6daca')); ctx.fill_preserve(); _outline(ctx, 2.6)
    ctx.set_source_rgba(*hx('#4a3a30')); ctx.arc(52, 14, 4.5, 0, 2 * PI); ctx.fill()
    ctx.set_line_width(3); ctx.move_to(28, 34); ctx.curve_to(36, 40, 46, 38, 52, 33); ctx.stroke()
    eye(ctx, -2, -8, 12, t, ph=ph, look=(0.4, 0.1), emotion=emotion)
    brow(ctx, -2, -26, 14, emotion, col='#4a3a30')
    ctx.restore()
    ctx.restore()


def draw_belier(ctx, x, y, s, t, facing=1, ph=0.0, emotion='surprise', walk=0.0, graze=0.0):
    """Bélier (Genèse 22.13) : le mouton de la série avec deux grandes cornes enroulées, brun clair #B98A52."""
    draw_mouton(ctx, x, y, s, t, facing=facing, emotion=emotion, ph=ph, walk=walk, graze=graze)
    ctx.save(); ctx.translate(x, y); ctx.scale(facing * s, s)
    br = math.sin(t * 2.0 + ph) * 2
    hy = -34 + br + 34 * graze
    ctx.translate(92, hy); ctx.rotate(0.5 * graze)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for sd in (-1, 1):
        pts = []
        for i in range(34):
            u = i / 33.0
            a = -PI * 0.83 + u * 2.0 * PI * 0.9
            r = 36 * (1 - 0.55 * u)
            pts.append((sd * (60 + math.cos(a) * r), -18 + math.sin(a) * r))
        for w, col in ((20, '#5a3a20'), (15, '#b98a52')):
            ctx.set_line_width(w); ctx.set_source_rgba(*hx(col))
            ctx.move_to(*pts[0])
            for p in pts[1:]: ctx.line_to(*p)
            ctx.stroke()
        ctx.set_line_width(2.5); ctx.set_source_rgba(*hx('#7a5430'))
        for i in range(4, 30, 4):
            px, py = pts[i]; ctx.move_to(px - 6, py - 4); ctx.line_to(px + 6, py + 4); ctx.stroke()
    ctx.restore()


def draw_chevreau(ctx, x, y, s, t, facing=1, ph=0.0, hop=0.0):
    """Chevreau (Genèse 27.9) : poil caramel #B9824A à ventre crème, petites cornes, oreilles longues, grands yeux.
    (x, y) = le sol sous le corps ; ≈ 200*s de long."""
    ctx.save(); ctx.translate(x, y - abs(math.sin(t * 5 + ph)) * 34 * hop); ctx.scale(facing * s, s)
    for k, lx in enumerate((-48, -24, 30, 52)):
        _leg(ctx, lx, -62, 0, 15, '#a06c3a' if k % 2 else '#8a5a2e', math.sin(t * 8 + ph + k * PI) * 0.25 * hop, hoof='#2a201a')
    ellipse_path(ctx, -2, -76, 72, 42); ctx.set_source(lg(0, -118, 0, -34, [(0, '#c99258', 1), (1, '#a8743f', 1)])); ctx.fill_preserve(); _outline(ctx, 3)
    ellipse_path(ctx, 2, -52, 46, 14); ctx.set_source_rgba(*hx('#f0e0c4')); ctx.fill()
    ctx.move_to(-70, -92); ctx.curve_to(-92, -122, -78, -128, -60, -104); ctx.set_source_rgba(*hx('#a8743f')); ctx.fill_preserve(); _outline(ctx, 2.5)
    ctx.move_to(38, -96); ctx.curve_to(52, -136, 66, -140, 80, -132); ctx.line_to(84, -102); ctx.curve_to(72, -86, 56, -74, 46, -72); ctx.close_path()
    ctx.set_source_rgba(*hx('#b9824a')); ctx.fill_preserve(); _outline(ctx, 2.6)
    ctx.save(); ctx.translate(80, -132); ctx.rotate(math.sin(t * 2.2 + ph) * 0.06)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9); ctx.set_source_rgba(*hx('#e8d8b0'))
    for hx0 in (-10, 14): ctx.move_to(hx0, -24); ctx.curve_to(hx0 - 4, -44, hx0 - 14, -48, hx0 - 18, -46); ctx.stroke()
    for sd in (-1, 1):
        ctx.save(); ctx.translate(sd * 28, -10); ctx.rotate(sd * (0.45 + 0.15 * math.sin(t * 3 + ph + sd)))
        ellipse_path(ctx, sd * 20, 0, 26, 10); ctx.set_source_rgba(*hx('#a8743f')); ctx.fill_preserve(); _outline(ctx, 2.2); ctx.restore()
    ellipse_path(ctx, 0, 0, 34, 32); ctx.set_source_rgba(*hx('#c99258')); ctx.fill_preserve(); _outline(ctx, 2.8)
    ellipse_path(ctx, 6, 14, 22, 15); ctx.set_source_rgba(*hx('#f0e0c4')); ctx.fill()
    eye(ctx, -11, -7, 9.5, t, ph=ph, look=(0.3, 0.1)); eye(ctx, 15, -7, 9.5, t, ph=ph, look=(0.3, 0.1))
    ctx.set_source_rgba(*hx('#7a4a3a')); ellipse_path(ctx, 8, 9, 6, 4); ctx.fill()
    ctx.set_line_width(2.5); ctx.move_to(2, 18); ctx.curve_to(6, 22, 11, 22, 15, 18); ctx.stroke()
    ctx.restore()
    ctx.restore()

# ---------------------------------------------------------------- épisode 25 : les Ismaélites ; épisode 26 : les officiers de Pharaon
def draw_ismaelite(ctx, x, y, s, t, facing=1, emotion='calme', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0):
    """Un marchand ismaélite de la caravane de Galaad (Genèse 37.25-28). Plans taille.
    Fiche : peau #8D5A3B, courte barbe noire (#2A1A12 → #140C08), tunique de lin crème (#F2EAD8 → #C9B48A, col #8A5A2A),
    foulard de tête crème rayé de brun (#E9DFC8 / #B8884A) retenu par un cordon brun foncé (#3A2A1E), pans qui retombent sur les épaules."""
    _man(ctx, x, y, s, t, '#8d5a3b', ('#2a1a12', '#140c08'), ('#f2ead8', '#c9b48a', '#8a5a2a'), facing, emotion, ph, pose, look, lid, blink, talk, tilt,
         'court', ('#2a1a12', '#140c08', 'court'))
    ctx.save(); ctx.translate(x, y + math.sin(t * 1.6 + ph) * 3 * s); ctx.scale(facing * s, s); ctx.rotate(tilt + 0.03 * math.sin(t * 1.1 + ph))
    for sd in (-1, 1):   # pans qui retombent sur les épaules
        ctx.move_to(sd * 100, 20); ctx.curve_to(sd * 124, 70, sd * 128, 130, sd * 106, 176); ctx.line_to(sd * 70, 150)
        ctx.curve_to(sd * 82, 110, sd * 84, 70, sd * 90, 34); ctx.close_path()
        ctx.set_source(lg(0, 20, 0, 176, [(0, '#efe6d0', 1), (1, '#d3c09a', 1)])); ctx.fill_preserve(); _outline(ctx, 2.5)
    ctx.move_to(-102, 24); ctx.curve_to(-120, -100, -56, -146, 0, -144); ctx.curve_to(56, -146, 120, -100, 102, 24)
    ctx.curve_to(98, -16, 78, -52, 44, -60); ctx.curve_to(10, -54, -30, -54, -56, -60); ctx.curve_to(-84, -50, -98, -18, -102, 24); ctx.close_path()
    ctx.set_source(lg(0, -146, 0, 24, [(0, '#f4ecd8', 1), (1, '#dccaa4', 1)])); ctx.fill_preserve(); _outline(ctx, 2.5)
    ctx.save(); ctx.clip_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*hx('#b8884a', 0.75))
    for k in range(-4, 5): ctx.move_to(k * 28 - 6, -150); ctx.curve_to(k * 34, -110, k * 30, -80, k * 24, -40); ctx.stroke()
    ctx.restore()
    ctx.set_line_width(15); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hx('#3a2a1e'))
    ctx.move_to(-98, -38); ctx.curve_to(-50, -66, 50, -66, 98, -38); ctx.stroke()
    ctx.restore()

def draw_officier(ctx, x, y, s, t, kind='echanson', facing=1, emotion='calme', ph=0.0, pose='down', look=(0.3, 0.0), lid=1.0, blink=True, tilt=0.0, talk=0.0):
    """Un officier de Pharaon, en prison (Genèse 40.1-2) : kind 'echanson' = le chef des échansons (celui qui sert la coupe), 'panetier' = le chef des panetiers. Plans taille.
    Fiche : coiffure égyptienne noire (#1E1A1A → #0C0A0A) coupée droit aux joues, bandeau d'or (#E2B33A) ; visage sans barbe ;
    large collier d'or, de turquoise et de rouge ; échanson : peau #A86B45, tunique de lin blanc (#F6F1E4 → #D9CFBA) ;
    panetier : peau #8D5A3B, tunique de lin ocre clair (#EBCB8E → #C99F58)."""
    if kind == 'echanson': skin, tun = '#a86b45', ('#f6f1e4', '#d9cfba', '#e2b33a')
    else: skin, tun = '#8d5a3b', ('#ebcb8e', '#c99f58', '#e2b33a')
    _man(ctx, x, y, s, t, skin, ('#1e1a1a', '#0c0a0a'), tun, facing, emotion, ph, pose, look, lid, blink, talk, tilt, 'court', None)
    ctx.save(); ctx.translate(x, y + math.sin(t * 1.6 + ph) * 3 * s); ctx.scale(facing * s, s)
    cols = ('#e2b33a', '#2aa6a0', '#c0392b') if kind == 'echanson' else ('#c0392b', '#e2b33a', '#2aa6a0')
    for k, c in enumerate(cols):   # collier large (demi-cercles concentriques)
        ctx.arc(0, 108, 128 - k * 22, 0.12 * PI, 0.88 * PI); ctx.set_line_width(20); ctx.set_line_cap(cairo.LINE_CAP_BUTT); ctx.set_source_rgba(*hx(c)); ctx.stroke()
    ctx.rotate(tilt + 0.03 * math.sin(t * 1.1 + ph))
    ctx.move_to(-110, 112); ctx.curve_to(-126, -20, -100, -132, 0, -138); ctx.curve_to(100, -132, 126, -20, 110, 112); ctx.line_to(86, 112)
    ctx.curve_to(90, 50, 96, 0, 88, -40); ctx.curve_to(60, -62, 20, -66, 0, -62); ctx.curve_to(-20, -66, -60, -62, -88, -40)
    ctx.curve_to(-96, 0, -90, 50, -86, 112); ctx.close_path()
    ctx.set_source(lg(0, -138, 0, 112, [(0, '#2a2424', 1), (1, '#0c0a0a', 1)])); ctx.fill_preserve(); _outline(ctx, 2.5)
    ctx.set_source_rgba(1, 1, 1, 0.14); ellipse_path(ctx, -36, -104, 40, 9, -0.25); ctx.fill()
    ctx.set_line_width(13); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hx('#e2b33a'))
    ctx.move_to(-96, -52); ctx.curve_to(-50, -76, 50, -76, 96, -52); ctx.stroke()
    ctx.restore()
