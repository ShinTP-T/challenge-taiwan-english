"""Challenge Taiwan display patch (port of tools/b1/display.py in
Bistro 1's repository, ShinTP-T/the-bistro-english): resizable/maximizable window, borderless full screen,
whole-number (crisp) or filtered scaling with the 4:3 picture centred, mouse mapping, smoother frame pacing.

Same engine and same design as Bistro 1 (Bistro 1's tools/b1/display.py explains how the game draws); only the sites differ.
This bistro.exe was built by another compiler, so every site is found by a byte pattern that must match exactly once
(works for v1.0 and v1.05). Sites, VERIFIED by disassembly of v1.05 on 2026-12-08 (v1.0: same patterns, other
addresses):
- CMainFrame::PreCreateWindow (v1.05 0x455B00): mov [eax+0x20], 0x00CA8000 -> + WS_THICKFRAME | WS_MAXIMIZEBOX.
- CMainFrame::OnCreate end (v1.05 0x455C3C): the 17-byte caption-painter install that build.patch_caption_painter
  NOPs (push 0x400 / push esi / lea ecx,[esi+0x14C] / call); esi = CMainFrame*: our init goes there.
- frame save-position routine (v1.05 0x455C60): GetWindowRect(m_hWnd, &rc) then app+0xC0/0xC4 = WinPosX/Y; the call
  goes through our normal_rect (the window's normal, not full-screen, position).
- WinGL library back-end selection (v1.05 0x46ECCE; the library is byte-identical to Bistro 1's): three
  'mov [blit], f / mov [blit2], g / jmp' pairs; the second pair is mode 2 (DIB section, the one used on NT), its blit
  (v1.05 0x46F090) = BitBlt(hdc, x, y, w, h, [obj+0x44C], sx, sy) when [obj+0x470] == 1 (same as Bistro 1).
- frame limiter: the only three call [GetTickCount] in the EXE (v1.05 0x4558C3 elapsed-time helper, 0x455902
  limiter, 0x411401 its initialisation), as in Bistro 1 -> timeGetTime with timeBeginPeriod(1).
Differences from Bistro 1, VERIFIED in game 2026-12-08:
- init hooks ScreenToClient/ClientToScreen/GetClientRect by writing their IAT slots. Bistro 1's IAT is in a writable
  .idata; here it is in .rdata (read-only: access violation in init), so .rdata gets IMAGE_SCN_MEM_WRITE.
- the movies (intro on New Game, GREAT.AVI...) play in an MCIWnd child of the view, created through the thunk
  'jmp [MCIWndCreateA]' (v1.05 0x46D3C0; callers 0x40BE89, 0x40BFD9, 0x416458, style 0x50800102: no
  MCIWNDF_NOAUTOSIZEMOVIE, so the movie stretches with its window). The thunk goes to mci_create, which places a movie
  created in the view over the scaled picture; zoom_update moves it again on every resize. (Bistro 1's patch leaves
  movies at 640x480 in the top-left corner.)
"""
import re
import struct

BASE = 0x400000

IAT = {}      # import name -> IAT slot VA (filled by locate)
PRECREATE_STYLE = ONCREATE_HOLE = SAVE_POS_CALL = BLIT_SLOT = BLIT_MODE2 = BLIT_MODE2_IMM = None
TICK_CALLS = ()
IAT_NAMES = ["GetTickCount", "timeGetTime", "LoadLibraryA", "GetProcAddress", "GetModuleHandleA", "GetCurrentThreadId",
             "SetWindowPos", "CallNextHookEx", "SetWindowsHookExA", "EnableMenuItem", "GetDlgItem", "ShowWindow",
             "IsZoomed", "GetWindowLongA", "GetClientRect", "SetWindowLongA", "CallWindowProcA", "GetWindowRect",
             "ScreenToClient", "ClientToScreen", "GetCapture", "InvalidateRect", "PostMessageA", "CheckMenuItem",
             "PatBlt", "StretchBlt", "SetStretchBltMode", "RegSetValueExA", "RegCreateKeyExA", "RegCloseKey",
             "RegOpenKeyExA", "RegQueryValueExA", "MCIWndCreateA", "IsWindow", "GetParent"]


def _text(p):
    """The CURRENT .text bytes (p.b, with earlier patches applied) and the section's VA."""
    t = next(s for s in p.pe.sections if s.Name.rstrip(b"\0") == b".text")
    o = t.PointerToRawData
    return bytes(p.b[o:o + t.SizeOfRawData]), BASE + t.VirtualAddress


def _rx(pat):
    return re.compile(b"".join(b"." if t == "??" else re.escape(bytes.fromhex(t))
                               for t in re.findall(r"\?\?|[0-9a-fA-F]{2}", pat.replace(" ", ""))), re.S)


def find(p, pat, n=1):
    data, tva = _text(p)
    hits = [tva + m.start() for m in _rx(pat).finditer(data)]
    assert len(hits) == n, f"display: pattern {pat!r}: {len(hits)} matches (want {n})"
    return hits if n != 1 else hits[0]


def locate(p):
    """Fill the module globals for this EXE."""
    global PRECREATE_STYLE, ONCREATE_HOLE, SAVE_POS_CALL, BLIT_SLOT, BLIT_MODE2, BLIT_MODE2_IMM, TICK_CALLS
    IAT.clear()
    for e in p.pe.DIRECTORY_ENTRY_IMPORT:
        for i in e.imports:
            if i.name and i.name.decode() in IAT_NAMES:
                IAT[i.name.decode()] = i.address
    missing = set(IAT_NAMES) - set(IAT)
    assert not missing, f"display: imports missing: {missing}"
    PRECREATE_STYLE = find(p, "8b442404 50 c740200080ca00 e8") + 8
    ONCREATE_HOLE = find(p, "e8???????? 9090909090909090909090909090909090 5f 5b 33c0 5e 83c410 c20400")+ 5
    SAVE_POS_CALL = find(p, "83ec10 8d442400 56 8bf1 50 8b4e1c 51 ff15") + 15
    sel = find(p, "c705???????????????? c705???????????????? eb2a c705???????????????? c705???????????????? eb14 c705")
    o = p.off(sel + 22 - BASE)
    BLIT_SLOT, BLIT_MODE2 = struct.unpack_from("<II", p.b, o + 2)
    BLIT_MODE2_IMM = sel + 22 + 6
    data, tva = _text(p)
    pat = b"\xff\x15" + struct.pack("<I", IAT["GetTickCount"])
    TICK_CALLS = tuple(tva + m.start() for m in re.finditer(re.escape(pat), data))
    assert len(TICK_CALLS) == 3, f"display: {len(TICK_CALLS)} GetTickCount calls (want 3)"
    # the mode-2 blit must be the library routine we expect: cmp [obj+0x470], 1
    assert bytes(p.b[p.off(BLIT_MODE2 - BASE):p.off(BLIT_MODE2 - BASE) + 18]).hex().startswith(
        "8b542418" "56" "57" "8b8270040000" "83f801"), "display: mode-2 blit not recognised"


