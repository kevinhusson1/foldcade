# SPDX-License-Identifier: CERN-OHL-P-2.0
# Attribution : FoldCade contributors
"""Trajet des cables, de l'interieur de la borne a l'etagere : forme du faisceau a chaque angle du retournement.

  python cables.py            calcule, controle et ecrit cables.json (environ 10 s)

Trois troncons, tous caches :
  1. dans la borne : un canal dans l'epaisseur du flanc gauche, puis le moyeu creux ; il tourne avec elle ;
  2. dans le creux du cote gauche : la partie libre, de la sortie du moyeu (point E) a l'attache (point Q) ;
     a chaque angle on cherche sa forme d'equilibre, flexion + poids, entre les lattes ;
  3. de l'attache a l'etagere : fixe.
Repere du plan : u vers l'avant, v vers le haut, origine sur l'axe, mm reels.
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from math import cos, degrees, hypot, pi, radians, sin, sqrt
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

import proto_model as P

OUT = Path(__file__).resolve().parent / "cables.json"
HALF = 7.5                                                # rayon du faisceau : six cables de 5 mm au plus
X_FREE = -(P.XG - 1.5)                                    # plan du faisceau dans le creux
X_CHANNEL = -(P.MI + 7.5)                                 # et dans le canal du flanc (fond 3 mm : le couvercle)
E = 40.0                                                  # le faisceau sort du moyeu ici, vers l'avant quand la borne est droite
Q, END = np.array(P.CLAMP), radians(-180 + P.CLAMP_DEG)   # attache fixe, et sens du faisceau a cet endroit
LENGTH = 463.0                                            # longueur libre entre E et Q
LO, HI, TOP = -175.0, 197.0, 20.0                         # lattes arriere, avant et haute
STIFF, WEIGHT = 1.5e4, 0.0022                             # N.mm2, N/mm


def rot(t):
    """Rotation de la borne : 0 debout, pi rangee (le haut part vers l'avant)."""
    return np.array([[cos(t), sin(t)], [-sin(t), cos(t)]])


def solve(length=LENGTH, stiff=STIFF, n=40, step=5.0):
    """[(angle, rayon mini, points)] de 0 a 180 degres."""
    h, out, psi, prev = length / n, [], None, 0.0
    walls = ((0, 1, LO + HALF), (0, -1, -(HI - HALF)), (1, -1, -(TOP - HALF)))

    def shape(ps, a):
        return np.vstack([a, a + np.cumsum(np.stack([np.cos(ps), np.sin(ps)], 1) * h, 0)])

    for t in np.radians(np.arange(0, 180.01, step)):
        a, a0 = rot(t) @ np.array([E, 0.0]), -t

        def energy(ps, kend):
            p, g, gp = shape(ps, a), np.zeros(n), np.zeros((n + 1, 2))
            e, w = np.concatenate([[ps[0] - a0], np.diff(ps), [END - ps[-1]]]), np.ones(n + 1)
            w[0] = w[-1] = 2
            en = stiff / (2 * h) * (w * e * e).sum() + WEIGHT * h * p[1:, 1].sum()
            gg = stiff / h * w * e
            g += gg[:-1] - gg[1:]
            gp[1:, 1] += WEIGHT * h
            d = p[-1] - Q
            en += kend * (d @ d) / 2
            gp[-1] += kend * d
            for ax, sg, lim in walls:
                x = np.maximum(0, lim - sg * p[1:-1, ax])
                en += 3 * (x ** 2).sum()
                gp[1:-1, ax] -= 6 * sg * x
            cs = np.cumsum(gp[:0:-1], 0)[::-1]
            return en, g + h * (-np.sin(ps) * cs[:, 0] + np.cos(ps) * cs[:, 1])

        run = lambda x, k, it: minimize(energy, x, args=(k,), jac=True, method="L-BFGS-B", options=dict(maxiter=it))
        if psi is None:                                   # premiere position : plusieurs formes de depart, on garde la moins tendue
            s = np.linspace(0, 1, n)
            r = min((run(run(a0 + (END - a0) * s + b * np.sin(2 * pi * s), 0.05, 200).x, 400 / h, 700) for b in (-1.0, -0.4, 0.4, 1.0)), key=lambda q: q.fun)
        else:
            r = run(psi - (t - prev) * np.linspace(1, 0, n), 400 / h, 700)
        psi, prev = r.x, t
        p = shape(psi, a)
        assert hypot(*(p[-1] - Q)) < 2.5, "faisceau trop court"
        k = np.abs(np.concatenate([[2 * (psi[0] - a0)], np.diff(psi), [2 * (END - psi[-1])]])).max() / h
        out.append((degrees(t), 1 / k, p))
    return out


def s_bend(x0, x1, length):
    """Passage d'un plan a l'autre en deux arcs egaux : (rayon, fonction position -> x)."""
    h = abs(x1 - x0)
    r = (length ** 2 + h ** 2) / (4 * h)
    sg = np.sign(x1 - x0)

    def x(d):
        e = min(d, length - d)
        off = r - sqrt(max(r * r - e * e, 0))
        return x0 + sg * off if d < length / 2 else x1 - sg * off
    return r, x


def arcade_path():
    """Troncon 1, borne droite : points (x, u, v), de la sortie E vers l'interieur, et rayons."""
    c0 = P.CU + P.CR
    r, x = s_bend(X_FREE, X_CHANNEL, E - c0 - 4)
    pts = [(x(d), E - d, 0.0) for d in np.linspace(0, E - c0 - 4, 14)]
    pts += [(X_CHANNEL, c0 - P.CR * cos(a), P.CR - P.CR * sin(a)) for a in np.linspace(pi / 2, 0, 9)]
    pts += [(X_CHANNEL, P.CU, 82.0), (X_CHANNEL + 9, P.CU, 108.0), (X_CHANNEL + 28, P.CU - 3, 135.0), (-300, P.CU - 20, 160.0), (-240, P.CU - 22, 168.0), (-150, P.CU, 162.0), (-75, P.CU + 28, 156.0), (-42, P.CU + 44, 166.0)]
    return pts, dict(moyeu=round(r), canal=round(P.CR))


def cabinet_path():
    """Troncon 3 : points (x, u, v), de l'attache Q vers l'etagere, et rayons."""
    r, a0 = 45.0, radians(P.CLAMP_DEG)                    # la pente s'annule en tournant de CLAMP_DEG
    pts = [(X_FREE, Q[0] - r * (sin(a0) - sin(a)), Q[1] - r * (cos(a) - cos(a0))) for a in np.linspace(a0, 0, 7)]
    u, v = pts[-1][1:]
    k, x = s_bend(X_FREE, -330.0, 110.0)
    pts += [(x(d), u - d, v + 9 * min(1, d / 70)) for d in np.linspace(10, 110, 9)]
    return pts + [(-318, u - 125, v + 12), (-304, u - 142, v + 20)], dict(attache=round(r), sortie=round(k))


CASES = [("retenu", LENGTH, STIFF), ("2 cm trop long", LENGTH + 20, STIFF), ("2 cm trop court", LENGTH - 20, STIFF),
         ("très souple", LENGTH, 4e3), ("raide", LENGTH, 4e4), ("souple et 2 cm trop long", LENGTH + 20, 4e3)]


def _case(c):
    main_ = c[0] == CASES[0][0]
    r = solve(c[1], c[2], n=40 if main_ else 28, step=5.0 if main_ else 10.0)
    return c[0], min(x[1] for x in r), r


def main():
    with ProcessPoolExecutor(6) as ex:
        res = list(ex.map(_case, CASES))
    for n, radius, r in res:
        q = np.vstack([p for *_, p in r])
        print(f"{n:26s} rayon mini {radius:4.0f} mm ; de {q[:, 0].min():.0f} à {q[:, 0].max():.0f} mm de l'axe, haut {q[:, 1].max():.0f}")
    best, (m, rm), (c, rc) = res[0][2], arcade_path(), cabinet_path()
    print("parties fixes :", rm, rc)
    OUT.write_text(json.dumps(dict(length=LENGTH, E=E, Q=Q.tolist(), cases=[dict(n=n, r=round(r, 1)) for n, r, _ in res], fixed={**rm, **rc}, arcade=np.round(m, 1).tolist(), cabinet=np.round(c, 1).tolist(),
                                   angles=[round(a) for a, *_ in best], radius=[round(r) for _, r, _ in best], paths=[np.round(p, 1).tolist() for *_, p in best]), separators=(",", ":")), encoding="utf-8", newline="\n")
    return 0 if min(r for _, r, _ in res) >= 45 else 1


if __name__ == "__main__":
    sys.exit(main())
