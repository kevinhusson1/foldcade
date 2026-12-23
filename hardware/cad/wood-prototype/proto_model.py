# SPDX-License-Identifier: CERN-OHL-P-2.0
# Attribution : FoldCade contributors
"""FoldCade : prototype simplifie en bois, a l'echelle 1. Toutes les cotes sont en mm reels.

Repere : x largeur, y hauteur (sol = 0), z profondeur (facade = 0, mur = -500).
Module : u vers l'avant, v vers le haut, comptes depuis l'axe, borne droite.
Chaque planche est un contour 2D (a, b) + des percages + une position : la vue 3D, les plans, la liste
de debit et les verifications sortent tous de cette unique description.
"""
from math import cos, hypot, pi, radians, sin

import manifold3d as mf
import numpy as np

# ---- cotes maitresses, identiques a la version finale (hardware/cad/scale-model-1-5/params.json)
W, H, D = 760.0, 950.0, 500.0                 # meuble ferme
AXY, AXZ = 905.0, -255.0                      # axe de retournement
# ---- propres au prototype
T, t = 18.0, 10.0                             # deux epaisseurs de contreplaque, pas une de plus
GAP = 12.0                                    # jeu entre module et cote : loge les cales et l'ecrou
FOOT = 13.0                                   # patin : chute de 10 + feutre de 3
XI, XO = W / 2 - T, W / 2                     # cote du meuble : faces interieure et exterieure
MO, MI = XI - GAP, XI - GAP - T               # flanc du module
CW = 2 * MI                                   # largeur commune de toutes les traverses du module
FLOOR0, FLOOR1 = 42.0, 60.0
UB, UF, VB = -225.0, 215.0, -45.0             # module : arriere, avant, dessous
FLANK = [(UB, VB), (UF, VB), (UF, 60), (0, 60), (0, 295), (-75, 647), (-30, 662), (-15, 812), (-105, 812), (UB, 692)]
PIN_U, BLOCK_U = 150.0, 195.0                 # broche et cales : tout est sur la ligne de l'axe
TRAVEL, PLATE_TRAVEL = 200.0, 240.0
DOOR_Y0, DOOR_Y1 = 26.0, 948.0
HGX, HGZ = XO + 3.0, 3.0                      # noeud de charniere, a l'angle avant exterieur
RHO = 480.0                                   # peuplier, kg/m3 (fiches vues : 400 a 550)

GROUPS = ("meuble", "porteD", "porteG", "module", "tiroir", "rail", "verrou", "broche", "plaque")
PARTS = {}


def frame(o, ex, ey, ez):
    m = np.eye(4)
    m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = ex, ey, ez, o
    return m


def rect(a, b):
    return [(0, 0), (a, 0), (a, b), (0, b)]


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
add("cote", "meuble", rect(D - T - t, SIDE_H), T, frame((XI, FOOT, -T), -Z, Y, X), "Côté du meuble", "Cabinet side", mirror=True,
    holes=[(-AXZ - T, AXY - FOOT, 20, "axe"), (-AXZ - T + PIN_U, AXY - FOOT, 13, "broche")], note=("a = depuis le chant avant", "a = from the front edge"))
add("fond", "meuble", rect(2 * XI, D - T - t), T, frame((-XI, FLOOR0, -T), X, -Z, Y), "Fond", "Floor")
for k, z in (("avant", -T), ("arriere", -D + t + T)):
    add(f"traverse-{k}", "meuble", rect(2 * XI, FLOOR0 - FOOT), T, frame((-XI, FOOT, z - T), X, Y, Z), "Traverse sous le fond", "Rail under the floor", ref="traverse")
add("dos-meuble", "meuble", rect(W, SIDE_H), t, frame((-XO, FOOT, -D), X, Y, Z), "Dos du meuble", "Cabinet back", holes=[(W / 2, 120, 60, "câble")])
for i, u in enumerate((-BLOCK_U, BLOCK_U)):
    add(f"cale-fixe-{i + 1}", "meuble", rect(50, 40), t, frame((XI - t, AXY - 15 - 40, AXZ + u + 25), -Z, Y, X), "Cale de butée, côté", "Stop block, side", ref="cale-fixe", mirror=True)
