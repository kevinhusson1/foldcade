# SPDX-License-Identifier: CERN-OHL-P-2.0
# Attribution : FoldCade contributors
"""FoldCade : prototype en bois de la borne de 32 pouces, a l'echelle 1. Toutes les cotes sont en mm reels.

Repere : x largeur, y hauteur (sol = 0), z profondeur (facade = 0, mur = -500).
Module (la borne) : u vers l'avant, v vers le haut, comptes depuis l'axe, borne droite.
Chaque planche est un contour 2D (a, b) + des percages + une position : la vue 3D, les plans, la liste
de debit et les verifications sortent tous de cette unique description.
"""
from math import atan2, cos, degrees, hypot, pi, radians, sin

import manifold3d as mf
import numpy as np

# ---- cotes maitresses de la borne de 32 pouces (croquis C, docs/viewer/iter-0012)
W, H, D = 850.0, 950.0, 500.0                 # meuble ferme
AXY, AXZ = 905.0, -255.0                      # axe de retournement
T, t = 18.0, 10.0                             # deux epaisseurs de contreplaque, pas une de plus
GAP = 22.0                                    # espace technique : verins, cables, cales, ecrou d'axe
FOOT = 13.0                                   # patin : chute de 10 + feutre de 3
XI, XO = W / 2 - T, W / 2                     # cote du meuble : faces interieure et exterieure
MO, MI = XI - GAP, XI - GAP - T               # flanc de la borne
XG = XI - GAP / 2                             # milieu de l'espace technique
CW = 2 * MI                                   # largeur commune de toutes les traverses de la borne
FLOOR0, FLOOR1 = 42.0, 60.0
UB, UF, VB = -225.0, 215.0, -45.0             # borne : arriere, avant, dessous
TILT, SLOPE = radians(10), radians(6)         # ecran, commandes
FLANK = [(UB, VB), (UF, VB), (UF, 37), (48, 60), (-30, 560), (215, 676), (215, 792), (-160, 792), (UB, 742)]
SCREEN_L = 440.0
K1 = (0.0, 145.0)
K2 = (-SCREEN_L * sin(TILT), 145 + SCREEN_L * cos(TILT))
SKIN = [(30.0, 48.0), K1, K2, (215.0, 676.0), (215.0, 792.0), (-160.0, 792.0), (UB, 742.0), (UB, VB)]    # faces exterieures des panneaux
PIN_U, BLOCK_U = 200.0, 200.0                 # broche et cales : tout est sur la ligne de l'axe
TRAVEL, PLATE_TRAVEL = 200.0, 240.0
MON_D = 90.0                                  # place pour l'epaisseur de l'ecran, derriere le cadre
STRUT_B, STRUT_A = (0.0, 110.0), (120.0, -450.0)      # rotules du verin : borne, meuble (u, v)
STRUT_OUT, STRUT_IN, STRUT_F = 585.0, 335.0, 250.0    # verin a gaz : sorti, rentre (mm), force (N)
SLOT = (-108.0, 130.0, -72.0, 210.0)          # fente des cables dans le flanc gauche (u0, v0, u1, v1)
CLAMP = (-70.0, -350.0)                       # attache des cables sur le cote gauche
SHELF_TOP, SHELF_D = (343.0, 518.0), 200.0
DOOR_Y0, DOOR_Y1 = 26.0, 948.0
HGX, HGZ = XO + 3.0, 3.0                      # noeud de charniere, a l'angle avant exterieur
RHO = 480.0                                   # peuplier, kg/m3 (fiches vues : 400 a 550)

GROUPS = ("meuble", "porteD", "porteG", "module", "tiroir", "rail", "verrou", "broche", "plaque", "tube", "tige")
PARTS = {}


def frame(o, ex, ey, ez):
    m = np.eye(4)
    m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = ex, ey, ez, o
    return m


def rect(a, b):
    return [(0, 0), (a, 0), (a, b), (0, b)]


def cut_rect(a, b, c):
    """Rectangle aux quatre coins abattus de c : les cables glissent dessus sans accrocher."""
    return [(c, 0), (a - c, 0), (a, c), (a, b - c), (a - c, b), (c, b), (0, b - c), (0, c)]


X, Y, Z = np.eye(3)
MIR = np.diag([-1.0, 1, 1, 1])


