# SPDX-License-Identifier: MIT
"""Fichiers du prototype en bois.

Usage : python build.py [viewer] [plans] [prints] [step] [report]   (tout par defaut ; report en dernier, apres check.py)
"""
import base64
import csv
import json
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

import cables
import nesting
import plans
import proto_model as P

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
VIEW = ROOT / "docs" / "viewer" / "iter-0018"
CUT = ROOT / "hardware" / "cutting-plans" / "wood-prototype"
PRT = ROOT / "hardware" / "3d-prints" / "wood-prototype"
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
b64 = lambda a: base64.b64encode(a.tobytes()).decode()


def do_viewer():
    VIEW.mkdir(parents=True, exist_ok=True)
    C, parts, tris = plans.codes(), [], 0
    for n, p in P.PARTS.items():
        m = P.solid(p).to_mesh()
        v, f = np.array(m.vert_properties)[:, :3], np.array(m.tri_verts)
        assert np.abs(v).max() < 1800 and len(v) < 65536
        tris += len(f)
        d = dict(n=n, g=p["g"], c=p["col"], r=p["ref"], fr=p["fr"], en=p["en"], kg=round(P.mass(p), 3), v=b64(v.astype("<f4")), i=b64(f.astype("<u2")))
        if p["ref"] in C:
            d["k"] = C[p["ref"]]
        if p["equip"]:
            d["q"] = 1
        parts.append(d)
    L = json.loads(cables.OUT.read_text(encoding="utf-8"))
    K = dict(axY=P.AXY, axZ=P.AXZ, travel=P.TRAVEL, plate=P.PLATE_TRAVEL, hx=P.HGX, hz=P.HGZ, scr=[*map(float, np.array(P.K1) + P.sd * P.IMG + P.sn * (P.t + 2.4)), *map(float, P.sd)],
             bolt=[*map(float, P.BOLT_DIR)], lock=[P.FT, P.FP, P.PIN_IN, P.PIN_U - 7], latch=P.LATCH_DROP + 0.5, spring=[P.SEAT, P.HEAD - 7.5, P.AXY, P.AXZ - P.PIN_U], sa=P.STRUT_A, sb=P.STRUT_B, xc=cables.X_FREE, rc=cables.HALF, arcade=L["arcade"], cabinet=L["cabinet"], loop=dict(a=L["angles"], r=L["radius"], p=[[round(c, 1) for q in p[::2] for c in q] for p in L["paths"]]))
    (VIEW / "model.js").write_text("/* genere par hardware/cad/wood-prototype/build.py ; CERN-OHL-P-2.0, FoldCade contributors */\n"
                                   f"window.FC_MODEL={json.dumps(dict(k=K, parts=parts), ensure_ascii=False, separators=(',', ':'))};\n", encoding="utf-8", newline="\n")
    print(f"visionneuse : {len(parts)} pièces, {tris} triangles, {(VIEW / 'model.js').stat().st_size / 1e3:.0f} ko")


