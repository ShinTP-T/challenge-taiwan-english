"""Build an English Challenge Taiwan game folder.

  base  : clean verified game folder (disc / HDD / gogobox data + bistro.exe v1.05 or v1.0)
  out   : new folder (must not exist)
  text  : translation/tw/scripts_*.tsv (id, sha1, en)  script-file units (ids relative to Info/)
          translation/tw/exe_*.tsv     (id, sha1, en)  EXE menu/dialog/string/.data units
  --pseudo : replace EVERY unit with an ASCII tag (coverage test)

Same engine as Bistro 1 (tools/b1/build.py in Bistro 1's repository, ShinTP-T/the-bistro-english), but a different compiler build: none of Bistro 1's code addresses apply.
Every code patch here finds its site by a byte pattern that must occur exactly once (works for v1.0 and v1.05).
Ported: tools/tw/display.py (window, full screen, scaling, frame pacing), tools/tw/panel.py (status panel, charts).
English icon and pictures: translation/tw/images.py.

Run with a Python that has pefile:  python -I tools/tw/build.py <base folder> <output folder> [--pseudo]
"""
import csv
import glob
import hashlib
import os
import re
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
for d in (("tools", "text"), ("tools", "exe"), ("tools", "b1"), ("tools", "tw")):
    sys.path.insert(0, os.path.join(ROOT, *d))
import scripts  # noqa: E402
import resfmt  # noqa: E402
import pepatch  # noqa: E402
import dlgfit  # noqa: E402
import money  # noqa: E402
import display  # noqa: E402  (tools/tw/display.py: window/full screen/scaling/timing)
import panel  # noqa: E402  (tools/tw/panel.py: status panel, charts)

dlgfit.OVERRIDES.update({
    "D137": {24: {"x": 134, "cx": 30}},
    "D155": {8: {"cx": 58}, 9: {"cx": 58}, 10: {"cx": 58},
             12: {"x": 302, "cx": 14}, 13: {"x": 302}, 14: {"x": 302, "cx": 14}},
    "D134": {5: {"x": 282, "cx": 24}, 10: {"x": 281, "cx": 24}},
    "D135": {5: {"x": 281, "cx": 24}, 10: {"x": 281, "cx": 24}},
})
import dialog_layout  # noqa: E402  (Bistro 1's per-dialog geometry: same dialogs, VERIFIED identical except D100/D173)
dlgfit.OVERRIDES.update({k: v for k, v in dialog_layout.OVERRIDES.items() if k != "D100"})  # D100: Wayi's About box
dlgfit.OVERRIDES["D162"] = {"dialog": {"title": "The Bistro: Challenge Taiwan"}}  # event message box title
# Equipment: the upkeep lines ("Upkeep NT$1,500/mo") need ~72 dlu where the game lays the sheet out narrower than
# Segoe UI 9 suggests (seen in-game: work/shots_1.s15); give them their column's full width
for _i, _cx in ((10, 70), (13, 70), (16, 80), (19, 80)):
    dlgfit.OVERRIDES["D137"].setdefault(_i, {})["cx"] = _cx

# Set Up Menu: the selected dish's name ("Eight-Treasure Noodles") may use the free space up to the menu list
dlgfit.OVERRIDES.setdefault("D144", {}).setdefault(16, {})["cx"] = 99
# Cleaning Company: keep the course name and description off the picture's edge
for _i, _cx in ((5, 82), (6, 102)):
    dlgfit.OVERRIDES.setdefault("D154", {}).setdefault(_i, {}).update({"x": 115, "cx": _cx})

DIALOG_FACE, DIALOG_PT = "Segoe UI", 9
APP_TITLE = "The Bistro: Challenge Taiwan"   # string 57344: window title AND registry key HKCU\Software\PSD\<title>
EXE = "bistro.exe"
BASE = pepatch.BASE
DEGREE = "°"


def load_tsv(prefix):
    """Merge translation/tw/<prefix>*.tsv. An id may have several rows with different sha1 (v1.0 and v1.05 text of
    the same resource, e.g. the About box version line); the same id + sha1 twice is an error."""
    out = {}
    for p in sorted(glob.glob(os.path.join(ROOT, "translation", "tw", prefix + "*.tsv"))):
        with open(p, encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE):
                rows = out.setdefault(r["id"], [])
                if any(x["sha1"] == r["sha1"] for x in rows):
                    sys.exit(f"duplicate id {r['id']} in {p}")
                rows.append(r)
    return out


