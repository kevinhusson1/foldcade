"""FoldCade - maquette fonctionnelle imprimable du concept C2 (echelle 1:5).

Parametric printable working model of concept C2. Licence : CERN-OHL-P-2.0 (modele), MIT (code).
Attribution : FoldCade contributors.

Reperes (mm imprimes) :
  meuble  : x largeur (0 au centre), y hauteur (sol = 0), z profondeur (facade = 0, mur = -D)
  module  : x, v (haut), u (vers l'avant), origine sur l'axe de retournement
  Rotation du module : theta = 0 en mode borne, 180 deg range. (v, u) tourne comme rotation.x de three.js.
Tout ce qui est orange est le mecanisme.
"""
import json
from math import atan2, cos, degrees, hypot, pi, radians, sin, tan
from pathlib import Path

from build123d import (Align, Axis, Box, CenterArc, Circle, Cone, Cylinder, Plane, Polygon, Pos,
                       Rectangle, SlotArc, Sphere, chamfer, extrude, mirror)

HERE = Path(__file__).resolve().parent
T = json.loads((HERE / "params.json").read_text(encoding="utf-8"))
S, C, M = T["scale"], {k: v * T["scale"] for k, v in T["concept"].items()}, T["model"]
TILT, SLOPE, N_BTN = radians(T["concept"]["tilt"]), radians(T["concept"]["slope"]), T["concept"]["buttons"]
FIT, SL = M["fit"], M["slide"]

# ------------------------------------------------------------------ cotes derivees
AX_Y = C["pivotY"]                                       # hauteur de l'axe
AX_Z = (C["tb"] + C["D"] - C["td"]) / 2 - C["D"]          # axe en z
WI = C["W"] / 2 - C["t"]                                 # face interieure des flancs du meuble
WC = WI + M["core"]                                      # face exterieure du coeur
WO = WC + M["skin"]                                      # face exterieure du meuble
WM = WI - C["sideGap"]                                   # face exterieure du module
WF = WM - M["flank"]                                     # face interieure des flancs du module
A = C["plateOff"]                                        # dessous du plateau (module)
TP = 3.6                                                 # epaisseur du plateau
DECK = A + TP                                            # dessus du plateau
UB, UF = -C["modDepth"] / 2, C["modDepth"] / 2
VP = A + C["deckH"]                                      # dessus du pupitre
HC = AX_Y - A                                            # hauteur du meuble
TRAVEL = C["drawerTravel"]
PANEL_T = 2.4                                            # dos du module
UR = UB + PANEL_T                                        # arriere des flancs du module
DROP = UF * tan(SLOPE)                                   # baisse du bord avant des commandes
SU = C["stripU"]                                         # pied de la bande de boutons, sous l'ecran
VSB, SCL = VP + C["strip"], C["screenL"]                 # bas et longueur du logement d'ecran
SCR_W, SCR_H = C["imageW"], C["imageH"]
MON_W, MON_H, MON_T = C["monitorW"], C["monitorH"], C["monitorT"]
UST, VST = -SCL * sin(TILT), VSB + SCL * cos(TILT)
UMQ, VMQ, VTOP = C["hoodU"], C["hoodV"], C["hoodV"] + C["hoodH"]          # casquette
UTB, VBK = C["topU"], VTOP - C["topCh"]
VBR = VBK + PANEL_T * (VTOP - VBK) / (UTB - UB)
Y0C = 2.4                                                # bas des flancs du meuble
V0C = Y0C - AX_Y
UC0, UC1 = -C["D"] - AX_Z, -C["td"] - 0.2 - AX_Z          # flancs du meuble en u (0,2 mm de jeu derriere les portes)
BASE_Y0, BASE_Y1, LID_T = 3.0, C["floorIn"], 1.2
DOOR_Y0, DOOR_Y1, DOOR_T = C["floorIn"] - 3.6, HC, C["td"]          # portes toute hauteur
HINGE_X, HINGE_Z, KNUCKLE = WO + 0.3, 0.0, 1.85          # axe a l'angle avant exterieur : ouverture a 270 deg
# mecanisme
CR, LD = M["crank_r"], M["lever_d"]
PLATE_STROKE = C["stabX"] + 40 * S
LA = AX_Y - LD - 4.6                                     # bras bas du levier (pivot -> pion de plaque)
RS, AS = hypot(M["stop_u"], M["stop_v"]), degrees(atan2(M["stop_v"], M["stop_u"]))
UBUMP, NUB0, NUB1 = 40.5, 38.0, 43.0                     # languette de verrou du tiroir
TV0, TV1 = -4.4, 1.0
BUMP_TIP, LAND = WF - M["bump_h"], WF - SL
GROOVE_W, GROOVE_D = 2 * M["pin_r"] + 0.6, 1.8


# ------------------------------------------------------------------ outils
def ext(sk, x0, x1):
    """Extrude une esquisse (u, v) entre x0 et x1."""
    return extrude(Plane((x1, 0, 0), x_dir=(0, 0, 1), z_dir=(-1, 0, 0)) * sk, amount=x1 - x0)


def poly(*pts):
    """Polygone ferme, toujours anti-horaire (sinon l'extrusion part dans l'autre sens)."""
    if sum(pts[i - 1][0] * pts[i][1] - pts[i][0] * pts[i - 1][1] for i in range(len(pts))) < 0:
        pts = pts[::-1]
    return Polygon(*pts, align=None)


def rect(u0, u1, v0, v1):
    return Pos((u0 + u1) / 2, (v0 + v1) / 2) * Rectangle(u1 - u0, v1 - v0)


def disc(u, v, r):
    return Pos(u, v) * Circle(r)


def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


def abox(x0, x1, y0, y1, z0, z1):
    """Boite donnee en repere meuble, exprimee dans le repere de l'axe."""
    return box(x0, x1, y0 - AX_Y, y1 - AX_Y, z0 - AX_Z, z1 - AX_Z)


def cyl(x, y, z, r, h, axis="y"):
    """Cylindre dont la base est en (x, y, z), le long de +axis."""
    d = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}[axis]
    return Plane((x, y, z), z_dir=d) * Cylinder(r, h, align=(Align.CENTER, Align.CENTER, Align.MIN))


def ext_y(sk_pts, y0, y1):
    """Extrude un polygone (x, z) selon y."""
    pl = Plane((0, y0, 0), x_dir=(1, 0, 0), z_dir=(0, 1, 0))      # y local = -z
    return extrude(pl * poly(*[(x, -z) for x, z in sk_pts]), amount=y1 - y0)


def mir(p):
    return mirror(p, about=Plane.YZ)


def offset_poly(pts, d):
    """Decale chaque cote i (pts[i] -> pts[i+1]) de d[i] vers l'interieur (polygone horaire ou non)."""
    n = len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n)) / 2
    sg = 1 if area > 0 else -1
    lines = []
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        L = hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / L * sg, (x1 - x0) / L * sg
        lines.append((x0 + nx * d[i], y0 + ny * d[i], x1 - x0, y1 - y0))
    out = []
    for i in range(n):
        x1, y1, a1, b1 = lines[i - 1]
        x2, y2, a2, b2 = lines[i]
        t = ((x2 - x1) * b2 - (y2 - y1) * a2) / (a1 * b2 - b1 * a2)
        out.append((x1 + a1 * t, y1 + b1 * t))
    return out


# ------------------------------------------------------------------ lois de mouvement (degres, mm)
def lever_angle(theta):
    """Angle du levier (deg) ; positif = bas du levier vers l'avant."""
    t = radians(theta)
    return degrees(atan2(CR * cos(t), LD + CR * sin(t)))


