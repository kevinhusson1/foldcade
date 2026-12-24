"""FoldCade - maquette fonctionnelle imprimable de la borne de 32 pouces (echelle 1:5).

Printable working scale model of the 32-inch arcade, same design as the wooden prototype (iteration 0018).
Licence : CERN-OHL-P-2.0 (modele), MIT (code). Attribution : FoldCade contributors.

Reperes (mm imprimes) :
  meuble  : x largeur (0 au centre), y hauteur (table = 0), z profondeur (facade = 0, mur = -D)
  module  : x, v (haut), u (vers l'avant), origine sur l'axe de retournement
  Rotation du module : theta = 0 en mode borne, 180 deg range. (v, u) tourne comme rotation.x de three.js.
Le verin factice et le loquet du pupitre sont orange ; borne ouverte, ils ne se voient pas.
"""
import json
from math import atan2, cos, degrees, hypot, pi, radians, sin, tan
from pathlib import Path

from build123d import (Align, Axis, Box, Circle, Cone, Cylinder, Plane, Polygon, Pos,
                       Rectangle, Sphere, chamfer, extrude, mirror)

HERE = Path(__file__).resolve().parent
T = json.loads((HERE / "params.json").read_text(encoding="utf-8"))
S, C, M = T["scale"], {k: v * T["scale"] for k, v in T["concept"].items()}, T["model"]
TILT, SLOPE = radians(T["concept"]["tilt"]), radians(T["concept"]["slope"])
FIT, SL = M["fit"], M["slide"]

# ------------------------------------------------------------------ cotes derivees
AX_Y, AX_Z = C["pivotY"], C["pivotZ"]                    # axe de retournement
WO = C["W"] / 2                                          # cote du meuble : face exterieure de la peau
WK = WO - C["skin"]                                      # face interieure de la peau
WL = WK - C["hollow"]                                    # face exterieure de la joue : le creux va de WL a WK
WI = WL - C["lining"]                                    # face interieure de la joue
WM = WI - C["sideGap"]                                   # face exterieure du module
WF = WM - C["flank"]                                     # face interieure des flancs du module
A = C["plateOff"]                                        # dessous du plateau (module)
TP = 3.6                                                 # epaisseur du plateau
DECK = A + TP                                            # dessus du plateau
UB, UF = C["modBack"], C["modFront"]
VP = A + C["deckH"]                                      # dessus du pupitre
HC = C["H"]                                              # hauteur du meuble
VE = HC - AX_Y                                           # dessus des cotes, compte depuis l'axe
TRAVEL = C["drawerTravel"]
PANEL_T = 2.4                                            # dos du module
UR = UB + PANEL_T                                        # arriere des flancs du module
SU = C["stripU"]                                         # pied de la bande de boutons, sous l'ecran
VSB, SCL = C["screenV"], C["screenL"]                    # bas et longueur du logement d'ecran
SCR_W, SCR_H = C["imageW"], C["imageH"]
MON_W, MON_H, MON_T = C["monitorW"], C["monitorH"], C["monitorT"]
UST, VST = -SCL * sin(TILT), VSB + SCL * cos(TILT)
UMQ, VMQ, VTOP = C["hoodU"], C["hoodV"], C["hoodV"] + C["hoodH"]          # casquette
UTB, VBK = C["topU"], VTOP - C["topCh"]
VBR = VBK + PANEL_T * (VTOP - VBK) / (UTB - UB)
Y0C = C["foot"]                                          # bas des cotes du meuble
V0C = Y0C - AX_Y
DOOR_Y0, DOOR_Y1, DOOR_T = C["doorY0"], HC - 0.4, C["td"]           # portes toute hauteur
UC0, UC1 = -C["D"] + C["tb"] - AX_Z, -DOOR_T - 0.2 - AX_Z            # cotes du meuble en u (0,2 mm de jeu derriere les portes)
BASE_Y0, BASE_Y1, LID_T = 3.0, C["floorIn"], 1.2
HINGE_X, HINGE_Z, KNUCKLE = WO + 0.3, 0.0, 1.85          # axe a l'angle avant exterieur : ouverture a 270 deg
# axe et verin
HUB_R, KEY_R, BORE_R = M["hub_r"], M["key_r"], M["bore_r"]
STRUT_B = tuple(C[k] * M["crank"] for k in ("strutBu", "strutBv"))   # maneton du verin sur le disque (u, v)
STRUT_A = (C["strutAu"], C["strutAv"])                   # pivot du verin sur le meuble (u, v)
EYE_R, PIN_R = 2.1, 1.2
# languette de verrou du tiroir
UBUMP, NUB0, NUB1 = UF - 4.5, UF - 7.0, UF - 2.0
TV0, TV1 = -4.4, 1.0
BUMP_TIP, LAND = WF - M["bump_h"], WF - SL
# plaque au sol
PLATE_TRAVEL, PZ0, PZ1, PW = C["plateTravel"], C["plateBack"], C["plateFront"], C["plateW"] / 2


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
def strut_pin(theta):
    """Position (u, v) du maneton du verin, dans le repere du meuble, l'axe a l'origine."""
    a = radians(theta)
    u, v = STRUT_B
    return u * cos(a) + v * sin(a), v * cos(a) - u * sin(a)


def strut_length(theta):
    u, v = strut_pin(theta)
    return hypot(u - STRUT_A[0], v - STRUT_A[1])


def tongue_push(s):
    """Deplacement vers l'exterieur du verrou quand le tiroir est sorti de s."""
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
    return [(UBUMP + 1.0, lo), (UBUMP - 1.2 - 0.6, lo), (UBUMP - 1.8 - run, LAND), (n + 1.4 + d, LAND), (n + 1.4, LAND - d),
            (n - 1.4, LAND - d), (n - 1.4 - 0.45, LAND), (UR + 0.4 + 2.4, LAND), (UR + 0.4, LAND - 2.4)]


