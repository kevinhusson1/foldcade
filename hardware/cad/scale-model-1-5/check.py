"""Verifications de la maquette imprimable (echoue avec un code non nul si un critere n'est pas tenu).

  python check.py            verifications geometriques (~1 min)
Sorties : docs/viewer/iter-0019/checks.json
"""
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from math import cos, degrees, hypot, radians, sin
from zlib import crc32

import manifold3d as mf
import numpy as np

import foldcade_model as F
from meshes import group_matrix, load

ROOT = F.HERE.parents[2]
VIEW = ROOT / "docs/viewer/iter-0019"
R = []
COLLE = 0.02                                              # mm3 : bruit numerique tolere
LIFT = F.LK["lift"]


def add(key, ok, val, ref, level=None):
    """key et val : texte commun ou couple (francais, anglais)."""
    two = lambda x: list(x) if isinstance(x, tuple) else [x, x]
    k, v = two(key), two(val)
    R.append(dict(fr=k[0], en=k[1], st=level or ("ok" if ok else "bad"), vfr=v[0], ven=v[1], ref=ref))
    print(f"[{R[-1]['st']:4s}] {k[0]} : {v[0][:600]}  ({ref})", flush=True)


def manifold(mesh):
    v, f = mesh
    return mf.Manifold(mf.Mesh(np.asarray(v, dtype=np.float32), np.asarray(f, dtype=np.uint32)))


def proto_dims():
    """Cotes du prototype en bois (iteration 0018), lues dans son modele."""
    sys.path.insert(0, str(F.HERE.parent / "wood-prototype"))
    import proto_model as P
    c = F.T["concept"]
    pt = lambda i, k: P.FLANK[i][k]
    bar = P.BAR
    return {
        "largeur": (c["W"], P.W), "hauteur": (c["H"], P.H), "profondeur": (c["D"], P.D), "axe y": (c["pivotY"], P.AXY), "axe z": (c["pivotZ"], P.AXZ),
        "peau": (c["skin"], P.SKIN_T), "creux": (c["hollow"], P.CORE), "joue": (c["lining"], P.LIN), "jeu": (c["sideGap"], P.GAP), "flanc": (c["flank"], P.T), "patin": (c["foot"], P.FOOT),
        "arriere": (c["modBack"], P.UB), "avant": (c["modFront"], P.UF), "plateau": (c["plateOff"], P.VB), "course": (c["drawerTravel"], P.TRAVEL), "plaque": (c["plateTravel"], P.PLATE_TRAVEL),
        "plaque arriere": (c["plateBack"], P.PZ0), "plaque avant": (c["plateFront"], P.PZ1), "porte bas": (c["doorY0"], P.DOOR_Y0), "fond": (c["floorIn"], P.FLOOR1),
        "flanc avant": (c["flankFront"], pt(2, 1)), "joue u0": (c["cheekU0"], pt(3, 0)), "joue v0": (c["cheekV0"], pt(3, 1)), "joue u1": (c["cheekU1"], pt(4, 0)), "joue v1": (c["cheekV1"], pt(4, 1)),
        "casquette u": (c["hoodU"], pt(5, 0)), "casquette v": (c["hoodV"], pt(5, 1)), "bandeau": (c["hoodV"] + c["hoodH"], pt(6, 1)), "dessus": (c["topU"], pt(7, 0)), "pan coupe": (c["hoodV"] + c["hoodH"] - c["topCh"], pt(8, 1)),
        "bande u": (c["stripU"], P.SKIN[0][0]), "bande v": (c["stripV"], P.SKIN[0][1]), "ecran v": (c["screenV"], P.K1[1]), "ecran long": (c["screenL"], P.SCREEN_L), "bouton": (c["knobD"], P.KNOB),
        "ecran l": (c["monitorW"], P.MON["w"]), "ecran h": (c["monitorH"], P.MON["h"]), "ecran e": (c["monitorT"], P.MON["d"]), "ecran bas": (c["monitorA"], P.MON_A), "image l": (c["imageW"], P.MON["image"][0]), "image h": (c["imageH"], P.MON["image"][1]),
        "image bas": (c["imageA"], P.MON_A + P.MON["bas"]), "vesa": (c["vesaA"], P.MON_A + P.MON["vesa"]), "traverse": (c["barA"], bar[0]), "traverse h": (c["barH"], bar[1]),
        "etagere basse": (c["shelfLow"], P.SHELF_TOP[0]), "etagere haute": (c["shelfHigh"], P.SHELF_TOP[1]), "etagere p": (c["shelfDepth"], P.SHELF_D),
        "verin borne u": (c["strutBu"], P.STRUT_B[0]), "verin borne v": (c["strutBv"], P.STRUT_B[1]), "verin meuble u": (c["strutAu"], P.STRUT_A[0]), "verin meuble v": (c["strutAv"], P.STRUT_A[1]),
        "canal u": (c["canalU"], P.CU), "canal r": (c["canalR"], P.CR), "canal haut": (c["canalTop"], P.CTOP), "canal l": (c["canalW"], 2 * P.CW2)}


# ------------------------------------------------------------------ ce que l'on voit
HIDDEN = ("verin", "loquet")                              # "loquet" : sans son bouton
HUBS = ("moyeu", "disque-axe")                            # de la couleur de la borne ; le vrai meuble a un joint brosse dans la fente
EYES = {"adulte de face": (0, 330, 180), "adulte, un pas en arrière": (60, 330, 380), "enfant": (-50, 220, 180), "assis": (100, 230, 360), "de côté, à droite": (300, 300, 40), "de côté, à gauche": (-300, 300, 40),
        "au-dessus, à droite": (120, 340, 20), "au-dessus, à gauche": (-120, 340, 20), "assis tout près": (0, 250, 120), "très bas, de face": (40, 60, 400)}


