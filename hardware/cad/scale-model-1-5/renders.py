"""Images et GIF de la documentation, tires des visionneuses (Edge ou Chrome sans fenetre).

  python renders.py [0019|0018|0017|0016|0015|0014|0013|0010|0009]   0019 : maquette 32 pouces a mecanisme cache, 0018 a 0015 : prototype 32 pouces, 0014 : sa version ecartee, 0013 : premiere maquette 32 pouces, 0010 et 0009 : versions 27 pouces (environ 1 min 30 chacune)
  python renders.py 0013 borne sequence.gif   quelques images seulement
"""
import base64
import io
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
ITER = sys.argv[1] if len(sys.argv) > 1 else "0019"
PAGE = (ROOT / f"docs/viewer/iter-{ITER}/index.html").as_uri()
BROWSERS = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe", "google-chrome", "chromium", "microsoft-edge"]
STILLS = {
    "0019": {"meuble": "q=0&cam=400,300,620,0,105,-20", "retournement": "q=2.9&cam=460,300,660,0,160,20", "borne": "q=5&cam=400,300,640,0,165,0", "dessus": "q=5&cam=170,330,90,60,185,-15", "commandes": "q=5&labels=0&cam=130,330,250,0,205,-5",
             "cote-droit": "q=2.98&view=mech&labels=0&cam=330,215,30,40,155,-45", "cote-gauche": "q=4&view=cables&labels=0&cam=-330,215,30,-40,150,-55", "loquet": "q=4.45&view=screen&labels=0&cam=-60,262,-150,0,196,-50",
             "montage-borne": "step=2.42&cam=600,330,560,215,90,10", "montage-axe": "step=6.4&cam=330,250,260,50,150,-45", "montage-verin": "step=7.4&cam=330,235,60,50,150,-40", "montage-peaux": "step=9.45&cam=470,300,440,0,110,-30"},
    "0018": {"meuble": "q=0&cam=420,310,640,0,105,-20", "retournement": "q=2.9&cam=470,300,660,0,160,30", "borne": "q=5&cam=420,310,670,0,168,0", "bas": "q=5&cam=60,190,520,-20,125,-40", "dessus": "q=5&cam=190,275,40,78,190,-50",
             "rotation-droite": "q=3.15&cam=190,275,40,78,190,-50", "rotation-gauche": "q=2.95&cam=-190,275,40,-78,190,-50", "verin-borne": "q=4&view=mech&labels=0&cam=330,215,30,40,168,-50", "verin-mi-course": "q=2.98&view=mech&labels=0&cam=330,215,30,40,168,-50",
             "montage-cote-droit": "step=6.45&cam=400,300,330,60,110,-50", "montage-verin": "step=13.35&cam=520,300,420,40,120,-40"},
    "0017": {"meuble": "q=0&cam=420,310,640,0,105,-20", "retournement": "q=2.9&cam=470,300,660,0,160,30", "borne": "q=5&cam=420,310,670,0,168,0", "bas": "q=5&cam=60,190,520,-20,125,-40", "cote": "q=5&cam=330,215,190,40,178,-5",
             "dessus": "q=5&cam=170,330,90,60,185,-15", "verrou-libre": "q=4&view=lock", "verrou-bloque": "q=5&view=lock", "montage-pupitre": "step=11.42&cam=420,360,700,0,190,20"},
    "0016": {"meuble": "q=0&cam=420,310,640,0,105,-20", "retournement": "q=2.9&cam=470,300,660,0,160,30", "borne": "q=5&cam=420,310,670,0,168,0", "bas": "q=5&cam=60,190,520,-20,125,-40", "ecran": "q=4&view=screen&labels=0&cam=-130,240,-470,0,214,-60", "dessus": "q=5&cam=150,300,60,75,190,-55", "volet": "q=3.05&cam=150,300,60,75,190,-55", "dessous": "q=5&cam=-20,130,20,76,172,-52",
             "cables-rangee": "q=0&view=cables&labels=0&cam=-470,215,30,0,168,-50", "cables-mi-course": "q=2.98&view=cables&labels=0&cam=-470,215,30,0,168,-50", "cables-borne": "q=4&view=cables&labels=0&cam=-470,215,30,0,168,-50", "verin-rangee": "q=0&view=mech&labels=0&cam=470,215,30,0,168,-50", "verin-borne": "q=4&view=mech&labels=0&cam=470,215,30,0,168,-50",
             "montage-cote": "step=4.45&cam=-430,230,370,-45,92,-55", "montage-cables": "step=8.95&cam=-480,220,280,0,110,-45", "montage-peaux": "step=9.5&cam=520,330,600,0,95,-40"},
    "0015": {"meuble": "q=0&cam=420,310,640,0,105,-20", "retournement": "q=2.9&cam=470,300,660,0,160,30", "borne": "q=5&cam=420,310,670,0,168,0", "bas": "q=5&cam=60,190,520,-20,125,-40", "dessus": "q=5&cam=150,300,60,75,190,-55", "volet": "q=3.05&cam=150,300,60,75,190,-55", "dessous": "q=5&cam=-20,130,20,76,172,-52",
             "cables-rangee": "q=0&view=cables&labels=0&cam=-470,215,30,0,168,-50", "cables-mi-course": "q=2.98&view=cables&labels=0&cam=-470,215,30,0,168,-50", "cables-borne": "q=4&view=cables&labels=0&cam=-470,215,30,0,168,-50", "verin-rangee": "q=0&view=mech&labels=0&cam=470,215,30,0,168,-50", "verin-borne": "q=4&view=mech&labels=0&cam=470,215,30,0,168,-50",
             "montage-cote": "step=4.45&cam=-430,230,370,-45,92,-55", "montage-cables": "step=8.95&cam=-480,220,280,0,110,-45", "montage-peaux": "step=9.5&cam=520,330,600,0,95,-40"},
    "0014": {"meuble": "q=0&cam=420,310,640,0,105,-20", "retournement": "q=2.9&cam=470,300,660,0,160,30", "borne": "q=5&cam=420,310,670,0,168,0", "cables-borne": "q=4&view=cables&labels=0&cam=-520,235,60,0,190,-35",
             "cables-mi-course": "q=2.98&view=cables&labels=0&cam=-520,235,60,0,190,-35", "cables-rangee": "q=0&view=cables&labels=0&cam=-520,235,60,0,150,-35", "mecanisme": "q=4.03&view=mech&equip=0&cam=430,265,250,30,172,-45",
             "montage-cote": "step=4.45&cam=440,320,600,-30,85,-50", "montage-cables": "step=11.5&cam=-560,320,-330,-20,185,-50", "montage-verins": "step=12.45&cam=520,300,430,20,165,-40"},
    "0013": {"meuble": "q=0&cam=400,300,620,0,105,-20", "retournement": "q=2.05&cam=460,300,660,0,160,20", "borne": "q=4&cam=400,300,640,0,165,0", "face": "q=4&cam=30,215,820,0,165,0",
             "etageres": "q=4&cam=130,235,430,0,120,-40", "etageres-rangees": "q=0&section=1&labels=0&cam=470,150,20,0,97,-48", "fixation-ecran": "q=4&view=screen&cam=-300,400,-520,0,235,-55",
             "commandes": "q=4&labels=0&cam=130,330,250,0,212,-5", "mecanisme": "q=4&view=mech&labels=0&cam=690,255,350,0,148,-10", "montage-ecran": "step=3.42&cam=640,330,500,225,95,20",
             "montage-etageres": "step=1.4&cam=420,330,560,0,90,-20"},
    "0009": {"meuble": "q=0&cam=400,300,620,0,105,-20", "portes": "q=0.5&cam=400,300,640,0,105,0", "borne": "q=4&cam=400,300,640,0,165,0", "retournement": "q=2.05&cam=460,300,660,0,160,20",
             "mecanisme": "q=4&view=mech&labels=0&cam=680,255,340,0,148,-10", "transparence": "q=4&xray=1&cam=460,290,600,0,165,0", "pupitre": "q=4&cam=150,330,230,-5,195,5"},
    "0010": {"meuble": "q=0&cam=400,300,620,0,105,-20", "plaque": "q=2&cam=400,300,640,0,105,0", "retournement": "q=3&cam=440,290,650,0,160,10", "borne": "q=5&cam=400,300,640,0,165,0",
             "mecanisme": "q=4.03&view=mech&equip=0&cam=380,275,215,30,172,-45", "montage-module": "step=1.4&cam=540,320,560,240,85,-20", "montage-cote": "step=6.45&cam=520,330,620,10,95,-50",
             "montage-pupitre": "step=9.45&cam=420,360,700,0,170,20"}}[ITER]