class Text:
    def __init__(self, table, pseudo, prefix):
        self.t, self.pseudo, self.prefix = table, pseudo, prefix
        self.n = self.used = 0
        self.errors = []
        self.seen = set()

    def __call__(self, uid, src_hash, src_len, fallback, src=None):
        self.n += 1
        self.seen.add(uid)
        if self.pseudo:
            tag = f"{self.prefix}{self.n:x}"
            return tag[:max(src_len, 2)]
        rows = self.t.get(uid) or []
        r = next((x for x in rows if x["sha1"] == src_hash), rows[0] if rows else None)
        if not r or not r.get("en"):
            if not (src if src is not None else fallback or "").isascii():
                self.errors.append(f"{uid}: no translation (the source is not ASCII)")
            return fallback
        if r["sha1"] != src_hash:
            self.errors.append(f"{uid}: source changed (sha1 {r['sha1']} != {src_hash})")
            return fallback
        en = r["en"].replace("\\n", "\n").replace("\\t", "\t")
        en, err = money.encode_text(self.prefix, uid, en)
        plain = en.replace(DEGREE, "") if self.prefix == "e" and uid.startswith("dlg:") else en
        if err or not plain.isascii():
            self.errors.append(err or f"{uid}: non-ASCII English")
            return fallback
        if self.prefix == "s" and re.search(r"%(?![n%])", en.replace("%%", "")):
            self.errors.append(f"{uid}: '%' other than %n or %% in script text: {en!r}")
            return fallback
        if uid.startswith("EVENT/") and src is not None:
            # the event dialog uses a message that still holds '%' after FormatMessage as a printf format
            want = [m.decode("ascii") for m in re.findall(rb"%%[-+0-9.]*[A-Za-z]?", src)]
            if re.findall(r"%%[-+0-9.]*[A-Za-z]?", en) != want:
                self.errors.append(f"{uid}: '%%' sequences differ from the source ({want}): {en!r}")
                return fallback
        self.used += 1
        return en


LIST_LINE = re.compile(rb"^(.*\S)(\s{2,})([\x21-\x7e]+)$")


def build_scripts(base, out, text):
    info = os.path.join(base, "Info")
    for rel, p in scripts.game_files(info):
        if rel.upper().endswith(".LST"):
            continue  # developer listings, never loaded (VERIFIED: no ".lst" string in bistro.exe)
        data = open(p, "rb").read()
        lines = data.split(b"\r\n")
        changed = False
        for ln0, raw in enumerate(lines):
            code, comment = scripts.split_comment(raw)
            spans = list(scripts.units_in_line(code, None))
            if not spans:
                continue
            new = bytearray(code)
            for n, (s, e) in reversed(list(enumerate(spans))):
                src = bytes(code[s:e])
                uid = f"{rel}:{ln0 + 1}:{n}"
                en = text(uid, hashlib.sha1(src).hexdigest()[:12], len(src), None, src)
                b = en.encode("ascii") if en is not None else src
                quoted = s > 0 and code[s - 1:s] == b'"'
                keyed = code.lstrip().startswith(b"*")
                listed = not keyed and code[e:].strip() != b""
                m = LIST_LINE.match(b) if not keyed and not listed and en is not None else None
                if m and b" " in m.group(1):
                    # the unit swallowed its list token (one space in the source, e.g. 'LABEL walk.wav'):
                    # quote the label so the tokenizer keeps it whole
                    b = b'"' + m.group(1) + b'"' + m.group(2) + m.group(3)
                elif (keyed or listed) and not quoted and b" " in b.strip() and b.isascii():
                    b = b'"' + b + b'"'
                if b != src:
                    new[s:e] = b
            if bytes(new) != code:
                lines[ln0] = bytes(new) + comment
                changed = True
        if changed:
            with open(os.path.join(out, "Info", *rel.split("/")), "wb") as fh:
                fh.write(b"\r\n".join(lines))


