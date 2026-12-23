# SPDX-License-Identifier: CERN-OHL-P-2.0
# Attribution : FoldCade contributors
"""Aide au levage de la borne de 32 pouces : effort a la poignee, sans aide puis avec deux verins a gaz.
Lifting aid of the 32-inch arcade: force at the handle, without help then with two gas struts.

  python lift_assist.py            ecrit docs/viewer/iter-0013/renders/aide-levage.{fr,en}.svg
Cotes en mm reels, repere de l'axe : u vers l'avant, v vers le haut. Masses estimees a partir des panneaux :
a corriger apres pesee. B = rotule sur la borne, A = rotule sur le meuble.
"""
from math import *
from pathlib import Path

import numpy as np

g = 9.81
RHO, CW = 480e-9, 734.0                    # peuplier (kg/mm3), largeur utile
def pan(a,b,th=10): return (hypot(b[0]-a[0],b[1]-a[1])*CW*th*RHO,((a[0]+b[0])/2,(a[1]+b[1])/2))
def poly(p):
    A=cx=cy=0
    for i in range(len(p)):
        x0,y0=p[i];x1,y1=p[(i+1)%len(p)];c=x0*y1-x1*y0;A+=c;cx+=(x0+x1)*c;cy+=(y0+y1)*c
    return abs(A/2),(cx/(3*A),cy/(3*A))
t=radians(10);L=440;s0=(30,45);s1=(0,145);s2=(-L*sin(t),145+L*cos(t));so=(215,676);tf=(215,792);tb=(-160,792);bk=(-225,742);u0=(-225,-45);u1=(225,-45)
cheek=[(-225,-45),(225,-45),(225,41),(48,65),(-30,560),so,tf,tb,bk]
A,c=poly(cheek); m=[(2*A*18*RHO,c)]
for a,b,th in ((u0,u1,18),(s0,s1,10),(s2,so,10),(so,tf,10),(tf,tb,10),(tb,bk,10),(bk,u0,10),((-190,55),(20,55),10)): m.append(pan(a,b,th))
sc=((s1[0]+s2[0])/2,(s1[1]+s2[1])/2); n=(-cos(t),-sin(t))
m+=[(4.6*734/664,(-10,15)),(6.3,(sc[0]+n[0]*45,sc[1]+n[1]*45)),(734*200*18*RHO,(sc[0]+n[0]*100,sc[1]+n[1]*100)),(2.4,(120,720)),(1.0,(-60,120))]
M=sum(a for a,_ in m); cg=[sum(a*q[i] for a,q in m)/M for i in (0,1)]
RH=hypot(*tf)
print(f"module {M:.1f} kg, centre de gravite {cg[0]:.0f},{cg[1]:.0f} ; poignee a {RH:.0f} mm")
B=(0.,110.); A=(120.,-450.); F0,Lo,Lc=250.,585.,335.
deg=np.arange(0,180.01,.5); th=np.radians(deg)
Tg=M*g*(cg[0]*np.cos(th)+cg[1]*np.sin(th))/1000
bx=B[0]*np.cos(th)+B[1]*np.sin(th); by=-B[0]*np.sin(th)+B[1]*np.cos(th); L=np.hypot(bx-A[0],by-A[1])
T=2*F0*(1+.25*(Lo-L)/(Lo-Lc))*np.gradient(L,th,edge_order=2)/1000
e0,e1=Tg/(RH/1000),(Tg+T)/(RH/1000)
TX=dict(fr=dict(a="Borne droite",b="Borne rangée",axe="axe",v="vérin à gaz 250 N, un par côté",y="effort à la poignée (N)",x="angle du retournement",s="sans aide",w="avec deux vérins",lim="limite du cahier des charges",d="debout",r="rangée"),
        en=dict(a="Arcade upright",b="Arcade stowed",axe="axle",v="250 N gas strut, one per side",y="force at the handle (N)",x="flip angle",s="no help",w="with two struts",lim="specification limit",d="upright",r="stowed"))
