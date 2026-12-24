# SPDX-License-Identifier: MIT
"""Verifications du prototype en bois : trajectoires, butees, cables, verins, efforts, stabilite, debit.

Usage : python check.py            Sortie : docs/viewer/iter-0014/checks.json
"""
import json
import sys
from pathlib import Path

import manifold3d as mf
import numpy as np

import cables
import nesting
import proto_model as P

OUT = Path(__file__).resolve().parents[3] / "docs" / "viewer" / "iter-0014" / "checks.json"
G = 9.81
S = {n: P.solid(p) for n, p in P.PARTS.items()}
GRP = {n: p["g"] for n, p in P.PARTS.items()}
MODG, CABG = ("module", "tiroir", "rail", "verrou"), ("meuble", "porteD", "porteG", "plaque", "broche")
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
JOINED = [{"vis-axe", "ecrou-axe"}, {"vis-axe", "bague"}, {"vis-axe", "collerette"}, {"manche", "boule"}, {"targette", "targette-tige"}, {"verin-tube", "verin-tige"}, {"rotule-meuble", "verin-tube"}, {"rotule-borne", "verin-tige"}]
base = lambda n: n.rsplit("-", 1)[0] if n[-1] in "DG0123456789" and n not in ("targette-tige",) else n


def hits(M, tol=5.0, other_group=True):
    names, out = list(M), []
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
    for d in (0, 1, 2, 4, 7, 12, 20, 35, 55, 80, 110, 140, 170, 200, 230, 250, 262, 270):
        yield dict(theta=180, doors=d)
    for p in np.linspace(0, P.PLATE_TRAVEL, 7):
        yield dict(theta=180, doors=270, plate=p)
    for k in (0, 20, 50, 80):
        yield dict(theta=180, doors=270, plate=P.PLATE_TRAVEL, pin=k)
    for a in [180, 179, 178, 176, 173, *range(170, 9, -5), 7, 4, 2, 1, 0]:
        yield dict(theta=a, doors=270, plate=P.PLATE_TRAVEL, pin=80)
    for k in (50, 20, 0):
        yield dict(theta=0, doors=270, plate=P.PLATE_TRAVEL, pin=k)
    for s in np.linspace(0, P.TRAVEL, 11):
        yield dict(theta=0, doors=270, plate=P.PLATE_TRAVEL, s=s, bolt=18)
    yield PLAY


