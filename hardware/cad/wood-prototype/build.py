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
VIEW = ROOT / "docs" / "viewer" / "iter-0014"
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
    K = dict(axY=P.AXY, axZ=P.AXZ, travel=P.TRAVEL, plate=P.PLATE_TRAVEL, hx=P.HGX, hz=P.HGZ, scr=[*map(float, np.array(P.K1) + P.sd * 220 + P.sn * (P.t + 2.4)), *map(float, P.sd)],
             bolt=[*map(float, P.BOLT_DIR)], sa=P.STRUT_A, sb=P.STRUT_B, xg=P.XG, slot=P.SLOT, loop=dict(a=L["angles"], r=L["radius"], p=[[round(c) for q in p[::2] for c in q] for p in L["paths"]]))
    (VIEW / "model.js").write_text("/* genere par hardware/cad/wood-prototype/build.py ; CERN-OHL-P-2.0, FoldCade contributors */\n"
                                   f"window.FC_MODEL={json.dumps(dict(k=K, parts=parts), ensure_ascii=False, separators=(',', ':'))};\n", encoding="utf-8", newline="\n")
    print(f"visionneuse : {len(parts)} pièces, {tris} triangles, {(VIEW / 'model.js').stat().st_size / 1e3:.0f} ko")


HARDWARE = [
    # ref, qte, fr, en, variante fr, variante en
    ("Q1", 4, "Vis M12 × 55 tête fraisée, classe 8.8 ou 10.9 : 2 posées, 2 de rechange", "M12 × 55 countersunk screws, class 8.8 or 10.9: 2 fitted, 2 spare", "", ""),
    ("Q2", 2, "Écrou bas M12 (6 mm) + rondelle plate, frein-filet", "M12 thin nut (6 mm) + flat washer, threadlocker", "", ""),
    ("Q3", 2, "Boulon M12 × 70 tête hexagonale (broche de blocage)", "M12 × 70 hex bolt (locking pin)", "", ""),
    ("Q4", 2, "Vérin à gaz 250 N, 585 mm sorti, course 250 mm, embouts à rotule", "250 N gas strut, 585 mm extended, 250 mm stroke, ball socket ends", "Force à choisir après pesée", "Choose the force after weighing"),
    ("Q5", 4, "Rotule à vis M8 et écrou, centre de la bille à 11 mm au plus de l'appui", "M8 ball stud and nut, ball centre at most 11 mm from its shoulder", "", ""),
    ("Q6", 6, "Charnière à ailes plates de 60 mm, ouverture 270°, + vis 3 × 16", "60 mm flat hinge, opening to 270°, + 3 × 16 screws", "Hettich Selekta Pro 2000, version 270°", "Hettich Selekta Pro 2000, 270° version"),
    ("Q7", 1, "Paire de coulisses à billes 300 mm, épaisseur 12,7 mm, sortie totale", "Pair of 300 mm ball-bearing slides, 12.7 mm thick, full extension", "Modèle 45 kg si disponible", "45 kg model if available"),
    ("Q8", 1, "Targette plate de 55 à 60 mm, tige Ø 8", "Flat barrel bolt, 55 to 60 mm, Ø 8 rod", "", ""),
    ("Q9", 4, "Vis M4 et rondelle pour la fixation VESA, longueur selon l'écran (souvent 30 mm)", "M4 screw and washer for the VESA mount, length to suit the monitor (often 30 mm)", "", ""),
    ("Q10", 4, "Petite équerre 20 × 20 (cadre de l'écran)", "Small 20 × 20 angle bracket (screen frame)", "", ""),
    ("Q11", 2, "Collier de câbles à visser, largeur 40 mm", "Screw-on cable clip, 40 mm wide", "", ""),
    ("Q12", 1, "Gaine tressée souple Ø 20, longueur 1 m", "Flexible braided sleeve, Ø 20, 1 m", "", ""),
    ("Q13", 2, "Aimant de placard", "Cupboard magnet", "", ""),
    ("Q14", 4, "Patin feutre ou caoutchouc de 3 mm", "3 mm felt or rubber pad", "", ""),
    ("Q15", 120, "Vis à bois 4 × 50 (assemblages dans le chant du 18)", "4 × 50 wood screws (joints into 18 mm edges)", "", ""),
    ("Q16", 100, "Vis à bois 4 × 25 (panneaux de 10 sur tasseaux)", "4 × 25 wood screws (10 mm panels onto battens)", "", ""),
    ("Q17", 1, "Colle à bois vinylique", "PVA wood glue", "", ""),
    ("Q18", 2, "Tasseau 20 × 20, longueur de 2 m", "20 × 20 batten, 2 m length", "", ""),
    ("Q19", 2, "Joint balai de 20 mm, 50 cm (facultatif : cache l'espace de 22 mm)", "20 mm brush strip, 50 cm (optional: hides the 22 mm gap)", "", ""),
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
    """Pieces imprimees d'aide au montage (build123d), posees sur leur face d'impression."""
    from build123d import Align, Box, Cylinder, Pos, RegularPolygon, Rot, chamfer, extrude
    C0 = (Align.CENTER, Align.CENTER, Align.MIN)
    R = P.RING
    bag = Cylinder(R["flange_d"] / 2, R["flange"], align=C0) + Cylinder(R["od"] / 2 - 0.1, R["flange"] + R["body"], align=C0) - Cylinder(R["bore"] / 2, 50, align=C0)
    kn = Cylinder(21, 22, align=C0)
    kn = chamfer(kn.edges(), 1.5)
    for k in range(6):
        kn -= Rot(0, 0, 60 * k) * Pos(24, 0, 0) * Cylinder(6, 22, align=C0)
    kn -= Cylinder(6.2, 50, align=C0)
    kn -= Pos(0, 0, 12) * extrude(RegularPolygon(19.3 / 2, 6, major_radius=False), 20)
    # gabarit : se pose sur le bord (haut du cote ou bas du flanc) ; avant-trous a 45 mm du bord
    A0 = (Align.CENTER, Align.MIN, Align.MIN)
    gab = Pos(100, -6, 0) * Box(232, 66, 6, align=A0) + Pos(100, -6, 0) * Box(232, 6, 16, align=A0)
    for x in (0, 200):
        gab -= Pos(x, 45, 0) * Cylinder(2.1, 6, align=C0)
        gab -= Pos(x, 0, 0) * Rot(0, 0, 45) * Box(3, 3, 40)
        gab -= Pos(x, 60, 0) * Rot(0, 0, 45) * Box(3, 3, 40)
    for x in (35, 100, 165):
        gab -= Pos(x, 28, 0) * Cylinder(14, 6, align=C0)
    # goulotte : dans la fente du flanc gauche, elle fait passer les cables de l'interieur a l'espace technique, rayon 50
    from math import acos, sin
    from build123d import Polygon
    w, h = P.SLOT[2] - P.SLOT[0] - 0.6, P.SLOT[3] - P.SLOT[1] - 0.6
    ph = acos(1 - 37 / 100)
    arc = [(50 * np.sin(a), -9.5 + 50 * (1 - np.cos(a))) for a in np.linspace(0, ph, 14)]
    end = arc[-1]
    arc += [(end[0] + 50 * (np.sin(ph) - np.sin(a)), end[1] + 50 * (np.cos(a) - np.cos(ph))) for a in np.linspace(ph, 0, 14)[1:]]
    line = np.array([(-30, arc[0][1]), *arc, (arc[-1][0] + 30, arc[-1][1])])             # le long de la fente (haut vers bas), a travers l'epaisseur
    line[:, 0] += h / 2 - arc[-1][0] / 2
    tan = np.gradient(line, axis=0)
    nor = np.stack([-tan[:, 1], tan[:, 0]], 1) / np.hypot(*tan.T)[:, None]
    ring = [tuple(q) for q in line + 8.5 * nor] + [tuple(q) for q in (line - 8.5 * nor)[::-1]]
    area = sum(ring[i - 1][0] * ring[i][1] - ring[i][0] * ring[i - 1][1] for i in range(len(ring)))
    ring = ring if area > 0 else ring[::-1]
    gou = Pos(h / 2, 9, 0) * Box(h, 18, w, align=C0) - Pos(0, 0, 3.6) * extrude(Polygon(*ring, align=None), w - 7.2)
    return {"bague-axe": (bag, 2), "poignee-broche": (kn, 2), "gabarit-percage": (gab, 1), "passe-cables": (gou, 1)}


def do_prints():
    PRT.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(HERE.parent / "scale-model-1-5"))
    import bambu
    tmp = Path(tempfile.mkdtemp(prefix="foldcade-"))
    objs, spots = [], iter([(30, 130), (80, 130), (30, 190), (90, 190), (125, 50), (160, 140)])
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
    (tmp / "plates.json").write_text(json.dumps(dict(plates=[dict(plate_name="Prototype en bois : bagues, poignées, gabarit, goulotte", need_arrange=False, objects=objs)])), encoding="utf-8")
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
