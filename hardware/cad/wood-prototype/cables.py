# SPDX-License-Identifier: CERN-OHL-P-2.0
# Attribution : FoldCade contributors
"""Boucle de cables entre le meuble et la borne : forme du faisceau a chaque angle du retournement.

  python cables.py            calcule, controle et ecrit cables.json (environ 20 s)

Le faisceau vit dans l'espace technique de 22 mm, cote gauche, derriere le verin. Il sort de la borne par une
fente du flanc (point P, qui tourne avec elle) et il est attache au cote du meuble (point Q, fixe). A chaque
angle on cherche sa forme d'equilibre : flexion + poids, sans traverser l'axe, le verin, la cloison ni les cales.
Repere du plan : u vers l'avant, v vers le haut, origine sur l'axe, mm reels.
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from math import cos, degrees, hypot, pi, radians, sin
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

OUT = Path(__file__).resolve().parent / "cables.json"
P, Q, DOWN = np.array([-90.0, 130.0]), np.array([-70.0, -350.0]), radians(270)      # les deux attaches, faisceau vers le bas
LENGTH = 640.0                                            # longueur libre entre les deux attaches
HALF = 9.0                                                # demi-epaisseur du faisceau dans le plan
STRUT_B, STRUT_A, TUBE = np.array([0.0, 110.0]), np.array([120.0, -450.0]), 314.0    # verin : borne, meuble, longueur du tube
DIVIDER = (-23.0, -45.0, -372.0)                          # cloison en bois : u, haut, bas (epaisseur 10)
SHELF = -387.0                                            # dessus de l'etagere haute
STOP_U = 200.0
STIFF, WEIGHT, MARGIN = 1.5e4, 0.0022, 2.0                # N.mm2, N/mm, mm


def rot(t):
    """Rotation de la borne : 0 debout, pi rangee (le haut part vers l'avant)."""
    return np.array([[cos(t), sin(t)], [-sin(t), cos(t)]])


def obstacles(t):
    """Capsules (a, b, rayon) que le faisceau contourne."""
    b = rot(t) @ STRUT_B
    d = (b - STRUT_A) / hypot(*(b - STRUT_A))
    m = STRUT_A + d * TUBE
    mob, e = rot(t) @ np.array([-STOP_U, 0.0]), rot(t) @ np.array([10.0, 0.0])
    u, v0, v1 = DIVIDER
    return [((0, 0), (0, 0), 16.0), (b, b, 10.0), (b, m, 4.0), (m, STRUT_A, 9.0), (STRUT_A, STRUT_A, 10.0),
            ((-STOP_U - 5, -35), (-STOP_U + 5, -35), 22.0), ((STOP_U - 5, -35), (STOP_U + 5, -35), 22.0), (mob - e, mob + e, 16.0),
            ((u, v0), (u, v1), 5.0)]


def solve(length=LENGTH, stiff=STIFF, n=40, step=5.0):
    """[(angle, rayon mini, distance au verin, points)] de 0 a 180 degres. Le faisceau peut s'appuyer sur ce qui est fixe."""
    h, out, psi, prev = length / n, [], None, 0.0
    lo, hi, floor = -225.0, 237.0 - HALF, SHELF + HALF + MARGIN

    def shape(ps, a):
        return np.vstack([a, a + np.cumsum(np.stack([np.cos(ps), np.sin(ps)], 1) * h, 0)])

    for t in np.radians(np.arange(0, 180.01, step)):
        a, a0, a1 = rot(t) @ P, DOWN - t, DOWN
        obs = obstacles(t)
        A, B = (np.array([o[i] for o in obs], float) for i in (0, 1))
        rr = np.array([o[2] for o in obs]) + HALF + MARGIN
        AB = B - A
        ab2 = np.maximum((AB ** 2).sum(1), 1e-9)

        def away(q):
            s = np.clip(((q[:, None] - A) * AB).sum(2) / ab2, 0, 1)
            v = q[:, None] - (A + s[..., None] * AB)
            return v, np.hypot(v[..., 0], v[..., 1]) + 1e-9

        def energy(ps, kend):
            p, g, gp = shape(ps, a), np.zeros(n), np.zeros((n + 1, 2))
            e, w = np.concatenate([[ps[0] - a0], np.diff(ps), [a1 - ps[-1]]]), np.ones(n + 1)
            w[0] = w[-1] = 2
            E = stiff / (2 * h) * (w * e * e).sum() + WEIGHT * h * p[1:, 1].sum()
            gg = stiff / h * w * e
            g += gg[:-1] - gg[1:]
            gp[1:, 1] += WEIGHT * h
            d = p[-1] - Q
            E += kend * (d @ d) / 2
            gp[-1] += kend * d
            q = p[1:-1]
            v, D = away(q)
            pen = np.maximum(0, rr - D)
            E += 3 * (pen ** 2).sum()
            gp[1:-1] -= 6 * (pen[..., None] * v / D[..., None]).sum(1)
            for ax, sg, lim in ((0, 1, lo), (0, -1, -hi), (1, 1, floor)):
                x = np.maximum(0, lim - sg * q[:, ax])
                E += 3 * (x ** 2).sum()
                gp[1:-1, ax] -= 6 * sg * x
            cs = np.cumsum(gp[:0:-1], 0)[::-1]
            return E, g + h * (-np.sin(ps) * cs[:, 0] + np.cos(ps) * cs[:, 1])

        run = lambda x, k, it: minimize(energy, x, args=(k,), jac=True, method="L-BFGS-B", options=dict(maxiter=it))
        if psi is None:                                   # premiere position : plusieurs formes de depart, on garde la moins tendue
            s = np.linspace(0, 1, n)
            r = min((run(run(a0 + (a1 - a0) * s + b * np.sin(2 * pi * s), 0.05, 200).x, 400 / h, 700) for b in (-1.2, -0.6, 0.6, 1.2)), key=lambda q: q.fun)
        else:
            r = run(psi - (t - prev) * np.linspace(1, 0, n), 400 / h, 700)
        psi, prev = r.x, t
        p = shape(psi, a)
        assert hypot(*(p[-1] - Q)) < 2.5, "faisceau trop court"
        k = np.abs(np.concatenate([[2 * (psi[0] - a0)], np.diff(psi), [2 * (a1 - psi[-1])]])).max() / h
        q = p[1:-1]
        clear = (away(q)[1][:, 1:5] - rr[1:5] + MARGIN).min()       # au plus pres du verin, seule piece mobile du plan
        out.append((degrees(t), 1 / k, clear, p))
    return out


CASES = [("retenu", LENGTH, STIFF), ("3 cm trop long", LENGTH + 30, STIFF), ("2 cm trop court", LENGTH - 20, STIFF),
         ("très souple", LENGTH, 4e3), ("raide", LENGTH, 4e4), ("souple et 3 cm trop long", LENGTH + 30, 4e3)]


def _case(c):
    r = solve(c[1], c[2], n=40 if c is CASES[0] or c[0] == CASES[0][0] else 28, step=5.0 if c[0] == CASES[0][0] else 10.0)
    return c[0], min(x[1] for x in r), min(x[2] for x in r), r


def main():
    with ProcessPoolExecutor(6) as ex:
        res = list(ex.map(_case, CASES))
    for n, radius, clear, _ in res:
        print(f"{n:26s} rayon mini {radius:4.0f} mm, au plus près {clear:4.0f} mm du vérin")
    best = res[0][3]
    OUT.write_text(json.dumps(dict(length=LENGTH, P=P.tolist(), Q=Q.tolist(), cases=[dict(n=n, r=round(r, 1), c=round(c, 1)) for n, r, c, _ in res],
                                   angles=[round(a) for a, *_ in best], radius=[round(r) for _, r, _, _ in best],
                                   paths=[np.round(p, 1).tolist() for *_, p in best]), separators=(",", ":")), encoding="utf-8", newline="\n")
    return 0 if min(r for _, r, _, _ in res) >= 45 and min(c for _, _, c, _ in res) >= 15 else 1


if __name__ == "__main__":
    sys.exit(main())
