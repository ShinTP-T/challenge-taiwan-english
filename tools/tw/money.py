"""Money in Challenge Taiwan's English edition reads 'NT$1,234' / '-NT$1,234' (owner's decision, 2026-12-08).

'NT$' is plain ASCII, so unlike Bistro 1's yen (its tools/b1/currency.py) no marker byte and no wide-character hooks are
needed: only the formatter, the Loan dialog and the dialog layouts change.

EXE facts (VERIFIED by disassembly of the v1.05 bistro.exe, 2026-12-08; v1.0 has the same code at other addresses,
found by the same byte patterns):
  FMT_MONEY  cdecl CString* (CString* ret, int value, int unused), same as Gold 0x45C220: sprintf '%d', then
             GetCurrencyFormatA(0x400, LOCALE_NOUSEROVERRIDE, ...) into a 100-byte stack buffer, skip to the first
             digit, cut at the first '.', then '%s' / '-%s' into the result. We replace the GetCurrencyFormatA call
             with our own stdcall routine (same 6 arguments) that writes comma-grouped digits (locale-free), and point
             the two format pushes at new strings 'NT$%s' / '-NT$%s'.
  Loan (D173) credit limit: [esi+0xDC] / 10000 by a multiply-shift (mov eax,0x68DB8BAD; imul; sar; shr; add) right
             before the call to FMT_MONEY; replaced by mov edx,ecx so the full amount shows. The combo (RT_DLGINIT 173)
             holds ten ' N00 x 10,000' strings; the code reads only the index; amount = (index+1) * 1,000,000 (as Gold).
"""
import copy
import re
import struct

import pepatch

SIGN = "NT$"
BASE = pepatch.BASE
LOAN_AMOUNTS = [f"{SIGN}{n * 1000000:,}" for n in range(1, 11)]

# byte patterns (None = any byte); each must occur exactly once in .text
PAT_FMT_CALL = "6a64 52 56 50 6800000080 6800040000 ff15????????"      # GetCurrencyFormatA(...) in FMT_MONEY
PAT_FMT_POS = "85ff 51 7c0c 8d4c240c 68???????? 51 eb0a 8d54240c 68???????? 52"  # '%s' / '-%s' pushes
PAT_CREDIT = "8b8edc000000 b8ad8bdb68 f7e9 c1fa0c 8bca 6a00 c1e91f 03d1"


def find(p, pat):
    """Unique match of a hex pattern ('??' = any byte) in .text; returns VA."""
    rx = re.compile(b"".join(b"." if t == "??" else re.escape(bytes.fromhex(t))
                             for t in re.findall(r"\?\?|[0-9a-fA-F]{2}", pat.replace(" ", ""))), re.S)
    text = next(s for s in p.pe.sections if s.Name.rstrip(b"\0") == b".text")
    data = text.get_data()
    hits = [m.start() for m in rx.finditer(data)]
    assert len(hits) == 1, f"pattern {pat!r}: {len(hits)} matches"
    return BASE + text.VirtualAddress + hits[0]


# ------------------------------------------------------------------ translation text
def encode_text(prefix, uid, en):
    if "¥" in en:
        return en, f"{uid}: yen sign in Challenge Taiwan text"
    if SIGN in en and uid.startswith(("str:", "data:")):
        return en, f"{uid}: '{SIGN}' in a string-table/.data row (money there is inserted already formatted)"
    return en, None


def plain(en):
    return en


# ------------------------------------------------------------------ dialogs
SS_TYPE = 0x1F
SS_RIGHT = 0x2
WS_VISIBLE = 0x10000000
UNIT_WORDS = ("yen", "NT$", "dollars", "NT dollars", "x10k yen", "x 10k NT$", "x10,000", "10k", " ")
SIGN_CX = 14


def _hide(d, ident, i, log):
    it = d.items[i]
    it.style &= ~WS_VISIBLE
    log.append(f"{ident} #{i}: unit label {it.title!r} hidden (money shows '{SIGN}')")
    it.title = ""


