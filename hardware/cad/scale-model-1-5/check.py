"""Verifications de la maquette imprimable (echoue avec un code non nul si un critere n'est pas tenu).

  python check.py            verifications geometriques (~1 min)
Sorties : docs/viewer/iter-0013/checks.json
"""
import json
import re
import sys
import time
from math import cos, degrees, hypot, radians, sin

import manifold3d as mf
import numpy as np

import foldcade_model as F
from meshes import group_matrix, load

ROOT = F.HERE.parents[2]
R = []


def add(key, ok, val, ref, level=None):
    """key et val : texte commun ou couple (francais, anglais)."""
    two = lambda x: list(x) if isinstance(x, tuple) else [x, x]
    k, v = two(key), two(val)
    R.append(dict(fr=k[0], en=k[1], st=level or ("ok" if ok else "bad"), vfr=v[0], ven=v[1], ref=ref))
    print(f"[{R[-1]['st']:4s}] {k[0]} : {v[0][:600]}  ({ref})", flush=True)


def manifold(mesh):
    v, f = mesh
    return mf.Manifold(mf.Mesh(np.asarray(v, dtype=np.float32), np.asarray(f, dtype=np.uint32)))


def main():
    t0 = time.time()
    # 1. table de parametres = croquis C valide par le porteur (iteration 0012)
    src = (ROOT / "docs/viewer/iter-0012/index.html").read_text(encoding="utf-8")
    num = lambda blk: {k: float(v) for k, v in re.findall(r"(\w+): (-?[\d.]+)", blk)}
    sk = num(re.search(r"\{ id: 'C'(.*?)\}", src).group(1)) | num(re.search(r"const K = \{(.*?)\};", src).group(1))
    c = F.T["concept"]
    pairs = {"hauteur": (c["pivotY"] - c["plateOff"], sk["H"]), "inclinaison": (c["tilt"], sk["tilt"]), "bande": (c["strip"], sk["strip"]), "casquette u": (c["hoodU"], sk["uo"]),
             "casquette v": (c["hoodV"], sk["vso"]), "bandeau": (c["hoodH"], sk["ban"]), "dessus": (c["topU"], sk["ut"]), "pan coupe": (c["topCh"], sk["ch"]), "pente": (c["slope"], sk["slope"]),
             "largeur utile": (c["W"] - 2 * (c["t"] + c["sideGap"]) - 2 * F.M["flank"] / F.S, sk["cw"]), "profondeur": (c["D"], sk["D"]), "ecran l": (c["monitorW"], sk["w"]), "ecran h": (c["monitorH"], sk["h"])}
    diff = {k: v for k, v in pairs.items() if abs(v[0] - v[1]) > 1e-6}
    add(("Mêmes cotes que le croquis C choisi (0012)", "Same dimensions as the chosen sketch C (0012)"), not diff, (f"{len(pairs)} cotes", f"{len(pairs)} dimensions") if not diff else str(diff), "FC9.6")

    ms = load()
    print(f"  maillages : {time.time() - t0:.0f} s")
    # 2. pieces
    M, bad, big, a1 = {}, [], [], []
    for n, d in ms.items():
        M[n] = manifold(d["asm"])
        if M[n].status() != mf.Error.NoError or M[n].is_empty() or not d["valid"] or d["solids"] != 1 or len(M[n].decompose()) != 1:
            bad.append(n)
        if abs(M[n].volume() - d["vol"]) > 0.02 * d["vol"]:
            bad.append(n + " (volume)")
        sx, sy, sz = np.ptp(d["prt"][0], axis=0)
        if max(sx, sy) > 220 or sz > 250:
            big.append(n)
        if max(sx, sy) > 250:
            a1.append(n)
    add(("Pièces étanches, d'un seul bloc", "Watertight, single-body parts"), not bad, (f"{len(M)} pièces", f"{len(M)} parts") if not bad else ", ".join(bad), "FC9.7")
    add(("Chaque pièce tient sur 220 × 220 × 250 mm (A1 : 256 mm)", "Every part fits 220 × 220 × 250 mm (A1: 256 mm)"), not big, ("toutes", "all") if not big else ", ".join(big), "FC9.3")

    grp = {n: F.CATALOG[n][1] for n in M}

    def pose(**k):
        cache = {}
        out = {}
        for n, m in M.items():
            g = grp[n]
            if g not in cache:
                cache[g] = group_matrix(g, **k)[:3, :4]
            out[n] = m.transform(cache[g])
        return out

    # languette du tiroir (partie deformee) separee du reste des flancs
    def tongue_zone(sx, x0, x1):
        a, b = sorted((sx * x0, sx * x1))
        u0, u1, v0, v1 = F.NUB0 - 0.05, F.NUB1 + 0.05, F.TV0 - 0.05, F.TV1 + 0.05
        return mf.Manifold.cube((b - a, v1 - v0, u1 - u0)).translate((a, v0, u0))

    nubs, slim = {}, {}
    for n, sx in (("flanc-module-D", 1), ("corps", -1)):
        z = tongue_zone(sx, F.BUMP_TIP - 0.1, F.WM + 0.1)
        nubs[sx] = M[n] ^ z
        u0, u1 = F.M["tongue_u0"], F.NUB1 + 0.3
        a, b = sorted((sx * (F.BUMP_TIP - 0.1), sx * (F.WM + 0.1)))
        slim[n] = M[n] - mf.Manifold.cube((b - a, F.TV1 - F.TV0 + 0.2, u1 - u0)).translate((a, F.TV0 - 0.1, u0))

    def nub_at(sx, theta, push):
        return nubs[sx].translate((sx * push, 0, 0)).transform(group_matrix("module", theta=theta)[:3, :4])

    # pied des lames : decale de 0,4 mm au montage (precontrainte), hors controle d'interference
    for n, L, sg, dv in (("loquet", F.LATCH, 1, 0), ("cran-borne", F.CRAN, 1, 0), ("cran-range", F.CRAN, -1, -2 * F.M["stop_v"])):
        a, b = L["foot"]
        M[n] = M[n] - mf.Manifold.cube((200, b - a + 0.2, 60)).translate((-100, F.AX_Y + a + dv - 0.1, F.AX_Z + (0 if sg > 0 else -60)))

    COLLE = 0.02                                          # mm3 : bruit numerique tolere

    def overlaps(P, skip=(), same_group=False):
        names = list(P)
        bb = {n: P[n].bounding_box() for n in names}
        out = []
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                if not same_group and grp[a] == grp[b]:
                    continue
                if (a, b) in skip or (b, a) in skip:
                    continue
                A, B = bb[a], bb[b]
                if any(A[k] > B[k + 3] or B[k] > A[k + 3] for k in range(3)):
                    continue
                v = (P[a] ^ P[b]).volume()
                if v > COLLE:
                    out.append((a, b, round(v, 2)))
        return out

    # 3. assemblage statique : interferences entre pieces fixes entre elles (ajustements serres voulus)
    want = {frozenset(x) for x in (("dos-module", "corps"),)}
    st = [o for o in overlaps(pose(theta=0), same_group=True) if frozenset(o[:2]) not in want]
    press = [o for o in overlaps(pose(theta=0), same_group=True) if frozenset(o[:2]) in want]
    add(("Assemblage sans interférence", "Assembly without interference"), not st, ("aucune", "none") if not st else str(st), "FC8.6")
    if press:
        print("  serrages voulus :", press)

    # 4. sequence complete
    def seq():
        for d in (0, 1, 2, 3, 4, 5, 7, 10, 20, 35, 50, 70, 90, 110, 135, 160, 180, 200, 220, 240, 255, 265, 270):
            yield dict(theta=180, doors=d)
        for t in list(range(180, 0, -4)) + [6, 4, 3, 2, 1, 0]:
            yield dict(theta=t, doors=270)
        for s in np.linspace(0, F.TRAVEL, 23):
            yield dict(theta=0, s=s, doors=270)
        for d in (270, 230, 180, 130, 90, 50, 20, 10, 5, 3, 2, 1, 0):          # borne droite, pupitre rentre : on peut aussi refermer
            yield dict(theta=0, doors=d)

    # couples a traiter a part : dents elastiques <-> pions, came <-> bosse
    flex = {("loquet", "pion-D"), ("cran-range", "pion-D"), ("cran-borne", "pion-G"), ("tiroir", "flanc-module-D"), ("tiroir", "corps"),
            ("dessus-commandes", "x")}
    hits, cat_hits, n = [], [], 0
    for k in seq():
        n += 1
        P = pose(**k)
        for o in overlaps(P, skip=flex):
            pair = {o[0], o[1]}
            if pair in ({"taquet-D", "fond-couvercle"}, {"taquet-G", "fond-couvercle"}):
                cat_hits.append((round(k.get("doors", 0)), o[2]))        # cran de porte : clic voulu
                continue
            hits.append(({a: round(float(b), 1) for a, b in k.items()}, o))
        s = k.get("s", 0.0)
        dr = group_matrix("tiroir", theta=k["theta"], s=s)[:3, :4]
        for nm, sx in (("flanc-module-D", 1), ("corps", -1)):
            v = (slim[nm].transform(group_matrix("module", theta=k["theta"])[:3, :4]) ^ M["tiroir"].transform(dr)).volume()
            if v > COLLE:
                hits.append((k, ("tiroir", nm + " (hors languette)", round(v, 2))))
            nb = nub_at(sx, k["theta"], F.tongue_push(s))
            v = (nb ^ M["tiroir"].transform(dr)).volume()
            if v > 0.3:
                hits.append((k, ("tiroir", "languette", round(v, 2))))
            for c in ("flanc-coeur-D", "flanc-coeur-G"):
                v = (nb ^ M[c]).volume()
                if v > COLLE:
                    hits.append((k, ("ergot", c, round(v, 2))))
    add(("Aucune collision sur toute la séquence", "No collision over the whole sequence"), not hits, (f"{n} positions testées", f"{n} positions tested") if not hits else f"{len(hits)} : {hits[:8]}", "FC8.6")
    print("  cran de porte (clic voulu) :", cat_hits[:4])

    # 5. jeux mini entre groupes mobiles
    def gap(a, b, P, L=6.0):
        return P[a].min_gap(P[b], L)

    mins = {}
    for t in range(180, -1, -6):
        P = pose(theta=t, doors=270)
        for a, b in (("plateau", "dos-meuble"), ("corps", "fond-couvercle"), ("flanc-module-D", "flanc-coeur-D"), ("corps", "flanc-coeur-G"),
                     ("commandes-J1", "dos-meuble"), ("plaque", "socle")):
            g = gap(a, b, P)
            if g < mins.get((a, b), (99, 0))[0]:
                mins[(a, b)] = (round(g, 2), t)
    worst = min(v[0] for v in mins.values())
    print("  jeux mini :", ", ".join(f"{a}/{b} {v[0]}" for (a, b), v in mins.items()))
    add(("Jeu mini entre pièces mobiles", "Smallest gap between moving parts"), worst >= 0.3, f"{worst} mm", "FC9.6")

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
    add(("Écran de 32 pouces : il passe entre les flancs", "32-inch monitor: fits between the flanks"), side / F.S >= 3 and 2 * F.WF / F.S >= 728,
        (f"{side / F.S:.0f} mm réels de chaque côté ; écrans jusqu'à 728 mm de large", f"{side / F.S:.0f} mm real on each side; monitors up to 728 mm wide"), "FP1.4")

    # 6. verrouillages : on veut des collisions la ou le mouvement doit etre interdit
    def nub_blocks(theta, push):
        return min((nub_at(sx, theta, push) ^ M[c]).volume() for sx, c in ((1, "flanc-coeur-D"), (-1, "flanc-coeur-G")))

    P = pose(theta=3)
    v = (P["loquet"] ^ P["pion-D"]).volume()
    P2 = pose(theta=3, latch=2.8)
    add(("Loquet : retient la borne, le bouton la libère", "Latch: holds the arcade, the button frees it"), v > 0.3 and (P2["loquet"] ^ P2["pion-D"]).volume() < COLLE
        and not [o for o in overlaps(P2, skip=flex) if "loquet" in o[:2]], ("prise franche à 3°, libre bouton poussé", "firm grip at 3°, free with the button pushed"), "FP2.8")
    b = nub_blocks(3.0, F.tongue_push(20))
    add(("Pupitre sorti : retournement bloqué des deux côtés", "Panel out: flipping locked on both sides"), b > 0.3, ("deux ergots en prise", "two studs engaged"), "FP2.9")
    out = [t for t in range(8, 181, 4) if nub_blocks(t, F.LAND - F.BUMP_TIP) <= COLLE]
    add(("Pupitre bloqué tant que la borne n'est pas droite", "Panel locked until the arcade is upright"), not out, ("bloqué de 8° à 180°", "locked from 8° to 180°") if not out else str(out), "FP2.9")
    stop = []
    for t, nm in ((-1.5, "borne"), (181.5, "range")):
        P = pose(theta=t)
        stop.append((nm, (P["pion-D"] ^ P["flanc-coeur-D"]).volume(), (P["pion-G"] ^ P["flanc-coeur-G"]).volume()))
    add(("Butées aux deux bouts, dans la rainure", "End stops at both ends, in the groove"), all(min(s[1:]) > 0.05 for s in stop), ("0° et 180°", "0° and 180°"), "FC9.4")
    first = next((180 - t for t in range(179, 100, -1) for Q in [pose(theta=t, doors=0)]
                  if sum((Q[a] ^ Q[b]).volume() for a in M if grp[a] == "module" for b in M if grp[b] in ("porteD", "porteG")) > 0.05), None)
    add(("Portes fermées : le module rangé ne sort pas", "Doors closed: the stowed module stays in"), first is not None and first < 15, (f"bloqué après {first}°", f"blocked after {first}°"), "FP2.8")

    # 6 bis. portes : façade complete, et rabattues le long des flancs en jeu
    P, H9 = pose(theta=180), pose(theta=0, doors=270)
    bb = lambda q, *n: np.array([q[i].bounding_box() for i in n])
    dr, sd = bb(P, "porte-D", "porte-G"), bb(P, "parement-D", "parement-G", "plateau")
    add(("Portes : toute la hauteur et toute la largeur", "Doors: full height and full width"), abs(dr[:, 4].max() - sd[:, 4].max()) < 0.05 and dr[:, 3].max() >= sd[:, 3].max() - 0.5,
        (f"haut de porte au niveau du dessus ({dr[:, 4].max():.0f} mm)", f"door top level with the cabinet top ({dr[:, 4].max():.0f} mm)"), "FP2.1")
    g = min(gap("porte-D", "parement-D", H9), gap("porte-G", "parement-G", H9))
    add(("Portes ouvertes : à plat contre les côtés", "Doors open: flat against the sides"), 0.2 <= g <= 0.6, (f"270°, à {g:.1f} mm des côtés ; largeur en jeu {2 * bb(H9, 'porte-D')[0, 3]:.0f} mm", f"270°, {g:.1f} mm from the sides; width in play {2 * bb(H9, 'porte-D')[0, 3]:.0f} mm"), "FP2.4")

    # 7. lois de mouvement
    xs = [F.plate_pos(t) for t in range(180, -1, -2)]
    front0, front1 = -11.6, -11.6 + xs[-1]
    drawer = F.AX_Z + F.UF + F.TRAVEL
    add(("Plaque : cachée, puis sous le pupitre", "Floor plate: hidden, then under the panel"), front0 < -F.DOOR_T and all(b >= a - 1e-6 for a, b in zip(xs, xs[1:])) and 0 < drawer - front1 < 6,
        (f"course {xs[-1]:.1f} mm, nez {drawer - front1:.1f} mm en retrait", f"{xs[-1]:.1f} mm travel, nose {drawer - front1:.1f} mm behind the edge"), "D21")

    # 8. souplesse des lames (PLA : rester sous 1 % de deformation)
    E = 2800
    cant = lambda b, t, L, d: (E * b * t ** 3 * d / (4 * L ** 3), 150 * t * d / L ** 2)
    guid = lambda b, t, L, d, n: (n * E * b * t ** 3 * d / L ** 3, 300 * t * d / L ** 2)
    sp = {"verrou|drawer lock": cant(F.TV1 - F.TV0, F.M["tongue_t"], F.NUB0 - F.M["tongue_u0"], F.LAND - F.BUMP_TIP),
          "loquet|latch": guid(1.4, F.LATCH["t"], F.LATCH["v0"] - F.LATCH["foot"][1], 2.8 + 0.4, 2),
          "crans|detents": guid(1.4, F.CRAN["t"], F.CRAN["v0"] - F.CRAN["foot"][1], 0.65 + 0.4, 2)}
    add(("Lames flexibles : déformation du PLA ≤ 1 %", "Flexures: PLA strain ≤ 1%"), all(v[1] <= 1 for v in sp.values()),
        tuple(" · ".join(f"{k.split('|')[i]} {v[1]:.2f} % ({v[0]:.1f} N)" for k, v in sp.items()) for i in (0, 1)), "FC9.4")

    # 8 bis. chaque lame a la place de bouger jusqu'au bout de sa course
    P = pose(theta=0, latch=2.8, cranB=0.9, cranR=0.9)
    fx = [o for o in overlaps({**P}, skip=(), same_group=True) if {"loquet", "cran-borne", "cran-range"} & set(o[:2])]
    x0, x1 = F.CATCH
    for sx in (-1, 1):
        a, b = sorted((sx * (x0 + 0.02), sx * (x1 - 0.02)))
        tip = M["fond-couvercle"] ^ mf.Manifold.cube((b - a, 5, 15)).translate((a, F.BASE_Y1 - F.LID_T - 1, -22))
        v = (tip.translate((0, -0.6, 0)) ^ M["socle"]).volume()
        if v > COLLE:
            fx.append(("languette de porte", "socle", round(v, 2)))
    add(("Lames flexibles : course libre", "Flexures: free travel"), not fx, ("toutes", "all") if not fx else str(fx), "FC9.4")

    # 9. surplombs dans l'orientation d'impression
    # couche par couche : ilots sans appui (interdits) et largeur des ponts
    over, flot = [], []
    for nme, d in ms.items():
        m = manifold(d["prt"])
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
        if wide > 1.5:
            over.append((round(wide, 1), nme))
    over.sort(reverse=True)
    print("  ponts (mm) :", over)
    add(("Impression sans support : aucun îlot flottant", "No supports: no floating island"), not flot, (f"pont le plus large ≈ {over[0][0]} mm", f"widest bridge ≈ {over[0][0]} mm") if not flot else str(flot[:6]), "FC9.7")
    add(("Ponts courts (≤ 10 mm)", "Short bridges (≤ 10 mm)"), over[0][0] <= 10, ", ".join(f"{n} {w}" for w, n in over[:4]), "FC9.7")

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
    front = max(ms[f"patin-{i}"]["asm"][0][:, 2].max() for i in range(1, 5))
    mass = {n: ms[n]["vol"] * 1.24e-3 * 0.8 for n in ms}
    pts = {n: np.append(mesh_cg(ms[n]["asm"]), 1.0) for n in ms}

    def margin(**k):
        mt = {g: group_matrix(g, **k) for g in set(grp.values())}
        return front - sum(mass[n] * (mt[grp[n]] @ pts[n])[2] for n in ms) / sum(mass.values())
    lo = min((margin(theta=t, doors=270), t) for t in range(180, -1, -5))
    add(("Maquette posée : elle ne bascule pas seule", "Standing model: does not tip by itself"), lo[0] > 5 and margin(theta=0, s=F.TRAVEL, doors=270) > 5,
        (f"≈ {sum(mass.values()):.0f} g ; au pire {lo[0]:.0f} mm de marge devant, à {lo[1]}°, sans lest", f"≈ {sum(mass.values()):.0f} g; worst case {lo[0]:.0f} mm of front margin, at {lo[1]}°, no ballast"), "FC9.9")

    # 11. ordre de montage : chaque piece entre par un trajet droit, sans traverser celles deja posees
    shut, wide = ({n: manifold(ms[n]["asm"]).transform(group_matrix(grp[n], theta=0, doors=d)[:3, :4]) for n in ms} for d in (0, 270))
    miss = assembly_paths(shut, wide, COLLE)
    add(("Montage : chaque pièce entre par un trajet droit", "Assembly: every part goes in along a straight path"), not miss,
        ("13 étapes, dans l'ordre de la notice", "13 steps, in the order of the guide") if not miss else str(miss[:6]), "FC9.7")

    H = F.AX_Y + F.VTOP
    add(("Maquette : fermée / ouverte", "Scale model: closed / open"), True, f"{F.HC:.0f} × {2 * F.WO:.1f} × {F.C['D']:.0f} mm / {H:.0f} mm", "FP2.2", "info")
    add(("Équivalent réel", "Real-size equivalent"), F.HC / F.S <= 1100 and 2 * F.WO / F.S <= 850 and H / F.S <= 1850,
        f"{F.HC / F.S:.0f} × {2 * F.WO / F.S:.0f} × {F.C['D'] / F.S:.0f} mm / {H / F.S:.0f} mm", "FP2.3")
    (ROOT / "docs/viewer/iter-0013").mkdir(parents=True, exist_ok=True)
    (ROOT / "docs/viewer/iter-0013/checks.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
    nb = sum(r["st"] == "bad" for r in R)
    print(f"{len(R)} vérifications, {nb} en échec, {time.time() - t0:.0f} s")
    return 1 if nb else 0


def assembly_paths(M, wide, tol):
    """Rejoue le montage (repere meuble, borne droite) ; portes fermees a la pose, puis ouvertes. Renvoie les contacts non voulus."""
    out = lambda n: tuple(-c for c in n)
    scr, mar, btn, top = out(F._sn), out(F._mn), F._bn, F._on          # normales de l'ecran, du bandeau, des boutons, des commandes
    X, x, Y, y, Z, z = (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)
    module = ("corps", "flanc-module-D", "plateau", "traverse-vesa", "ecran", "ecran-fond", "ecran-masque", "cadre-ecran", "fronton-fond", "fronton-masque",
              "bouton-marche", "molette-volume", "dos-module")
    panel = ("tiroir", "lisere", "commandes-J1", "commandes-J2", "dessus-commandes", "dessus-bois")
    doors = ("porte-D", "porte-G", "taquet-D", "taquet-G", "couvre-joint-D", "couvre-joint-G")
    gear = ("mini-pc", "console", "hub-usb", "manette-1", "manette-2")
    pat, pau = tuple(f"patin-{i}" for i in range(1, 5)), tuple(f"paumelle-{i}" for i in range(1, 5))
    # (atelier, pieces qui bougent, direction d'arrivee, distance)
    steps = [("m", ("socle",), Y, 0), ("m", pat, y, 12), ("m", ("fond-couvercle",), Y, 20), ("m", ("flanc-coeur-D",), X, 20), ("m", ("flanc-coeur-G",), x, 20),
             ("m", ("dos-meuble",), z, 20), ("m", ("etagere-basse", "etagere-haute"), Z, 90),
             ("b", ("corps",), Y, 0), ("b", ("flanc-module-D",), X, 20), ("b", ("plateau",), y, 12),
             ("b", ("traverse-vesa",), scr, 30), ("e", ("ecran",), Y, 0), ("e", ("ecran-fond",), scr, 10), ("e", ("ecran-masque",), scr, 10), ("b", ("ecran", "ecran-fond", "ecran-masque"), scr, 30),
             ("b", ("cadre-ecran",), scr, 20), ("b", ("fronton-fond",), mar, 10), ("b", ("fronton-masque",), mar, 10), ("b", ("bouton-marche", "molette-volume"), btn, 10), ("b", ("dos-module",), z, 12),
             ("m", module, Y, 75), ("m", ("tourillon-D",), X, 20), ("m", ("tourillon-G",), x, 20), ("m", ("pion-D",), X, 20), ("m", ("pion-G",), x, 20),
             ("m", ("plaque", "plaque-nez"), y, 10), ("m", ("levier-D",), X, 12), ("m", ("levier-G",), x, 12), ("m", ("loquet", "cran-range"), X, 12), ("m", ("cran-borne",), x, 12),
             ("m", pau, Z, 14), ("m", ("parement-D",), X, 12), ("m", ("parement-G",), x, 12), ("d", ("porte-D", "porte-G"), Z, 0), ("d", ("taquet-D", "taquet-G", "couvre-joint-D", "couvre-joint-G"), z, 10), ("m", doors, Z, 20),
             ("p", ("dessus-commandes",), Y, 0), ("p", ("commandes-J1", "commandes-J2"), out(top), 14), ("q", ("tiroir",), Y, 0), ("q", ("lisere",), Z, 12),
             ("q", panel[2:5], top, 14), ("q", panel[5:], Y, 14), ("m", panel, Z, 150), ("m", gear, Z, 120)]
    # contacts elastiques voulus : lames, bossages du dos, cran de porte, languettes du pupitre
    want = {("dos-module", "corps"), ("loquet", "flanc-coeur-D"), ("cran-range", "flanc-coeur-D"), ("cran-borne", "flanc-coeur-G"), ("taquet-D", "fond-couvercle"),
            ("taquet-G", "fond-couvercle"), ("tiroir", "corps"), ("tiroir", "flanc-module-D")}
    done, bad = {k: [] for k in "mbepqd"}, []
    for shop, new, d, dist in steps:
        if new in (panel, gear):                                  # le pupitre entre portes ouvertes
            M = wide
        for t in np.linspace(0, dist, 16 if dist > 30 else 9) if dist else ():
            for a in new:
                A = M[a].translate(tuple(float(c * t) for c in d))
                bad += [(a, b, round(float(t), 1)) for b in done[shop] if b not in new and (a, b) not in want and (A ^ M[b]).volume() > tol]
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