def plate_pos(theta):
    """Avance de la plaque depuis sa position rangee."""
    return LA * (sin(radians(lever_angle(theta))) - sin(radians(lever_angle(180))))


def tongue_push(s):
    """Deplacement vers l'exterieur du verrou de tiroir quand le tiroir est sorti de s."""
    full = LAND - BUMP_TIP
    tip = 1.2
    u = UBUMP - s                                         # position de la bosse, repere tiroir
    prof = drawer_land()
    best = 0
    for k in range(-4, 5):
        uu = u + tip * k / 4
        for (u0, x0), (u1, x1) in zip(prof, prof[1:]):
            if min(u0, u1) <= uu <= max(u0, u1) and u0 != u1:
                best = max(best, x0 + (x1 - x0) * (uu - u0) / (u1 - u0) - BUMP_TIP)
    return min(full, max(0, best))


def drawer_land():
    """Profil (u, x) du flanc du tiroir : rampe de verrouillage, palier, cran de pupitre sorti."""
    n = UBUMP - TRAVEL
    d = 0.7
    lo = BUMP_TIP - 0.4
    run = LAND - lo
    return [(41.5, lo), (UBUMP - 1.2 - 0.6, lo), (UBUMP - 1.8 - run, LAND), (n + 1.4 + d, LAND), (n + 1.4, LAND - d),
            (n - 1.4, LAND - d), (n - 1.4 - 0.45, LAND), (UR + 0.4 + 2.4, LAND), (UR + 0.4, LAND - 2.4)]


# ------------------------------------------------------------------ meuble
def _latch_beams(u_list, v0, v1, t):
    s = None
    for u in u_list:
        r = rect(u, u + t, v0, v1)
        s = r if s is None else s + r
    return s


LATCH = dict(col=(24.0, 29.5), v0=-30.0, foot=(-80.0, -74.0), t=1.2, head=(-32.0, -22.0))
CRAN = dict(col=(24.0, 29.5), v0=-7.0, foot=(-37.0, -31.0), t=1.4)


def latch():
    """Loquet automatique (flanc droit, avant) : passe seul, se libere en poussant le bouton."""
    x0, x1 = WI + 2.5, WI + 3.9
    c0, c1 = LATCH["col"]
    v0 = LATCH["v0"]
    flat = rect(c0, c1, v0, 2.45) + rect(c0, 33.2, -2.6, 2.45) + rect(c0, 45, v0, v0 + 5.5)
    flat += _latch_beams((c0, c1 - LATCH["t"]), LATCH["foot"][1], v0, LATCH["t"])
    flat += rect(22.5, 31, *LATCH["foot"])
    p = ext(flat, x0, x1)
    p += ext(rect(43.6, 49.4, *LATCH["head"]), WI + 1.0, x1)
    p += ext(poly((26.5, 2.45), (33.2, 2.45), (33.2, 1.0), (29.6, -2.6), (26.5, -2.6)), WI + 0.3, x0)
    return p


def _cran_front():
    x0, x1 = WI + 2.5, WI + 3.9
    c0, c1 = CRAN["col"]
    v0 = CRAN["v0"]
    flat = rect(c0, c1, v0, 2.45) + rect(c0, 31.8, -1.2, 2.45)
    flat += _latch_beams((c0, c1 - CRAN["t"]), CRAN["foot"][1], v0, CRAN["t"]) + rect(22.5, 31, *CRAN["foot"])
    tooth = poly((27, 3.2), (31.45, 3.2), (31.95, 2.7), (31.95, 1.2), (29.55, -1.2), (27, -1.2))
    return ext(flat, x0, x1) + ext(tooth, WI + 0.3, x0)


def cran_stowed():
    """Cran de position rangee (flanc droit, arriere)."""
    return Pos(0, -2 * M["stop_v"], 0) * mirror(_cran_front(), about=Plane.XY)


def cran_arcade():
    """Cran de position borne (flanc gauche, avant)."""
    return mir(_cran_front())


def _cavity_latch(kind):
    x0, x1, xo = WI, WI + 2.4, WC
    if kind == "latch":
        L, back = LATCH, 3.4
    else:
        L, back = CRAN, 1.8
    c0, c1 = L["col"]
    v0, g = L["v0"], 0.4
    top = 2.45 + 0.35
    s = rect(c0 - back, c1 + g, v0 - g, top) + rect(c0 - back, 33.6, -3.2, top)
    s += rect(c0 - back, c1 + g, L["foot"][1] - 0.1, v0)
    s += rect(22.9 - 0.1, 31.5, L["foot"][0] - 0.1, L["foot"][1] + 0.1)       # pied decale : precontrainte 0,4 mm
    win = rect(c0 - back + 2.0, 34, -3.4 if kind == "latch" else -2.0, 3.5 if kind != "latch" else top)
    if kind == "latch":
        s += rect(c0 - back, UC1 + 1, v0 - g, v0 + 5.5 + g)
        hv0, hv1 = L["head"]
        head = ext(rect(40.0, UC1 + 1, hv0 - g, hv1 + g), WI + 0.7, xo + 1)
    p = ext(s, x1, xo + 1) + ext(win, x0 - 1, x1 + 0.1)
    return p + head if kind == "latch" else p


BACK_TABS = [(20, 34), (70, 84), (120, 134), (165, 179)]
BASE_TABS = [(-93, -80), (-21.5, -14)]
PEGS = [(-16.5, 2.5), (15.4, 2.5), (-42, -95), (42, -95), (-43, -150), (43, -150)]
HINGE_Y = [(5.5, 8.1), (171.7, 174.3)]


def lever_sweep(extra):
    """Emprise balayee par le levier (esquisse)."""
    s = disc(0, -LD, 4.2 + extra)
    lim = lever_angle(0)
    up, lo, w = 35.5, LA + 3.6, 3.5
    n = 6
    for i in range(n + 1):
        b = radians(-lim + 2 * lim * i / n)
        # haut du levier : oppose au bas
        def P(sv, sw):
            return (sv * -sin(b) + sw * cos(b), -LD + sv * cos(b) + sw * sin(b))
        e = extra
        s += poly(P(-lo - e, -w - e), P(-lo - e, w + e), P(up + e, w + e), P(up + e, -w - e))
    return s


def core(side="R"):
    """Coeur du flanc du meuble : palier, rainure de butee, poche de verrou, cavites du levier et du loquet."""
    p = ext(rect(UC0, UC1, V0C, HC - AX_Y), WI, WC)
    p -= ext(lever_sweep(0.6) & rect(-60, 60, V0C - 5, 7.2), WI + 2.4, WC + 1)
    p += ext(disc(0, -LD, 2.0), WI + 2.0, WI + 3.85)
    p -= ext(disc(0, 0, M["journal_r"] + 0.2), WI - 1, WC + 1)
    over = degrees((GROOVE_W / 2 - M["pin_r"]) / RS)
    arc = SlotArc(CenterArc((0, 0), RS, AS - 180 + over, 180 - 2 * over), GROOVE_W)
    p -= ext(arc, WI - 1, WI + GROOVE_D)
    p -= ext(disc(M["stop_u"], M["stop_v"], M["pin_r"] + 0.3), WI - 1, WC + 1)
    p -= ext(rect(NUB0 - 0.7, NUB1 + 0.7, TV0 - 0.4, TV1 + 0.4), WI - 1, WI + 2.3)
    p -= ext(rect(-28.8, 28.8, V0C - 1, 10.6 - AX_Y), WI - 1, WC + 1)                 # passage des pattes de plaque
    for y0, y1 in BACK_TABS:
        p -= abox(WI - 1, WI + 2.4, y0 - FIT, y1 + FIT, -C["D"] - 1, -C["D"] + 2.0 + FIT)
    for z0, z1 in BASE_TABS:
        p -= abox(WI - 1, WI + 2.4, BASE_Y0 - FIT, 9 + FIT, z0 - FIT, z1 + FIT)
    for u, v in PEGS:
        p -= ext(disc(u, v, 2.05), WC - 2.4, WC + 1)
    for y0, y1 in HINGE_Y:
        p -= abox(WI + 1.8, WC + 1, y0 - 0.1, y1 + 0.1, AX_Z + 37.4, 0)
    if side == "R":
        p -= _cavity_latch("latch")
        p -= Pos(0, -2 * M["stop_v"], 0) * mirror(_cavity_latch("cran"), about=Plane.XY)
        return p
    p -= _cavity_latch("cran")
    return mir(p)