# ------------------------------------------------------------------ meuble
BACK_TABS = [(20, 34), (70, 84), (124, 138), (150, 162)]
BASE_TABS = [(-93, -80), (-21.5, -14)]
PEGS = [(-41, 128 - AX_Y), (43.3, 130 - AX_Y), (-41, 50 - AX_Y), (43.3, 50 - AX_Y), (0, 8.6 - AX_Y), (0, 66.8 - AX_Y), (-20, 6.3), (24, 6.3)]
HINGE_Y = [(19.0, 21.6), (168.7, 171.3)]
OUTLET = (-31.6, -14.8, 104.2 - AX_Y, 113.8 - AX_Y)      # sortie des cables, au ras de l'etagere haute
CLAMP = (-8.0, -71.6)                                    # deux plots : les cables passent entre
ROUND = 8.1                                              # le creux est libre jusque la autour de l'axe


def side(sg="R"):
    """Cote du meuble : joue de 2 mm et lattes de 4 mm d'un seul bloc. Le creux entre les lattes cache le verin ou les cables."""
    p = ext(rect(UC0, UC1, V0C, VE), WI, WL)
    lat = rect(39.4, UC1, V0C, VE) + rect(UC0, -35.0, V0C, VE) + rect(UC0, UC1, V0C, V0C + 12) + rect(UC0, UC1, 3.6, VE)
    for y0, y1 in ((63.8, 69.8), (97.6, 103.6)):
        lat += rect(UC0, UC1, y0 - AX_Y, y1 - AX_Y)
    lat -= rect(-9.4, 9.4, -20, ROUND)                    # le dessus du creux reste ferme par une levre de 0,9 mm
    if sg == "R":
        lat -= disc(*STRUT_A, EYE_R + 1.1)
    p += ext(lat, WL - 0.1, WK)
    if sg == "R":
        p += ext(disc(*STRUT_A, PIN_R), WL - 0.1, WK - 0.4)
    else:
        for s in (-1, 1):
            p += ext(disc(CLAMP[0] + 1.85 * s, CLAMP[1] - 1.85 * s, 1.2), WL - 0.1, WK - 0.4)
        p -= ext(rect(*OUTLET), WI - 1, WL + 0.1)
    p -= ext(disc(0, 0, HUB_R + 0.2), WI - 1, WL + 0.1)
    p -= ext(rect(NUB0 - 0.7, NUB1 + 0.7, TV0 - 0.4, TV1 + 0.4), WI - 1, WI + 2.4)
    for y0, y1 in BACK_TABS:                              # encoches des tenons du dos, cachees par la peau
        p -= abox(WL + 0.2, WK + 1, y0 - FIT, y1 + FIT, -C["D"], -C["D"] + C["tb"] + 2.4)
    for z0, z1 in BASE_TABS:
        p -= abox(WI - 1, WI + 2.4, BASE_Y0 - FIT, 9 + FIT, z0 - FIT, z1 + FIT)
    for u, v in PEGS:
        p -= ext(disc(u, v, 2.05), WK - 2.4, WK + 1)
    for y0, y1 in HINGE_Y:                                # logement des paumelles : un crochet, ferme par la peau
        p -= abox(WK - 2.3, WK + 1, y0 - 0.1, y1 + 0.1, HOOK - 0.1, 0)
        p -= abox(WK - 3.6, WK + 1, y0 - 0.1, y1 + 0.1, HOOK - 0.1, HOOK + 2.1)
    return p if sg == "R" else mir(p)


HOOK = AX_Z + 40.2                                       # fond du logement des paumelles (z)


def _to_cabinet(p):
    return Pos(0, AX_Y, AX_Z) * p


def skin():
    """Peau exterieure (droite) : elle ferme le creux ; clipsee, sans colle."""
    p = ext(rect(UC0, UC1, V0C, VE), WK, WO)
    for u, v in PEGS:
        p += ext(disc(u, v, 1.95), WK - 2.1, WK + 0.2)
    return p


def bracket():
    """Paumelle a 270 deg : axe en filament 1,75 mm a l'angle avant exterieur du meuble. Quatre pieces identiques."""
    y0, y1 = HINGE_Y[1]
    p = box(WK - 2.1, WK - 0.1, y0, y1, HOOK, -DOOR_T - 0.05) + box(WK - 3.4, WK - 0.1, y0, y1, HOOK, HOOK + 1.9)
    p += box(HINGE_X - 3.5, WK - 0.1, y0, y1, -6, -DOOR_T + 0.3)
    p += box(HINGE_X - 3.5, HINGE_X, y0, y1, -DOOR_T + 0.02, 0) + cyl(HINGE_X, y0, HINGE_Z, KNUCKLE, y1 - y0)
    return p - cyl(HINGE_X, y0 - 1, HINGE_Z, 0.95, 5)


# patins : deux longues semelles collees sous le socle, qui guident la plaque au sol
SKID = (60.5, 68.5, -97.0, -5.0)                         # x0, x1, z0, z1
SKID_TABS = (-80.0, -25.0)
EAR = 30.0                                               # longueur des oreilles de la plaque
STOP_Z = PZ0 + EAR + PLATE_TRAVEL                        # la plaque bute la, sortie de 48 mm


def skid():
    x0, x1, z0, z1 = SKID
    p = box(x0, x1, 0, BASE_Y0, z0, z1) - box(x0 - 1, x0 + 2.5, 0.7, 2.1, z0 - 1, STOP_Z)
    p += ext(poly((-94.9, 0.6), (-94.9, 0.8), (-94.3, 1.25), (-93.9, 1.25), (-93.4, 0.8), (-93.4, 0.6)), x0, x0 + 2.6)      # petit cran : la plaque ne tombe pas derriere
    for z in SKID_TABS:
        p += box(65, x1, BASE_Y0 - 0.1, 6, z - 4, z + 4)
    return p