DYNAMIC = [("USER32.dll", ["WindowFromDC", "GetWindowPlacement", "SetWindowPlacement", "MonitorFromWindow",
                           "GetMonitorInfoA"]),
           ("WINMM.dll", ["timeBeginPeriod"]), ("GDI32.dll", ["SetBrushOrgEx"])]

ID_FULLSCREEN = 0x8F10              # new menu command (game commands are 0x80xx)
WM_APP_MODE = 0x81B0                # posted to the frame at start: restore saved display mode
MENU_TEXT = "Full Screen\tAlt+Enter"
REG_KEY = "Software\\PSD\\The Bistro: Challenge Taiwan\\Window"  # key name = build.APP_TITLE
REG_VALUE = "Display"
W, H = 640, 480
TIMING = True                       # False: leave the original timer behaviour (for before/after FPS measurements)

EAX, ECX, EDX, EBX, ESP, EBP, ESI, EDI = range(8)
CC = {"e": 4, "ne": 5, "l": 0xC, "ge": 0xD, "le": 0xE, "g": 0xF, "b": 2, "a": 7, "ae": 3, "be": 6}


class Asm:
    """Tiny fixed-size x86 encoder (always disp32/imm32/rel32) with labels. Memory operands: int = absolute
    address, (reg, disp) = [reg+disp]."""

    def __init__(self, va):
        self.va, self.b, self.labels, self.fix = va, bytearray(), {}, []

    def here(self):
        return self.va + len(self.b)

    def label(self, name):
        assert name not in self.labels, name
        self.labels[name] = self.here()

    def _m(self, reg, m):
        if isinstance(m, int):
            return bytes([reg << 3 | 5]) + struct.pack("<I", m & 0xFFFFFFFF)
        base, disp = m
        sib = b"\x24" if base == ESP else b""
        return bytes([0x80 | reg << 3 | base]) + sib + struct.pack("<i", disp)

    def raw(self, *bs):
        for x in bs:
            self.b += bytes(x) if not isinstance(x, int) else bytes([x])

    def _rel(self, op, target):
        self.b += op
        if isinstance(target, str):
            self.fix.append((len(self.b), target))
            self.b += b"\0\0\0\0"
        else:
            self.b += struct.pack("<i", target - (self.here() + 4))

    def call(self, t): self._rel(b"\xE8", t)
    def jmp(self, t): self._rel(b"\xE9", t)
    def j(self, cc, t): self._rel(bytes([0x0F, 0x80 | CC[cc]]), t)
    def call_m(self, m): self.raw(b"\xFF", self._m(2, m))
    def jmp_m(self, m): self.raw(b"\xFF", self._m(4, m))
    def push_m(self, m): self.raw(b"\xFF", self._m(6, m))
    def inc_m(self, m): self.raw(b"\xFF", self._m(0, m))
    def push_i(self, v): self.raw(b"\x68", struct.pack("<I", v & 0xFFFFFFFF))
    def push(self, r): self.raw(0x50 + r)
    def pop(self, r): self.raw(0x58 + r)
    def mov_rm(self, r, m): self.raw(b"\x8B", self._m(r, m))
    def mov_mr(self, m, r): self.raw(b"\x89", self._m(r, m))
    def mov_ri(self, r, v): self.raw(0xB8 + r, struct.pack("<I", v & 0xFFFFFFFF))
    def mov_mi(self, m, v): self.raw(b"\xC7", self._m(0, m), struct.pack("<I", v & 0xFFFFFFFF))
    def mov_rr(self, d, s): self.raw(0x8B, 0xC0 | d << 3 | s)
    def lea(self, r, m): self.raw(b"\x8D", self._m(r, m))
    def add_rm(self, r, m): self.raw(b"\x03", self._m(r, m))
    def add_mr(self, m, r): self.raw(b"\x01", self._m(r, m))
    def sub_rm(self, r, m): self.raw(b"\x2B", self._m(r, m))
    def or_rm(self, r, m): self.raw(b"\x0B", self._m(r, m))
    def cmp_rm(self, r, m): self.raw(b"\x3B", self._m(r, m))
    def sub_rr(self, d, s): self.raw(0x2B, 0xC0 | d << 3 | s)
    def add_rr(self, d, s): self.raw(0x03, 0xC0 | d << 3 | s)
    def or_rr(self, d, s): self.raw(0x0B, 0xC0 | d << 3 | s)
    def xor_rr(self, d, s): self.raw(0x33, 0xC0 | d << 3 | s)
    def test_rr(self, d, s): self.raw(0x85, 0xC0 | s << 3 | d)
    def _alu_i(self, ext, r, v): self.raw(0x81, 0xC0 | ext << 3 | r, struct.pack("<I", v & 0xFFFFFFFF))
    def add_ri(self, r, v): self._alu_i(0, r, v)
    def or_ri(self, r, v): self._alu_i(1, r, v)
    def and_ri(self, r, v): self._alu_i(4, r, v)
    def sub_ri(self, r, v): self._alu_i(5, r, v)
    def cmp_ri(self, r, v): self._alu_i(7, r, v)
    def cmp_mi(self, m, v): self.raw(b"\x81", self._m(7, m), struct.pack("<I", v & 0xFFFFFFFF))
    def test_mi(self, m, v): self.raw(b"\xF7", self._m(0, m), struct.pack("<I", v & 0xFFFFFFFF))
    def test_ri(self, r, v): self.raw(0xF7, 0xC0 | r, struct.pack("<I", v & 0xFFFFFFFF))
    def imul_rr(self, d, s): self.raw(0x0F, 0xAF, 0xC0 | d << 3 | s)
    def imul_ri(self, d, s, v): self.raw(0x69, 0xC0 | d << 3 | s, struct.pack("<i", v))
    def cdq(self): self.raw(0x99)
    def idiv(self, r): self.raw(0xF7, 0xF8 | r)
    def sar1(self, r): self.raw(0xD1, 0xF8 | r)
    def shl_i(self, r, n): self.raw(0xC1, 0xE0 | r, n)
    def movsx_w(self, r, m): self.raw(b"\x0F\xBF", self._m(r, m))
    def movzx_w(self, r, m): self.raw(b"\x0F\xB7", self._m(r, m))
    def movzx_rw(self, d, s): self.raw(0x0F, 0xB7, 0xC0 | d << 3 | s)
    def movsd(self): self.raw(0xA5)
    def ret(self, n=0): self.raw(b"\xC3" if not n else b"\xC2" + struct.pack("<H", n))
    def enter(self): self.raw(0x55, 0x8B, 0xEC, 0x53, 0x56, 0x57)        # push ebp; mov ebp,esp; push ebx/esi/edi
    def leave(self, n): self.raw(0x5F, 0x5E, 0x5B, 0x5D); self.ret(n)    # pop edi/esi/ebx/ebp; ret n

    def finish(self):
        for at, name in self.fix:
            struct.pack_into("<i", self.b, at, self.labels[name] - (self.va + at + 4))
        return bytes(self.b)


