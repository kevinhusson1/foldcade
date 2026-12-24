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
VIEW = ROOT / "docs" / "viewer" / "iter-0016"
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
        d = dict(n=n, g=p["g"], c=p["col"], r=p["ref"], fr=p["fr"], en=p["en"], kg=round(P.mass(p), 3), v=b64(np.round(v * 18).astype("<i2")), i=b64(f.astype("<u2")))
        if p["ref"] in C:
            d["k"] = C[p["ref"]]
        if p["equip"]:
            d["q"] = 1
        parts.append(d)
    L = json.loads(cables.OUT.read_text(encoding="utf-8"))
    K = dict(axY=P.AXY, axZ=P.AXZ, travel=P.TRAVEL, plate=P.PLATE_TRAVEL, hx=P.HGX, hz=P.HGZ, scr=[*map(float, np.array(P.K1) + P.sd * P.IMG + P.sn * (P.t + 2.4)), *map(float, P.sd)],
             bolt=[*map(float, P.BOLT_DIR)], sa=P.STRUT_A, sb=P.STRUT_B, flap=P.FLAP, xc=cables.X_FREE, rc=cables.HALF, arcade=L["arcade"], cabinet=L["cabinet"], loop=dict(a=L["angles"], r=L["radius"], p=[[round(c, 1) for q in p[::2] for c in q] for p in L["paths"]]))
    (VIEW / "model.js").write_text("/* genere par hardware/cad/wood-prototype/build.py ; CERN-OHL-P-2.0, FoldCade contributors */\n"
                                   f"window.FC_MODEL={json.dumps(dict(k=K, parts=parts), ensure_ascii=False, separators=(',', ':'))};\n", encoding="utf-8", newline="\n")
    print(f"visionneuse : {len(parts)} pièces, {tris} triangles, {(VIEW / 'model.js').stat().st_size / 1e3:.0f} ko")


