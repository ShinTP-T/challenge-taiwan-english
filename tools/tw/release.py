"""Build the Challenge Taiwan release: one command, run with the analysis venv (pefile, numpy).

  python -I tools/tw/release.py --version 1.0.0 --source <your copy> [--source <more>]

--source is anything tools/tw/prepare.py accepts: the CD or a disc image (.iso / raw .img), a game folder, an extracted
download, the folder with the v1.05 update. The sources together must hold the data files, bistro.exe v1.0 and
bistro.exe v1.05 (the patch carries the English program for both). Output folders must not exist yet (nothing is
deleted): build/release-<version>/ (scratch) and dist/<version>/ (the release).
Steps, each of which stops the release on failure:
  repository check (no CJK text in translation/, manifests/, manual/; no developer-machine details in published files)
  -> prepare.py (base: the clean v1.05 build; bistro_v100.exe)
  -> build.py twice (en: v1.05, en100: v1.0; they must differ only in bistro.exe)
     + THIRD-PARTY.txt, README.txt (README.md's "Playing" section), Manual.html (manual/tw_manual.md)
  -> patch (tools/tw/patchkit.py make) -> leak check -> apply to both versions + verify
  -> dist/<version>/ChallengeTaiwan-English-Setup-<version>.exe (installer/build_setup.py; the patch is embedded),
     THIRD-PARTY.txt, LICENSE.md, SHA256SUMS -> output check (no developer-machine details in dist/).
"""
import argparse
import filecmp
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "tw"))
import patchkit  # noqa: E402  (tools/tw/patchkit.py)
sys.path.insert(0, str(ROOT / "installer"))
import build_setup  # noqa: E402
b1rel = patchkit._load("b1_release", ROOT / "tools" / "b1" / "release.py")  # private_patterns, output_check, CJK
mdhtml = patchkit._load("mdhtml", ROOT / "tools" / "b1" / "mdhtml.py")

PRODUCT = "The Bistro: Challenge Taiwan - English Edition"
CHECKED = ("translation/", "tools/", "installer/", "manifests/", "tests/", "docs/", "manual/",
           "README", "LICENSE", ".git")     # .git: .github/, .gitignore
DRIVE_PATH = re.compile(r"\b[A-Z]:[\\/](?!Games\b|Windows\b)[A-Za-z]")   # a folder on somebody's PC
NO_CJK = ("translation/", "manifests/", "manual/", "docs/")
TITLE_ZH = "夢幻西餐廳之決戰全台灣"   # the game's own title: README may name it
PY = sys.executable


def repo_check(rx):
    if (ROOT / ".git").exists():
        out = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=ROOT,
                             capture_output=True, check=True).stdout
        names = set(filter(None, out.decode("utf-8").split("\0")))
    else:   # an exported tree (git archive): every file in it is published
        names = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
                 if p.is_file() and "__pycache__" not in p.parts and p.parts[len(ROOT.parts)] not in ("build", "dist")}
    bad = []
    for name in sorted(names):
        if name.lower().endswith(".png"):   # images: no text scan; only plain chunks (no metadata) allowed
            b = (ROOT / name).read_bytes()
            q, kinds = 8, set()
            while q + 8 <= len(b):
                n, kind = int.from_bytes(b[q:q + 4], "big"), b[q + 4:q + 8]
                kinds.add(kind.decode("latin-1"))
                q += 12 + n
            if b[:8] != b"\x89PNG\r\n\x1a\n" or kinds - {"IHDR", "PLTE", "tRNS", "IDAT", "IEND"}:
                bad.append(f"{name}: PNG chunks {sorted(kinds)}")
            continue
        if not name.startswith(CHECKED) or not (ROOT / name).is_file():
            continue
        text = (ROOT / name).read_bytes().decode("utf-8", "replace")
        for n, line in enumerate(text.splitlines(), 1):
            cjk = b1rel.CJK.search(line.replace(TITLE_ZH, "") if name == "README.md" else line)
            if (name.startswith(NO_CJK + ("README",)) and cjk) or b1rel.private_hits(line, rx) \
                    or DRIVE_PATH.search(line):
                bad.append(f"{name}:{n}")
    if bad:
        raise SystemExit("REPO CHECK FAILED (CJK text or a private detail in files to be published):\n  " + "\n  ".join(bad[:40]))