def base():
    """Socle : bac a lest ferme par un couvercle, tenons lateraux."""
    w = WI - 0.1
    z0, z1 = -C["D"] + C["tb"] + 0.1, -DOOR_T - 0.2
    p = box(-w, w, BASE_Y0, BASE_Y1, z0, z1)
    nx, nz, wall = 5, 3, 2.0
    cx, cz = (2 * w - 4 - wall * (nx - 1)) / nx, (z1 - z0 - 4 - wall * (nz - 1)) / nz
    for i in range(nx):
        for j in range(nz):
            x, z = -w + 2 + i * (cx + wall), z0 + 2 + j * (cz + wall)
            p -= box(x, x + cx, BASE_Y0 + 1.2, BASE_Y1 + 1, z, z + cz)
    p -= box(-w + 1.2, w - 1.2, BASE_Y1 - LID_T - 0.1, BASE_Y1 + 1, z0 + 1.2, z1 - 1.2)
    top = BASE_Y1 - LID_T - 0.1
    for sx in (-1, 1):
        for z in SKID_TABS:                               # tenons des patins
            a, b = sorted((sx * 63.0, sx * 70.5))
            p += box(a, b, BASE_Y0, top, z - 6, z + 6)
            a, b = sorted((sx * (65 - FIT), sx * (SKID[1] + FIT)))
            p -= box(a, b, 0, 6.2, z - 4 - FIT, z + 4 + FIT)
        for tz0, tz1 in BASE_TABS:
            p += box(min(sx * w, sx * (WI + 2.2)), max(sx * w, sx * (WI + 2.2)), BASE_Y0, 9, tz0, tz1)
    p += box(-6, 6, BASE_Y0, 9, z1 - 6, z1 - 1)            # tenon de la gache des portes
    return p - box(-3 - FIT, 3 + FIT, 0, 5.05, z1 - 4.2, z1 + 1)


def lid():
    """Fond visible du meuble : couvercle du lest."""
    w = WI - 0.1 - 1.2 - 0.2
    return box(-w, w, BASE_Y1 - LID_T, BASE_Y1, -C["D"] + C["tb"] + 1.5, -DOOR_T - 1.6)


KEEPER = dict(x=(14.0, 22.0), z=-1.9, top=4.7, t=1.1, tip=5.85)       # gache : bosse sous chaque porte


def keeper():
    """Gache des portes : une lame souple sous chaque porte, cachee sous leur chant. Rien au dos des portes."""
    k = KEEPER
    z0, z1 = -DOOR_T - 0.2, -0.3
    p = box(-3, 3, 2.4, 4.9, z0, z1) + box(-3, 3, 3.0, 4.9, z0 - 4, z0 + 0.1)
    p += box(-k["x"][1] - 0.6, k["x"][1] + 0.6, k["top"] - k["t"], k["top"], z0 + 0.2, z1)
    y, h = k["top"], k["tip"] - k["top"]
    for sx in (-1, 1):
        a, b = sorted(sx * c for c in k["x"])
        p += ext(poly((k["z"] - h - 0.2, y - 0.1), (k["z"] - 0.2, y + h), (k["z"] + 0.2, y + h), (k["z"] + h + 0.2, y - 0.1)), a, b)
    return p


VENTS = [(x, y) for y in (86.0, 120.0) for x in (-48, -16, 16, 48)]
RAIL = (A - 8.0, A)                                      # traverse de butee, borne droite (v)
PAD = (28.0, 40.0)                                       # tampons, borne rangee (y)


def cabinet_back():
    """Dos sur toute la largeur. La butee de la borne droite et les tampons de la borne rangee font partie du dos."""
    z = -C["D"]
    zi = z + C["tb"]
    p = box(-WO, WO, Y0C, HC, z, zi)
    p += box(-WI + 0.1, WI - 0.1, AX_Y + RAIL[0], AX_Y + RAIL[1], zi - 0.1, zi + C["td"])
    for sx in (-1, 1):
        a, b = sorted((sx * (WI - 0.4), sx * (WI - 8.4)))
        p += box(a, b, *PAD, zi - 0.1, AX_Z - UMQ - 0.05)
        a, b = sorted((sx * (WL + 0.35), sx * (WK - 0.15)))
        for y0, y1 in BACK_TABS:
            p += box(a, b, y0, y1, zi - 0.1, zi + 2.2)
    for y in SHELF_Y:                                     # mortaises des etageres
        for x in SHELF_X:
            p -= box(x - 7 - FIT, x + 7 + FIT, y - SHELF_T - FIT, y + FIT, z - 1, zi + 1)
    for x, y in VENTS:                                    # aeration derriere les appareils
        p -= cyl(x, y, z - 1, 5, 5, "z")
    return p - cyl(0, 26.6, z - 1, 6, 5, "z")             # cable secteur


DOOR_LUGS = [(y0 - 3.8, y0 - 0.25) for y0, _ in HINGE_Y] + [(y1 + 0.25, y1 + 3.8) for _, y1 in HINGE_Y]


