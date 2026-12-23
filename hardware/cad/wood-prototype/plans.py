# SPDX-License-Identifier: CERN-OHL-P-2.0
# Attribution : FoldCade contributors
"""Plans cotes du prototype en bois (SVG au format A4 paysage), tires de proto_model.py."""
from math import atan2, degrees

import numpy as np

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
        foot = "FoldCade, prototype simplifié en bois · cotes en mm · CERN-OHL-P-2.0, FoldCade contributors" if lang == "fr" else "FoldCade, simplified wooden prototype · dimensions in mm · CERN-OHL-P-2.0, FoldCade contributors"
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
    out = []

    # 1. ensemble
    g = Page(L("Vue d'ensemble, de profil", "Overall side view"), L("À gauche, meuble fermé. À droite, en jeu. Le module est en gris, le pupitre et la plaque en orange.", "Left, closed cabinet. Right, in play. The module is grey, the panel and the plate are orange."))
    k = 0.094
    for x0, th, lab in ((62, 180, L("Fermé", "Closed")), (178, 0, L("En jeu", "In play"))):
        g.view(x0, 192, k)
        play = th == 0
        g.rect(0, P.FOOT, 482, P.H)
        g.rect(482, P.DOOR_Y0, 500, P.DOOR_Y1, "h") if not play else None
        z = lambda zz: zz + 500
        sg = -1 if th else 1
        g.poly([(z(P.AXZ + sg * u), P.AXY + sg * v) for u, v in P.FLANK], "k")
        pl = P.PLATE_TRAVEL if play else 0
        g.rect(z(P.PZ0 + pl), 0, z(P.PZ1 + pl), P.t, "g")
        if play:
            g.rect(z(P.AXZ + P.DU0 + P.TRAVEL), P.AXY - 25, z(P.AXZ + P.UF + P.TRAVEL), P.AXY + 45, "g")
            g.dim((0, 0), (0, P.AXY + 812), 12)
            g.dim((z(P.AXZ + P.UF), P.AXY + 45), (z(P.AXZ + P.UF + P.TRAVEL), P.AXY + 45), 5)
            g.dim((z(P.PZ1), 0), (z(P.PZ1 + pl), 0), -5)
            g.dim((z(P.AXZ + P.UF + P.TRAVEL), 0), (z(P.AXZ + P.UF + P.TRAVEL), P.H), -7)
        else:
            g.dim((0, 0), (0, P.H), 12)
            g.dim((0, P.H), (500, P.H), 6)
            g.dim((500, 0), (500, P.AXY), -9)
        g.hole(z(P.AXZ), P.AXY, 24)
        x, y = g.p(250, P.H if th else P.AXY + 812)
        g.text(x, y - 13, lab, 4.2, "middle", True)
    out.append(g)

    # 2. debit
    g = Page(L("Plan de débit : trois panneaux de 2500 × 1220", "Cutting plan: three 2500 × 1220 sheets"), L("Contreplaqué peuplier : deux panneaux de 18 mm, un de 10 mm. Trait de scie compté : 4 mm.", "Poplar plywood: two 18 mm sheets, one 10 mm sheet. Saw kerf allowed: 4 mm."))
    k = 0.054
    spots = [(12, 97), (152, 97), (12, 178)]
    sheets = [(18, s) for s in nesting.nest(18.0)] + [(10, s) for s in nesting.nest(10.0)]
    for (x0, y0), (th, s) in zip(spots, sheets):
        g.view(x0, y0, k)
        g.rect(0, 0, *nesting.SHEET, "h")
        x, y = g.p(0, nesting.SHEET[1])
        g.text(x, y - 1.8, L(f"Épaisseur {th} mm", f"{th} mm thick"), 3.4, bold=True)
        for ref, a, b, p, q in s:
            g.rect(a, b, a + p, b + q)
            x, y = g.p(a + p / 2, b + q / 2)
            big = min(p, q) > 200
            if 90 < min(p, q) <= 200:
                g.text(x, y + 1, f"{C[ref]}  {num(p)} × {num(q)}", 2.6, "middle")
            elif min(p, q) >= 45:
                g.text(x, y + (0.4 if big else 0.9), C[ref], 4.2 if big else 2.5, "middle", True)
            if big:
                g.text(x, y + 4, f"{num(p)} × {num(q)}", 2.5, "middle")
    x = 156
    for j, s in enumerate(L(["Faites débiter les grands rectangles en magasin.", "Les flancs (B) se découpent ensuite à la scie sauteuse, ligne droite", "après ligne droite : voir leur plan.", "Les petites pièces sans lettre (cales, baguettes) se tirent des chutes.", "", "Le deuxième panneau de 18 n'est presque pas entamé :", "un demi-panneau de 1250 × 1220 suffit."],
                             ["Have the large rectangles cut at the store.", "Then cut the flanks (B) with a jigsaw, one straight line", "after another: see their drawing.", "Small parts without a letter (blocks, strips) come from offcuts.", "", "The second 18 mm sheet is barely used:", "half a sheet, 1250 × 1220, is enough."])):
        g.text(x, 122 + j * 5.4, s, 3.5)
    out.append(g)

    # 3. liste de debit
    g = Page(L("Liste de débit", "Cut list"), L("Cotes finies, en mm.", "Finished sizes, in mm."))
    rows = nesting.cut_list()
    half = (len(rows) + 1) // 2
    for i, (ref, fr, en, th, a, b, q) in enumerate(rows):
        x, y = 12 + (i // half) * 139, 34 + (i % half) * 9.6
        if i % half == 0:
            for dx, s in ((8, L("Pièce", "Part")), (72, L("Longueur × largeur", "Length × width")), (108, L("Ép.", "Thk.")), (122, L("Nb", "Qty"))):
                g.text(x + dx, y - 6, s, 2.9, color="#59646b")
        g.text(x, y, C[ref], 4, bold=True, color="#d2561a")
        g.text(x + 8, y, fr if lang == "fr" else en, 3.5)
        g.text(x + 72, y, f"{num(a)} × {num(b)}", 3.5)
        g.text(x + 108, y, num(th), 3.5)
        g.text(x + 122, y, q, 3.5, bold=True)
        g.e.append(f'<path class="d" d="M{x} {y + 2.6}h130" stroke-opacity=".4"/>')
    out.append(g)

    # 4. cote du meuble
    c = PT["cote-D"]
    w, h = c["poly"][2]
    g = Page(f"{nm('cote')} (× 2)", L("Vu de l'intérieur, chant avant à gauche. Le deuxième est son miroir. Tout se trace sur une seule ligne, à 45 mm du haut.", "Seen from inside, front edge on the left. The second one is mirrored. Everything is marked on one line, 45 mm from the top."))
    g.view(60, 194, 0.153)
    g.rect(0, 0, w, h)
    ax, py = c["holes"][0], c["holes"][1]
    yb = P.AXY - P.FOOT
    for u in (-P.BLOCK_U, P.BLOCK_U):
        ca = -P.AXZ - P.T - u
        g.rect(ca - 25, yb - 55, ca + 25, yb - 15, "g")
    g.hole(ax[0], ax[1], ax[2])
    g.hole(py[0], py[1], py[2])
    g.rect(0, P.FLOOR0 - P.FOOT, w, P.FLOOR1 - P.FOOT, "b")
    g.dim((0, h), (ax[0], h), 5)
    g.dim((0, h), (py[0], h), 11)
    g.dim((0, h), (w, h), 17)
    g.dim((w, 0), (w, h), -12)
    g.dim((w, yb), (w, h), -5)
    g.dim((0, 0), (0, P.FLOOR0 - P.FOOT), 5)
    x = 165
    for j, s in enumerate(L([f"Trou d'axe : Ø {num(ax[2])}, traversant (bague imprimée).", f"Trou de broche : Ø {num(py[2])}, à percer module en place,", "à travers le côté et le flanc en une seule fois.", "", "En orange : les deux cales de butée (50 × 40 × 10), collées et vissées.",
                              f"Dessus des cales à {num(15 + P.H - P.AXY)} mm du haut du côté,", f"centres à {num(-P.AXZ - P.T - P.BLOCK_U)} et {num(-P.AXZ - P.T + P.BLOCK_U)} mm du chant avant.", "", "En bleu : la position du fond, vissé à travers le côté.", "",
                              "Marquez d'abord la ligne à 45 mm du haut : tout se mesure dessus."],
                             [f"Axle hole: Ø {num(ax[2])}, through (printed bushing).", f"Pin hole: Ø {num(py[2])}, drilled with the module in place,", "through side and flank in one go.", "", "In orange: the two stop blocks (50 × 40 × 10), glued and screwed.",
                              f"Block tops {num(15 + P.H - P.AXY)} mm below the top of the side,", f"centres {num(-P.AXZ - P.T - P.BLOCK_U)} and {num(-P.AXZ - P.T + P.BLOCK_U)} mm from the front edge.", "", "In blue: the floor position, screwed through the side.", "",
                              "First mark the line 45 mm from the top: everything is measured on it."])):
        g.text(x, 60 + j * 6, s, 3.6)
    out.append(g)

    # 5. flanc du module
    c = PT["flanc-D"]
    pts = c["poly"]
    g = Page(f"{nm('flanc')} (× 2)", L("Contreplaqué de 18, tiré d'un rectangle de 857 × 440. Que des lignes droites. Avant à droite.", "18 mm plywood, from an 857 × 440 rectangle. Straight lines only. Front on the right."))
    g.view(38, 192, 0.182)
    g.poly(pts)
    for i in range(1, 7):
        b = PT.get(f"tasseau-{i}-D")
        if b is not None:
            M = b["M"]
            cs = [M @ np.array([0, bb, cc, 1]) for bb, cc in ((0, 0), (b["poly"][2][1], 0), (b["poly"][2][1], 20), (0, 20))]
            g.poly([(v[2] - P.AXZ - P.UB, v[1] - P.AXY - P.VB) for v in cs], "b")
    g.rect(-P.UB - P.BLOCK_U - 25, 30, -P.UB - P.BLOCK_U + 25, 60, "g")
    for a, b, d, lab in c["holes"]:
        g.hole(a, b, d)
    g.dim((0, 0), (440, 0), -5)
    g.dim((0, 0), (0, 737), 6)
    g.dim((0, 0), (0, 857), 13)
    g.dim((0, 857), (210, 857), 5)
    for i, (a, b) in enumerate(pts):
        x, y = g.p(a, b)
        dx, dy, an = {0: (-1.5, 5, "end"), 1: (2, 5, "start"), 2: (2, 1, "start"), 3: (1.5, -1.5, "start"), 4: (2, 1, "start"), 5: (-1.6, 1.2, "end"), 6: (2, 2.5, "start"), 7: (2, 0, "start"), 8: (0, -1.4, "middle"), 9: (-1.5, 0, "end")}[i]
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
    g.text(x + 72, 34, L("Trous (mm)", "Holes (mm)"), 3.8, bold=True)
    for j, (s, (a, b, d, _)) in enumerate(zip(L(["Axe", "Broche, borne", "Broche, rangé", "Câble (facultatif)"], ["Axle", "Pin, upright", "Pin, stowed", "Cable (optional)"]), c["holes"])):
        g.text(x + 72, 46 + j * 5.2, s, 3.6)
        g.text(x + 105, 46 + j * 5.2, f"{num(a)} ; {num(b)}", 3.6)
        g.text(x + 128, 46 + j * 5.2, f"Ø {num(d)}", 3.6)
    for j, s in enumerate(L(["Axe, broches et cale sont sur une même ligne, à 45 mm du bas.", "Le trou d'axe est fraisé côté intérieur : la tête de vis doit affleurer.", "Les trous de broche se percent à travers le côté, avant de poser les coulisses.", "", "En orange : la cale mobile (50 × 30 × 10), sur la face extérieure,", f"centrée à {num(P.BLOCK_U)} mm derrière l'axe.", "En bleu : les tasseaux 20 × 20, sur la face intérieure,", "en retrait de 10 mm du bord : les panneaux viennent à fleur."],
                             ["Axle, pins and block sit on one line, 45 mm from the bottom.", "Countersink the axle hole on the inner face: the screw head must be flush.", "Drill the pin holes through the side, before fitting the slides.", "", "In orange: the moving block (50 × 30 × 10), on the outer face,", f"centred {num(P.BLOCK_U)} mm behind the axle.", "In blue: the 20 × 20 battens, on the inner face,", "set back 10 mm from the edge: the panels end up flush."])):
        g.text(x, 110 + j * 5.8, s, 3.6)
    out.append(g)

    # 6. panneaux de facade
    g = Page(L("Panneaux de l'écran et des haut-parleurs", "Screen and speaker panels"), L("Contreplaqué de 10, vissé sur les tasseaux. Ouverture prévue pour un écran de 27 pouces : mesurez le vôtre avant de découper.", "10 mm plywood, screwed onto the battens. Opening for a 27-inch monitor: measure yours before cutting."))
    c = PT["panneau-ecran"]
    a, b = c["poly"][2]
    g.view(30, 118, 0.2)
    g.rect(0, 0, a, b)
    wd = c["windows"][0]
    g.rect(wd[0][0], wd[0][1], wd[2][0], wd[2][1], "h")
    g.dim((0, b), (a, b), 6)
    g.dim((0, 0), (0, b), 6)
    g.dim((wd[0][0], 60), (wd[1][0], 60), 0.01)
    g.dim((420, wd[0][1]), (420, wd[2][1]), 0.01)
    g.dim((0, 0), (wd[0][0], 0), -5)
    g.dim((a, 0), (a, wd[0][1]), -5)
    x, y = g.p(a / 2, b / 2 + 30)
    g.text(x, y, nm("panneau-ecran"), 4, "middle", True)
    c = PT["bandeau-bas"]
    a, b = c["poly"][2]
    g.view(30, 190, 0.2)
    g.rect(0, 0, a, b)
    for h in c["holes"]:
        g.hole(h[0], h[1], h[2])
    g.dim((0, 0), (0, b), 6)
    g.dim((0, 0), (c["holes"][0][0], 0), -5)
    g.dim((a, 0), (a, c["holes"][0][1]), -5)
    x, y = g.p(a / 2, b / 2)
    g.text(x, y, nm("bandeau-bas"), 4, "middle", True)
    g.text(x, y + 6, L("trous Ø 80, facultatifs", "Ø 80 holes, optional"), 3.2, "middle")
    g.text(185, 50, L("Panneaux sans découpe", "Plain panels"), 3.8, bold=True)
    for j, r in enumerate(("tablette", "sous-fronton", "fronton", "dessus-fronton", "pan-coupe", "dos-module")):
        a, b = PT[r]["poly"][2]
        g.text(185, 57 + j * 6, f"{nm(r)}", 3.6)
        g.text(262, 57 + j * 6, f"{num(a)} × {num(b)}", 3.6, "end")
    g.text(185, 100, L("Toutes les traverses du module font 664 mm de large :", "Every cross panel of the module is 664 mm wide:"), 3.6)
    g.text(185, 105.5, L("un seul réglage de guide pour la scie.", "a single saw fence setting."), 3.6)
    out.append(g)

    # 7. dessus du pupitre
    c = PT["dessus-pupitre"]
    a, b = c["poly"][2]
    g = Page(nm("dessus-pupitre"), L("Contreplaqué de 10, vu de dessus, joueurs en bas. Pour un premier essai du mouvement, ne percez que les deux trous de targette.", "10 mm plywood, seen from above, players at the bottom. For a first test of the motion, drill only the two barrel-bolt holes."))
    g.view(32, 176, 0.34)
    g.rect(0, 0, a, b)
    fl = lambda v: b - v                                     # avant en bas
    for h in c["holes"]:
        g.hole(h[0], fl(h[1]), h[2])
    ho = c["holes"]
    g.dim((0, b), (a, b), 6)
    g.dim((0, 0), (0, b), 8)
    for j, i in enumerate((0, 2, 3, 4)):
        g.dim((0, 0), (ho[i][0], 0), -5 - 5.5 * j)
    st, bt, vr = ho[0], ho[2], ho[-2:]
    g.dim((a, 0), (a, fl(st[1])), -5)
    g.dim((a, 0), (a, fl(ho[2][1])), -10.5)
    g.dim((a, 0), (a, fl(ho[5][1])), -16)
    g.dim((a / 2, b), (a / 2, fl(vr[1][1])), 5)
    g.dim((a / 2, fl(vr[1][1])), (a / 2, fl(vr[0][1])), 5)
    x = 272
    for h, s, an in ((ho[0], "Ø 24", "end"), (ho[2], "Ø 30", "start"), (vr[0], "Ø 10", "start")):
        px, py_ = g.p(h[0], fl(h[1]))
        g.text(px + (h[2] / 2 * g.k + 1.5) * (1 if an == "start" else -1), py_ - (6 if h[2] == 30 else 2.5), s, 3.2, an, True)
    g.text(150, 190, L("Joueur 2 : mêmes cotes, décalées de 320 mm vers la droite.", "Player 2: same dimensions, shifted 320 mm to the right."), 3.4)
    out.append(g)

    # 8. caisson du pupitre
    g = Page(L("Caisson du pupitre et coulisses", "Panel box and slides"), L("Tout en 18 mm, collé et vissé. Le dessus de 10 se pose par-dessus.", "All 18 mm, glued and screwed. The 10 mm top goes over it."))
    g.view(30, 138, 0.22)
    g.rect(P.MI - P.DX, 0, P.MI + P.DX, 402, "h")
    X0 = P.MI
    for x0, x1 in ((X0 - P.DX, X0 - P.DX + 18), (X0 + P.DX - 18, X0 + P.DX)):
        g.rect(x0, 18, x1, 420)
    for u in (P.DU0, -20.0):
        q = P.DU1 - u + 18
        g.rect(X0 - P.DX + 18, q - 18, X0 + P.DX - 18, q)
    g.rect(4, 0, 660, 18)
    for s in (-1, 1):
        x0 = X0 + s * (P.DX + 6.35)
        g.rect(x0 - 6, 20, x0 + 6, 320, "k")
        x1 = X0 + s * (P.MI + 9)
        g.rect(x1 - 9, 0, x1 + 9, 420, "b")
    g.dim((X0 - P.DX, 420), (X0 + P.DX, 420), 9)
    g.dim((0, 420), (2 * P.MI, 420), 16, "664")
    g.dim((4, 0), (660, 0), -6)
    g.dim((X0 - P.DX, 18), (X0 - P.DX, 420), 13)
    g.dim((X0 + 80, 18), (X0 + 80, P.DU1 + 20.0), 0.01)
    x, y = g.p(X0 - 40, 100)
    g.text(x, y, L("vu de dessus, façade en bas", "seen from above, front at the bottom"), 3.2, "middle")
    g.view(200, 110, 0.55)
    g.rect(0, -18, 40, 0)
    g.text(224, 116.5, L("plateau", "deck"), 3)
    g.rect(0, 0, -18, 110, "b")
    g.rect(13, 3, 31, 62)
    g.rect(13, 62, 60, 72)
    g.rect(0.3, 9.5, 12.7, 54.5, "k")
    g.dim((0, 0), (0, 32), 13)
    g.dim((31, 3), (31, 62), -6)
    g.dim((0, 90), (13, 90), 0.01, "13")
    g.text(200, 44, L("Coupe avant : coulisse à droite du flanc", "Front section: slide next to the flank"), 3.4, bold=True)
    for j, s in enumerate(L(["Axe de la coulisse à 32 mm au-dessus du plateau (50 mm du bas du flanc).", "Avant de la coulisse à 20 mm du bord avant du flanc.", "Coulisses à billes de 300 mm, 12,7 mm d'épaisseur, sortie totale.", "On n'utilise que 200 mm de course : le pupitre reste bien tenu.", "La targette, vissée au milieu du panneau bas, tombe dans l'un des deux trous", "du dessus : pupitre rentré ou pupitre sorti. Limitez-la à 8 mm de pénétration."],
                             ["Slide centreline 32 mm above the deck (50 mm from the bottom of the flank).", "Front of the slide 20 mm from the front edge of the flank.", "300 mm ball-bearing slides, 12.7 mm thick, full extension.", "Only 200 mm of travel is used, so the panel stays well supported.", "The barrel bolt, screwed to the middle of the lower panel, drops into one of", "the two holes of the top: panel in or panel out. Keep it to 8 mm deep."])):
        g.text(30, 161 + j * 6, s, 3.6)
    out.append(g)

    # 9. socle et plaque
    g = Page(L("Socle et plaque au sol", "Base and floor plate"), L("Coupe de profil. La plaque glisse au sol, sous le meuble ; on la tire du pied.", "Side section. The plate slides on the floor, under the cabinet; pull it out with your foot."))
    for x0, y0, pl, lab in ((30, 70, 0, L("Plaque rentrée", "Plate in")), (30, 118, P.PLATE_TRAVEL, L("Plaque sortie : la barre bute contre la traverse", "Plate out: the bar stops against the rail"))):
        g.view(x0, y0, 0.3)
        z = lambda zz: zz + 500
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

    # 10. portes et dos
    c = PT["porte-D"]
    a, b = c["poly"][2]
    g = Page(f"{nm('porte')} (× 2)", L("Contreplaqué de 18, vue de face, porte droite. L'autre est son miroir.", "18 mm plywood, front view, right door. The other one is mirrored."))
    g.view(45, 193, 0.168)
    g.rect(0, 0, a, b)
    for y in (95.0, 455.0, 815.0):
        g.rect(a - 38, y - P.DOOR_Y0, a + 5, y - P.DOOR_Y0 + 60, "k")
    g.rect(4.5, b - 10, 339.5, b, "b")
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
