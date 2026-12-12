"""Challenge Taiwan: floating status panel and Restaurant Data chart fixes (ports of Bistro 1's tools/b1/build.py
patch_floating_frame, patch_panel_title and patch_charts). Every site is found by a byte pattern that must match
exactly once (v1.0 and v1.05). VERIFIED by disassembly of v1.05 on 2026-12-08; v1.05 addresses in brackets.

floating_frame: MFC CMiniDockFrameWnd::Create [0x495DE6] picks the style 0x80C83B00 / 0x80C83300 (mov eax, imm)
  with WS_SYSMENU, so Windows 10/11 draw a close button on the floating status panel; closing it loses the panel
  (the game has no View menu). 1. clear WS_SYSMENU (0x00080000) in both constants. 2. Create() then calls
  GetSystemMenu(m_hWnd, FALSE) [0x495E5F], CMenu::FromHandle and DeleteMenu (via edi) on the result unchecked
  (NULL now: crash). Replace the call [GetSystemMenu] with 'add esp,8 / jmp' to the CString set-up after the four
  DeleteMenu calls [0x495EA3], and make the 'Hide' item block's je [0x495EBE] a jmp. ebx/edi set in the skipped part
  are not used afterwards (edi is reloaded at [0x495F00]/[0x495F24], ebx only feeds the skipped DeleteMenu calls).
  The game's own code after floating the bar [0x455D81] also asks for the mini frame's system menu but tests the
  CMenu* for NULL.
panel_title: the floating status panel's caption is empty. Right after CFrameWnd::FloatControlBar [call at 0x455D55]
  the game does 'mov edx,[esi+0xD8]' (bar hwnd) [0x455D5A]: detour through a cave that sets the dock bar's and the
  mini frame's window text to 'Status' (GetParent(bar), GetParent(dock)), then runs the replaced instruction.
  eax/ecx are dead there (reloaded right after), edx gets its value from the replaced instruction.
charts: Restaurant Data bar charts (paint [0x408440]; SetParams calls: Today [0x4243C6], This Month [0x424B61]):
  Today bar width push 6 -> 7 [0x4243CF] (11 px per hour); legend 'add eax,-0x50' -> -0x70 [0x408498] (112 px
  from the right, as Bistro 1); axis labels CreatePointFont(70) -> 60 [0x408669]; axis label box centre-5..+5 ->
  centre-7..+7: 'lea eax,[eax+ebp-5]' -> -7 [0x4086C4] and 'add eax,0xA' -> 0xE [0x4086CE].
"""
import struct

from display import find, BASE

STATUS = b"Status\0"


def _imp(p):
    return {i.name.decode(): i.address for e in p.pe.DIRECTORY_ENTRY_IMPORT for i in e.imports if i.name}


def _put(p, va, old, new, what):
    o = p.off(va - BASE)
    assert bytes(p.b[o:o + len(old)]) == old, f"{what}: unexpected bytes at {va:X}: {bytes(p.b[o:o + len(old)]).hex()}"
    p.b[o:o + len(new)] = new


def floating_frame(p, log):
    imp = _imp(p)
    h = bytes.fromhex
    st = find(p, "b8003bc880 f6c304 897df0 c787b000000001000000 7405 b80033c880")
    _put(p, st + 1, struct.pack("<I", 0x80C83B00), struct.pack("<I", 0x80C83B00 & ~0x00080000), "floating frame style 1")
    _put(p, st + 24, struct.pack("<I", 0x80C83300), struct.pack("<I", 0x80C83300 & ~0x00080000), "floating frame style 2")
    gsm = find(p, "ff15???????? 50 e8???????? 8b3d???????? 8bd8 6a00 6800f00000 ff7304 ffd7")
    o = p.off(gsm - BASE)
    assert struct.unpack_from("<I", p.b, o + 2)[0] == imp["GetSystemMenu"], "floating frame: not GetSystemMenu"
    after = find(p, "a1???????? 89450c 8365fc00 6811f00000 8d4d0c e8???????? 85c0 741f")
    assert 0 < after - gsm < 0x80
    p.b[o:o + 6] = h("83c408") + b"\xEB" + bytes([after - (gsm + 5)]) + b"\x90"
    _put(p, after + 27, h("741f"), h("eb1f"), "floating frame: Hide block")
    log.append(f"floating frame: no close button (styles 0x{st:X}, system menu skipped 0x{gsm:X})")


def panel_title(p, log):
    imp = _imp(p)
    at = find(p, "8b96d8000000 8b1d???????? 52 ffd3 50 e8")
    o = p.off(at - BASE)
    assert struct.unpack_from("<I", p.b, o + 8)[0] == imp["GetParent"], "panel title: not GetParent"
    back = at + 6
    gp, sw = struct.pack("<I", imp["GetParent"]), struct.pack("<I", imp["SetWindowTextA"])
    title = struct.pack("<I", BASE + p.alloc(STATUS))
    h = bytes.fromhex

    def cave(va):
        c = h("ffb6d8000000") + h("ff15") + gp                                # GetParent(bar) -> dock
        c += h("50") + h("68") + title + h("50") + h("ff15") + sw + h("58")   # SetWindowTextA(dock, title)
        c += h("50") + h("ff15") + gp                                         # GetParent(dock) -> mini frame
        c += h("68") + title + h("50") + h("ff15") + sw                       # SetWindowTextA(frame, title)
        c += h("8b96d8000000")                                                # the replaced instruction
        c += h("e9") + struct.pack("<i", back - (va + len(c) + 5))
        return c
    va = p.alloc_code(cave)
    p.b[o:o + 6] = h("e9") + struct.pack("<i", va - (at + 5)) + h("90")
    log.append(f"status panel title: Status (0x{at:X})")


def charts(p, log):
    h = bytes.fromhex
    today = find(p, "6a01 6a04 6800002440 6a00 6a06 6a05 8d8e00010000")
    _put(p, today + 11, h("6a06"), h("6a07"), "Today chart bar width")
    leg = find(p, "8b442438 c744245002000000 83c0b0 c74424580a000000")
    _put(p, leg + 12, h("83c0b0"), h("83c090"), "chart legend")
    font = find(p, "53 51 6a46 8d4c2434 e8")
    _put(p, font + 2, h("6a46"), h("6a3c"), "chart axis font")
    box = find(p, "d1f8 894c2450 83c10a 8d4428fb 8b16 8944244c 83c00a")
    _put(p, box + 9, h("8d4428fb"), h("8d4428f9"), "chart axis box 1/2")
    _put(p, box + 19, h("83c00a"), h("83c00e"), "chart axis box 2/2")
    log.append(f"charts: Today bar 7 px (0x{today:X}), legend 112 px (0x{leg:X}), axis 6 pt (0x{font:X}), "
               f"axis box 14 px (0x{box:X})")


def patch(p, log):
    floating_frame(p, log)
    panel_title(p, log)
    charts(p, log)