GIFS = {"0019": {"sequence": "cam=440,290,650,0,166,5", "verin": "view=mech&labels=0&cam=430,235,60,20,165,-35"}, "0018": {"sequence": "cam=440,300,680,0,170,5", "verin": "view=mech&labels=0&cam=430,235,60,20,165,-35"}, "0017": {"sequence": "cam=440,300,680,0,170,5"}, "0016": {"sequence": "cam=440,300,680,0,170,5"}, "0015": {"sequence": "cam=440,300,680,0,170,5", "cables": "view=cables&labels=0&cam=-560,225,60,0,165,-25"}, "0014": {"sequence": "cam=440,300,680,0,170,5", "cables": "view=cables&cam=-560,225,60,0,165,-25"}, "0013": {"sequence": "cam=440,290,650,0,166,5"}, "0009": {"sequence": "cam=440,290,650,0,166,5", "mecanisme": "view=mech&labels=0&cam=700,250,330,10,152,10"}, "0010": {"sequence": "cam=440,290,650,0,166,5"}}[ITER]
FRAMES, LOTS = 72, 4


def command(tmp, name, query, *extra):
    exe = next(b for b in BROWSERS if Path(b).exists() or shutil.which(b))
    return [exe, "--headless=new", f"--user-data-dir={tmp / ('p_' + name)}", "--use-angle=swiftshader", "--enable-unsafe-swiftshader",
           "--virtual-time-budget=7000", *extra, f"{PAGE}?bare=1&cap=0&lang=fr&{query}"]