def seen(args):
    """Points de la mecanique visibles depuis un oeil : lancer de rayons contre toutes les pieces."""
    k, eye = args
    ms = load()
    Tt, names = [], list(ms)
    for n in names:
        v, f = ms[n]["asm"]
        m = group_matrix(F.CATALOG[n][1], **k)
        Tt.append((v @ m[:3, :3].T + m[:3, 3])[f])
    lo, hi = np.array([t.min((0, 1)) for t in Tt]) - 0.01, np.array([t.max((0, 1)) for t in Tt]) + 0.01
    tri = [(t[:, 0], t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]) for t in Tt]

    def blocked(q, D):
        with np.errstate(divide="ignore", invalid="ignore"):
            a, b = (lo - q) / D, (hi - q) / D
        box = (np.minimum(a, b).max(1) <= np.maximum(a, b).min(1)) & (np.maximum(a, b).min(1) > 0) & (np.minimum(a, b).max(1) < 1)
        for i in np.flatnonzero(box):                      # on n'examine que les pieces dont la boite est traversee
            v0, e1, e2 = tri[i]
            h = np.cross(D, e2)
            det = (e1 * h).sum(1)
            with np.errstate(divide="ignore", invalid="ignore"):
                f = 1 / det
                w = q - v0
                u = f * (w * h).sum(1)
                kk = np.cross(w, e1)
                v, d = f * (kk @ D), f * (e2 * kk).sum(1)
            if ((np.abs(det) > 1e-9) & (u >= 0) & (v >= 0) & (u + v <= 1) & (d > 1e-6) & (d < 1)).any():
                return True
        return False

    out, tot, per = {}, 0, 200
    for n, t in zip(names, Tt):
        if not n.startswith(HIDDEN + HUBS):
            continue
        nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        ar = np.linalg.norm(nn, axis=1)
        rng = np.random.default_rng(crc32(n.encode()))
        i = rng.choice(len(t), per, p=ar / ar.sum())
        r = rng.random((per, 2))
        r = np.where(r.sum(1, keepdims=True) > 1, 1 - r, r)
        tot += per
        for q in t[i, 0] + r[:, :1] * (t[i, 1] - t[i, 0]) + r[:, 1:] * (t[i, 2] - t[i, 0]) + nn[i] / ar[i, None] * 0.01:
            if not blocked(q, np.array(eye, float) - q + 1e-9):
                out[n] = out.get(n, 0) + 1
    return out, tot


class World:
    """La maquette assemblee : une instance par processus."""

    def __init__(self):
        self.ms = load()
        self.M = {n: manifold(d["asm"]) for n, d in self.ms.items()}
        self.grp = {n: F.CATALOG[n][1] for n in self.M}
        self.arms = self.M["loquet"]                      # les lames du loquet (deformees) sont controlees a part
        self.M["loquet"] = self.arms ^ mf.Manifold.cube((7.2, 400, 400)).translate((-3.6, -200, -200))
        # languette du tiroir (partie deformee) separee du reste des flancs
        self.nubs, self.slim = {}, {}
        for n, sx in (("flanc-module-D", 1), ("corps", -1)):
            a, b = sorted((sx * (F.BUMP_TIP - 0.1), sx * (F.WM + 0.1)))
            self.nubs[sx] = self.M[n] ^ mf.Manifold.cube((b - a, F.TV1 - F.TV0 + 0.1, F.NUB1 - F.NUB0 + 0.1)).translate((a, F.TV0 - 0.05, F.NUB0 - 0.05))
            self.slim[n] = self.M[n] - mf.Manifold.cube((b - a, F.TV1 - F.TV0 + 0.2, F.NUB1 + 0.3 - F.M["tongue_u0"])).translate((a, F.TV0 - 0.1, F.M["tongue_u0"]))

    def pose(self, **k):
        mt = {g: group_matrix(g, **k)[:3, :4] for g in set(self.grp.values())}
        return {n: m.transform(mt[self.grp[n]]) for n, m in self.M.items()}

    def nub_at(self, sx, theta, push):
        return self.nubs[sx].translate((sx * push, 0, 0)).transform(group_matrix("module", theta=theta)[:3, :4])

    def overlaps(self, P, skip=(), same_group=False):
        names = list(P)
        bb = {n: P[n].bounding_box() for n in names}
        out = []
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                if (not same_group and self.grp[a] == self.grp[b]) or (a, b) in skip or (b, a) in skip:
                    continue
                A, B = bb[a], bb[b]
                if any(A[k] > B[k + 3] or B[k] > A[k + 3] for k in range(3)):
                    continue
                v = (P[a] ^ P[b]).volume()
                if v > COLLE:
                    out.append((a, b, round(v, 2)))
        return out


world = lru_cache(World)
FLEX = {("tiroir", "flanc-module-D"), ("tiroir", "corps")}      # couples a traiter a part : came et bosse du tiroir