for i, z in enumerate((-90.0, -D + 20)):
    add(f"patin-{i + 1}", "meuble", rect(60, 60), FOOT, frame((XO - 65, 0, z + 60), X, -Z, Y), "Patin (chute de 10 + feutre)", "Foot (10 offcut + felt)", ref="patin", mirror=True)
add("porte", "porteD", rect(XO - 1.5, DOOR_Y1 - DOOR_Y0), T, frame((1.5, DOOR_Y0, -T), X, Y, Z), "Porte", "Door", mirror=True)
add("couvre-joint", "porteD", rect(335, 10), t, frame((6, DOOR_Y1 - 10, -T - t), X, Y, Z), "Couvre-joint de porte", "Door top strip", mirror=True)
for i, y in enumerate((95.0, 455.0, 815.0)):
    rod(f"noeud-{i + 1}", "meuble", (HGX, y, HGZ), "y", 6, 60, "Charnière 270°", "270° hinge", ref="charniere", kg=0.03, mirror=True)
    add(f"aile-cote-{i + 1}", "meuble", rect(32, 60), 1.5, frame((XO, y, -22), -Z, Y, X), "Charnière 270°", "270° hinge", ref="charniere", col="acier", kg=0.03, mirror=True)
    add(f"aile-porte-{i + 1}", "porteD", rect(32, 60), 1.5, frame((XO - 38, y, 0), X, Y, Z), "Charnière 270°", "270° hinge", ref="charniere", col="acier", kg=0.03, mirror=True)

# ==================================================================== module : deux flancs + des traverses de meme largeur
add("flanc", "module", [(u - UB, v - VB) for u, v in FLANK], T, frame(mod(MO, VB, UB), Z, Y, -X), "Flanc du module", "Module flank", mirror=True,
    holes=[(-UB, -VB, 12, "axe"), (-UB - PIN_U, -VB, 13, "broche"), (-UB + PIN_U, -VB, 13, "broche"), (-UB - 60, -VB + 90, 20, "câble")])
add("cale-mobile", "module", rect(50, 30), t, frame(mod(MO, -15, -BLOCK_U - 25), Z, Y, -X) @ np.diag([1, 1, -1, 1]), "Cale de butée, module", "Stop block, module", mirror=True)
add("plateau", "module", rect(CW, UF - UB), T, frame(mod(-MI, VB, UF), X, -Z, Y), "Plateau (dessus du meuble)", "Deck (cabinet top)")
add("tablette", "module", rect(CW, 205), t, frame(mod(-MI, 50, -10), X, -Z, Y), "Tablette", "Shelf")


def edge(name, i, a0, a1, fr, en, **kw):
    """Panneau de 10 pose sur l'arete i du flanc ; a0, a1 : retraits aux deux bouts."""
    p, q = np.array(FLANK[i]), np.array(FLANK[(i + 1) % len(FLANK)])
    L = hypot(*(q - p))
    d = (q - p) / L
    n = np.array([-d[1], d[0]])                # vers l'interieur (contour en sens direct dans (u, v))
    s = p + d * a0
    v3 = lambda e: np.array([0, e[1], e[0]])
    add(name, "module", rect(CW, L - a0 - a1), t, frame(mod(-MI, s[1], s[0]), X, v3(d), v3(n)), fr, en, **kw)
    return p, d, n, L


BAT = []


def batten(i, a0, a1):
    """Tasseau 20 x 20 colle sur le flanc, en retrait de 10 mm : le panneau vient a fleur."""
    p, q = np.array(FLANK[i]), np.array(FLANK[(i + 1) % len(FLANK)])
    L = hypot(*(q - p))
    d = (q - p) / L
    n = np.array([-d[1], d[0]])
    s = p + d * a0 + n * t
    v3 = lambda e: np.array([0, e[1], e[0]])
    k = len(BAT) + 1
    BAT.append(round(L - a0 - a1))
    add(f"tasseau-{k}", "module", rect(20, L - a0 - a1), 20, frame(mod(MI - 20, s[1], s[0]), X, v3(d), v3(n)), "Tasseau 20 × 20", "20 × 20 batten", ref="tasseau", mirror=True)