def add(name, group, poly, th, M, fr, en, holes=(), ref=None, col="bois", kg=None, equip=False, mirror=False, windows=(), note=("", "")):
    """Une piece plate. holes : (a, b, diametre, libelle) ; windows : contours decoupes ; ref : pieces identiques."""
    for sfx, S in ((("-D", np.eye(4)), ("-G", MIR)) if mirror else (("", np.eye(4)),)):
        g = group.replace("D", "G") if group == "porteD" and sfx == "-G" else group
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
add("cote", "meuble", rect(D - T - t, SIDE_H), T, frame((XI, FOOT, -T), -Z, Y, X), "Côté du meuble", "Cabinet side", mirror=True,
    holes=[(*side(0, 0), 20, "axe"), (*side(-PIN_U, 0), 13, "broche"), (*side(*STRUT_A), 8, "verin")], note=("a = depuis le chant avant", "a = from the front edge"))
add("fond", "meuble", rect(2 * XI, D - T - t), T, frame((-XI, FLOOR0, -T), X, -Z, Y), "Fond", "Floor")
for k, z in (("avant", -T), ("arriere", -D + t + T)):
    add(f"traverse-{k}", "meuble", rect(2 * XI, FLOOR0 - FOOT), T, frame((-XI, FOOT, z - T), X, Y, Z), "Traverse sous le fond", "Rail under the floor", ref="traverse")
VENTS = [(W / 2 + x, y - FOOT, 50, "air") for y in (430, 600) for x in (-240, -80, 80, 240)]
add("dos-meuble", "meuble", rect(W, SIDE_H), t, frame((-XO, FOOT, -D), X, Y, Z), "Dos du meuble", "Cabinet back", holes=[(W / 2, 120, 60, "câble"), *VENTS])
for i, u in enumerate((-BLOCK_U, BLOCK_U)):
    add(f"cale-fixe-{i + 1}", "meuble", cut_rect(50, 40, 12), T, frame((XI - T, AXY - 15 - 40, AXZ + u + 25), -Z, Y, X), "Cale de butée, côté", "Stop block, side", ref="cale-fixe", mirror=True)
for i, (n, fr, en) in enumerate((("etagere-basse", "Étagère", "Shelf"), ("etagere-haute", "Étagère", "Shelf"))):
    add(n, "meuble", rect(2 * XI, SHELF_D), T, frame((-XI, SHELF_TOP[i] - T, -D + t + SHELF_D), X, -Z, Y), fr, en, ref="etagere")
add("cloison", "meuble", rect(T, 327), t, frame((-XI, AXY - 372, AXZ - 28), X, Y, Z), "Cloison entre vérin et câbles", "Divider between strut and cables")
for i, z in enumerate((-90.0, -D + 20)):
    add(f"patin-{i + 1}", "meuble", rect(60, 60), FOOT, frame((XO - 65, 0, z + 60), X, -Z, Y), "Patin (chute de 10 + feutre)", "Foot (10 offcut + felt)", ref="patin", mirror=True)
add("porte", "porteD", rect(XO - 1.5, DOOR_Y1 - DOOR_Y0), T, frame((1.5, DOOR_Y0, -T), X, Y, Z), "Porte", "Door", mirror=True)
add("couvre-joint", "porteD", rect(395, 10), t, frame((6, DOOR_Y1 - 10, -T - t), X, Y, Z), "Couvre-joint de porte", "Door top strip", mirror=True)
HINGE_Y = (95.0, 455.0, 815.0)
for i, y in enumerate(HINGE_Y):
    rod(f"noeud-{i + 1}", "meuble", (HGX, y, HGZ), "y", 6, 60, "Charnière 270°", "270° hinge", ref="charniere", kg=0.03, mirror=True)
    add(f"aile-cote-{i + 1}", "meuble", rect(32, 60), 1.5, frame((XO, y, -22), -Z, Y, X), "Charnière 270°", "270° hinge", ref="charniere", col="acier", kg=0.03, mirror=True)
    add(f"aile-porte-{i + 1}", "porteD", rect(32, 60), 1.5, frame((XO - 38, y, 0), X, Y, Z), "Charnière 270°", "270° hinge", ref="charniere", col="acier", kg=0.03, mirror=True)

