# SPDX-License-Identifier: MIT
"""Verifications du prototype en bois : trajectoires, butees, cables, verin, ce qui reste cache, efforts, stabilite, debit.

Usage : python check.py            Sortie : docs/viewer/iter-0018/checks.json
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from math import cos, radians, sin
from pathlib import Path
from zlib import crc32

import manifold3d as mf
import numpy as np

import cables
import nesting
import proto_model as P

OUT = Path(__file__).resolve().parents[3] / "docs" / "viewer" / "iter-0018" / "checks.json"
G = 9.81
S = {n: P.solid(p) for n, p in P.PARTS.items()}
GRP = {n: p["g"] for n, p in P.PARTS.items()}
MODG, CABG = ("module", "tiroir", "rail", "verrou", "broche"), ("meuble", "porteD", "porteG", "loquetD", "loquetG", "plaque")
rows = []


def add(lab, ok, val, ref="", info=False):
    val = val if isinstance(val, tuple) else (val, val)
    st = "info" if info else "ok" if ok else "bad"
    rows.append(dict(st=st, fr=lab[0], en=lab[1], ref=ref, vfr=val[0], ven=val[1]))
    print(f"[{st:4}] {lab[0]} : {val[0]}  ({ref})")


def pose(**k):
    mats = {}
    out = {}
    for n in S:
        key = (GRP[n], n[-2:] if GRP[n] == "broche" else "")
        if key not in mats:
            mats[key] = P.group_matrix(GRP[n], name=n, **k)[:3, :4]
        out[n] = S[n].transform(mats[key])
    return out


def near(a, b, d=0.0):
    p, q = a.bounding_box(), b.bounding_box()
    return all(p[i] <= q[i + 3] + d and q[i] <= p[i + 3] + d for i in range(3))


# quincaillerie emboitee par conception
JOINED = [{"broche", "coulisseau"}, {"loquet-corps", "loquet-vis"}, {"loquet-porte", "porte"}, {"loquet-porte-tete", "porte"},
          {"moyeu-creux", "moyeu-creux-bride"}, {"manche", "boule"}, {"verin-tube", "verin-tige"},
          *({f"vis-verin-{k}", x} for k in ("haut", "bas") for x in (f"vis-verin-{k}-tete", f"ecrou-verin-{k}", f"griffes-verin-{k}", f"verin-embout-{k}")),
          *({f"verin-embout-{k}", x} for k in ("haut", "bas") for x in ("verin-tube", "verin-tige"))]
SOFT = ("joint-G", "joint-D", "joint-pupitre-D", "joint-pupitre-G", "feutre-joue-D", "feutre-joue-G")              # poils souples
base = lambda n: n.rsplit("-", 1)[0] if n[-1] in "DG0123456789" else n


def hits(M, tol=5.0, other_group=True):
    names, out = [x for x in M if x not in SOFT], []
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if other_group and GRP[a] == GRP[b] or {base(a), base(b)} in JOINED or not near(M[a], M[b]):
                continue
            v = (M[a] ^ M[b]).volume()
            if v > tol:
                out.append((a, b, round(v)))
    return out


CLOSED = dict(theta=180)
PLAY = dict(theta=0, doors=270, plate=P.PLATE_TRAVEL, s=P.TRAVEL)


def sequence():
    for d in (0, 1, 2, 4, 5.9, 7, 12, 20, 35, 55, 80, 110, 140, 170, 200, 230, 250, 262, 270):
        yield dict(theta=180, doors=d)
    for p in np.linspace(0, P.PLATE_TRAVEL, 7):
        yield dict(theta=180, doors=270, plate=p)
    for a in [180, 179, 178, 176, 173, *range(170, 9, -5), 7, 4, 2, 1, 0]:
        yield dict(theta=a, doors=270, plate=P.PLATE_TRAVEL)
    for k in (6, 12, 18):
        yield dict(theta=0, doors=270, plate=P.PLATE_TRAVEL, bolt=k)
    for s in (0, 2, 4, 7, 11, 16, 22, 28, 33, 36, 40, 60, 80, 100, 120, 140, 160, 180, 200):
        yield dict(theta=0, doors=270, plate=P.PLATE_TRAVEL, s=s, bolt=18)
    yield PLAY


# ce qui ne doit pas se voir, borne ouverte : toute la mecanique
HIDDEN = ("coulisse", "cale-coulisse", "broche", "coulisseau", "boitier", "fourchette", "guide-loquet", "loquet-corps", "loquet-vis", "loquet-porte", "verin", "vis-verin", "ecrou-verin", "griffes-verin", "moyeu", "collier", "ecran-bosse")
EYES = {"adulte de face": (0, 1650, 900), "adulte, un pas en arrière": (300, 1650, 1900), "enfant": (-250, 1100, 900), "assis": (500, 1150, 1800), "de côté, à droite": (1500, 1500, 200), "de côté, à gauche": (-1500, 1500, 200),
        "trois quarts": (1100, 1600, 1100), "trois quarts, enfant": (-1000, 1150, 1000), "au-dessus du pupitre": (330, 1500, 330), "penché": (-420, 1450, 250)}


def sweep(k):
    return [(k, x) for x in hits(pose(**k))]


def look(eye):
    return seen_from(pose(**PLAY), {eye: EYES[eye]})


def seen_from(M, eyes, per=100):
    """Points de la mecanique visibles depuis chaque oeil : lancer de rayons contre toutes les pieces."""
    T = []
    for n in M:
        m = M[n].to_mesh()
        T.append(np.array(m.vert_properties)[:, :3][np.array(m.tri_verts)])
    A = np.concatenate(T)
    v0, e1, e2 = A[:, 0], A[:, 1] - A[:, 0], A[:, 2] - A[:, 0]
    pts, who = [], []
    for n, t in zip(M, T):
        if not n.startswith(HIDDEN):
            continue
        nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        ar = np.linalg.norm(nn, axis=1)
        rng = np.random.default_rng(crc32(n.encode()))       # tirage propre a chaque piece : le resultat ne depend pas des autres
        i = rng.choice(len(t), per, p=ar / ar.sum())
        r = rng.random((per, 2))
        r = np.where(r.sum(1, keepdims=True) > 1, 1 - r, r)
        pts.append(t[i, 0] + r[:, :1] * (t[i, 1] - t[i, 0]) + r[:, 1:] * (t[i, 2] - t[i, 0]) + nn[i] / ar[i, None] * 0.05)
        who += [n] * per
    pts, out = np.concatenate(pts), {}
    for lab, eye in eyes.items():
        for q, n in zip(pts, who):
            D = np.array(eye, float) - q
            h = np.cross(D, e2)
            det = (e1 * h).sum(1)
            with np.errstate(divide="ignore", invalid="ignore"):
                f = 1 / det
                w = q - v0
                u = f * (w * h).sum(1)
                k = np.cross(w, e1)
                v = f * (k @ D)
                d = f * (e2 * k).sum(1)
            if not ((np.abs(det) > 1e-9) & (u >= 0) & (v >= 0) & (u + v <= 1) & (d > 1e-6) & (d < 1)).any():
                out.setdefault(lab, {}).setdefault(n, 0)
                out[lab][n] += 1
    return out, len(pts)


def main():
    # 1. geometrie
    A = pose(**CLOSED)
    h = hits(pose(theta=0), other_group=False)
    add(("Planches : aucune ne mord sur une autre", "Boards: none bites into another"), not h, (f"{sum(p['col'] == 'bois' for p in P.PARTS.values())} pièces de bois", f"{sum(p['col'] == 'bois' for p in P.PARTS.values())} wooden parts") if not h else str(h[:6]), "FC8.6")
    todo = list(sequence())
    n = len(todo)
    with ProcessPoolExecutor(4) as ex:                      # les longs calculs, en parallele
        looks = ex.map(look, EYES)
        bad = [x for r in ex.map(sweep, todo, chunksize=6) for x in r]
        looks = list(looks)
    add(("Aucune collision, de la fermeture au jeu", "No collision, from closed to play"), not bad, (f"{n} positions testées", f"{n} positions tested") if not bad else str(bad[:4]), "FC8.6")

    # 2. jeu mini pendant le retournement, hors cales et axe
    skip = ("moyeu", "vis-verin", "ecrou-verin", "griffes-verin", "verin", "collier", "sortie-cables", "cache-ecrou", "joint", "gache", "traverse-butee", "tampon")
    fixed = [x for x in S if GRP[x] in ("meuble", "plaque", "porteD", "porteG") and not x.startswith(skip)]
    mob = [x for x in S if GRP[x] in ("module", "tiroir", "rail") and not x.startswith(skip)]
    g = (99, "", "", 0)
    for a in (175, 160, 140, 120, 100, 80, 60, 40, 20, 5):
        M = pose(theta=a, doors=270, plate=P.PLATE_TRAVEL)
        for x in mob:
            for y in fixed:
                if near(M[x], M[y], 12):
                    d = M[x].min_gap(M[y], 12)
                    g = min(g, (round(d, 1), x, y, a))
    add(("Jeu pendant le retournement : au moins 5 mm", "Clearance while flipping: at least 5 mm"), g[0] >= 4.9, (f"{g[0]} mm ({g[1]} / {g[2]}, à {g[3]}°)", f"{g[0]} mm ({g[1]} / {g[2]}, at {g[3]}°)"), "FC3.3")

    # 2 bis. etageres, appareils en place
    shelf = mf.Manifold.batch_boolean([S[x] for x in S if x.startswith(("etagere", "mini-pc", "hub", "console"))], mf.OpType.Add)
    g = (99, "", 0)
    for a in range(180, -1, -6):
        M = pose(theta=a, doors=270, plate=P.PLATE_TRAVEL)
        for x in mob:
            g = min(g, (round(M[x].min_gap(shelf, 60), 1), x, a))
    add(("Étagères : la borne se range sans rien vider", "Shelves: the arcade stows with nothing to empty"), g[0] >= 8, (f"au plus près {g[0]} mm ({g[1]}, à {g[2]}°)", f"closest {g[0]} mm ({g[1]}, at {g[2]}°)"), "FP5.4")

    # 2 ter. cables : les trois troncons de cables.py, replaces en 3D contre toutes les pieces
    C = json.loads(cables.OUT.read_text(encoding="utf-8"))
    ok = C["Q"] == list(P.CLAMP) and C["E"] == cables.E and C["length"] == cables.LENGTH
    ball = mf.Manifold.sphere(cables.HALF, 18)
    space = lambda pts: [(x, P.AXY + v, P.AXZ + u) for x, u, v in pts]

    def tube(pts):
        q = [ball.translate(tuple(map(float, k))) for k in pts]
        return mf.Manifold.batch_boolean([mf.Manifold.batch_hull(q[i:i + 2]) for i in range(len(q) - 1)], mf.OpType.Add)
    inside, fixed = tube(space(C["arcade"])), tube(space(C["cabinet"]))
    touch, high = [], 0
    for a, path in zip(C["angles"], C["paths"]):
        M = pose(theta=a, doors=270, plate=P.PLATE_TRAVEL)
        run = tube(space([(cables.X_FREE, u, v) for u, v in path]))
        high = max(high, run.bounding_box()[4])
        for lab, q in (("libre", run), ("borne", inside.transform(P.group_matrix("module", theta=a)[:3, :4])), ("meuble", fixed)):
            for x in S:
                if near(q, M[x]) and x != "collier" and (q ^ M[x]).volume() > 20:
                    touch.append((a, lab, x, round((q ^ M[x]).volume())))
    add(("Câbles : rien ne les coince pendant le retournement", "Cables: nothing pinches them during the flip"), ok and not touch, (f"{len(C['angles'])} angles testés, de l'écran à l'étagère", f"{len(C['angles'])} angles tested, from the monitor to the shelf") if ok and not touch else f"{ok} {touch[:6]}", "FP2.10")
    lo, fx = min(C["cases"], key=lambda c: c["r"]), min(C["fixed"].values())
    add(("Câbles : rayon de courbure", "Cables: bend radius"), lo["r"] >= 50 and fx >= 40, (f"{min(C['radius'])} mm au plus serré là où ils bougent, {lo['r']:.0f} mm s'ils sont coupés 2 cm trop court ; {fx} mm là où ils sont fixes", f"{min(C['radius'])} mm at the tightest where they move, {lo['r']:.0f} mm if cut 2 cm too short; {fx} mm where they are fixed"), "FP2.10")

    # 2 quater. ce qui se voit : borne droite ou rangee, cables, verin et moyeux restent sous le bord et dans l'epaisseur des cotes
    seen, top = [], high
    for a in (0, 180):
        M = pose(theta=a)
        for x in S:
            if x.startswith(("verin", "vis-verin", "ecrou-verin", "griffes-verin", "moyeu", "collier")):
                q = M[x].bounding_box()
                top = max(top, q[4])
                if q[4] > P.H - 1 or min(abs(q[0]), abs(q[3])) < P.MI - 9:
                    seen.append((a, x))
    add(("Rien de visible : câbles, vérin et axe restent dans les côtés", "Nothing shows: cables, strut and axle stay inside the sides"), not seen, (f"borne droite ou rangée, tout est au moins {P.H - top:.0f} mm sous le bord", f"arcade upright or stowed, everything is at least {P.H - top:.0f} mm below the edge") if not seen else str(seen), "D45")
    lids = max(pose(theta=a)[x].bounding_box()[4] for a in range(0, 181, 5) for x in S if x.startswith(("verin", "vis-verin", "ecrou-verin", "moyeu-plein")))
    rise = max(lids, P.AXY + P.RB + 9)                       # l'embout du verin fait jusqu'a 18 mm de large
    add(("Pendant la rotation : rien ne sort du côté droit", "During the flip: nothing comes out of the right side"), rise < P.AXY + P.LID - 2, (f"le vérin et ses vis restent {P.H - rise:.0f} mm sous le bord, à tous les angles", f"the strut and its screws stay {P.H - rise:.0f} mm below the edge, at every angle"), "D58")

    vis, n = {k: v for r, _ in looks for k, v in r.items()}, looks[0][1]
    tot = {}
    for q in vis.values():
        for k, v in q.items():
            tot[k] = tot.get(k, 0) + v
    add(("Borne ouverte : aucune mécanique visible", "Arcade open: no mechanism in sight"), not tot, (f"{n} points de la mécanique regardés depuis {len(EYES)} places, adulte, enfant, de face, de côté et d'en haut", f"{n} points of the mechanism viewed from {len(EYES)} places: adult, child, front, sides and above") if not tot else str({a: b for a, b in vis.items()})[:900], "D45")

    # 3. butees, verrous, portes
    def first_hit(names_a, names_b, seq, tol=20):
        for k in seq:
            M = pose(**k)
            if any(near(M[a], M[b]) and (M[a] ^ M[b]).volume() > tol for a in names_a for b in names_b):
                return k["theta"]
        return None
    mv, fx = ["plateau", "flanc-D", "flanc-G", "bandeau"], ["traverse-butee", "tampon-D", "tampon-G"]
    r0 = first_hit(mv, fx, [dict(theta=-a) for a in np.arange(0.1, 3, 0.1)])
    r1 = first_hit(mv, fx, [dict(theta=180 + a) for a in np.arange(0.1, 3, 0.1)])
    add(("Butées : le module s'arrête seul aux deux bouts", "Stops: the module stops by itself at both ends"), r0 is not None and r1 is not None, (f"contact à {abs(r0):.1f}° et {abs(r1 - 180):.1f}° près : traverse arrière, puis tampons", f"contact within {abs(r0):.1f}° and {abs(r1 - 180):.1f}°: rear rail, then pads"), "FP2.8")
    pins, fl = ["broche-D", "broche-G"], ["joue-D", "joue-G"]
    p0 = first_hit(pins, fl, [dict(theta=a, s=P.TRAVEL) for a in np.arange(0.1, 4, 0.1)])
    tip = lambda s: P.HEAD + P.PIN_L - P.pin_back(s)
    free, full = max(s for s in np.arange(0, 40, 0.5) if tip(s) < P.XI - 0.5), min(s for s in np.arange(0, 60, 0.5) if P.pin_back(s) == 0)
    inn = P.HEAD + P.PIN_L - P.XI
    add(("Pupitre sorti : la borne est bloquée des deux côtés", "Panel out: the arcade is locked on both sides"), p0 is not None and inn >= 10, (f"bloquée après {p0:.1f}° ; chaque vis entre de {inn:.0f} mm dans le côté, dès {full:.0f} mm de sortie", f"held after {p0:.1f}°; each screw goes {inn:.0f} mm into the side, from {full:.0f} mm of travel"), "FP2.8")
    add(("Pupitre rentré : les verrous sont hors du passage", "Panel in: the bolts are out of the way"), tip(0) <= P.MO - 1 and free >= 5, (f"les vis s'arrêtent {P.MO - tip(0):.1f} mm à l'intérieur du flanc ; un pupitre mal rentré de {free:.0f} mm ne gêne pas encore", f"the screws stop {P.MO - tip(0):.1f} mm inside the flank; a panel left {free:.0f} mm out does not matter yet"), "FP2.8")
    mod = [x for x in S if GRP[x] == "module"]
    doors = [x for x in S if GRP[x] in ("porteD", "porteG")]
    d0 = first_hit(mod, doors, [dict(theta=180 - a) for a in np.arange(0.2, 5, 0.2)])
    add(("Portes fermées : le module ne peut pas sortir", "Doors closed: the module cannot come out"), d0 is not None, (f"bloqué après {180 - d0:.1f}°", f"held after {180 - d0:.1f}°") if d0 is not None else "libre", "FP2.8")
    lift = P.LATCH_DROP
    hold = None
    for a in np.arange(0.05, 2, 0.05):                      # vis baissees : la porte ne s'ouvre pas
        M = pose(theta=180, doors=float(a))
        if any((M[n].translate((0, -lift - 0.5, 0)) ^ M["gache-portes"]).volume() > 1 for n in ("loquet-porte-D", "loquet-porte-G")):
            hold = a
            break
    add(("Portes fermées : deux vis cachées les tiennent", "Doors closed: two hidden screws hold them"), hold is not None, (f"bloquées après {hold:.2f}° ; il faut un aimant pour les lever de {lift:.0f} mm", f"held after {hold:.2f}°; a magnet is needed to lift them {lift:.0f} mm") if hold is not None else "libre", "FC8.6")
    bb = lambda M, n: np.array(M[n].bounding_box())
    top = bb(A, "porte-D")[4]
    PL = pose(**PLAY)
    side = PL["porte-D"].min_gap(PL["peau-D"], 30)
    add(("Portes : façade entière, puis à plat contre les côtés", "Doors: whole front, then flat against the sides"), top >= P.H - 3 and 2 <= side <= 10, (f"haut de porte à {P.H - top:.0f} mm du dessus ; ouvertes, à {side:.0f} mm des côtés", f"door top {P.H - top:.0f} mm below the cabinet top; open, {side:.0f} mm from the sides"), "FP2.1")
    w, r = 2 * bb(PL, "porte-D")[3], P.HGX - 1.5
    add(("Portes rabattues : place nécessaire", "Doors folded back: room needed"), True, (f"largeur en jeu {w:.0f} mm ; {r - 3:.0f} mm libres de chaque côté pour les faire tourner", f"width in play {w:.0f} mm; {r - 3:.0f} mm free on each side to swing them"), "FP2.4", info=True)

    # 3 bis. montage : module tete en bas pose sur ses cales, cotes et dos rapportes ensuite
    miss = []
    for d in (60, 40, 25, 15, 8, 3, 0):
        for sx, sd in ((1, "D"), (-1, "G")):
            sides = [n for n in S if GRP[n] == "meuble" and n.startswith(("joue", "latte", "baguette", "cache-ecrou", "griffes-verin", "sortie", "collier", "peau")) and (n.endswith("-" + sd) or n in (("baguette", "cache-ecrou", "cache-ecrou-face", "griffes-verin-bas") if sx > 0 else ("sortie-cables", "collier")))]
            for n in sides:
                m = S[n].translate((sx * d, 0, 0))
                miss += [(n, k, d) for k in S if GRP[k] == "module" and near(m, A[k]) and (m ^ A[k]).volume() > 5]
    shim = min(A[n].bounding_box()[1] for n in A if GRP[n] == "module") - P.FLOOR1
    add(("Montage : les côtés se posent autour du module", "Assembly: the sides close around the module"), not miss, (f"trajet droit ; module tête en bas sur des cales de {shim:.0f} mm", f"straight path; module upside down on {shim:.0f} mm shims") if not miss else str(miss[:4]), "FC3.6")

    # 4. masses et effort a la main
    def cg(groups, equip, **k):
        m, c = 0.0, np.zeros(3)
        mats = {}
        for n, p in P.PARTS.items():
            if p["g"] not in groups or (p["equip"] and not equip):
                continue
            q = np.array(S[n].transform(P.group_matrix(p["g"], name=n, **k)[:3, :4]).bounding_box())
            w = P.mass(p)
            m += w
            c += w * centroid(n, k)
        if equip and "module" in groups:
            m += P.OTHER
            c += P.OTHER * (P.group_matrix("module", **k) @ np.array([0, P.AXY + 330, P.AXZ - 110, 1]))[:3]
        return m, c / m

    def centroid(n, k):
        M = P.group_matrix(GRP[n], name=n, **k)
        msh = S[n].to_mesh()
        V, F = np.array(msh.vert_properties)[:, :3], np.array(msh.tri_verts)
        a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
        vol = np.einsum("ij,ij->i", a, np.cross(b, c)) / 6
        return (M @ np.append(((a + b + c) / 4 * vol[:, None]).sum(0) / vol.sum(), 1))[:3]

    res = {}
    HAND = np.hypot(215, 792) / 1000                        # distance de l'axe au bord de la casquette, m
    hand = lambda m, up, back, f, a: (m * G * (up * np.sin(np.radians(a)) - back * np.cos(np.radians(a))) / 1000 + f * pump(a)) / HAND

    def pump(a):                                            # travail du verin par radian, m ; la force monte de 25 % une fois rentre
        l0, l1 = P.strut_length(a - 0.5), P.strut_length(a + 0.5)
        k = 1 + 0.25 * (P.STRUT_OUT - (l0 + l1) / 2) / (P.STRUT_OUT - P.STRUT_IN)
        return k * (l1 - l0) / np.radians(1) / 1000
    for eq in (False, True):
        m, c = cg(MODG, eq, theta=0)
        off = np.hypot(c[1] - P.AXY, c[2] - P.AXZ) / 1000
        res[eq] = dict(m=m, back=P.AXZ - c[2], up=c[1] - P.AXY, F=m * G * off / HAND, E=m * G * 2 * (c[1] - P.AXY) / 1000)
    a, b = res[False], res[True]
    add(("Module droit : il tient seul contre sa butée", "Module upright: it rests on its stop"), a["back"] > 15 and b["back"] > 15, (f"centre de gravité {a['back']:.0f} mm derrière l'axe à vide, {b['back']:.0f} mm équipé", f"centre of gravity {a['back']:.0f} mm behind the axis empty, {b['back']:.0f} mm fitted out"), "D17")
    add(("Poids du module", "Module weight"), True, (f"{a['m']:.0f} kg à vide, {b['m']:.0f} kg avec écran et enceintes", f"{a['m']:.0f} kg empty, {b['m']:.0f} kg with monitor and speakers"), "", info=True)
    ang = np.arange(0, 181, 2)
    bare, lift = (np.array([hand(b["m"], b["up"], b["back"], f, x) for x in ang]) for f in (0, P.STRUT_F))
    void = np.array([hand(a["m"], a["up"], a["back"], P.STRUT_F, x) for x in ang])
    ln = [P.strut_length(x) for x in ang]
    add(("Vérin : il reste dans sa course", "Strut: it stays within its stroke"), P.STRUT_IN + 5 < min(ln) and 0.5 <= P.STRUT_OUT - max(ln) <= 2, (f"de {min(ln):.0f} à {max(ln):.0f} mm, pour un vérin de {P.STRUT_IN:.0f} à {P.STRUT_OUT:.0f} ; {P.STRUT_OUT - max(ln):.0f} mm à comprimer pour le poser", f"from {min(ln):.0f} to {max(ln):.0f} mm, for a {P.STRUT_IN:.0f} to {P.STRUT_OUT:.0f} mm strut; {P.STRUT_OUT - max(ln):.0f} mm to compress when fitting it"), "FP2.6")
    add(("Effort à la casquette, avec le vérin", "Force at the marquee, with the strut"), abs(lift).max() <= 65, (f"{abs(lift).max():.0f} N au plus ({abs(lift).max() / G:.1f} kg), au lieu de {abs(bare).max():.0f} N ({abs(bare).max() / G:.0f} kg)", f"{abs(lift).max():.0f} N at most ({abs(lift).max() / G:.1f} kgf), instead of {abs(bare).max():.0f} N ({abs(bare).max() / G:.0f} kgf)"), "FP2.6")
    add(("Avec le vérin : la borne reste où on la pose", "With the strut: the arcade stays where it is put"), lift[0] < -10 and lift[-1] > 3, (f"debout, il faut {-lift[0]:.0f} N pour l'amener vers soi ; rangée, {lift[-1]:.0f} N pour la lever", f"upright, it takes {-lift[0]:.0f} N to pull it over; stowed, {lift[-1]:.0f} N to lift it"), "FP2.7")
    add(("Borne à vide, sans écran : le vérin l'équilibre presque", "Empty arcade, no monitor: the strut almost balances it"), True, (f"de {void.min():.0f} à {void.max():.0f} N à la casquette : elle peut bouger seule tant que le pupitre n'est pas sorti", f"from {void.min():.0f} to {void.max():.0f} N at the marquee: it may move by itself until the panel is out"), "FC1.2", info=True)

    # 5. stabilite : marge de moment autour du bord avant de l'appui (N.m), par rapport au bord des patins ou de la plaque
    front = {False: -30.0, True: P.PZ1 + P.PLATE_TRAVEL}
    def restoring(eq, plate, **k):
        k = dict(k, plate=P.PLATE_TRAVEL if plate else 0)
        t = 0
        for g in (MODG, CABG):
            m, c = cg(g, eq, **k)
            t += m * G * (front[plate] - c[2]) / 1000
        return t
    worst = {}
    for plate in (False, True):
        worst[plate] = min((round(restoring(eq, plate, theta=th, doors=270)), th, eq) for eq in (False, True) for th in (180, 150, 120, 105, 90, 75, 60, 30, 0))
    add(("Retournement : le meuble ne bascule pas", "Flipping: the cabinet does not tip"), worst[False][0] > 0 and worst[True][0] > 0, (f"au pire {worst[False][0]} N·m de réserve sans la plaque (à {worst[False][1]}°), {worst[True][0]} N·m plaque tirée", f"at worst {worst[False][0]} N·m in reserve without the plate (at {worst[False][1]}°), {worst[True][0]} N·m with the plate out"), "FC1.2")
    lean = {}
    zp = P.AXZ + P.UF + P.TRAVEL                             # bord avant du pupitre sorti
    for plate in (False, True):
        r = min(restoring(eq, plate, theta=0, doors=270, s=P.TRAVEL) for eq in (False, True))
        arm = (zp - front[plate]) / 1000
        lean[plate] = r / arm / G if arm > 0 else np.inf
    add(("Pupitre sorti : appui de 75 kg au bord avant", "Panel out: 75 kg leaning on the front edge"), lean[True] > 75, (f"sans la plaque, bascule vers {lean[False]:.0f} kg ; plaque tirée, l'appui tombe à l'intérieur", f"without the plate, tips at about {lean[False]:.0f} kg; with the plate out, the load falls inside the base"), "FP3.7")
    pull = {pl: min(restoring(eq, pl, theta=0, doors=270) for eq in (False, True)) / (P.AXY + 792) * 1000 for pl in (False, True)}
    add(("Borne droite : traction horizontale au fronton", "Upright: horizontal pull at the marquee"), pull[True] > 100, (f"bascule à {pull[False]:.0f} N sans la plaque, {pull[True]:.0f} N plaque tirée", f"tips at {pull[False]:.0f} N without the plate, {pull[True]:.0f} N with the plate out"), "FC1.2")

    # 6. resistance, cas le plus dur : 750 N au bord avant du pupitre sorti
    M = 750 * (P.UF + P.TRAVEL) / 1000 - b["m"] * G * b["back"] / 1000
    Fp = M / (P.PIN_U / 1000) / 2
    Fa = (750 + b["m"] * G) / 2 + Fp
    wr = np.pi * 10.1 ** 3 / 32                              # M12, fond de filet
    sp = Fp * 10 / wr                                        # bras : 5 mm de jeu et l'ecrasement du bois de chaque cote
    pb = Fp / (12 * P.LIN)                                   # sur la joue de 10 seule, sans compter la latte
    add(("Verrous M12 : tiennent 75 kg au bord du pupitre", "M12 bolts: hold 75 kg on the panel edge"), sp < 320 and pb < 12, (f"{sp:.0f} MPa pour 640 admis (classe 8.8) ; pression sur le bois {pb:.1f} MPa", f"{sp:.0f} MPa against 640 allowed (class 8.8); pressure on the wood {pb:.1f} MPa"), "FP3.6")
    mid = -(P.SLIDE_U + P.WEDGE / 2)                         # milieu de la cale, derriere l'axe
    up = 375 * (P.UF + P.TRAVEL + mid) / (P.SLIDE_U + 280 + mid)      # par cote : appui avant de la coulisse sur le plateau, bras compte depuis le milieu de la cale
    add(("Coulisses : elles reposent sur le plateau, à l'avant", "Slides: they rest on the deck at the front"), up / (12.7 * 40) < 3, (f"{up / (12.7 * 40):.1f} MPa sur le bois sous 75 kg ; la joue de 3 mm passe derrière avec 2 mm de jeu", f"{up / (12.7 * 40):.1f} MPa on the wood under 75 kg; the 3 mm cheek runs behind with 2 mm of clearance"), "FP3.6")
    push, a_empty = P.STRUT_F * 1.25, a["m"]
    arm, d, D = P.GAP + P.LIN / 2, P.HUB_BORE, P.HUB_D - 0.5
    sl, sr = Fa * arm / (np.pi * (D ** 4 - d ** 4) / D / 32), (Fa + push) * arm / (np.pi * (P.HUB_R - 0.5) ** 3 / 32)
    pr = (Fa + push) / (P.HUB_R * P.LIN)
    add(("Moyeux imprimés : même charge, vérin compris", "Printed hubs: same load, strut included"), max(sl, sr) < 8 and pr < 10, (f"{max(sl, sr):.1f} MPa dans le PETG, qui tient au moins 25 entre couches ; {pr:.1f} MPa sur la joue", f"{max(sl, sr):.1f} MPa in the PETG, which holds at least 25 between layers; {pr:.1f} MPa on the lining"), "FP3.6")
    # bois de la joue autour du disque : arrachement vers le bord du haut, dans la direction de la poussee, a tous les angles
    tear = 0
    for a in range(0, 181, 5):
        w = radians(a)
        b0 = np.array([P.STRUT_B[0] * cos(w) + P.STRUT_B[1] * sin(w), -P.STRUT_B[0] * sin(w) + P.STRUT_B[1] * cos(w)]) - np.array(P.STRUT_A)
        f = push * b0 / np.linalg.norm(b0) - np.array([0, a_empty * G / 2])
        e = f / np.linalg.norm(f)
        if e[1] <= 0:
            continue
        cut = sum((45 - s * P.HUB_R / 2 * e[0]) / e[1] for s in (1, -1))     # longueur des deux traits, des bords du disque au chant du haut
        tear = max(tear, np.linalg.norm(f) / (cut * P.LIN))
    add(("Joue droite : le bois tient autour du disque", "Right lining: the wood around the disc holds"), tear < 1.5, (f"{tear:.1f} MPa en cisaillement, vérin compris ; le contreplaqué en tient au moins 3", f"{tear:.1f} MPa in shear, strut included; the plywood holds at least 3"), "FP3.6")
    add(("Coulisses du commerce : limite d'appui", "Off-the-shelf slides: load limit"), True, ("35 à 45 kg par paire selon le modèle : ne pas s'appuyer de tout son poids", "35 to 45 kg per pair depending on the model: do not lean with your full weight"), "FP3.6", info=True)

    # 7. debit
    n18, n10 = len(nesting.nest(18.0)), len(nesting.nest(10.0))
    add(("Panneaux 2500 × 1220 nécessaires", "2500 × 1220 sheets needed"), n18 <= 2 and n10 <= 2, (f"{n18} en 18 mm, {n10} en 10 mm", f"{n18} of 18 mm, {n10} of 10 mm"), "FC3.4")
    tot = sum(P.mass(p) for p in P.PARTS.values() if not p["equip"])
    add(("Prototype complet, à vide", "Complete prototype, empty"), True, (f"≈ {tot:.0f} kg", f"≈ {tot:.0f} kg"), "", info=True)
    allb = np.array([PL[n].bounding_box() for n in PL])
    cl = np.array([A[n].bounding_box() for n in A if GRP[n] != "broche" and not n.startswith(("noeud", "aile"))])
    dims = cl[:, 3:].max(0) - cl[:, :3].min(0)
    add(("Encombrement fermé / hauteur ouverte", "Closed size / open height"), dims[0] <= 850.5 and dims[2] <= 500.5 and allb[:, 4].max() <= 1850, f"{dims[1]:.0f} × {dims[0]:.0f} × {dims[2]:.0f} mm / {allb[:, 4].max():.0f} mm", "FP2.2")
    nb = sum(r["st"] == "bad" for r in rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(f"{len(rows)} vérifications, {nb} en échec")
    return nb


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