def _to_cabinet(p):
    return Pos(0, AX_Y, AX_Z) * p


def skin():
    """Parement exterieur (droite), cache le mecanisme ; demontable, sans colle."""
    p = ext(rect(UC0, UC1, V0C, HC - AX_Y), WC, WO)
    for u, v in PEGS:
        p += ext(disc(u, v, 1.95), WC - 2.1, WC + 0.2)
    return p


def bracket():
    """Paumelle a 270 deg : axe en filament 1,75 mm a l'angle avant exterieur du meuble. Quatre pieces identiques."""
    y0, y1 = HINGE_Y[1]
    p = box(WI + 1.95, WC - 0.1, y0, y1, AX_Z + 37.7, -DOOR_T + 0.1) + box(HINGE_X - 3.5, HINGE_X, y0, y1, -DOOR_T + 0.02, 0)
    p += cyl(HINGE_X, y0, HINGE_Z, KNUCKLE, y1 - y0)
    return p - cyl(HINGE_X, y0 - 1, HINGE_Z, 0.95, 5)


def base():
    """Socle : bac a lest ferme par un couvercle, tenons lateraux."""
    w = WI - 0.1
    z0, z1 = -C["D"] + 2.1, -DOOR_T - 0.2
    p = box(-w, w, BASE_Y0, BASE_Y1, z0, z1)
    nx, nz, wall = 5, 3, 2.0
    cx, cz = (2 * w - 4 - wall * (nx - 1)) / nx, (z1 - z0 - 4 - wall * (nz - 1)) / nz
    for i in range(nx):
        for j in range(nz):
            x, z = -w + 2 + i * (cx + wall), z0 + 2 + j * (cz + wall)
            p -= box(x, x + cx, BASE_Y0 + 1.2, BASE_Y1 + 1, z, z + cz)
    p -= box(-w + 1.2, w - 1.2, BASE_Y1 - LID_T - 0.1, BASE_Y1 + 1, z0 + 1.2, z1 - 1.2)
    for sx in (-1, 1):
        for z in (-89, -12):
            p += cyl(sx * 64, BASE_Y0, z, 4.2, BASE_Y1 - LID_T - 0.1 - BASE_Y0)
            p -= cyl(sx * 64, BASE_Y0 - 1, z, 2.1, 6)
        for tz0, tz1 in BASE_TABS:
            p += box(min(sx * w, sx * (WI + 2.2)), max(sx * w, sx * (WI + 2.2)), BASE_Y0, 9, tz0, tz1)
    return p


CATCH = (4.0, 12.4)                                       # languettes de cran de porte (x), entre deux nervures du socle


def lid():
    """Fond visible du meuble : couvercle du lest et crans de portes."""
    w = WI - 0.1 - 1.2 - 0.2
    z0, z1 = -C["D"] + 2.1 + 1.4, -DOOR_T - 1.6
    p = box(-w, w, BASE_Y1 - LID_T, BASE_Y1, z0, z1)
    for sx in (-1, 1):
        a, b = sorted((sx * CATCH[0], sx * CATCH[1]))
        p -= box(a - 0.7, b + 0.7, 0, 20, -24, -6.6) - box(a, b, 0, 20, -24.1, -7.3)
        y = BASE_Y1 - 0.05
        p += ext(poly((-9.6, y), (-8.9, y + 0.75), (-8.5, y + 0.75), (-7.8, y)), a, b)
    return p


def foot():
    y = BASE_Y0
    return cyl(64, 0, -12, 4.0, y) + cyl(64, y - 0.1, -12, 2.0, 5.0)


def cabinet_back():
    w = WI - 0.1
    p = box(-w, w, BASE_Y0, HC, -C["D"], -C["D"] + 2.0)
    for y0, y1 in BACK_TABS:
        p += box(-WI - 2.2, WI + 2.2, y0, y1, -C["D"], -C["D"] + 2.0)
    for y in SHELF_Y:                                     # mortaises des etageres
        for x in SHELF_X:
            p -= box(x - 7 - FIT, x + 7 + FIT, y - SHELF_T - FIT, y + FIT, -C["D"] - 1, -C["D"] + 3)
    for y in (84.0, 87.5, 91.0, 119.0, 122.5, 126.0):     # ouies d'aeration derriere les appareils
        for x in (-56, -28, 0, 28, 56):
            p -= box(x - 9, x + 9, y, y + 1.6, -C["D"] - 1, -C["D"] + 3)
    return p - cyl(60, 24, -C["D"] - 1, 4, 5, "z")         # cable secteur


DOOR_LUGS = [(DOOR_Y0, DOOR_Y0 + 3.5), (HINGE_Y[1][0] - 3.8, HINGE_Y[1][0] - 0.25), (HINGE_Y[1][1] + 0.25, HINGE_Y[1][1] + 3.8)]
CATCH_Y = BASE_Y1 + 0.35


def door(side="R"):
    """Porte toute hauteur, d'une seule piece ; charnons a l'angle : elle se rabat a 270 deg contre le flanc."""
    x0, x1 = 0.3, WO - 0.3
    p = box(x0, x1, DOOR_Y0, DOOR_Y1, -DOOR_T, 0)
    p = chamfer(p.edges().filter_by(Axis.Y).group_by(Axis.X)[-1].sort_by(Axis.Z)[0], 0.4)
    h = KNUCKLE * sin(radians(45))
    for y0, y1 in DOOR_LUGS:                              # charnon + gousset a 45 deg (imprime sans support, dos sur le plateau)
        p += cyl(HINGE_X, y0, HINGE_Z, KNUCKLE, y1 - y0)
        p += ext_y([(x1 - 1, -DOOR_T), (HINGE_X + 2 * h - DOOR_T, -DOOR_T), (HINGE_X + h, -h), (HINGE_X, 0), (x1 - 1, 0)], y0, y1)
    p -= cyl(HINGE_X, HINGE_Y[1][0] - 0.25, HINGE_Z, 5.3, HINGE_Y[1][1] - HINGE_Y[1][0] + 0.5)
    for y0, y1 in DOOR_LUGS:
        p -= cyl(HINGE_X, y0 - 1, HINGE_Z, 1.05, y1 - y0 + 2)
    # mortaises du taquet et du couvre-joint (pieces collees au dos)
    p -= box(6 - FIT, 10.4 + FIT, CATCH_Y + 0.5 - FIT, CATCH_Y + 2.5 + FIT, -DOOR_T - 1, -1.1)
    for a in LIP_X:
        p -= box(a - FIT, a + 6 + FIT, HC - 1.9 - FIT, HC - 0.7 + FIT, -DOOR_T - 1, -DOOR_T + 1.5)
    if side == "R":
        hv0, hv1 = LATCH["head"]
        p -= box(WI + 0.4, WO, AX_Y + hv0 - 0.7, AX_Y + hv1 + 0.7, -DOOR_T - 1, -DOOR_T + 2.4)
        return p
    return mir(p)