# ==================================================================== borne : deux flancs + des traverses de meme largeur
fl = lambda u, v: (u - UB, v - VB)                        # point (u, v) dans le repere du flanc
add("flanc", "module", [fl(u, v) for u, v in FLANK], T, frame(mod(MO, VB, UB), Z, Y, -X), "Flanc de la borne", "Arcade flank", mirror=True,
    holes=[(*fl(0, 0), 12, "axe"), (*fl(-PIN_U, 0), 13, "broche"), (*fl(PIN_U, 0), 13, "broche"), (*fl(*STRUT_B), 8, "verin")])
u0, v0, u1, v1 = SLOT
PARTS["flanc-G"]["windows"] = [[fl(u0, v0), fl(u1, v0), fl(u1, v1), fl(u0, v1)]]         # fente des cables, a gauche seulement
add("cale-mobile", "module", cut_rect(50, 30, 10), T, frame(mod(MO, -15, -BLOCK_U - 25), Z, Y, -X) @ np.diag([1, 1, -1, 1]), "Cale de butée, borne", "Stop block, arcade", mirror=True, holes=[(25, 15, 13, "broche")])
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
panel("bande-boutons", 0, 0, 0.5, "Bande des boutons", "Button strip", holes=[(c - 290, 52, 19, "marche"), (c - 225, 52, 12, "reset"), (c, 52, 24, "USB"), (c + 280, 52, 7, "volume")])
panel("cadre-ecran", 1, 0.5, 0.5, "Cadre de l'écran", "Screen frame", windows=[[(c - 344, 28.5), (c + 344, 28.5), (c + 344, 410.5), (c - 344, 410.5)]])
panel("sous-casquette", 2, 0.5, 0, "Dessous de la casquette (enceintes)", "Underside of the marquee (speakers)", holes=[(c + s * 255, 153, 115, "enceinte") for s in (-1, 1)])
panel("bandeau", 3, 10.7, 0, "Bandeau lumineux", "Light-up marquee", windows=[[(c - 340, 14), (c + 340, 14), (c + 340, 90), (c - 340, 90)]])
panel("dessus-casquette", 4, 10.2, 3.6, "Dessus de la casquette", "Marquee top")
panel("pan-coupe", 5, 3.6, 5.2, "Pan coupé", "Chamfer panel")
panel("dos-module", 6, 5.2, T + 1, "Dos de la borne, vissé", "Arcade back, screwed on")
panel("traverse-ecran", 1, 120, 120, "Traverse de l'écran (VESA)", "Screen crossbar (VESA)", th=T, off=t + MON_D, holes=[(c + a * 50, 100 + b * 50, 5, "VESA") for a in (-1, 1) for b in (-1, 1)] + [(c + a, 100, 40, "câbles") for a in (-200, 0, 200)])
batten(0, 24, 47.5)                          # court : la rotule du verin passe juste au-dessus
batten(1, 120, 120, off=t + MON_D + T)
batten(2, 25, 40)
batten(4, 45, 25)
batten(5, 22, 28)
batten(6, 30, 140)
add("tasseau-7", "module", rect(20, 160), 20, frame(mod(MI - 20, 60, -30), X, -Z, Y), "Tasseau 20 × 20", "20 × 20 batten", ref="tasseau", mirror=True)
BAT.append(160)

# axe : vis M12 x 55 a tete fraisee, serree sur le flanc par un ecrou bas ; tourne dans une bague imprimee
AXLE_L = 55.0
rod("vis-axe", "module", mod(MI, 0, 0), "x", 12, AXLE_L, "Vis d'axe M12 × 55, tête fraisée", "M12 × 55 countersunk axle screw", kg=0.055, mirror=True)
rod("ecrou-axe", "module", mod(MO, 0, 0), "x", 21, 8.5, "Écrou bas M12 + rondelle", "M12 thin nut + washer", kg=0.02, mirror=True)
RING = dict(od=20.0, body=18.0, flange_d=32.0, flange=3.0, bore=12.4)
rod("bague", "meuble", (XI, AXY, AXZ), "x", RING["od"], RING["body"], "Bague d'axe imprimée", "Printed axle bushing", col="orange", kg=0.007, mirror=True)
rod("collerette", "meuble", (XI - RING["flange"], AXY, AXZ), "x", RING["flange_d"], RING["flange"], "Bague d'axe imprimée", "Printed axle bushing", ref="bague", col="orange", kg=0.002, mirror=True)
rod("broche", "broche", (MI, AXY, AXZ - PIN_U), "x", 12, XO - MI, "Broche de blocage M12 × 70", "M12 × 70 locking pin", kg=0.07, mirror=True)
rod("bouton", "broche", (XO, AXY, AXZ - PIN_U), "x", 42, 22, "Poignée de broche imprimée", "Printed pin handle", col="orange", kg=0.02, mirror=True)