def _data(p):
    """Globals + strings in our section. Returns dict name -> VA."""
    dwords = ["frame", "view", "oldFrame", "oldView", "pw", "ph", "smode", "ox", "oy", "active", "fs", "minW", "minH", "style",
              "cw", "ch", "frames", "hook", "mode", "hkey", "size", "realGCR", "realS2C", "realC2S", "pNormalRect",
              "lastMouse", "lastWnd", "blits", "unscaled", "movie"]  # test aids read from outside: frames shown, last mapped mouse point, window of
    #                                    the last full-picture blit's DC
    for _dll, names in DYNAMIC:
        dwords += ["p" + n for n in names]
    blocks = [("wp", 44), ("wp2", 44), ("mi", 40)]
    strings = [("s_" + d, d) for d, _ in DYNAMIC] + [("s_" + n, n) for _, ns in DYNAMIC for n in ns]
    strings += [("s_key", REG_KEY), ("s_val", REG_VALUE)]
    lay, off = {}, 0
    for n in dwords:
        lay[n] = off
        off += 4
    for n, size in blocks:
        lay[n] = off
        off += size
    blob = bytearray(off)
    for n, s in strings:
        lay[n] = len(blob)
        blob += s.encode("ascii") + b"\0"
    struct.pack_into("<I", blob, lay["pw"], W)
    struct.pack_into("<I", blob, lay["ph"], H)
    struct.pack_into("<I", blob, lay["smode"], 3)
    va = BASE + p.alloc(bytes(blob))
    return {n: va + o for n, o in lay.items()}