def door_catch():
    """Taquet : clipse la porte fermee sur la languette du fond ; colle au dos de la porte."""
    y = CATCH_Y
    cat = box(CATCH[0] + 1, CATCH[1] - 1, y, y + 3.05, -DOOR_T - 7.4, -DOOR_T)
    cat -= ext(poly((-9.7, y - 0.1), (-8.7, y + 0.8), (-7.7, y - 0.1)), 4, 14)
    cat = chamfer(cat.edges().filter_by(Axis.X).group_by(Axis.Z)[0].sort_by(Axis.Y)[0], 0.8)
    return cat + box(6, 10.4, y + 0.5, y + 2.5, -DOOR_T - 0.1, -1.25)


LIP_X = (10.0, 54.0)


def door_lip():
    """Couvre-joint : ferme la fente entre le haut de la porte et le dessus du meuble ; colle au dos de la porte."""
    p = box(0.8, WI - 0.9, HC - 2.4, HC - 0.2, AX_Z + UF + 0.4, -DOOR_T)
    for a in LIP_X:
        p += box(a, a + 6, HC - 1.9, HC - 0.7, -DOOR_T - 0.1, -DOOR_T + 1.35)
    return p


# plaque anti-basculement : dessinee rangee (theta = 180)
_PZ = AX_Z - LA * sin(radians(lever_angle(0)))


def plate():
    z_n = -C["casterInset"] + 0.4 - 2.4                      # raccord du nez
    p = box(-56, 56, 0, 2.0, _PZ - 4, z_n)
    for sx in (-1, 1):
        a, b = sorted((sx * 55, sx * (WI + 2.3)))
        p += box(a, b, 0, 2.0, _PZ - 3.5, _PZ + 3.5)
        a, b = sorted((sx * (WI + 0.3), sx * (WI + 2.3)))
        p += box(a, b, 0, 9.8, _PZ - 3.5, _PZ + 3.5)
        p -= box(a - 1, b + 1, 3.0, 8.4, _PZ - 1.5, _PZ + 1.5)
    for x in (-40, 0, 40):
        p -= box(x - 6 - FIT, x + 6 + FIT, -1, 3, z_n - 4 - FIT, z_n + 1)
    return p


def plate_nose():
    z_n = -C["casterInset"] + 0.4 - 2.4
    p = box(-56, 56, 0, 2.0, z_n, z_n + 2.4)
    p = chamfer(p.edges().filter_by(Axis.X).group_by(Axis.Z)[-1].sort_by(Axis.Y)[-1], 1.0)
    for x in (-40, 0, 40):
        p += box(x - 6, x + 6, 0, 2.0, z_n - 4, z_n + 0.1)
    return p


def lever():
    """Levier a coulisse, dessine vertical (theta = 90), pivot en (0, -LD) repere axe."""
    x0, x1 = WI + 2.5, WI + 3.9
    s = rect(-3.0, 3.0, -LD - LA, 6.4) + disc(0, -LD, 4.2) + disc(0, -LD - LA, 3.5) + rect(-3.5, 3.5, -3.5, 6.4)
    s -= disc(0, -LD, 2.2)
    s -= rect(-1.65, 1.65, -1.9, 10)
    return ext(s, x0, x1) + ext(disc(0, -LD - LA, 1.3), WI + 0.4, x0 + 0.1)


def journal():
    """Tourillon : cle en D dans le flanc du module, portee dans le meuble, maneton excentre."""
    key = disc(0, 0, 5.4) & rect(-10, 4.0, -10, 10)
    p = ext(key, WM - 3.3, WM + 0.1) + ext(disc(0, 0, M["journal_r"]), WM, WI + 2.25)
    return p + ext(disc(-CR, 0, 1.5), WI + 2.2, WI + 3.8)


def stop_pin():
    u, v, r = M["stop_u"], M["stop_v"], M["pin_r"]
    return ext(disc(u, v, r) & rect(u - 5, u + 5, v - r + 0.35, v + 5), WM - 3.3, WI + 1.5)


# ------------------------------------------------------------------ module
SIL = [(UR, A + 1.4), (UF, A + 1.4), (UF, VP + 4 - DROP), (C["cheekU0"], VP + 4), (C["cheekU1"], C["cheekV1"]), (UMQ, VMQ), (UMQ, VTOP),
       (UTB, VTOP), (UR, VBR)]


def _flank_sk():
    s = poly(*SIL)
    s -= poly((UF + 1, VP + 5 - DROP), (UF - 2.5, VP + 4.4 - DROP), (UF, VP + 1.5 - DROP), (UF + 1, VP + 1.5 - DROP))
    s -= disc(0, 0, 5.5) & rect(-10, 4.1, -10, 10)
    s -= disc(M["stop_u"], M["stop_v"], M["pin_r"] + 0.1)
    return s


def _tongue():
    """Verrou de tiroir : languette flexible, bosse interieure, ergot affleurant."""
    x0 = WM - M["tongue_t"]
    p = ext(rect(M["tongue_u0"] - 0.5, NUB1, TV0, TV1), x0, WM) + ext(rect(NUB0, NUB1, TV0, TV1), WF, WM)
    b = [(NUB0 + 0.1, WF + 0.1), (UBUMP - 1.2, BUMP_TIP), (UBUMP + 1.2, BUMP_TIP), (NUB1 - 0.1, WF + 0.1)]
    return p + ext_y([(x, u) for u, x in b], TV0 + 0.5, TV1 - 0.6)


def _flank_right(tongue=True):
    p = ext(_flank_sk(), WF, WM)
    p -= ext(rect(M["tongue_u0"], NUB1 + 0.6, TV0 - 0.6, TV1 + 0.6), WF - 1, WM + 1)
    p += ext(_cradle(), WF - 4, WF + 0.1)
    return p + _tongue() if tongue else p


def _screen_frame(s0, s1, n0, n1):
    """Rectangle dans le repere de l'ecran : s le long de la face, n vers l'interieur."""
    ds, dn = (-sin(TILT), cos(TILT)), (-cos(TILT), -sin(TILT))
    f = lambda s, n: (s * ds[0] + n * dn[0], VSB + s * ds[1] + n * dn[1])
    return poly(f(s0, n0), f(s1, n0), f(s1, n1), f(s0, n1))


_MQL = VTOP - VMQ


def _marquee_frame(s0, s1, n0, n1):
    return rect(UMQ - n1, UMQ - n0, VMQ + s0, VMQ + s1)


# ecran : cadre (0 a 2 mm), ecran, puis traverse VESA appuyee sur deux tasseaux colles aux flancs
FRAME_T, REC = 2.0, 1.9
MN0, MN1 = FRAME_T + 0.1, FRAME_T + 0.1 + MON_T
VN0, VN1 = MN1 + 0.1, MN1 + 0.1 + 3.6                     # contreplaque de 18 mm
VS0, VS1 = SCL / 2 - 20, SCL / 2 + 20
SCR = dict(s0=(SCL - SCR_H) / 2, s1=(SCL + SCR_H) / 2, w=SCR_W / 2)
MQ = dict(s0=1.6, s1=21.6, w=69.0)
SH1 = (VP + SL, VP + SL + 2.0)                            # plancher sous ecran = plafond du tiroir
SH2 = (SH1[1] + 2.2, SH1[1] + 3.8)                        # tablette technique
CLIP_V = VTOP - 20.4                                      # glissiere haute du dos du module


def _cradle():
    """Tasseau derriere la traverse, avec un rebord dessous et un dessus : il porte l'ecran a l'endroit comme a l'envers."""
    s = _screen_frame(VS0 - 1.7, VS1 + 1.7, VN1 + 0.1, VN1 + 4)
    return s + _screen_frame(VS0 - 1.7, VS0 - 0.1, VN0 + 0.2, VN1 + 4) + _screen_frame(VS1 + 0.1, VS1 + 1.7, VN0 + 0.2, VN1 + 4)