SCR_L = hypot(75, 352)
edge("bandeau-bas", 3, -10, 1, "Panneau bas (haut-parleurs)", "Lower panel (speakers)", holes=[(CW / 2 + s * 230, 130, 80, "haut-parleur") for s in (-1, 1)])
edge("panneau-ecran", 4, 1.6, 0, "Panneau d'écran", "Screen panel", windows=[[(CW / 2 - 299, 12), (CW / 2 + 299, 12), (CW / 2 + 299, 348), (CW / 2 - 299, 348)]])
edge("sous-fronton", 5, 0, 11, "Dessous du fronton", "Marquee underside")
edge("fronton", 6, 0, 1, "Fronton", "Marquee")
edge("dessus-fronton", 7, 11.2, 4.2, "Dessus du fronton", "Marquee top")
edge("pan-coupe", 8, 4.2, 4.2, "Pan coupé", "Chamfer panel")
edge("dos-module", 9, 4.2, T + 1, "Dos du module, vissé", "Module back, screwed on")
batten(3, 25, 15)
batten(4, 15, 20)
batten(6, 35, 35)
batten(8, 25, 25)
batten(9, 30, 125)
add("tasseau-6", "module", rect(20, 160), 20, frame(mod(MI - 20, 60, -30), X, -Z, Y), "Tasseau 20 × 20", "20 × 20 batten", ref="tasseau", mirror=True)
BAT.append(160)

# axe : vis M12 x 50 a tete fraisee, serree sur le flanc par un ecrou bas ; tourne dans une bague imprimee
rod("vis-axe", "module", mod(MI, 0, 0), "x", 12, 50, "Vis d'axe M12 × 50, tête fraisée", "M12 × 50 countersunk axle screw", kg=0.05, mirror=True)
rod("ecrou-axe", "module", mod(MO, 0, 0), "x", 21, 8.5, "Écrou bas M12 + rondelle", "M12 thin nut + washer", kg=0.02, mirror=True)
RING = dict(od=20.0, body=18.0, flange_d=32.0, flange=3.0, bore=12.4)
rod("bague", "meuble", (XI, AXY, AXZ), "x", RING["od"], RING["body"], "Bague d'axe imprimée", "Printed axle bushing", col="orange", kg=0.007, mirror=True)
rod("collerette", "meuble", (XI - RING["flange"], AXY, AXZ), "x", RING["flange_d"], RING["flange"], "Bague d'axe imprimée", "Printed axle bushing", ref="bague", col="orange", kg=0.002, mirror=True)
rod("broche", "broche", (MI, AXY, AXZ - PIN_U), "x", 12, 48, "Broche de blocage M12 × 60", "M12 × 60 locking pin", kg=0.06, mirror=True)
rod("bouton", "broche", (XO, AXY, AXZ - PIN_U), "x", 42, 22, "Poignée de broche imprimée", "Printed pin handle", col="orange", kg=0.02, mirror=True)

# ==================================================================== pupitre
DX = 319.0                                    # demi-largeur du caisson : (664 - 2 x 12,7) / 2, moins un demi-jeu
DU0, DU1 = -205.0, 197.0
STICKS, BTNS = [(-245, 95), (75, 95)], [(x0 + dx, u0) for x0 in (-245, 75) for u0 in (75, 115) for dx in (85, 121, 157)]
VR_U = 10.0                                   # targette
top_holes = [(x + DX, u - DU0, 24, "joystick") for x, u in STICKS] + [(x + DX, u - DU0, 30, "bouton") for x, u in BTNS] + [(DX, VR_U - DU0, 10, "targette"), (DX, VR_U - TRAVEL - DU0, 10, "targette")]
add("dessus-pupitre", "tiroir", rect(2 * DX, DU1 - DU0), t, frame(mod(-DX, 35, DU0), X, Z, Y), "Dessus du pupitre", "Control panel top", holes=top_holes)
add("cote-pupitre", "tiroir", rect(DU1 - DU0, 59), T, frame(mod(DX, -24, DU0), Z, Y, -X), "Côté du pupitre", "Panel box side", mirror=True)
for k, u in (("arriere", DU0), ("milieu", -20.0)):
    add(f"traverse-pupitre-{k}", "tiroir", rect(2 * (DX - T), 59), T, frame(mod(-DX + T, -24, u), X, Y, Z), "Traverse du pupitre", "Panel box rail", ref="traverse-pupitre")