def door(side="R"):
    """Porte toute hauteur, d'une seule piece ; charnons a l'angle : elle se rabat a 270 deg contre le cote."""
    x0, x1 = 0.3, WO - 0.3
    p = box(x0, x1, DOOR_Y0, DOOR_Y1, -DOOR_T, 0)
    p = chamfer(p.edges().filter_by(Axis.Y).group_by(Axis.X)[-1].sort_by(Axis.Z)[0], 0.4)
    h = KNUCKLE * sin(radians(45))
    for y0, y1 in DOOR_LUGS:                              # charnon + gousset a 45 deg (imprime sans support, dos sur le plateau)
        p += cyl(HINGE_X, y0, HINGE_Z, KNUCKLE, y1 - y0)
        p += ext_y([(x1 - 1, -DOOR_T), (HINGE_X + 2 * h - DOOR_T, -DOOR_T), (HINGE_X + h, -h), (HINGE_X, 0), (x1 - 1, 0)], y0, y1)
    for y0, y1 in HINGE_Y:
        p -= cyl(HINGE_X, y0 - 0.25, HINGE_Z, 5.3, y1 - y0 + 0.5)
        p -= cyl(HINGE_X, y0 - 2.9, HINGE_Z, 1.05, y1 - y0 + 8)      # le trou du bas ne debouche pas : l'axe y repose
    for a in LIP_X:                                       # mortaises du couvre-joint
        p -= box(a - FIT, a + 6 + FIT, HC - 1.9 - FIT, HC - 0.7 + FIT, -DOOR_T - 1, -DOOR_T + 1.5)
    # cran de la gache, dans le chant du bas
    k = KEEPER
    p -= ext(poly((k["z"] - 1.4, DOOR_Y0 - 0.1), (k["z"] - 0.5, DOOR_Y0 + 0.8), (k["z"] + 0.5, DOOR_Y0 + 0.8), (k["z"] + 1.4, DOOR_Y0 - 0.1)), k["x"][0] - 1, k["x"][1] + 1)
    p -= ext(poly((-DOOR_T - 0.1, DOOR_Y0 - 0.1), (-DOOR_T - 0.1, DOOR_Y0 + 0.4), (-DOOR_T + 0.4, DOOR_Y0 - 0.1)), x0 - 1, x1 - 8)
    return p if side == "R" else mir(p)


LIP_X = (10.0, 54.0)


def door_lip():
    """Couvre-joint : ferme la fente entre le haut de la porte et le dessus du meuble ; colle au dos de la porte."""
    p = box(0.8, WI - 0.9, HC - 2.4, HC - 0.2, AX_Z - UB + 0.4, -DOOR_T)
    for a in LIP_X:
        p += box(a, a + 6, HC - 1.9, HC - 0.7, -DOOR_T - 0.1, -DOOR_T + 1.35)
    return p


def plate():
    """Plaque anti-basculement, tiree a la main ; dessinee rangee. Ses oreilles glissent dans les patins."""
    p = box(-PW, PW, 0, 2.0, PZ0, PZ1)
    p = chamfer(p.edges().filter_by(Axis.X).group_by(Axis.Z)[-1].sort_by(Axis.Y)[-1], 0.8)
    for sx in (-1, 1):
        a, b = sorted((sx * (PW - 0.1), sx * (PW + 2.6)))
        p += box(a, b, 0.9, 1.9, PZ0, PZ0 + EAR)
        a, b = sorted((sx * 27, sx * 57))
        p += box(a, b, 1.9, 2.5, PZ1 - 3.2, PZ1 - 1.4)       # nez, pour le doigt
    return p


# ------------------------------------------------------------------ axe et verin (repere module, sauf le verin)
def hub_hollow():
    """Moyeu gauche, creux : les cables le traversent. Dessine a droite, puis retourne."""
    key = disc(0, 0, KEY_R) + rect(KEY_R - 0.6, KEY_R + 0.9, -0.9, 0.9)
    p = ext(key, WF + 0.3, WM + 0.1) + ext(disc(0, 0, HUB_R), WM, WL - 0.1)
    p += ext((disc(0, 0, HUB_R - 0.2) - disc(0, 0, BORE_R)) & rect(-10, -4.4, -10, 10), WL - 0.2, WK - 0.4)      # doigt : la peau l'empeche de ressortir
    p -= ext(disc(0, 0, BORE_R), WF, WL + 1)
    return mir(p - ext(rect(-10, 0, -CANAL_W / 2, CANAL_W / 2), WF, WF + CANAL_T))       # entree des cables, face au canal


def hub_disc():
    """Moyeu droit : un disque plein, avec le maneton du verin."""
    p = ext(disc(0, 0, KEY_R) & rect(-10, 4.8, -10, 10), WF + 0.3, WM + 0.1) + ext(disc(0, 0, HUB_R), WM, WL - 0.1)
    return p + ext(disc(*STRUT_B, PIN_R), WL - 0.2, WK - 0.4)


TUBE_L, ROD_L = 33.0, 33.2


def strut_tube():
    """Verin factice, corps : une gouttiere dessinee le long de +v, axe du meuble a l'origine."""
    x0, x1 = WL + 0.3, WK - 0.5
    p = ext(disc(0, 0, EYE_R + 0.4) + rect(-2.5, 2.5, 0, TUBE_L), x0, x1)
    p -= ext(rect(-1.35, 1.35, 3.6, TUBE_L + 1), x0 + 0.8, x1 + 1)
    return p - ext(disc(0, 0, PIN_R + 0.15), x0 - 1, x1 + 1)


def strut_rod():
    """Verin factice, tige : dessinee le long de -v, maneton a l'origine. Elle coulisse dans la gouttiere."""
    x0, x1 = WL + 1.3, WK - 0.7
    p = ext(disc(0, 0, EYE_R) + rect(-1.05, 1.05, -ROD_L, 0), x0, x1)
    return p - ext(disc(0, 0, PIN_R + 0.15), x0 - 1, x1 + 1)


# ------------------------------------------------------------------ module
SIL = [(UR, A + 1.4), (UF, A + 1.4), (UF, C["flankFront"]), (C["cheekU0"], C["cheekV0"]), (C["cheekU1"], C["cheekV1"]), (UMQ, VMQ), (UMQ, VTOP),
       (UTB, VTOP), (UR, VBR)]
CANAL_W, CANAL_T = 5.4, 2.2                               # canal des cables, creuse dans l'epaisseur du flanc gauche


def _flank_sk():
    s = poly(*SIL)
    return s - (disc(0, 0, KEY_R + 0.1) & rect(-10, 4.9, -10, 10))