def ascii_doc(path: Path, what: str) -> str:
    t = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if not t.isascii():
        raise SystemExit(f"{path.relative_to(ROOT)} must be ASCII ({what})")
    return t


def third_party_text() -> bytes:
    md = ascii_doc(ROOT / "docs" / "third_party.md", "THIRD-PARTY.txt")
    return (PRODUCT + ": third-party code\n\n" + md).replace("\n", "\r\n").encode("ascii")


def readme_text(version: str) -> bytes:
    """README.txt for the install folder (Setup's finish page links it): README.md's "Playing" section as plain text."""
    md = (ROOT / "README.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    sec = next((p for p in re.split(r"(?m)^## ", md) if p.split("\n", 1)[0].strip() == "Playing"), None)
    if sec is None:
        raise SystemExit("README.md has no '## Playing' section (needed for README.txt)")
    if not sec.isascii():
        raise SystemExit("README.md: the 'Playing' section must be ASCII (README.txt)")
    head = f"{PRODUCT} {version}"
    out = [head, "=" * len(head), "", "An unofficial English translation of Wayi's Challenge Taiwan (PSD's The Bistro).",
           "Start the game from the Start menu: Challenge Taiwan (English).", "", "Playing", "-------", ""]
    for line in sec.split("\n", 1)[1].strip("\n").split("\n"):
        m = re.fullmatch(r"\s*<summary>(?:<b>)?(.*?)(?:</b>)?</summary>\s*", line)
        if m:
            line = "### " + m.group(1)
        elif re.fullmatch(r"\s*</?(details|br)\s*/?>\s*", line) or re.fullmatch(r"\s*<!--.*-->\s*", line):
            continue
        line = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", line)
        line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)
        if line.startswith("### "):
            line = line[4:].strip() + "\n" + "-" * len(line[4:].strip())
        out.append(line.replace("**", "").replace("`", ""))
    return ("\r\n".join("\n".join(out).split("\n")).rstrip() + "\r\n").encode("ascii")


def manual_html() -> bytes:
    md = ascii_doc(ROOT / "manual" / "tw_manual.md", "Manual.html")
    if "Quick start" not in md:
        raise SystemExit("manual/tw_manual.md: no 'Quick start' section")
    return mdhtml.convert(md).replace("\n", "\r\n").encode("ascii")


