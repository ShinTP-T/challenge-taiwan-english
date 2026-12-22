"""English versions of Challenge Taiwan's pictures with Chinese lettering, made at build time from the player's files.

Same engine as Bistro 1 (tools/b1/images.py: heal / fill / text with Windows GDI, mapped back onto each file's own
palette; no game pixels are stored). Recipes: translation/tw/images.py. Paths in recipes are relative to the game
folder (e.g. "Info/Image/mag01.DAR", "LOGO.DAR").

Addition for this game: selections may use "notnear": [rgb, ...] (with "tol"): pixels whose colour is NOT within tol
of any listed colour, i.e. "everything that is not the sign's own background" (lettering on textured signs).

usage: python -I tools/tw/images.py apply   <game folder> <out folder>
       python -I tools/tw/images.py preview <game folder> [out dir] [--only=NAME]   (default work/tw/img_preview)
       python -I tools/tw/images.py sha1    <game folder>
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
import importlib.util  # noqa: E402

# tools/b1/images.py is the engine; loaded under its own name (this module is also called "images")
_spec = importlib.util.spec_from_file_location("b1_images", os.path.join(ROOT, "tools", "b1", "images.py"))
_b1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_b1)

SPEC_PATH = os.path.join(ROOT, "translation", "tw", "images.py")
_orig_select = _b1.Canvas._select


def _between(self, pts, sel):
    """Keep pixels that have one of the "between" colours within r px on both sides (left and right, or above and
    below): thin strokes on a sign face, not the wide stripes or edges next to it."""
    cols, r, tol = [tuple(c) for c in sel["between"]], sel.get("r", 3), sel.get("btol", 8)

    def face(x, y):
        if not (0 <= x < self.w and 0 <= y < self.h):
            return False
        c = self.rgb[y * self.w + x]
        return any(max(abs(c[k] - n[k]) for k in range(3)) <= tol for n in cols)

    def side(x, y, dx, dy):
        return any(face(x + dx * d, y + dy * d) for d in range(1, r + 1))
    return {(x, y) for x, y in pts if (side(x, y, 1, 0) and side(x, y, -1, 0)) or
            (side(x, y, 0, 1) and side(x, y, 0, -1))}


def _select(self, b, sel):
    if sel and sel.get("between") is not None:
        rest = {k: v for k, v in sel.items() if k not in ("between", "grow")}
        pts = _select(self, b, rest)
        pts = _between(self, pts, sel)
        x0, y0, x1, y1 = self.box(b)
        for _ in range(sel.get("grow", 0)):
            pts |= {(x + dx, y + dy) for x, y in pts for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))
                    if x0 <= x + dx < x1 and y0 <= y + dy < y1}
        return pts
    if sel and sel.get("notnear") is not None:
        x0, y0, x1, y1 = self.box(b)
        keep, tol = [tuple(c) for c in sel["notnear"]], sel.get("tol", 8)
        pts = set()
        for y in range(y0, y1):
            for x in range(x0, x1):
                if not self.opaque[y * self.w + x]:
                    continue
                c = self.rgb[y * self.w + x]
                if not any(max(abs(c[k] - n[k]) for k in range(3)) <= tol for n in keep):
                    pts.add((x, y))
        for _ in range(sel.get("grow", 0)):
            pts |= {(x + dx, y + dy) for x, y in pts for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))
                    if x0 <= x + dx < x1 and y0 <= y + dy < y1}
        if sel.get("poly"):
            pts = {p for p in pts if _b1._inside(sel["poly"], p[0] + 0.5, p[1] + 0.5)}
        return pts
    return _orig_select(self, b, sel)


_b1.Canvas._select = _select


def _op_tile(self, b, sel, lattice, reach=40):
    """("tile", box, sel, [[dx1, dy1], [dx2, dy2]]): repaint the selected pixels with the face's own texture,
    copying each from the nearest clean pixel at a lattice offset a*v1 + b*v2 (the repeat of a striped or dithered
    sign face; clean = not selected, opaque and inside the selection polygon if one is given)."""
    pts = self._select(b, sel)
    if not pts:
        raise ValueError(f"tile {b}: nothing selected")
    poly = (sel or {}).get("poly")
    (ax, ay), (bx, by) = lattice
    offs = sorted(((i * ax + j * bx, i * ay + j * by) for i in range(-reach, reach + 1)
                   for j in range(-reach, reach + 1) if i or j), key=lambda o: o[0] * o[0] + o[1] * o[1])
    src = [list(c) for c in self.rgb]
    for x, y in pts:
        for dx, dy in offs:
            X, Y = x + dx, y + dy
            if (0 <= X < self.w and 0 <= Y < self.h and (X, Y) not in pts and self.opaque[Y * self.w + X]
                    and (not poly or _b1._inside(poly, X + 0.5, Y + 0.5))):
                self.put(x, y, src[Y * self.w + X], kind=2)
                break


_b1.Canvas.op_tile = _op_tile


def _op_face(self, poly, colour=None):
    """("face", polygon[, rgb]): repaint a flat sign face, lettering and all, with one colour (default: the colour
    most of the polygon already has)."""
    xs, ys = [q[0] for q in poly], [q[1] for q in poly]
    pts = [(x, y) for y in range(max(0, min(ys)), min(self.h, max(ys) + 1))
           for x in range(max(0, min(xs)), min(self.w, max(xs) + 1))
           if self.opaque[y * self.w + x] and _b1._inside(poly, x + 0.5, y + 0.5)]
    if not pts:
        raise ValueError(f"face {poly}: nothing inside")
    if colour is None:
        n = {}
        for x, y in pts:
            c = tuple(self.rgb[y * self.w + x])
            n[c] = n.get(c, 0) + 1
        colour = max(n, key=n.get)
    for x, y in pts:
        self.put(x, y, colour)


_b1.Canvas.op_face = _op_face


def load_spec(path=SPEC_PATH):
    """Bistro 1's loader, plus: a record's "ops" may name another top-level list (shared by identical files)."""
    spec = _b1.load_spec(path)
    for rec in spec.get("IMAGES", []):
        if isinstance(rec.get("ops"), str):
            rec["ops"] = spec[rec["ops"]]
    return spec


def build(base, out, spec=None, log=None):
    return _b1.build(base, out, spec or load_spec(), log)


def icon_patches(exe_bytes, spec=None, canvases=None):
    return _b1.icon_patches(exe_bytes, spec or load_spec(), canvases)


def patch_exe_icons(exe_path, spec=None, log=None):
    """Overwrite the EXE's lettered icons in place (same size, so no resource layout changes)."""
    with open(exe_path, "rb") as fh:
        exe = bytearray(fh.read())
    where = {(t, n, lang): (o, sz) for t, n, lang, o, sz in _b1.pe_resources(bytes(exe)) if t == 3}
    patches = icon_patches(bytes(exe), spec)
    for k, data in patches.items():
        o, sz = where[k]
        assert len(data) == sz
        exe[o:o + sz] = data
    with open(exe_path, "wb") as fh:
        fh.write(exe)
    if log is not None:
        log.append(f"icons: {len(patches)} patched")
    return len(patches)