def _tongue():
    """Verrou de tiroir : languette flexible, bosse interieure, ergot affleurant."""
    x0 = WM - M["tongue_t"]
    p = ext(rect(M["tongue_u0"] - 0.5, NUB1, TV0, TV1), x0, WM) + ext(rect(NUB0, NUB1, TV0, TV1), WF, WM)
    b = [(NUB0 + 0.1, WF + 0.1), (UBUMP - 1.2, BUMP_TIP), (UBUMP + 1.2, BUMP_TIP), (NUB1 - 0.1, WF + 0.1)]
    return p + ext_y([(x, u) for u, x in b], TV0 + 0.5, TV1 - 0.6)


def _canal():
    """Trace du canal (u, v) : il descend derriere l'ecran, puis tourne vers l'axe."""
    cu, r, w = C["canalU"], C["canalR"], CANAL_W / 2
    k = lambda rr, n=24: [(cu + r + rr * cos(radians(180 + 90 * i / n)), r + rr * sin(radians(180 + 90 * i / n))) for i in range(n + 1)]
    return poly((cu - w, C["canalTop"]), *k(r + w), (-3, -w), (-3, w), *k(r - w)[::-1], (cu + w, C["canalTop"]))


def _flank(sg):
    """Flanc dessine a droite. sg = 'G' : trou du moyeu creux et canal des cables, ouvert vers l'interieur seulement."""
    s = _flank_sk()
    if sg == "G":
        s = poly(*SIL) - disc(0, 0, KEY_R + 0.1) - rect(KEY_R - 0.6, KEY_R + 1.0, -1.0, 1.0)
    p = ext(s, WF, WM)
    p -= ext(rect(M["tongue_u0"], NUB1 + 0.6, TV0 - 0.6, TV1 + 0.6), WF - 1, WM + 1)
    if sg == "G":
        p -= ext(_canal(), WF - 1, WF + CANAL_T)
    p += ext(_cradle(), WF - 4, WF + 0.1)
    return p + _tongue()


def _screen_frame(s0, s1, n0, n1):
    """Rectangle dans le repere de l'ecran : s le long de la face, n vers l'interieur."""
    ds, dn = (-sin(TILT), cos(TILT)), (-cos(TILT), -sin(TILT))
    f = lambda s, n: (s * ds[0] + n * dn[0], VSB + s * ds[1] + n * dn[1])
    return poly(f(s0, n0), f(s1, n0), f(s1, n1), f(s0, n1))


def _marquee_frame(s0, s1, n0, n1):
    return rect(UMQ - n1, UMQ - n0, VMQ + s0, VMQ + s1)


# ecran : cadre (0 a 2 mm), ecran, puis traverse VESA appuyee sur deux tasseaux colles aux flancs
FRAME_T, REC = 2.0, 1.9
MN0, MN1 = FRAME_T + 0.1, FRAME_T + 0.1 + MON_T
MS0, MS1 = C["monitorA"], C["monitorA"] + MON_H          # bas et haut de l'ecran, le long de la face
VN0, VN1 = MN1 + 0.1, MN1 + 0.1 + 3.6                     # contreplaque de 18 mm
VS0, VS1, VESA_S = C["barA"], C["barA"] + C["barH"], C["vesaA"]
SCR = dict(s0=C["imageA"], s1=C["imageA"] + SCR_H, w=SCR_W / 2)
MQ = dict(s0=1.6, s1=21.6, w=69.0)
SV0 = C["stripV"]                                        # pied de la bande des boutons
SVB = VP + SL                                            # bas de la bande et du plancher : 0,3 mm au-dessus du pupitre
SH1 = (SVB, SV0 + 2.0)                                    # plancher sous ecran = plafond du tiroir
SH2 = (SH1[1] + 2.2, SH1[1] + 3.8)                        # glissiere basse du dos du module
CLIP_V = VTOP - 20.4                                      # glissiere haute


def _cradle():
    """Tasseau derriere la traverse, avec un rebord dessous et un dessus : il porte l'ecran a l'endroit comme a l'envers."""
    s = _screen_frame(VS0 - 1.7, VS1 + 1.7, VN1 + 0.1, VN1 + 4)
    return s + _screen_frame(VS0 - 1.7, VS0 - 0.1, VN0 + 0.2, VN1 + 4) + _screen_frame(VS1 + 0.1, VS1 + 1.7, VN0 + 0.2, VN1 + 4)


_SL = hypot(SU, VSB - SV0)                                # longueur de la bande des boutons
_SD = (-SU / _SL, (VSB - SV0) / _SL)                      # sens de la bande, vers le haut (u, v)
_SN = (-_SD[1], _SD[0])                                   # vers l'interieur


def _strip_pt(d, n):
    return SU + d * _SD[0] + n * _SN[0], SV0 + d * _SD[1] + n * _SN[1]


def _strip_frame(d0, d1, n0, n1):
    """Rectangle dans le repere de la bande : d depuis son pied, n vers l'interieur."""
    return poly(_strip_pt(d0, n0), _strip_pt(d1, n0), _strip_pt(d1, n1), _strip_pt(d0, n1))


def _strip_plane(x, d, off=0.0):
    """Repere pose sur la bande de boutons, a la distance d de son pied ; z sort vers le joueur."""
    u, v = _strip_pt(d, -off)
    return Plane((x, v, u), x_dir=(1, 0, 0), z_dir=(0, -_SN[1], -_SN[0]))


def _hood_plane(x, k, off=0.0):
    """Repere sous la casquette : k de l'ecran (0) au bord avant (1), z sort vers le bas."""
    du, dv = UMQ - UST, VMQ - VST
    nu, nv = dv / hypot(du, dv), -du / hypot(du, dv)
    return Plane((x, VST + k * dv + off * nv, UST + k * du + off * nu), x_dir=(1, 0, 0), z_dir=(0, nv, nu))


BTN_X = dict(power=-58.0, reset=-45.0, usb=(19.0, 25.0), volume=56.0)
BTN_D = 10.4                                              # hauteur des boutons le long de la bande
SPK_X, SPK_R = 51.0, 12.0
STRIP_T = 2.4