def sequence():
    P = F.PLATE_TRAVEL
    for d in (0, 1, 2, 3, 4, 5, 7, 10, 20, 35, 50, 70, 90, 110, 135, 160, 180, 200, 220, 240, 255, 265, 270):
        yield dict(theta=180, doors=d)
    for p in np.linspace(0, P, 9):
        yield dict(theta=180, doors=270, plate=p)
    for t in list(range(180, 0, -4)) + [6, 4, 3, 2, 1, 0]:
        yield dict(theta=t, doors=270, plate=P)
    for s in np.linspace(0, F.TRAVEL, 23):
        yield dict(theta=0, s=s, doors=270, plate=P, lift=0.0 if s in (0, F.TRAVEL) else LIFT)
    for d in (270, 230, 180, 130, 90, 50, 20, 10, 5, 3, 2, 1, 0):          # borne droite, pupitre rentre : on peut aussi refermer
        yield dict(theta=0, doors=d)


def collide(k):
    """Contacts non voulus et clics de porte dans une position."""
    W, hits, clicks = world(), [], []
    for o in W.overlaps(W.pose(**k), skip=FLEX):
        if "gache-portes" in o[:2] and {"porte-D", "porte-G"} & set(o[:2]):
            clicks.append((round(k.get("doors", 0)), o[2]))          # clic voulu
        else:
            hits.append(({a: round(float(b), 1) for a, b in k.items()}, o))
    s = k.get("s", 0.0)
    dr = W.M["tiroir"].transform(group_matrix("tiroir", theta=k["theta"], s=s)[:3, :4])
    for nm, sx in (("flanc-module-D", 1), ("corps", -1)):
        v = (W.slim[nm].transform(group_matrix("module", theta=k["theta"])[:3, :4]) ^ dr).volume()
        if v > COLLE:
            hits.append((k, ("tiroir", nm + " (hors languette)", round(v, 2))))
        nb = W.nub_at(sx, k["theta"], F.tongue_push(s))
        if (nb ^ dr).volume() > 0.3:
            hits.append((k, ("tiroir", "languette", round((nb ^ dr).volume(), 2))))
        for c in ("cote-D", "cote-G"):
            if (nb ^ W.M[c]).volume() > COLLE:
                hits.append((k, ("ergot", c)))
    return hits, clicks


def overhang(nme):
    """Couche par couche : ilots sans appui (interdits) et largeur des ponts, dans l'orientation d'impression."""
    d = world().ms[nme]
    m, flot = manifold(d["prt"]), []
    h, top = 0.2, float(d["prt"][0][:, 2].max())
    prev, wide = m.slice(0.1), 0.0
    for k in range(1, int(top / h)):
        cur = m.slice(k * h + 0.1)
        if cur.is_empty():
            break
        free = cur - prev.offset(0.35, mf.JoinType.Round)
        if free.area() > 0.5:
            for isl in cur.decompose():
                if isl.area() > 0.05 and (isl ^ prev.offset(0.2, mf.JoinType.Round)).area() < 0.02:
                    flot.append((nme, round(k * h, 1)))
            r = 0.0
            while r < 8 and not free.offset(-(r + 0.25), mf.JoinType.Miter).is_empty():
                r += 0.25
            wide = max(wide, 2 * r + 0.7)
        prev = cur
    return nme, wide, flot