INK,MUT,WOOD,DARK,OR="#23282d","#5c646a","#e2c69c","#6b747c","#d2561a"
def path(p,f): return "M"+"L".join("%.1f %.1f"%f(q) for q in p)+"Z"
def side(ox,t,title,lab):
    c,s=cos(t),sin(t); k=.36; y0=760
    X=lambda x:ox+x*k; Y=lambda y:y0-y*k
    W=lambda q:(X(245+q[0]*c+q[1]*s),Y(905-q[0]*s+q[1]*c))
    b=W(B); a=(X(245+A[0]),Y(905+A[1])); ax=(X(245),Y(905)); n=hypot(b[0]-a[0],b[1]-a[1]); d=((b[0]-a[0])/n,(b[1]-a[1])/n); m=(a[0]+d[0]*300*k,a[1]+d[1]*300*k)
    o=[f'<rect x="{X(0):.1f}" y="{Y(950):.1f}" width="{500*k:.1f}" height="{937*k:.1f}" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>',
       f'<path d="{path(cheek,W)}" fill="{DARK}" fill-opacity=".85" stroke="{INK}" stroke-width="2"/>',
       f'<path d="M{a[0]:.1f} {a[1]:.1f}L{m[0]:.1f} {m[1]:.1f}" stroke="{OR}" stroke-width="{18*k*1.25:.1f}" stroke-linecap="round"/><path d="M{m[0]:.1f} {m[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="#f3f0e8" stroke-width="4" stroke-linecap="round"/>',
       f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="6" fill="{OR}" stroke="{INK}"/><circle cx="{b[0]:.1f}" cy="{b[1]:.1f}" r="6" fill="{OR}" stroke="{INK}"/><circle cx="{ax[0]:.1f}" cy="{ax[1]:.1f}" r="6" fill="#fff" stroke="{INK}" stroke-width="2.5"/>',
       f'<path d="M{X(-30):.1f} {y0}H{X(560):.1f}" stroke="{INK}" stroke-width="2"/><text x="{X(250):.1f}" y="{y0+34}" text-anchor="middle" class="h">{title}</text>',
       f'<text x="{ax[0]-14:.1f}" y="{ax[1]+6:.1f}" text-anchor="end" style="font-size:16px;font-weight:600;fill:#fff">{lab}</text>']
    return "".join(o)
def fig(l):
    t=TX[l]; x0,x1,y0,y1=640,1180,700,120; vmax=120
    X=lambda d:x0+(x1-x0)*d/180; Y=lambda v:y0-(y0-y1)*(v+40)/(vmax+40)
    line=lambda e:"M"+"L".join(f"{X(d):.1f} {Y(v):.1f}" for d,v in zip(deg,e))
    o=[side(60,0,t["a"],t["axe"]),side(340,pi,t["b"],"")]
    o.append(f'<text x="60" y="44" class="h">{t["v"]}</text>')
    for v in (-40,0,40,80,120): o.append(f'<path d="M{x0} {Y(v):.1f}H{x1}" stroke="{"#23282d" if v==0 else "#d5d2c8"}" stroke-width="{1.6 if v==0 else 1}"/><text x="{x0-10}" y="{Y(v)+6:.1f}" text-anchor="end" class="s">{v}</text>')
    o.append(f'<path d="M{x0} {Y(100):.1f}H{x1}" stroke="{MUT}" stroke-width="2" stroke-dasharray="8 6"/><text x="{x0+8}" y="{Y(100)-8:.1f}" class="s">{t["lim"]}</text>')
    for d in (0,45,90,135,180): o.append(f'<text x="{X(d):.1f}" y="{y0+24}" text-anchor="middle" class="s">{d}°</text>')
    o.append(f'<path d="{line(e0)}" fill="none" stroke="{DARK}" stroke-width="4"/><path d="{line(e1)}" fill="none" stroke="{OR}" stroke-width="4.5"/>')
    i=int(np.argmax(e0)); j=int(np.argmax(e1))
    o.append(f'<text x="{X(deg[i]):.1f}" y="{Y(e0[i])-12:.1f}" text-anchor="middle" class="b" fill="{DARK}">{t["s"]} : {e0[i]:.0f} N</text>'.replace(" : "," : " if l=="fr" else ": "))
    o.append(f'<text x="{X(96):.1f}" y="{Y(18):.1f}" text-anchor="middle" class="b" fill="{OR}">{t["w"]} : {e1[j]:.0f} N</text>'.replace(" : "," : " if l=="fr" else ": "))
    o.append(f'<text x="{x0}" y="{y1-30}" class="h">{t["y"]}</text><text x="{(x0+x1)/2:.0f}" y="{y0+58}" text-anchor="middle" class="s">{t["x"]} (0° {t["d"]}, 180° {t["r"]})</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1220 810" font-family="IBM Plex Sans, Segoe UI, Arial, sans-serif"><style>.h{font-size:20px;font-weight:600;fill:#23282d}.s{font-size:16px;fill:#5c646a}.b{font-size:18px;font-weight:600}</style>'
            '<rect width="1220" height="810" fill="#fbf9f3"/>'+"".join(o)+'</svg>\n')
OUT = Path(__file__).resolve().parents[3] / "docs/viewer/iter-0013/renders"
for l in ("fr", "en"):
    (OUT / f"aide-levage.{l}.svg").write_text(fig(l), encoding="utf-8", newline="\n")
print(f"sans aide {e0.max():.0f} N, avec {e1.min():.0f} a {e1.max():.0f} N, debout {e1[0]:.0f}, range {e1[-1]:.0f} ; L {L.min():.0f}-{L.max():.0f} ; module {M:.1f} kg")

# distance entre le verin et la vis d'axe : le premier calcul l'avait oubliee
dx, dy = bx - A[0], by - A[1]
near = np.clip(-(A[0] * dx + A[1] * dy) / L ** 2, 0, 1)
gap = np.hypot(A[0] + near * dx, A[1] + near * dy).min()
assert gap > 21 and Lc < L.min() and L.max() < Lo, "le verin touche l'axe ou sort de sa course"
print(f"distance a la vis d'axe : {gap:.0f} mm")