def _code(p, g):
    I = IAT

    def build(va):
        a = Asm(va)

        # ---- tx: eax = floor((eax - ecx) * W / pw), or -1 left of/above the picture; clobbers ecx, edx
        #      (one scale for x and y: ph = pw * H / W)
        a.label("tx")
        a.sub_rr(EAX, ECX)
        a.test_rr(EAX, EAX); a.j("ge", "tx1"); a.mov_ri(EAX, -1); a.ret()
        a.label("tx1")
        a.imul_ri(EAX, EAX, W); a.cdq(); a.mov_rm(ECX, g["pw"]); a.idiv(ECX)
        a.ret()

        # ---- gx: eax = eax * pw / W (game -> client distance); clobbers ecx, edx
        a.label("gx")
        a.mov_rm(ECX, g["pw"]); a.imul_rr(EAX, ECX); a.cdq(); a.mov_ri(ECX, W); a.idiv(ECX)
        a.ret()

        # ---- zoom_update(cw, ch) stdcall: the biggest 4:3 picture that fits (pw x ph), centred
        a.label("zoom_update")
        a.enter()
        a.mov_mi(g["active"], 0)
        a.mov_rm(ECX, (EBP, 8)); a.mov_mr(g["cw"], ECX)
        a.mov_rm(EBX, (EBP, 12)); a.mov_mr(g["ch"], EBX)
        a.imul_ri(EAX, ECX, H); a.imul_ri(EDX, EBX, W)
        a.raw(0x3B, 0xC2)                     # cmp eax, edx: cw*H <= ch*W -> width-limited
        a.j("g", "zuh")
        a.mov_rr(ESI, ECX)                    # pw = cw, ph = cw*H/W
        a.imul_ri(EAX, ECX, H); a.cdq(); a.mov_ri(EDI, W); a.idiv(EDI); a.mov_rr(EDI, EAX)
        a.jmp("zu1")
        a.label("zuh")                        # pw = ch*W/H, ph = ch
        a.mov_rr(EDI, EBX)
        a.imul_ri(EAX, EBX, W); a.cdq(); a.mov_ri(ESI, H); a.idiv(ESI); a.mov_rr(ESI, EAX)
        a.label("zu1")
        a.cmp_ri(ESI, W); a.j("ge", "zu2"); a.mov_ri(ESI, W); a.mov_ri(EDI, H); a.label("zu2")
        a.mov_mr(g["pw"], ESI); a.mov_mr(g["ph"], EDI)
        a.mov_rr(EDX, ECX); a.sub_rr(EDX, ESI); a.sar1(EDX)
        a.test_rr(EDX, EDX); a.j("ge", "zu3"); a.xor_rr(EDX, EDX); a.label("zu3")
        a.mov_mr(g["ox"], EDX)
        a.mov_rr(EDX, EBX); a.sub_rr(EDX, EDI); a.sar1(EDX)
        a.test_rr(EDX, EDX); a.j("ge", "zu4"); a.xor_rr(EDX, EDX); a.label("zu4")
        a.mov_mr(g["oy"], EDX)
        # stretch mode: whole-number zoom -> COLORONCOLOR (3, crisp pixels); otherwise HALFTONE (4, filtered)
        a.mov_rr(EAX, ESI); a.cdq(); a.mov_ri(ECX, W); a.idiv(ECX)
        a.mov_mi(g["smode"], 3); a.test_rr(EDX, EDX); a.j("e", "zu6"); a.mov_mi(g["smode"], 4); a.label("zu6")
        a.mov_rm(EAX, g["ox"]); a.or_rm(EAX, g["oy"])
        a.cmp_ri(ESI, W); a.j("e", "zu5"); a.or_ri(EAX, 1); a.label("zu5")
        a.mov_mr(g["active"], EAX)
        a.call("movie_place")
        a.leave(8)

        # ---- movie_place: put the game's movie window (MCIWnd, child of the view) over the scaled picture. The
        #      game lets MCIWnd size itself to the 640x480 movie plus a 1-pixel border at the view's top left and
        #      does not set MCIWNDF_NOAUTOSIZEMOVIE, so resizing the window stretches the movie. Clobbers eax/ecx/edx.
        a.label("movie_place")
        a.cmp_mi(g["movie"], 0); a.j("e", "mp9")
        a.push_m(g["movie"]); a.call_m(I["IsWindow"]); a.test_rr(EAX, EAX); a.j("e", "mp0")
        a.push_m(g["movie"]); a.call_m(I["GetParent"]); a.cmp_rm(EAX, g["view"]); a.j("e", "mp1")  # handle reused?
        a.label("mp0")
        a.mov_mi(g["movie"], 0); a.ret()
        a.label("mp1")
        a.push_i(0x14)                                     # SWP_NOZORDER | SWP_NOACTIVATE
        a.cmp_mi(g["active"], 0); a.j("ne", "mp2")
        a.push_i(H + 2); a.push_i(W + 2); a.push_i(0); a.push_i(0)   # unscaled: where the game puts it
        a.jmp("mp3")
        a.label("mp2")
        a.mov_rm(EAX, g["ph"]); a.add_ri(EAX, 2); a.push(EAX)
        a.mov_rm(EAX, g["pw"]); a.add_ri(EAX, 2); a.push(EAX)
        a.mov_rm(EAX, g["oy"]); a.sub_ri(EAX, 1); a.push(EAX)       # border just outside the picture
        a.mov_rm(EAX, g["ox"]); a.sub_ri(EAX, 1); a.push(EAX)
        a.label("mp3")
        a.push_i(0); a.push_m(g["movie"]); a.call_m(I["SetWindowPos"])
        a.label("mp9")
        a.ret()

        # ---- mci_create: replaces the game's 'jmp [MCIWndCreateA]' thunk (cdecl, 4 args). Movies created in the
        #      view are remembered and placed over the picture.
        a.label("mci_create")
        for _ in range(4):
            a.push_m((ESP, 0x10))
        a.call_m(I["MCIWndCreateA"]); a.add_ri(ESP, 0x10)
        a.test_rr(EAX, EAX); a.j("e", "mc9")
        a.mov_rm(ECX, (ESP, 4)); a.cmp_rm(ECX, g["view"]); a.j("ne", "mc9")
        a.mov_mr(g["movie"], EAX); a.push(EAX); a.call("movie_place"); a.pop(EAX)
        a.label("mc9")
        a.ret()

        # ---- blit(hdc, x, y, w, h, obj, sx, sy) stdcall: replaces the library's mode-2 blit 0x4796C0
        a.label("blit")
        a.inc_m(g["blits"])                   # test counters: all blits / blits passed on unscaled
        a.cmp_mi((ESP, 0x10), W); a.j("ne", "b0"); a.cmp_mi((ESP, 0x14), H); a.j("ne", "b0")
        a.inc_m(g["frames"])                  # full-picture blits = frames shown (test counter)
        a.push_m((ESP, 4)); a.call_m(g["pWindowFromDC"]); a.mov_mr(g["lastWnd"], EAX)
        a.label("b0")
        a.cmp_mi(g["active"], 0); a.j("e", "borig")
        a.mov_rm(EAX, (ESP, 0x18)); a.cmp_mi((EAX, 0x470), 1); a.j("ne", "borig")
        a.push_m((ESP, 4)); a.call_m(g["pWindowFromDC"]); a.cmp_rm(EAX, g["view"]); a.j("ne", "borig")
        a.raw(0x53, 0x56, 0x57, 0x55)         # push ebx/esi/edi/ebp
        a.mov_rr(EBX, ESP)                    # [ebx+0x14..0x30] = hdc, x, y, w, h, obj, sx, sy
        a.push_m(g["smode"]); a.push_m((EBX, 0x14)); a.call_m(I["SetStretchBltMode"])
        a.push_i(0); a.push_i(0); a.push_i(0); a.push_m((EBX, 0x14)); a.call_m(g["pSetBrushOrgEx"])  # for HALFTONE
        # destination edges scaled separately so neighbouring partial blits meet without gaps
        a.mov_rm(EAX, (EBX, 0x18)); a.call("gx"); a.add_rm(EAX, g["ox"]); a.mov_rr(ESI, EAX)        # x0
        a.mov_rm(EAX, (EBX, 0x1C)); a.call("gx"); a.add_rm(EAX, g["oy"]); a.mov_rr(EDI, EAX)        # y0
        a.push_i(0xCC0020)
        a.push_m((EBX, 0x24)); a.push_m((EBX, 0x20)); a.push_m((EBX, 0x30)); a.push_m((EBX, 0x2C))
        a.mov_rm(EAX, (EBX, 0x28)); a.push_m((EAX, 0x44C))
        a.mov_rm(EAX, (EBX, 0x1C)); a.add_rm(EAX, (EBX, 0x24)); a.call("gx"); a.add_rm(EAX, g["oy"])
        a.sub_rr(EAX, EDI); a.push(EAX)                                                            # y1 - y0
        a.mov_rm(EAX, (EBX, 0x18)); a.add_rm(EAX, (EBX, 0x20)); a.call("gx"); a.add_rm(EAX, g["ox"])
        a.sub_rr(EAX, ESI); a.push(EAX)                                                            # x1 - x0
        a.push(EDI); a.push(ESI)
        a.push_m((EBX, 0x14))
        a.call_m(I["StretchBlt"])
        a.raw(0x5D, 0x5F, 0x5E, 0x5B)         # pop ebp/edi/esi/ebx
        a.ret(0x20)
        a.label("borig")
        a.inc_m(g["unscaled"])
        a.jmp(BLIT_MODE2)

        # ---- bars(hdc) stdcall: black around the picture
        a.label("bars")
        a.enter()
        a.mov_rm(EBX, (EBP, 8))
        a.mov_rm(ESI, g["pw"]); a.mov_rm(EDI, g["ph"])                         # esi = pic w, edi = pic h

        def patblt(x, y, w, h):               # each arg: callable that leaves the value in eax
            a.push_i(0x42)                    # BLACKNESS
            for f in (h, w, y, x):
                f(); a.push(EAX)
            a.push(EBX); a.call_m(I["PatBlt"])
        zero = lambda: a.xor_rr(EAX, EAX)
        cw = lambda: a.mov_rm(EAX, g["cw"])
        oy = lambda: a.mov_rm(EAX, g["oy"])
        ox = lambda: a.mov_rm(EAX, g["ox"])
        ph = lambda: a.mov_rr(EAX, EDI)
        def bot_y(): a.mov_rm(EAX, g["oy"]); a.add_rr(EAX, EDI)
        def bot_h(): a.mov_rm(EAX, g["ch"]); a.sub_rm(EAX, g["oy"]); a.sub_rr(EAX, EDI)
        def right_x(): a.mov_rm(EAX, g["ox"]); a.add_rr(EAX, ESI)
        def right_w(): a.mov_rm(EAX, g["cw"]); a.sub_rm(EAX, g["ox"]); a.sub_rr(EAX, ESI)
        patblt(zero, zero, cw, oy)
        patblt(zero, bot_y, cw, bot_h)
        patblt(zero, oy, ox, ph)
        patblt(right_x, oy, right_w, ph)
        a.leave(4)

        # ---- view_proc(hwnd, msg, wp, lp)
        a.label("view_proc")
        a.enter()
        a.mov_rm(EAX, (EBP, 12))
        a.cmp_ri(EAX, 5); a.j("ne", "v1")                                   # WM_SIZE
        a.movzx_w(EDX, (EBP, 0x16)); a.movzx_w(ECX, (EBP, 0x14)); a.push(EDX); a.push(ECX); a.call("zoom_update")
        a.push_i(1); a.push_i(0); a.push_m((EBP, 8)); a.call_m(I["InvalidateRect"])
        a.jmp("vpass")
        a.label("v1")
        a.cmp_ri(EAX, 0x14); a.j("ne", "v2")                                # WM_ERASEBKGND
        a.cmp_mi(g["active"], 0); a.j("e", "vpass")
        a.push_m((EBP, 0x10)); a.call("bars")
        a.mov_ri(EAX, 1); a.jmp("vret")
        a.label("v2")
        a.cmp_ri(EAX, 0x200); a.j("b", "vpass"); a.cmp_ri(EAX, 0x20D); a.j("a", "vpass")
        a.cmp_ri(EAX, 0x20A); a.j("e", "vpass")                             # wheel: screen coords
        a.cmp_mi(g["active"], 0); a.j("e", "vpass")
        a.movsx_w(EAX, (EBP, 0x14)); a.mov_rm(ECX, g["ox"]); a.call("tx"); a.mov_rr(ESI, EAX)
        a.movsx_w(EAX, (EBP, 0x16)); a.mov_rm(ECX, g["oy"]); a.call("tx"); a.mov_rr(EDI, EAX)
        a.cmp_ri(ESI, W); a.j("ae", "vout")                                 # unsigned: also < 0
        a.cmp_ri(EDI, H); a.j("ae", "vout")
        a.label("vin")
        a.mov_rr(EAX, EDI); a.shl_i(EAX, 16); a.movzx_rw(ESI, ESI); a.or_rr(EAX, ESI)
        a.mov_mr((EBP, 0x14), EAX); a.mov_mr(g["lastMouse"], EAX)            # (test aid: last mapped point)
        a.jmp("vpass")
        a.label("vout")                                                     # in the black bars
        a.call_m(I["GetCapture"]); a.cmp_rm(EAX, (EBP, 8)); a.j("e", "vin")
        a.xor_rr(EAX, EAX); a.jmp("vret")
        a.label("vpass")
        a.push_m((EBP, 0x14)); a.push_m((EBP, 0x10)); a.push_m((EBP, 12)); a.push_m((EBP, 8))
        a.push_m(g["oldView"]); a.call_m(I["CallWindowProcA"])
        a.label("vret")
        a.leave(0x10)

        # ---- view_edge(on) stdcall: the view's sunken WS_EX_CLIENTEDGE border (shown windowed, hidden full screen)
        a.label("view_edge")
        a.enter()
        a.mov_rm(EBX, g["view"])
        a.push_i(-20); a.push(EBX); a.call_m(I["GetWindowLongA"])
        a.and_ri(EAX, ~0x200); a.cmp_mi((EBP, 8), 0); a.j("e", "ve1"); a.or_ri(EAX, 0x200); a.label("ve1")
        a.push(EAX); a.push_i(-20); a.push(EBX); a.call_m(I["SetWindowLongA"])
        a.push_i(0x37)                                  # FRAMECHANGED|NOACTIVATE|NOZORDER|NOMOVE|NOSIZE
        for _ in range(5):
            a.push_i(0)
        a.push(EBX); a.call_m(I["SetWindowPos"])
        a.leave(4)

        # ---- fs_toggle(): borderless full screen on the frame's monitor <-> saved placement
        a.label("fs_toggle")
        a.raw(0x53)                                                         # push ebx
        a.mov_rm(EBX, g["frame"])
        a.cmp_mi(g["fs"], 0); a.j("ne", "fsleave")
        a.mov_mi(g["wp"], 44); a.push_i(g["wp"]); a.push(EBX); a.call_m(g["pGetWindowPlacement"])
        a.push_i(-16); a.push(EBX); a.call_m(I["GetWindowLongA"])
        a.mov_rr(ECX, EAX); a.and_ri(ECX, 0x01C40000); a.mov_mr(g["style"], ECX)   # remember only what we remove:
        a.and_ri(EAX, ~0x01C40000)                                          # WS_MAXIMIZE|WS_CAPTION|WS_THICKFRAME
        a.push(EAX); a.push_i(-16); a.push(EBX); a.call_m(I["SetWindowLongA"])
        a.push_i(0); a.call("view_edge")
        a.push_i(2); a.push(EBX); a.call_m(g["pMonitorFromWindow"])
        a.mov_mi(g["mi"], 40); a.push_i(g["mi"]); a.push(EAX); a.call_m(g["pGetMonitorInfoA"])
        a.push_i(0x74)                                  # SWP_FRAMECHANGED|SWP_SHOWWINDOW|SWP_NOACTIVATE|SWP_NOZORDER
        a.mov_rm(EAX, g["mi"] + 16); a.sub_rm(EAX, g["mi"] + 8); a.push(EAX)
        a.mov_rm(EAX, g["mi"] + 12); a.sub_rm(EAX, g["mi"] + 4); a.push(EAX)
        a.push_m(g["mi"] + 8); a.push_m(g["mi"] + 4); a.push_i(0); a.push(EBX); a.call_m(I["SetWindowPos"])
        a.mov_mi(g["fs"], 1)
        a.raw(0x5B); a.ret()
        a.label("fsleave")
        a.mov_mi(g["fs"], 0)
        a.push_i(-16); a.push(EBX); a.call_m(I["GetWindowLongA"]); a.or_rm(EAX, g["style"])  # (WS_DISABLED may
        a.push(EAX); a.push_i(-16); a.push(EBX); a.call_m(I["SetWindowLongA"])            # have changed meanwhile)
        a.push_i(0x27)                                                      # NOSIZE|NOMOVE|NOZORDER|FRAMECHANGED
        for _ in range(5):
            a.push_i(0)
        a.push(EBX); a.call_m(I["SetWindowPos"])
        a.push_i(1); a.call("view_edge")
        a.push_i(g["wp"]); a.push(EBX); a.call_m(g["pSetWindowPlacement"])
        a.raw(0x5B); a.ret()

        # ---- frame_proc(hwnd, msg, wp, lp)
        a.label("frame_proc")
        a.enter()
        a.mov_rm(EAX, (EBP, 12))
        a.cmp_ri(EAX, 0x24); a.j("ne", "f1")                                # WM_GETMINMAXINFO: min = original
        a.mov_rm(EAX, (EBP, 0x14))
        a.mov_rm(ECX, g["minW"]); a.mov_mr((EAX, 0x18), ECX)
        a.mov_rm(ECX, g["minH"]); a.mov_mr((EAX, 0x1C), ECX)
        a.xor_rr(EAX, EAX); a.jmp("fret")
        a.label("f1")
        a.cmp_ri(EAX, 0x111); a.j("ne", "f2")                               # WM_COMMAND
        a.movzx_w(ECX, (EBP, 0x10)); a.cmp_ri(ECX, ID_FULLSCREEN); a.j("ne", "fpass")
        a.call("fs_toggle"); a.xor_rr(EAX, EAX); a.jmp("fret")
        a.label("f2")
        a.cmp_ri(EAX, WM_APP_MODE); a.j("ne", "f3")                         # restore saved mode
        a.mov_rm(EAX, (EBP, 0x10))
        a.cmp_ri(EAX, 1); a.j("ne", "f2b")
        a.push_i(3); a.push_m((EBP, 8)); a.call_m(I["ShowWindow"]); a.jmp("f2z")   # SW_MAXIMIZE
        a.label("f2b")
        a.cmp_ri(EAX, 2); a.j("ne", "f2z"); a.cmp_mi(g["fs"], 0); a.j("ne", "f2z"); a.call("fs_toggle")
        a.label("f2z")
        a.xor_rr(EAX, EAX); a.jmp("fret")
        a.label("f3")
        a.cmp_ri(EAX, 2); a.j("ne", "fpass")                                # WM_DESTROY: remember mode
        a.mov_ri(EAX, 2); a.cmp_mi(g["fs"], 0); a.j("ne", "f3b")
        a.push_m((EBP, 8)); a.call_m(I["IsZoomed"]); a.test_rr(EAX, EAX); a.j("e", "f3b")
        a.mov_ri(EAX, 1)
        a.label("f3b")
        a.mov_mr(g["mode"], EAX)
        a.push_i(0); a.push_i(g["hkey"]); a.push_i(0); a.push_i(0x20006); a.push_i(0); a.push_i(0); a.push_i(0)
        a.push_i(g["s_key"]); a.push_i(0x80000001); a.call_m(I["RegCreateKeyExA"])
        a.test_rr(EAX, EAX); a.j("ne", "fpass")
        a.push_i(4); a.push_i(g["mode"]); a.push_i(4); a.push_i(0); a.push_i(g["s_val"]); a.push_m(g["hkey"])
        a.call_m(I["RegSetValueExA"])
        a.push_m(g["hkey"]); a.call_m(I["RegCloseKey"])
        a.label("fpass")
        a.push_m((EBP, 0x14)); a.push_m((EBP, 0x10)); a.push_m((EBP, 12)); a.push_m((EBP, 8))
        a.push_m(g["oldFrame"]); a.call_m(I["CallWindowProcA"])
        a.cmp_mi((EBP, 12), 0x117); a.j("ne", "fret")                       # WM_INITMENUPOPUP: after MFC
        a.mov_rr(ESI, EAX)
        a.push_i(0); a.push_i(ID_FULLSCREEN); a.push_m((EBP, 0x10)); a.call_m(I["EnableMenuItem"])
        a.mov_rm(EAX, g["fs"]); a.shl_i(EAX, 3)                             # MF_CHECKED = 8
        a.push(EAX); a.push_i(ID_FULLSCREEN); a.push_m((EBP, 0x10)); a.call_m(I["CheckMenuItem"])
        a.mov_rr(EAX, ESI)
        a.label("fret")
        a.leave(0x10)

        # ---- hook_proc(code, wp, lp): WH_GETMESSAGE on the UI thread: Alt+Enter / F11 toggle, Esc leaves
        a.label("hook_proc")
        a.enter()
        a.cmp_mi((EBP, 8), 0); a.j("l", "hnext")
        a.cmp_mi((EBP, 12), 1); a.j("ne", "hnext")                          # PM_REMOVE only
        a.mov_rm(ESI, (EBP, 0x10))
        a.mov_rm(EAX, (ESI, 4)); a.mov_rm(ECX, (ESI, 8))
        a.cmp_ri(EAX, 0x104); a.j("ne", "h1")                               # WM_SYSKEYDOWN
        a.cmp_ri(ECX, 0x0D); a.j("ne", "hnext"); a.jmp("hgo")               # Alt+Enter
        a.label("h1")
        a.cmp_ri(EAX, 0x100); a.j("ne", "hnext")                            # WM_KEYDOWN
        a.cmp_ri(ECX, 0x7A); a.j("e", "hgo")                                # F11
        a.cmp_ri(ECX, 0x1B); a.j("ne", "hnext")                             # Esc: only in full screen
        a.cmp_mi(g["fs"], 0); a.j("e", "hnext")
        a.label("hgo")
        a.push_i(-16); a.push_m(g["frame"]); a.call_m(I["GetWindowLongA"])
        a.test_ri(EAX, 0x08000000); a.j("ne", "hnext")                      # frame disabled: a modal dialog
        a.test_mi((ESI, 12), 0x40000000); a.j("ne", "heat")                 # auto-repeat
        a.call("fs_toggle")
        a.label("heat")
        a.mov_mi((ESI, 4), 0)                                               # -> WM_NULL
        a.label("hnext")
        a.push_m((EBP, 0x10)); a.push_m((EBP, 12)); a.push_m((EBP, 8)); a.push_m(g["hook"])
        a.call_m(I["CallNextHookEx"])
        a.leave(12)

        # ---- IAT hooks (only the view is changed)
        a.label("my_s2c")                                                   # ScreenToClient
        a.push_m((ESP, 8)); a.push_m((ESP, 8)); a.call_m(g["realS2C"])
        a.push(EAX)
        a.mov_rm(EAX, (ESP, 8)); a.cmp_rm(EAX, g["view"]); a.j("ne", "s2cr")
        a.cmp_mi(g["active"], 0); a.j("e", "s2cr")
        a.push(ESI); a.mov_rm(ESI, (ESP, 0x10))
        a.mov_rm(EAX, (ESI, 0)); a.mov_rm(ECX, g["ox"]); a.call("tx"); a.mov_mr((ESI, 0), EAX)
        a.mov_rm(EAX, (ESI, 4)); a.mov_rm(ECX, g["oy"]); a.call("tx"); a.mov_mr((ESI, 4), EAX)
        a.pop(ESI)
        a.label("s2cr")
        a.pop(EAX); a.ret(8)

        a.label("my_c2s")                                                   # ClientToScreen
        a.mov_rm(EAX, (ESP, 4)); a.cmp_rm(EAX, g["view"]); a.j("ne", "c2sr")
        a.cmp_mi(g["active"], 0); a.j("e", "c2sr")
        a.mov_rm(ECX, (ESP, 8))
        a.push(ESI); a.mov_rr(ESI, ECX)
        a.mov_rm(EAX, (ESI, 0)); a.call("gx"); a.add_rm(EAX, g["ox"]); a.mov_mr((ESI, 0), EAX)
        a.mov_rm(EAX, (ESI, 4)); a.call("gx"); a.add_rm(EAX, g["oy"]); a.mov_mr((ESI, 4), EAX)
        a.pop(ESI)
        a.label("c2sr")
        a.jmp_m(g["realC2S"])

        a.label("my_gcr")                                                   # GetClientRect: view = 640x480
        a.mov_rm(EAX, (ESP, 4)); a.cmp_rm(EAX, g["view"]); a.j("ne", "gcrr")
        a.cmp_mi(g["active"], 0); a.j("e", "gcrr")
        a.mov_rm(ECX, (ESP, 8))
        a.mov_mi((ECX, 0), 0); a.mov_mi((ECX, 4), 0); a.mov_mi((ECX, 8), W); a.mov_mi((ECX, 12), H)
        a.mov_ri(EAX, 1); a.ret(8)
        a.label("gcrr")
        a.jmp_m(g["realGCR"])

        # ---- normal_rect(hwnd, lprc): replaces GetWindowRect when the frame saves WinPosX/Y. A normal window: the
        #      real GetWindowRect. Full screen, maximized or minimized: rcNormalPosition, which is relative to the
        #      work area, moved to screen coordinates (they differ when the taskbar is at the top or left).
        a.label("normal_rect")
        a.raw(0x56, 0x57)                                                   # push esi, edi
        a.mov_ri(ESI, g["wp"] + 28)
        a.cmp_mi(g["fs"], 0); a.j("ne", "nrc")
        a.mov_mi(g["wp2"], 44); a.push_i(g["wp2"]); a.push_m((ESP, 0x10)); a.call_m(g["pGetWindowPlacement"])
        a.mov_ri(ESI, g["wp2"] + 28)
        a.cmp_mi(g["wp2"] + 8, 1); a.j("ne", "nrc")                         # showCmd: SW_SHOWNORMAL
        a.push_m((ESP, 0x10)); a.push_m((ESP, 0x10)); a.call_m(I["GetWindowRect"])
        a.raw(0x5F, 0x5E); a.ret(8)
        a.label("nrc")
        a.mov_rm(EDI, (ESP, 0x10)); a.movsd(); a.movsd(); a.movsd(); a.movsd()
        a.push_i(2); a.push_m((ESP, 0x10)); a.call_m(g["pMonitorFromWindow"])
        a.mov_mi(g["mi"], 40); a.push_i(g["mi"]); a.push(EAX); a.call_m(g["pGetMonitorInfoA"])
        a.test_rr(EAX, EAX); a.j("e", "nrd")
        for k in (0, 4):                                                    # rcWork - rcMonitor: x, then y
            a.mov_rm(EAX, g["mi"] + 20 + k); a.sub_rm(EAX, g["mi"] + 4 + k)
            a.add_mr((EDI, k - 16), EAX); a.add_mr((EDI, k - 8), EAX)
        a.label("nrd")
        a.raw(0x5F, 0x5E); a.mov_ri(EAX, 1); a.ret(8)

        # ---- init(CMainFrame*) stdcall, called at the end of CMainFrame::OnCreate
        a.label("init")
        a.enter()
        a.mov_rm(EAX, (EBP, 8)); a.mov_rm(EAX, (EAX, 0x1C)); a.mov_mr(g["frame"], EAX)
        for dll, names in DYNAMIC:
            a.push_i(g["s_" + dll]); a.call_m(I["GetModuleHandleA"]); a.mov_rr(EBX, EAX)
            for n in names:
                a.push_i(g["s_" + n]); a.push(EBX); a.call_m(I["GetProcAddress"]); a.mov_mr(g["p" + n], EAX)
        if TIMING:
            a.mov_rm(EAX, g["ptimeBeginPeriod"]); a.test_rr(EAX, EAX); a.j("e", "i1")
            a.push_i(1); a.call_m(g["ptimeBeginPeriod"])
            a.label("i1")
        for n in ("pWindowFromDC", "pGetWindowPlacement", "pSetWindowPlacement", "pMonitorFromWindow",
                  "pGetMonitorInfoA", "pSetBrushOrgEx"):
            a.cmp_mi(g[n], 0); a.j("e", "iend")
        a.push_i(g["wp2"]); a.push_m(g["frame"]); a.call_m(I["GetWindowRect"])   # original window size = minimum
        a.mov_rm(EAX, g["wp2"] + 8); a.sub_rm(EAX, g["wp2"]); a.mov_mr(g["minW"], EAX)
        a.mov_rm(EAX, g["wp2"] + 12); a.sub_rm(EAX, g["wp2"] + 4); a.mov_mr(g["minH"], EAX)
        a.push_i(0xE900); a.push_m(g["frame"]); a.call_m(I["GetDlgItem"])     # AFX_IDW_PANE_FIRST = the view
        a.mov_mr(g["view"], EAX); a.test_rr(EAX, EAX); a.j("e", "iend")
        for real, iat, mine in (("realGCR", "GetClientRect", "my_gcr"), ("realS2C", "ScreenToClient", "my_s2c"),
                                ("realC2S", "ClientToScreen", "my_c2s")):
            a.mov_rm(EAX, I[iat]); a.mov_mr(g[real], EAX)
            a.mov_ri(EAX, 0); a.fix.append((len(a.b) - 4, ("abs", mine)))
            a.mov_mr(I[iat], EAX)
        a.mov_ri(EAX, 0); a.fix.append((len(a.b) - 4, ("abs", "view_proc")))
        a.push(EAX); a.push_i(-4); a.push_m(g["view"]); a.call_m(I["SetWindowLongA"]); a.mov_mr(g["oldView"], EAX)
        a.mov_ri(EAX, 0); a.fix.append((len(a.b) - 4, ("abs", "frame_proc")))
        a.push(EAX); a.push_i(-4); a.push_m(g["frame"]); a.call_m(I["SetWindowLongA"]); a.mov_mr(g["oldFrame"], EAX)
        a.call_m(I["GetCurrentThreadId"])
        a.push(EAX); a.push_i(0)
        a.mov_ri(EAX, 0); a.fix.append((len(a.b) - 4, ("abs", "hook_proc")))
        a.push(EAX); a.push_i(3); a.call_m(I["SetWindowsHookExA"]); a.mov_mr(g["hook"], EAX)   # WH_GETMESSAGE
        # saved display mode -> posted to the frame (handled once the window is shown)
        a.push_i(g["hkey"]); a.push_i(0x20019); a.push_i(0); a.push_i(g["s_key"]); a.push_i(0x80000001)
        a.call_m(I["RegOpenKeyExA"]); a.test_rr(EAX, EAX); a.j("ne", "iend")
        a.mov_mi(g["size"], 4); a.mov_mi(g["mode"], 0)
        a.push_i(g["size"]); a.push_i(g["mode"]); a.push_i(0); a.push_i(0); a.push_i(g["s_val"]); a.push_m(g["hkey"])
        a.call_m(I["RegQueryValueExA"])
        a.push_m(g["hkey"]); a.call_m(I["RegCloseKey"])
        a.mov_rm(EAX, g["mode"]); a.cmp_ri(EAX, 1); a.j("e", "ipost"); a.cmp_ri(EAX, 2); a.j("ne", "iend")
        a.label("ipost")
        a.push_i(0); a.push(EAX); a.push_i(WM_APP_MODE); a.push_m(g["frame"]); a.call_m(I["PostMessageA"])
        a.label("iend")
        a.leave(4)

        # resolve: rel32 fixups use names, absolute fixups use ("abs", name)
        rel = [(at, n) for at, n in a.fix if isinstance(n, str)]
        ab = [(at, n[1]) for at, n in a.fix if not isinstance(n, str)]
        a.fix = rel
        out = bytearray(a.finish())
        for at, n in ab:
            struct.pack_into("<I", out, at, a.labels[n])
        build.labels = a.labels
        return bytes(out)

    p.alloc_code(build)
    return build.labels