def browser(tmp, name, query, *extra, wait=150):
    return subprocess.run(command(tmp, name, query, *extra), capture_output=True, timeout=wait).stdout.decode("utf-8", "ignore")


def shoot(tmp, png, name, query, wait=45):
    """Une capture. Edge ecrit l'image puis tarde parfois a se fermer : on le ferme des que l'image est complete."""
    png.unlink(missing_ok=True)
    p = subprocess.Popen(command(tmp, name, query + "&still=1", "--window-size=1200,940", f"--screenshot={png}"), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    end, size = time.time() + wait, -1
    while time.time() < end and p.poll() is None:
        time.sleep(0.5)
        now = png.stat().st_size if png.exists() else -1
        if now > 0 and now == size:
            break
        size = now
    if p.poll() is None:                                  # seulement ce navigateur-la, et ses processus enfants
        subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"] if sys.platform == "win32" else ["kill", str(p.pid)], capture_output=True)
        p.kill()
    return png.exists()


def still(tmp, out, name):
    png = tmp / f"{name}.png"
    for k in range(3):                                    # la capture part parfois avant la scene : image unie
        if not shoot(tmp, png, f"{name}_{k}", STILLS[name]):
            continue
        img = Image.open(png).convert("RGB").crop((0, 0, 1200, 900))   # Edge repete le haut de page sous la zone visible
        if len(img.resize((60, 45)).getcolors(3000)) > 60:
            break
    else:
        raise RuntimeError(f"{name} : scene vide apres trois essais")
    img.save(out / f"{name}.jpg", quality=88, optimize=True)
    return f"{name}.jpg"


def lot(tmp, name, k):
    n = FRAMES // LOTS
    dom = browser(tmp, f"{name}_{k}", f"{GIFS[name]}&rec={FRAMES}&from={k * n}&to={(k + 1) * n}", "--window-size=700,700", "--dump-dom")
    return [Image.open(io.BytesIO(base64.b64decode(x))).convert("RGB") for x in re.findall(r"data:image/jpeg;base64,([A-Za-z0-9+/=]+)", dom)]


def gif(out, name, frames, w=480):
    if len(frames) != FRAMES:
        raise RuntimeError(f"{name} : {len(frames)} images sur {FRAMES}")
    fr = [f.resize((w, round(f.height * w / f.width)), Image.LANCZOS) for f in frames]
    pal = Image.new("RGB", (w * 3, fr[0].height))         # palette commune, tiree de trois images
    for k, i in enumerate((0, FRAMES // 4, FRAMES // 2)):
        pal.paste(fr[i], (k * w, 0))
    pal = pal.quantize(128, dither=0)
    q = [f.quantize(palette=pal, dither=0) for f in fr]
    q[0].save(out / f"{name}.gif", save_all=True, append_images=q[1:], duration=110, loop=0, optimize=True)
    return f"{name}.gif"


if __name__ == "__main__":
    dst = ROOT / f"docs/viewer/iter-{ITER}/renders"
    dst.mkdir(parents=True, exist_ok=True)
    if len(sys.argv) > 2:                                 # quelques images seulement
        STILLS = {k: v for k, v in STILLS.items() if k in sys.argv[2:]}
        GIFS = {k: v for k, v in GIFS.items() if f"{k}.gif" in sys.argv[2:]}
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t, ThreadPoolExecutor(3) as ex:
        t = Path(t)
        lots = {n: [ex.submit(lot, t, n, k) for k in range(LOTS)] for n in GIFS}
        imgs = [ex.submit(still, t, dst, n) for n in STILLS]
        for n, fs in lots.items():
            print(gif(dst, n, [f for x in fs for f in x.result()]))
        for i in imgs:
            print(i.result())