def _body_walls():
    pts = [(UR, SVB), (SU * (VSB - SVB) / (VSB - SV0), SVB), (0, VSB), (UST, VST), (UMQ, VMQ), (UMQ, VTOP), (UTB, VTOP), (UR, VBR)]
    inner = offset_poly(pts, [SH1[1] - SVB, STRIP_T, 2.4, 2.4, 3.6, 2.4, 2.4, 0])
    inner[0] = (UR - 1, inner[0][1])
    inner[-1] = (UR - 1, inner[-1][1] - 1)
    s = poly(*pts) - poly(*inner)
    s -= _screen_frame(0, SCL, -1, 6)                      # l'ecran se pose par l'avant
    s += rect(UR, UR + 8.6, *SH2) + rect(UR + 7, UR + 8.6, SH1[1] - 0.5, SH2[0] + 0.5)
    s += _strip_frame(LK["rail"], LK["rail"] + 1.6, STRIP_T - 0.1, 6.4)       # butee des lames du loquet
    v1 = CLIP_V
    return s + rect(UR, UR + 9, v1, v1 + 1.6) + rect(UR, UR + 9, v1 + 3.8, v1 + 5.4) + rect(UR + 7.4, UR + 9, v1, VTOP - 4)


# loquet du pupitre : distances d le long de la bande, n vers l'interieur ; il se souleve de 3,2 mm
LK = dict(knob=C["knobD"], lift=M["latch_lift"], rail=17.2, tip=-1.35, n0=STRIP_T + 0.2, n1=STRIP_T + 2.2, neck=1.4, bolt=1.3, arm=26.0)
SLOT_U = (1.05, 4.15)                                     # encoche du loquet dans le dessus du pupitre (u)


def body():
    """Corps monobloc : flanc gauche + toutes les parois, imprime debout sur le flanc, sans support."""
    p = mir(_flank("G")) + ext(_body_walls(), -WF - 0.1, WF + 1.2)
    p -= ext(_marquee_frame(MQ["s0"] - 0.2, MQ["s1"] + 0.2, -3, REC), -MQ["w"] - 0.2, MQ["w"] + 0.2)
    for k in range(1, 7):                                  # retombee a 45 deg : pas de plafond horizontal a l'impression
        n = REC * k / 7
        p -= ext(_marquee_frame(MQ["s0"] - 0.2, MQ["s1"] + 0.2, -3, REC - n), MQ["w"] + 0.2 + n - REC / 7, MQ["w"] + 0.2 + n)
    # enceintes sous la casquette
    g = None
    for sx in (-1, 1):
        for r, n in ((0, 1), (3.0, 6), (6.0, 12), (9.0, 18), (SPK_R, 24)):
            for i in range(n):
                a = 2 * pi * i / n
                q = Pos(sx * SPK_X + r * cos(a), r * sin(a)) * Circle(0.95)
                g = q if g is None else g + q
    p -= extrude(_hood_plane(0, 0.5, -4) * g, amount=6)
    # bande de boutons : trous des tenons, reset en creux, deux prises USB, fente du loquet et passage de son pene
    for x in (BTN_X["power"], BTN_X["volume"]):
        p -= extrude(_strip_plane(x, BTN_D, -4) * Circle(1.6), amount=6)
    p -= extrude(_strip_plane(BTN_X["reset"], BTN_D, -1.2) * Circle(1.0), amount=3)
    for x in BTN_X["usb"]:
        p -= extrude(_strip_plane(x, BTN_D, -1.2) * Rectangle(4.0, 1.5), amount=3)
    w = LK["neck"]
    p -= ext(_strip_frame(LK["knob"] - w - 0.1, LK["knob"] + w + LK["lift"] + 0.2, -1, STRIP_T + 0.05), -w - 0.25, w + 0.25)
    return p - ext(_strip_frame(-1.5, 8.0, STRIP_T + 0.1, 14.0), -4.1, 4.1)


def latch():
    """Loquet du pupitre : un pene, deux lames qui le rappellent vers le bas, et le col qui traverse la bande. Une seule piece."""
    n0, n1, k, t = LK["n0"], LK["n1"], LK["knob"], M["blade_t"]
    p = ext(_strip_frame(3.8, 11.0, n0, n1), -3.6, 3.6)
    p += ext(_strip_frame(LK["tip"], 4.0, n0 + 0.3, n1), -LK["bolt"], LK["bolt"])
    p += ext(_strip_frame(k - LK["neck"], k + LK["neck"], -1.2, n0 + 0.1), -LK["neck"], LK["neck"])
    top = LK["rail"] - 0.05
    pl = _strip_plane(0, 0, -n1)                           # repere (x, d) au dos du loquet, z vers le joueur
    for sx in (-1, 1):
        x0, d0, x1, d1 = 3.0, 9.6, LK["arm"], top - 0.8
        L = hypot(x1 - x0, d1 - d0)
        ox, od = -(d1 - d0) / L * t / 2, (x1 - x0) / L * t / 2
        arm = poly((sx * (x0 + ox), d0 + od), (sx * (x0 - ox), d0 - od), (sx * (x1 - ox), d1 - od), (sx * (x1 + ox), d1 + od)) + Pos(sx * x1, d1) * Circle(0.8)
        p += extrude(pl * arm, amount=n1 - n0 - 0.1)
    return p


def latch_knob():
    """Bouton orange du loquet, au milieu de la bande sous l'ecran ; colle sur le col."""
    pl = _strip_plane(0, LK["knob"], 0.12)
    p = extrude(pl * (Pos(0, 2.6) * Circle(2.5) + Pos(0, -2.6) * Circle(2.5) + Rectangle(5.0, 5.2)), amount=2.0)
    p = chamfer(p.faces().sort_by(Axis((0, 0, 0), tuple(pl.z_dir)))[-1].edges(), 0.4)
    w = LK["neck"] + 0.1
    return p - extrude(_strip_plane(0, LK["knob"], 0.0) * Rectangle(2 * w, 2 * w), amount=1.4)