# verins a gaz, un par cote, au milieu de l'espace technique (dessines le long de +y, rotule a l'origine)
rod("rotule-meuble", "meuble", (XG - 5, AXY + STRUT_A[1], AXZ + STRUT_A[0]), "x", 14, XI - XG + 5, "Rotule à vis M8", "M8 ball stud", ref="rotule", kg=0.03, mirror=True)
rod("rotule-borne", "module", mod(MO, STRUT_B[1], STRUT_B[0]), "x", 14, XG + 5 - MO, "Rotule à vis M8", "M8 ball stud", ref="rotule", kg=0.03, mirror=True)
rod("verin-tube", "tube", (XG, 9, 0), "y", 18, STRUT_IN - 30, "Vérin à gaz", "Gas strut", ref="verin", col="anthracite", kg=0.25, mirror=True)
rod("verin-tige", "tige", (XG, -(STRUT_OUT - STRUT_IN + 20), 0), "y", 8, STRUT_OUT - STRUT_IN + 11, "Vérin à gaz", "Gas strut", ref="verin", kg=0.1, mirror=True)

# passage des cables, cote gauche : goulotte imprimee dans la fente, deux colliers
u0, v0, u1, v1 = SLOT
add("passe-cables", "module", rect(u1 - u0 - 0.6, v1 - v0 - 0.6), T, frame(mod(-MI, v0 + 0.3, u0 + 0.3), Z, Y, -X), "Goulotte de câbles imprimée", "Printed cable chute", col="orange", kg=0.02,
    windows=[[(4, 4), (u1 - u0 - 4.6, 4), (u1 - u0 - 4.6, v1 - v0 - 4.6), (4, v1 - v0 - 4.6)]])
add("collier-borne", "module", rect(40, 10), 3, frame(mod(-MO, 114, -110), Z, Y, -X), "Collier de câbles à visser", "Screw-on cable clip", ref="collier", col="anthracite", kg=0.005)
add("collier-meuble", "meuble", rect(40, 10), 3, frame((-XI, AXY + CLAMP[1] - 5, AXZ + CLAMP[0] - 20), Z, Y, X), "Collier de câbles à visser", "Screw-on cable clip", ref="collier", col="anthracite", kg=0.005)

# ==================================================================== pupitre : partie arriere plate, commandes inclinees
DX = MI - 12.7 - 0.3                          # demi-largeur du caisson
DU0, DU1 = -205.0, 197.0
under = lambda u: 45 - max(0.0, u) * np.tan(SLOPE) - (t / cos(SLOPE) if u > 0 else t)      # dessous du dessus
ds, dn = np.array([0, -sin(SLOPE), cos(SLOPE)]), np.array([0, cos(SLOPE), sin(SLOPE)])     # le long de la pente, et perpendiculaire


def on_slope(x, d, h):
    """Point des commandes : x en largeur, d depuis le bas de l'ecran le long de la pente, h au-dessus."""
    return mod(x, 45, 0) + ds * d + dn * h


CX, STICK, ROWS = (-180.0, 180.0), -88.0, ((-8.0, 94.0), (28.0, 82.0), (64.0, 82.0))       # centre de chaque joueur, joystick, boutons (dx, d)
STICK_D = 101.0
BTN = [(cx + dx, d + 38 * r) for cx in CX for r in (0, 1) for dx, d in ROWS]
SMALL = [(cx + dx, 45.0) for cx in CX for dx in (-8.0, 28.0)]
BOLT = np.array(SKIN[0]) + axes(SKIN[0], SKIN[1])[2] * -8.5 + axes(SKIN[0], SKIN[1])[3] * 14.5      # pointe de la targette (u, v)
BOLT_IN = float(BOLT[0]) - 1.4                  # a mi-epaisseur du dessus
add("dessus-bois", "tiroir", rect(2 * DX, 203.5), t, frame(mod(-DX, 35, DU0), X, Z, Y), "Dessus du pupitre, partie plate", "Panel top, flat part", holes=[(DX, BOLT_IN - TRAVEL - DU0, 13, "targette")])
add("dessus-commandes", "tiroir", rect(2 * DX, 216), t, frame(on_slope(-DX, 0, -t), X, ds, dn), "Dessus du pupitre, commandes", "Panel top, controls",
    holes=[(cx + STICK + DX, STICK_D, 24, "joystick") for cx in CX] + [(x + DX, d, 30, "bouton") for x, d in BTN] + [(x + DX, d, 24, "start") for x, d in SMALL] + [(DX, BOLT_IN / cos(SLOPE), 13, "targette")])
