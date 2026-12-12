"""Make, apply, verify and leak-check the Challenge Taiwan English patch ("challenge-taiwan-english-patch/1").

One JSON file with no game data, only hashes and our own bytes (same arithmetic as Bistro 1's tools/b1/patchkit.py
and installer/setup.cs):
  base    [[path, size, sha256], ...]  every data file of the clean build (manifests/tw_base.csv without bistro.exe)
  exe     [{version, size, sha256, file}]  the accepted original bistro.exe versions, preferred first (1.05, 1.0);
          `file` rebuilds the English bistro.exe from that original (copies + runs)
  files   changed or new files other than bistro.exe: name, orig_sha256 (null = new file, only NEW_OK types),
          new_sha256, size, copies [dst, src, len], runs [offset, hex]
  movies  Indeo movies Setup converts after patching: [{path, frames[, keep]}] (installer/MovieHook.cs); keep = Setup
          ends the converted movie after that many frames (sound cut to match and faded out)
Rules: originals are hash-checked first; output goes to a NEW folder; `check` finds no 32+ byte piece of any literal
run of a patched game file in any original file (fill patterns excepted; our new documents are not game files).

usage:
  python -I tools/tw/patchkit.py make  --orig <base v1.05> --new <English v1.05> --orig100 <v1.0 bistro.exe>
                                       --new100 <English v1.0 bistro.exe> --out patch.json [--label x]
  python -I tools/tw/patchkit.py apply --orig <folder (either exe)> --patch patch.json --out <new folder>
  python -I tools/tw/patchkit.py verify --patch patch.json --out <patched folder> --version 1.05 [--except path]
  python -I tools/tw/patchkit.py check  --orig <base v1.05> --orig100 <v1.0 bistro.exe> --patch patch.json
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def _load(name, path):
    import importlib.util
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


b1 = _load("b1_patchkit", ROOT / "tools" / "b1" / "patchkit.py")  # ops, rebuild, sha, check

MANIFEST = ROOT / "manifests" / "tw_base.csv"
FORMAT = "challenge-taiwan-english-patch/1"
EXE = "bistro.exe"
NEW_OK = {".txt", ".htm", ".html", ".manifest", ".cmd"}
MOVIES = [("Info/MOVIE/open.avi", 1151), ("Info/MOVIE/GREAT.AVI", 343), ("Info/MOVIE/about.avi", 151)]  # video chunks per movie (Indeo decoder check)
KEEP = {"Info/MOVIE/open.avi": 1010}  # the opening movie ends on the Taiwan map, before Wayi's Chinese title card (frame 1010+);
                                      # the game then shows our English title screen
PatchError = b1.PatchError
sha = b1.sha


def load_manifest():
    with open(MANIFEST, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    base = [[r["path"], int(r["size"]), r["sha256"]] for r in rows if r["path"].lower() != EXE]
    exes = [(r["version"], int(r["size"]), r["sha256"]) for r in rows if r["path"].lower() == EXE]
    exes.sort(key=lambda v: [-int(x) for x in v[0].split(".")])  # 1.05 before 1.0 ('05' > '0')
    return base, exes


def fileop(name, a: bytes | None, b: bytes, orig_sha):
    if a is None:
        return {"name": name, "orig_sha256": None, "new_sha256": sha(b), "size": len(b), "copies": [],
                "runs": [[0, b.hex()]] if b else []}
    copies, runs = b1.ops(a, b)
    f = {"name": name, "orig_sha256": orig_sha, "new_sha256": sha(b), "size": len(b), "copies": copies, "runs": runs}
    assert b1.rebuild(f, a) == b
    return f


def make(orig: Path, new: Path, orig100: Path, new100: Path, label: str = "", frames: dict | None = None) -> dict:
    base, exes = load_manifest()
    known = {p.lower(): (p, s, h) for p, s, h in base}
    for p, s, h in base:
        if sha((orig / p).read_bytes()) != h:
            raise PatchError(f"{p}: the base folder is not the clean Challenge Taiwan build")
    originals = {"1.05": (orig / EXE).read_bytes(), "1.0": orig100.read_bytes()}
    englishes = {"1.05": (new / EXE).read_bytes(), "1.0": new100.read_bytes()}
    exe = []
    for ver, size, h in exes:
        a = originals[ver]
        if sha(a) != h:
            raise PatchError(f"bistro.exe {ver}: not the expected original")
        exe.append({"version": ver, "size": size, "sha256": h, "file": fileop(EXE, a, englishes[ver], h)})
    files = []
    for p in sorted(new.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(new).as_posix()
        if rel.lower() == EXE:
            continue
        b = p.read_bytes()
        if rel.lower() not in known:
            if p.suffix.lower() not in NEW_OK:
                raise PatchError(f"{rel}: new file of a type a patch may not add (only {sorted(NEW_OK)})")
            files.append(fileop(rel, None, b, None))
            continue
        name, _, h = known[rel.lower()]
        a = (orig / name).read_bytes()
        if a != b:
            files.append(fileop(name, a, b, h))
    missing = [p for p, _, _ in base if not (new / p).is_file()]
    if missing:
        raise PatchError(f"the English build lacks {len(missing)} base files, e.g. {missing[:3]}")
    movies = [dict({"path": p, "frames": n}, **({"keep": KEEP[p]} if p in KEEP else {})) for p, n in MOVIES]
    return {"format": FORMAT, "label": label, "base": base, "exe": exe, "files": files, "movies": movies}


def apply(orig: Path, patch: dict, out: Path) -> list[str]:
    if patch.get("format") != FORMAT:
        raise PatchError("unknown patch format")
    for p, s, h in patch["base"]:
        if sha((orig / p).read_bytes()) != h:
            raise PatchError(f"{p}: not the expected original")
    a = (orig / EXE).read_bytes()
    var = next((v for v in patch["exe"] if v["sha256"] == sha(a)), None)
    if var is None:
        raise PatchError("bistro.exe: neither v1.05 nor v1.0")
    plan = [(EXE, b1.rebuild(var["file"], a))]
    for f in patch["files"]:
        plan.append((f["name"], b1.rebuild(f, (orig / f["name"]).read_bytes() if f["orig_sha256"] else None)))
    if out.exists() and any(out.iterdir()):
        raise PatchError(f"{out} is not empty")
    for p, _, _ in patch["base"]:
        (out / p).parent.mkdir(parents=True, exist_ok=True)
        (out / p).write_bytes((orig / p).read_bytes())
    for name, res in plan:
        (out / name).parent.mkdir(parents=True, exist_ok=True)
        (out / name).write_bytes(res)
    return verify(patch, out, var["version"])


def expected(patch: dict, version: str) -> dict[str, str]:
    want = {p: h for p, _, h in patch["base"]}
    want.update({f["name"]: f["new_sha256"] for f in patch["files"]})
    want[EXE] = next(v for v in patch["exe"] if v["version"] == version)["file"]["new_sha256"]
    return want


def verify(patch: dict, out: Path, version: str, skip: set[str] = frozenset()) -> list[str]:
    want = expected(patch, version)
    bad = [n for n, h in want.items()
           if n not in skip and (not (out / n).is_file() or sha((out / n).read_bytes()) != h)]
    if bad:
        raise PatchError(f"{len(bad)} files differ from the English build, e.g. {bad[:5]}")
    return [f"verified: {len(want) - len(skip)} files ({len(patch['files']) + 1} patched, bistro.exe v{version})"]


def check(orig: Path, orig100: Path, patch: dict) -> tuple[int, str]:
    """b1.check over every original file (incl. the v1.0 exe, copied into a scratch view) and every literal run."""
    import tempfile
    import shutil
    # our own documents (new .txt/.html files: README, manual, licences) are left out: they are English we wrote,
    # checked for CJK and private details by release.py, and may quote Wayi's English (e.g. an event title)
    game = [f for f in patch["files"] if f["orig_sha256"] is not None]
    flat = {"files": game + [v["file"] for v in patch["exe"]], "repairs": []}
    with tempfile.TemporaryDirectory() as td:
        t = Path(td)
        shutil.copy(orig100, t / "bistro_v100.exe")
        n1, w1 = b1.check(orig, flat)
        n2, w2 = b1.check(t, flat)
    return (n1, w1) if n1 >= n2 else (n2, w2)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("make", "apply", "verify", "check"))
    for k in ("orig", "new", "orig100", "new100", "patch", "out"):
        ap.add_argument("--" + k, type=Path)
    ap.add_argument("--label", default="")
    ap.add_argument("--version", default="1.05")
    ap.add_argument("--except", dest="skip", action="append", default=[])
    a = ap.parse_args()
    load = lambda p: json.loads(p.read_text(encoding="utf-8"))  # noqa: E731
    try:
        if a.cmd == "make":
            p = make(a.orig, a.new, a.orig100, a.new100, a.label)
            a.out.write_text(json.dumps(p, separators=(",", ":")), encoding="utf-8")
            lit = sum(len(hx) // 2 for f in p["files"] + [v["file"] for v in p["exe"]] for _, hx in f["runs"])
            print(f"{len(p['files'])} files + {len(p['exe'])} exe versions, {lit:,} literal bytes -> {a.out} "
                  f"({a.out.stat().st_size:,} bytes)")
        elif a.cmd == "apply":
            print("\n".join(apply(a.orig, load(a.patch), a.out)))
        elif a.cmd == "verify":
            print("\n".join(verify(load(a.patch), a.out, a.version, set(a.skip))))
        else:
            n, where = check(a.orig, a.orig100, load(a.patch))
            ok = n < b1.LEAK_LIMIT
            print(f"leak check {'OK' if ok else 'FAILED'}: longest literal piece found in an original file: "
                  f"{n if n >= 8 else '< 8'} bytes ({where}); limit {b1.LEAK_LIMIT}")
            return 0 if ok else 1
    except PatchError as exc:
        sys.exit(f"patch failed: {exc}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
