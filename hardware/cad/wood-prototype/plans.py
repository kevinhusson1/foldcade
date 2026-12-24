# SPDX-License-Identifier: CERN-OHL-P-2.0
# Attribution : FoldCade contributors
"""Plans cotes du prototype en bois (SVG au format A4 paysage), tires de proto_model.py."""
import json
from math import atan2, degrees

import numpy as np

import cables
import nesting
import proto_model as P

PW, PH = 297, 210
CSS = ("text{font-family:'Segoe UI',Arial,sans-serif;fill:#1c2226}.o{fill:#f3e3cc;stroke:#1c2226;stroke-width:.45}.h{fill:#fff;stroke:#1c2226;stroke-width:.35}"
       ".g{fill:#fbd9c6;stroke:#d2561a;stroke-width:.35}.b{fill:none;stroke:#45598a;stroke-width:.3;stroke-dasharray:1.6 1}.d{stroke:#59646b;stroke-width:.2;fill:none}.c{stroke:#d2561a;stroke-width:.2;stroke-dasharray:3 1 .6 1;fill:none}"
       ".k{fill:#30353c;fill-opacity:.12;stroke:#30353c;stroke-width:.35}")
num = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")


class Page:
    def __init__(self, title, note=""):
        self.title, self.note, self.e = title, note, []

    def view(self, x, y, k):
        """Origine papier du coin (0, 0) de la piece, echelle k (mm papier par mm reel) ; b vers le haut."""
        self.x, self.y, self.k = x, y, k
        return self

    def p(self, a, b):
        return self.x + a * self.k, self.y - b * self.k

    def poly(self, pts, cls="o"):
        self.e.append(f'<polygon class="{cls}" points="{" ".join("%.2f,%.2f" % self.p(*q) for q in pts)}"/>')

    def rect(self, a0, b0, a1, b1, cls="o"):
        self.poly([(a0, b0), (a1, b0), (a1, b1), (a0, b1)], cls)

    def hole(self, a, b, d, lab=None, dx=2, dy=-2, anchor="start"):
        x, y = self.p(a, b)
        r = d / 2 * self.k
        self.e.append(f'<circle class="h" cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}"/><path class="c" d="M{x - r - 1.5:.2f} {y:.2f}h{2 * r + 3:.2f}M{x:.2f} {y - r - 1.5:.2f}v{2 * r + 3:.2f}"/>')
        if lab:
            self.text(x + dx, y + dy, lab, 2.9, anchor)

    def text(self, x, y, s, size=3.2, anchor="start", bold=False, rot=0, color=None):
        s = str(s).replace("&", "&amp;").replace("<", "&lt;")
        self.e.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" text-anchor="{anchor}"{" font-weight=\"600\"" if bold else ""}{f" style=\"fill:{color}\"" if color else ""}'
                      f'{f" transform=\"rotate({rot} {x:.2f} {y:.2f})\"" if rot else ""}>{s}</text>')

    def dim(self, q0, q1, off, lab=None, size=2.9):
        """Cote entre deux points, decalee de off mm papier (a gauche du sens q0 -> q1)."""
        a, b = np.array(self.p(*q0)), np.array(self.p(*q1))
        d = (b - a) / (np.hypot(*(b - a)) or 1)
        n = np.array([d[1], -d[0]])
        A, B = a + n * off, b + n * off
        s = np.sign(off) or 1
        for r, R in ((a, A), (b, B)):
            u = r + n * s * 0.8
            v = R + n * s * 1.2
            self.e.append(f'<path class="d" d="M{u[0]:.2f} {u[1]:.2f}L{v[0]:.2f} {v[1]:.2f}"/>')
        L = np.hypot(*(B - A))
        ar = lambda o, e: f'M{(o + e * 1.8 + n * 0.55)[0]:.2f} {(o + e * 1.8 + n * 0.55)[1]:.2f}L{o[0]:.2f} {o[1]:.2f}L{(o + e * 1.8 - n * 0.55)[0]:.2f} {(o + e * 1.8 - n * 0.55)[1]:.2f}'
        self.e.append(f'<path class="d" d="M{A[0]:.2f} {A[1]:.2f}L{B[0]:.2f} {B[1]:.2f}{ar(A, d) if L > 5 else ""}{ar(B, -d) if L > 5 else ""}"/>')
        ang = degrees(atan2(d[1], d[0]))
        ang = ang - 180 if ang > 90.1 else ang + 180 if ang <= -90.1 else ang
        m = (A + B) / 2
        up = np.array([np.sin(np.radians(ang)), -np.cos(np.radians(ang))])
        m = m + up * 0.9
        lab = lab or num(np.hypot(q1[0] - q0[0], q1[1] - q0[1]))
        self.text(m[0], m[1], lab, size, "middle", rot=round(ang, 1))

    def svg(self, i, n, lang):
        foot = "FoldCade, prototype en bois, borne 32 pouces · cotes en mm · CERN-OHL-P-2.0, FoldCade contributors" if lang == "fr" else "FoldCade, wooden prototype, 32-inch arcade · dimensions in mm · CERN-OHL-P-2.0, FoldCade contributors"
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {PW} {PH}"><style>{CSS}</style><rect width="{PW}" height="{PH}" fill="#fff"/>'
                f'<text x="12" y="15" font-size="6.2" font-weight="600">{self.title}</text><text x="12" y="21" font-size="3.4" style="fill:#59646b">{self.note}</text>'
                f'<path class="d" d="M12 201H285"/><text x="12" y="205.5" font-size="2.8" style="fill:#59646b">{foot}</text><text x="285" y="205.5" font-size="2.8" text-anchor="end" style="fill:#59646b">{i} / {n}</text>{"".join(self.e)}</svg>')


def codes():
    """Une lettre par sorte de planche, dans l'ordre de la liste de debit."""
    out = {}
    for r in nesting.cut_list():
        n = len(out)
        out.setdefault(r[0], chr(65 + n) if n < 26 else "A" + chr(65 + n - 26))
    return out