HARDWARE = [
    # ref, qte, fr, en, variante fr, variante en
    ("Q0", 1, "Écran Samsung Odyssey G5 S32FG506EU (LS32FG506EUXEN), 32 pouces plat", "Samsung Odyssey G5 S32FG506EU monitor (LS32FG506EUXEN), 32 inches, flat", "", ""),
    ("Q1", 1, "Vérin à gaz 800 N, course 80 mm, 245 mm d'axe en axe sorti, tige Ø 8, tube Ø 18 au plus, embouts plats de 5 mm percés à 8,2 mm (chapes)", "800 N gas strut, 80 mm stroke, 245 mm between eyes extended, Ø 8 rod, Ø 18 tube at most, flat 5 mm ends with 8.2 mm holes (eyelets)", "Exemple au catalogue Buisard : 787189. À choisir après pesée", "Example in the Buisard catalogue: 787189. Choose after weighing"),
    ("Q2", 2, "Vis M8 tête hexagonale : une de 50 mm, une de 20 mm (bouts du vérin)", "M8 hex screw: one 50 mm, one 20 mm long (strut ends)", "", ""),
    ("Q3", 2, "Écrou M8 et rondelle M8 (bouts du vérin)", "M8 nut and M8 washer (strut ends)", "", ""),
    ("Q4", 2, "Écrou à griffes M8 (bouts du vérin)", "M8 tee nut (strut ends)", "", ""),
    ("Q5", 26, "Vis à bois 4 × 16 tête fraisée (moyeux, boîtiers des verrous, fond du pupitre)", "4 × 16 countersunk wood screw (hubs, bolt housings, panel bottom)", "", ""),
    ("Q6", 1, "Colle époxy ou polyuréthane (moyeux, couvercle du canal)", "Epoxy or polyurethane glue (hubs, channel cover)", "", ""),
    ("Q7", 2, "Vis M12 × 60 tête hexagonale, acier 8.8 (verrous cachés)", "M12 × 60 hex screw, 8.8 steel (hidden bolts)", "", ""),
    ("Q8", 6, "Charnière à ailes plates de 60 mm, ouverture 270°, + vis 3 × 16", "60 mm flat hinge, opening to 270°, + 3 × 16 screws", "Hettich Selekta Pro 2000, version 270°", "Hettich Selekta Pro 2000, 270° version"),
    ("Q9", 1, "Paire de coulisses à billes 300 mm, épaisseur 12,7 mm, sortie totale", "Pair of 300 mm ball-bearing slides, 12.7 mm thick, full extension", "Modèle 45 kg si disponible", "45 kg model if available"),
    ("Q10", 1, "Vis M8 × 60 tête hexagonale (loquet du pupitre), et quatre vis à bois 3 × 12 pour son guide", "M8 × 60 hex screw (panel latch), and four 3 × 12 wood screws for its guide", "", ""),
    ("Q11", 4, "Vis M4 et rondelle de 1 mm pour la fixation VESA : 19 mm plus la profondeur du filetage de l'écran (souvent 25 à 30 mm)", "M4 screw and 1 mm washer for the VESA mount: 19 mm plus the thread depth of the monitor (often 25 to 30 mm)", "", ""),
    ("Q12", 4, "Petite équerre 20 × 20 (cadre de l'écran)", "Small 20 × 20 angle bracket (screen frame)", "", ""),
    ("Q13", 1, "Collier de câbles à visser, largeur 35 mm, hauteur 14 mm au plus", "Screw-on cable clip, 35 mm wide, 14 mm high at most", "", ""),
    ("Q14", 1, "Gaine tressée souple Ø 14, longueur 1 m", "Flexible braided sleeve, Ø 14, 1 m", "", ""),
    ("Q15", 1, "Joint brosse adhésif de 5 mm, brun, 1 m (haut des joues)", "5 mm self-adhesive brush seal, brown, 1 m (top of the linings)", "", ""),
    ("Q16", 2, "Aimant de placard", "Cupboard magnet", "", ""),
    ("Q17", 6, "Feutre ou caoutchouc : quatre patins de 3 mm (pieds), deux de 2 mm (tampons) ; et deux bandes de feutre de 2 mm, 9 × 63 (bord avant des flancs)", "Felt or rubber: four 3 mm pads (feet), two 2 mm pads (stowed stops); and two 2 mm felt strips, 9 × 63 (front edge of the flanks)", "", ""),
    ("Q18", 120, "Vis à bois 4 × 50 (assemblages dans le chant du 18)", "4 × 50 wood screws (joints into 18 mm edges)", "", ""),
    ("Q19", 140, "Vis à bois 4 × 25 (panneaux de 10, lattes, peaux)", "4 × 25 wood screws (10 mm panels, strips, skins)", "", ""),
    ("Q20", 2, "Colle à bois vinylique, 750 g", "PVA wood glue, 750 g", "", ""),
    ("Q21", 2, "Tasseau 20 × 20, longueur de 2 m", "20 × 20 batten, 2 m length", "", ""),
    ("Q22", 3, "Ressort de compression souple : deux de Ø 13 à 16, longs de 45 mm (verrous), un de Ø 8 à 10, long de 35 mm (loquet)", "Soft compression spring: two Ø 13 to 16, 45 mm long (bolts), one Ø 8 to 10, 35 mm long (latch)", "Un assortiment de ressorts suffit", "An assortment box of springs will do"),
    ("Q23", 2, "Vis M5 × 20 tête hexagonale en acier zingué, surtout pas en inox (loquets des portes)", "M5 × 20 hex screw in zinc-plated steel, never stainless (door latches)", "", ""),
    ("Q24", 2, "Aimant néodyme rond Ø 20 × 10 (clé des portes)", "Round neodymium magnet Ø 20 × 10 (door key)", "", ""),
    ("Q25", 1, "Contreplaqué de 3 mm, 800 × 300 (joues et fond du pupitre, baguette du côté droit)", "3 mm plywood, 800 × 300 (panel cheeks and bottom, top strip of the right side)", "", ""),
    ("Q26", 1, "Joint brosse adhésif de 10 mm, brun, 0,5 m (dessus du pupitre)", "10 mm self-adhesive brush seal, brown, 0.5 m (panel top)", "", ""),
    ("Q27", 8, "Vis à bois 4 × 20 (coulisses, à travers leur cale)", "4 × 20 wood screw (slides, through their spacer)", "", ""),
]