HARDWARE = [
    # ref, qte, fr, en, variante fr, variante en
    ("Q0", 1, "Écran Samsung Odyssey G5 S32FG506EU (LS32FG506EUXEN), 32 pouces plat", "Samsung Odyssey G5 S32FG506EU monitor (LS32FG506EUXEN), 32 inches, flat", "", ""),
    ("Q1", 1, "Vérin à gaz 700 N, course 120 mm, environ 326 mm entre rotules sorti, tube Ø 18 au plus", "700 N gas strut, 120 mm stroke, about 326 mm between ball centres extended, tube Ø 18 at most", "De 650 à 750 N. Force à choisir après pesée", "650 to 750 N. Choose the force after weighing"),
    ("Q2", 2, "Rotule à vis M8, bille Ø 13, avec écrou et rondelle Ø 20", "M8 ball stud, Ø 13 ball, with nut and Ø 20 washer", "Souvent vendue avec le vérin", "Often sold with the strut"),
    ("Q3", 1, "Écrou à griffes M8 (rotule de la trappe)", "M8 tee nut (ball stud of the hatch)", "", ""),
    ("Q4", 1, "Vis M10 × 30 tête fraisée et écrou (moyeu droit)", "M10 × 30 countersunk screw and nut (right hub)", "", ""),
    ("Q5", 9, "Vis à bois 4 × 16 tête fraisée (moyeux)", "4 × 16 countersunk wood screw (hubs)", "", ""),
    ("Q6", 1, "Colle époxy ou polyuréthane (moyeux, couvercle du canal)", "Epoxy or polyurethane glue (hubs, channel cover)", "", ""),
    ("Q7", 2, "Boulon M12 × 80 tête hexagonale (broche de blocage)", "M12 × 80 hex bolt (locking pin)", "", ""),
    ("Q8", 6, "Charnière à ailes plates de 60 mm, ouverture 270°, + vis 3 × 16", "60 mm flat hinge, opening to 270°, + 3 × 16 screws", "Hettich Selekta Pro 2000, version 270°", "Hettich Selekta Pro 2000, 270° version"),
    ("Q9", 1, "Paire de coulisses à billes 300 mm, épaisseur 12,7 mm, sortie totale", "Pair of 300 mm ball-bearing slides, 12.7 mm thick, full extension", "Modèle 45 kg si disponible", "45 kg model if available"),
    ("Q10", 1, "Targette plate de 55 à 60 mm, tige Ø 8", "Flat barrel bolt, 55 to 60 mm, Ø 8 rod", "", ""),
    ("Q11", 4, "Vis M4 et rondelle de 1 mm pour la fixation VESA : 19 mm plus la profondeur du filetage de l'écran (souvent 25 à 30 mm)", "M4 screw and 1 mm washer for the VESA mount: 19 mm plus the thread depth of the monitor (often 25 to 30 mm)", "", ""),
    ("Q12", 4, "Petite équerre 20 × 20 (cadre de l'écran)", "Small 20 × 20 angle bracket (screen frame)", "", ""),
    ("Q13", 1, "Collier de câbles à visser, largeur 35 mm, hauteur 14 mm au plus", "Screw-on cable clip, 35 mm wide, 14 mm high at most", "", ""),
    ("Q14", 1, "Gaine tressée souple Ø 14, longueur 1 m", "Flexible braided sleeve, Ø 14, 1 m", "", ""),
    ("Q15", 1, "Joint brosse adhésif de 5 mm, brun, 1 m (haut des joues), et une tige ou un clou Ø 3 × 30 (axe du volet)", "5 mm self-adhesive brush seal, brown, 1 m (top of the linings), and a Ø 3 × 30 rod or nail (flap pin)", "", ""),
    ("Q16", 2, "Aimant de placard", "Cupboard magnet", "", ""),
    ("Q17", 6, "Feutre ou caoutchouc : quatre de 3 mm (pieds), deux de 2 mm (tampons)", "Felt or rubber pads: four 3 mm (feet), two 2 mm (stowed stops)", "", ""),
    ("Q18", 120, "Vis à bois 4 × 50 (assemblages dans le chant du 18)", "4 × 50 wood screws (joints into 18 mm edges)", "", ""),
    ("Q19", 140, "Vis à bois 4 × 25 (panneaux de 10, lattes, peaux)", "4 × 25 wood screws (10 mm panels, strips, skins)", "", ""),
    ("Q20", 2, "Colle à bois vinylique, 750 g", "PVA wood glue, 750 g", "", ""),
    ("Q21", 2, "Tasseau 20 × 20, longueur de 2 m", "20 × 20 batten, 2 m length", "", ""),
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
    from build123d import Align, Box, Cone, Cylinder, Polygon, Pos, RegularPolygon, Rot, chamfer, extrude
    C0 = (Align.CENTER, Align.CENTER, Align.MIN)
    LG = P.GAP + P.LIN - 0.5                               # longueur d'un moyeu, bride comprise
    csk = lambda x, y, z: Pos(x, y, 0) * Cylinder(2.25, 30, align=C0) + Pos(x, y, z - 2.2) * Cone(2.25, 4.45, 2.2, align=C0) + Pos(x, y, z) * Cylinder(4.45, 20, align=C0)
    # moyeu creux : bride a deux meplats, tourillon, entrees adoucies pour les cables
    big = extrude(Polygon(*P.FLANGE_POLY, align=None), P.FLANGE) + Cylinder((P.HUB_D - 0.5) / 2, LG, align=C0)
    big -= Cylinder(P.HUB_BORE / 2, 60, align=C0)
    big -= Pos(0, 0, LG - 3) * Cone(P.HUB_BORE / 2, P.HUB_BORE / 2 + 3, 3, align=C0)
    for a, b in P.HUB_SCREWS_G:
        big -= csk(a, b, P.FLANGE)
    # moyeu plein : trou M10, logement de l'ecrou au bout
    small = Cylinder(36, P.FLANGE, align=C0) + Cylinder((P.HUB_R - 0.5) / 2, LG, align=C0) - Cylinder(5.2, 60, align=C0)
    small -= Pos(0, 0, LG - 8.5) * extrude(RegularPolygon(17.4 / 2, 6, major_radius=False), 20)
    for a, b in P.HUB_SCREWS_D:
        small -= csk(a, b, P.FLANGE)
    spacer = Cylinder(10, 15, align=C0) - Cylinder(4.2, 30, align=C0)
    kn = Cylinder(20, 27, align=C0)
    kn = chamfer(kn.edges(), 1.5)
    for k in range(6):
        kn -= Rot(0, 0, 60 * k) * Pos(23, 0, 0) * Cylinder(6, 27, align=C0)
    kn -= Cylinder(6.2, 50, align=C0)
    kn -= Pos(0, 0, 17) * extrude(RegularPolygon(19.3 / 2, 6, major_radius=False), 20)
    # couvercle du canal, et cadre de la sortie des cables (il s'emboite dans la joue)
    lid = Box(2 * P.CW2 - 2, P.CTOP - 46.5, 3, align=C0)
    w, h = P.OUTLET[1][0] - P.OUTLET[0][0], P.OUTLET[2][1] - P.OUTLET[0][1]
    out = Box(w + 12, h + 4, 2, align=C0) + Box(w - 0.6, h - 0.6, 11, align=C0) - Box(w - 6, h - 6, 40, align=C0)
    # volet du cote droit : la plaque se pose face visible sur le plateau ; le support porte l'axe (tige Ø 3)
    fw, fl = 33.0, P.MOUTH[1] - 0.6 - P.FLAP[0]
    flap = Pos(fl / 2 + 0.6, 0, 0) * Box(fl - 1.2, fw, 3, align=C0) + Pos(2.5, 1.0, 0) * Box(5, 18.6, 3, align=C0) + Pos(0, 1.0, 3) * Rot(90, 0, 0) * Cylinder(3, 18.6) + Pos(0, 1.0, 0) * Box(3, 18.6, 3, align=C0)
    flap -= Pos(0, 0, 3) * Rot(90, 0, 0) * Cylinder(1.6, 60)
    hold = Box(P.FLAP[0] - P.MOUTH[0] + 3 - 0.2, P.CORE + P.LIN - 0.6, 12, align=C0)
    ox = (P.FLAP[0] - P.MOUTH[0] + 3 - 0.2) / 2 - 3                      # axe a 3 mm du bord avant du support
    hold -= Pos(ox, 0, 9) * Rot(90, 0, 0) * Cylinder(3.5, 19.4) + Pos(ox + 5, 0, 5.5) * Box(10, 19.4, 20, align=C0)
    hold -= Pos(ox, 0, 9) * Rot(90, 0, 0) * Cylinder(1.6, 60)
    rest = Box(6.8, P.CORE - 0.6, 8.8, align=C0)
    # gabarit : se pose sur le bord (haut du cote ou bas du flanc) ; avant-trous a 45 mm du bord
    A0, d = (Align.CENTER, Align.MIN, Align.MIN), P.PIN_U
    gab = Pos(d / 2, -6, 0) * Box(d + 32, 66, 6, align=A0) + Pos(d / 2, -6, 0) * Box(d + 32, 6, 16, align=A0)
    for x in (0, d):
        gab -= Pos(x, 45, 0) * Cylinder(2.1, 6, align=C0)
        gab -= Pos(x, 0, 0) * Rot(0, 0, 45) * Box(3, 3, 40)
        gab -= Pos(x, 60, 0) * Rot(0, 0, 45) * Box(3, 3, 40)
    for x in (d / 2 - 63, d / 2, d / 2 + 63):
        gab -= Pos(x, 28, 0) * Cylinder(14, 6, align=C0)
    return {"moyeu-creux": (big, 1), "moyeu-plein": (small, 1), "entretoise-rotule": (spacer, 1), "poignee-broche": (kn, 2), "couvercle-canal": (lid, 1), "sortie-cables": (out, 1), "volet": (flap, 1), "support-volet": (hold, 1), "cale-volet": (rest, 1), "gabarit-percage": (gab, 1)}


def do_prints():
    PRT.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(HERE.parent / "scale-model-1-5"))
    import bambu
    tmp = Path(tempfile.mkdtemp(prefix="foldcade-"))
    objs, spots = [], iter([(62, 198), (150, 210), (212, 215), (135, 133), (185, 133), (236, 151), (60, 114), (178, 92), (240, 210), (240, 235), (140, 40)])
    for n, (p, q) in printed().items():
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
            objs.append(dict(path=str(PRT / f"{n}.stl"), count=1, filaments=[1], assemble_index=[len(objs) + 1], pos_x=[float(x)], pos_y=[float(y)], pos_z=[0], print_params={"wall_loops": "5", "sparse_infill_density": "40%"}))
    (tmp / "plates.json").write_text(json.dumps(dict(plates=[dict(plate_name="Prototype en bois : moyeux, broches, câbles, volet, gabarit", need_arrange=False, objects=objs)])), encoding="utf-8")
    (m, pr), fil = bambu.write_profiles(tmp / "prof", colours=["#E0601F"], filament="Bambu PETG Basic @BBL A1")
    rc = bambu.run(["--load-settings", f"{m};{pr}", "--load-filaments", ";".join(map(str, fil)), "--load-assemble-list", tmp / "plates.json", "--curr-bed-type", "Textured PEI Plate",
                    "--slice", "0", "--debug", "2", "--outputdir", tmp, "--export-3mf", "out.3mf"], tmp / "log.txt")
    if rc or not (tmp / "out.3mf").exists():
        print((tmp / "log.txt").read_text(errors="replace")[-2500:])
        raise SystemExit(f"Bambu Studio : code {rc}")
    import re
    import zipfile
    dst = PRT / "FoldCade-prototype-bois_BambuLab-A1.3mf"
    dst.write_bytes((tmp / "out.3mf").read_bytes())
    s = zipfile.ZipFile(dst).read("Metadata/slice_info.config").decode()
    g = {k: re.search(rf'key="{k}" value="([^"]*)"', s).group(1) for k in ("prediction", "weight", "outside", "support_used")}
    g["warn"] = sorted({w for w in re.findall(r'<warning msg="([^"]+)"', s) if "timelapse" not in w})
    print("tranchage :", g)
    (VIEW / "print.json").write_text(json.dumps(g), encoding="utf-8")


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
