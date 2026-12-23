"""Images et GIF de la documentation, tires de la visionneuse (Edge ou Chrome sans fenetre).

  python renders.py [dossier]      par defaut : docs/viewer/iter-0008/renders (environ 2 min)
"""
import base64
import io
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
PAGE = (ROOT / "docs/viewer/iter-0008/index.html").as_uri()
BROWSERS = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe", "google-chrome", "chromium", "microsoft-edge"]
STILLS = {"meuble": "q=0&cam=400,300,620,0,105,-20", "borne": "q=4&cam=400,300,640,0,165,0", "retournement": "q=2.05&cam=460,300,660,0,160,20",
          "mecanisme": "q=4&view=mech&labels=0&cam=600,240,300,0,160,-10", "transparence": "q=4&xray=1&cam=460,290,600,0,165,0",
          "pupitre": "q=4&cam=150,330,230,-5,195,5"}
GIFS = {"sequence": "cam=440,290,650,0,166,5", "mecanisme": "view=mech&labels=0&cam=700,250,330,10,152,10"}
FRAMES, LOTS = 72, 4


def browser(tmp, name, query, *extra):
    exe = next(b for b in BROWSERS if Path(b).exists() or shutil.which(b))
    cmd = [exe, "--headless=new", f"--user-data-dir={tmp / ('p_' + name)}", "--use-angle=swiftshader", "--enable-unsafe-swiftshader",
           "--virtual-time-budget=7000", *extra, f"{PAGE}?bare=1&cap=0&lang=fr&{query}"]
    return subprocess.run(cmd, capture_output=True, timeout=150).stdout.decode("utf-8", "ignore")


def still(tmp, out, name):
    png = tmp / f"{name}.png"
    for _ in range(3):                                    # la capture part parfois avant la scene : image unie
        browser(tmp, name, STILLS[name], "--window-size=1200,900", f"--screenshot={png}")
        img = Image.open(png).convert("RGB")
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
    dst = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "docs/viewer/iter-0008/renders"
    dst.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t, ThreadPoolExecutor(4) as ex:
        t = Path(t)
        lots = {n: [ex.submit(lot, t, n, k) for k in range(LOTS)] for n in GIFS}
        imgs = [ex.submit(still, t, dst, n) for n in STILLS]
        for n, fs in lots.items():
            print(gif(dst, n, [f for x in fs for f in x.result()]))
        for i in imgs:
            print(i.result())