def _expect(p, va, want: bytes, what):
    o = p.off(va - BASE)
    got = bytes(p.b[o:o + len(want)])
    assert got == want, f"display: unexpected bytes at {va:X} ({what}): {got.hex()}"
    return o


def _read_res(p, ds):
    """Current bytes of a resource (build.py may already have moved it into our section)."""
    fo = ds.get_file_offset()
    rva, size = struct.unpack_from("<II", p.b, fo)
    if rva >= p.sect_rva:
        return bytes(p.extra[rva - p.sect_rva:rva - p.sect_rva + size])
    return bytes(p.b[p.off(rva):p.off(rva) + size])


def _patch_menu(p, log):
    import resfmt
    for t in p.pe.DIRECTORY_ENTRY_RESOURCE.entries:
        if t.id != 4:
            continue
        for e in t.directory.entries:
            if e.id != 128:
                continue
            for lang in e.directory.entries:
                ds = lang.data.struct
                m = resfmt.parse_menu(_read_res(p, ds))
                opts = m["items"][2]
                assert opts.flags & resfmt.MF_POPUP and [c.id for c in opts.children] == [0x8012, 0x8013], \
                    "display: Options menu changed"
                last = opts.children[-1]
                last.flags &= ~resfmt.MF_END
                opts.children += [resfmt.MenuItem(0, 0, ""),
                                  resfmt.MenuItem(resfmt.MF_END, ID_FULLSCREEN, MENU_TEXT)]
                new = resfmt.build_menu(m)
                rva = p.alloc(new)
                struct.pack_into("<II", p.b, ds.get_file_offset(), rva, len(new))
                log.append("display: Options menu + Full Screen")