def _strip_plane(x, k, off=0.0):
    """Repere pose sur la bande de boutons : x en largeur, k de bas (0) en haut (1), z sort vers le joueur."""
    du, dv = -SU, VSB - SH1[0]
    nu, nv = dv / hypot(du, dv), -du / hypot(du, dv)
    return Plane((x, SH1[0] + k * dv + off * nv, SU + k * du + off * nu), x_dir=(1, 0, 0), z_dir=(0, nv, nu))


def _hood_plane(x, k, off=0.0):
    """Repere sous la casquette : k de l'ecran (0) au bord avant (1), z sort vers le bas."""
    du, dv = UMQ - UST, VMQ - VST
    nu, nv = dv / hypot(du, dv), -du / hypot(du, dv)
    return Plane((x, VST + k * dv + off * nv, UST + k * du + off * nu), x_dir=(1, 0, 0), z_dir=(0, nv, nu))


BTN_X = dict(power=-58.0, reset=-45.0, usb=(-4.6, 4.6), volume=56.0)
SPK_X, SPK_R = 51.0, 13.2


def _body_walls():
    pts = [(UR, SH1[0]), (SU, SH1[0]), (0, VSB), (UST, VST), (UMQ, VMQ), (UMQ, VTOP), (UTB, VTOP), (UR, VBR)]
    inner = offset_poly(pts, [2.0, 2.4, 2.4, 2.4, 3.6, 2.4, 2.4, 0])
    inner[0] = (UR - 1, inner[0][1])
    inner[-1] = (UR - 1, inner[-1][1] - 1)
    s = poly(*pts) - poly(*inner)
    s -= _screen_frame(0, SCL, -1, 6)                      # l'ecran se pose par l'avant
    s += rect(UR, 2.4, *SH2) + rect(UR + 7, UR + 8.6, SH1[1] - 0.5, SH2[0] + 0.5)
    v1 = CLIP_V
    return s + rect(UR, UR + 9, v1, v1 + 1.6) + rect(UR, UR + 9, v1 + 3.8, v1 + 5.4) + rect(UR + 7.4, UR + 9, v1, VTOP - 4)


def body():
    """Corps monobloc : flanc gauche + toutes les parois, imprime debout sur le flanc, sans support."""
    p = mir(_flank_right()) + ext(_body_walls(), -WF - 0.1, WF + 1.2)
    p -= ext(_marquee_frame(MQ["s0"] - 0.2, MQ["s1"] + 0.2, -3, REC), -MQ["w"] - 0.2, MQ["w"] + 0.2)
    for k in range(1, 7):                                  # retombee a 45 deg : pas de plafond horizontal a l'impression
        n = REC * k / 7
        p -= ext(_marquee_frame(MQ["s0"] - 0.2, MQ["s1"] + 0.2, -3, REC - n), MQ["w"] + 0.2 + n - REC / 7, MQ["w"] + 0.2 + n)
    # enceintes sous la casquette, barre infrarouge entre les deux
    g = None
    for sx in (-1, 1):
        for r, n in ((0, 1), (3.3, 6), (6.6, 12), (9.9, 18), (SPK_R, 24)):
            for i in range(n):
                a = 2 * pi * i / n
                q = Pos(sx * SPK_X + r * cos(a), r * sin(a)) * Circle(0.95)
                g = q if g is None else g + q
    p -= extrude(_hood_plane(0, 0.5, -4) * g, amount=6)
    p -= extrude(_hood_plane(0, 0.88, -0.8) * Rectangle(44, 2.2), amount=3)
    # bande de boutons : trous des tenons, reset en creux, deux prises USB
    for x in (BTN_X["power"], BTN_X["volume"]):
        p -= extrude(_strip_plane(x, 0.5, -4) * Circle(1.6), amount=6)
    p -= extrude(_strip_plane(BTN_X["reset"], 0.5, -1.2) * Circle(1.0), amount=3)
    for x in BTN_X["usb"]:
        p -= extrude(_strip_plane(x, 0.5, -1.2) * Rectangle(4.0, 1.5), amount=3)
    return p


def monitor():
    """Ecran de 32 pouces, sans son pied : 713 x 427 mm. Quatre avant-trous VESA 100 x 100 au dos."""
    p = ext(_screen_frame((SCL - MON_H) / 2, (SCL + MON_H) / 2, MN0, MN1), -MON_W / 2, MON_W / 2)
    p -= ext(_screen_frame(SCR["s0"] - 0.2, SCR["s1"] + 0.2, MN0 - 1, MN0 + REC), -SCR["w"] - 0.2, SCR["w"] + 0.2)
    return p - _vesa_holes(MN1 - 4, 4.5)


def _vesa_holes(n, h):
    q = None
    for sx in (-1, 1):
        for sy in (-1, 1):
            c = Pos(sx * C["vesa"] / 2, sy * C["vesa"] / 2) * Circle(0.95)
            q = c if q is None else q + c
    return extrude(_scr_plane(SCL / 2, n + h) * q, amount=h)


def crossbar():
    """Traverse VESA : une planche de 18 mm entre les deux flancs. Quatre vis dans l'ecran, un trou pour les cables."""
    p = ext(_screen_frame(VS0, VS1, VN0, VN1), -WF + 0.15, WF - 0.15) - _vesa_holes(VN0 - 1, 6)
    for x in (-40, 0, 40):
        p -= extrude(_scr_plane(SCL / 2, VN1 + 1) * (Pos(x, 0) * Circle(6)), amount=6)
    return p


def screen_frame():
    """Cadre : cache le bord de l'ecran, se depose par l'avant."""
    p = ext(_screen_frame(0.15, SCL - 0.15, 0, FRAME_T), -WF + 0.15, WF - 0.15)
    return p - ext(_screen_frame(SCR["s0"] + 0.5, SCR["s1"] - 0.5, -1, FRAME_T + 1), -SCR["w"] + 0.5, SCR["w"] - 0.5)


def power_button():
    p = extrude(_strip_plane(BTN_X["power"], 0.5, 0.05) * Circle(3.4), amount=1.3) + extrude(_strip_plane(BTN_X["power"], 0.5, -2.2) * Circle(1.45), amount=2.4)
    return p - extrude(_strip_plane(BTN_X["power"], 0.5, 0.95) * (Circle(2.3) - Circle(1.6)), amount=1)


def volume_knob():
    """Molette : elle tourne sur son tenon."""
    p = extrude(_strip_plane(BTN_X["volume"], 0.5, 0.15) * Circle(4.4), amount=3.4) + extrude(_strip_plane(BTN_X["volume"], 0.5, -2.2) * Circle(1.4), amount=2.5)
    return p - extrude(_strip_plane(BTN_X["volume"], 0.5, 2.95) * (Pos(0, 2.6) * Rectangle(0.9, 3.0)), amount=1)


def flank_right():
    """Flanc droit rapporte : rainures de 1,3 mm qui recoivent les parois du corps."""
    p = _flank_right()
    return p - ext(_walls_fat(), WF - 0.1, WF + 1.35)


def _walls_fat():
    from build123d import offset
    return offset(_body_walls(), amount=0.12)