def monitor():
    """Ecran de 32 pouces, sans son pied : 714,6 x 418,4 mm. Quatre avant-trous VESA 100 x 100 au dos."""
    p = ext(_screen_frame(MS0, MS1, MN0, MN1), -MON_W / 2, MON_W / 2)
    p -= ext(_screen_frame(SCR["s0"] - 0.2, SCR["s1"] + 0.2, MN0 - 1, MN0 + REC), -SCR["w"] - 0.2, SCR["w"] + 0.2)
    return p - _vesa_holes(MN1 - 4, 4.5)


def _vesa_holes(n, h):
    q = None
    for sx in (-1, 1):
        for sy in (-1, 1):
            c = Pos(sx * C["vesa"] / 2, sy * C["vesa"] / 2) * Circle(0.95)
            q = c if q is None else q + c
    return extrude(_scr_plane(VESA_S, n + h) * q, amount=h)


def crossbar():
    """Traverse VESA : une planche de 18 mm entre les deux flancs. Quatre vis dans l'ecran, deux trous pour les cables."""
    p = ext(_screen_frame(VS0, VS1, VN0, VN1), -WF + 0.15, WF - 0.15) - _vesa_holes(VN0 - 1, 6)
    for x in (-46, 46):
        p -= extrude(_scr_plane(VS0 + 20, VN1 + 1) * (Pos(x, 0) * Circle(4)), amount=6)
    return p


def screen_frame():
    """Cadre : cache le bord de l'ecran, se depose par l'avant."""
    p = ext(_screen_frame(0.15, SCL - 0.15, 0, FRAME_T), -WF + 0.15, WF - 0.15)
    return p - ext(_screen_frame(SCR["s0"] + 0.5, SCR["s1"] - 0.5, -1, FRAME_T + 1), -SCR["w"] + 0.5, SCR["w"] - 0.5)


def power_button():
    p = extrude(_strip_plane(BTN_X["power"], BTN_D, 0.05) * Circle(3.0), amount=1.3) + extrude(_strip_plane(BTN_X["power"], BTN_D, -2.2) * Circle(1.45), amount=2.4)
    return p - extrude(_strip_plane(BTN_X["power"], BTN_D, 0.95) * (Circle(2.1) - Circle(1.4)), amount=1)


def volume_knob():
    """Molette : elle tourne sur son tenon."""
    p = extrude(_strip_plane(BTN_X["volume"], BTN_D, 0.15) * Circle(4.2), amount=3.4) + extrude(_strip_plane(BTN_X["volume"], BTN_D, -2.2) * Circle(1.4), amount=2.5)
    return p - extrude(_strip_plane(BTN_X["volume"], BTN_D, 2.95) * (Pos(0, 2.5) * Rectangle(0.9, 3.0)), amount=1)


def flank_right():
    """Flanc droit rapporte : rainures de 1,3 mm qui recoivent les parois du corps."""
    return _flank("D") - ext(_walls_fat(), WF - 0.1, WF + 1.35)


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
        for u in (-38, 36):                               # patins de guidage lateral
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
SHELF_Z = -C["D"] + C["tb"] + C["shelfDepth"]                 # bord avant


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
    """Boutons (x, distance depuis le bas de l'ecran, rayon, hauteur) et joystick : la disposition du prototype."""
    xp = sx * 36.0
    out = [(xp + dx, d + 7.6 * r, 2.8, 1.8) for r in (0, 1) for dx, d in ((-1.6, 18.8), (5.6, 16.4), (12.8, 16.4))]
    return out + [(xp + dx, 9.0, 1.9, 1.4) for dx in (-1.6, 5.6)], (xp - 17.6, 20.2)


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
        p -= box(a, b, v0 - 1, TV1 + 0.2, UBUMP - 5.5, UBUMP + 3.1)
        a, b = sorted((sx * (BUMP_TIP - 2.6), sx * (BUMP_TIP - 0.6)))
        p += box(a, b, v0, VT, UBUMP - 10.5, ZF + 0.1)
        pts = [(sx * x, u) for u, x in land[1:]] + [(sx * (XB - 1.0), land[-1][0]), (sx * (XB - 1.0), land[1][0])]
        p += ext_y(pts, v0, TV1 - 0.4)
    # appuis des peignes de boutons et colonnes des clips, coupes a la pente des commandes
    q = None
    for sx in (-1, 1):
        xp = sx * 36.0
        for x in (xp - 20, xp - 8, xp + 16):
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


TOP_PEGS = [(-60.0, 35.0), (60.0, 35.0), (0.0, 24.0), (-60.0, -6.0), (60.0, -6.0), (-60.0, -37.0), (60.0, -37.0), (0.0, -26.0)]


def _top(u0, u1):
    p = box(-XT, XT, VT, VP, u0, u1)
    for x, u in TOP_PEGS:
        if u0 < u < u1:
            p += cyl(x, VT - 3.4, u, 1.5, 3.5)
    return p


def _latch_slot(du):
    """Encoche borgne du pene, 2,3 mm de profondeur."""
    return box(-1.7, 1.7, VP - 2.3, VP + 1, SLOT_U[0] + du, SLOT_U[1] + du)


def control_panel():
    """Dessus des commandes, amovible (FP3.11)."""
    p = _top(0.35, UF / cos(SLOPE) - 0.05)
    for sx in (-1, 1):
        btns, (jx, ju) = btn_layout(sx)
        for x, u, r, _ in btns:
            p -= cyl(x, VT - 1, u, r + 0.2, 6)
        p -= cyl(jx, VT - 1, ju, 3.8, 6)
    return slope(p) - _latch_slot(0)


def wood_top():
    return _top(UD0, -0.05) - _latch_slot(-TRAVEL)


