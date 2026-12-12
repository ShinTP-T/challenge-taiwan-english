# Third-party code

| File | Origin | Licence |
|---|---|---|
| `installer/Indeo3.cs` | C# port of FFmpeg `libavcodec/indeo3.c` + `indeo3data.h` (Intel Indeo 3 decoder, (c) 2009-2011 Maxim Poliakovski) | LGPL-2.1-or-later |
| `installer/Indeo5.cs` | C# port of FFmpeg **n7.1** `libavcodec/indeo5.c`, `indeo5data.h`, `ivi.c`, `ivi.h`, `ivi_dsp.c` (Indeo 5 decoder and the shared Indeo 4/5 code, (c) 2009 Maxim Poliakovski) and `ff_zigzag_direct` from `mathtables.c` | LGPL-2.1-or-later |

The two decoder ports are kept as separate source files, each with its LGPL notice in the header.
Anyone may replace or modify them and rebuild the installer with the stock .NET Framework 4 `csc.exe`
(`python -I installer/build_setup.py <patch.json> <out.exe>`; `tools/tw/release.py` writes patch.json to
`build/release-<version>/patch.json`). All other files under `installer/`
are original project code.

FFmpeg itself was used only as a reference during development; it is not part of the release.