def deck():
    """Plateau du module = dessus du meuble une fois range. Face visible contre le plateau d'impression."""
    p = box(-WM, WM, A, DECK, UB, UF)
    p = chamfer(p.faces().sort_by(Axis.Y)[0].edges(), 0.6)
    for sx in (-1, 1):
        a, b = sorted((sx * (WF - 0.1), sx * (WM + 1)))
        p -= box(a, b, A + 1.3, DECK + 1, UR - 0.1, UF + 1)
        for u in (-39, 39):                               # patins de guidage lateral
            pts = [(sx * (WM - 0.5), u - 4), (sx * WM, u - 4), (sx * (WM + 0.6), u - 2.8), (sx * (WM + 0.6), u + 2.8), (sx * WM, u + 4), (sx * (WM - 0.5), u + 4)]
            p += ext_y(pts, A + 0.6, A + 1.3)
    return p


PANEL_RIBS = [(SH1[1] + 0.1, SH2[0] - 0.1), (CLIP_V + 1.7, CLIP_V + 3.7)]


def module_back():
    """Dos du module, amovible : acces aux vis de l'ecran, et facade haute du meuble en mode range."""
    p = ext(poly((UB, DECK), (UR, DECK), (UR, VBR), (UB, VBK)), -WM, WM)
    for v0, v1 in PANEL_RIBS:
        for x in (-48, 0, 48):
            p += box(x - 11, x + 11, v0 + 0.05, v1 - 0.05, UR - 0.1, UR + 5.0)
            for dx in (-7, 7):                            # nervures d'ecrasement
                p += box(x + dx - 0.4, x + dx + 0.4, v0 - 0.15, v1 + 0.15, UR - 0.1, UR + 4.0)
    return p


# ------------------------------------------------------------------ etageres (repere meuble)
SHELF_Y, SHELF_T, SHELF_X = (C["shelfLow"], C["shelfHigh"]), 3.0, (-50.0, 0.0, 50.0)
SHELF_Z = -C["D"] + 2.0 + C["shelfDepth"]                 # bord avant


def shelf(i):
    """Etagere contre le dos, dans le creux que laisse l'ecran une fois la borne rangee."""
    y, w = SHELF_Y[i], WI - 0.15
    p = box(-w, w, y - SHELF_T, y, -C["D"] + 2.05, SHELF_Z)
    p = chamfer(p.edges().filter_by(Axis.X).group_by(Axis.Z)[-1], 0.5)
    for x in SHELF_X:
        p += box(x - 7, x + 7, y - SHELF_T, y, -C["D"] + 0.1, -C["D"] + 2.2)
    for x in (-25, 25):                                   # passage des cables
        p -= box(x - 6, x + 6, y - 5, y + 1, -C["D"] + 2, -C["D"] + 5)
    return p


def _item(x, i, w, d, h):
    return box(x - w / 2, x + w / 2, SHELF_Y[i] + 0.02, SHELF_Y[i] + h, -C["D"] + 4, -C["D"] + 4 + d)


def mini_pc():
    p = chamfer(_item(-45, 1, 36, 36, 9).edges().filter_by(Axis.Y), 2)
    z = -C["D"] + 40
    for x in (-54, -50):
        p -= box(x - 1.2, x + 1.2, SHELF_Y[1] + 3.5, SHELF_Y[1] + 4.7, z - 1, z + 1)
    return p - cyl(-36, SHELF_Y[1] + 4.2, z - 0.8, 1.2, 3, "z")


def console():
    p = chamfer(_item(-34, 0, 60, 36, 12).edges().filter_by(Axis.Y), 1.5)
    z = -C["D"] + 40
    return p - box(-55, -25, SHELF_Y[0] + 5.6, SHELF_Y[0] + 6.6, z - 1, z + 1)


def usb_hub():
    p = _item(45, 1, 24, 10, 4)
    for x in (37, 42.3, 47.7, 53):
        p -= box(x - 1.6, x + 1.6, SHELF_Y[1] + 1.4, SHELF_Y[1] + 2.8, -C["D"] + 13, -C["D"] + 15)
    return p


def gamepad(k):
    """Manette generique, posee sur l'etagere basse."""
    x0, y, z0 = (20.0, 53.0)[k], SHELF_Y[0], -C["D"] + 21
    p = box(x0 - 10, x0 + 10, y + 0.02, y + 4, z0 - 6, z0 + 5)
    for sx in (-1, 1):
        p += cyl(x0 + sx * 9.5, y + 0.02, z0 - 0.5, 5.5, 4 - 0.02)
        p += cyl(x0 + sx * 11.5, y + 0.02, z0 + 7, 3.4, 4 - 0.02)
    p += cyl(x0 - 4, y + 3.9, z0 + 1.5, 1.6, 1.5) + cyl(x0 + 4, y + 3.9, z0 + 1.5, 1.6, 1.5)
    for a in range(4):
        p += cyl(x0 + 10 + 2.3 * cos(a * pi / 2), y + 3.9, z0 - 2 + 2.3 * sin(a * pi / 2), 0.9, 0.7)
    return p


# ------------------------------------------------------------------ pupitre-tiroir (repere module, tiroir rentre)
TOP_T = 3.0
XT = WF - 0.35
XB = WF - 2.6
VT = VP - TOP_T
UD0 = UR + 0.4
ZF = UF - 3.6
TRIM_V = (-3.0, -1.4)                                     # lisere, sur la facade du pupitre


def slope(p):
    """Incline une piece dessinee a plat : rotation autour du bas de l'ecran (u = 0, v = VP)."""
    return p.rotate(Axis((0, VP, 0), (1, 0, 0)), degrees(SLOPE))


def _above(dv):
    return slope(box(-90, 90, VP + dv, VP + 30, 0, 60))


def btn_layout(sx):
    xp = sx * WF / 2
    out = []
    n = N_BTN // 2
    for r in range(2):
        for i in range(n):
            arc = 1.2 if 0 < i < n - 1 else 0
            out.append((xp + 1 + i * 6.8 - (1.4 if r else 0), ZF - (23.6 if r else 15.2) - arc, 2.8, 1.8))
    for x in (xp + 6, xp + 12.4):
        out.append((x, 9.6, 2.0, 1.4))
    if sx < 0:                                            # touches communes : menu, pause (FP1.3)
        out += [(-3.2, 9.6, 1.7, 1.2), (3.2, 9.6, 1.7, 1.2)]
    return out, (xp - 12.4, ZF - 20)


def tray():
    """Caisson du tiroir : fond, cotes avec came de verrouillage, facade."""
    v0 = DECK + 0.2
    p = box(-XB, XB, v0, VT, UD0, ZF + 0.1) - box(-XB + 2.4, XB - 2.4, v0 + 2.0, VT + 1, UD0 + 2.4, ZF)
    p += box(-XB + 1, XB - 1, v0, VT, -1.2, 1.2)
    p += box(-XT, XT, v0, VP, ZF, UF)
    land = drawer_land()
    for sx in (-1, 1):
        # degagement de la bosse, puis came
        a, b = sorted((sx * (BUMP_TIP - 0.6), sx * (WF + 1)))
        p -= box(a, b, v0 - 1, TV1 + 0.2, 35, UBUMP + 3.1)
        a, b = sorted((sx * (BUMP_TIP - 2.6), sx * (BUMP_TIP - 0.6)))
        p += box(a, b, v0, VT, 30, ZF + 0.1)
        pts = [(sx * x, u) for u, x in land[1:]] + [(sx * (XB - 1.0), land[-1][0]), (sx * (XB - 1.0), land[1][0])]
        p += ext_y(pts, v0, TV1 - 0.4)
    # appuis des peignes de boutons et colonnes des clips, coupes a la pente des commandes
    q = None
    for sx in (-1, 1):
        xp = sx * WF / 2
        for x in (xp - 16, xp + 2.5, xp + 22):
            for u in (4.5, 29.5):
                b = box(x - 1.5, x + 1.5, v0 + 1.9, VT, u - 1.5, u + 1.5)
                q = b if q is None else q + b
    p += q - _above(-TOP_T - 1.3)
    for x, u in TOP_PEGS:
        p += cyl(x, v0 + 1.9, u, 3.4, VT - v0 - 1.9)
    p -= _above(-TOP_T)
    for x, u in TOP_PEGS:
        p -= slope(cyl(x, VT - 3.8, u, 1.6, 20)) if u > 0 else cyl(x, v0 + 3.5, u, 1.6, 20)
    p -= box(-XT + 4, XT - 4, *TRIM_V, UF - 1.2, UF + 1)                    # rainure du lisere
    return p


