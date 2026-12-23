"""Maillages et cinematique communs a build.py, check.py et a la visionneuse."""
import pickle
from concurrent.futures import ProcessPoolExecutor
from math import cos, radians, sin
from pathlib import Path

import numpy as np

import foldcade_model as F

CACHE = Path(__file__).resolve().parent / "__pycache__" / "meshes.pkl"
TOL, ANG = 0.03, 0.25


def tess(part, tol=TOL, ang=ANG):
    v, f = part.tessellate(tol, ang)
    V = np.array([(p.X, p.Y, p.Z) for p in v])
    f = np.array(f, dtype=np.int64)
    key = np.round(V, 5)
    uniq, inv = np.unique(key, axis=0, return_inverse=True)
    f = inv.reshape(-1)[f]
    f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]
    return uniq, f


def _one(name):
    fn, _, _, up, *_ = F.CATALOG[name]
    p = fn()
    q = F.oriented(p, up)
    return name, dict(asm=tess(p), prt=tess(q), vol=p.volume, solids=len(p.solids()), valid=bool(p.is_valid))


def load(names=None, workers=6):
    """Construit (en parallele) ou relit les maillages ; cache invalide si le modele change."""
    src = max((Path(__file__).parent / n).stat().st_mtime for n in ("foldcade_model.py", "params.json", "meshes.py"))
    if CACHE.exists() and CACHE.stat().st_mtime > src:
        return pickle.loads(CACHE.read_bytes())
    order = sorted(F.CATALOG, key=lambda n: n not in ("corps", "tiroir", "ecran-masque", "fronton-masque"))
    with ProcessPoolExecutor(workers) as ex:
        out = dict(ex.map(_one, order))
    out = {n: out[n] for n in F.CATALOG}
    CACHE.parent.mkdir(exist_ok=True)
    CACHE.write_bytes(pickle.dumps(out))
    return out


# ---- transformations 3x4 (repere meuble)
def T(x=0, y=0, z=0):
    m = np.eye(4)
    m[:3, 3] = (x, y, z)
    return m


def RX(deg):
    a = radians(deg)
    m = np.eye(4)
    m[1:3, 1:3] = [[cos(a), -sin(a)], [sin(a), cos(a)]]
    return m


def RY(deg):
    a = radians(deg)
    m = np.eye(4)
    m[0, 0], m[0, 2], m[2, 0], m[2, 2] = cos(a), sin(a), -sin(a), cos(a)
    return m


def group_matrix(group, theta=0.0, s=0.0, doors=0.0, latch=0.0, cranB=0.0, cranR=0.0):
    """Matrice d'un groupe. theta : 0 borne, 180 range ; s : sortie du tiroir ; doors : angle ;
    latch/cran : recul des dents (mm)."""
    ax = T(0, F.AX_Y, F.AX_Z)
    if group == "module":
        return ax @ RX(theta)
    if group == "tiroir":
        return ax @ RX(theta) @ T(0, 0, s)
    if group == "plaque":
        return T(0, 0, F.plate_pos(theta))
    if group == "levier":
        piv = T(0, F.AX_Y - F.LD, F.AX_Z)
        return piv @ RX(-F.lever_angle(theta)) @ np.linalg.inv(piv)
    if group in ("porteD", "porteG"):
        sg = 1 if group == "porteD" else -1
        h = T(sg * F.HINGE_X, 0, F.HINGE_Z)
        return h @ RY(sg * doors) @ np.linalg.inv(h)
    if group == "loquet":
        return T(0, 0, -latch)
    if group == "cranB":
        return T(0, 0, -cranB)
    if group == "cranR":
        return T(0, 0, cranR)
    return np.eye(4)
