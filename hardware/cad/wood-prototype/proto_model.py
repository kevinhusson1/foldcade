# SPDX-License-Identifier: CERN-OHL-P-2.0
# Attribution : FoldCade contributors
"""FoldCade : prototype en bois de la borne de 32 pouces, a l'echelle 1. Toutes les cotes sont en mm reels.

Repere : x largeur, y hauteur (sol = 0), z profondeur (facade = 0, mur = -500).
Module (la borne) : u vers l'avant, v vers le haut, comptes depuis l'axe, borne droite.
Chaque planche est un contour 2D (a, b) + des percages + une position : la vue 3D, les plans, la liste
de debit et les verifications sortent tous de cette unique description.
"""
from math import asin, atan2, cos, degrees, hypot, pi, radians, sin

import manifold3d as mf
import numpy as np

# ---- cotes maitresses de la borne de 32 pouces (croquis C, docs/viewer/iter-0012)
W, H, D = 850.0, 950.0, 500.0                 # meuble ferme
AXY, AXZ = 905.0, -255.0                      # axe de retournement
T, t = 18.0, 10.0                             # deux epaisseurs de contreplaque, pas une de plus
SKIN_T, CORE, LIN = 10.0, 20.0, 10.0           # cote du meuble : peau, creux tenu par deux couches de lattes de 10, joue
SIDE = SKIN_T + CORE + LIN
GAP = 5.0                                     # jeu entre la joue et le flanc de la borne : trop etroit pour un doigt
FOOT = 13.0                                   # patin : chute de 10 + feutre de 3
XI, XO = W / 2 - SIDE, W / 2                  # cote du meuble : faces interieure et exterieure
MO, MI = XI - GAP, XI - GAP - T               # flanc de la borne
XG = XO - SKIN_T - CORE / 2                   # milieu du creux
CW = 2 * MI                                   # largeur commune de toutes les traverses de la borne
FLOOR0, FLOOR1 = 42.0, 60.0
UB, UF, VB = -225.0, 212.0, -45.0             # borne : arriere, avant, dessous
TILT, SLOPE = radians(10), radians(6)         # ecran, commandes
FLANK = [(UB, VB), (UF, VB), (UF, 37), (48, 60), (-30, 560), (215, 676), (215, 792), (-160, 792), (UB, 742)]
SCREEN_L = 440.0
K1 = (0.0, 145.0)
K2 = (-SCREEN_L * sin(TILT), 145 + SCREEN_L * cos(TILT))
SKIN = [(30.0, 48.0), K1, K2, (215.0, 676.0), (215.0, 792.0), (-160.0, 792.0), (UB, 742.0), (UB, VB)]    # faces exterieures des panneaux
PIN_U = 185.0                                 # verrous caches, derriere l'axe et a sa hauteur
TRAVEL, PLATE_TRAVEL = 200.0, 240.0
# ecran : Samsung Odyssey G5 S32FG506EU. Hors tout : fiche du revendeur ; le reste est mesure sur la photo arriere, a verifier a la reception
MON = dict(w=714.6, h=418.4, d=45.7, image=(697.3, 392.2), bas=17.7, vesa=184.0, disque=187.0, bosse=(514.0, 5.0, 208.0, 37.0), prises=54.0, bouton=(-90.0, 60.0), casque=(-82.0, 93.0), kg=3.6)
MON_A = 6.3                                   # bas de l'ecran, compte le long de la face depuis le bas du cadre
MON_D = 50.0                                  # du dos du cadre a la traverse : 3 mm de feutre, l'ecran, 1 mm de rondelle
BAR = (110.0, 200.0)                          # traverse : bas et hauteur, le long de la face ; elle laisse libres le bouton et les prises
STRUT_B, STRUT_A = (-38.0, 30.0), (185.0, -185.0)     # rotules du verin : borne, meuble (u, v) ; B reste sous le bord du meuble aux deux repos
STRUT_OUT, STRUT_IN, STRUT_F = 326.0, 206.0, 700.0    # verin a gaz : sorti, rentre (mm), force (N) ; un seul, a droite
HUB_D, HUB_BORE, HUB_R = 80.0, 70.0, 40.0             # moyeu gauche creux (trou, passage), moyeu droit plein (trou)
CLAMP, CLAMP_DEG = (-40.0, -358.0), 55.0               # attache des cables dans le creux gauche, et sa pente
SHELF_TOP, SHELF_D = (343.0, 518.0), 200.0
DOOR_Y0, DOOR_Y1 = 26.0, 948.0
HGX, HGZ = XO + 3.0, 3.0                      # noeud de charniere, a l'angle avant exterieur
RHO = 480.0                                   # peuplier, kg/m3 (fiches vues : 400 a 550)

GROUPS = ("volet", "meuble", "porteD", "porteG", "module", "tiroir", "rail", "verrou", "broche", "loquetD", "loquetG", "plaque", "tube", "tige")
PARTS = {}


def frame(o, ex, ey, ez):
    m = np.eye(4)
    m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = ex, ey, ez, o
    return m


def rect(a, b):
    return [(0, 0), (a, 0), (a, b), (0, b)]


def Tm(v):
    m = np.eye(4)
    m[:3, 3] = v
    return m


def Rx(deg):
    c, s = cos(radians(deg)), sin(radians(deg))
    m = np.eye(4)
    m[1:3, 1:3] = [[c, -s], [s, c]]
    return m


def Rz(deg):
    c, s = cos(radians(deg)), sin(radians(deg))
    m = np.eye(4)
    m[:2, :2] = [[c, -s], [s, c]]
    return m


X, Y, Z = np.eye(3)
MIR = np.diag([-1.0, 1, 1, 1])


def add(name, group, poly, th, M, fr, en, holes=(), ref=None, col="bois", kg=None, equip=False, mirror=False, windows=(), note=("", "")):
    """Une piece plate. holes : (a, b, diametre, libelle) ; windows : contours decoupes ; ref : pieces identiques."""
    for sfx, S in ((("-D", np.eye(4)), ("-G", MIR)) if mirror else (("", np.eye(4)),)):
        g = group.replace("D", "G") if group in ("porteD", "loquetD") and sfx == "-G" else group
        PARTS[name + sfx] = dict(poly=[tuple(map(float, p)) for p in poly], t=float(th), M=S @ M, g=g, fr=fr, en=en, holes=list(holes), windows=[list(w) for w in windows],
                                 ref=ref or name, col=col, kg=kg, equip=equip, note=note)


def rod(name, group, p0, axis, d, L, fr, en, ref=None, col="acier", kg=0.0, equip=False, mirror=False):
    """Un cylindre, du point p0 le long de +axis."""
    ez = {"x": X, "y": Y, "z": Z}[axis]
    ex = {"x": Y, "y": Z, "z": X}[axis]
    poly = [(d / 2 * cos(2 * pi * k / 32), d / 2 * sin(2 * pi * k / 32)) for k in range(32)]
    add(name, group, poly, L, frame(p0, ex, np.cross(ez, ex), ez), fr, en, ref=ref, col=col, kg=kg, equip=equip, mirror=mirror)