TOP_PEGS = [(-60.0, 37.5), (60.0, 37.5), (0.0, 24.0), (-60.0, -6.0), (60.0, -6.0), (-60.0, -37.0), (60.0, -37.0), (0.0, -37.0)]


def _top(u0, u1):
    p = box(-XT, XT, VT, VP, u0, u1)
    for x, u in TOP_PEGS:
        if u0 < u < u1:
            p += cyl(x, VT - 3.4, u, 1.5, 3.5)
    return p


def control_panel():
    """Dessus des commandes, amovible (FP3.11)."""
    p = _top(0.35, UF / cos(SLOPE) - 0.05)
    for sx in (-1, 1):
        btns, (jx, ju) = btn_layout(sx)
        for x, u, r, _ in btns:
            p -= cyl(x, VT - 1, u, r + 0.2, 6)
        p -= cyl(jx, VT - 1, ju, 3.8, 6)
    return slope(p)


def wood_top():
    return _top(UD0, -0.05)


def controls(sx):
    """Peigne de commandes d'un joueur : boutons et joystick en une piece."""
    btns, (jx, ju) = btn_layout(sx)
    xp = sx * WF / 2
    v0 = VT - 1.2
    p = box(xp - 18, xp + 24, v0, VT, 2.6, 31)
    if sx < 0:
        p += box(xp, 6.5, v0, VT, 2.6, 13.0)
    for x, u, r, h in btns:
        c = cyl(x, VT - 0.1, u, r, TOP_T + h + 0.1)
        p += chamfer(c.edges().group_by(Axis.Y)[-1], 0.4)
    p += cyl(jx, VT - 0.1, ju, 3.6, TOP_T + 0.4)
    yb = VP + C["joyH"] - 3.5
    p += cyl(jx, VT, ju, 1.6, yb - VT)
    p += Pos(jx, yb, ju) * Sphere(3.5)
    p += Plane((jx, yb - 3.6, ju), z_dir=(0, 1, 0)) * Cone(1.6, 3.2, 1.8, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return slope(p)


def trim():
    return box(-XT + 4.15, XT - 4.15, TRIM_V[0] + 0.1, TRIM_V[1] - 0.1, UF - 1.15, UF + 0.3)


# ------------------------------------------------------------------ decors (deux couleurs sans AMS : fond orange + masque)
FONT = {"F": ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
        "O": (".#.#.", "#...#", "#...#", "#...#", "#...#", "#...#", ".#.#."),
        "L": ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
        "D": ("##.#.", "#...#", "#...#", "#...#", "#...#", "#...#", "##.#."),
        "C": (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
        "A": (".###.", "#...#", "#...#", "##.##", "#...#", "#...#", "#...#"),
        "E": ("#####", "#....", "#....", "####.", "#....", "#....", "#####")}


def text_cells(txt, p):
    """Cellules (x, y, demi-cote) d'un texte pixel centre, lettres ouvertes facon pochoir."""
    n = len(txt) * 6 - 1
    out = []
    for i, ch in enumerate(txt):
        for r, row in enumerate(FONT[ch]):
            for c, k in enumerate(row):
                if k == "#":
                    out.append(((i * 6 + c - (n - 1) / 2) * p, (3 - r) * p))
    return out


def _cells_sketch(cells, p):
    s = None
    for x, y in cells:
        q = Pos(x, y) * Rectangle(p + 0.3, p + 0.3)
        s = q if s is None else s + q
    return s


BACK_T, MASK_T = 0.8, 1.0


def _scr_plane(s, n):
    ds, dn = (-sin(TILT), cos(TILT)), (-cos(TILT), -sin(TILT))
    return Plane((0, VSB + s * ds[1] + n * dn[1], s * ds[0] + n * dn[0]), x_dir=(1, 0, 0), z_dir=(0, -dn[1], -dn[0]))


def _mq_plane(s, n):
    return Plane((0, VMQ + s, UMQ - n), x_dir=(1, 0, 0), z_dir=(0, 0, 1))


def screen_back():
    d = SCR
    return extrude(_scr_plane(SCL / 2, MN0 + REC - 0.05) * Rectangle(2 * d["w"], d["s1"] - d["s0"]), amount=BACK_T)


def screen_mask():
    d = SCR
    h, z = d["s1"] - d["s0"], d["w"] / 61.0                # dessin fait pour un ecran de 122 mm, agrandi
    s = Rectangle(2 * d["w"], h)
    s -= _cells_sketch([(x, y + 22 * z) for x, y in text_cells("FOLDCADE", 1.9 * z)], 1.9 * z)
    for i in range(6):                                    # soleil raye
        y = 11.5 - i * 2.7
        r2 = 15.0 ** 2 - (y + 3.5) ** 2
        s -= Pos(0, y * z) * Rectangle(2 * z * max(4.0, r2 ** 0.5), 1.5 * z)
    for sx in (-1, 1):                                    # montagnes
        pts = [(sx * 57, -4), (sx * 44, 6), (sx * 37, 1), (sx * 27, 8), (sx * 19, -5)]
        up = [(x * z, (y + 0.9) * z) for x, y in pts]
        dn = [(x * z, (y - 0.9) * z) for x, y in reversed(pts)]
        s -= poly(*(up + dn))
    for i, (y, w) in enumerate(((-9, 57), (-13.5, 57), (-19, 57), (-26, 57))):      # horizon en perspective
        for sx in (-1, 1):
            s -= Pos(sx * (w / 2 + 1.0) * z, y * z) * Rectangle((w - 2.0) * z, (1.3 + 0.25 * i) * z)
    return extrude(_scr_plane(SCL / 2, MN0 + REC - 0.05 - BACK_T - 0.02) * s, amount=MASK_T)


def marquee_back():
    d = MQ
    return extrude(_mq_plane((d["s0"] + d["s1"]) / 2, REC - 0.05) * Rectangle(2 * d["w"], d["s1"] - d["s0"]), amount=BACK_T)


def marquee_mask():
    d = MQ
    h = d["s1"] - d["s0"]
    s = Rectangle(2 * d["w"], h) - _cells_sketch([(x, y + 1.3) for x, y in text_cells("FOLDCADE", 2.1)], 2.1)
    s -= Pos(0, -h / 2 + 2.1) * Rectangle(116, 1.2)
    return extrude(_mq_plane((d["s0"] + d["s1"]) / 2, REC - 0.05 - BACK_T - 0.02) * s, amount=MASK_T)


# ------------------------------------------------------------------ catalogue
# nom : (fonction, groupe cinematique, couleur, normale vers le haut a l'impression, quantite, libelles)
WOOD, DARK, ORANGE = "bois", "anthracite", "orange"
XP, XN, YP, YN, ZP, ZN = (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)


_sn = (0, -sin(TILT), -cos(TILT))                         # decors : face visible contre le plateau
_mn = (0, 0, -1)
_on = (0, cos(SLOPE), sin(SLOPE))                         # normale des commandes inclinees
_bn = tuple(_strip_plane(0, 0.5).z_dir)
_neg = lambda n: tuple(-c for c in n)

CATALOG = {
    "flanc-coeur-D": (lambda: _to_cabinet(core("R")), "meuble", WOOD, XP, "Flanc droit, cœur", "Right side, core"),
    "flanc-coeur-G": (lambda: _to_cabinet(core("L")), "meuble", WOOD, XN, "Flanc gauche, cœur", "Left side, core"),
    "parement-D": (lambda: _to_cabinet(skin()), "meuble", WOOD, XN, "Parement droit", "Right outer skin"),
    "parement-G": (lambda: _to_cabinet(mir(skin())), "meuble", WOOD, XP, "Parement gauche", "Left outer skin"),
    "dos-meuble": (cabinet_back, "meuble", WOOD, ZP, "Dos du meuble", "Cabinet back"),
    "socle": (base, "meuble", WOOD, YP, "Socle à lest", "Ballast base"),
    "fond-couvercle": (lid, "meuble", WOOD, YP, "Fond et couvercle du lest", "Floor and ballast lid"),
    "porte-D": (lambda: door("R"), "porteD", WOOD, ZP, "Porte droite", "Right door"),
    "porte-G": (lambda: door("L"), "porteG", WOOD, ZP, "Porte gauche", "Left door"),
    "taquet-D": (door_catch, "porteD", WOOD, XP, "Taquet de porte", "Door catch"),
    "taquet-G": (lambda: mir(door_catch()), "porteG", WOOD, XN, "Taquet de porte", "Door catch"),
    "couvre-joint-D": (door_lip, "porteD", WOOD, ZP, "Couvre-joint de porte", "Door top strip"),
    "couvre-joint-G": (lambda: mir(door_lip()), "porteG", WOOD, ZP, "Couvre-joint de porte", "Door top strip"),
    "plateau": (deck, "module", WOOD, YP, "Plateau (dessus du meuble)", "Deck (cabinet top)"),
    "dos-module": (module_back, "module", WOOD, ZP, "Dos du module, amovible", "Module back, removable"),
    "dessus-bois": (wood_top, "tiroir", WOOD, YN, "Pupitre, partie bois", "Panel, wood part"),
    "traverse-vesa": (crossbar, "module", WOOD, _sn, "Traverse VESA, porte l'écran", "VESA crossbar, carries the screen"),
    "etagere-basse": (lambda: shelf(0), "meuble", WOOD, YN, "Étagère basse", "Lower shelf"),
    "etagere-haute": (lambda: shelf(1), "meuble", WOOD, YN, "Étagère haute", "Upper shelf"),
    "commandes-J2": (lambda: controls(1), "tiroir", WOOD, _on, "Commandes joueur 2", "Player 2 controls"),
    "corps": (body, "module", DARK, XP, "Corps monobloc de la borne", "One-piece arcade body"),
    "flanc-module-D": (flank_right, "module", DARK, XN, "Flanc droit du module", "Module right flank"),
    "tiroir": (tray, "tiroir", DARK, YP, "Caisson du pupitre", "Panel drawer box"),
    "dessus-commandes": (control_panel, "tiroir", DARK, _neg(_on), "Pupitre, partie commandes", "Panel, controls part"),
    "ecran": (monitor, "module", DARK, _neg(_sn), "Écran 32 pouces", "32-inch monitor"),
    "cadre-ecran": (screen_frame, "module", DARK, _sn, "Cadre de l'écran", "Screen frame"),
    "ecran-masque": (screen_mask, "module", DARK, _sn, "Écran, masque", "Screen mask"),
    "fronton-masque": (marquee_mask, "module", DARK, _mn, "Fronton, masque", "Marquee mask"),
    "mini-pc": (mini_pc, "meuble", DARK, YP, "Mini-PC (volume)", "Mini PC (volume)"),
    "console": (console, "meuble", DARK, YP, "Console (volume)", "Console (volume)"),
    "hub-usb": (usb_hub, "meuble", DARK, YP, "Hub USB (volume)", "USB hub (volume)"),
    "plaque": (plate, "plaque", DARK, YP, "Plaque anti-basculement", "Anti-tip plate"),
    "plaque-nez": (plate_nose, "plaque", ORANGE, YP, "Nez de la plaque", "Plate nose"),
    "levier-D": (lambda: _to_cabinet(lever()), "levier", ORANGE, XN, "Levier de plaque droit", "Right plate lever"),
    "levier-G": (lambda: _to_cabinet(mir(lever())), "levier", ORANGE, XP, "Levier de plaque gauche", "Left plate lever"),
    "loquet": (lambda: _to_cabinet(latch()), "loquet", ORANGE, XN, "Loquet à bouton", "Push-button latch"),
    "cran-borne": (lambda: _to_cabinet(cran_arcade()), "cranB", ORANGE, XP, "Cran de position borne", "Arcade detent"),
    "cran-range": (lambda: _to_cabinet(cran_stowed()), "cranR", ORANGE, XN, "Cran de position rangée", "Stowed detent"),
    "tourillon-D": (journal, "module", ORANGE, XP, "Tourillon à maneton", "Crank journal"),
    "tourillon-G": (lambda: mir(journal()), "module", ORANGE, XN, "Tourillon à maneton", "Crank journal"),
    "pion-D": (stop_pin, "module", ORANGE, YP, "Pion de butée", "Stop pin"),
    "pion-G": (lambda: mir(stop_pin()), "module", ORANGE, YP, "Pion de butée", "Stop pin"),
    "bouton-marche": (power_button, "module", ORANGE, _neg(_bn), "Bouton de marche", "Power button"),
    "molette-volume": (volume_knob, "module", ORANGE, _neg(_bn), "Molette de volume", "Volume knob"),
    "commandes-J1": (lambda: controls(-1), "tiroir", ORANGE, _on, "Commandes joueur 1", "Player 1 controls"),
    "lisere": (trim, "tiroir", ORANGE, YP, "Liseré du pupitre", "Panel trim"),
    "ecran-fond": (screen_back, "module", ORANGE, _sn, "Écran, fond", "Screen backing"),
    "fronton-fond": (marquee_back, "module", ORANGE, _mn, "Fronton, fond", "Marquee backing"),
}
for _i, (_sx, _zz) in enumerate(((1, 0), (-1, 0), (1, -77), (-1, -77))):
    CATALOG[f"patin-{_i + 1}"] = ((lambda sx=_sx, zz=_zz: Pos(0, 0, zz) * (foot() if sx > 0 else mir(foot()))), "meuble", DARK, YP, "Patin", "Foot")
for _i, (_sx, _k2) in enumerate(((1, 1), (-1, 1), (1, 0), (-1, 0))):
    CATALOG[f"paumelle-{_i + 1}"] = ((lambda sx=_sx, k=_k2: Pos(0, HINGE_Y[k][0] - HINGE_Y[1][0], 0) * (bracket() if sx > 0 else mir(bracket()))),
                                     "meuble", WOOD, YP, "Paumelle", "Hinge bracket")

for _i in (0, 1):
    CATALOG[f"manette-{_i + 1}"] = ((lambda k=_i: gamepad(k)), "meuble", DARK, YP, "Manette (volume)", "Gamepad (volume)")

MODULE_GROUPS = {"module", "tiroir"}


def oriented(part, up):
    """Piece dans son orientation d'impression, posee sur z = 0, centree."""
    ref = (1, 0, 0) if abs(up[0]) < 0.9 else (0, 1, 0)
    q = Plane((0, 0, 0), x_dir=tuple(r - up[i] * sum(a * b for a, b in zip(ref, up)) for i, r in enumerate(ref)), z_dir=up).to_local_coords(part)
    bb = q.bounding_box()
    return Pos(-(bb.min.X + bb.max.X) / 2, -(bb.min.Y + bb.max.Y) / 2, -bb.min.Z) * q