add("cote-pupitre", "tiroir", [(0, 0), (DU1 - DU0, 0), (DU1 - DU0, under(DU1) + 23.9), (-DU0, under(0.001) + 23.9), (0, 58.9)], T, frame(mod(DX, -24, DU0), Z, Y, -X), "Côté du pupitre", "Panel box side", mirror=True)
for k, u in (("arriere", DU0), ("milieu", -20.0)):
    add(f"traverse-pupitre-{k}", "tiroir", rect(2 * (DX - T), 59), T, frame(mod(-DX + T, -24, u), X, Y, Z), "Traverse du pupitre", "Panel box rail", ref="traverse-pupitre", windows=[[(40, -1), (110, -1), (110, 26), (40, 26)]])
add("facade-pupitre", "tiroir", rect(CW - 8, 37), T, frame(mod(-CW / 2 + 4, -25, DU1), X, Y, Z), "Façade du pupitre", "Panel front")
for n, g, x0, th in (("fixe", "module", MI - 4.5, 4.5), ("milieu", "rail", MI - 8.5, 3.6), ("mobile", "tiroir", DX + 0.1, 4.0)):
    add(f"coulisse-{n}", g, rect(300, 45 if n == "fixe" else 34 if n == "milieu" else 24), th, frame(mod(x0, 5 - (22.5 if n == "fixe" else 17 if n == "milieu" else 12), -105), Z, Y, X),
        "Coulisse à billes 300", "300 ball-bearing slide", ref="coulisse", col="acier", kg=0.14, mirror=True)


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
s = p + d * 14 + n * t
add("targette", "module", rect(36, 55), 9, frame(mod(-18, s[1], s[0]), X, v3(d), v3(n)), "Targette", "Barrel bolt", col="acier", kg=0.06)
add("targette-tige", "verrou", [(4 * cos(2 * pi * k / 24), 4 * sin(2 * pi * k / 24)) for k in range(24)], 82, frame(mod(0, BOLT[1], BOLT[0]), X, -v3(n), v3(d)), "Targette", "Barrel bolt", ref="targette", col="acier", kg=0.03)
BOLT_DIR = d
s = p + d * 52
for nme, x, dia, L, fr, en, col in (("marche", -290, 24, 6, "Bouton de marche", "Power button", "orange"), ("reset", -225, 14, 2, "Bouton de reset", "Reset button", "anthracite"), ("usb", 0, 30, 2, "Prises USB", "USB ports", "anthracite"), ("volume", 280, 38, 16, "Molette de volume", "Volume knob", "orange")):
    q = [(dia / 2 * cos(2 * pi * k / 28), dia / 2 * sin(2 * pi * k / 28)) for k in range(28)]
    add(nme, "module", q, L, frame(mod(x, s[1], s[0]), X, v3(d), -v3(n)), fr, en, col=col, kg=0.03, equip=True)

# ==================================================================== plaque au sol, tiree au pied
PZ0, PZ1 = -465.0, -3.0
add("plaque", "plaque", rect(600, PZ1 - PZ0), t, frame((-300, 0, PZ1), X, -Z, Y), "Plaque au sol", "Floor plate")
add("nez-plaque", "plaque", rect(600, 12), t, frame((-300, t, PZ1), X, -Z, Y), "Nez de plaque", "Plate nose")
for k, z in (("avant", -2 * T - PLATE_TRAVEL - T), ("arriere", PZ0)):
    add(f"barre-plaque-{k}", "plaque", rect(600, 30), T, frame((-300, t, z), X, Y, Z), "Barre de plaque", "Plate bar", ref="barre-plaque")