def do_plans():
    CUT.mkdir(parents=True, exist_ok=True)
    (VIEW / "plans").mkdir(parents=True, exist_ok=True)
    C, jobs = plans.codes(), []
    for lang in ("fr", "en"):
        pg = plans.pages(lang)
        svgs = [p.svg(i + 1, len(pg), lang) for i, p in enumerate(pg)]
        for i, s in enumerate(svgs):
            (VIEW / "plans" / f"plan-{i + 1:02d}.{lang}.svg").write_text(s, encoding="utf-8", newline="\n")
        tmp = Path(tempfile.mkdtemp(prefix="foldcade-"))
        title = "FoldCade, plans du prototype en bois de la borne 32 pouces" if lang == "fr" else "FoldCade, wooden prototype drawings, 32-inch arcade"
        (tmp / "p.html").write_text(f"<!doctype html><html lang={lang}><meta charset=utf-8><title>{title}</title><style>@page{{size:297mm 210mm;margin:0}}*{{margin:0}}svg{{display:block;width:297mm;height:209.8mm;break-after:page}}svg:last-of-type{{break-after:auto}}</style>"
                                    + "".join(svgs), encoding="utf-8")
        dst = CUT / f"foldcade-wood-prototype-plans.{lang}.pdf"
        jobs.append((dst, subprocess.Popen([str(EDGE), "--headless=new", "--disable-gpu", f"--user-data-dir={tmp / 'prof'}", "--no-pdf-header-footer", f"--print-to-pdf={dst}", (tmp / "p.html").as_uri()],
                                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)))
        fr = lang == "fr"
        with open(CUT / f"cut-list.{lang}.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(["repère", "pièce", "épaisseur_mm", "longueur_mm", "largeur_mm", "quantité"] if fr else ["mark", "part", "thickness_mm", "length_mm", "width_mm", "qty"])
            for ref, f, e, th, a, b, q in nesting.cut_list():
                w.writerow([C[ref], f if fr else e, plans.num(th), plans.num(a), plans.num(b), q])
        with open(CUT / f"hardware-list.{lang}.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(["repère", "quantité", "article", "variante"] if fr else ["mark", "qty", "item", "alternative"])
            for r, q, f, e, af, ae in HARDWARE:
                w.writerow([r, q, f if fr else e, af if fr else ae])
    for dst, j in jobs:
        j.wait(timeout=90)
        print(f"plans : {dst.name}, {dst.stat().st_size / 1e3:.0f} ko, {len(svgs)} pages")


def printed():
    """Pieces imprimees (build123d), posees sur leur face d'impression."""
    from build123d import Align, Box, Cone, Cylinder, Plane, Polygon, Pos, RegularPolygon, Rot, chamfer, extrude
    C0 = (Align.CENTER, Align.CENTER, Align.MIN)
    LG = P.GAP + P.LIN - 0.5                               # longueur d'un moyeu, bride comprise
    csk = lambda x, y, z: Pos(x, y, 0) * Cylinder(2.25, 30, align=C0) + Pos(x, y, z - 2.2) * Cone(2.25, 4.45, 2.2, align=C0) + Pos(x, y, z) * Cylinder(4.45, 20, align=C0)
    # moyeu creux : bride a deux meplats, tourillon, entrees adoucies pour les cables
    big = extrude(Polygon(*P.FLANGE_POLY, align=None), P.FLANGE) + Cylinder((P.HUB_D - 0.5) / 2, LG, align=C0)
    big -= Cylinder(P.HUB_BORE / 2, 60, align=C0)
    big -= Pos(0, 0, LG - 3) * Cone(P.HUB_BORE / 2, P.HUB_BORE / 2 + 3, 3, align=C0)
    for a, b in P.HUB_SCREWS_G:
        big -= csk(a, b, P.FLANGE)
    # disque de l'axe, cote droit : cinq vis a bois, la vis M8 du verin, un clou au centre
    small = Cylinder((P.HUB_R - 0.5) / 2, LG, align=C0) - Cylinder(2.1, 60, align=C0) - Pos(P.STRUT_B[1], P.STRUT_B[0], 0) * Cylinder(4.2, 60, align=C0)
    for a, b in P.HUB_SCREWS_D:
        small -= csk(a, b, P.FLANGE)
    # couvercle du canal, et cadre de la sortie des cables (il s'emboite dans la joue)
    lid = extrude(Polygon(*[(-a, b) for a, b in P.CANAL_LID], align=None), 3, dir=(0, 0, 1))      # face visible sur le plateau
    w, h = P.OUTLET[1][0] - P.OUTLET[0][0], P.OUTLET[2][1] - P.OUTLET[0][1]
    out = Box(w + 12, h + 4, 2, align=C0) + Box(w - 0.6, h - 0.6, 11, align=C0) - Box(w - 6, h - 6, 40, align=C0)
    # gabarit : se pose sur le bord (haut du cote ou bas du flanc) ; avant-trous a 45 mm du bord
    A0, d = (Align.CENTER, Align.MIN, Align.MIN), P.PIN_U
    gab = Pos(d / 2, -6, 0) * Box(d + 32, 66, 6, align=A0) + Pos(d / 2, -6, 0) * Box(d + 32, 6, 16, align=A0)
    for x in (0, d):
        gab -= Pos(x, 45, 0) * Cylinder(2.1, 6, align=C0)
        gab -= Pos(x, 0, 0) * Rot(0, 0, 45) * Box(3, 3, 40)
        gab -= Pos(x, 60, 0) * Rot(0, 0, 45) * Box(3, 3, 40)
    for x in (d / 2 - 63, d / 2, d / 2 + 63):
        gab -= Pos(x, 28, 0) * Cylinder(14, 6, align=C0)
    # verrou : fourchette posee sur le dos, rampes vers le haut ; deux vis 4 x 50 la tiennent au bout du cote du pupitre
    X0 = P.FBACK
    prof = [(u, X0 - x) for u, x in P.RAMP]
    fork = extrude(Plane.XZ * Polygon(*prof, align=None), 16, both=True)
    fork -= Pos((P.FT - P.PIN_U + 12) / 2 - 5, 0, 0) * Box(-P.PIN_U + 12 - P.FT + 10, 14, 40, align=C0)
    for h in (4.8, 14.2):
        fork -= Pos(-P.PIN_U + 11, 0, h) * Rot(0, 90, 0) * Cylinder(2.2, 60, align=C0) + Pos(-P.PIN_U + 11, 0, h) * Rot(0, 90, 0) * Cone(4.3, 2.2, 2.6, align=C0)
    # boitier : imprime debout sur son bout arriere, sans support
    dp, lg = P.MI - (P.SEAT - 3), 46.0                                   # profondeur depuis le flanc, longueur de la semelle
    hs = Pos(0, dp / 2, 0) * Box(43, dp, 22, align=C0) - Pos(0, 3 + (P.MI - 3 - P.SEAT) / 2, 0) * Box(35, P.MI - 3 - P.SEAT, 22, align=C0)
    hs += Pos(0, 1.5, 0) * Box(43, 3, lg, align=C0)
    hs += Pos(0, dp - 3, 14) * Rot(90, 0, 0) * Cylinder(5.5, 2.5, align=C0)      # teton du ressort
    hs -= Pos(0, 10, 14) * Rot(90, 0, 0) * Cylinder(6.5, 20, align=C0)
    for x, h in ((-13, 6), (13, 6), (-13, 38), (13, 38)):
        hs -= Pos(x, 3, h) * Rot(90, 0, 0) * (Cylinder(2.2, 10, align=C0) + Cone(4.3, 2.2, 2.4, align=C0))
    sl = Box(34, 20, 3, align=C0) - Pos(0, 3, 0) * Cylinder(6.2, 10, align=C0)
    sl -= Pos(0, 10, 3) * Rot(45, 0, 0) * Box(40, 2.2, 2.2)              # chant avant adouci : la rampe s'y engage
    wedge = Box(P.WEDGE, 45, P.OFF, align=C0)
    # loquet du pupitre : corps couche sur le dos, col vers le haut ; guide ; bouton
    n0, n1, d0, d1 = 10.4, 25.2, 30.2, 58.0
    lat = Box(26, d1 - d0, n1 - n0, align=C0) + Pos(0, P.KNOB - (d0 + d1) / 2, 0) * Box(10, 10, n1 + 4.5, align=C0)
    lat -= Pos(0, 40, n1 - P.LN) * Rot(90, 0, 0) * Cylinder(4.25, 80, align=C0)
    lat -= Pos(0, (d1 - d0) / 2 + 0.01, n1 - P.LN) * Rot(90, 0, 0) * extrude(RegularPolygon(13.4 / 2, 6, major_radius=False), 5.8)
    gd = Box(50, 65, 18.6, align=C0) - Pos(0, 0.5, 3) * Box(26.8, 58, 40, align=C0)
    gd -= Pos(0, -20, 28.6 - P.LN) * Rot(90, 0, 0) * Cylinder(4.6, 40, align=C0)
    for x in (-19.2, 19.2):
        for y in (-24, 24):
            gd -= Pos(x, y, 0) * (Cylinder(1.7, 40, align=C0) + Cylinder(3.6, 14.6, align=C0))
    sld = lambda w, h, th: Box(w, h - w, th, align=C0) + Pos(0, (h - w) / 2, 0) * Cylinder(w / 2, th, align=C0) + Pos(0, (w - h) / 2, 0) * Cylinder(w / 2, th, align=C0)
    btn = sld(22, 50, 7)
    btn = chamfer(btn.faces().sort_by()[0].edges(), 1.2) - Pos(0, 0, 2) * Box(10.3, 10.3, 20, align=C0)
    # portes : gache a rampe, bague, cle aimantee, guide de percage
    kp = Box(90, 17.3, 10.8, align=C0)
    kp -= extrude(Plane.YZ * Polygon((-8.66, 4.0), (-8.66, 10.9), (-3.8, 10.9), align=None), 50, both=True)
    for k in (-1, 1):
        kp -= Pos(k * P.LATCH_X, -P.LATCH_Z - 0.7 - 8.65, 0) * Cylinder(3.2, 20, align=C0)
    for x in (-38, 0, 38):
        kp -= Pos(x, 20, 5.4) * Rot(90, 0, 0) * Cylinder(2.2, 60, align=C0) + Pos(x, -0.65, 5.4) * Rot(90, 0, 0) * Cylinder(4.4, 20, align=C0)
    ring = Cylinder(4.95, 20 - P.LATCH_DROP, align=C0) - Cylinder(2.7, 40, align=C0)
    key = sld(34, 88, 17)
    key = chamfer(key.faces().sort_by()[0].edges(), 2.5)
    key = Rot(0, 0, 90) * key
    for k in (-1, 1):
        key -= Pos(k * P.LATCH_X, 0, 6.7) * Cylinder(10.15, 20, align=C0)
    jig = Box(62, 38, 46, align=C0) - Pos(4, 0, 16) * Box(62, 18.3, 40, align=C0)
    jig -= Pos(-23 + P.LATCH_X - 1.5 - 4, 0, 0) * Cylinder(5.1, 60, align=C0)
    cap = Cylinder(15, 2.3, align=C0) - Pos(0, 0, 0.7) * Cylinder(11.6, 5, align=C0)
    one = {"moyeu-creux": (big, 1), "moyeu-plein": (small, 1), "couvercle-canal": (Rot(0, 0, 90) * lid, 1), "sortie-cables": (out, 1), "cache-ecrou": (cap, 1), "gabarit-percage": (gab, 1)}
    two = {"fourchette-verrou": (fork, 2), "boitier-verrou": (hs, 2), "coulisseau-verrou": (sl, 2), "cale-coulisse": (wedge, 2), "loquet-pupitre": (lat, 1), "guide-loquet": (gd, 1), "bouton-loquet": (btn, 1), "gache-portes": (kp, 1), "bague-loquet": (ring, 2), "cle-aimantee": (key, 1), "guide-porte": (jig, 1)}
    return one, two

def weld(p, tol=0.05, ang=0.3):
    """Maillage d'une piece, sommets confondus reunis."""
    v, f = p.tessellate(tol, ang)
    V, i = np.unique(np.round([(a.X, a.Y, a.Z) for a in v], 4), axis=0, return_inverse=True)
    F = i.ravel()[np.array(f)]
    return V, F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]


def fit(one, two):
    """Essai virtuel : les vraies pieces imprimees, remises a leur place. Le verrou sur toute la course du pupitre, le disque de l'axe et le couvercle du canal."""
    import manifold3d as mf

    def man(n, A):
        V, F = weld({**one, **two}[n][0])
        A = np.array(A, float)
        V = V @ A[:, :3].T + A[:, 3]
        return mf.Manifold(mf.Mesh(V.astype("f4"), (F if np.linalg.det(A[:, :3]) > 0 else F[:, ::-1]).astype("u4")))
    fork = man("fourchette-verrou", [[0, 0, -1, P.FBACK], [0, 1, 0, 0], [1, 0, 0, 0]])                # repere (x, v, u) de la borne
    house = man("boitier-verrou", [[0, -1, 0, P.MI], [1, 0, 0, 0], [0, 0, 1, -P.PIN_U - 14]])
    slider = man("coulisseau-verrou", [[0, 0, 1, P.HEAD], [1, 0, 0, 0], [0, 1, 0, -P.PIN_U - 3]])
    cyl = lambda x0, x1, d: mf.Manifold.cylinder(x1 - x0, d / 2, d / 2, 48).rotate((0, 90, 0)).translate((x0, 0, -P.PIN_U))
    bolt = cyl(P.HEAD - 7.5, P.HEAD, 21.9) + cyl(P.HEAD, P.HEAD + P.PIN_L, 12)
    for s in (*range(0, 46, 3), 60, 120, 200):
        k = (-P.pin_back(s), 0, 0)
        f, b, c = fork.translate((0, 0, s)), bolt.translate(k), slider.translate(k)
        for q, r in ((f, house), (f, b), (f, c), (b, house), (c, house)):
            assert (q ^ r).volume() < 1, ("verrou", s, (q ^ r).volume())
    # disque : ses trous tombent sur la vis du verin et celles du flanc ; couvercle : dans le canal, devant les cables
    S = {n: P.solid(P.PARTS[n]) for n in ("joue-D", "flanc-D", "flanc-G", "moyeu-creux-bride", "vis-verin-haut", "ecrou-verin-haut")}
    disc = man("moyeu-plein", [[0, 0, 1, P.MO], [1, 0, 0, P.AXY], [0, 1, 0, P.AXZ]])
    lid = man("couvercle-canal", [[0, 0, 1, -P.MO], [-1, 0, 0, P.AXY], [0, -1, 0, P.AXZ]])
    for q, names in ((disc, ("joue-D", "flanc-D", "vis-verin-haut", "ecrou-verin-haut")), (lid, ("flanc-G", "moyeu-creux-bride"))):
        for n in names:
            assert (q ^ S[n]).volume() < 1, (n, (q ^ S[n]).volume())
    assert abs((disc ^ P.solid(P.PARTS["moyeu-plein"])).volume() / disc.volume() - 1) < 0.02 and abs((lid ^ P.solid(P.PARTS["couvercle-canal"])).volume() / lid.volume() - 1) < 0.02
    print("disque et couvercle : a leur place")
    print("verrou : les pieces imprimees passent sans se toucher, pupitre de 0 a 200 mm")


SPOTS = ([(62, 198), (170, 205), (176, 120), (52, 114), (232, 200), (140, 40)],
         [(200, 234), (200, 196), (35, 115), (85, 115), (140, 30), (185, 30), (82, 228), (82, 178), (215, 108), (138, 115), (178, 118), (170, 60), (225, 30), (240, 30), (75, 55), (222, 150)])
LIGHT = ("gabarit-percage", "cale-coulisse", "guide-porte", "guide-loquet", "cle-aimantee", "fourchette-verrou", "couvercle-canal")      # pieces qui ne portent presque rien
PLATES = ("1. Moyeux, câbles, gabarit", "2. Verrous, coulisses, loquets, clé")


def do_prints():
    import re
    import zipfile
    PRT.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(HERE.parent / "scale-model-1-5"))
    import bambu
    tmp = Path(tempfile.mkdtemp(prefix="foldcade-"))
    sets, plates = printed(), []
    fit(*sets)
    for parts, places, title in zip(sets, SPOTS, PLATES):
        objs, spots = [], iter(places)
        for n, (p, q) in parts.items():
            assert p.is_valid and len(p.solids()) == 1, (n, p.is_valid, len(p.solids()))
            v, f = p.tessellate(0.03, 0.25)
            V = np.array([(a.X, a.Y, a.Z) for a in v], "<f4")
            V -= np.append((V.max(0) + V.min(0))[:2] / 2, V[:, 2].min()).astype("<f4")
            F = np.array(f)
            tri = V[F]
            nn = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
            nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-12
            rec = np.zeros(len(F), dtype=[("n", "<f4", 3), ("t", "<f4", (3, 3)), ("a", "<u2")])
            rec["n"], rec["t"] = nn, tri
            data = b"FoldCade contributors, CERN-OHL-P-2.0".ljust(80) + struct.pack("<I", len(F)) + rec.tobytes()
            (PRT / f"{n}.stl").write_bytes(data)
            sz = np.ptp(V, axis=0)
            print(f"{n} × {q} : {sz.round(1)} mm")
            for _ in range(q):
                x, y = next(spots)
                objs.append(dict(path=str(PRT / f"{n}.stl"), count=1, filaments=[1], assemble_index=[len(objs) + 1], pos_x=[float(x)], pos_y=[float(y)], pos_z=[0], print_params=dict(zip(("wall_loops", "sparse_infill_density"), ("3", "15%") if n in LIGHT else ("5", "40%")))))
        plates.append(dict(plate_name=title, need_arrange=False, objects=objs))
    (tmp / "plates.json").write_text(json.dumps(dict(plates=plates)), encoding="utf-8")
    (m, pr), fil = bambu.write_profiles(tmp / "prof", colours=["#E0601F"], filament="Bambu PETG Basic @BBL A1")
    rc = bambu.run(["--load-settings", f"{m};{pr}", "--load-filaments", ";".join(map(str, fil)), "--load-assemble-list", tmp / "plates.json", "--curr-bed-type", "Textured PEI Plate",
                    "--slice", "0", "--debug", "2", "--outputdir", tmp, "--export-3mf", "out.3mf"], tmp / "log.txt")
    if rc or not (tmp / "out.3mf").exists():
        print((tmp / "log.txt").read_text(errors="replace")[-2500:])
        raise SystemExit(f"Bambu Studio : code {rc}")
    dst = PRT / "FoldCade-prototype-bois_BambuLab-A1.3mf"
    dst.write_bytes((tmp / "out.3mf").read_bytes())
    s = zipfile.ZipFile(dst).read("Metadata/slice_info.config").decode()
    out = []
    for blk in s.split("<plate>")[1:]:
        g = {k: re.search(rf'key="{k}" value="([^"]*)"', blk).group(1) for k in ("prediction", "weight", "outside", "support_used")}
        g["warn"] = sorted({w for w in re.findall(r'<warning msg="([^"]+)"', blk) if "timelapse" not in w})
        out.append(g)
    print("tranchage :", out)
    (VIEW / "print.json").write_text(json.dumps(out), encoding="utf-8")


