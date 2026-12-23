# SPDX-License-Identifier: MIT
"""Debit : range les planches rectangulaires dans des panneaux du commerce (coupes de bord a bord)."""
import numpy as np

import proto_model as P

SHEET, KERF = (2500.0, 1220.0), 4.0


def cut_list():
    """[(ref, fr, en, epaisseur, a, b, quantite)] ; a >= b."""
    out = {}
    for n, p in P.PARTS.items():
        if p["col"] != "bois":
            continue
        a, b = np.ptp(np.array(p["poly"]), axis=0)
        th = p["t"]
        if p["ref"] == "patin":
            th = 10.0
        if p["ref"] == "tasseau":
            a, b, th = max(a, b), 20.0, 20.0
        a, b = (a, b) if a >= b else (b, a)
        k = (p["ref"], th, round(a, 1), round(b, 1))
        out.setdefault(k, [p["fr"], p["en"], 0])[2] += 1
    rows = [(k[0], v[0], v[1], k[1], k[2], k[3], v[2]) for k, v in out.items()]
    return sorted(rows, key=lambda r: (-r[3] if r[3] != 20 else 0, -r[4] * r[5]))


def nest(th):
    """Guillotine gloutonne ; plusieurs ordres essayes, on garde le meilleur."""
    items = [(r[0], r[4], r[5]) for r in cut_list() if r[3] == th for _ in range(r[6])]
    best = None
    rng = np.random.default_rng(3)
    for trial in range(400):
        key = {0: lambda r: -r[1] * r[2], 1: lambda r: -r[1], 2: lambda r: -r[2]}.get(trial)
        order = sorted(items, key=key) if key else sorted(items, key=lambda r: -r[1] * r[2] * rng.uniform(0.5, 1.5))
        sheets, free = [], []
        for ref, a, b in order:
            cand = []
            for i, (s, x, y, w, h) in enumerate(free):
                for rot, (p, q) in enumerate(((a, b), (b, a))):
                    if p <= w + 1e-6 and q <= h + 1e-6:
                        cand.append((s, min(w - p, h - q), i, p, q))
            if not cand:
                sheets.append([])
                free.append((len(sheets) - 1, 0.0, 0.0, *SHEET))
                w, h = SHEET
                cand = [(len(sheets) - 1, 0, len(free) - 1, a, b)]
            s, _, i, p, q = min(cand)
            s, x, y, w, h = free.pop(i)
            sheets[s].append((ref, x, y, p, q))
            rw, rh = w - p - KERF, h - q - KERF
            if rw * h > rh * w:                               # garde la plus grande chute d'un seul tenant
                parts = [(x + p + KERF, y, rw, h), (x, y + q + KERF, p, rh)]
            else:
                parts = [(x, y + q + KERF, w, rh), (x + p + KERF, y, rw, q)]
            free += [(s, fx, fy, fw, fh) for fx, fy, fw, fh in parts if fw > 15 and fh > 15]
        last = max((x + p for _, x, y, p, q in sheets[-1]), default=0)
        score = (len(sheets), last)
        if best is None or score < best[0]:
            best = (score, sheets)
    return best[1]