# ------------------------------------------------------------------ code patches (pattern-located)
def patch_outline_font(p, log):
    """Outlined text (CreateFontA face "", SHIFTJIS_CHARSET, weight 600, as Bistro 1 0x434786): ask for Arial / ANSI."""
    at = money.find(p, "68???????? 6a30 6a00 6a00 8b442478 6a00 6880000000 6a00 6a00 6a00 6858020000")
    o = p.off(at - BASE)
    assert p.pe.get_data(struct.unpack_from("<I", p.b, o + 1)[0] - BASE, 1) == b"\0", "outline font: face not empty"
    struct.pack_into("<I", p.b, o + 1, BASE + p.alloc(b"Arial\0"))
    p.b[o + 0x11 + 1] = 0  # push 0x80 -> push 0 (ANSI_CHARSET)
    assert bytes(p.b[o + 0x11:o + 0x16]) == bytes.fromhex("6800000000")
    log.append(f"outline font -> Arial, ANSI_CHARSET (0x{at:X})")


def patch_order_list(p, log):
    """Status line "The guests ordered %1.": the dish list is built as name + "," for every dish (0x445ED2 v1.05), so
    it read "Pork Curry,Omelettes,.". Separator -> ", " (both list builders), and the AfxFormatString1 calls for
    strings 523 (ordered) and 563 (we have no %1) go through a stub that trims trailing ',' and ' ' from the
    argument in place (the list is a local CString about to be freed)."""
    sep = BASE + p.alloc(b", \0")
    for pat, at in (("8b8424ac000000 68???????? 8d9424b0010000 8d4c0714", 8),
                    ("8d442440 68???????? 8d8c24a4000000 50 51", 5)):
        o = p.off(money.find(p, pat) + at - BASE)
        old = struct.unpack_from("<I", p.b, o)[0]
        assert p.pe.get_data(old - BASE, 2) == b",\0", "order list: separator is not ','"
        struct.pack_into("<I", p.b, o, sep)
    sites = []
    for pat, at in (("8b542420 8d8424c4000000 52 680b020000 50 c684241403000059 e8????????", 0x1A),
                    ("8b44240c 8d8c24c8000000 50 6833020000 51 e8????????", 0x12)):
        call = money.find(p, pat) + at
        o = p.off(call - BASE)
        assert p.b[o] == 0xE8
        target = call + 5 + struct.unpack_from("<i", p.b, o + 1)[0]
        sites.append((call, o, target))
    assert sites[0][2] == sites[1][2], "order list: the two calls go to different functions"

    def stub(va):
        c = bytearray(bytes.fromhex("8B44240C 85C0 7421 8BC8"))       # eax = lpsz; if null -> go; ecx = eax
        c += bytes.fromhex("803900 7403 41 EBF8")                         # find the NUL
        c += bytes.fromhex("3BC8 7613 8A51FF 80FA20 7405 80FA2C 7506 49 C60100 EBE9")
        c += b"\xE9" + struct.pack("<i", sites[0][2] - (va + len(c) + 5))   # go: jmp AfxFormatString1
        return bytes(c)
    sv = p.alloc_code(stub)
    for call, o, _ in sites:
        struct.pack_into("<i", p.b, o + 1, sv - (call + 5))
    log.append(f"order list: separator ', ', trailing ',' trimmed (calls 0x{sites[0][0]:X}, 0x{sites[1][0]:X})")


def patch_caption_painter(p, log):
    """CMainFrame::OnCreate installs a 1997 gradient-caption painter that draws the title-bar buttons over the menu
    on Windows Vista-11 (Bistro 1 0x43CD47). Skip it: push 0x400 / push esi / lea ecx,[esi+0x14C] / call."""
    at = money.find(p, "6800040000 56 8d8e4c010000 e8???????? 5f 5b 33c0")
    o = p.off(at - BASE)
    p.b[o:o + 17] = b"\x90" * 17
    log.append(f"caption painter install skipped (0x{at:X})")


BIG5 = re.compile(rb"[\xa1-\xf9][\x40-\x7e\xa1-\xfe]")