def pages(lang):
    L = lambda fr, en: fr if lang == "fr" else en
    C, PT = codes(), P.PARTS
    nm = lambda ref: f"{C[ref]}. {next(p for p in PT.values() if p['ref'] == ref)[lang]}"
    LOOP = json.loads(cables.OUT.read_text(encoding="utf-8"))
    out = []

    def lines(g, x, y, rows, dy=6.0, size=3.6):
        for j, s in enumerate(rows):
            g.text(x, y + j * dy, s, size)

    z = lambda zz: zz + 500                                   # abscisse depuis le mur

    def arcade(g, th, strut=True, loop=True):
        """Borne, verin et cables vus de cote, th en degres."""
        a = np.radians(th)
        R = np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
        W = lambda q: (z(P.AXZ) + (R @ np.array(q, float))[0], P.AXY + (R @ np.array(q, float))[1])
        g.poly([W(q) for q in P.FLANK], "k")
        A = (z(P.AXZ + P.STRUT_A[0]), P.AXY + P.STRUT_A[1])
        if strut:
            b = W(P.STRUT_B)
            (x0, y0), (x1, y1) = g.p(*A), g.p(*b)
            m = 314 / np.hypot(b[0] - A[0], b[1] - A[1])
            g.e.append(f'<path d="M{x0:.2f} {y0:.2f}L{x0 + (x1 - x0) * m:.2f} {y0 + (y1 - y0) * m:.2f}" stroke="#d2561a" stroke-width="{18 * g.k:.2f}"/><path d="M{x0:.2f} {y0:.2f}L{x1:.2f} {y1:.2f}" stroke="#d2561a" stroke-width="{8 * g.k:.2f}"/>')
        if loop:
            pts = LOOP["paths"][LOOP["angles"].index(th)]
            d = "M" + "L".join("%.2f %.2f" % g.p(z(P.AXZ + u), P.AXY + v) for u, v in pts)
            g.e.append(f'<path d="{d}" stroke="#1f6f8b" stroke-width="{16 * g.k:.2f}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>')
        return W

    # 1. ensemble
    g = Page(L("Vue d'ensemble, de profil", "Overall side view"), L("À gauche, meuble fermé. À droite, en jeu. En gris la borne, en orange le vérin, le pupitre et la plaque, en bleu les câbles.", "Left, closed cabinet. Right, in play. Grey: the arcade. Orange: strut, panel and plate. Blue: the cables."))
    k = 0.094
    for x0, th, lab in ((62, 180, L("Fermé", "Closed")), (178, 0, L("En jeu", "In play"))):
        g.view(x0, 192, k)
        play = th == 0
        g.rect(0, P.FOOT, 482, P.H)
        g.rect(482, P.DOOR_Y0, 500, P.DOOR_Y1, "h") if not play else None
        for y in P.SHELF_TOP:
            g.rect(10, y - 18, 10 + P.SHELF_D, y, "h")
        arcade(g, th)
        pl = P.PLATE_TRAVEL if play else 0
        g.rect(z(P.PZ0 + pl), 0, z(P.PZ1 + pl), P.t, "g")
        if play:
            e = z(P.AXZ + P.TRAVEL)
            g.poly([(e + P.DU0, P.AXY - 25), (e + P.UF, P.AXY - 25), (e + P.UF, P.AXY + 22.4), (e, P.AXY + 45), (e + P.DU0, P.AXY + 45)], "g")
            g.dim((0, 0), (0, P.AXY + 792), 12)
            g.dim((e + P.UF - P.TRAVEL, P.AXY + 60), (e + P.UF, P.AXY + 60), 5)
            g.dim((z(P.PZ1), 0), (z(P.PZ1 + pl), 0), -5)
            g.dim((e + P.UF, 0), (e + P.UF, P.AXY + 22), -7, "927")
        else:
            g.dim((0, 0), (0, P.H), 12)
            g.dim((0, P.H), (500, P.H), 6)
            g.dim((500, 0), (500, P.AXY), -9)
        g.hole(z(P.AXZ), P.AXY, 24)
        x, y = g.p(250, P.H if th else P.AXY + 792)
        g.text(x, y - 13, lab, 4.2, "middle", True)
    out.append(g)

    # 2. debit
    sheets = [(18, s) for s in nesting.nest(18.0)] + [(10, s) for s in nesting.nest(10.0)]
    n18, n10 = sum(q[0] == 18 for q in sheets), sum(q[0] == 10 for q in sheets)
    g = Page(L(f"Plan de débit : {len(sheets)} panneaux de 2500 × 1220", f"Cutting plan: {len(sheets)} sheets of 2500 × 1220"), L(f"Contreplaqué peuplier : {n18} panneaux de 18 mm, {n10} de 10 mm, dont un à moitié et un à peine entamé. Trait de scie compté : 4 mm.", f"Poplar plywood: {n18} sheets of 18 mm, {n10} of 10 mm, one half used and one barely started. Saw kerf allowed: 4 mm."))
    k = 0.054
    for (x0, y0), (th, s) in zip([(12, 97), (152, 97), (12, 178), (152, 178)], sheets):
        g.view(x0, y0, k)
        g.rect(0, 0, *nesting.SHEET, "h")
        x, y = g.p(0, nesting.SHEET[1])
        g.text(x, y - 1.8, L(f"Épaisseur {th} mm", f"{th} mm thick"), 3.4, bold=True)
        for ref, a, b, p, q in s:
            g.rect(a, b, a + p, b + q)
            x, y = g.p(a + p / 2, b + q / 2)
            big = min(p, q) > 200
            if 90 < min(p, q) <= 200:
                g.text(x, y + 1, f"{C[ref]}  {num(p)} × {num(q)}" if p >= q else C[ref], 2.6, "middle")
            elif min(p, q) >= 45:
                g.text(x, y + (0.4 if big else 0.9), C[ref], 4.2 if big else 2.5, "middle", True)
            if big and p > 250:
                g.text(x, y + 4, f"{num(p)} × {num(q)}", 2.5, "middle")
    g.text(12, 187, L("Faites débiter les grands rectangles en magasin. Les flancs se découpent ensuite à la scie sauteuse. Les petites pièces sans lettre se tirent des chutes.",
                      "Have the large rectangles cut at the store. Then cut the flanks with a jigsaw. Small parts without a letter come from offcuts."), 3.4)
    g.text(12, 193, L("Achetez l'écran avant de couper : la fenêtre du cadre et la place de la traverse en dépendent.", "Buy the monitor before cutting: the frame opening and the crossbar position depend on it."), 3.4, color="#d2561a")
    out.append(g)

    # 3. liste de debit
    g = Page(L("Liste de débit", "Cut list"), L("Cotes finies, en mm.", "Finished sizes, in mm."))
    rows = nesting.cut_list()
    half = (len(rows) + 1) // 2
    for i, (ref, fr, en, th, a, b, q) in enumerate(rows):
        x, y = 12 + (i // half) * 139, 34 + (i % half) * 8.6
        if i % half == 0:
            for dx, s in ((8, L("Pièce", "Part")), (76, L("Longueur × largeur", "Length × width")), (110, L("Ép.", "Thk.")), (123, L("Nb", "Qty"))):
                g.text(x + dx, y - 6, s, 2.9, color="#59646b")
        g.text(x, y, C[ref], 4, bold=True, color="#d2561a")
        g.text(x + 8, y, fr if lang == "fr" else en, 3.4)
        g.text(x + 76, y, f"{num(a)} × {num(b)}", 3.5)
        g.text(x + 110, y, num(th), 3.5)
        g.text(x + 123, y, q, 3.5, bold=True)
        g.e.append(f'<path class="d" d="M{x} {y + 2.4}h131" stroke-opacity=".4"/>')
    out.append(g)

    # 4. cote du meuble
    c = PT["cote-G"]
    w, h = c["poly"][2]
    ax, py, st = c["holes"]
    yb = P.AXY - P.FOOT
    g = Page(f"{nm('cote')} (× 2)", L("Vu de l'intérieur, chant avant à gauche. L'autre est son miroir. L'axe, la broche et les cales sont sur une ligne à 45 mm du haut.", "Seen from inside, front edge on the left. The other one is mirrored. Axle, pin and blocks sit on a line 45 mm from the top."))
    g.view(62, 194, 0.153)
    g.rect(0, 0, w, h)
    for y in P.SHELF_TOP:
        g.rect(w - P.SHELF_D, y - 18 - P.FOOT, w, y - P.FOOT, "b")
    g.rect(0, P.FLOOR0 - P.FOOT, w, P.FLOOR1 - P.FOOT, "b")
    for u in (-P.BLOCK_U, P.BLOCK_U):
        ca = ax[0] - u
        g.poly([(ca - 25 + a, yb - 55 + b) for a, b in P.cut_rect(50, 40, 12)], "g")
    dv = ax[0] - (cables.DIVIDER[0])
    g.rect(dv - 5, yb - 372, dv + 5, yb - 45, "g")
    cl = P.side(*P.CLAMP)
    g.rect(cl[0] - 20, cl[1] - 5, cl[0] + 20, cl[1] + 5, "g")
    for q in (ax, py, st):
        g.hole(*q[:3])
    g.dim((0, h), (ax[0], h), 5)
    g.dim((0, h), (py[0], h), 11)
    g.dim((0, h), (w, h), 17)
    g.dim((w, 0), (w, h), -13)
    g.dim((w, yb), (w, h), -5)
    g.dim((0, st[1]), (0, h), 5)
    g.dim((0, st[1]), (st[0], st[1]), -5)
    g.dim((cl[0], cl[1]), (w, cl[1]), 0.01)
    for y in P.SHELF_TOP:
        g.dim((w - P.SHELF_D, 0), (w - P.SHELF_D, y - P.FOOT), 4 if y < 400 else 9)
    lines(g, 168, 42, L([f"Trou d'axe : Ø {num(ax[2])}, traversant (bague imprimée).", f"Trou de broche : Ø {num(py[2])}, à percer borne en place,", "à travers le côté, la cale et le flanc en une seule fois.",
                         f"Rotule du vérin : Ø {num(st[2])}, à {num(st[0])} mm du chant avant", f"et {num(h - st[1])} mm du haut.", "",
                         "En orange, les pièces collées et vissées :", "• deux cales de 50 × 40 × 18, coins abattus de 12 mm,", f"  dessus à {num(15 + P.H - P.AXY)} mm du haut du côté ;",
                         "• côté gauche seulement : la cloison (10 × 18 × 327),", f"  axe à {num(dv)} mm du chant avant, de 90 à 417 mm du haut ;", f"• côté gauche seulement : le collier des câbles,", f"  à {num(cl[0])} mm du chant avant et {num(h - cl[1])} mm du haut.", "",
                         "En bleu : le fond et les deux étagères, vissés à travers", "le côté. Cotes des étagères : du bas du côté au dessus", "de la planche."],
                        [f"Axle hole: Ø {num(ax[2])}, through (printed bushing).", f"Pin hole: Ø {num(py[2])}, drilled with the arcade in place,", "through side, block and flank in one go.",
                         f"Strut ball stud: Ø {num(st[2])}, {num(st[0])} mm from the front edge", f"and {num(h - st[1])} mm from the top.", "",
                         "In orange, the glued and screwed parts:", "• two 50 × 40 × 18 blocks, corners cut by 12 mm,", f"  tops {num(15 + P.H - P.AXY)} mm below the top of the side;",
                         "• left side only: the divider (10 × 18 × 327),", f"  centred {num(dv)} mm from the front edge, 90 to 417 mm down;", "• left side only: the cable clip,", f"  {num(cl[0])} mm from the front edge and {num(h - cl[1])} mm down.", "",
                         "In blue: the floor and both shelves, screwed through", "the side. Shelf dimensions: from the bottom of the side", "to the top of the board."]), 6.1, 3.5)
    out.append(g)

    # 5. flanc de la borne
    c = PT["flanc-G"]
    pts = c["poly"]
    bw, bh = np.ptp(np.array(pts), axis=0)
    g = Page(f"{nm('flanc')} (× 2)", L(f"Contreplaqué de 18, tiré d'un rectangle de {num(bh)} × {num(bw)}. Que des lignes droites. Avant à droite.", f"18 mm plywood, from an {num(bh)} × {num(bw)} rectangle. Straight lines only. Front on the right."))
    g.view(38, 190, 0.182)
    g.poly(pts)
    for i in range(1, 8):
        b = PT[f"tasseau-{i}-D"]
        cs = [b["M"] @ np.array([0, bb, cc, 1]) for bb, cc in ((0, 0), (b["poly"][2][1], 0), (b["poly"][2][1], 20), (0, 20))]
        g.poly([(v[2] - P.AXZ - P.UB, v[1] - P.AXY - P.VB) for v in cs], "b")
    m0 = P.fl(-P.BLOCK_U - 25, -15)
    g.poly([(m0[0] + a, m0[1] + b) for a, b in P.cut_rect(50, 30, 10)], "g")
    sl = c["windows"][0]
    g.poly(sl, "h")
    for a, b, d, lab in c["holes"]:
        g.hole(a, b, d)
    g.dim((0, 0), (bw, 0), -5)
    g.dim((0, 0), (0, pts[8][1]), 6)
    g.dim((0, 0), (0, bh), 13)
    g.dim((0, sl[2][1]), sl[3], 0.01)
    off = {0: (-1.5, 5, "end"), 1: (2, 5, "start"), 2: (2, 1, "start"), 3: (2, -1, "start"), 4: (-2.2, 1, "end"), 5: (2, 2.5, "start"), 6: (2, 0, "start"), 7: (0, -1.4, "middle"), 8: (-1.5, 0, "end")}
    for i, (a, b) in enumerate(pts):
        x, y = g.p(a, b)
        dx, dy, an = off[i]
        g.e.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r=".8" fill="#d2561a"/>')
        g.text(x + dx, y + dy, i + 1, 3.6, an, True, color="#d2561a")
    x = 142
    g.text(x, 34, L("Points du contour (mm)", "Outline points (mm)"), 3.8, bold=True)
    g.text(x + 10, 40, L("depuis l'arrière", "from the back"), 2.9, color="#59646b")
    g.text(x + 38, 40, L("depuis le bas", "from the bottom"), 2.9, color="#59646b")
    for i, (a, b) in enumerate(pts):
        g.text(x, 46 + i * 5.2, i + 1, 3.6, bold=True, color="#d2561a")
        g.text(x + 10, 46 + i * 5.2, num(a), 3.6)
        g.text(x + 38, 46 + i * 5.2, num(b), 3.6)
    g.text(x + 68, 34, L("Trous (mm)", "Holes (mm)"), 3.8, bold=True)
    names = L(["Axe", "Broche, borne", "Broche, rangée", "Rotule du vérin"], ["Axle", "Pin, upright", "Pin, stowed", "Strut ball stud"])
    for j, (s, (a, b, d, _)) in enumerate(zip(names, c["holes"])):
        g.text(x + 68, 46 + j * 5.2, s, 3.6)
        g.text(x + 100, 46 + j * 5.2, f"{num(a)} ; {num(b)}", 3.6)
        g.text(x + 126, 46 + j * 5.2, f"Ø {num(d)}", 3.6)
    g.text(x + 68, 46 + 4 * 5.2, L("Fente des câbles, flanc gauche seulement :", "Cable slot, left flank only:"), 3.6, bold=True)
    g.text(x + 68, 46 + 5 * 5.2, L(f"de {num(sl[0][0])} à {num(sl[1][0])} depuis l'arrière,", f"{num(sl[0][0])} to {num(sl[1][0])} from the back,"), 3.6)
    g.text(x + 68, 46 + 6 * 5.2, L(f"de {num(sl[0][1])} à {num(sl[2][1])} depuis le bas.", f"{num(sl[0][1])} to {num(sl[2][1])} from the bottom."), 3.6)
    lines(g, x, 104, L(["Axe, broches et cale sont sur une même ligne, à 45 mm du bas.", "Le trou d'axe est fraisé côté intérieur : la tête de vis doit affleurer.", "Percez les trous de broche à travers le côté, avant de poser les coulisses.", "La rotule se visse par l'extérieur du flanc, écrou à l'intérieur.", "",
                        "En orange : la cale mobile (50 × 30 × 18, coins abattus de 10 mm),", f"sur la face extérieure, centrée à {num(P.BLOCK_U)} mm derrière l'axe.", "En bleu : les tasseaux 20 × 20, sur la face intérieure.", "Le panneau de 10 vient devant eux, au droit des traits.", "",
                        "La fente se perce aux quatre coins (Ø 12), puis se coupe à la scie", "sauteuse. Arrondissez ses bords : les câbles y passent."],
                       ["Axle, pins and block sit on one line, 45 mm from the bottom.", "Countersink the axle hole on the inner face: the screw head must be flush.", "Drill the pin holes through the side, before fitting the slides.", "The ball stud screws in from outside the flank, nut inside.", "",
                        "In orange: the moving block (50 × 30 × 18, corners cut by 10 mm),", f"on the outer face, centred {num(P.BLOCK_U)} mm behind the axle.", "In blue: the 20 × 20 battens, on the inner face.", "The 10 mm panel sits in front of them, along the lines.", "",
                        "Drill the four corners of the slot (Ø 12), then cut it with a jigsaw.", "Round its edges: the cables run through it."]), 5.8)
    out.append(g)

    def board(g, ref, x, y, k, dims=True):
        c = PT[ref]
        a, b = np.array(c["poly"]).max(0)
        g.view(x, y, k)
        g.poly(c["poly"])
        for q in c["windows"]:
            g.poly(q, "h")
        for q in c["holes"]:
            g.hole(*q[:3])
        if dims:
            g.dim((0, b), (a, b), 5)
            g.dim((0, 0), (0, b), 5)
        return c, a, b

    # 6. cadre de l'ecran et bande des boutons
    g = Page(L("Cadre de l'écran et bande des boutons", "Screen frame and button strip"), L("Contreplaqué de 10. Fenêtre dessinée pour une image de 698 × 392 : mesurez votre écran avant de découper.", "10 mm plywood. Opening drawn for a 698 × 392 picture: measure your monitor before cutting."))
    c, a, b = board(g, "cadre-ecran", 26, 126, 0.2)
    wd = c["windows"][0]
    g.dim((wd[0][0], 60), (wd[1][0], 60), 0.01)
    g.dim((600, wd[0][1]), (600, wd[2][1]), 0.01)
    g.dim((0, 0), (wd[0][0], 0), -5)
    g.dim((a, 0), (a, wd[0][1]), -5)
    x, y = g.p(a / 2, b / 2)
    g.text(x, y, nm("cadre-ecran"), 4, "middle", True)
    c, a, b = board(g, "bande-boutons", 26, 176, 0.2)
    ho = c["holes"]
    for j, q in enumerate(ho):
        g.dim((0, 0), (q[0], 0), -4 - 5 * j)
        x, y = g.p(q[0], q[1])
        g.text(x, y - 5.4 if j != 1 else y + 7, [L("marche", "power"), "reset", "USB", "volume"][j] + f" Ø {num(q[2])}", 2.8, "middle")
    g.dim((a, 0), (a, ho[0][1]), -5)
    x, y = g.p(a / 2, b)
    g.text(190, 171, nm("bande-boutons"), 3.8, bold=True)
    lines(g, 190, 50, L(["Le cadre se pose par l'avant et cache le bord de l'écran.", "Quatre petites équerres de 20 × 20, vissées sur les flancs", "derrière lui, le tiennent par des vis courtes.", "",
                         "Une fois l'écran en place, vérifiez que l'image entière", "se voit depuis la place d'un enfant et d'un adulte.", "", "Diamètres de la bande : adaptez-les aux boutons achetés.", "Montez le reset en retrait, ou choisissez un bouton", "affleurant : on ne doit pas l'enfoncer par erreur."],
                        ["The frame goes on from the front and hides the monitor edge.", "Four small 20 × 20 angle brackets, screwed to the flanks", "behind it, hold it with short screws.", "",
                         "Once the monitor is in place, check that the whole picture", "is visible from a child's and an adult's position.", "", "Strip diameters: adapt them to the buttons you buy.", "Set the reset button back, or choose a flush one:", "nobody should press it by mistake."]), 5.8, 3.5)
    out.append(g)

    # 7. casquette et traverse
    g = Page(L("Casquette et traverse de l'écran", "Marquee and screen crossbar"), L("La traverse est en 18 mm, le reste en 10 mm.", "The crossbar is 18 mm thick, the rest is 10 mm."))
    c, a, b = board(g, "sous-casquette", 26, 92, 0.18)
    q = c["holes"]
    g.dim((0, 0), (q[0][0], 0), -5)
    g.dim((a, 0), (a, q[0][1]), -5)
    x, y = g.p(a / 2, b / 2)
    g.text(x, y, nm("sous-casquette"), 3.6, "middle", True)
    g.text(x, y + 5, L("deux trous Ø 115 : selon vos haut-parleurs", "two Ø 115 holes: to suit your speakers"), 2.9, "middle")
    c, a, b = board(g, "bandeau", 26, 126, 0.18)
    wd = c["windows"][0]
    g.dim((wd[0][0], 0), (wd[1][0], 0), -4)
    g.dim((a, wd[0][1]), (a, wd[2][1]), -5)
    x, y = g.p(a / 2, b / 2)
    g.text(x, y + 1, nm("bandeau"), 3.6, "middle", True)
    c, a, b = board(g, "traverse-ecran", 26, 180, 0.18)
    q = c["holes"]
    g.dim((q[0][0], q[0][1]), (q[2][0], q[2][1]), -5)
    g.dim((q[2][0], q[2][1]), (q[3][0], q[3][1]), -5)
    g.dim((0, 0), (a / 2, 0), -5)
    g.dim((a, 0), (a, b / 2), -5)
    x, y = g.p(a / 2, b)
    g.text(190, 150, nm("traverse-ecran"), 3.8, bold=True)
    lines(g, 190, 156, L(["Quatre trous Ø 5 au pas VESA de 100 × 100, au centre exact.", "Trois passages de câbles Ø 40.", f"Elle se visse devant ses tasseaux, à {num(P.MON_D)} mm derrière le cadre :", "c'est l'épaisseur prévue pour l'écran. Mesurez le vôtre,", "du bord de la face avant aux trous VESA."],
                         ["Four Ø 5 holes at the 100 × 100 VESA spacing, exactly centred.", "Three Ø 40 cable holes.", f"It screws in front of its battens, {num(P.MON_D)} mm behind the frame:", "that is the depth allowed for the monitor. Measure yours,", "from the front edge to the VESA holes."]), 5.6, 3.4)
    g.text(190, 40, L("Panneaux sans découpe, en 10 mm", "Plain 10 mm panels"), 3.8, bold=True)
    for j, r in enumerate(("dessus-casquette", "pan-coupe", "dos-module", "tablette")):
        a, b = np.array(PT[r]["poly"]).max(0)
        g.text(190, 47 + j * 6, nm(r), 3.5)
        g.text(278, 47 + j * 6, f"{num(a)} × {num(b)}", 3.5, "end")
    lines(g, 190, 78, L(["Toutes les traverses de la borne font 734 mm de large :", "un seul réglage de guide pour la scie.", "", "Bandeau lumineux : une plaque diffusante se colle", "derrière la fenêtre, les LED se fixent au fond."],
                        ["Every cross panel of the arcade is 734 mm wide:", "a single saw fence setting.", "", "Light-up marquee: glue a diffusing sheet behind", "the opening, and fix the LEDs at the back."]), 5.6, 3.5)
    out.append(g)

    # 8. dessus du pupitre
    c = PT["dessus-commandes"]
    a, b = c["poly"][2]
    g = Page(nm("dessus-commandes"), L("Contreplaqué de 10, vu de dessus, joueurs en bas. Pour un premier essai du mouvement, ne percez que le trou de targette.", "10 mm plywood, seen from above, players at the bottom. For a first test of the motion, drill only the barrel-bolt hole."))
    g.view(28, 122, 0.31)
    g.rect(0, 0, a, b)
    f = lambda v: b - v                                       # avant en bas
    ho = c["holes"]
    for q in ho:
        g.hole(q[0], f(q[1]), q[2])
    g.dim((0, b), (a, b), 6)
    g.dim((0, 0), (0, b), 8)
    J, B1, S1 = ho[0], ho[2:8], ho[14:16]
    for j, q in enumerate((J[0], B1[0][0], B1[1][0], B1[2][0])):
        g.dim((0, 0), (q, 0), -5 - 5.5 * j)
    for j, q in enumerate((S1[0][1], B1[1][1], B1[0][1], J[1], B1[4][1], B1[3][1])):
        g.dim((a, b), (a, f(q)), 5 + 5.3 * j)
    x, y = g.p(ho[-1][0], f(ho[-1][1]))
    g.text(x + 3, y + 1, f"Ø {num(ho[-1][2])}, " + L(f"au milieu, à {num(round(ho[-1][1]))} mm du bord", f"centred, {num(round(ho[-1][1]))} mm from the edge"), 2.9)
    for q, s in ((J, "Ø 24"), (S1[0], "Ø 24"), (B1[3], "Ø 30")):
        x, y = g.p(q[0], f(q[1]))
        g.text(x - q[2] / 2 * g.k - 1.2, y - 3, s, 2.9, "end", True)
    g.text(28, 158, L("Joueur 2 : mêmes cotes, décalées de 360 mm vers la droite. Les petits trous sont « start » et « crédit ».", "Player 2: same dimensions, shifted 360 mm to the right. The small holes are start and credit."), 3.4)
    c = PT["dessus-bois"]
    q = c["holes"][0]
    lines(g, 28, 168, L([f"{nm('dessus-bois')} : {num(c['poly'][2][0])} × {num(c['poly'][2][1])}, un seul trou de targette Ø {num(q[2])}, au milieu, à {num(q[1])} mm du bord arrière.",
                         "Les deux dessus se touchent au droit du bas de l'écran : la partie plate passe dessous, la partie des commandes descend de 6° vers le joueur.",
                         "Biseautez légèrement le chant arrière des commandes pour que le raccord soit net."],
                        [f"{nm('dessus-bois')}: {num(c['poly'][2][0])} × {num(c['poly'][2][1])}, a single Ø {num(q[2])} barrel-bolt hole, centred, {num(q[1])} mm from the rear edge.",
                         "Both tops meet below the screen: the flat part slides under it, the control part slopes 6° down towards the player.",
                         "Slightly bevel the rear edge of the control part for a clean joint."]), 6, 3.5)
    out.append(g)

    # 9. caisson du pupitre
    g = Page(L("Caisson du pupitre et coulisses", "Panel box and slides"), L("Tout en 18 mm, collé et vissé. Les deux dessus de 10 se posent par-dessus.", "All 18 mm, glued and screwed. Both 10 mm tops go over it."))
    g.view(26, 132, 0.2)
    X0 = P.MI
    g.rect(X0 - P.DX, 0, X0 + P.DX, 402, "h")
    for x0, x1 in ((X0 - P.DX, X0 - P.DX + 18), (X0 + P.DX - 18, X0 + P.DX)):
        g.rect(x0, 18, x1, 420)
    for u in (P.DU0, -20.0):
        q = P.DU1 - u + 18
        g.rect(X0 - P.DX + 18, q - 18, X0 + P.DX - 18, q)
    g.rect(4, 0, 2 * X0 - 4, 18)
    for s in (-1, 1):
        x0 = X0 + s * (P.DX + 6.35)
        g.rect(x0 - 6, 20, x0 + 6, 320, "k")
        x1 = X0 + s * (P.MI + 9)
        g.rect(x1 - 9, 0, x1 + 9, 420, "b")
    g.dim((X0 - P.DX, 420), (X0 + P.DX, 420), 6)
    g.dim((0, 420), (2 * X0, 420), 12, num(P.CW))
    g.dim((4, 0), (2 * X0 - 4, 0), -5)
    g.dim((X0 - P.DX, 18), (X0 - P.DX, 420), 10)
    g.dim((X0 + 80, 18), (X0 + 80, P.DU1 + 20.0), 0.01)
    x, y = g.p(X0 - 40, 100)
    g.text(x, y, L("vu de dessus, façade en bas", "seen from above, front at the bottom"), 3.2, "middle")
    c = PT["cote-pupitre-D"]
    g.view(200, 66, 0.2)
    g.poly(c["poly"])
    g.dim((0, 0), (402, 0), -5)
    g.dim((0, 0), (0, c["poly"][-1][1]), 5)
    g.dim((402, 0), (402, c["poly"][2][1]), -5)
    g.dim((0, c["poly"][-1][1]), (205, c["poly"][-1][1]), 5)
    g.text(200, 44, nm("cote-pupitre") + L(", avant à droite", ", front on the right"), 3.4, bold=True)
    g.view(208, 122, 0.55)
    g.rect(0, -18, 40, 0)
    g.text(232, 128.5, L("plateau", "deck"), 3)
    g.rect(0, 0, -18, 95, "b")
    g.rect(13, 3, 31, 62)
    g.rect(13, 62, 60, 72)
    g.rect(0.3, 9.5, 12.7, 54.5, "k")
    g.dim((0, 0), (0, 32), 13)
    g.dim((0, 82), (13, 82), 0.01, "13")
    g.text(250, 96, L("Coupe avant :", "Front section:"), 3.2, bold=True)
    g.text(250, 101, L("coulisse contre le flanc", "slide against the flank"), 3)
    lines(g, 26, 152, L(["Axe de la coulisse à 32 mm au-dessus du plateau (50 mm du bas du flanc), avant de la coulisse à 20 mm du bord avant du flanc.", "Coulisses à billes de 300 mm, 12,7 mm d'épaisseur, sortie totale. On n'utilise que 200 mm de course : le pupitre reste bien tenu.",
                         "La targette se visse derrière la bande des boutons, inclinée comme elle. Elle tombe dans l'un des deux trous : pupitre rentré ou sorti.", "Encoche de 70 × 26 en bas des deux traverses, à 40 mm du bord : passage du câble des commandes.",
                         "Ce câble descend contre le dos de la borne, se fixe au plateau à 150 mm derrière l'axe, fait un U couché vers l'avant et revient se fixer", "devant la traverse arrière. Le U roule quand le pupitre sort : 30 cm de câble souple, 4 mm au plus, entre les deux points."],
                        ["Slide centreline 32 mm above the deck (50 mm from the bottom of the flank), front of the slide 20 mm from the front edge of the flank.", "300 mm ball-bearing slides, 12.7 mm thick, full extension. Only 200 mm of travel is used, so the panel stays well supported.",
                         "The barrel bolt screws behind the button strip, tilted like it. It drops into one of the two holes: panel in or panel out.", "70 × 26 notch at the bottom of both cross rails, 40 mm from the edge: passage for the controls cable.",
                         "This cable runs down the arcade back, is fixed to the deck 150 mm behind the axle, makes a U on its side towards the front and comes back", "to the front of the rear rail. The U rolls as the panel slides out: 30 cm of flexible cable, 4 mm at most, between both points."]), 6.4, 3.5)
    out.append(g)

    # 10. cables et verins
    g = Page(L("Câbles et vérins", "Cables and struts"), L("Dans l'espace de 22 mm, côté gauche : les câbles derrière la cloison, le vérin devant. À droite, il n'y a que le vérin.", "In the 22 mm gap, left side: cables behind the divider, strut in front. On the right side there is only the strut."))
    k = 0.104
    for j, (x0, th) in enumerate(((22, 0), (116, 90), (210, 180))):
        g.view(x0, 116 + 330 * k, k)
        (xa, ya), (xb, yb_) = g.p(-60, 330), g.p(560, 1130)
        g.e.append(f'<clipPath id="v{j}"><rect x="{xa:.1f}" y="{yb_:.1f}" width="{xb - xa:.1f}" height="{ya - yb_ + 0.4:.1f}"/></clipPath><g clip-path="url(#v{j})">')
        g.rect(0, 330, 482, P.H)
        for y in P.SHELF_TOP:
            g.rect(10, y - 18, 10 + P.SHELF_D, y, "h")
        d0 = z(P.AXZ + cables.DIVIDER[0])
        for u in (-P.BLOCK_U, P.BLOCK_U):
            g.poly([(z(P.AXZ + u) - 25 + a, P.AXY - 55 + b) for a, b in P.cut_rect(50, 40, 12)], "g")
        arcade(g, th)
        g.rect(d0 - 5, P.AXY - 372, d0 + 5, P.AXY - 45, "g")
        g.hole(z(P.AXZ), P.AXY, 24)
        g.e.append("</g>")
        q = LOOP["radius"][LOOP["angles"].index(th)]
        x, y = g.p(241, 330)
        g.text(x, y + 6, L(f"{th}° : rayon {q} mm", f"{th}°: radius {q} mm"), 3.6, "middle", True)
        if th == 0:
            c0 = (z(P.AXZ + P.CLAMP[0]), P.AXY + P.CLAMP[1])
            for (a, b), s, dx, dy, an in (((z(P.AXZ + LOOP["P"][0]), P.AXY + LOOP["P"][1]), L("sortie de la borne", "leaves the arcade"), 24, -6, "start"), (c0, L("collier fixe", "fixed clip"), 38, 3, "start"), ((d0, 640), L("cloison", "divider"), 32, 1, "start")):
                x, y = g.p(a, b)
                g.e.append(f'<path class="d" d="M{x:.2f} {y:.2f}L{x + dx - 1:.2f} {y + dy - 1:.2f}"/>')
                g.text(x + dx, y + dy, s, 3, an)
    g.text(12, 134, L("Cinq câbles, dans une gaine tressée", "Five cables, in a braided sleeve"), 3.8, bold=True)
    tab = L([("Image", "HDMI ou DisplayPort souple, Ø 5", "2 m"), ("Commandes, son", "USB, vers le hub de la borne", "2 m"), ("LED et ampli", "12 V, 2 fils", "2 m"), ("Écran", "son alimentation basse tension, ou 230 V souple", "2 m"), ("Marche et reset", "4 fils fins, vers le PC", "2 m")],
            [("Picture", "flexible HDMI or DisplayPort, Ø 5", "2 m"), ("Controls, sound", "USB, to the arcade hub", "2 m"), ("LEDs and amplifier", "12 V, 2 wires", "2 m"), ("Monitor", "its low-voltage supply, or a flexible 230 V cord", "2 m"), ("Power and reset", "4 thin wires, to the PC", "2 m")])
    for j, (a, b, c_) in enumerate(tab):
        g.text(12, 141 + j * 5.6, a, 3.4, bold=True)
        g.text(44, 141 + j * 5.6, b, 3.4)
        g.text(134, 141 + j * 5.6, c_, 3.4, "end")
    lines(g, 12, 173, L([f"Entre la fente et le collier : {num(cables.LENGTH)} mm de câble, à 2 cm près.", "Trop long de 3 cm, il passe encore ; trop court, il tire.", "Rayon le plus serré : 71 mm. Pas de câble de plus de 7 mm.", "On ne débranche jamais rien pour ranger la borne."],
                        [f"Between the slot and the clip: {num(cables.LENGTH)} mm of cable, within 2 cm.", "3 cm too long still works; too short, it pulls.", "Tightest radius: 71 mm. No cable thicker than 7 mm.", "Nothing is ever unplugged to stow the arcade."]), 5.8, 3.5)
    g.text(156, 134, L("Vérins à gaz, un par côté", "Gas struts, one per side"), 3.8, bold=True)
    lines(g, 156, 141, L([f"{num(P.STRUT_F)} N, {num(P.STRUT_OUT)} mm sorti, {num(P.STRUT_IN)} mm rentré, rotules à vis M8.", "Centre de la rotule à 11 mm au plus du bois : l'espace fait 22 mm.", f"Sur la borne : {num(P.STRUT_B[1])} mm au-dessus de l'axe, à la verticale.", f"Sur le côté : {num(P.STRUT_A[0])} mm devant l'axe, {num(-P.STRUT_A[1])} mm plus bas.", "Tige en haut, tube en bas.", "",
                           "Montez-les en tout dernier, écran en place : à vide, ils", "repoussent la borne vers le haut. Bloquez-la avec les broches", "avant de poser ou de retirer un vérin."],
                          [f"{num(P.STRUT_F)} N, {num(P.STRUT_OUT)} mm extended, {num(P.STRUT_IN)} mm compressed, M8 ball studs.", "Ball centre at most 11 mm from the wood: the gap is 22 mm.", f"On the arcade: {num(P.STRUT_B[1])} mm straight above the axle.", f"On the side: {num(P.STRUT_A[0])} mm in front of the axle, {num(-P.STRUT_A[1])} mm lower.", "Rod at the top, tube at the bottom.", "",
                           "Fit them last of all, with the monitor in place: when empty,", "they push the arcade up. Lock it with the pins before", "fitting or removing a strut."]), 5.8, 3.5)
    out.append(g)

    # 11. socle et plaque
    g = Page(L("Socle et plaque au sol", "Base and floor plate"), L("Coupe de profil. La plaque glisse au sol, sous le meuble ; on la tire du pied.", "Side section. The plate slides on the floor, under the cabinet; pull it out with your foot."))
    for x0, y0, pl, lab in ((30, 70, 0, L("Plaque rentrée", "Plate in")), (30, 118, P.PLATE_TRAVEL, L("Plaque sortie : la barre bute contre la traverse", "Plate out: the bar stops against the rail"))):
        g.view(x0, y0, 0.3)
        g.rect(0, P.FOOT, 10, 120)
        g.rect(10, P.FLOOR0, 482, P.FLOOR1)
        g.rect(10, P.FOOT, 28, P.FLOOR0)
        g.rect(464, P.FOOT, 482, P.FLOOR0)
        g.rect(z(-P.T), P.DOOR_Y0, 500, 120, "h") if not pl else None
        g.rect(z(P.PZ0 + pl), 0, z(P.PZ1 + pl), 10, "g")
        g.rect(z(P.PZ1 - 12 + pl), 10, z(P.PZ1 + pl), 20, "g")
        for zz in (-2 * P.T - P.PLATE_TRAVEL - P.T, P.PZ0):
            g.rect(z(zz + pl), 10, z(zz + pl + 18), 40, "g")
        g.e.append(f'<path class="d" d="M{x0 - 4} {y0}h232"/>')
        g.text(x0 + 60, y0 - 26, lab, 3.8, bold=True)
        if pl:
            g.dim((z(P.PZ1), 0), (z(P.PZ1 + pl), 0), -6)
        else:
            g.dim((500, 0), (500, P.DOOR_Y0), -6)
            g.dim((0, P.FLOOR1), (0, 0), -8)
    g.view(30, 192, 0.105)
    g.rect(0, 0, 600, 462, "g")
    for zz in (-2 * P.T - P.PLATE_TRAVEL - P.T, P.PZ0):
        g.rect(0, P.PZ1 - zz - 18, 600, P.PZ1 - zz)
    g.rect(0, 0, 600, 12)
    g.dim((0, 462), (600, 462), 4)
    g.dim((600, 0), (600, 462), -5)
    g.dim((0, 0), (0, P.PZ1 + 2 * P.T + P.PLATE_TRAVEL), 5)
    for j, s in enumerate(L(["Vue de dessus de la plaque, nez en bas.", "Barre avant : c'est elle qui limite la sortie à 240 mm.", "Les deux barres passent 2 mm sous le fond : si le meuble penche,", "elles le retiennent. Ne les coupez pas plus basses.", "Patins : chute de 10 mm + feutre de 3 mm, aux quatre coins."],
                             ["Plate seen from above, nose at the bottom.", "Front bar: it limits the travel to 240 mm.", "Both bars pass 2 mm below the floor board: if the cabinet leans,", "they hold it back. Do not cut them lower.", "Feet: 10 mm offcut + 3 mm felt, at the four corners."])):
        g.text(118, 154 + j * 6, s, 3.6)
    out.append(g)

    # 12. portes
    c = PT["porte-D"]
    a, b = c["poly"][2]
    g = Page(f"{nm('porte')} (× 2)", L("Contreplaqué de 18, vue de face, porte droite. L'autre est son miroir.", "18 mm plywood, front view, right door. The other one is mirrored."))
    g.view(45, 193, 0.168)
    g.rect(0, 0, a, b)
    for y in (95.0, 455.0, 815.0):
        g.rect(a - 38, y - P.DOOR_Y0, a + 5, y - P.DOOR_Y0 + 60, "k")
    g.rect(4.5, b - 10, 399.5, b, "b")
    g.dim((0, b), (a, b), 6)
    g.dim((0, 0), (0, b), 8)
    prev = 0
    for y in (95.0, 455.0, 815.0):
        g.dim((a, 0), (a, y - P.DOOR_Y0 + 30), -7 - 6 * prev)
        prev += 1
    for j, s in enumerate(L(["Trois charnières par porte, ailes vissées sur la face avant de la porte et", "sur la face extérieure du côté : l'axe se trouve à l'angle du meuble.", "La charnière doit pouvoir s'ouvrir à 270° : vérifiez-le en magasin.", "Pliée, elle doit laisser environ 6 mm entre la porte et le côté.", "",
                              "En bleu : le couvre-joint de 10 × 10, collé au dos, en haut.", "Un aimant de placard en bas de chaque porte suffit à les tenir fermées.", "", "Autre solution, plus discrète : charnière Hettich Selekta Pro 2000", "en version 270° (à encastrer, suivez sa notice de perçage)."],
                             ["Three hinges per door, leaves screwed to the front face of the door and", "to the outer face of the side: the pivot sits at the cabinet corner.", "The hinge must open to 270°: check it in the store.", "Folded, it must leave about 6 mm between door and side.", "",
                              "In blue: the 10 × 10 top strip, glued to the back, at the top.", "A cupboard magnet at the bottom of each door keeps it closed.", "", "A more discreet option: Hettich Selekta Pro 2000 hinge,", "270° version (recessed, follow its drilling instructions)."])):
        g.text(152, 60 + j * 6, s, 3.6)
    out.append(g)
    return out
