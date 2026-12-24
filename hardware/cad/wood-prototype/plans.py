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
        """Borne, verin et cables vus de cote (avant a droite), th en degres."""
        a = np.radians(th)
        R = np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
        W = lambda q: (z(P.AXZ) + (R @ np.array(q, float))[0], P.AXY + (R @ np.array(q, float))[1])
        g.poly([W(q) for q in P.FLANK], "k")
        A = (z(P.AXZ + P.STRUT_A[0]), P.AXY + P.STRUT_A[1])
        if strut:
            b = W(P.STRUT_B)
            (x0, y0), (x1, y1) = g.p(*A), g.p(*b)
            m = (P.STRUT_IN - 14) / np.hypot(b[0] - A[0], b[1] - A[1])
            g.e.append(f'<path d="M{x0:.2f} {y0:.2f}L{x0 + (x1 - x0) * m:.2f} {y0 + (y1 - y0) * m:.2f}" stroke="#d2561a" stroke-width="{18 * g.k:.2f}"/><path d="M{x0:.2f} {y0:.2f}L{x1:.2f} {y1:.2f}" stroke="#d2561a" stroke-width="{8 * g.k:.2f}"/>')
        if loop:
            pts = LOOP["paths"][LOOP["angles"].index(th)]
            d = "M" + "L".join("%.2f %.2f" % g.p(z(P.AXZ + u), P.AXY + v) for u, v in pts)
            g.e.append(f'<path d="{d}" stroke="#1f6f8b" stroke-width="{14 * g.k:.2f}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>')
        return W

    # 1. ensemble
    g = Page(L("Vue d'ensemble, de profil", "Overall side view"), L("À gauche, meuble fermé. À droite, en jeu. Le vérin (orange, côté droit) et les câbles (bleu, côté gauche) sont dessinés ici, mais ils sont cachés dans les côtés.", "Left, closed cabinet. Right, in play. The strut (orange, right side) and the cables (blue, left side) are drawn here, but they are hidden inside the sides."))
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
        g.text(x, y - (13 if th else 4), lab, 4.2, "middle", True)
    out.append(g)

    # 2. debit
    sheets = [(18, s) for s in nesting.nest(18.0)] + [(10, s) for s in nesting.nest(10.0)]
    n18, n10 = sum(q[0] == 18 for q in sheets), sum(q[0] == 10 for q in sheets)
    g = Page(L(f"Plan de débit : {len(sheets)} panneaux de 2500 × 1220", f"Cutting plan: {len(sheets)} sheets of 2500 × 1220"), L(f"Contreplaqué peuplier : {n18} panneaux de 18 mm, {n10} de 10 mm, et le deuxième de 18 ne sert que pour une planche. Trait de scie compté : 4 mm.", f"Poplar plywood: {n18} sheets of 18 mm, {n10} of 10 mm, and the second 18 mm one is only needed for one board. Saw kerf allowed: 4 mm."))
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
    g.text(12, 187, L("Faites débiter les grands rectangles en magasin. Les flancs se découpent ensuite à la scie sauteuse. Les lattes sont les bandes étroites en 10 mm.",
                      "Have the large rectangles cut at the store. Then cut the flanks with a jigsaw. The strips are the narrow 10 mm pieces."), 3.4)
    g.text(12, 193, L("Achetez l'écran avant de couper : la fenêtre du cadre et la place de la traverse en dépendent.", "Buy the monitor before cutting: the frame opening and the crossbar position depend on it."), 3.4, color="#d2561a")
    out.append(g)

    # 3. liste de debit
    g = Page(L("Liste de débit", "Cut list"), L("Cotes finies, en mm.", "Finished sizes, in mm."))
    rows = nesting.cut_list()
    half = (len(rows) + 1) // 2
    for i, (ref, fr, en, th, a, b, q) in enumerate(rows):
        x, y = 12 + (i // half) * 139, 34 + (i % half) * min(8.6, 162 / half)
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

    # 4 et 5. cotes du meuble : la joue et ses lattes, vues du creux
    for sfx, right in (("-D", True), ("-G", False)):
        c = PT["joue" + sfx]
        w, h = c["poly"][2]
        yb = P.AXY - P.FOOT
        f = (lambda a: a) if right else (lambda a: w - a)     # vu du creux : avant a gauche pour le cote droit, a droite pour le gauche
        g = Page(L(f"Côté {'droit' if right else 'gauche'} : la joue et ses lattes", f"{'Right' if right else 'Left'} side: the lining and its strips"),
                 L(f"Vu du creux, chant avant à {'gauche' if right else 'droite'}. En orange, les lattes : deux couches de 10 mm collées l'une sur l'autre. La peau vient par-dessus, vissée, en dernier.",
                   f"Seen from the hollow, front edge on the {'left' if right else 'right'}. Orange: the strips, two 10 mm layers glued together. The skin goes on top, screwed, last of all."))
        g.view(58, 194, 0.153)
        g.rect(0, 0, w, h)
        for q in c["windows"]:
            g.poly([(f(a), min(b, h)) for a, b in q], "h")
        for x, q in PT.items():
            if x.startswith("latte") and x.endswith("-1" + sfx):
                g.poly([(f(a), b) for a, b in q["poly"]], "g")
        for q in c["windows"]:
            g.poly([(f(a), min(b, h)) for a, b in q], "b")
        for q in c["holes"]:
            g.hole(f(q[0]), *q[1:3])
        for x, q in PT.items():
            if x.startswith("latte") and x.endswith("-1" + sfx):
                a0, b0 = np.array(q["poly"]).min(0)
                a1, b1 = np.array(q["poly"]).max(0)
                X, Yy = g.p(f((a0 + a1) / 2 if "haut-1-G" not in x else a0 * 0.8 + a1 * 0.2), (b0 + b1) / 2)
                tall = b1 - b0 > a1 - a0
                g.text(X + (1 if tall else 0), Yy + (0 if tall else 0.9), C[q["ref"]], 2.6, "middle", True, rot=-90 if tall else 0)
        ax, py = c["holes"]
        for y in P.SHELF_TOP:
            g.rect(f(w), y - 18 - P.FOOT, f(w - P.SHELF_D), y - P.FOOT, "b")
        g.rect(0, P.FLOOR0 - P.FOOT, w, P.FLOOR1 - P.FOOT, "b")
        s_ = 1 if right else -1
        ends = (0, w) if right else (w, 0)
        dimx = lambda a, off: g.dim(*(((f(0), h), (f(a), h)) if right else ((f(a), h), (f(0), h))), off)
        dimx(ax[0], 5)
        dimx(py[0], 11)
        dimx(w, 17)
        g.dim((w, 0), (w, h), -13)
        g.dim((w, yb), (w, h), -5)
        zs = [P.FOOT, 73, 319, 349, 488, 518]
        for j, y in enumerate(zs[1:]):
            g.dim((0, 0), (0, y - P.FOOT), 4 + 4.4 * j, size=2.7)
        tx = 172
        if right:
            hx = [min(a for a, _ in c["windows"][1]), max(a for a, _ in c["windows"][1])]
            hy = [min(b for _, b in c["windows"][1]), max(b for _, b in c["windows"][1])]
            lines(g, tx, 40, L([f"Trou d'axe : Ø {num(ax[2])}, dans la joue seulement.", f"Trou de broche : Ø {num(py[2])}, à percer borne en place,", "à travers la peau, les lattes, la joue et le flanc.", "",
                                "Demi-anneau autour de l'axe : passage de la rotule.", f"Rayons {num(P.RB - 12.5)} et {num(P.RB + 12.5)} mm. Tracez-le avec le gabarit", "à l'échelle 1, page 16, et coupez à la scie sauteuse.", "",
                                f"Trappe du vérin : ouverture de {num(hx[1] - hx[0])} × {num(hy[1] - hy[0])},", f"de {num(hx[0])} à {num(hx[1])} mm du chant avant,", f"de {num(h - hy[1])} à {num(h - hy[0])} mm du haut. Gardez la chute :", "c'est la trappe. Elle se visse sur les lattes derrière elle.",
                                f"Trou de rotule Ø 10, à {num(P.side(*P.STRUT_A)[0])} mm de l'avant et {num(h - P.side(*P.STRUT_A)[1])} mm du haut,", "avec un écrou à griffes M8 côté visible.", "",
                                f"En haut, une encoche de {num(P.MOUTH[1] - P.MOUTH[0])} × 12 mm reçoit le volet imprimé :", "la rotule le soulève en passant, il retombe tout seul.", "Un joint brosse de 5 mm ferme le jeu, en haut des deux joues."],
                               [f"Axle hole: Ø {num(ax[2])}, in the lining only.", f"Pin hole: Ø {num(py[2])}, drilled with the arcade in place,", "through skin, strips, lining and flank.", "",
                                "Half ring around the axle: passage for the ball stud.", f"Radii {num(P.RB - 12.5)} and {num(P.RB + 12.5)} mm. Mark it with the full-size", "template, page 16, and cut it with a jigsaw.", "",
                                f"Strut hatch: {num(hx[1] - hx[0])} × {num(hy[1] - hy[0])} opening,", f"{num(hx[0])} to {num(hx[1])} mm from the front edge,", f"{num(h - hy[1])} to {num(h - hy[0])} mm from the top. Keep the offcut:", "it is the hatch. It screws onto the strips behind it.",
                                f"Ø 10 ball stud hole, {num(P.side(*P.STRUT_A)[0])} mm from the front and {num(h - P.side(*P.STRUT_A)[1])} mm down,", "with an M8 tee nut on the visible face.", "",
                                f"At the top, a {num(P.MOUTH[1] - P.MOUTH[0])} × 12 mm notch holds the printed flap:", "the ball stud lifts it on its way, it drops back by itself.", "A 5 mm brush seal closes the gap, at the top of both linings."]), 5.7, 3.4)
        else:
            q = c["windows"][0]
            ox, oy = [min(a for a, _ in q), max(a for a, _ in q)], [min(b for _, b in q), max(b for _, b in q)]
            cl = P.side(*P.CLAMP)
            g.hole(f(cl[0]), cl[1], 12)
            lines(g, tx, 40, L([f"Trou d'axe : Ø {num(ax[2])}, dans la joue seulement (scie cloche", "ou scie sauteuse). Le moyeu creux tourne dedans.", f"Trou de broche : Ø {num(py[2])}, comme à droite.", "",
                                f"Sortie des câbles : {num(ox[1] - ox[0])} × {num(oy[1] - oy[0])},", f"de {num(ox[0])} à {num(ox[1])} mm du chant avant,", f"de {num(h - oy[1])} à {num(h - oy[0])} mm du haut, au ras de l'étagère.", "",
                                f"Collier des câbles : à {num(cl[0])} mm de l'avant et {num(h - cl[1])} mm du haut,", f"penché de {num(90 - P.CLAMP_DEG)}° vers l'arrière et le bas.", "",
                                "Rien ne doit dépasser dans le creux entre l'axe et le collier :", "les câbles s'y balancent d'avant en arrière. Poncez les colles.", "",
                                "En bleu : le fond et les étagères. Vissez-les depuis le creux,", "à travers les lattes, avant de poser la peau. Percez un trou", "de 40 mm à l'arrière gauche de chaque étagère, pour les câbles."],
                               [f"Axle hole: Ø {num(ax[2])}, in the lining only (hole saw or", "jigsaw). The hollow hub turns in it.", f"Pin hole: Ø {num(py[2])}, as on the right side.", "",
                                f"Cable outlet: {num(ox[1] - ox[0])} × {num(oy[1] - oy[0])},", f"{num(ox[0])} to {num(ox[1])} mm from the front edge,", f"{num(h - oy[1])} to {num(h - oy[0])} mm from the top, level with the shelf.", "",
                                f"Cable clip: {num(cl[0])} mm from the front and {num(h - cl[1])} mm down,", f"tilted {num(90 - P.CLAMP_DEG)}° towards the back and the bottom.", "",
                                "Nothing may stick out in the hollow between axle and clip:", "the cables swing there from front to back. Sand off the glue.", "",
                                "In blue: the floor and the shelves. Screw them from the", "hollow, through the strips, before fitting the skin. Drill a", "40 mm hole at the rear left of each shelf, for the cables."]), 5.7, 3.4)
        # coupe du sandwich
        g.view(tx + 6, 178, 0.9)
        for x0, th, cl_ in ((0, 10, "o"), (10, 10, "g"), (20, 10, "g"), (30, 10, "o")):
            g.rect(x0, 0, x0 + th, 26, cl_)
        g.dim((0, 26), (40, 26), 4)
        for x0, s1 in ((5, L("peau", "skin")), (20, L("lattes", "strips")), (35, L("joue", "lining"))):
            X, Yy = g.p(x0, 0)
            g.text(X, Yy + 4, s1, 2.7, "middle")
        lines(g, tx + 52, 160, L(["Coupe d'un côté : 10 + 10 + 10 + 10 mm.", "La joue porte l'axe et tout le poids.", "La peau ne porte rien : dévissée, elle", "donne accès à tout le mécanisme."], ["Section of a side: 10 + 10 + 10 + 10 mm.", "The lining carries the axle and all the weight.", "The skin carries nothing: unscrew it to", "reach the whole mechanism."]), 5.4, 3.2)
        out.append(g)

    # 6. flancs de la borne
    c = PT["flanc-D"]
    pts = c["poly"]
    bw, bh = np.ptp(np.array(pts), axis=0)
    g = Page(L(f"{C['flanc-G']} et {C['flanc-D']}. Flancs de la borne : contour", f"{C['flanc-G']} and {C['flanc-D']}. Arcade flanks: outline"), L(f"Contreplaqué de 18, tiré de deux rectangles de {num(bh)} × {num(bw)}. Que des lignes droites. Avant à droite. Contour identique des deux côtés.", f"18 mm plywood, from two {num(bh)} × {num(bw)} rectangles. Straight lines only. Front on the right. Same outline on both sides."))
    g.view(38, 190, 0.182)
    g.poly(pts)
    for i in range(1, 8):
        b = PT[f"tasseau-{i}-D"]
        cs = [b["M"] @ np.array([0, bb, cc, 1]) for bb, cc in ((0, 0), (b["poly"][2][1], 0), (b["poly"][2][1], 20), (0, 20))]
        g.poly([(v[2] - P.AXZ - P.UB, v[1] - P.AXY - P.VB) for v in cs], "b")
    pins = c["holes"][:2]
    for a, b, d, lab in pins:
        g.hole(a, b, d)
    g.hole(*P.fl(0, 0), 10)
    g.dim((0, 0), (bw, 0), -5)
    g.dim((0, 0), (0, pts[8][1]), 6)
    g.dim((0, 0), (0, bh), 13)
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
    g.text(x + 68, 34, L("Repères communs (mm)", "Common marks (mm)"), 3.8, bold=True)
    for j, (s1, (a, b), d) in enumerate(((L("Axe", "Axle"), P.fl(0, 0), L("voir page 7", "see page 7")), (L("Broche, borne", "Pin, upright"), pins[0][:2], "Ø 13"), (L("Broche, rangée", "Pin, stowed"), pins[1][:2], "Ø 13"))):
        g.text(x + 68, 46 + j * 5.2, s1, 3.6)
        g.text(x + 100, 46 + j * 5.2, f"{num(a)} ; {num(b)}", 3.6)
        g.text(x + 124, 46 + j * 5.2, d, 3.4)
    lines(g, x, 104, L(["L'axe et les broches sont sur une même ligne, à 45 mm du bas.", "Percez les trous de broche à travers le côté, borne en place,", "avant de poser les coulisses.", "",
                        "En bleu : les tasseaux 20 × 20, sur la face intérieure.", "Le panneau de 10 vient devant eux, au droit des traits.", "Sur le flanc gauche, coupez le tasseau de la tablette", f"en deux : il laisse 36 mm libres, centrés à {num(P.CU - P.UB)} mm de l'arrière,", "pour l'entrée des câbles.", "",
                        "Les perçages propres à chaque flanc sont page 7."],
                       ["Axle and pins sit on one line, 45 mm from the bottom.", "Drill the pin holes through the side, with the arcade in place,", "before fitting the slides.", "",
                        "In blue: the 20 × 20 battens, on the inner face.", "The 10 mm panel sits in front of them, along the lines.", "On the left flank, cut the inner shelf batten in two:", f"it leaves 36 mm free, centred {num(P.CU - P.UB)} mm from the back,", "for the cables to enter.", "",
                        "The holes specific to each flank are on page 7."]), 5.8)
    out.append(g)

    # 7. axe : canal et moyeux
    g = Page(L("Axe : le canal des câbles et les deux moyeux", "Axle: the cable channel and both hubs"), L("Vus de l'extérieur de la borne. En orange, les moyeux imprimés, collés et vissés sur la face extérieure des flancs.", "Seen from outside the arcade. Orange: the printed hubs, glued and screwed onto the outer face of the flanks."))
    zone = [(-170, P.VB), (110, P.VB), (110, 140), (-170, 140)]
    for x0, right in ((86, False), (206, True)):
        m = -1 if right else 1                                # de l'exterieur : avant a gauche pour le flanc droit, a droite pour le gauche
        g.view(x0, 112, 0.42)
        q = lambda u, v: (m * u, v)
        g.poly([q(*k) for k in zone])
        fl0 = PT["flanc-D" if right else "flanc-G"]
        if not right:
            g.poly([q(a + P.UB, b + P.VB) for a, b in fl0["windows"][0]], "h")
            g.poly([q(u, v) for u, v in P.box(P.CU - P.CW2, 46, P.CU + P.CW2, P.CTOP)], "g")
        g.poly([q(b, a) for a, b in (P.circ(72) if right else P.FLANGE_POLY)], "g")
        g.hole(0, 0, 10 if right else P.HUB_BORE)
        for v, u in (P.HUB_SCREWS_D if right else P.HUB_SCREWS_G):
            g.hole(*q(u, v), 4.5)
        if right:
            g.hole(*q(*P.STRUT_B), 8)
            g.dim((0, P.VB), q(P.STRUT_B[0], P.VB), -5)
            g.dim(q(P.STRUT_B[0], 0), q(*P.STRUT_B), -14)
        else:
            g.dim(q(P.CU, 140), q(0, 140), 5)
            g.dim(q(P.CU - P.CW2, 126), q(P.CU + P.CW2, 126), 0.01)
            g.dim(q(-150, 0), q(-150, P.CTOP), 0.01)
        X, Yy = g.p(0, 140)
        g.text(X, 32, (nm("flanc-D") if right else nm("flanc-G")), 4, "middle", True)
        X, Yy = g.p(q(-170, 0)[0], P.VB)
        g.text(X, Yy + 5, L("arrière", "back"), 2.9, "end" if right else "start", color="#59646b")
    lines(g, 14, 146, L([f"Trou d'axe Ø {num(P.HUB_BORE)}, canal de {num(2 * P.CW2)} mm de large, à {num(-P.CU)} mm derrière l'axe.", f"Il monte à {num(P.CTOP)} mm au-dessus de l'axe et tourne avec un rayon de {num(P.CR)} mm.", "Tracez-le avec le gabarit de la page 17, coupez à la scie sauteuse,", "arrondissez les bords : six câbles y passent, à plat.", "",
                         f"Moyeu creux : Ø {num(P.HUB_D - 0.5)}, passage Ø {num(P.HUB_BORE)}, cinq vis 4 × 16.", "Ses deux méplats sont en haut et en bas : sinon il dépasse du meuble.", "Le couvercle imprimé (3 mm) se colle dans le haut du canal, à fleur."],
                        [f"Ø {num(P.HUB_BORE)} axle hole, {num(2 * P.CW2)} mm wide channel, {num(-P.CU)} mm behind the axle.", f"It rises {num(P.CTOP)} mm above the axle and turns with a {num(P.CR)} mm radius.", "Mark it with the template on page 17, cut it with a jigsaw,", "round the edges: six cables run through it, side by side.", "",
                         f"Hollow hub: Ø {num(P.HUB_D - 0.5)}, Ø {num(P.HUB_BORE)} passage, five 4 × 16 screws.", "Its two flats go at the top and bottom, or it sticks out of the cabinet.", "The printed cover (3 mm) is glued into the top of the channel, flush."]), 5.8, 3.3)
    lines(g, 156, 146, L(["Trou d'axe Ø 10, fraisé côté intérieur : la vis M10 doit affleurer,", "car une coulisse passe devant.", f"Moyeu plein : Ø {num(P.HUB_R - 0.5)}, quatre vis 4 × 16 et la vis M10.", "",
                          f"Rotule du vérin : Ø 8, {num(-P.STRUT_B[0])} mm derrière l'axe, {num(P.STRUT_B[1])} mm plus haut.", "Une entretoise imprimée de 15 mm la porte jusque dans le creux.", "Écrou et rondelle de 20 mm au plus, à l'intérieur.", "Les deux moyeux doivent tourner librement, sans jeu : ajustez au papier de verre."],
                         ["Ø 10 axle hole, countersunk on the inner face: the M10 screw must be", "flush, because a slide runs in front of it.", f"Solid hub: Ø {num(P.HUB_R - 0.5)}, four 4 × 16 screws and the M10 screw.", "",
                          f"Strut ball stud: Ø 8, {num(-P.STRUT_B[0])} mm behind the axle, {num(P.STRUT_B[1])} mm higher.", "A 15 mm printed spacer carries it into the hollow.", "Nut and washer no wider than 20 mm, inside.", "Both hubs must turn freely, without play: adjust with sandpaper."]), 5.8, 3.3)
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
    g = Page(L("Cadre de l'écran et bande des boutons", "Screen frame and button strip"), L("Contreplaqué de 10. Fenêtre dessinée pour le Samsung S32FG506EU : l'image plus 2 mm tout autour. Mesurez l'écran avant de découper.", "10 mm plywood. Opening drawn for the Samsung S32FG506EU: the picture plus 2 mm all around. Measure the monitor before cutting."))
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
    lines(g, 190, 50, L(["Le cadre se pose par l'avant et cache le bord de l'écran.", "Ses montants ne font que 11 mm : manipulez-le avec soin.", "Quatre petites équerres de 20 × 20, vissées sur les flancs", "derrière lui, le tiennent par des vis courtes.", "",
                         "Une fois l'écran en place, vérifiez que l'image entière", "se voit depuis la place d'un enfant et d'un adulte.", "", "Diamètres de la bande : adaptez-les aux boutons achetés.", "Montez le reset en retrait, ou choisissez un bouton", "affleurant : on ne doit pas l'enfoncer par erreur."],
                        ["The frame goes on from the front and hides the monitor edge.", "Its uprights are only 11 mm wide: handle it with care.", "Four small 20 × 20 angle brackets, screwed to the flanks", "behind it, hold it with short screws.", "",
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
    g.dim((q[1][0], q[1][1]), (q[3][0], q[3][1]), 5)
    g.dim((q[2][0], q[2][1]), (q[3][0], q[3][1]), -5)
    g.dim((0, 0), (a / 2, 0), -5)
    g.dim((a, 0), (a, (q[0][1] + q[1][1]) / 2), -5)
    x, y = g.p(a / 2, b)
    g.text(190, 150, nm("traverse-ecran"), 3.8, bold=True)
    lines(g, 190, 156, L(["Quatre trous Ø 5 au pas VESA de 100 × 100, plus près du bas :", "la fixation de cet écran est sous son milieu.", f"Elle se visse à {num(P.MON_D)} mm derrière le cadre. Ses tasseaux sont plus", "longs qu'elle : elle se règle de 2 cm vers le haut ou le bas.", "Percez ces trous en dernier, l'écran posé à plat : page 10."],
                         ["Four Ø 5 holes at the 100 × 100 VESA spacing, nearer the bottom:", "this monitor's mount sits below its middle.", f"It screws in {num(P.MON_D)} mm behind the frame. Its battens are longer", "than it is: it can be set 2 cm higher or lower.", "Drill these holes last, with the monitor lying flat: page 10."]), 5.6, 3.4)
    g.text(190, 40, L("Panneaux sans découpe, en 10 mm", "Plain 10 mm panels"), 3.8, bold=True)
    for j, r in enumerate(("dessus-casquette", "pan-coupe", "dos-module", "tablette")):
        a, b = np.array(PT[r]["poly"]).max(0)
        g.text(190, 47 + j * 6, nm(r), 3.5)
        g.text(278, 47 + j * 6, f"{num(a)} × {num(b)}", 3.5, "end")
    lines(g, 190, 78, L(["Toutes les traverses de la borne font " + num(P.CW) + " mm de large :", "un seul réglage de guide pour la scie.", "", "Bandeau lumineux : une plaque diffusante se colle", "derrière la fenêtre, les LED se fixent au fond."],
                        ["Every cross panel of the arcade is " + num(P.CW) + " mm wide:", "a single saw fence setting.", "", "Light-up marquee: glue a diffusing sheet behind", "the opening, and fix the LEDs at the back."]), 5.6, 3.5)
    out.append(g)

    # 10. ecran, vu de dos
    M = P.MON
    g = Page(L("L'écran Samsung S32FG506EU, vu de dos", "The Samsung S32FG506EU monitor, from behind"), L("Écran couché sur une couverture, pied retiré. Les cotes en gras sont à contrôler à la réception, avant de couper la traverse et le cadre.", "Monitor lying on a blanket, stand removed. Check the bold dimensions on delivery, before cutting the crossbar and the frame."))
    g.view(40, 162, 0.235)
    W0 = M["w"] / 2
    m = lambda x, a: (W0 - x, a)                              # de dos : la gauche de l'ecran passe a droite
    g.rect(0, 0, M["w"], M["h"], "k")
    bw, b0, b1, _ = M["bosse"]
    g.poly([m(x, a) for x, a in ((-bw / 2, b0), (bw / 2, b0), (bw / 2, b0 + 98), (145, b1), (-145, b1), (-bw / 2, b0 + 98))], "k")
    a0 = P.BAR[0] - P.MON_A
    g.rect(-4.7, a0, M["w"] + 4.7, a0 + P.BAR[1], "g")
    X, Yy = g.p(W0, M["vesa"])
    g.e.append(f'<circle class="b" cx="{X:.2f}" cy="{Yy:.2f}" r="{M["disque"] / 2 * g.k:.2f}"/>')
    for x in (-50, 50):
        for a in (-50, 50):
            g.hole(*m(x, M["vesa"] + a), 5)
    for x in (-230, 230):
        g.hole(*m(x, a0 + 100), 40)
    for (x, a), d in ((M["bouton"], 16), (M["casque"], 9)):
        g.hole(*m(x, a), d)
    g.rect(W0 - 65, M["prises"] - 4, W0 + 65, M["prises"] + 4, "h")
    g.dim((0, M["h"]), (M["w"], M["h"]), 6)
    g.dim((0, 0), (0, M["h"]), 9)
    g.dim((M["w"], 0), (M["w"], M["vesa"]), -14)
    g.dim((M["w"], 0), (M["w"], a0), -6)
    for (px, pa), lab, tx, ty in ((m(*M["casque"]), L("prise casque : le son, vers l'ampli", "headphone jack: sound, to the amplifier"), 122, 171), (m(*M["bouton"]), L("bouton de marche et de réglage", "power and settings button"), 122, 177), ((W0 + 40, M["prises"]), L("prises HDMI et DisplayPort, vers le bas", "HDMI and DisplayPort sockets, facing down"), 40, 171)):
        X, Yy = g.p(px, pa)
        g.e.append(f'<path class="d" d="M{X:.2f} {Yy:.2f}L{tx + 2:.2f} {ty - 3.5:.2f}"/>')
        g.text(tx, ty, lab, 3.1)
    x = 226
    g.text(x, 40, L("À contrôler", "To check"), 3.8, bold=True)
    for j, (lab, v) in enumerate(((L("Largeur", "Width"), M["w"]), (L("Hauteur", "Height"), M["h"]), (L("Épaisseur", "Depth"), M["d"]), (L("Image, largeur", "Picture width"), M["image"][0]), (L("Image, hauteur", "Picture height"), M["image"][1]), (L("Bord du bas", "Bottom edge"), M["bas"]), (L("Bas → fixation", "Bottom → mount"), M["vesa"]))):
        g.text(x, 47 + j * 5.8, lab, 3.4)
        g.text(x + 59, 47 + j * 5.8, num(v), 3.4, "end", bold=True)
    lines(g, x, 96, L(["Les trois premières viennent", "de la fiche du revendeur,", "les autres d'une photo :", "± 5 mm. Votre mesure", "fait foi.", "", "En orange, la traverse :", "elle laisse libres le bouton,", "la prise casque et les prises."],
                      ["The first three come from", "the retailer's sheet, the", "others from a photo:", "± 5 mm. Your measurement", "wins.", "", "Orange: the crossbar. It", "leaves the button, the jack", "and the sockets free."]), 5.6, 3.4)
    lines(g, 12, 185, L(["Vis M4 : 18 mm de traverse, 1 mm de rondelle, plus la profondeur du filetage de l'écran. Mesurez-la avec un cure-dent ; ne forcez jamais.", "Réglez l'écran avant de fermer le dos : entrée automatique, mise en veille quand le PC s'éteint."],
                       ["M4 screws: 18 mm of crossbar, 1 mm of washer, plus the thread depth of the monitor. Measure it with a toothpick; never force.", "Set the monitor up before closing the back: automatic input, standby when the PC turns off."]), 5.6, 3.3)
    out.append(g)

    # 11. dessus du pupitre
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
    deep = P.DU1 - P.DU0
    g.rect(X0 - P.DX, 0, X0 + P.DX, deep, "h")
    for x0, x1 in ((X0 - P.DX, X0 - P.DX + 18), (X0 + P.DX - 18, X0 + P.DX)):
        g.rect(x0, 18, x1, deep + 18)
    for u in (P.DU0, -20.0):
        q = P.DU1 - u + 18
        g.rect(X0 - P.DX + 18, q - 18, X0 + P.DX - 18, q)
    g.rect(4, 0, 2 * X0 - 4, 18)
    for s in (-1, 1):
        x0 = X0 + s * (P.DX + 6.35)
        g.rect(x0 - 6, 20, x0 + 6, 320, "k")
        x1 = X0 + s * (P.MI + 9)
        g.rect(x1 - 9, 0, x1 + 9, deep + 18, "b")
    g.dim((X0 - P.DX, deep + 18), (X0 + P.DX, deep + 18), 6)
    g.dim((0, deep + 18), (2 * X0, deep + 18), 12, num(P.CW))
    g.dim((4, 0), (2 * X0 - 4, 0), -5)
    g.dim((X0 - P.DX, 18), (X0 - P.DX, deep + 18), 10)
    g.dim((X0 + 80, 18), (X0 + 80, P.DU1 + 20.0), 0.01)
    x, y = g.p(X0 - 75, 100)
    g.text(x, y, L("vu de dessus, façade en bas", "seen from above, front at the bottom"), 3.2, "middle")
    c = PT["cote-pupitre-D"]
    g.view(200, 66, 0.2)
    g.poly(c["poly"])
    g.dim((0, 0), (deep, 0), -5)
    g.dim((0, 0), (0, c["poly"][-1][1]), 5)
    g.dim((deep, 0), (deep, c["poly"][2][1]), -5)
    g.dim((0, c["poly"][-1][1]), (205, c["poly"][-1][1]), 5)
    g.text(200, 44, nm("cote-pupitre") + L(", avant à droite", ", front on the right"), 3.4, bold=True)
    g.view(208, 122, 0.55)
    g.rect(0, -18, 40, 0)
    g.text(232, 128.5, L("plateau", "deck"), 3)
    g.rect(0, 0, -18, 95, "b")
    g.rect(13, 3, 31, 62)
    g.rect(13, 62, 60, 72)
    sv = P.SLIDE_V - P.VB - P.T                               # axe de la coulisse au-dessus du plateau
    g.rect(0.3, sv - 22.5, 12.7, sv + 22.5, "k")
    g.dim((0, 0), (0, sv), 13)
    g.dim((0, 82), (13, 82), 0.01, "13")
    g.text(250, 96, L("Coupe avant :", "Front section:"), 3.2, bold=True)
    g.text(250, 101, L("coulisse contre le flanc", "slide against the flank"), 3)
    lines(g, 26, 152, L([f"Axe de la coulisse à {num(sv)} mm au-dessus du plateau ({num(sv + P.T)} mm du bas du flanc), avant de la coulisse à " + num(P.UF - P.SLIDE_U - 300) + " mm du bord avant du flanc.", "Coulisses à billes de 300 mm, 12,7 mm d'épaisseur, sortie totale. On n'utilise que 200 mm de course : le pupitre reste bien tenu.",
                         "La targette se visse derrière la bande des boutons, inclinée comme elle. Elle tombe dans l'un des deux trous : pupitre rentré ou sorti.", "Encoche de 70 × 26 en bas des deux traverses, à 40 mm du bord : passage du câble des commandes.",
                         "Ce câble descend contre le dos de la borne, se fixe au plateau à 150 mm derrière l'axe, fait un U couché vers l'avant et revient se fixer", "devant la traverse arrière. Le U roule quand le pupitre sort : 30 cm de câble souple, 4 mm au plus, entre les deux points."],
                        [f"Slide centreline {num(sv)} mm above the deck ({num(sv + P.T)} mm from the bottom of the flank), front of the slide " + num(P.UF - P.SLIDE_U - 300) + " mm from the front edge of the flank.", "300 mm ball-bearing slides, 12.7 mm thick, full extension. Only 200 mm of travel is used, so the panel stays well supported.",
                         "The barrel bolt screws behind the button strip, tilted like it. It drops into one of the two holes: panel in or panel out.", "70 × 26 notch at the bottom of both cross rails, 40 mm from the edge: passage for the controls cable.",
                         "This cable runs down the arcade back, is fixed to the deck 150 mm behind the axle, makes a U on its side towards the front and comes back", "to the front of the rear rail. The U rolls as the panel slides out: 30 cm of flexible cable, 4 mm at most, between both points."]), 6.4, 3.5)
    out.append(g)

    # 12. cables et verin
    g = Page(L("Câbles et vérin, cachés dans les côtés", "Cables and strut, hidden inside the sides"), L("Vus de l'extérieur du meuble, peau retirée : l'avant est à droite pour le côté gauche, à gauche pour le côté droit.", "Seen from outside the cabinet, skin removed: the front is on the right for the left side, on the left for the right side."))
    k = 0.098
    for j, (sfx, th) in enumerate((("-G", 0), ("-G", 90), ("-G", 180), ("-D", 0), ("-D", 180))):
        x0 = 14 + j * 55
        g.view(x0, 112 + 440 * k, k)
        (xa, ya), (xb, yb_) = g.p(-6, 440), g.p(530, 1090)
        mir = f' transform="translate({2 * g.p(262, 0)[0]:.2f} 0) scale(-1 1)"' if sfx == "-D" else ""
        g.e.append(f'<g{mir}><clipPath id="v{j}"><rect x="{xa:.1f}" y="{yb_:.1f}" width="{xb - xa:.1f}" height="{ya - yb_:.1f}"/></clipPath><g clip-path="url(#v{j})">')
        g.rect(10, 440, 482, P.H)
        c = PT["joue" + sfx]
        back = lambda a, b: (482 - a, b + P.FOOT)
        for x, q in PT.items():
            if x.startswith("latte") and x.endswith("-1" + sfx):
                g.poly([back(*k_) for k_ in q["poly"]], "o")
        for q in c["windows"]:
            g.poly([back(a_, min(b_, P.SIDE_H)) for a_, b_ in q], "h")
        W = arcade(g, th, strut=sfx == "-D", loop=sfx == "-G")
        g.hole(z(P.AXZ), P.AXY, P.HUB_BORE if sfx == "-G" else P.HUB_R)
        if sfx == "-G":
            pts = [W((u, v)) for _, u, v in LOOP["arcade"][:26]]
            g.e.append(f'<path d="M{"L".join("%.2f %.2f" % g.p(*q) for q in pts)}" stroke="#1f6f8b" stroke-opacity=".55" stroke-width="{14 * k:.2f}" fill="none"/>')
            pts = [(z(P.AXZ + u), P.AXY + v) for _, u, v in LOOP["cabinet"]]
            g.e.append(f'<path d="M{"L".join("%.2f %.2f" % g.p(*q) for q in pts)}" stroke="#1f6f8b" stroke-width="{14 * k:.2f}" fill="none"/>')
        g.e.append("</g></g>")
        x, y = g.p(262, 440)
        g.text(x, y + 6, {0: L("debout", "upright"), 90: L("à mi-course", "halfway"), 180: L("rangée", "stowed")}[th], 3.5, "middle", True)
        if sfx == "-G":
            g.text(x, y + 10.6, L("rayon", "radius") + f" {LOOP['radius'][LOOP['angles'].index(th)]} mm", 3, "middle", color="#59646b")
    g.text(14 + 82, 36, L("Côté gauche : les câbles", "Left side: the cables"), 3.8, "middle", True)
    g.text(14 + 3 * 55 + 52, 36, L("Côté droit : le vérin", "Right side: the strut"), 3.8, "middle", True)
    g.text(12, 132, L("Six câbles de 5 mm au plus, 2 m chacun", "Six cables, 5 mm at most, 2 m each"), 3.8, bold=True)
    tab = L([("Image du PC", "DisplayPort souple"), ("Image, console", "HDMI souple"), ("Commandes", "USB, vers le hub de la borne"), ("LED et ampli", "12 V, 2 fils"), ("Écran", "le fil basse tension de son bloc secteur"), ("Marche et reset", "4 fils fins, vers le PC")],
            [("PC picture", "flexible DisplayPort"), ("Console picture", "flexible HDMI"), ("Controls", "USB, to the arcade hub"), ("LEDs and amplifier", "12 V, 2 wires"), ("Monitor", "the low-voltage lead of its power brick"), ("Power and reset", "4 thin wires, to the PC")])
    for j, (a, b) in enumerate(tab):
        g.text(12, 139 + j * 5.2, a, 3.3, bold=True)
        g.text(44, 139 + j * 5.2, b, 3.3)
    lo = min(c_["r"] for c_ in LOOP["cases"])
    lines(g, 12, 172, L([f"Entre la sortie du moyeu et le collier : {num(cables.LENGTH)} mm, à 2 cm près.", "Repérez ces deux endroits au ruban. Le son reste dans la borne.", f"Rayon le plus serré : {min(LOOP['radius'])} mm ; {lo:.0f} mm avec 2 cm d'erreur.", "Un câble se change sans rien démonter : attachez le neuf à l'ancien,", "tirez par la sortie de l'étagère."],
                        [f"Between the hub exit and the clip: {num(cables.LENGTH)} mm, within 2 cm.", "Mark both places with tape. The sound stays in the arcade.", f"Tightest radius: {min(LOOP['radius'])} mm; {lo:.0f} mm with a 2 cm error.", "A cable can be replaced without taking anything apart: tie the new", "one to the old one and pull from the shelf outlet."]), 5.4, 3.3)
    g.text(152, 132, L("Un seul vérin à gaz", "A single gas strut"), 3.8, bold=True)
    lines(g, 152, 139, L([f"{num(P.STRUT_F)} N, course 120 mm, tube Ø 18 au plus, tige Ø 8.", f"{num(P.STRUT_OUT)} mm entre rotules sorti, {num(P.STRUT_IN)} mm rentré ; rotules à vis M8.", f"Sur la borne : {num(-P.STRUT_B[0])} mm derrière l'axe, {num(P.STRUT_B[1])} mm plus haut.", f"Sur la trappe : {num(P.STRUT_A[0])} mm devant l'axe, {num(-P.STRUT_A[1])} mm plus bas.", "Tige du côté de la borne, tube du côté de la trappe.", "",
                           "Bloquez toujours la borne avec les deux broches avant de le poser", "ou de le retirer : il pousse avec 70 kg.", "Pour le changer : borne debout, dévissez la trappe, déclipsez la", "rotule du haut par le volet.", "Pesez la partie qui bascule avant de l'acheter."],
                          [f"{num(P.STRUT_F)} N, 120 mm stroke, Ø 18 tube at most, Ø 8 rod.", f"{num(P.STRUT_OUT)} mm between balls extended, {num(P.STRUT_IN)} mm compressed; M8 ball studs.", f"On the arcade: {num(-P.STRUT_B[0])} mm behind the axle, {num(P.STRUT_B[1])} mm higher.", f"On the hatch: {num(P.STRUT_A[0])} mm in front of the axle, {num(-P.STRUT_A[1])} mm lower.", "Rod towards the arcade, tube towards the hatch.", "",
                           "Always lock the arcade with both pins before fitting or removing it:", "it pushes with 70 kgf.", "To replace it: arcade upright, unscrew the hatch, unclip the upper", "ball through the flap.", "Weigh the flipping part before buying it."]), 5.4, 3.3)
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
    g.rect(4.5, b - 10, 379.5, b, "b")
    g.dim((0, b), (a, b), 6)
    g.dim((0, 0), (0, b), 8)
    prev = 0
    for y in (95.0, 455.0, 815.0):
        g.dim((a, 0), (a, y - P.DOOR_Y0 + 30), -7 - 6 * prev)
        prev += 1
    for j, s in enumerate(L(["Trois charnières par porte, ailes vissées sur la face avant de la porte et", "sur la face extérieure du côté : l'axe se trouve à l'angle du meuble.", "La charnière doit pouvoir s'ouvrir à 270° : vérifiez-le en magasin.", "Pliée, elle doit laisser environ 6 mm entre la porte et le côté.", "Ses vis traversent la peau et prennent dans la latte avant.", "",
                              "En bleu : le couvre-joint de 10 × 10, collé au dos, en haut.", "Un aimant de placard en bas de chaque porte suffit à les tenir fermées.", "", "Autre solution, plus discrète : charnière Hettich Selekta Pro 2000", "en version 270° (à encastrer, suivez sa notice de perçage)."],
                             ["Three hinges per door, leaves screwed to the front face of the door and", "to the outer face of the side: the pivot sits at the cabinet corner.", "The hinge must open to 270°: check it in the store.", "Folded, it must leave about 6 mm between door and side.", "Its screws go through the skin into the front strip.", "",
                              "In blue: the 10 × 10 top strip, glued to the back, at the top.", "A cupboard magnet at the bottom of each door keeps it closed.", "", "A more discreet option: Hettich Selekta Pro 2000 hinge,", "270° version (recessed, follow its drilling instructions)."])):
        g.text(152, 60 + j * 6, s, 3.6)
    out.append(g)

    # 16 et 17. gabarits a l'echelle 1
    def template(title, note, x0, y0, dx, texts, draw):
        g = Page(title, note)
        g.view(x0, y0, 1.0)
        draw(g)
        X, Yy = g.p(0, 0)
        g.e.append(f'<path d="M{X - 6:.2f} {Yy:.2f}h12M{X:.2f} {Yy - 6:.2f}v12" stroke="#d2561a" stroke-width=".3" fill="none"/>')
        g.text(X + 2, Yy - 2, L("axe", "axle"), 3.2, color="#d2561a")
        g.e.append('<path d="M180 192h100M180 189.5v5M280 189.5v5" stroke="#1c2226" stroke-width=".4" fill="none"/>')
        g.text(230, 190.5, L("doit mesurer 100 mm", "must measure 100 mm"), 3.2, "middle")
        lines(g, dx, 40, texts, 6, 3.5)
        out.append(g)

    def notch(g):
        g.poly(P.NOTCH, "g")
        g.poly(P.box(P.MOUTH[0], P.FLAP[1] - 9, P.MOUTH[1], 45), "g")
        g.e.append('<path class="b" d="M%.2f %.2fL%.2f %.2f"/>' % (*g.p(-88, 45), *g.p(84, 45)))
        X, Yy = g.p(-90, 45)
        g.text(X, Yy - 1.5, L("haut de la joue", "top of the lining"), 3.2, color="#45598a")
        g.hole(0, 0, P.HUB_R)
        g.hole(*P.STRUT_B, 8)
    template(L("Gabarit à l'échelle 1 : demi-anneau, côté droit", "Full-size template: half ring, right side"), L("Imprimez à 100 %, sans mise à l'échelle, et vérifiez la barre de 100 mm. Vu de l'intérieur du meuble, avant à droite.", "Print at 100%, no scaling, and check the 100 mm bar. Seen from inside the cabinet, front on the right."), 100, 122, 194,
             L(["À coller sur la joue droite, face intérieure,", "le trait bleu sur le bord du haut.", "", "En orange : ce qui se retire, demi-anneau", "et encoche du volet.", "Le trou d'axe se perce d'abord, Ø 40.", "Le petit cercle montre la rotule,", "borne debout."], ["Stick it on the right lining, inner face,", "with the blue line on the top edge.", "", "Orange: what is cut away, half ring", "and flap notch.", "Drill the Ø 40 axle hole first.", "The small circle shows the ball stud,", "arcade upright."]), notch)

    def channel(g):
        w = PT["flanc-G"]["windows"][0]
        g.poly([(a + P.UB, b + P.VB) for a, b in w], "g")
        g.hole(0, 0, P.HUB_BORE)
        g.e.append('<path class="b" d="M%.2f %.2fL%.2f %.2f"/>' % (*g.p(-135, P.VB), *g.p(15, P.VB)))
        X, Yy = g.p(-135, P.VB)
        g.text(X, Yy - 1.5, L("bas du flanc", "bottom of the flank"), 3.2, color="#45598a")
        d = "M" + "L".join("%.2f %.2f" % g.p(u, v) for _, u, v in LOOP["arcade"][:25])
        g.e.append(f'<path d="{d}" stroke="#1f6f8b" stroke-width="14" stroke-opacity=".35" fill="none"/>')
        for v, u in P.HUB_SCREWS_G:
            g.hole(u, v, 3)
    template(L("Gabarit à l'échelle 1 : canal des câbles, flanc gauche", "Full-size template: cable channel, left flank"), L("Imprimez à 100 %, sans mise à l'échelle, et vérifiez la barre de 100 mm. Vu de l'extérieur de la borne, avant à droite.", "Print at 100%, no scaling, and check the 100 mm bar. Seen from outside the arcade, front on the right."), 160, 149, 212,
             L(["À coller sur le flanc gauche,", "face extérieure, le trait bleu", "sur le bord du bas.", "", "En orange : ce qui se retire.", "En bleu : le passage des câbles.", "Petits cercles : vis du moyeu,", "à percer à Ø 3."], ["Stick it on the left flank, outer", "face, with the blue line on the", "bottom edge.", "", "Orange: what is cut away.", "Blue: the path of the cables.", "Small circles: hub screws, drill", "at Ø 3."]), channel)
    return out