def _sign_before(d, ident, ref, log, item=None):
    r = d.items[ref]
    src = d.items[item] if item is not None else next(x for x in d.items if x.cls == 0x82 and isinstance(x.title, str))
    s = src if item is not None else copy.copy(src)
    s.style = (s.style & ~SS_TYPE & ~0x4000) | SS_RIGHT | WS_VISIBLE
    s.title, s.cx, s.cy = SIGN, SIGN_CX, 8
    s.x = r.x - SIGN_CX
    s.y = r.y + 2 if r.cls == 0x81 else r.y
    if item is None:
        s.id = 0xFFFFFFFF if d.ex else 0xFFFF
        d.items.append(s)
    log.append(f"{ident}: '{SIGN}' before #{ref}")
    return s


def _left(it):
    it.style &= ~SS_TYPE


def dialog(d, ident, log):
    """Per-dialog money layout (same dialogs and item numbers as Bistro 1 Gold: VERIFIED, only D100/D173 differ in
    geometry and D173 only in label widths). Runs after dlgfit.widen() and dialog_layout.finish()."""
    it = d.items
    if ident in ("D149", "D150"):
        lab, edit, unit = (13, 14, 16) if ident == "D149" else (11, 12, 14)
        _sign_before(d, ident, edit, log, item=unit)
        it[lab].cx = min(it[lab].cx, it[edit].x - SIGN_CX - 1 - it[lab].x)
    elif ident == "D145":
        cost, price, lab_cost, lab_price = 7, 9, 6, 8
        it[lab_cost].cx = min(it[lab_cost].cx, it[cost].x - SIGN_CX - it[lab_cost].x)
        sign = _sign_before(d, ident, cost, log)
        _left(it[cost])
        sign.y = it[cost].y
        _sign_before(d, ident, price, log)
        it[lab_price].cx = min(it[lab_price].cx, it[price].x - SIGN_CX - 1 - it[lab_price].x)
    elif ident in ("D151", "D152"):
        _hide(d, ident, 12, log)
    elif ident == "D155":
        for i in (12, 13, 14):
            _hide(d, ident, i, log)
        for i in (8, 9, 10):
            it[i].cx = 316 - it[i].x
    elif ident == "D170":
        _hide(d, ident, 13, log)
    elif ident == "D171":
        for i in (14, 15, 16, 17):
            _hide(d, ident, i, log)
    elif ident == "D173":
        for i in (2, 10, 18, 19, 20):
            _hide(d, ident, i, log)
        it[1].x, it[1].cx = it[0].x, 80
        _left(it[1])
        right = 247
        it[9].cx = right - it[9].x
        for i in (15, 16, 17):
            it[i].x, it[i].cx = 206, right - 206
    elif ident in ("D143", "D175"):
        for i in ((15, 17, 19) if ident == "D143" else (18, 20, 22, 24)):
            if it[i].cx == 36 and it[i].style & SS_TYPE == SS_RIGHT:
                it[i].x, it[i].cx = it[i].x - 8, 44
                lab = it[i - 1]     # the indented overhead labels (Power, Supplies, Misc): less indent, end at the value
                if i != 24:         # D175 #23 Claims is not indented
                    lab.x -= 6
                lab.cx = min(lab.cx, it[i].x - lab.x)
                log.append(f"{ident} #{i}: wider (left) for '{SIGN}', label #{i - 1} {lab.x}+{lab.cx}")
    elif ident in ("D182", "D183"):
        for i in list(range(13, 31)) + list(range(34, 52)):
            assert it[i].cx == 35 and it[i].style & SS_TYPE == SS_RIGHT, (ident, i, it[i].cx)
            it[i].x, it[i].cx = it[i].x - 6, 41
        log.append(f"{ident}: grid cells wider (left) for '{SIGN}'")
    elif ident == "D174":
        if it[17].title == "100,000":
            it[17].title = SIGN + "100,000"