def data_strings(p):
    """Big5 strings in .data/.rdata that code points at. This EXE has no .reloc, so references are found as
    push imm32 / mov reg,imm32 / mov [m],imm32 operands in .text equal to the string address."""
    text = next(s for s in p.pe.sections if s.Name.rstrip(b"\0") == b".text")
    t = text.get_data()
    tva = BASE + text.VirtualAddress
    rows = []
    for s in p.pe.sections:
        if s.Name.rstrip(b"\0") not in (b".data", b".rdata"):
            continue
        d = s.get_data()
        for m in re.finditer(rb"[^\x00]{2,}\x00", d):
            b = m.group()[:-1]
            if not BIG5.search(b):
                continue
            try:
                txt = b.decode("big5")
            except UnicodeDecodeError:
                continue
            if sum(1 for c in txt if ord(c) > 0x3000) < 2 or any(ord(c) < 32 and c not in "\r\n" for c in txt):
                continue
            va = BASE + s.VirtualAddress + m.start()
            pat = struct.pack("<I", va)
            refs, q = [], t.find(pat)
            while q != -1:
                op = t[q - 1] if q else 0
                if op == 0x68 or 0xB8 <= op <= 0xBF or (q >= 2 and t[q - 2] == 0xC7):
                    refs.append(tva + q)
                q = t.find(pat, q + 1)
            if not refs:
                continue
            end = m.end()
            while end < len(d) and d[end] == 0:
                end += 1
            rows.append({"va": va, "bytes": len(b), "room": min(end - m.start() - 1, (len(b) + 4) & ~3),
                         "refs": refs, "text": txt})
    return rows


def build_exe(base, out, text, log):
    path = os.path.join(base, EXE)
    p = pepatch.PE(open(path, "rb").read())

    def tr(uid, s):
        if not isinstance(s, str) or not s or s.isascii():
            return s
        h = hashlib.sha1(s.encode("utf-16le")).hexdigest()[:12]
        return text(uid, h, len(s.encode("big5", "replace")), s)

    for t in p.pe.DIRECTORY_ENTRY_RESOURCE.entries:
        if t.id not in (4, 5, 6, 240):
            continue
        for e in t.directory.entries:
            for lang in e.directory.entries:
                ds = lang.data.struct
                orig = p.pe.get_data(ds.OffsetToData, ds.Size)
                if t.id == 240:
                    if e.id == 173:
                        continue  # loan amounts: money.patch_exe
                    recs, q = [], 0
                    while q + 8 <= len(orig) and struct.unpack_from("<H", orig, q)[0]:
                        ctl, msg, n = struct.unpack_from("<HHI", orig, q)
                        recs.append([ctl, msg, orig[q + 8:q + 8 + n]]); q += 8 + n
                    for i, r in enumerate(recs):
                        src = r[2].split(bytes(1))[0].decode("big5", "replace").replace(chr(0xFFFD), "")
                        en = tr(f"dlginit:{e.id}:{i}", src)
                        if en != src:
                            r[2] = en.encode("ascii") + bytes(1)
                    new = b"".join(struct.pack("<HHI", c, m, len(b)) + b for c, m, b in recs) + bytes(2)
                    if all(not r[2].isascii() for r in recs):
                        new = orig
                elif t.id == 4:
                    m = resfmt.parse_menu(orig)
                    for path_, it in resfmt.walk_menu(m["items"]):
                        it.text = tr(f"menu:{e.id}:{'.'.join(map(str, path_))}", it.text)
                    new = resfmt.build_menu(m)
                elif t.id == 5:
                    d = resfmt.parse_dialog(orig)
                    d.title = tr(f"dlg:{e.id}:title", d.title)
                    for i, it in enumerate(d.items):
                        it.title = tr(f"dlg:{e.id}:{i}:{it.id}", it.title)
                    if d.font and not d.font[4].isascii():
                        ps, wt, ital, cs, _face = d.font
                        d.font = (DIALOG_PT if ps == 9 else ps, wt, ital, 0 if cs is not None else None, DIALOG_FACE)
                    log.extend(dlgfit.widen(d, f"D{e.id}"))
                    dialog_layout.finish(d, f"D{e.id}", log)
                    money.dialog(d, f"D{e.id}", log)
                    new = resfmt.build_dialog(d)
                else:
                    lst = resfmt.parse_strings(orig)
                    for i in range(16):
                        sid = (e.id - 1) * 16 + i
                        if sid == 57344:
                            lst[i] = APP_TITLE
                        elif lst[i]:
                            lst[i] = tr(f"str:{sid}", lst[i])
                    new = resfmt.build_strings(lst)
                if new != orig:
                    if len(new) <= ds.Size:
                        o = p.off(ds.OffsetToData)
                        p.b[o:o + ds.Size] = new + b"\0" * (ds.Size - len(new))
                    else:
                        rva = p.alloc(new)
                        struct.pack_into("<I", p.b, ds.get_file_offset(), rva)
                    struct.pack_into("<I", p.b, ds.get_file_offset() + 4, len(new))
                    log.append(f"res {t.id}/{e.id}: {ds.Size} -> {len(new)}")

    for r in data_strings(p):
        src = r["text"]
        h = hashlib.sha1(src.encode("big5")).hexdigest()[:12]
        en = text(f"data:{h}", h, r["bytes"], None)  # id by hash: the address differs between v1.0 and v1.05
        if en is None:
            continue
        b = en.encode("ascii")
        o = p.off(r["va"] - BASE)
        if len(b) <= r["bytes"]:
            p.b[o:o + r["bytes"]] = b + b"\0" * (r["bytes"] - len(b))
        else:
            va = BASE + p.alloc(b + b"\0")
            for ref in r["refs"]:
                ro = p.off(ref - BASE)
                assert struct.unpack_from("<I", p.b, ro)[0] == r["va"], hex(ref)
                struct.pack_into("<I", p.b, ro, va)
            log.append(f"data {r['va']:06X}: moved, {len(r['refs'])} refs")

    patch_outline_font(p, log)
    patch_caption_painter(p, log)
    patch_order_list(p, log)
    money.patch_exe(p, log)
    panel.patch(p, log)
    display.patch_display(p, log)  # needs the caption-painter hole and runs last (menu resource)
    with open(os.path.join(out, EXE), "wb") as fh:
        fh.write(p.finish())