def main():
    t0 = time.time()
    # 1. table de parametres = prototype en bois (iteration 0018)
    pairs = proto_dims()
    diff = {k: v for k, v in pairs.items() if abs(v[0] - v[1]) > 1e-6}
    add(("Mêmes cotes que le prototype en bois (0018)", "Same dimensions as the wooden prototype (0018)"), not diff, (f"{len(pairs)} cotes", f"{len(pairs)} dimensions") if not diff else str(diff), "FC9.6")

    ms = load()
    print(f"  maillages : {time.time() - t0:.0f} s")
    ex = ProcessPoolExecutor(6)
    seq = ex.map(collide, list(sequence()), chunksize=5)
    print_ok = ex.map(overhang, sorted(ms, key=lambda n: n != "corps"), chunksize=1)
    looks = {e: ex.submit(seen, (dict(theta=0, s=F.TRAVEL, plate=F.PLATE_TRAVEL, doors=270), p)) for e, p in EYES.items()}
    flips = {(t, e): ex.submit(seen, (dict(theta=t, plate=F.PLATE_TRAVEL, doors=270), EYES[e])) for t in (30, 60, 90, 120, 150) for e in ("adulte de face", "de côté, à droite", "de côté, à gauche")}
    # 2. pieces
    bad, big = [], []
    for n, d in ms.items():
        m = manifold(d["asm"])
        if m.status() != mf.Error.NoError or m.is_empty() or not d["valid"] or d["solids"] != 1 or len(m.decompose()) != 1:
            bad.append(n)
        if abs(m.volume() - d["vol"]) > 0.02 * d["vol"]:
            bad.append(n + " (volume)")
        sx, sy, sz = np.ptp(d["prt"][0], axis=0)
        if max(sx, sy) > 220 or sz > 250:
            big.append(n)
    add(("Pièces étanches, d'un seul bloc", "Watertight, single-body parts"), not bad, (f"{len(ms)} pièces", f"{len(ms)} parts") if not bad else ", ".join(bad), "FC9.7")
    add(("Chaque pièce tient sur 220 × 220 × 250 mm (A1 : 256 mm)", "Every part fits 220 × 220 × 250 mm (A1: 256 mm)"), not big, ("toutes", "all") if not big else ", ".join(big), "FC9.3")
    W = world()
    M, grp, arms, slim, pose, overlaps, nub_at = W.M, W.grp, W.arms, W.slim, W.pose, W.overlaps, W.nub_at

    # 3. assemblage statique : interferences entre pieces fixes entre elles (ajustements serres voulus)
    want = {frozenset(("dos-module", "corps"))}           # nervures d'ecrasement du dos amovible
    st = [o for o in overlaps(pose(theta=0), same_group=True) + overlaps(pose(theta=180), same_group=True) if frozenset(o[:2]) not in want]
    add(("Assemblage sans interférence", "Assembly without interference"), not st, ("aucune, borne droite et borne rangée", "none, arcade upright and stowed") if not st else str(st), "FC8.6")

    # 4. sequence complete
    seq = list(seq)
    hits, clicks, n = [x for h, _ in seq for x in h], [x for _, c in seq for x in c], len(seq)
    add(("Aucune collision sur toute la séquence", "No collision over the whole sequence"), not hits, (f"{n} positions testées", f"{n} positions tested") if not hits else f"{len(hits)} : {hits[:8]}", "FC8.6")
    shut = max((c[0] for c in clicks), default=0)
    add(("Portes : elles se clipsent sur la gâche, sans rien au dos", "Doors: they click on the keeper, nothing on their backs"), 0 < shut <= 8 and not [c for c in clicks if c[0] == 0],
        (f"clic à {shut}° de la fermeture, libre une fois fermée", f"click {shut}° before shut, free once shut"), "FP2.8")

    # 5. jeux mini entre groupes mobiles
    def gap(a, b, P, L=6.0):
        return P[a].min_gap(P[b], L)

    mins = {}
    for t in range(174, 5, -6):                            # aux deux bouts, la borne repose sur ses butees
        P = pose(theta=t, doors=270)
        for a, b in (("plateau", "dos-meuble"), ("corps", "dos-meuble"), ("corps", "fond-couvercle"), ("flanc-module-D", "cote-D"), ("corps", "cote-G"), ("commandes-J1", "dos-meuble"), ("verin-tige", "cote-D"), ("verin-tube", "peau-D")):
            g = gap(a, b, P)
            if g < mins.get((a, b), (99, 0))[0]:
                mins[(a, b)] = (round(g, 2), t)
    P = pose(theta=0, plate=20, doors=270)
    mins[("plaque", "socle")] = (round(gap("plaque", "socle", P), 2), 0)
    print("  jeux mini :", ", ".join(f"{a}/{b} {v[0]} ({v[1]}°)" for (a, b), v in mins.items()))
    axle = {"cote-D", "cote-G"}
    worst = min(v[0] for (a, b), v in mins.items())
    add(("Jeu mini entre pièces mobiles", "Smallest gap between moving parts"), worst >= 0.25, f"{worst} mm", "FC9.6")

    # 5 bis. etageres : la borne passe devant sans rien toucher, appareils en place
    fixed = [n for n in M if n.startswith(("etagere", "mini-pc", "console", "hub", "manette"))]
    near = (99.0, 0, "", "")
    solid = mf.Manifold.batch_boolean([M[n] for n in fixed], mf.OpType.Add)
    for t in range(180, -1, -4):
        P = pose(theta=t, doors=270)
        for a in M:
            if grp[a] in ("module", "tiroir"):
                g = P[a].min_gap(solid, 12.0)
                if g < near[0]:
                    near = (g, t, a, "")
    add(("Étagères : la borne se range sans rien vider", "Shelves: the arcade stows with nothing to empty"), near[0] >= 1.0,
        (f"au plus près {near[0]:.1f} mm ({near[0] / F.S:.0f} mm réels), à {near[1]}° ({near[2]})", f"closest {near[0]:.1f} mm ({near[0] / F.S:.0f} mm real), at {near[1]}°"), "FP5.4")
    y0, y1 = (c / F.S for c in F.SHELF_Y)
    room = min(y1 - F.SHELF_T / F.S - y0, 665 - y1)
    add(("Étagères : place pour un mini-PC et une console", "Shelves: room for a mini PC and a console"), room >= 130,
        (f"2 niveaux de {F.T['concept']['shelfDepth']} mm de profondeur, {y1 - F.SHELF_T / F.S - y0:.0f} et {665 - y1:.0f} mm de haut", f"2 levels, {F.T['concept']['shelfDepth']} mm deep, {y1 - F.SHELF_T / F.S - y0:.0f} and {665 - y1:.0f} mm high"), "FP5.4")

    # 5 ter. ecran : il tient entre les flancs, et le cadre ne mord pas sur l'image
    side = F.WF - F.MON_W / 2
    add(("Écran de 32 pouces : il passe entre les flancs", "32-inch monitor: fits between the flanks"), side / F.S >= 3 and 2 * F.WF / F.S >= 718,
        (f"{side / F.S:.0f} mm réels de chaque côté ; écrans jusqu'à 718 mm de large", f"{side / F.S:.0f} mm real on each side; monitors up to 718 mm wide"), "FP1.4")

    # 6. verrouillages : on veut des collisions la ou le mouvement doit etre interdit
    def nub_blocks(theta, push):
        return min((nub_at(sx, theta, push) ^ M[c]).volume() for sx, c in ((1, "cote-D"), (-1, "cote-G")))

    b = nub_blocks(3.0, F.tongue_push(20))
    add(("Pupitre sorti : la borne est bloquée des deux côtés", "Panel out: the arcade is locked on both sides"), b > 0.3, ("deux verrous cachés en prise, sans ressort", "two hidden bolts engaged, no spring"), "FP2.9")
    out = [t for t in range(8, 181, 4) if nub_blocks(t, F.LAND - F.BUMP_TIP) <= COLLE]
    add(("Pupitre bloqué tant que la borne n'est pas droite", "Panel locked until the arcade is upright"), not out, ("bloqué de 8° à 180°", "locked from 8° to 180°") if not out else str(out), "FP2.9")
    keep = []
    for s, top in ((1.2, "dessus-commandes"), (F.TRAVEL - 1.2, "dessus-bois")):
        for lift, hold in ((0.0, True), (LIFT, False)):
            P = pose(theta=0, s=s, lift=lift)
            keep.append(((P["loquet"] ^ P[top]).volume() > 0.05) == hold)
    add(("Bouton orange : il libère le pupitre, rentré comme sorti", "Orange knob: frees the panel, both in and out"), all(keep), ("pêne en prise aux deux bouts, libre bouton levé", "bolt engaged at both ends, free with the knob up") if all(keep) else str(keep), "FP2.9")
    stop = []
    for t in (-1.5, 181.5):
        P = pose(theta=t)
        stop.append(sum((P[a] ^ P["dos-meuble"]).volume() for a in ("plateau", "corps", "flanc-module-D")))
    add(("Butées aux deux bouts, sur le dos du meuble", "End stops at both ends, on the cabinet back"), min(stop) > 0.5, ("traverse à 0°, tampons à 180°", "rail at 0°, pads at 180°") if min(stop) > 0.5 else str(stop), "FC9.4")
    first = next((180 - t for t in range(179, 100, -1) for Q in [pose(theta=t, doors=0)]
                  if sum((Q[a] ^ Q[b]).volume() for a in M if grp[a] == "module" for b in M if grp[b] in ("porteD", "porteG")) > 0.05), None)
    add(("Portes fermées : le module rangé ne sort pas", "Doors closed: the stowed module stays in"), first is not None and first < 15, (f"bloqué après {first}°", f"blocked after {first}°"), "FP2.8")

    # 6 bis. portes : facade complete, et rabattues le long des cotes en jeu
    P, H9 = pose(theta=180), pose(theta=0, doors=270)
    bb = lambda q, *n: np.array([q[i].bounding_box() for i in n])
    dr, sd = bb(P, "porte-D", "porte-G"), bb(P, "peau-D", "peau-G", "plateau")
    add(("Portes : toute la hauteur et toute la largeur", "Doors: full height and full width"), abs(dr[:, 4].max() - sd[:, 4].max()) < 0.5 and dr[:, 3].max() >= sd[:, 3].max() - 0.5,
        (f"haut de porte au niveau du dessus ({dr[:, 4].max():.0f} mm)", f"door top level with the cabinet top ({dr[:, 4].max():.0f} mm)"), "FP2.1")
    g = min(gap("porte-D", "peau-D", H9), gap("porte-G", "peau-G", H9))
    add(("Portes ouvertes : à plat contre les côtés", "Doors open: flat against the sides"), 0.2 <= g <= 0.6, (f"270°, à {g:.1f} mm des côtés ; largeur en jeu {2 * bb(H9, 'porte-D')[0, 3]:.0f} mm", f"270°, {g:.1f} mm from the sides; width in play {2 * bb(H9, 'porte-D')[0, 3]:.0f} mm"), "FP2.4")

    # 7. plaque, verin, cables
    P0, P1 = pose(theta=0, plate=0), pose(theta=0, plate=F.PLATE_TRAVEL + 0.6)
    nose = F.PZ1 + F.PLATE_TRAVEL
    drawer = F.AX_Z + F.UF + F.TRAVEL
    hold = min((P1["plaque"] ^ P1[f"patin-{c}"]).volume() for c in "DG")
    add(("Plaque : cachée, puis sous le pupitre, avec une butée", "Floor plate: hidden, then under the panel, with a stop"), P0["plaque"].bounding_box()[5] < 0 and hold > 0.1 and nose > drawer,
        (f"course {F.PLATE_TRAVEL:.0f} mm, {nose - drawer:.0f} mm devant le pupitre", f"{F.PLATE_TRAVEL:.0f} mm travel, {nose - drawer:.0f} mm ahead of the panel"), "D21")
    top, inside = -99.0, 99.0
    for t in range(0, 181, 3):
        P = pose(theta=t)
        top = max(top, max(P[n].bounding_box()[4] for n in ("verin-tige", "verin-tube", "disque-axe")) - F.AX_Y)
        inside = min(inside, F.TUBE_L + F.ROD_L - F.strut_length(t))
    ln = [F.strut_length(t) for t in range(0, 181, 3)]
    add(("Vérin factice : il coulisse sans sortir du côté", "Dummy strut: slides without leaving the side"), top <= F.VE - 0.9 - 0.25 and inside >= 12 and min(ln) - F.TUBE_L > F.EYE_R + 0.3 and min(ln) - F.ROD_L > 3.6,
        (f"course {max(ln) - min(ln):.0f} mm ; il reste {F.VE - top:.1f} mm sous le bord du meuble", f"{max(ln) - min(ln):.0f} mm travel; stays {F.VE - top:.1f} mm below the cabinet edge"), "D58")
    bad = cable_path(pose)
    add(("Câbles : un fil de 1,5 mm passe de l'écran à l'étagère", "Cables: a 1.5 mm wire runs from the screen to the shelf"), not bad, ("canal, moyeu creux, creux du côté, sortie ; à 0°, 90° et 180°", "channel, hollow hub, side hollow, outlet; at 0°, 90° and 180°") if not bad else str(bad[:6]), "D45")

    # 7 bis. ce que l'on voit
    vis = {e: q.result() for e, q in looks.items()} | {(t, e): q.result() for (t, e), q in flips.items()}
    see = {e: {n: k for n, k in v[0].items() if n.startswith(HIDDEN)} for e, v in vis.items()}
    see = {e: v for e, v in see.items() if v}
    npt = next(iter(vis.values()))[1]
    hub = max(sum(k for n, k in v[0].items() if n.startswith(HUBS)) for v in vis.values())
    add(("Ni vérin ni loquet visibles, borne ouverte ou en rotation", "No strut or latch in sight, arcade open or flipping"), not see, (f"{npt} points regardés depuis {len(EYES)} places, puis à 5 angles", f"{npt} points viewed from {len(EYES)} places, then at 5 angles") if not see else str(see), "D45")
    add(("Moyeux : presque invisibles dans la fente de 1 mm", "Hubs: almost invisible in the 1 mm gap"), hub <= 0.02 * npt / 2, (f"au pire {hub} point{'s' if hub > 1 else ''} sur {2 * npt // 5}, de la couleur de la borne", f"worst case {hub} point{'s' if hub > 1 else ''} out of {2 * npt // 5}, same colour as the arcade"), "D45")

    # 8. souplesse des lames (PLA : rester sous 1 % de deformation)
    E = 2800
    cant = lambda b, t, L, d: (E * b * t ** 3 * d / (4 * L ** 3), 150 * t * d / L ** 2)
    k = F.KEEPER
    sp = {"verrou|hidden bolt": cant(F.TV1 - F.TV0, F.M["tongue_t"], F.NUB0 - F.M["tongue_u0"], F.LAND - F.BUMP_TIP),
          "loquet|latch": cant(F.LK["n1"] - F.LK["n0"], F.M["blade_t"], F.LK["arm"] - 3.6, LIFT),
          "gâche|keeper": cant(3.4, k["t"], sum(k["x"]) / 2 - 3, k["tip"] - F.DOOR_Y0)}
    add(("Lames flexibles : déformation du PLA ≤ 1 %", "Flexures: PLA strain ≤ 1%"), all(v[1] <= 1 for v in sp.values()),
        tuple(" · ".join(f"{k.split('|')[i]} {v[1]:.2f} % ({v[0]:.1f} N)" for k, v in sp.items()) for i in (0, 1)), "FC9.4")

    # 8 bis. chaque lame a la place de bouger jusqu'au bout de sa course
    fx = []
    P = pose(theta=0, plate=20)
    for sx in (-1, 1):                                    # gache : le bout descend de 0,7 mm sans toucher la plaque ni le socle
        a, b = sorted((sx * 4.0, sx * 23.0))
        tip = (M["gache-portes"] ^ mf.Manifold.cube((b - a, 20, 20)).translate((a, 0, -15))).translate((0, -0.7, 0))
        fx += [("gâche", o) for o in ("plaque", "socle") if (tip ^ P[o]).volume() > COLLE]
    lift = arms.transform(group_matrix("verrou", theta=0, lift=LIFT)[:3, :4]) ^ mf.Manifold.cube((22, 600, 600)).translate((-11, -100, -300))      # le milieu des lames, leve
    fx += [("loquet", o) for o in ("corps", "ecran", "cadre-ecran") if (lift ^ P[o]).volume() > COLLE]
    add(("Lames flexibles : course libre", "Flexures: free travel"), not fx, ("toutes", "all") if not fx else str(fx), "FC9.4")

    # 9. surplombs dans l'orientation d'impression
    print_ok = list(print_ok)
    over, flot = [(round(w, 1), n) for n, w, _ in print_ok if w > 1.5], [x for _, _, f in print_ok for x in f]
    over.sort(reverse=True)
    print("  ponts (mm) :", over)
    add(("Impression sans support : aucun îlot flottant", "No supports: no floating island"), not flot, (f"pont le plus large ≈ {over[0][0]} mm", f"widest bridge ≈ {over[0][0]} mm") if not flot else str(flot[:6]), "FC9.7")
    add(("Ponts courts (≤ 10 mm)", "Short bridges (≤ 10 mm)"), over[0][0] <= 10, ", ".join(f"{n} {w}" for w, n in over[:4]), "FC9.7")

    ex.shutdown()

    # 10. masses et equilibre (PLA 1,24 ; remplissage approche par 0,8)
    def cg(names):
        m = np.array([ms[n]["vol"] * 1.24e-3 * 0.8 for n in names])
        c = np.array([mesh_cg(ms[n]["asm"]) for n in names])
        return m.sum(), (m[:, None] * c).sum(0) / m.sum()

    mod = [n for n in M if grp[n] == "module"]
    dr = [n for n in M if grp[n] == "tiroir"]
    mm, cm = cg(mod)
    md, cd = cg(dr)
    u0 = (mm * cm[2] + md * cd[2]) / (mm + md)
    u1 = (mm * cm[2] + md * (cd[2] + F.TRAVEL)) / (mm + md)
    vv = (mm * cm[1] + md * cd[1]) / (mm + md)
    add(("Module droit : il tient seul contre sa butée", "Upright module: rests on its stop by itself"), u0 < 0, (f"≈ {mm + md:.0f} g ; centre de gravité {-u0:.0f} mm derrière l'axe", f"≈ {mm + md:.0f} g; centre of gravity {-u0:.0f} mm behind the axis"), "D17")

    # 10 bis. la maquette ne bascule pas seule pendant la manoeuvre (sans lest, plaque ignoree)
    front = ms["patin-D"]["asm"][0][:, 2].max()
    names = [n for n in ms if n != "plaque"]
    mass = {n: ms[n]["vol"] * 1.24e-3 * 0.8 for n in names}
    pts = {n: np.append(mesh_cg(ms[n]["asm"]), 1.0) for n in names}

    def margin(**k):
        mt = {g: group_matrix(g, **k) for g in set(grp.values())}
        return front - sum(mass[n] * (mt[grp[n]] @ pts[n])[2] for n in names) / sum(mass.values())
    lo = min((margin(theta=t, doors=270), t) for t in range(180, -1, -5))
    add(("Maquette posée : elle ne bascule pas seule", "Standing model: does not tip by itself"), lo[0] > 5 and margin(theta=0, s=F.TRAVEL, doors=270) > 5,
        (f"≈ {sum(mass.values()):.0f} g ; au pire {lo[0]:.0f} mm de marge devant, à {lo[1]}°, sans lest", f"≈ {sum(mass.values()):.0f} g; worst case {lo[0]:.0f} mm of front margin, at {lo[1]}°, no ballast"), "FC9.9")
    # effort a la casquette, sans frottement : il dit si la maquette retient sa position ou retombe
    arm = max(abs((mm + md) * 9.81e-3 * (vv * sin(radians(t)) + u0 * cos(radians(t)))) for t in range(0, 181, 3)) / hypot(F.UMQ, F.VTOP)
    print(f"  effort a la casquette : {arm:.2f} N")

    # 11. ordre de montage : chaque piece entre par un trajet droit, sans traverser celles deja posees
    shut, wide = ({n: manifold(ms[n]["asm"]).transform(group_matrix(grp[n], theta=0, doors=d)[:3, :4]) for n in ms} for d in (0, 270))
    miss = assembly_paths(shut, wide, COLLE)
    add(("Montage : chaque pièce entre sans forcer", "Assembly: every part goes in without force"), not miss,
        ("13 étapes, dans l'ordre de la notice", "13 steps, in the order of the guide") if not miss else str(miss[:8]), "FC9.7")

    H = F.AX_Y + F.VTOP
    add(("Maquette : fermée / ouverte", "Scale model: closed / open"), True, f"{F.HC:.0f} × {2 * F.WO:.0f} × {F.C['D']:.0f} mm / {H:.0f} mm", "FP2.2", "info")
    add(("Équivalent réel", "Real-size equivalent"), F.HC / F.S <= 1100 and 2 * F.WO / F.S <= 850 and H / F.S <= 1850,
        f"{F.HC / F.S:.0f} × {2 * F.WO / F.S:.0f} × {F.C['D'] / F.S:.0f} mm / {H / F.S:.0f} mm", "FP2.3")
    VIEW.mkdir(parents=True, exist_ok=True)
    (VIEW / "checks.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    nb = sum(r["st"] == "bad" for r in R)
    print(f"{len(R)} vérifications, {nb} en échec, {time.time() - t0:.0f} s")
    return 1 if nb else 0


def cable_path(pose, r=0.75):
    """Fait passer une bille de 1,5 mm de l'ecran a l'etagere ; renvoie les points ou elle touche une piece."""
    cu, cr = F.C["canalU"], F.C["canalR"]
    xc, xh = -(F.WF + F.CANAL_T / 2), -(F.WL + F.WK) / 2
    mod = [(xc, v, cu) for v in np.linspace(F.C["canalTop"] - 1, cr, 6)]
    mod += [(xc, cr + cr * sin(radians(a)), cu + cr + cr * cos(radians(a))) for a in range(180, 271, 10)]
    mod += [(xc, 0, u) for u in (-8, -6, -4, -2, 0)] + [(x, 0, 0) for x in np.linspace(xc, xh, 6)]
    c, bad = F.CLAMP, []
    for t in (0, 90, 180):
        P = pose(theta=t)
        m = group_matrix("module", theta=t)
        pts = [("borne", (m @ np.array([*q, 1.0]))[:3]) for q in mod]
        fix = [(xh, F.AX_Y + c[1] * k, F.AX_Z + c[0] * k) for k in np.linspace(0, 1, 14)] + [(xh, F.AX_Y + c[1] - 2 * k, F.AX_Z + c[0] - 6 * k) for k in (0.25, 0.5, 0.75, 1)]
        yo = F.AX_Y + (F.OUTLET[2] + F.OUTLET[3]) / 2
        fix += [(xh, yo, F.AX_Z + z) for z in np.linspace(-14, -23, 5)] + [(x, yo, F.AX_Z - 23) for x in np.linspace(xh, -F.WI + 3, 5)]
        pts += [("meuble", q) for q in fix]
        for i, (w, q) in enumerate(pts):
            ball = mf.Manifold.sphere(r, 16).translate(tuple(float(z) for z in q))
            bad += [(t, w, i, n) for n in P if (ball ^ P[n]).volume() > 0.01]
    return bad


def assembly_paths(M, wide, tol):
    """Rejoue le montage (repere meuble, borne droite) ; portes fermees a la pose, puis ouvertes. Renvoie les contacts non voulus."""
    out = lambda n: tuple(-c for c in n)
    scr, mar, btn, top = out(F._sn), out(F._mn), F._bn, F._on          # normales de l'ecran, du bandeau, des boutons, des commandes
    X, x, Y, y, Z, z = (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)
    d, nn = np.array((0, F._SD[1], F._SD[0])), np.array((0, F._SN[1], F._SN[0]))
    ends = lambda v, dist: [np.array(v, float) * dist, np.zeros(3)]
    # le loquet arrive par l'arriere, passe au-dessus du plancher, descend derriere la bande, puis avance dans la fente
    hook = [nn * 9 + d * 12 + np.array((0, 0, -50.0)), nn * 9 + d * 12, nn * 9 + d * 5.5, nn * 4 + d * 5, nn * 4, np.zeros(3)]
    lift = d * LIFT
    module = ("corps", "flanc-module-D", "plateau", "loquet", "bouton-loquet", "traverse-vesa", "ecran", "ecran-fond", "ecran-masque", "cadre-ecran", "fronton-fond", "fronton-masque",
              "bouton-marche", "molette-volume", "dos-module")
    panel = ("tiroir", "lisere", "commandes-J1", "commandes-J2", "dessus-commandes", "dessus-bois")
    doors = ("porte-D", "porte-G", "couvre-joint-D", "couvre-joint-G")
    gear = ("mini-pc", "console", "hub-usb", "manette-1", "manette-2")
    pau = tuple(f"paumelle-{i}" for i in range(1, 5))
    # (atelier, pieces qui bougent, trajet : ecarts successifs jusqu'a la place finale)
    steps = [("m", ("socle",), None), ("m", ("fond-couvercle",), ends(Y, 20)), ("m", ("gache-portes",), ends(Z, 12)), ("m", ("patin-D", "patin-G"), ends(y, 12)), ("m", ("plaque",), ends(z, 110)),
             ("m", ("cote-D",), ends(X, 20)), ("m", ("cote-G",), ends(x, 20)), ("m", ("dos-meuble",), ends(z, 20)), ("m", ("etagere-basse", "etagere-haute"), ends(Z, 90)),
             ("b", ("corps",), None), ("b", ("flanc-module-D",), ends(X, 20)), ("b", ("plateau",), ends(y, 12)), ("b", ("loquet",), hook), ("b", ("bouton-loquet",), ends(btn, 10)),
             ("b", ("traverse-vesa",), ends(scr, 30)), ("e", ("ecran",), None), ("e", ("ecran-fond",), ends(scr, 10)), ("e", ("ecran-masque",), ends(scr, 10)), ("b", ("ecran", "ecran-fond", "ecran-masque"), ends(scr, 30)),
             ("b", ("cadre-ecran",), ends(scr, 20)), ("b", ("fronton-fond",), ends(mar, 10)), ("b", ("fronton-masque",), ends(mar, 10)), ("b", ("bouton-marche", "molette-volume"), ends(btn, 10)), ("b", ("dos-module",), ends(z, 12)),
             ("m", module, ends(Y, 75)), ("m", ("disque-axe",), ends(X, 20)), ("m", ("moyeu-creux",), ends(x, 20)), ("m", ("verin-tube",), ends(X, 12)), ("m", ("verin-tige",), ends(X, 12)),
             ("m", pau[::2], ends(X, 14)), ("m", pau[1::2], ends(x, 14)), ("m", ("peau-D",), ends(X, 12)), ("m", ("peau-G",), ends(x, 12)),
             ("d", ("porte-D", "porte-G"), None), ("d", ("couvre-joint-D", "couvre-joint-G"), ends(z, 10)), ("m", doors, ends(Z, 20)),
             ("p", ("dessus-commandes",), None), ("p", ("commandes-J1", "commandes-J2"), ends(out(top), 14)), ("q", ("tiroir",), None), ("q", ("lisere",), ends(Z, 12)),
             ("q", panel[2:5], ends(top, 14)), ("q", panel[5:], ends(Y, 14)), ("m", panel, ends(Z, 150)), ("m", gear, ends(Z, 120))]
    # contacts elastiques voulus : nervures du dos, languettes du pupitre, cran de la plaque, gache
    want = {("dos-module", "corps"), ("tiroir", "corps"), ("tiroir", "flanc-module-D"), ("plaque", "patin-D"), ("plaque", "patin-G"), ("porte-D", "gache-portes"), ("porte-G", "gache-portes")}
    done, bad = {k: [] for k in "mbepqd"}, []
    for shop, new, path in steps:
        if new in (panel, gear):                                  # le pupitre entre portes ouvertes, bouton orange leve
            M = dict(wide)
            M["loquet"] = (manifold(world().ms["loquet"]["asm"]).transform(group_matrix("verrou")[:3, :4]) ^ mf.Manifold.cube((7.2, 600, 600)).translate((-3.6, -100, -300))).translate(tuple(lift))
            M["bouton-loquet"] = wide["bouton-loquet"].translate(tuple(lift))
        for p0, p1 in zip(path or (), (path or ())[1:]):
            L = float(np.linalg.norm(p0 - p1))
            for t in np.linspace(0, 1, 17 if L > 30 else 9):
                q = p0 + (p1 - p0) * t
                for a in new:
                    A = M[a].translate(tuple(float(c) for c in q))
                    bad += [(a, b, [round(float(c), 1) for c in q]) for b in done[shop] if b not in new and (a, b) not in want and (A ^ M[b]).volume() > tol]
        done[shop] += new
    left = set(M) - set(done["m"])
    return bad + [("oubli", n, 0) for n in sorted(left)]


def mesh_cg(mesh):
    v, f = mesh
    t = v[f]
    vol = np.einsum("ij,ij->i", t[:, 0], np.cross(t[:, 1], t[:, 2])) / 6
    return (vol[:, None] * t.sum(1) / 4).sum(0) / vol.sum()


if __name__ == "__main__":
    sys.exit(main())