def main():
    # 1. geometrie
    A = pose(**CLOSED)
    h = hits(pose(theta=0), other_group=False)
    add(("Planches : aucune ne mord sur une autre", "Boards: none bites into another"), not h, (f"{sum(p['col'] == 'bois' for p in P.PARTS.values())} pièces de bois", f"{sum(p['col'] == 'bois' for p in P.PARTS.values())} wooden parts") if not h else str(h[:6]), "FC8.6")
    bad, n = [], 0
    for k in sequence():
        n += 1
        bad += [(k, x) for x in hits(pose(**k))]
    add(("Aucune collision, de la fermeture au jeu", "No collision, from closed to play"), not bad, (f"{n} positions testées", f"{n} positions tested") if not bad else str(bad[:4]), "FC8.6")

    # 2. jeu mini pendant le retournement, hors cales et axe
    skip = ("vis-axe", "ecrou-axe", "bague", "collerette", "cale", "targette", "rotule", "verin", "collier", "cloison")
    fixed = [x for x in S if GRP[x] in ("meuble", "plaque", "porteD", "porteG") and not x.startswith(skip)]
    mob = [x for x in S if GRP[x] in ("module", "tiroir", "rail") and not x.startswith(skip)]
    g = (99, "", "", 0)
    for a in (175, 160, 140, 120, 100, 80, 60, 40, 20, 5):
        M = pose(theta=a, doors=270, plate=P.PLATE_TRAVEL, pin=80)
        for x in mob:
            for y in fixed:
                if near(M[x], M[y], 12):
                    d = M[x].min_gap(M[y], 12)
                    g = min(g, (round(d, 1), x, y, a))
    add(("Jeu pendant le retournement : au moins 5 mm", "Clearance while flipping: at least 5 mm"), g[0] >= 5, (f"{g[0]} mm ({g[1]} / {g[2]}, à {g[3]}°)", f"{g[0]} mm ({g[1]} / {g[2]}, at {g[3]}°)"), "FC3.3")

    # 2 bis. etageres, appareils en place
    shelf = mf.Manifold.batch_boolean([S[x] for x in S if x.startswith(("etagere", "mini-pc", "hub", "console"))], mf.OpType.Add)
    g = (99, "", 0)
    for a in range(180, -1, -6):
        M = pose(theta=a, doors=270, plate=P.PLATE_TRAVEL, pin=80)
        for x in mob:
            g = min(g, (round(M[x].min_gap(shelf, 60), 1), x, a))
    add(("Étagères : la borne se range sans rien vider", "Shelves: the arcade stows with nothing to empty"), g[0] >= 8, (f"au plus près {g[0]} mm ({g[1]}, à {g[2]}°)", f"closest {g[0]} mm ({g[1]}, at {g[2]}°)"), "FP5.4")

    # 2 ter. cables : le faisceau calcule par cables.py, replace en 3D contre toutes les pieces
    C = json.loads(cables.OUT.read_text(encoding="utf-8"))
    ok = C["P"] == list(cables.P) and C["Q"] == list(cables.Q) == list(P.CLAMP) and C["length"] == cables.LENGTH and tuple(cables.STRUT_B) == P.STRUT_B and tuple(cables.STRUT_A) == P.STRUT_A
    ok &= P.SLOT[1] == C["P"][1] and P.SLOT[0] < C["P"][0] < P.SLOT[2] and cables.STOP_U == P.BLOCK_U
    ball = mf.Manifold.sphere(1, 16)
    touch, strut = [], 99
    for a, path in zip(C["angles"], C["paths"]):
        q = [ball.scale((7, 8.4, 8.4)).translate((-P.XG, P.AXY + v, P.AXZ + u)) for u, v in path]
        run = mf.Manifold.batch_boolean([mf.Manifold.batch_hull(q[i:i + 2]) for i in range(len(q) - 1)], mf.OpType.Add)
        M = pose(theta=a, doors=270, plate=P.PLATE_TRAVEL, pin=80)
        for x in S:
            if near(run, M[x], 60) and not x.startswith(("collier", "passe-cables")):
                if x.startswith(("verin", "rotule")):
                    strut = min(strut, run.min_gap(M[x], 99))
                elif (run ^ M[x]).volume() > 60:
                    touch.append((a, x, round((run ^ M[x]).volume())))
    add(("Câbles : rien ne les coince pendant le retournement", "Cables: nothing pinches them during the flip"), ok and not touch and strut > 15, (f"{len(C['angles'])} angles testés ; toujours à plus de {strut:.0f} mm du vérin", f"{len(C['angles'])} angles tested; always more than {strut:.0f} mm from the strut") if ok and not touch else f"{ok} {touch[:5]}", "FP2.10")
    lo = min(C["cases"], key=lambda c: c["r"])
    add(("Câbles : rayon de courbure", "Cables: bend radius"), lo["r"] >= 50, (f"{min(C['radius'])} mm au plus serré ; {lo['r']:.0f} mm avec des câbles souples et 3 cm trop longs", f"{min(C['radius'])} mm at the tightest; {lo['r']:.0f} mm with soft cables 3 cm too long"), "FP2.10")

    # 3. butees, broches, portes
    def first_hit(names_a, names_b, seq, tol=20):
        for k in seq:
            M = pose(**k)
            if any(near(M[a], M[b]) and (M[a] ^ M[b]).volume() > tol for a in names_a for b in names_b):
                return k["theta"]
        return None
    mv, fx = ["cale-mobile-D", "cale-mobile-G"], [x for x in S if x.startswith("cale-fixe")]
    r0 = first_hit(mv, fx, [dict(theta=-a) for a in np.arange(0.1, 3, 0.1)])
    r1 = first_hit(mv, fx, [dict(theta=180 + a) for a in np.arange(0.1, 3, 0.1)])
    add(("Butées : le module s'arrête seul aux deux bouts", "Stops: the module stops by itself at both ends"), r0 is not None and r1 is not None, (f"contact des cales à {abs(r0):.1f}° et {abs(r1 - 180):.1f}° près", f"blocks touch within {abs(r0):.1f}° and {abs(r1 - 180):.1f}°"), "FP2.8")
    pins, fl = ["broche-D", "broche-G"], ["flanc-D", "flanc-G"]
    p0 = first_hit(pins, fl, [dict(theta=a) for a in np.arange(0.1, 4, 0.1)])
    p1 = first_hit(pins, fl, [dict(theta=180 - a) for a in np.arange(0.1, 4, 0.1)])
    add(("Broches enfilées : le module ne bouge plus", "Pins in: the module cannot move"), p0 is not None and p1 is not None, (f"bloqué après {p0:.1f}° en borne, {180 - p1:.1f}° rangé", f"held after {p0:.1f}° upright, {180 - p1:.1f}° stowed"), "FP2.8")
    mod = [x for x in S if GRP[x] == "module"]
    doors = [x for x in S if GRP[x] in ("porteD", "porteG")]
    d0 = first_hit(mod, doors, [dict(theta=180 - a) for a in np.arange(0.2, 5, 0.2)])
    add(("Portes fermées : le module ne peut pas sortir", "Doors closed: the module cannot come out"), d0 is not None, (f"bloqué après {180 - d0:.1f}°", f"held after {180 - d0:.1f}°") if d0 is not None else "libre", "FP2.8")
    bb = lambda M, n: np.array(M[n].bounding_box())
    top = bb(A, "porte-D")[4]
    PL = pose(**PLAY)
    side = PL["porte-D"].min_gap(PL["cote-D"], 30)
    add(("Portes : façade entière, puis à plat contre les côtés", "Doors: whole front, then flat against the sides"), top >= P.H - 3 and 2 <= side <= 10, (f"haut de porte à {P.H - top:.0f} mm du dessus ; ouvertes, à {side:.0f} mm des côtés", f"door top {P.H - top:.0f} mm below the cabinet top; open, {side:.0f} mm from the sides"), "FP2.1")
    w, r = 2 * bb(PL, "porte-D")[3], P.HGX - 1.5
    add(("Portes rabattues : place nécessaire", "Doors folded back: room needed"), True, (f"largeur en jeu {w:.0f} mm ; {r - 3:.0f} mm libres de chaque côté pour les faire tourner", f"width in play {w:.0f} mm; {r - 3:.0f} mm free on each side to swing them"), "FP2.4", info=True)

    # 3 bis. montage : module tete en bas pose sur ses cales, cotes et dos rapportes ensuite
    miss = []
    for d in (60, 40, 25, 15, 8, 3, 0):
        for sx, sd in ((1, "D"), (-1, "G")):
            sides = [n for n in S if GRP[n] == "meuble" and (n.endswith("-" + sd) or sx < 0 and n in ("cloison", "collier-meuble")) and not n.startswith(("noeud", "aile", "patin"))]
            for n in sides:
                m = S[n].translate((sx * d, 0, 0))
                miss += [(n, k, d) for k in S if GRP[k] == "module" and base(k) not in ("vis-axe", "ecrou-axe") and near(m, A[k]) and (m ^ A[k]).volume() > 5]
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
    hand = lambda m, up, back, f, a: (m * G * (up * np.sin(np.radians(a)) - back * np.cos(np.radians(a))) / 1000 + 2 * f * pump(a)) / HAND

    def pump(a):                                            # travail du verin par radian, m ; la force monte de 25 % une fois rentre
        l0, l1 = P.strut_length(a - 0.5), P.strut_length(a + 0.5)
        k = 1 + 0.25 * (P.STRUT_OUT - (l0 + l1) / 2) / (P.STRUT_OUT - P.STRUT_IN)
        return k * (l1 - l0) / np.radians(1) / 1000
    for eq in (False, True):
        m, c = cg(MODG, eq, theta=0)
        off = np.hypot(c[1] - P.AXY, c[2] - P.AXZ) / 1000
        res[eq] = dict(m=m, back=P.AXZ - c[2], up=c[1] - P.AXY, F=m * G * off / HAND, E=m * G * 2 * (c[1] - P.AXY) / 1000)
    a, b = res[False], res[True]
    add(("Module droit : il tient seul contre ses cales", "Module upright: it rests on its blocks"), a["back"] > 15 and b["back"] > 15, (f"centre de gravité {a['back']:.0f} mm derrière l'axe à vide, {b['back']:.0f} mm équipé", f"centre of gravity {a['back']:.0f} mm behind the axis empty, {b['back']:.0f} mm fitted out"), "D17")
    add(("Poids du module", "Module weight"), True, (f"{a['m']:.0f} kg à vide, {b['m']:.0f} kg avec écran et enceintes", f"{a['m']:.0f} kg empty, {b['m']:.0f} kg with monitor and speakers"), "", info=True)
    ang = np.arange(0, 181, 2)
    bare, lift = (np.array([hand(b["m"], b["up"], b["back"], f, x) for x in ang]) for f in (0, P.STRUT_F))
    void = np.array([hand(a["m"], a["up"], a["back"], P.STRUT_F, x) for x in ang])
    ln = [P.strut_length(x) for x in ang]
    add(("Vérins : ils restent dans leur course", "Struts: they stay within their stroke"), P.STRUT_IN + 10 < min(ln) and max(ln) < P.STRUT_OUT - 5, (f"de {min(ln):.0f} à {max(ln):.0f} mm, pour un vérin de {P.STRUT_IN:.0f} à {P.STRUT_OUT:.0f}", f"from {min(ln):.0f} to {max(ln):.0f} mm, for a {P.STRUT_IN:.0f} to {P.STRUT_OUT:.0f} mm strut"), "FP2.6")
    add(("Effort à la casquette, avec deux vérins", "Force at the marquee, with two struts"), abs(lift).max() <= 60, (f"{abs(lift).max():.0f} N au plus ({abs(lift).max() / G:.1f} kg), au lieu de {abs(bare).max():.0f} N ({abs(bare).max() / G:.0f} kg)", f"{abs(lift).max():.0f} N at most ({abs(lift).max() / G:.1f} kgf), instead of {abs(bare).max():.0f} N ({abs(bare).max() / G:.0f} kgf)"), "FP2.6")
    add(("Avec les vérins : la borne reste où on la pose", "With struts: the arcade stays where it is put"), lift[0] < -10 and lift[-1] > 10, (f"debout, il faut {-lift[0]:.0f} N pour l'amener vers soi ; rangée, {lift[-1]:.0f} N pour la lever", f"upright, it takes {-lift[0]:.0f} N to pull it over; stowed, {lift[-1]:.0f} N to lift it"), "FP2.7")
    add(("Borne à vide : ne montez pas encore les vérins", "Empty arcade: do not fit the struts yet"), True, (f"sans écran, ils la repousseraient vers le haut avec {-void.min():.0f} N", f"without the monitor, they would push it up with {-void.min():.0f} N"), "FC1.2", info=True)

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
    sp, sa = Fp * 10 / wr, Fa * (P.GAP - 8.5 - 3 + 9) / wr      # bras : la broche traverse la cale ; l'axe est libre de l'ecrou a la bague
    pb = Fp / (12 * P.T)
    add(("Vis M12 : tiennent 75 kg au bord du pupitre", "M12 screws: hold 75 kg on the panel edge"), max(sp, sa) < 320 and pb < 12, (f"{max(sp, sa):.0f} MPa pour 640 admis (classe 8.8) ; pression sur le bois {pb:.1f} MPa", f"{max(sp, sa):.0f} MPa against 640 allowed (class 8.8); pressure on wood {pb:.1f} MPa"), "FP3.6")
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