MANIFEST = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0">
  <assemblyIdentity type="win32" name="ChallengeTaiwan.English" version="1.0.0.0" processorArchitecture="x86"/>
  <dependency>
    <dependentAssembly>
      <assemblyIdentity type="win32" name="Microsoft.Windows.Common-Controls" version="6.0.0.0"
                        processorArchitecture="x86" publicKeyToken="6595b64144ccf1df" language="*"/>
    </dependentAssembly>
  </dependency>
</assembly>
"""


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    pseudo = "--pseudo" in sys.argv
    base, out = args
    if os.path.exists(out):
        sys.exit(f"refusing: {out} exists")
    shutil.copytree(base, out)
    with open(os.path.join(out, EXE + ".manifest"), "w", encoding="utf-8", newline="\r\n") as fh:
        fh.write(MANIFEST)
    st = Text(load_tsv("scripts"), pseudo, "s")
    et = Text(load_tsv("exe"), pseudo, "e")
    log = []
    dlgfit.set_font(DIALOG_FACE, DIALOG_PT)
    build_scripts(base, out, st)
    build_exe(base, out, et, log)
    import images  # tools/tw/images.py: pictures and icons with lettering (separate step)
    img_errors = images.build_all(base, out, log)
    unused = [k for k in list(st.t) + list(et.t) if k not in st.seen | et.seen]
    print(f"scripts: {st.n} units, {st.used} translated; exe: {et.n} units, {et.used} translated; "
          f"{len(log)} log lines; {len(unused)} translation rows unused")
    with open(out.rstrip("/" + chr(92)) + "_log.txt", "w", encoding="utf-8") as fh:
        fh.write(chr(10).join(log + [f"unused: {u}" for u in unused]) + chr(10))
    for err in st.errors + et.errors:
        print("ERROR", err)
    for err in img_errors:
        print("ERROR image", err)
    if unused and not pseudo:
        print("ERROR translation rows that match nothing in the game:", unused[:10])
    if st.errors or et.errors or img_errors or (unused and not pseudo):
        sys.exit(1)


if __name__ == "__main__":
    main()