def do_step():
    from build123d import BuildLine, Circle, Compound, Face, Location, Plane, Polyline, Pos, Wire, export_step, extrude, make_face, mirror
    kids = []
    for n, p in P.PARTS.items():
        sk = make_face(Polyline(*p["poly"], close=True))
        for w in p["windows"]:
            sk -= make_face(Polyline(*w, close=True))
        for a, b, d, _ in p["holes"]:
            sk -= Pos(a, b) * Circle(d / 2)
        s = extrude(sk, amount=p["t"], dir=(0, 0, 1))
        M = p["M"]
        flip = np.linalg.det(M[:3, :3]) < 0
        A = P.MIR @ M if flip else M
        s = Plane(origin=tuple(A[:3, 3]), x_dir=tuple(A[:3, 0]), z_dir=tuple(A[:3, 2])) * s
        s = mirror(s, about=Plane.YZ) if flip else s
        assert abs(s.volume - P.solid(p).volume()) < 0.01 * s.volume, n
        q = np.array(P.solid(p).bounding_box())
        bb = s.bounding_box()
        assert np.abs(np.array([*bb.min, *bb.max]) - q).max() < 0.2, (n, bb, q)
        s.label = n
        kids.append(s)
    dst = HERE / "foldcade-wood-prototype.step"
    export_step(Compound(label="FoldCade prototype bois", children=kids), str(dst))
    print(f"STEP : {len(kids)} pièces, {dst.stat().st_size / 1e6:.1f} Mo, identique au modèle maillé")


def do_report():
    rows = json.loads((VIEW / "checks.json").read_text(encoding="utf-8"))
    C = plans.codes()
    cut = [dict(k=C[r[0]], r=r[0], fr=r[1], en=r[2], t=float(r[3]), a=float(r[4]), b=float(r[5]), q=r[6]) for r in nesting.cut_list()]
    hw = [dict(k=r, q=q, fr=f, en=e, af=af, ae=ae) for r, q, f, e, af, ae in HARDWARE]
    (VIEW / "report.js").write_text(f"window.FC_REPORT={json.dumps(dict(checks=rows, cut=cut, hw=hw), ensure_ascii=False, separators=(',', ':'))};\n", encoding="utf-8", newline="\n")
    print("rapport : ok")


if __name__ == "__main__":
    for name in sys.argv[1:] or ["viewer", "plans", "prints", "step", "report"]:
        globals()["do_" + name]()
