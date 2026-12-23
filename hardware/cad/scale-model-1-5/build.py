"""Exports de la maquette : STL orientes, STEP, projet Bambu Studio (A1), donnees de la visionneuse.

  python build.py stl step viewer glb 3mf report      (sans argument : tout)
Le projet .3mf demande Bambu Studio ; les autres exports sont independants.
"""
import base64
import json
import re
import shutil
import struct
import sys
import tempfile
import time
import zipfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

import foldcade_model as F
from meshes import load, tess

ROOT = F.HERE.parents[2]
OUT = ROOT / "hardware" / "3d-prints" / "scale-model-1-5"
VIEW = ROOT / "docs" / "viewer" / "iter-0013"
COL = {F.WOOD: "#C99F6F", F.DARK: "#2A2E34", F.ORANGE: "#E0601F"}
FIL = {F.WOOD: 1, F.DARK: 2, F.ORANGE: 3}


def base_name(n):
    return re.sub(r"-\d$", "", n) if n.startswith(("patin", "paumelle", "manette")) else n


# ------------------------------------------------------------------ eprouvette : vrais morceaux des pieces
def coupons():
    """Trois echantillons decoupes dans les vraies pieces, pour regler les jeux avant les grands plateaux."""
    c = F.core("R") & F.box(F.WI - 1, F.WC + 1, -84, 10, -13, 60)
    f = F.flank_right() & F.box(F.BUMP_TIP - 1, F.WM + 1, -10, F.VP + 5, -14, 50)
    d = F.door("R") & F.box(60, 90, F.HINGE_Y[1][0] - 12, F.DOOR_Y1 + 1, -10, 3)
    return {"test-flanc": (c, F.XP, F.WOOD), "test-module": (f, F.XN, F.WOOD), "test-porte": (d, F.ZP, F.WOOD)}


# plateaux 256 x 256 : (nom, couleur, [(piece, x, y, rotation 90)]) ; x, y = coin bas gauche
PLATES = [
    ("0 Éprouvette (à imprimer d'abord)", None, [("test-flanc", 20, 20, 0), ("test-module", 20, 90, 0), ("test-porte", 125, 20, 0), ("paumelle", 160, 25, 0),
                                                ("loquet", 20, 155, 0), ("tourillon-D", 125, 60, 0), ("pion-D", 145, 60, 0)]),
    ("1 Bois : flancs", F.WOOD, [("flanc-coeur-D", 10, 8, 0), ("flanc-coeur-G", 10, 110, 0),
                                 ("paumelle", 205, 20, 0), ("paumelle", 213, 20, 0), ("paumelle", 221, 20, 0), ("paumelle", 229, 20, 0)]),
    ("2 Bois : parements", F.WOOD, [("parement-D", 10, 8, 0), ("parement-G", 10, 110, 0)]),
    ("3 Bois : dos, traverse d'écran, commandes joueur 2", F.WOOD, [("dos-meuble", 10, 15, 0), ("traverse-vesa", 10, 208, 0), ("commandes-J2", 180, 30, 0)]),
    ("4 Bois : portes et pupitre", F.WOOD, [("porte-D", 8, 10, 0), ("porte-G", 96, 10, 0), ("dessus-bois", 186, 10, 1),
                                         ("taquet-D", 186, 165, 0), ("taquet-G", 203, 165, 0), ("couvre-joint-D", 8, 205, 0), ("couvre-joint-G", 96, 205, 0)]),
    ("5 Bois : plateau, dos du module, étagères", F.WOOD, [("plateau", 8, 4, 0), ("dos-module", 8, 96, 0), ("etagere-basse", 167, 8, 1), ("etagere-haute", 211, 8, 1)]),
    ("6 Bois : socle", F.WOOD, [("socle", 10, 20, 0), ("fond-couvercle", 10, 122, 0)]),
    ("7 Anthracite : corps de la borne, appareils", F.DARK, [("corps", 8, 8, 0), ("flanc-module-D", 8, 102, 0), ("console", 180, 8, 0), ("mini-pc", 180, 50, 0), ("hub-usb", 222, 50, 0),
                                                 ("manette", 180, 92, 0), ("manette", 214, 92, 0), ("patin", 180, 130, 0), ("patin", 194, 130, 0), ("patin", 208, 130, 0), ("patin", 222, 130, 0)]),
    ("8 Anthracite : pupitre et plaque", F.DARK, [("tiroir", 8, 6, 0), ("dessus-commandes", 8, 98, 0), ("plaque", 8, 148, 0)]),
    ("9 Anthracite : écran, cadre, masques", F.DARK, [("ecran", 8, 8, 0), ("cadre-ecran", 8, 98, 0), ("fronton-masque", 8, 192, 0), ("ecran-masque", 160, 8, 1)]),
    ("10 Orange : tout le mécanisme", F.ORANGE, [("levier-D", 10, 10, 0), ("levier-G", 10, 23, 0), ("lisere", 10, 36, 0), ("plaque-nez", 10, 42, 0),
                                                ("loquet", 10, 54, 0), ("cran-borne", 100, 54, 0), ("cran-range", 100, 68, 0), ("tourillon-D", 150, 54, 0),
                                                ("tourillon-G", 168, 54, 0), ("pion-D", 150, 72, 0), ("pion-G", 162, 72, 0), ("commandes-J1", 10, 88, 0),
                                                ("bouton-marche", 90, 90, 0), ("molette-volume", 104, 90, 0), ("ecran-fond", 10, 122, 0), ("fronton-fond", 10, 205, 0)]),
]