def build_all(base, out, log=None):
    """Pictures + icons for tools/tw/build.py; returns error strings."""
    errors = build(base, out, None, log)
    try:
        patch_exe_icons(os.path.join(out, "bistro.exe"), None, log)
    except (ValueError, KeyError) as e:
        errors.append(f"icons: {e}")
    return errors


def preview(base, outdir, spec=None, only=None):
    return _b1.preview(base, outdir, spec or load_spec(), only)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    cmd, base = sys.argv[1], sys.argv[2]
    spec = load_spec()
    if cmd == "apply":
        errors = build(base, sys.argv[3], spec)
        for e in errors:
            print("ERROR", e)
        return 1 if errors else 0
    if cmd == "preview":
        args = [a for a in sys.argv[3:] if not a.startswith("--only=")]
        only = next((a[7:] for a in sys.argv[3:] if a.startswith("--only=")), None)
        out = args[0] if args else os.path.join(ROOT, "work", "tw", "img_preview")
        for p in preview(base, out, spec, only):
            print("wrote", p)
        return 0
    if cmd == "sha1":
        for rec in spec.get("IMAGES", []):
            p = _b1.find_file(base, rec["file"])
            print(rec["file"], _b1.short_sha1(_b1.read(p)) if p else "MISSING")
        exe = _b1.read(_b1.find_file(base, "bistro.exe"))
        for t, n, lang, o, s in _b1.pe_resources(exe):
            if t == 3:
                print(f"icon {n} lang {lang}", _b1.short_sha1(exe[o:o + s]))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