# ==================================================================== equipement
p, L, sd, sn = axes(K1, K2)
at = lambda a, b: p + sd * a + sn * b
o = at(6.5, t + 3)
add("ecran", "module", rect(713, 427), 50, frame(mod(-356.5, o[1], o[0]), X, v3(sd), v3(sn)), "Écran 32 pouces", "32-inch monitor", col="ecran", kg=5.0, equip=True)
o = at(100, t + 53.1)
add("ecran-bosse", "module", rect(400, 240), t + MON_D - (t + 53.1) - 0.2, frame(mod(-200, o[1], o[0]), X, v3(sd), v3(sn)), "Écran 32 pouces", "32-inch monitor", ref="ecran", col="anthracite", kg=1.3, equip=True)
q, L, d, n = axes(SKIN[2], SKIN[3])
for i, x in enumerate((-255, 255)):
    o = q + d * 153.5 + n * (t + 0.1)
    add(f"enceinte-{i + 1}", "module", [(65 * cos(2 * pi * k / 36), 65 * sin(2 * pi * k / 36)) for k in range(36)], 55, frame(mod(x, o[1], o[0]), X, v3(d), v3(n)), "Haut-parleur", "Speaker", ref="enceinte", col="anthracite", kg=0.6, equip=True)
p, L, d, n = axes(SKIN[3], SKIN[4])
o = p + d * 18 + n * (t + 0.2)
add("diffuseur", "module", rect(700, 86), 3, frame(mod(-350, o[1], o[0]), X, v3(d), v3(n)), "Plaque diffusante du bandeau", "Marquee diffuser sheet", col="lumiere", kg=0.25, equip=True)
add("ampli", "module", rect(120, 80), 30, frame(mod(120, 60.1, -60), X, -Z, Y), "Ampli et hub USB de la borne", "Arcade amplifier and USB hub", col="anthracite", kg=0.4, equip=True)
for nme, x, w0, dp, h0, i, fr, en, kg in (("mini-pc", -330, 180, 180, 45, 1, "Mini-PC", "Mini PC", 1.5), ("hub", 150, 110, 40, 25, 1, "Hub USB", "USB hub", 0.1), ("console", -300, 300, 180, 60, 0, "Console", "Console", 3.0)):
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


def Tm(v):
    m = np.eye(4)
    m[:3, 3] = v
    return m


def Rx(deg):
    c, s = cos(radians(deg)), sin(radians(deg))
    m = np.eye(4)
    m[1:3, 1:3] = [[c, -s], [s, c]]
    return m


def Ry(deg):
    c, s = cos(radians(deg)), sin(radians(deg))
    m = np.eye(4)
    m[0, 0], m[0, 2], m[2, 0], m[2, 2] = c, s, -s, c
    return m


def group_matrix(g, theta=0.0, s=0.0, doors=0.0, plate=0.0, pin=0.0, bolt=0.0, name=""):
    """theta : 0 borne, 180 range ; s : pupitre ; doors : degres ; plate : sortie ; pin : recul des broches ; bolt : levee de la targette."""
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
    if g in ("tube", "tige"):                             # verin : du point fixe du meuble a la rotule de la borne
        b = (M @ np.append(mod(0, STRUT_B[1], STRUT_B[0]), 1))[:3]
        a = np.array([0, AXY + STRUT_A[1], AXZ + STRUT_A[0]])
        turn = Rx(degrees(atan2(b[2] - a[2], b[1] - a[1])))
        return Tm(a if g == "tube" else b) @ turn
    if g == "plaque":
        return Tm((0, 0, plate))
    if g == "broche":
        return Tm((pin if name.endswith("-D") else -pin, 0, 0))
    if g in ("porteD", "porteG"):
        k = 1 if g == "porteD" else -1
        h = Tm((k * HGX, 0, HGZ))
        return h @ Ry(k * doors) @ np.linalg.inv(h)
    return np.eye(4)


def strut_length(theta):
    a = radians(theta)
    u, v = STRUT_B[0] * cos(a) + STRUT_B[1] * sin(a), -STRUT_B[0] * sin(a) + STRUT_B[1] * cos(a)
    return hypot(u - STRUT_A[0], v - STRUT_A[1])


def mass(p):
    return p["kg"] if p["kg"] is not None else section(p).area() * p["t"] * RHO * 1e-9