def stl_bytes(v, f):
    tri = v[f].astype("<f4")
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    rec = np.zeros(len(f), dtype=[("n", "<f4", 3), ("t", "<f4", (3, 3)), ("a", "<u2")])
    rec["n"], rec["t"] = n, tri
    return b"FoldCade contributors - CERN-OHL-P-2.0".ljust(80, b" ") + struct.pack("<I", len(f)) + rec.tobytes()


def printable():
    ms = load()
    out = {base_name(n): (d["prt"], F.CATALOG[n][2]) for n, d in ms.items()}
    for n, (p, up, col) in coupons().items():
        out[n] = (tess(F.oriented(p, up)), col)
    return out


def do_stl():
    d = OUT / "stl"
    d.mkdir(parents=True, exist_ok=True)
    prt = printable()
    for n, ((v, f), col) in prt.items():
        (d / f"{'test' if n.startswith('test') else col}_{n}.stl").write_bytes(stl_bytes(v, f))
    print(f"STL : {len(prt)} fichiers")


def _asm_part(n):
    from build123d import Color, Pos, export_brep
    fn, g, col, *_ = F.CATALOG[n]
    p = fn()
    if g in F.MODULE_GROUPS:
        p = Pos(0, F.AX_Y, F.AX_Z) * p
    elif g == "plaque":
        p = Pos(0, 0, F.plate_pos(0)) * p
    elif g == "levier":
        from build123d import Axis
        p = p.rotate(Axis((0, F.AX_Y - F.LD, F.AX_Z), (1, 0, 0)), -F.lever_angle(0))
    return p


def do_step():
    from build123d import Axis, Color, Compound, export_step
    kids = []
    for n, (_, _, col, _, fr, _) in F.CATALOG.items():
        p = _asm_part(n)
        p = Compound(p.solids())
        p.label, p.color = n, Color(COL[col])
        kids.append(p)
    a = Compound(label="FoldCade maquette 1-5", children=kids).rotate(Axis.X, 90)
    (OUT / "step").mkdir(parents=True, exist_ok=True)
    export_step(a, str(OUT / "step" / "foldcade-maquette-1-5.step"))
    print("STEP : ok")


def b64(a):
    return base64.b64encode(a.tobytes()).decode()


def _vmesh(n):
    return n, tess(F.CATALOG[n][0](), 0.08, 0.35)