def run_build(base: Path, out: Path):
    b = subprocess.run([PY, "-I", str(ROOT / "tools/tw/build.py"), str(base), str(out)],
                       capture_output=True, text=True, encoding="utf-8")
    print(b.stdout[-600:], b.stderr[-1500:], sep="")
    if b.returncode != 0:
        raise SystemExit("BUILD FAILED")


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", action="append", required=True)
    ap.add_argument("--version", default="1.0.0")
    ap.add_argument("--tag", default="", help="suffix for the output folders of a retry, e.g. -try2")
    a = ap.parse_args()
    try:
        import numpy  # noqa: F401
        import pefile  # noqa: F401
    except ImportError:
        raise SystemExit("needs a Python with numpy and pefile (a venv is fine): python -I tools/tw/release.py")
    cs = (ROOT / "installer" / "setup.cs").read_text(encoding="utf-8")
    want4 = ".".join((a.version.split(".") + ["0"] * 4)[:4])
    vers = re.findall(r'Assembly(?:File)?Version\("([\d.]+)"\)', cs)
    appver = re.findall(r'public const string Version = "([\d.]+)"', cs)
    if set(vers) != {want4} or appver != [a.version]:
        raise SystemExit(f"installer/setup.cs: App.Version must be {a.version} and AssemblyVersion/AssemblyFileVersion "
                         f"{want4} (bump them by hand)")
    rel, dist = ROOT / "build" / f"release-{a.version}{a.tag}", ROOT / "dist" / f"{a.version}{a.tag}"
    for d in (rel, dist):
        if d.exists():
            raise SystemExit(f"{d.relative_to(ROOT)} exists: move it away or choose another version")

    print("== repository check")
    rx = b1rel.private_patterns()
    repo_check(rx)
    readme, manual, third = readme_text(a.version), manual_html(), third_party_text()

    print("== prepare")
    base, base100, exe100 = rel / "base", rel / "base100", rel / "bistro_v100.exe"
    subprocess.run([PY, "-I", str(ROOT / "tools/tw/prepare.py"), str(base), *a.source, "--exe100", str(exe100)], check=True)
    if patchkit.sha((base / "bistro.exe").read_bytes()) == patchkit.sha(exe100.read_bytes()):
        raise SystemExit("the sources have no bistro.exe v1.05 (add the folder with Wayi's update)")
    shutil.copytree(base, base100)
    shutil.copy(exe100, base100 / "bistro.exe")

    print("== build (v1.05, v1.0)")
    en, en100 = rel / "en", rel / "en100"
    run_build(base, en)
    run_build(base100, en100)
    cmp = filecmp.dircmp(en, en100)
    diff = []

    def walk(c, pre=""):
        diff.extend(pre + n for n in c.diff_files + c.left_only + c.right_only)
        for n, s in c.subdirs.items():
            walk(s, pre + n + "/")
    walk(cmp)
    if diff != ["bistro.exe"]:
        raise SystemExit(f"the v1.05 and v1.0 builds should differ only in bistro.exe, but differ in {diff[:5]}")
    (en / "THIRD-PARTY.txt").write_bytes(third)
    (en / "README.txt").write_bytes(readme)       # = installer App.ReadMe
    (en / "Manual.html").write_bytes(manual)      # = installer App.Manual

    print("== patch")
    patch = patchkit.make(base, en, exe100, en100 / "bistro.exe", f"{PRODUCT} {a.version}")
    pj = rel / "patch.json"
    pj.write_text(json.dumps(patch, separators=(",", ":")), encoding="utf-8")
    lit = sum(len(hx) // 2 for f in patch["files"] + [v["file"] for v in patch["exe"]] for _, hx in f["runs"])
    print(f"{len(patch['files'])} files + bistro.exe for {len(patch['exe'])} versions, {lit:,} literal bytes; "
          f"patch.json {pj.stat().st_size:,} bytes")

    print("== leak check")
    n, where = patchkit.check(base, exe100, patch)
    print(f"longest literal piece also in an original file: {n if n >= 8 else '< 8'} bytes ({where}); limit "
          f"{patchkit.b1.LEAK_LIMIT}")
    if n >= patchkit.b1.LEAK_LIMIT:
        raise SystemExit("LEAK CHECK FAILED: the patch would carry original game bytes")

    print("== apply + verify (both versions)")
    for src, ref, tag in ((base, en, "applied105"), (base100, en100, "applied100")):
        print("\n".join(patchkit.apply(src, patch, rel / tag)))
        for p in ref.rglob("*"):
            if p.is_file() and (rel / tag / p.relative_to(ref)).read_bytes() != p.read_bytes():
                raise SystemExit(f"APPLY CHECK FAILED ({tag}): {p.relative_to(ref)}")

    print("== setup")
    dist.mkdir(parents=True)
    exe = dist / f"ChallengeTaiwan-English-Setup-{a.version}.exe"
    build_setup.build(pj, exe)
    (dist / "THIRD-PARTY.txt").write_bytes(third)
    shutil.copy(ROOT / "LICENSE.md", dist / "LICENSE.md")
    print(f"{exe.name}: {exe.stat().st_size:,} bytes")
    sums = "".join(f"{b1rel.sha_file(p)} *{p.name}\n" for p in sorted(dist.iterdir()) if p.is_file() and p.name != "SHA256SUMS")
    (dist / "SHA256SUMS").write_text(sums, encoding="ascii", newline="\n")
    print(sums, end="")

    print("== output check")
    b1rel.output_check(rx, dist, en / "bistro.exe", en100 / "bistro.exe")
    print("no private details in dist/ or the English bistro.exe")
    print(f"reference builds: --ref105 {en} --ref100 {en100}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