add("facade-pupitre", "tiroir", rect(CW - 8, 70), T, frame(mod(-CW / 2 + 4, -25, DU1), X, Y, Z), "Façade du pupitre", "Panel front")
for n, g, x0, th in (("fixe", "module", MI - 4.5, 4.5), ("milieu", "rail", MI - 8.5, 3.6), ("mobile", "tiroir", DX + 0.1, 4.0)):
    add(f"coulisse-{n}", g, rect(300, 45 if n == "fixe" else 34 if n == "milieu" else 24), th, frame(mod(x0, 5 - (22.5 if n == "fixe" else 17 if n == "milieu" else 12), -105), Z, Y, X),
        "Coulisse à billes 300", "300 ball-bearing slide", ref="coulisse", col="acier", kg=0.14, mirror=True)
for i, (x, u) in enumerate(STICKS):
    rod(f"manche-{i + 1}", "tiroir", mod(x, 45, u), "y", 9, 42, "Joystick", "Joystick", ref="joystick", kg=0.05, equip=True)
    rod(f"boule-{i + 1}", "tiroir", mod(x, 80, u), "y", 32, 30, "Joystick", "Joystick", ref="joystick", col="orange", kg=0.05, equip=True)
    add(f"embase-{i + 1}", "tiroir", rect(95, 60), 45, frame(mod(x - 47, -11, u + 30), X, -Z, Y), "Joystick", "Joystick", ref="joystick", col="anthracite", kg=0.25, equip=True)
for i, (x, u) in enumerate(BTNS):
    rod(f"bouton-jeu-{i + 1}", "tiroir", mod(x, 45, u), "y", 33, 5, "Bouton", "Button", ref="bouton-jeu", col="orange" if i < 6 else "anthracite", kg=0.03, equip=True)
add("targette", "module", rect(36, 55), 9, frame(mod(-18, 75, 0), X, Y, Z), "Targette", "Barrel bolt", col="acier", kg=0.06)
rod("targette-tige", "verrou", mod(0, 35.5, VR_U), "y", 8, 89.5, "Targette", "Barrel bolt", ref="targette", kg=0.03)

# ==================================================================== plaque au sol, tiree au pied
PZ0, PZ1 = -465.0, -3.0
add("plaque", "plaque", rect(600, PZ1 - PZ0), t, frame((-300, 0, PZ1), X, -Z, Y), "Plaque au sol", "Floor plate")
add("nez-plaque", "plaque", rect(600, 12), t, frame((-300, t, PZ1), X, -Z, Y), "Nez de plaque", "Plate nose")
for k, z in (("avant", -2 * T - PLATE_TRAVEL - T), ("arriere", PZ0)):
    add(f"barre-plaque-{k}", "plaque", rect(600, 30), T, frame((-300, t, z), X, Y, Z), "Barre de plaque", "Plate bar", ref="barre-plaque")

# ==================================================================== equipement (facultatif au premier essai)
sd, sn = np.array([-75, 352]) / SCR_L, np.array([-352, -75]) / SCR_L
so = np.array([0, 295]) + sd * 0.5 + sn * (t + 0.5)
v3 = lambda e: np.array([0, e[1], e[0]])
add("ecran", "module", rect(622, 358), 40, frame(mod(-311, so[1], so[0]), X, v3(sd), v3(sn)), "Écran 27 pouces", "27-inch monitor", col="ecran", kg=4.5, equip=True)
add("pc", "module", rect(260, 150), 70, frame(mod(-130, 61, -55), X, -Z, Y), "Mini-PC", "Mini PC", col="anthracite", kg=2.5, equip=True)
OTHER = 1.5                                   # cables, haut-parleurs, alimentation (kg, au centre du module)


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
        return M @ Tm((0, bolt, 0))
    if g == "plaque":
        return Tm((0, 0, plate))
    if g == "broche":
        return Tm((pin if name.endswith("-D") else -pin, 0, 0))
    if g in ("porteD", "porteG"):
        k = 1 if g == "porteD" else -1
        h = Tm((k * HGX, 0, HGZ))
        return h @ Ry(k * doors) @ np.linalg.inv(h)
    return np.eye(4)


def mass(p):
    return p["kg"] if p["kg"] is not None else section(p).area() * p["t"] * RHO * 1e-9