def do_viewer():
    VIEW.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(6) as ex:
        ms = dict(ex.map(_vmesh, F.CATALOG))
    parts, tris = [], 0
    ref = load()
    for n, (_, g, col, _, fr, en) in F.CATALOG.items():
        v, f = ms[n]
        assert len(v) < 65536 and np.abs(v).max() < 320
        tris += len(f)
        parts.append(dict(n=n, g=g, c=col, fr=fr, en=en, g_=round(ref[n]["vol"] * 1.24e-3, 1), v=b64(np.round(v * 100).astype("<i2")), i=b64(f.astype("<u2"))))
    K = dict(axY=F.AX_Y, axZ=F.AX_Z, CR=F.CR, LD=F.LD, LA=F.LA, travel=F.TRAVEL, hx=F.HINGE_X, hz=F.HINGE_Z, HC=F.HC, WO=F.WO, D=F.C["D"], S=F.S,
             VTOP=F.VTOP, VP=F.VP, UF=F.UF, WM=F.WM, WF=F.WF, tongue=[F.M["tongue_u0"], F.NUB0, F.NUB1, F.TV0, F.TV1],
             vesa=[[round(float(c), 2) for c in F._scr_plane(F.SCL / 2, F.VN1 + 0.2).origin], [round(float(c), 4) for c in F._scr_plane(0, 0).z_dir], F.C["vesa"] / 2],
             push=[round(F.tongue_push(s), 3) for s in np.linspace(0, F.TRAVEL, 89)], stop=[F.M["stop_u"], F.M["stop_v"]],
             latch=[F.LATCH["foot"][1], F.LATCH["v0"]], cran=[F.CRAN["foot"][1], F.CRAN["v0"]], scr=[F.SCR_W, F.SCR_H])
    (VIEW / "model.js").write_text("/* genere par hardware/cad/scale-model-1-5/build.py ; CERN-OHL-P-2.0, FoldCade contributors */\n"
                                   f"window.FC_MODEL={json.dumps(dict(k=K, parts=parts), ensure_ascii=False, separators=(',', ':'))};\n", encoding="utf-8", newline="\n")
    print(f"visionneuse : {len(parts)} pièces, {tris} triangles, {(VIEW / 'model.js').stat().st_size / 1e6:.2f} Mo")


def do_glb():
    """Modele glTF binaire anime (metres, taille imprimee) : une animation « ranger-ouvrir ». Lames flexibles figees au repos."""
    from meshes import group_matrix
    ms, blob, views, acc, meshes, nodes = load(), bytearray(), [], [], [], []

    def push(arr, target=None, kind="SCALAR", ct=5126, mm=False):
        while len(blob) % 4:
            blob.append(0)
        views.append({"buffer": 0, "byteOffset": len(blob), "byteLength": arr.nbytes, **({"target": target} if target else {})})
        blob.extend(arr.tobytes())
        a = {"bufferView": len(views) - 1, "componentType": ct, "count": len(arr), "type": kind}
        if mm:
            two = arr.reshape(len(arr), -1)
            a |= {"min": two.min(0).tolist(), "max": two.max(0).tolist()}
        acc.append(a)
        return len(acc) - 1

    mats = [F.WOOD, F.DARK, F.ORANGE]
    lin = lambda h: [round((int(h[i:i + 2], 16) / 255) ** 2.2, 4) for i in (1, 3, 5)] + [1]
    materials = [{"name": m, "pbrMetallicRoughness": {"baseColorFactor": lin(COL[m]), "metallicFactor": 0, "roughnessFactor": 0.6}} for m in mats]
    groups = {}
    for n in F.CATALOG:
        v, f = ms[n]["asm"]
        pos, idx = push(v.astype("<f4"), 34962, "VEC3", mm=True), push(f.astype("<u4").reshape(-1), 34963, ct=5125)
        meshes.append({"name": n, "primitives": [{"attributes": {"POSITION": pos}, "indices": idx, "material": mats.index(F.CATALOG[n][2])}]})
        nodes.append({"name": n, "mesh": len(meshes) - 1})
        groups.setdefault(F.CATALOG[n][1], []).append(len(nodes) - 1)
    ez = lambda x: (lambda t: t * t * (3 - 2 * t))(min(1.0, max(0.0, x)))

    def state(q):
        door = ez(q / 0.9)
        return dict(doors=270 * door, theta=180 * (1 - ez((q - 1) / 1.8)), s=F.TRAVEL * ez((q - 3.2) / 0.8))

    q_of = lambda t: 4 - 4 * ez(t / 6) if t < 6 else 0.0 if t < 7 else 4 * ez((t - 7) / 6) if t < 13 else 4.0
    times = np.arange(0, 14.01, 0.1)
    tacc = push(times.astype("<f4"), kind="SCALAR", mm=True)
    samplers, channels, tops = [], [], []
    for g, kids in groups.items():
        mt = [group_matrix(g, **state(q_of(t))) for t in times]
        tr = np.array([m[:3, 3] for m in mt], "<f4")
        qu = np.array([_quat(m[:3, :3]) for m in mt])
        for i in range(1, len(qu)):
            if np.dot(qu[i], qu[i - 1]) < 0:
                qu[i] *= -1
        nodes.append({"name": "groupe-" + g, "children": kids, "translation": [float(c) for c in tr[0]], "rotation": [float(c) for c in qu[0]]})
        tops.append(len(nodes) - 1)
        if np.ptp(tr, axis=0).max() > 1e-4 or np.ptp(qu, axis=0).max() > 1e-5:
            for arr, path, kind in ((tr, "translation", "VEC3"), (qu.astype("<f4"), "rotation", "VEC4")):
                samplers.append({"input": tacc, "output": push(arr, kind=kind), "interpolation": "LINEAR"})
                channels.append({"sampler": len(samplers) - 1, "target": {"node": tops[-1], "path": path}})
    nodes.append({"name": "FoldCade 1:5", "scale": [0.001] * 3, "children": tops})
    while len(blob) % 4:
        blob.append(0)
    js = {"asset": {"version": "2.0", "generator": "FoldCade build.py", "copyright": "FoldCade contributors, CERN-OHL-P-2.0"}, "scene": 0, "scenes": [{"nodes": [len(nodes) - 1]}],
          "nodes": nodes, "meshes": meshes, "materials": materials, "accessors": acc, "bufferViews": views, "buffers": [{"byteLength": len(blob)}],
          "animations": [{"name": "ranger-ouvrir", "samplers": samplers, "channels": channels}]}
    j = json.dumps(js, separators=(",", ":"), ensure_ascii=False).encode()
    j += b" " * (-len(j) % 4)
    data = struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(blob)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(blob), b"BIN\0") + bytes(blob)
    out = OUT / "gltf" / "foldcade-maquette-1-5.glb"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
    print(f"GLB : {len(data) / 1e6:.2f} Mo, {len(channels)} pistes, {times[-1]:.0f} s")