def patch_display(p, log):
    locate(p)
    # 1. frame style: + WS_THICKFRAME | WS_MAXIMIZEBOX
    o = _expect(p, PRECREATE_STYLE, struct.pack("<I", 0x00CA8000), "PreCreateWindow style")
    struct.pack_into("<I", p.b, o, 0x00CF8000)

    g = _data(p)
    labels = _code(p, g)

    # 2. pointer for normal_rect (keep the original call [mem] form)
    _set_global(p, g["pNormalRect"], labels["normal_rect"])
    o = _expect(p, SAVE_POS_CALL, b"\xFF\x15" + struct.pack("<I", IAT["GetWindowRect"]), "save-position call")
    struct.pack_into("<I", p.b, o + 2, g["pNormalRect"])

    # 3. init call in the hole left by the caption-painter patch: push esi; call init
    o = _expect(p, ONCREATE_HOLE, b"\x90" * 17, "OnCreate hole (patch_caption_painter must run first)")
    p.b[o:o + 6] = b"\x56\xE8" + struct.pack("<i", labels["init"] - (ONCREATE_HOLE + 6))

    # 4. library mode-2 blit -> our scaling wrapper
    o = _expect(p, BLIT_MODE2_IMM, struct.pack("<I", BLIT_MODE2), "mode-2 blit")
    struct.pack_into("<I", p.b, o, labels["blit"])

    # 5. frame limiter: GetTickCount (15.6 ms steps) -> timeGetTime (1 ms with timeBeginPeriod(1))
    for at in TICK_CALLS if TIMING else ():
        o = _expect(p, at, b"\xFF\x15" + struct.pack("<I", IAT["GetTickCount"]), "limiter GetTickCount")
        struct.pack_into("<I", p.b, o + 2, IAT["timeGetTime"])

    # 6. init hooks ScreenToClient/ClientToScreen/GetCursorPos... by writing their IAT slots. Bistro 1's IAT is in a
    #    writable .idata; this EXE's is in .rdata (read-only): mark that section writable (IMAGE_SCN_MEM_WRITE).
    rva = IAT["ScreenToClient"] - BASE
    sec = next(x for x in p.pe.sections if x.VirtualAddress <= rva < x.VirtualAddress + x.Misc_VirtualSize)
    ho = sec.get_file_offset() + 36
    struct.pack_into("<I", p.b, ho, struct.unpack_from("<I", p.b, ho)[0] | 0x80000000)

    # 7. movies: the game's MCIWndCreateA thunk -> mci_create
    th = find(p, "ff25" + struct.pack("<I", IAT["MCIWndCreateA"]).hex())
    o = p.off(th - BASE)
    p.b[o:o + 6] = bytes([0xE9]) + struct.pack("<i", labels["mci_create"] - (th + 5)) + bytes([0x90])

    _patch_menu(p, log)
    log.append(f"display: movie thunk 0x{th:X}; IAT section {sec.Name.rstrip(bytes(1)).decode()} made writable; style 0x{PRECREATE_STYLE:X}, init 0x{ONCREATE_HOLE:X}, save-pos 0x{SAVE_POS_CALL:X}, "
               f"blit 0x{BLIT_MODE2_IMM:X}, ticks {', '.join(hex(t) for t in TICK_CALLS)}; frame counter at "
               f"{g['frames']:X}, picture width at {g['pw']:X}, last mouse at {g['lastMouse']:X}, view at {g['view']:X}, "
               f"blit window at {g['lastWnd']:X}, blits/unscaled at {g['blits']:X}/{g['unscaled']:X}")


def _set_global(p, va, value):
    rva = va - BASE - p.sect_rva
    struct.pack_into("<I", p.extra, rva, value)
