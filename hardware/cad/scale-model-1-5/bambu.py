"""Outils Bambu Studio : profils A1 a plat et tranchage en ligne de commande."""
import json
import subprocess
from pathlib import Path

EXE = Path(r"C:\Program Files\Bambu Studio\bambu-studio.exe")
BBL = EXE.parent / "resources" / "profiles" / "BBL"


def flat(kind, name):
    """Profil systeme avec tous ses heritages resolus."""
    d = json.loads((BBL / kind / f"{name}.json").read_text(encoding="utf-8"))
    out = {}
    if d.get("inherits"):
        out.update(flat(kind, d["inherits"]))
    for inc in d.get("include", []):
        out.update({k: v for k, v in flat(kind, inc).items() if k not in ("name", "type", "from", "setting_id", "instantiation")})
    out.update(d)
    return out


def write_profiles(folder, machine="Bambu Lab A1 0.4 nozzle", process="0.20mm Standard @BBL A1", filament="Bambu PLA Basic @BBL A1",
                   overrides=None, colours=("#C99F6F",)):
    folder.mkdir(parents=True, exist_ok=True)
    m, p, f = flat("machine", machine), flat("process", process), flat("filament", filament)
    for d in (m, p, f):
        d.pop("include", None)
        d.pop("inherits", None)
    p.update(overrides or {})
    files = []
    for n, d in (("machine", m), ("process", p)):
        q = folder / f"{n}.json"
        q.write_text(json.dumps(d, indent=1), encoding="utf-8")
        files.append(q)
    fils = []
    for i, c in enumerate(colours):
        q = folder / f"filament{i}.json"
        q.write_text(json.dumps({**f, "filament_colour": [c], "default_filament_colour": [c]}, indent=1), encoding="utf-8")
        fils.append(q)
    return files, fils


def run(args, log, timeout=280):
    with open(log, "w", encoding="utf-8") as fh:
        r = subprocess.run([str(EXE), *map(str, args)], cwd=Path(log).resolve().parent, stdout=fh, stderr=subprocess.STDOUT, timeout=timeout)
    return r.returncode