def _quat(m):
    """Quaternion (x, y, z, w) d'une rotation autour de x ou de y."""
    from math import atan2, cos, sin
    if abs(m[0, 0] - 1) < 1e-9:
        a = atan2(m[2, 1], m[1, 1]) / 2
        return [sin(a), 0, 0, cos(a)]
    a = atan2(m[0, 2], m[0, 0]) / 2
    return [0, sin(a), 0, cos(a)]


PLATE_EN = ["0 Test pieces (print first)", "1 Wood: sides", "2 Wood: outer skins", "3 Wood: back, screen crossbar, player 2 controls", "4 Wood: doors and panel top",
            "5 Wood: deck, module back, shelves", "6 Wood: base", "7 Charcoal: arcade body, devices", "8 Charcoal: panel and plate", "9 Charcoal: monitor, frame, masks", "10 Orange: the whole mechanism"]


def do_report():
    """Resultats de check.py et du tranchage, lus par la visionneuse."""
    rd = lambda n: json.loads((VIEW / n).read_text(encoding="utf-8")) if (VIEW / n).exists() else []
    pr = [{**r, "fr": r["name"], "en": e} for r, e in zip(rd("print.json"), PLATE_EN)]
    (VIEW / "report.js").write_text("window.FC_REPORT=" + json.dumps(dict(checks=rd("checks.json"), print=pr), ensure_ascii=False, indent=1) + ";\n", encoding="utf-8", newline="\n")
    print("rapport : ok")


