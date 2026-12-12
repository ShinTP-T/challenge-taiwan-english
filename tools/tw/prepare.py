"""Collect the clean Challenge Taiwan build from your own copy into a NEW folder, every file hash-checked against
manifests/tw_base.csv (the same rules as Setup, installer/setup.cs SourceSet).

  python -I tools/tw/prepare.py <out folder> <source> [<source> ...] [--exe100 <file>]

A source is a folder (searched recursively: the CD, an installed or hard-disk copy, an extracted download) or a disc
image (.iso, or a raw 2352-byte .img/.bin). Files are matched by name and accepted only by size + SHA-256. bistro.exe:
the best accepted version found (1.05 before 1.0) goes into <out>; --exe100 also writes the v1.0 original found to
<file> (release.py needs it to build the patch for both versions).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "manifests" / "tw_base.csv"
EXE = "bistro.exe"


class Image:
    """ISO 9660 primary volume of a plain .iso (2048-byte sectors) or a raw 2352-byte MODE1 / MODE2-form-1 image."""

    def __init__(self, path: Path):
        self.f = open(path, "rb")
        for sector, off in ((2048, 0), (2352, 16), (2352, 24)):
            self.f.seek(16 * sector + off)
            if self.f.read(6) == b"\x01CD001":
                self.sector, self.off = sector, off
                break
        else:
            raise ValueError(f"{path}: not an ISO 9660 disc image")
        self.entries = {}
        vd, self.enc = self.read(16, 2048), "ascii"
        for n in range(17, 40):                  # prefer the Joliet volume: the primary one turns '-' into '_'
            d = self.read(n, 2048)
            if d[0] == 255:
                break
            if d[0] == 2 and d[88:90] == b"%/" and d[90:91] in (b"@", b"C", b"E"):
                vd, self.enc = d, "utf-16-be"
                break
        lba, ln = struct.unpack_from("<I", vd, 158)[0], struct.unpack_from("<I", vd, 166)[0]
        self._walk(lba, ln, "", 0)

    def read(self, lba: int, length: int) -> bytes:
        out = bytearray()
        while len(out) < length:
            self.f.seek(lba * self.sector + self.off)
            n = min(2048, length - len(out))
            b = self.f.read(n)
            if len(b) != n:
                raise ValueError("disc image ends early")
            out += b
            lba += 1
        return bytes(out)

    def _walk(self, lba, ln, prefix, depth):
        if depth > 8:
            return
        d, p = self.read(lba, ln), 0
        while p < len(d):
            n = d[p]
            if n == 0:
                p = (p // 2048 + 1) * 2048
                continue
            elba, size = struct.unpack_from("<I", d, p + 2)[0], struct.unpack_from("<I", d, p + 10)[0]
            flags, nl = d[p + 25], d[p + 32]
            raw = d[p + 33:p + 33 + nl]
            p += n
            if nl == 1 and raw in (b"\0", b"\1"):
                continue
            name = raw.decode(self.enc, "replace")
            name = name.split(";")[0].rstrip(".")
            if flags & 2:
                self._walk(elba, size, prefix + name + "/", depth + 1)
            else:
                self.entries[prefix + name] = (elba, size)


def candidates(sources):
    """{UPPER basename: [(size, reader, where)]}"""
    out = {}
    for src in sources:
        src = Path(src)
        files = [src] if src.is_file() else [p for p in src.rglob("*") if p.is_file()]
        for f in files:
            if f.suffix.lower() in (".iso", ".img", ".bin") and f.stat().st_size > 20_000_000:
                try:
                    im = Image(f)
                except ValueError:
                    continue
                for path, (lba, size) in im.entries.items():
                    out.setdefault(path.rsplit("/", 1)[-1].upper(), []).append(
                        (size, (lambda im=im, lba=lba, size=size: im.read(lba, size)), f"{f.name} > {path}"))
            else:
                out.setdefault(f.name.upper(), []).append((f.stat().st_size, f.read_bytes, str(f)))
    return out


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("out", type=Path)
    ap.add_argument("sources", nargs="+")
    ap.add_argument("--exe100", type=Path)
    a = ap.parse_args()
    if a.out.exists():
        sys.exit(f"{a.out} exists; give a new folder")
    with open(MANIFEST, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    cands = candidates(a.sources)

    def sha(rd):
        try:
            return hashlib.sha256(rd()).hexdigest()
        except (OSError, ValueError):       # unreadable file or damaged image: try the next candidate
            return None
    plan, missing = {}, []
    for r in rows:
        if r["path"].lower() == EXE:
            continue
        hit = next((rd for size, rd, _ in cands.get(r["path"].rsplit("/", 1)[-1].upper(), [])
                    if size == int(r["size"]) and sha(rd) == r["sha256"]), None)
        (missing.append(r["path"]) if hit is None else plan.__setitem__(r["path"], hit))
    exes = {}
    for r in sorted((r for r in rows if r["path"].lower() == EXE), key=lambda r: r["version"] != "1.05"):
        for size, rd, where in cands.get(EXE.upper(), []):
            if size == int(r["size"]) and sha(rd) == r["sha256"]:
                exes.setdefault(r["version"], (rd, where))
    if missing or not exes:
        sys.exit(f"incomplete: {len(missing)} data files missing or different (e.g. {missing[:3]}), "
                 f"bistro.exe versions found: {sorted(exes) or 'none'}")
    if a.exe100 and "1.0" not in exes:
        sys.exit("--exe100: no v1.0 bistro.exe in the sources")
    for path, rd in plan.items():
        (a.out / path).parent.mkdir(parents=True, exist_ok=True)
        (a.out / path).write_bytes(rd())
    best = "1.05" if "1.05" in exes else "1.0"
    (a.out / EXE).write_bytes(exes[best][0]())
    if a.exe100:
        a.exe100.parent.mkdir(parents=True, exist_ok=True)
        a.exe100.write_bytes(exes["1.0"][0]())
    print(f"{len(plan) + 1} files -> {a.out} (bistro.exe v{best} from {exes[best][1]})"
          + (f"; v1.0 bistro.exe -> {a.exe100}" if a.exe100 else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