# ------------------------------------------------------------------ EXE code
def _asm_group(va):
    """stdcall int fake_GetCurrencyFormatA(lcid, flags, value, fmt, out, cch): out = value's digits, ',' every 3."""
    c = bytearray(bytes.fromhex("53 56 57 8B742418 803E2D 7501 46 8B7C2420 33C9"))
    l2 = len(c)
    c += bytes.fromhex("803C0E00 7403 41")
    c += b"\xEB" + bytes([(l2 - (len(c) + 2)) & 0xFF])
    c += bytes.fromhex("BB03000000")
    l4 = len(c)
    c += bytes.fromhex("85C9")
    je1 = len(c); c += b"\x74\x00"
    c += bytes.fromhex("8A06 8807 46 47 49")
    je2 = len(c); c += b"\x74\x00"
    c += bytes.fromhex("8BC1 33D2 F7F3 85D2")
    c += b"\x75" + bytes([(l4 - (len(c) + 2)) & 0xFF])
    c += bytes.fromhex("C6072C 47")
    c += b"\xEB" + bytes([(l4 - (len(c) + 2)) & 0xFF])
    l5 = len(c)
    c += bytes.fromhex("C60700 B801000000 5F 5E 5B C21800")
    c[je1 + 1] = l5 - (je1 + 2)
    c[je2 + 1] = l5 - (je2 + 2)
    return bytes(c)


def patch_exe(p, log):
    # 1. formatter: locale-free digit grouping + 'NT$'
    call = find(p, PAT_FMT_CALL) + 15
    o = p.off(call - BASE)
    grp = p.alloc_code(_asm_group)
    p.b[o:o + 6] = b"\xE8" + struct.pack("<i", grp - (call + 5)) + b"\x90"
    pos = find(p, PAT_FMT_POS)
    for off, s in ((10, b"NT$%s\0"), (22, b"-NT$%s\0")):
        po = p.off(pos + off - BASE)
        assert p.b[po - 1] == 0x68
        struct.pack_into("<I", p.b, po, BASE + p.alloc(s))
    log.append(f"money formatter: locale-free grouping at 0x{call:X}, format 'NT$%s'")

    # 2. Loan: credit limit in full
    at = find(p, PAT_CREDIT) + 6
    o = p.off(at - BASE)
    p.b[o:o + 19] = bytes.fromhex("8BD1 6A00") + b"\x90" * 15
    log.append(f"D173 credit limit: full amount (no /10000) at 0x{at:X}")

    # 3. Loan combo strings
    for t in p.pe.DIRECTORY_ENTRY_RESOURCE.entries:
        if t.id != 240:
            continue
        for e in t.directory.entries:
            if e.id != 173:
                continue
            for lang in e.directory.entries:
                ds = lang.data.struct
                old = p.pe.get_data(ds.OffsetToData, ds.Size)
                recs, q = [], 0
                while q + 2 <= len(old) and struct.unpack_from("<H", old, q)[0]:
                    ctl, msg, n = struct.unpack_from("<HHI", old, q)
                    recs.append((ctl, msg, old[q + 8:q + 8 + n])); q += 8 + n
                assert len(recs) == 10 and all(r[0] == 0x522 for r in recs), "D173 DLGINIT: unexpected layout"
                new = b"".join(struct.pack("<HHI", c, m, len(s) + 1) + s.encode("ascii") + b"\0"
                               for (c, m, _), s in zip(recs, LOAN_AMOUNTS)) + b"\0\0"
                if len(new) <= ds.Size:
                    o = p.off(ds.OffsetToData)
                    p.b[o:o + ds.Size] = new + bytes(ds.Size - len(new))
                else:
                    struct.pack_into("<I", p.b, ds.get_file_offset(), p.alloc(new))
                struct.pack_into("<I", p.b, ds.get_file_offset() + 4, len(new))
                log.append("D173 loan amounts: NT$ + full amount")