def controls(sx):
    """Peigne de commandes d'un joueur : boutons et joystick en une piece."""
    btns, (jx, ju) = btn_layout(sx)
    xp = sx * 36.0
    v0 = VT - 1.2
    p = box(xp - 21.8, xp + 17.6, v0, VT, 2.6, 31)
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
    return extrude(_scr_plane((d["s0"] + d["s1"]) / 2, MN0 + REC - 0.05) * Rectangle(2 * d["w"], d["s1"] - d["s0"]), amount=BACK_T)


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
    return extrude(_scr_plane((d["s0"] + d["s1"]) / 2, MN0 + REC - 0.05 - BACK_T - 0.02) * s, amount=MASK_T)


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
# nom : (fonction, groupe cinematique, couleur, normale vers le haut a l'impression, libelles)
WOOD, DARK, ORANGE = "bois", "anthracite", "orange"
XP, XN, YP, YN, ZP, ZN = (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)


_sn = (0, -sin(TILT), -cos(TILT))                         # decors : face visible contre le plateau
_mn = (0, 0, -1)
_on = (0, cos(SLOPE), sin(SLOPE))                         # normale des commandes inclinees
_bn = tuple(_strip_plane(0, 0).z_dir)
_neg = lambda n: tuple(-c for c in n)

CATALOG = {
    "cote-D": (lambda: _to_cabinet(side("R")), "meuble", WOOD, XP, "Côté droit : joue et lattes", "Right side: lining and strips"),
    "cote-G": (lambda: _to_cabinet(side("L")), "meuble", WOOD, XN, "Côté gauche : joue et lattes", "Left side: lining and strips"),
    "peau-D": (lambda: _to_cabinet(skin()), "meuble", WOOD, XN, "Peau droite", "Right skin"),
    "peau-G": (lambda: _to_cabinet(mir(skin())), "meuble", WOOD, XP, "Peau gauche", "Left skin"),
    "dos-meuble": (cabinet_back, "meuble", WOOD, ZP, "Dos du meuble, avec les butées", "Cabinet back, with the stops"),
    "socle": (base, "meuble", WOOD, YP, "Socle à lest", "Ballast base"),
    "fond-couvercle": (lid, "meuble", WOOD, YP, "Fond et couvercle du lest", "Floor and ballast lid"),
    "gache-portes": (keeper, "meuble", WOOD, ZN, "Gâche des portes", "Door keeper"),
    "porte-D": (lambda: door("R"), "porteD", WOOD, ZP, "Porte droite", "Right door"),
    "porte-G": (lambda: door("L"), "porteG", WOOD, ZP, "Porte gauche", "Left door"),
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
    "plaque": (plate, "plaque", DARK, YP, "Plaque au sol", "Floor plate"),
    "patin-D": (skid, "meuble", DARK, XN, "Patin, guide de la plaque", "Runner, guides the plate"),
    "patin-G": (lambda: mir(skid()), "meuble", DARK, XP, "Patin, guide de la plaque", "Runner, guides the plate"),
    "moyeu-creux": (hub_hollow, "module", DARK, XN, "Moyeu creux : les câbles passent dedans", "Hollow hub: the cables run through it"),
    "disque-axe": (hub_disc, "module", DARK, XP, "Disque de l'axe, côté droit", "Axle disc, right side"),
    "verin-tube": (strut_tube, "tube", ORANGE, XP, "Vérin factice, corps", "Dummy strut, body"),
    "verin-tige": (strut_rod, "tige", ORANGE, XP, "Vérin factice, tige", "Dummy strut, rod"),
    "loquet": (latch, "verrou", ORANGE, _bn, "Loquet du pupitre, à lames", "Panel latch with blades"),
    "bouton-loquet": (latch_knob, "verrou", ORANGE, _neg(_bn), "Bouton du loquet", "Latch knob"),
    "bouton-marche": (power_button, "module", ORANGE, _neg(_bn), "Bouton de marche", "Power button"),
    "molette-volume": (volume_knob, "module", ORANGE, _neg(_bn), "Molette de volume", "Volume knob"),
    "commandes-J1": (lambda: controls(-1), "tiroir", ORANGE, _on, "Commandes joueur 1", "Player 1 controls"),
    "lisere": (trim, "tiroir", ORANGE, YP, "Liseré du pupitre", "Panel trim"),
    "ecran-fond": (screen_back, "module", ORANGE, _sn, "Écran, fond", "Screen backing"),
    "fronton-fond": (marquee_back, "module", ORANGE, _mn, "Fronton, fond", "Marquee backing"),
}
for _i, (_sx, _k2) in enumerate(((1, 1), (-1, 1), (1, 0), (-1, 0))):
    CATALOG[f"paumelle-{_i + 1}"] = ((lambda sx=_sx, k=_k2: Pos(0, HINGE_Y[k][0] - HINGE_Y[1][0], 0) * (bracket() if sx > 0 else mir(bracket()))),
                                     "meuble", WOOD, YP, "Paumelle", "Hinge bracket")
for _i in (0, 1):
    CATALOG[f"manette-{_i + 1}"] = ((lambda k=_i: gamepad(k)), "meuble", DARK, YP, "Manette (volume)", "Gamepad (volume)")

MODULE_GROUPS = {"module", "tiroir", "verrou"}


def oriented(part, up):
    """Piece dans son orientation d'impression, posee sur z = 0, centree."""
    ref = (1, 0, 0) if abs(up[0]) < 0.9 else (0, 1, 0)
    q = Plane((0, 0, 0), x_dir=tuple(r - up[i] * sum(a * b for a, b in zip(ref, up)) for i, r in enumerate(ref)), z_dir=up).to_local_coords(part)
    bb = q.bounding_box()
    return Pos(-(bb.min.X + bb.max.X) / 2, -(bb.min.Y + bb.max.Y) / 2, -bb.min.Z) * q