def do_3mf():
    import bambu
    prt = printable()
    tmp = Path(tempfile.mkdtemp(prefix="foldcade-"))
    t0 = time.time()
    plates, names, k = [], [], 0
    for title, col, items in PLATES:
        objs, boxes = [], []
        for n, x, y, rot in items:
            (v, f), c = prt[n]
            if rot:
                v = np.stack([-v[:, 1], v[:, 0], v[:, 2]], axis=1)
            sz = np.ptp(v, axis=0)
            for (bx, by, bw, bh, bn) in boxes:
                assert x >= bx + bw + 1.5 or bx >= x + sz[0] + 1.5 or y >= by + bh + 1.5 or by >= y + sz[1] + 1.5, f"{title}: {n} touche {bn}"
            assert x >= 3 and y >= 3 and x + sz[0] <= 253 and y + sz[1] <= 253, f"{title}: {n} hors plateau {x + sz[0]:.0f} {y + sz[1]:.0f}"
            assert not (x + sz[0] > 226 and y + sz[1] > 224), f"{title}: {n} dans la zone de l'A1 a eviter"
            boxes.append((x, y, sz[0], sz[1], n))
            k += 1
            q = tmp / f"p{k:03d}.stl"
            q.write_bytes(stl_bytes(v, f))
            names.append(n)
            thin = n in ("levier-D", "levier-G", "loquet", "cran-borne", "cran-range", "tourillon-D", "tourillon-G", "pion-D", "pion-G", "paumelle")
            objs.append(dict(path=str(q), count=1, filaments=[FIL[col] if col else FIL[F.ORANGE]], assemble_index=[k], pos_x=[x + sz[0] / 2], pos_y=[y + sz[1] / 2], pos_z=[0],
                             print_params={"wall_loops": "4", "sparse_infill_density": "40%"} if thin else {}))
        plates.append(dict(plate_name=title, need_arrange=False, objects=objs))
    al = tmp / "plates.json"
    al.write_text(json.dumps(dict(plates=plates)), encoding="utf-8")
    (m, p), fil = bambu.write_profiles(tmp / "prof", colours=[COL[c] for c in (F.WOOD, F.DARK, F.ORANGE)])
    rc = bambu.run(["--load-settings", f"{m};{p}", "--load-filaments", ";".join(map(str, fil)), "--load-assemble-list", al, "--curr-bed-type", "Textured PEI Plate",
                    "--slice", "0", "--debug", "2", "--outputdir", tmp, "--export-3mf", "out.3mf"], tmp / "log.txt")
    if rc or not (tmp / "out.3mf").exists():
        print((tmp / "log.txt").read_text(errors="replace")[-3000:])
        raise SystemExit(f"Bambu Studio : code {rc} ({tmp})")
    OUT.mkdir(parents=True, exist_ok=True)
    dst = OUT / "FoldCade-maquette-1-5_BambuLab-A1.3mf"
    rep, imgs = [], {}
    with zipfile.ZipFile(tmp / "out.3mf") as zi, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zo:
        for it in zi.namelist():
            data = zi.read(it)
            if it == "Metadata/model_settings.config":
                s = data.decode("utf-8")
                s = re.sub(r'value="assemble_(\d+)"', lambda q: f'value="{names[int(q.group(1)) - 1]}"', s)
                s = re.sub(r'value="p(\d+)_1"', lambda q: f'value="{names[int(q.group(1)) - 1]}"', s)
                data = s.encode("utf-8")
            elif it == "Metadata/slice_info.config":
                s = data.decode("utf-8")
                for b in re.findall(r"<plate>(.*?)</plate>", s, re.S):
                    g = lambda key: re.search(rf'key="{key}" value="([^"]*)"', b).group(1)
                    rep.append(dict(name=PLATES[int(g("index")) - 1][0], s=int(g("prediction")), g=float(g("weight")), outside=g("outside"), support=g("support_used"),
                                    warn=sorted({w for w in re.findall(r'<warning msg="([^"]+)"', b) if "timelapse" not in w})))
            elif re.fullmatch(r"Metadata/plate_\d+\.png", it):
                imgs[it] = data
            zo.writestr(it, data)
    (VIEW / "plates").mkdir(parents=True, exist_ok=True)
    for it, data in imgs.items():
        (VIEW / "plates" / Path(it).name).write_bytes(data)
    (VIEW / "print.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    for r in rep:
        print(f"{r['name']:45s} {r['s'] // 3600} h {r['s'] % 3600 // 60:02d}  {r['g']:6.1f} g  hors plateau={r['outside']} supports={r['support']} {r['warn']}")
    tot = [r for r in rep if not r["name"].startswith("0")]
    print(f"TOTAL hors éprouvette : {sum(r['s'] for r in tot) / 3600:.1f} h, {sum(r['g'] for r in tot):.0f} g ; fichier {dst.stat().st_size / 1e6:.1f} Mo ; tranchage {time.time() - t0:.0f} s")
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    todo = sys.argv[1:] or ["stl", "step", "viewer", "glb", "3mf", "report"]
    for t in todo:
        globals()[f"do_{t}"]()