mod = lambda x, v, u: np.array([x, AXY + v, AXZ + u])

# ==================================================================== meuble
SIDE_H = H - FOOT
side = lambda u, v: (-AXZ - T - u, AXY - FOOT + v)        # point (u, v) dans le repere du cote : depuis le chant avant, depuis le bas
UA, UZ, YB = -AXZ - T, -AXZ - D + t, FOOT - AXY           # chants avant (237) et arriere (-235), bas du cote


def ccw(q):
    """Contour remis dans le sens direct."""
    a = sum(q[i - 1][0] * q[i][1] - q[i][0] * q[i - 1][1] for i in range(len(q)))
    return [tuple(map(float, k)) for k in (q if a > 0 else q[::-1])]


arc = lambda r, a0, a1, n=40, c=(0.0, 0.0): [(c[0] + r * cos(radians(a0 + (a1 - a0) * i / n)), c[1] + r * sin(radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
box = lambda u0, v0, u1, v1: [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
on_side = lambda q: ccw([side(*k) for k in q])
side_frame = lambda x, s: np.diag([s, 1.0, 1, 1]) @ frame((x, FOOT, -T), -Z, Y, X)       # s = -1 : cote gauche

# chaque cote est un sandwich : joue interieure (elle porte l'axe), deux couches de lattes, peau exterieure vissee en dernier
add("peau", "meuble", rect(D - T - t, SIDE_H), SKIN_T, frame((XO - SKIN_T, FOOT, -T), -Z, Y, X), "Peau du côté (extérieur)", "Side skin (outside)", mirror=True)
RB, AB = hypot(*STRUT_B), degrees(atan2(STRUT_B[1], STRUT_B[0]))
# passage de la rotule : un demi-anneau aux bouts arrondis, qui reste cache derriere le flanc quand la borne est droite
NOTCH = arc(RB + 12.5, AB - 180, AB) + arc(12.5, AB, AB + 180, 16, STRUT_B)[1:-1] + arc(RB - 12.5, AB, AB - 180) + arc(12.5, AB, AB + 180, 16, (-STRUT_B[0], -STRUT_B[1]))[1:-1]
MOUTH = (-68.0, 70.0)                                     # seule ouverture en haut, cote droit : la rotule y passe pendant la rotation, un volet la ferme
FLAP = (-60.0, 42.0)                                      # axe du volet (u, v) : son dessous est au niveau de l'axe
HATCH = box(STRUT_A[0] - 32, STRUT_A[1] - 32, STRUT_A[0] + 36, STRUT_A[1] + 32)
OUTLET = box(-158, -384, -74, -336)
for sfx, sgn, wins, dia, fr, en in (("-D", 1, [NOTCH, HATCH, box(MOUTH[0], FLAP[1] - 9, MOUTH[1], 46)], HUB_R, "Joue du côté droit (intérieur)", "Right side lining (inside)"), ("-G", -1, [OUTLET], HUB_D, "Joue du côté gauche (intérieur)", "Left side lining (inside)")):
    add("joue" + sfx, "meuble", rect(D - T - t, SIDE_H), LIN, side_frame(XI, sgn), fr, en, ref="joue" + sfx, windows=[on_side(w) for w in wins],
        holes=[(*side(0, 0), dia, "axe"), (*side(-PIN_U, 0), 13, "broche")])
STRIPS = [("avant", box(197, YB, UA, 45)), ("arriere", box(UZ, YB, -175, 45)), ("bas", box(-175, YB, 197, YB + 60)), ("mi-bas", box(-175, 319 - AXY, 197, 349 - AXY)), ("mi-haut", box(-175, 488 - AXY, 197, 518 - AXY))]
for sfx, sgn, extra in (("-D", 1, [("haut-1", box(-175, 20, MOUTH[0], 45)), ("haut-2", box(MOUTH[1], 20, 197, 45)), ("trappe", box(150, -250, 197, -205))]), ("-G", -1, [("haut", box(-175, 20, 197, 45))])):
    for nme, q in STRIPS + extra:
        a, b = np.ptp(np.array(q), axis=0)
        for lay in (1, 2):
            add(f"latte-{nme}-{lay}{sfx}", "meuble", on_side(q), t, side_frame(XI + LIN + (lay - 1) * t, sgn), "Latte du côté", "Side strip", ref=f"latte-{max(a, b):.0f}x{min(a, b):.0f}",
                holes=[(*side(-PIN_U, 0), 13, "broche")] if nme == "arriere" and lay == 1 else [])
add("trappe-D", "meuble", on_side([(u - np.sign(u - STRUT_A[0]) * 0.5, v - np.sign(v - STRUT_A[1]) * 0.5) for u, v in HATCH]), LIN, side_frame(XI, 1), "Trappe du vérin", "Strut hatch", ref="trappe", holes=[(*side(*STRUT_A), 10, "verin")])
add("cache-rotule", "meuble", on_side(arc(15, 0, 360, 40, STRUT_A)[:-1]), 1.3, side_frame(XI - 1.3, 1), "Cache de rotule imprimé", "Printed ball stud cap", ref="cache-rotule", col="placage", kg=0.002, windows=[on_side(arc(9, 0, 360, 32, STRUT_A)[:-1])])
add("cache-rotule-face", "meuble", on_side(arc(15, 0, 360, 40, STRUT_A)[:-1]), 0.7, side_frame(XI - 2, 1), "Cache de rotule imprimé", "Printed ball stud cap", ref="cache-rotule", col="placage", kg=0.001)
add("sortie-cables", "meuble", on_side(box(-164, -386, -68, -330)), 2, side_frame(XI - 2, -1), "Sortie des câbles imprimée", "Printed cable outlet", ref="sortie-cables", col="anthracite", kg=0.01, windows=[on_side(box(-154, -383, -78, -340))])
add("traverse-butee", "meuble", rect(2 * XI, 40), T, frame((-XI, AXY + VB - 40, AXZ + UZ), X, Y, Z), "Traverse arrière (butée, borne droite)", "Rear rail (stop, arcade upright)")
add("tampon", "meuble", rect(40, 60), T, frame((XI - 42, AXY - 765, AXZ + UZ), X, Y, Z), "Tampon (butée, borne rangée)", "Pad (stop, arcade stowed)", mirror=True)
add("fond", "meuble", rect(2 * XI, D - T - t), T, frame((-XI, FLOOR0, -T), X, -Z, Y), "Fond", "Floor")
for k, z in (("avant", -T), ("arriere", -D + t + T)):
    add(f"traverse-{k}", "meuble", rect(2 * XI, FLOOR0 - FOOT), T, frame((-XI, FOOT, z - T), X, Y, Z), "Traverse sous le fond", "Rail under the floor", ref="traverse")
VENTS = [(W / 2 + x, y - FOOT, 50, "air") for y in (430, 600) for x in (-240, -80, 80, 240)]
add("dos-meuble", "meuble", rect(W, SIDE_H), t, frame((-XO, FOOT, -D), X, Y, Z), "Dos du meuble", "Cabinet back", holes=[(W / 2, 120, 60, "câble"), *VENTS])
for i, (n, fr, en) in enumerate((("etagere-basse", "Étagère", "Shelf"), ("etagere-haute", "Étagère", "Shelf"))):
    add(n, "meuble", rect(2 * XI, SHELF_D), T, frame((-XI, SHELF_TOP[i] - T, -D + t + SHELF_D), X, -Z, Y), fr, en, ref="etagere", holes=[(45, 165, 40, "câbles")])
for i, z in enumerate((-90.0, -D + 20)):
    add(f"patin-{i + 1}", "meuble", rect(60, 60), FOOT, frame((XO - 65, 0, z + 60), X, -Z, Y), "Patin (chute de 10 + feutre)", "Foot (10 offcut + felt)", ref="patin", mirror=True)
add("porte", "porteD", rect(XO - 1.5, DOOR_Y1 - DOOR_Y0), T, frame((1.5, DOOR_Y0, -T), X, Y, Z), "Porte", "Door", mirror=True)
add("couvre-joint", "porteD", rect(375, 10), t, frame((6, DOOR_Y1 - 10, -T - t), X, Y, Z), "Couvre-joint de porte", "Door top strip", mirror=True)
# loquets des portes : une petite vis en acier tombe du chant du bas dans la gache ; un aimant la souleve a travers le bois
LATCH_X, LATCH_Z, LATCH_DROP = 22.0, -9.0, 8.0
rod("loquet-porte", "loquetD", (LATCH_X, DOOR_Y0 - LATCH_DROP, LATCH_Z), "y", 5, 20, "Loquet de porte : vis M5 × 20", "Door latch: M5 × 20 screw", ref="loquet-porte", kg=0.004, mirror=True)
rod("loquet-porte-tete", "loquetD", (LATCH_X, DOOR_Y0 - LATCH_DROP + 20, LATCH_Z), "y", 9, 3.5, "Loquet de porte : vis M5 × 20", "Door latch: M5 × 20 screw", ref="loquet-porte", kg=0.002, mirror=True)
add("gache-portes", "meuble", rect(90, 17.3), 10.8, frame((-45, 13.2, -0.7), X, -Z, Y), "Gâche des portes, imprimée", "Printed door keeper", col="placage", kg=0.015, holes=[(45 + k * LATCH_X, -LATCH_Z - 0.7, 6.4, "loquet") for k in (-1, 1)])
HINGE_Y = (95.0, 455.0, 815.0)
for i, y in enumerate(HINGE_Y):
    rod(f"noeud-{i + 1}", "meuble", (HGX, y, HGZ), "y", 6, 60, "Charnière 270°", "270° hinge", ref="charniere", kg=0.03, mirror=True)
    add(f"aile-cote-{i + 1}", "meuble", rect(32, 60), 1.5, frame((XO, y, -22), -Z, Y, X), "Charnière 270°", "270° hinge", ref="charniere", col="acier", kg=0.03, mirror=True)
    add(f"aile-porte-{i + 1}", "porteD", rect(32, 60), 1.5, frame((XO - 38, y, 0), X, Y, Z), "Charnière 270°", "270° hinge", ref="charniere", col="acier", kg=0.03, mirror=True)

# ==================================================================== borne : deux flancs + des traverses de meme largeur
fl = lambda u, v: (u - UB, v - VB)                        # point (u, v) dans le repere du flanc
add("flanc", "module", [fl(u, v) for u, v in FLANK], T, frame(mod(MO, VB, UB), Z, Y, -X), "Flanc de la borne", "Arcade flank", mirror=True,
    holes=[(*fl(-PIN_U, 0), 13, "broche")])
PARTS["flanc-D"]["ref"], PARTS["flanc-G"]["ref"] = "flanc-D", "flanc-G"
PARTS["flanc-D"].update(fr="Flanc droit de la borne", en="Arcade right flank")
PARTS["flanc-G"].update(fr="Flanc gauche de la borne", en="Arcade left flank")
PARTS["flanc-D"]["holes"] += [(*fl(0, 0), 10, "axe"), (*fl(*STRUT_B), 8, "verin")]
# canal des cables dans l'epaisseur du flanc gauche : il descend a u = CU, puis tourne vers l'axe avec un rayon CR
CU, CR, CW2, CTOP = -112.0, 58.0, 15.0, 122.0
PARTS["flanc-G"]["holes"] += [(*fl(0, 0), HUB_BORE, "axe")]
PARTS["flanc-G"]["windows"] = [ccw([fl(*q) for q in [(CU - CW2, CTOP), *arc(CR + CW2, 180, 270, 20, (CU + CR, CR)), (-28, -CW2), (-28, CW2), *arc(CR - CW2, 270, 180, 20, (CU + CR, CR)), (CU + CW2, CTOP)]])]
add("couvercle-canal", "module", ccw([fl(*q) for q in box(CU - CW2 + 2, 42, CU + CW2 - 1, CTOP - 0.5)]), 3, frame(mod(-MO, VB, UB), Z, Y, X), "Couvercle du canal, imprimé, affleurant", "Printed channel cover, flush", col="placage", kg=0.01)
add("plateau", "module", rect(CW, UF - UB), T, frame(mod(-MI, VB, UF), X, -Z, Y), "Plateau (dessus du meuble)", "Deck (cabinet top)")
add("tablette", "module", rect(CW, 204), t, frame(mod(-MI, 50, 4), X, -Z, Y), "Tablette", "Inner shelf")
v3 = lambda e: np.array([0, e[1], e[0]])                  # (u, v) -> vecteur du repere


def axes(p, q):
    """Longueur, direction et normale interieure d'un panneau pose de p a q (contour en sens direct)."""
    p, q = np.array(p, float), np.array(q, float)
    L = hypot(*(q - p))
    d = (q - p) / L
    return p, L, d, np.array([-d[1], d[0]])


def panel(name, i, a0, a1, fr, en, th=t, off=0.0, **kw):
    """Panneau pose sur la face i de SKIN ; a0, a1 : retraits aux deux bouts ; off : retrait vers l'interieur."""
    p, L, d, n = axes(SKIN[i], SKIN[i + 1])
    s = p + d * a0 + n * off
    add(name, "module", rect(CW, L - a0 - a1), th, frame(mod(-MI, s[1], s[0]), X, v3(d), v3(n)), fr, en, **kw)


BAT = []


def batten(i, a0, a1, off=t):
    """Tasseau 20 x 20 colle sur le flanc, derriere un panneau."""
    p, L, d, n = axes(SKIN[i], SKIN[i + 1])
    s = p + d * a0 + n * off
    k = len(BAT) + 1
    BAT.append(round(L - a0 - a1))
    add(f"tasseau-{k}", "module", rect(20, L - a0 - a1), 20, frame(mod(MI - 20, s[1], s[0]), X, v3(d), v3(n)), "Tasseau 20 × 20", "20 × 20 batten", ref="tasseau", mirror=True)


c = CW / 2
LIFT, KNOB = 18.0, 44.0                        # loquet du pupitre : levee ; hauteur du bouton le long de la bande
SLOT = (KNOB - 5.5, KNOB + LIFT + 5.5)
panel("bande-boutons", 0, 0, 0.5, "Bande des boutons", "Button strip", holes=[(c - 290, 52, 19, "marche"), (c - 225, 52, 12, "reset"), (c + 110, 52, 24, "USB"), (c + 280, 52, 7, "volume")], windows=[[(c - 5.5, SLOT[0]), (c + 5.5, SLOT[0]), (c + 5.5, SLOT[1]), (c - 5.5, SLOT[1])]])
IMG = MON_A + MON["bas"] + MON["image"][1] / 2                       # milieu de l'image, le long de la face
ww, wh = MON["image"][0] / 2 + 2.35, MON["image"][1] / 2 + 2.4          # fenetre : 2 mm de plus que l'image de chaque cote
panel("cadre-ecran", 1, 0.5, 0.5, "Cadre de l'écran", "Screen frame", windows=[[(c - ww, IMG - 0.5 - wh), (c + ww, IMG - 0.5 - wh), (c + ww, IMG - 0.5 + wh), (c - ww, IMG - 0.5 + wh)]])
panel("sous-casquette", 2, 0.5, 0, "Dessous de la casquette (enceintes)", "Underside of the marquee (speakers)", holes=[(c + s * 255, 153, 115, "enceinte") for s in (-1, 1)])
panel("bandeau", 3, 10.7, 0, "Bandeau lumineux", "Light-up marquee", windows=[[(c - 340, 14), (c + 340, 14), (c + 340, 90), (c - 340, 90)]])
panel("dessus-casquette", 4, 10.2, 3.6, "Dessus de la casquette", "Marquee top")
panel("pan-coupe", 5, 3.6, 5.2, "Pan coupé", "Chamfer panel")
panel("dos-module", 6, 5.2, T + 1, "Dos de la borne, vissé", "Arcade back, screwed on")
VB_ = MON_A + MON["vesa"] - BAR[0]                                       # centre VESA, depuis le bas de la traverse
panel("traverse-ecran", 1, BAR[0], SCREEN_L - BAR[0] - BAR[1], "Traverse de l'écran (VESA)", "Screen crossbar (VESA)", th=T, off=t + MON_D, holes=[(c + a * 50, VB_ + b * 50, 5, "VESA") for a in (-1, 1) for b in (-1, 1)] + [(c + a, 100, 40, "câbles") for a in (-230, 230)])
batten(0, 24, 47.5)                          # court : la rotule du verin passe juste au-dessus
batten(1, 90, 110, off=t + MON_D + T)        # plus long que la traverse : elle se regle de 2 cm vers le haut ou le bas
batten(2, 25, 40)
batten(4, 45, 25)
batten(5, 22, 28)
batten(6, 30, 140)
add("tasseau-7", "module", rect(20, 160), 20, frame(mod(MI - 20, 60, -30), X, -Z, Y), "Tasseau 20 × 20", "20 × 20 batten", ref="tasseau", mirror=True)
PARTS["tasseau-7-G"]["windows"] = [[(0, -CU - 30 - 18), (20, -CU - 30 - 18), (20, -CU - 30 + 18), (0, -CU - 30 + 18)]]      # laisse entrer les cables
BAT.append(160)
BAT_PANEL = 300                                # et deux sous le pupitre, derriere la facade

# axe : deux moyeux imprimes, visses et colles sur les flancs, qui tournent dans les joues ; le gauche est creux, les cables passent dedans
circ = lambda d, n=64: [(d / 2 * cos(2 * pi * k / n), d / 2 * sin(2 * pi * k / n)) for k in range(n)]
hub_frame = lambda s: np.diag([s, 1.0, 1, 1]) @ frame(mod(MO, 0, 0), Y, Z, X)
FLANGE, FLAT = 4.0, 40.0                                  # bride ; meplat, pour qu'elle reste sous le bord du meuble
FLANGE_POLY = [(max(-FLAT, min(FLAT, a)), b) for a, b in circ(108)]
HUB_SCREWS_G, HUB_SCREWS_D = [(0, 47), (23, 41), (-23, 41), (23, -41), (-23, -41)], [(27, 11), (11, -27), (-27, -11), (-11, 27)]       # vis (v, u)
add("moyeu-creux", "module", circ(HUB_D - 0.5), GAP + LIN - 0.5, hub_frame(-1), "Moyeu creux imprimé : les câbles passent dedans", "Printed hollow hub: the cables run through it", ref="moyeu-creux", col="orange", kg=0.06, windows=[circ(HUB_BORE)])
add("moyeu-creux-bride", "module", FLANGE_POLY, FLANGE, hub_frame(-1), "Moyeu creux imprimé : les câbles passent dedans", "Printed hollow hub: the cables run through it", ref="moyeu-creux", col="orange", kg=0.03, windows=[circ(HUB_D - 0.6)], holes=[(a, b, 4.5, "vis") for a, b in HUB_SCREWS_G])
add("moyeu-plein", "module", circ(HUB_R - 0.5), GAP + LIN - 0.5, hub_frame(1), "Moyeu plein imprimé", "Printed solid hub", ref="moyeu-plein", col="orange", kg=0.02, windows=[circ(10.4)])
add("moyeu-plein-bride", "module", circ(72), FLANGE, hub_frame(1), "Moyeu plein imprimé", "Printed solid hub", ref="moyeu-plein", col="orange", kg=0.02, windows=[circ(HUB_R - 0.6)], holes=[(a, b, 4.5, "vis") for a, b in HUB_SCREWS_D])
rod("vis-moyeu", "module", mod(MI, 0, 0), "x", 10, 30, "Vis M10 × 30 tête fraisée et écrou", "M10 × 30 countersunk screw and nut", kg=0.03)

# un seul verin a gaz, dans le creux du cote droit (dessine le long de +y, rotule a l'origine)
rod("rotule-meuble", "meuble", (XI - 1.2, AXY + STRUT_A[1], AXZ + STRUT_A[0]), "x", 8, XG - 5 - XI + 1.2, "Rotule à vis M8", "M8 ball stud", ref="rotule", kg=0.02)
rod("rotule-meuble-bille", "meuble", (XG - 6, AXY + STRUT_A[1], AXZ + STRUT_A[0]), "x", 13, 12, "Rotule à vis M8", "M8 ball stud", ref="rotule", kg=0.01)
rod("rotule-borne", "module", mod(MI - 8, STRUT_B[1], STRUT_B[0]), "x", 8, XG - 5 - MI + 8, "Rotule à vis M8", "M8 ball stud", ref="rotule", kg=0.02)
rod("rotule-borne-bille", "module", mod(XG - 6, STRUT_B[1], STRUT_B[0]), "x", 13, 12, "Rotule à vis M8", "M8 ball stud", ref="rotule", kg=0.01)
rod("ecrou-rotule", "module", mod(MI - 8, STRUT_B[1], STRUT_B[0]), "x", 20, 8, "Écrou M8 et rondelle", "M8 nut and washer", ref="rotule", kg=0.01)
add("entretoise", "module", circ(20), 15, frame(mod(MO, STRUT_B[1], STRUT_B[0]), Y, Z, X), "Entretoise de rotule imprimée", "Printed ball stud spacer", col="orange", kg=0.005, windows=[circ(8.4)])
rod("verin-tube", "tube", (XG, 8, 0), "y", 18, STRUT_IN - 22, "Vérin à gaz", "Gas strut", ref="verin", col="anthracite", kg=0.25)
rod("verin-tige", "tige", (XG, -(STRUT_OUT - STRUT_IN + 14), 0), "y", 8, STRUT_OUT - STRUT_IN + 6, "Vérin à gaz", "Gas strut", ref="verin", kg=0.1)
# en haut du cote droit, un volet imprime : la rotule le souleve en passant, il retombe tout seul
flat = lambda u0, u1, v, w0, w1: (rect(w1 - w0, u1 - u0), frame((w0, AXY + v, AXZ + u1), X, -Z, Y))      # plaque horizontale, dessous a la hauteur v
q, M = flat(FLAP[0] + 1.2, MOUTH[1] - 0.6, FLAP[1], MO + 1.5, XO - SKIN_T - 0.5)
add("volet", "volet", q, 3, M, "Volet imprimé", "Printed flap", col="placage", kg=0.015)
q, M = flat(MOUTH[0] + 0.2, FLAP[0], FLAP[1] - 9, XI + 0.3, XO - SKIN_T - 0.3)
add("support-volet-1", "meuble", q, 12, M, "Support du volet, imprimé", "Printed flap holder", ref="support-volet", col="placage", kg=0.004)
q, M = flat(MOUTH[1] - 7, MOUTH[1] - 0.2, FLAP[1] - 9, XI + LIN + 0.3, XO - SKIN_T - 0.3)
add("support-volet-2", "meuble", q, 8.8, M, "Support du volet, imprimé", "Printed flap holder", ref="support-volet", col="placage", kg=0.003)
# joint brosse adhesif sur le haut des joues : il ferme le jeu de 5 mm, vu de dessus
for nme, sgn, u0, u1 in (("joint-G", -1, UZ, UA - 8), ("joint-D-1", 1, UZ, MOUTH[0]), ("joint-D-2", 1, MOUTH[1], UA - 8)):
    add(nme, "meuble", on_side(box(u0, 40.5, u1, 45)), GAP - 0.4, side_frame(XI - GAP + 0.4, sgn), "Joint brosse adhésif", "Self-adhesive brush seal", ref="joint-brosse", col="brosse", kg=0.005)
add("collier", "meuble", rect(34, 10), 4, np.diag([-1.0, 1, 1, 1]) @ frame((XI + LIN, AXY + CLAMP[1], AXZ + CLAMP[0]), Z, Y, X) @ Rz(90 - CLAMP_DEG) @ Tm((-17, -5, 0)), "Collier de câbles à visser", "Screw-on cable clip", col="anthracite", kg=0.005)

# ==================================================================== pupitre : partie arriere plate, commandes inclinees
# De chaque cote, depuis le flanc : 2 mm de jeu, la joue du pupitre (3 mm), 2 mm de jeu, la coulisse (12,7). La joue sort avec le pupitre et cache la coulisse.
OFF, CHEEK = 7.0, (MI - 5.0, 3.0)             # recul de la coulisse ; joue : face interieure, epaisseur
DX = MI - OFF - 12.7 - 0.3                    # demi-largeur du caisson
DTOP, DTOP2 = CHEEK[0], MI - 10.0             # demi-largeur du dessus : commandes (jusqu'a la joue), partie plate (l'ecrou de la rotule passe a cote)
DB = -150.0                                   # arriere des cotes du caisson : derriere, la place du verrou
DU0, DU1 = -205.0, 194.0
under = lambda u: 45 - max(0.0, u) * np.tan(SLOPE) - (t / cos(SLOPE) if u > 0 else t)      # dessous du dessus
ds, dn = np.array([0, -sin(SLOPE), cos(SLOPE)]), np.array([0, cos(SLOPE), sin(SLOPE)])     # le long de la pente, et perpendiculaire


def on_slope(x, d, h):
    """Point des commandes : x en largeur, d depuis le bas de l'ecran le long de la pente, h au-dessus."""
    return mod(x, 45, 0) + ds * d + dn * h


CX, STICK, ROWS = (-180.0, 180.0), -88.0, ((-8.0, 94.0), (28.0, 82.0), (64.0, 82.0))       # centre de chaque joueur, joystick, boutons (dx, d)
STICK_D = 101.0
BTN = [(cx + dx, d + 38 * r) for cx in CX for r in (0, 1) for dx, d in ROWS]
SMALL = [(cx + dx, 45.0) for cx in CX for dx in (-8.0, 28.0)]
LN, LD = 17.5, -7.3                           # loquet : axe derriere la face de la bande, pointe le long de la bande
BOLT = np.array(SKIN[0]) + axes(SKIN[0], SKIN[1])[2] * LD + axes(SKIN[0], SKIN[1])[3] * LN      # pointe du loquet (u, v)
BOLT_IN = float(BOLT[0]) - 1.4                  # a mi-epaisseur du dessus
add("dessus-bois", "tiroir", rect(2 * DTOP2, 203.5), t, frame(mod(-DTOP2, 35, DU0), X, Z, Y), "Dessus du pupitre, partie plate", "Panel top, flat part", holes=[(DTOP2, BOLT_IN - TRAVEL - DU0, 13, "loquet")])
add("dessus-commandes", "tiroir", rect(2 * DTOP, 213), t, frame(on_slope(-DTOP, 0, -t), X, ds, dn), "Dessus du pupitre, commandes", "Panel top, controls",
    holes=[(cx + STICK + DTOP, STICK_D, 24, "joystick") for cx in CX] + [(x + DTOP, d, 30, "bouton") for x, d in BTN] + [(x + DTOP, d, 24, "start") for x, d in SMALL] + [(DTOP, BOLT_IN / cos(SLOPE), 13, "loquet")])
add("cote-pupitre", "tiroir", [(0, 0), (DU1 - DB, 0), (DU1 - DB, under(DU1) + 23.9), (-DB, under(0.001) + 23.9), (0, 58.9)], T, frame(mod(DX, -24, DB), Z, Y, -X), "Côté du pupitre", "Panel box side", mirror=True)
for k, u in (("arriere", DB + 30), ("milieu", -20.0)):
    add(f"traverse-pupitre-{k}", "tiroir", rect(2 * (DX - T), 56), T, frame(mod(-DX + T, -21, u), X, Y, Z), "Traverse du pupitre", "Panel box rail", ref="traverse-pupitre", windows=[[(40, -1), (110, -1), (110, 26), (40, 26)]])
add("facade-pupitre", "tiroir", rect(2 * DTOP, 37), T, frame(mod(-DTOP, -25, DU1), X, Y, Z), "Façade du pupitre", "Panel front")
add("fond-pupitre", "tiroir", rect(2 * (DX - T) - 1, DU1 + 20 - 0.5), 3, frame(mod(-DX + T + 0.5, -24, DU1 - 0.5), X, -Z, Y), "Fond du pupitre", "Panel bottom")
add("tasseau-pupitre", "tiroir", rect(20, 300), 20, frame(mod(10, -21, DU1 - 20), Z, X, Y), "Tasseau 20 × 20", "20 × 20 batten", ref="tasseau", mirror=True)
CHEEK_U = (2.0, UF)
add("joue-pupitre", "tiroir", [(0, 0), (CHEEK_U[1] - CHEEK_U[0], 0), (CHEEK_U[1] - CHEEK_U[0], 69 - CHEEK_U[1] * np.tan(SLOPE)), (0, 69 - CHEEK_U[0] * np.tan(SLOPE))], CHEEK[1], frame(mod(CHEEK[0] + CHEEK[1], -24, CHEEK_U[0]), Z, Y, -X), "Joue du pupitre (cache la coulisse)", "Panel cheek (hides the slide)", mirror=True)
add("joint-pupitre", "tiroir", rect(-DU0 + 2, 4), MI - DTOP2, frame(mod(MI, 37, DU0), Z, Y, -X), "Joint brosse du pupitre", "Panel brush seal", ref="joint-brosse-10", col="brosse", kg=0.005, mirror=True)
SLIDE_U, SLIDE_V, SX = -148.0, -4.4, MI - OFF                  # axe des coulisses : posees sur le plateau, sous l'ecrou de rotule et le dessus incline
for n, g, x0, th in (("fixe", "module", SX - 4.5, 4.5), ("milieu", "rail", SX - 8.5, 3.6), ("mobile", "tiroir", DX + 0.1, 4.0)):
    add(f"coulisse-{n}", g, rect(300, 45 if n == "fixe" else 34 if n == "milieu" else 24), th, frame(mod(x0, SLIDE_V - (22.5 if n == "fixe" else 17 if n == "milieu" else 12), SLIDE_U), Z, Y, X),
        "Coulisse à billes 300", "300 ball-bearing slide", ref="coulisse", col="acier", kg=0.14, mirror=True)

# la coulisse fixe repose sur le plateau et se visse au flanc a l'arriere, a travers une cale : devant, la joue passe derriere elle
add("cale-coulisse", "module", rect(140, 45), OFF, frame(mod(SX, SLIDE_V - 22.5, SLIDE_U), Z, Y, X), "Cale de coulisse imprimée", "Printed slide spacer", col="anthracite", kg=0.03, mirror=True)

# ==================================================================== verrou cache : une vis M12 dans chaque flanc, poussee par un ressort, retiree par la fourchette du pupitre
PIN_L, PIN_IN, FACE = 60.0, 17.4, 339.2       # longueur sous tete ; recul ; face du coulisseau que pousse la fourchette, verrou sorti
HEAD = FACE - 3.0                             # sous la tete de la vis
SEAT = HEAD - 7.5 - PIN_IN - 11.0             # appui du ressort
rod("broche", "broche", mod(HEAD, 0, -PIN_U), "x", 12, PIN_L, "Verrou : vis M12 × 60", "Bolt: M12 × 60 screw", ref="broche", kg=0.06, mirror=True)
rod("broche-tete", "broche", mod(HEAD - 7.5, 0, -PIN_U), "x", 20, 7.5, "Verrou : vis M12 × 60", "Bolt: M12 × 60 screw", ref="broche", kg=0.02, mirror=True)
add("coulisseau", "broche", [(-17, -13), (17, -13), (17, 7), (-17, 7)], 3, frame(mod(HEAD, 0, -PIN_U), Y, Z, X), "Coulisseau du verrou, imprimé", "Printed bolt slider", col="orange", kg=0.004, mirror=True, windows=[circ(12.4)])


def block(name, g, x0, x1, v0, v1, u0, u1, fr, en, **kw):
    """Un pave, dans le repere de la borne."""
    add(name, g, rect(x1 - x0, v1 - v0), u1 - u0, frame(mod(x0, v0, u0), X, Y, Z), fr, en, **kw)


BOX_ = dict(ref="boitier-verrou", col="anthracite", mirror=True)
add("boitier-base", "module", [(-21.5, -14), (21.5, -14), (21.5, 32), (-21.5, 32)], 3, frame(mod(MI - 3, 0, -PIN_U), Y, Z, X), "Boîtier du verrou, imprimé", "Printed bolt housing", kg=0.01, windows=[circ(13)], **BOX_)
for k, v in (("haut", 17.5), ("bas", -21.5)):
    block("boitier-" + k, "module", SEAT, MI - 3, v, v + 4, -PIN_U - 14, -PIN_U + 8, "Boîtier du verrou, imprimé", "Printed bolt housing", kg=0.006, **BOX_)
block("boitier-fond", "module", SEAT - 3, SEAT, -21.5, 21.5, -PIN_U - 14, -PIN_U + 8, "Boîtier du verrou, imprimé", "Printed bolt housing", kg=0.004, **BOX_)
FT, FP, FBACK = -213.0, -PIN_U + 5.0, DX - 1.0      # fourchette : bout, haut de la rampe, dos
FORK = dict(ref="fourchette", col="orange", mirror=True)
RAMP = [(FT, FBACK), (FT, FACE - 0.2), (FP, FACE - PIN_IN), (DB, FACE - PIN_IN), (DB, FBACK)]
for k, v0, v1 in (("haut", 7.0, 16.0), ("bas", -16.0, -7.0)):
    add("fourchette-" + k, "tiroir", ccw(RAMP), v1 - v0, frame(mod(0, v0, 0) - np.array([0, 0, 0]), Z, X, Y), "Fourchette du pupitre, imprimée", "Printed panel fork", kg=0.01, **FORK)
block("fourchette-corps", "tiroir", FACE - PIN_IN, FBACK, -7.0, 7.0, -PIN_U + 12, DB, "Fourchette du pupitre, imprimée", "Printed panel fork", kg=0.008, **FORK)


def pin_back(sl):
    """Recul du verrou selon la sortie du pupitre sl : retire pupitre rentre, sorti a fond des 35 mm."""
    q = -PIN_U + 7 - sl                       # point de la fourchette en face de l'avant du coulisseau
    return float(np.interp(q, [FT, FP], [0.2, PIN_IN])) if q >= FT else 0.0


def knob(name, x, d, h0, dia, L, fr, en, ref, col, kg):
    poly = [(dia / 2 * cos(2 * pi * k / 28), dia / 2 * sin(2 * pi * k / 28)) for k in range(28)]
    add(name, "tiroir", poly, L, frame(on_slope(x, d, h0), X, -ds, dn), fr, en, ref=ref, col=col, kg=kg, equip=True)


for i, cx in enumerate(CX):
    x = cx + STICK
    knob(f"manche-{i + 1}", x, STICK_D, 0, 9, 42, "Joystick", "Joystick", "joystick", "acier", 0.05)
    knob(f"boule-{i + 1}", x, STICK_D, 35, 32, 30, "Joystick", "Joystick", "joystick", "orange", 0.05)
    add(f"embase-{i + 1}", "tiroir", rect(95, 60), 35, frame(on_slope(x - 47, STICK_D - 30, -t - 35), X, ds, dn), "Joystick", "Joystick", ref="joystick", col="anthracite", kg=0.25, equip=True)
for i, (x, d) in enumerate(BTN):
    knob(f"bouton-jeu-{i + 1}", x, d, 0, 33, 5, "Bouton", "Button", "bouton-jeu", "orange" if i < 6 else "anthracite", 0.03)
for i, (x, d) in enumerate(SMALL):
    knob(f"bouton-start-{i + 1}", x, d, 0, 27, 4, "Bouton start ou crédit", "Start or credit button", "bouton-start", "anthracite", 0.02)

p, L, d, n = axes(SKIN[0], SKIN[1])


def strip_block(name, g, x0, x1, d0, d1, n0, n1, fr, en, **kw):
    """Un pave le long de la bande des boutons : d le long de la bande, n vers l'interieur."""
    q = p + d * d0 + n * n0
    add(name, g, rect(x1 - x0, d1 - d0), n1 - n0, frame(mod(x0, q[1], q[0]), X, v3(d), v3(n)), fr, en, **kw)


GUIDE, SLIDER = dict(ref="guide-loquet", col="anthracite"), dict(ref="loquet-pupitre", col="orange")
for k, x0, x1, d0, d1, n0, n1 in (("1", -25, -13.4, 26, 91, 10, 28.6), ("2", 13.4, 25, 26, 91, 10, 28.6), ("3", -13.4, 13.4, 26, 91, 25.6, 28.6), ("4", -13.4, 13.4, 88, 91, 10, 25.6)):
    strip_block("guide-loquet-" + k, "module", x0, x1, d0, d1, n0, n1, "Guide du loquet, imprimé", "Printed latch guide", kg=0.008, **GUIDE)
add("guide-loquet-5", "module", rect(26.8, 15.6), 4, frame(mod(-13.4, *(p + d * 26 + n * 10)[::-1]), X, v3(n), v3(d)), "Guide du loquet, imprimé", "Printed latch guide", kg=0.002, holes=[(13.4, LN - 10, 9, "vis")], **GUIDE)
strip_block("loquet-corps", "verrou", -13, 13, 30.2, 58, 10.4, 25.2, "Loquet du pupitre, imprimé", "Printed panel latch", kg=0.012, **SLIDER)
strip_block("loquet-col", "verrou", -5, 5, KNOB - 5, KNOB + 5, -0.6, 10.4, "Loquet du pupitre, imprimé", "Printed panel latch", kg=0.002, **SLIDER)
s = p + d * KNOB - n * 0.6
add("loquet-bouton", "verrou", arc(11, 0, 180, 16, (0, 14)) + arc(11, 180, 360, 16, (0, -14)), 7, frame(mod(0, s[1], s[0]), X, v3(d), -v3(n)), "Bouton du loquet, imprimé", "Printed latch knob", ref="bouton-loquet", col="orange", kg=0.004)
add("loquet-vis", "verrou", circ(8, 24), 60, frame(mod(0, BOLT[1], BOLT[0]), X, -v3(n), v3(d)), "Loquet du pupitre : vis M8 × 60", "Panel latch: M8 × 60 screw", ref="loquet-vis", col="acier", kg=0.03)
BOLT_DIR = d
s = p + d * 52
for nme, x, dia, L, fr, en, col in (("marche", -290, 24, 6, "Bouton de marche", "Power button", "orange"), ("reset", -225, 14, 2, "Bouton de reset", "Reset button", "anthracite"), ("usb", 110, 30, 2, "Prises USB", "USB ports", "anthracite"), ("volume", 280, 38, 16, "Molette de volume", "Volume knob", "orange")):
    q = [(dia / 2 * cos(2 * pi * k / 28), dia / 2 * sin(2 * pi * k / 28)) for k in range(28)]
    add(nme, "module", q, L, frame(mod(x, s[1], s[0]), X, v3(d), -v3(n)), fr, en, col=col, kg=0.03, equip=True)

# ==================================================================== plaque au sol, tiree au pied
PZ0, PZ1 = -465.0, -3.0
add("plaque", "plaque", rect(600, PZ1 - PZ0), t, frame((-300, 0, PZ1), X, -Z, Y), "Plaque au sol", "Floor plate")
add("nez-plaque", "plaque", rect(250, 12), t, frame((50, t, PZ1), X, -Z, Y), "Nez de plaque", "Plate nose", mirror=True)
for k, z in (("avant", -2 * T - PLATE_TRAVEL - T), ("arriere", PZ0)):
    add(f"barre-plaque-{k}", "plaque", rect(600, 30), T, frame((-300, t, z), X, Y, Z), "Barre de plaque", "Plate bar", ref="barre-plaque")

# ==================================================================== equipement
p, L, sd, sn = axes(K1, K2)
at = lambda a, b: p + sd * a + sn * b
SCRN = dict(col="ecran", equip=True, ref="ecran")
on_mon = lambda x, a, b: mod(x, *at(MON_A + a, t + 3 + b)[::-1])            # point de l'ecran : x, hauteur depuis son bas, profondeur depuis sa face
mon_frame = lambda x, a, b: frame(on_mon(x, a, b), X, v3(sd), v3(sn))
add("ecran", "module", rect(MON["w"], MON["h"]), 14, mon_frame(-MON["w"] / 2, 0, 0), "Écran Samsung S32FG506EU", "Samsung S32FG506EU monitor", kg=0.7 * MON["kg"], **SCRN)
bw, b0, b1, bd = MON["bosse"]
add("ecran-bosse", "module", [(-bw / 2, b0), (bw / 2, b0), (bw / 2, b0 + 98), (145, b1), (-145, b1), (-bw / 2, b0 + 98)], bd - 14.1, mon_frame(0, 0, 14.1), "Écran Samsung S32FG506EU", "Samsung S32FG506EU monitor", kg=0.2 * MON["kg"], **{**SCRN, "col": "anthracite"},
    windows=[[(-150, b0 - 1), (150, b0 - 1), (135, MON["prises"]), (-135, MON["prises"])]])
add("ecran-disque", "module", circ(MON["disque"], 72), MON["d"] - bd - 0.1, mon_frame(0, MON["vesa"], bd + 0.1), "Écran Samsung S32FG506EU", "Samsung S32FG506EU monitor", kg=0.1 * MON["kg"], **{**SCRN, "col": "anthracite"})
add("ecran-bouton", "module", circ(18), 5, mon_frame(MON["bouton"][0], MON["bouton"][1], bd + 0.1), "Écran Samsung S32FG506EU", "Samsung S32FG506EU monitor", kg=0.0, **{**SCRN, "col": "acier"})
q, L, d, n = axes(SKIN[2], SKIN[3])
for i, x in enumerate((-255, 255)):
    o = q + d * 153.5 + n * (t + 0.1)
    add(f"enceinte-{i + 1}", "module", [(65 * cos(2 * pi * k / 36), 65 * sin(2 * pi * k / 36)) for k in range(36)], 55, frame(mod(x, o[1], o[0]), X, v3(d), v3(n)), "Haut-parleur", "Speaker", ref="enceinte", col="anthracite", kg=0.6, equip=True)
p, L, d, n = axes(SKIN[3], SKIN[4])
o = p + d * 18 + n * (t + 0.2)
add("diffuseur", "module", rect(700, 86), 3, frame(mod(-350, o[1], o[0]), X, v3(d), v3(n)), "Plaque diffusante du bandeau", "Marquee diffuser sheet", col="lumiere", kg=0.25, equip=True)
add("ampli", "module", rect(120, 80), 30, frame(mod(120, 60.1, -60), X, -Z, Y), "Ampli et hub USB de la borne", "Arcade amplifier and USB hub", col="anthracite", kg=0.4, equip=True)
for nme, x, w0, dp, h0, i, fr, en, kg in (("mini-pc", -290, 180, 180, 45, 1, "Mini-PC", "Mini PC", 1.5), ("hub", 150, 110, 40, 25, 1, "Hub USB", "USB hub", 0.1), ("console", -300, 300, 180, 60, 0, "Console", "Console", 3.0)):
    add(nme, "meuble", rect(w0, dp), h0, frame((x, SHELF_TOP[i] + 0.1, -D + t + dp + 5), X, -Z, Y), fr, en, col="anthracite", kg=kg, equip=True)
OTHER = 1.5                                   # cables, LED, visserie (kg, au centre de la borne)


# ---------------------------------------------------------------- maillages et cinematique
def section(p):
    cs = mf.CrossSection([p["poly"]])
    if cs.area() < 1e-6:
        cs = mf.CrossSection([p["poly"][::-1]])
    for a, b, d, _ in p["holes"]:
        cs -= mf.CrossSection.circle(d / 2, 40).translate((a, b))
    for w in p["windows"]:
        cs -= mf.CrossSection([w])
    return cs


def solid(p):
    return section(p).extrude(p["t"]).transform(p["M"][:3, :4])


def Ry(deg):
    c, s = cos(radians(deg)), sin(radians(deg))
    m = np.eye(4)
    m[0, 0], m[0, 2], m[2, 0], m[2, 2] = c, s, -s, c
    return m


def group_matrix(g, theta=0.0, s=0.0, doors=0.0, plate=0.0, bolt=0.0, name=""):
    """theta : 0 borne, 180 range ; s : pupitre ; doors : degres ; plate : sortie ; bolt : levee du loquet du pupitre. Les verrous suivent le pupitre."""
    ax, R = Tm((0, AXY, AXZ)), Rx(theta)
    M = ax @ R @ np.linalg.inv(ax)
    if g == "module":
        return M
    if g == "tiroir":
        return M @ Tm((0, 0, s))
    if g == "rail":
        return M @ Tm((0, 0, s / 2))
    if g == "verrou":
        return M @ Tm((0, bolt * BOLT_DIR[1], bolt * BOLT_DIR[0]))
    if g == "volet":                                      # souleve par l'entretoise de la rotule
        h = np.array([0, AXY + FLAP[1], AXZ + FLAP[0]])
        return Tm(h) @ Rx(-flap_angle(theta)) @ Tm(-h)
    if g in ("tube", "tige"):                             # verin : du point fixe du meuble a la rotule de la borne
        b = (M @ np.append(mod(0, STRUT_B[1], STRUT_B[0]), 1))[:3]
        a = np.array([0, AXY + STRUT_A[1], AXZ + STRUT_A[0]])
        turn = Rx(degrees(atan2(b[2] - a[2], b[1] - a[1])))
        return Tm(a if g == "tube" else b) @ turn
    if g == "plaque":
        return Tm((0, 0, plate))
    if g == "broche":
        return M @ Tm((-pin_back(s) if name.endswith("-D") else pin_back(s), 0, 0))
    if g in ("porteD", "porteG", "loquetD", "loquetG"):
        k = 1 if g.endswith("D") else -1
        h = Tm((k * HGX, 0, HGZ))
        up = LATCH_DROP + 0.5 if g.startswith("loquet") and 0 < doors < 6 else 0.0      # la vis passe au-dessus de la gache
        return h @ Ry(k * doors) @ np.linalg.inv(h) @ Tm((0, up, 0))
    return np.eye(4)


def flap_angle(theta):
    """Ouverture du volet, en degres : la tangente a l'entretoise (rayon 10) menee depuis l'axe du volet."""
    a = radians(theta)
    u, v = STRUT_B[0] * cos(a) + STRUT_B[1] * sin(a) - FLAP[0], -STRUT_B[0] * sin(a) + STRUT_B[1] * cos(a) - FLAP[1]
    return max(0.0, degrees(atan2(v, u) + asin(min(1.0, 10.3 / hypot(u, v)))))


def strut_length(theta):
    a = radians(theta)
    u, v = STRUT_B[0] * cos(a) + STRUT_B[1] * sin(a), -STRUT_B[0] * sin(a) + STRUT_B[1] * cos(a)
    return hypot(u - STRUT_A[0], v - STRUT_A[1])


def mass(p):
    return p["kg"] if p["kg"] is not None else section(p).area() * p["t"] * RHO * 1e-9
