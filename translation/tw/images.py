"""English recipes for Challenge Taiwan pictures with Chinese lettering (applied by tools/tw/images.py).

English only: boxes, text, fonts and colours. The pictures themselves come from the player's game folder at build
time. Parsed with ast.literal_eval (never executed): only NAME = literal assignments. Op and style reference: the
header of tools/b1/images.py. Additions for this game (tools/tw/images.py):
selections {"notnear": [rgb, ...]} and {"between": [rgb, ...], "r": n}, the ops ("tile", box, sel, [[dx, dy], [dx, dy]]) and
("face", polygon[, rgb]),
and "ops": "NAME" to share one list of ops between identical files.

Coordinates are pixels in the frame, x0, y0, x1, y1 (x1/y1 exclusive), top-left origin. Each record carries "sha1"
(first 12 hex of the original file): a different source is an error instead of a misplaced label.

Part 1: Bistro 1's recipes, reused unchanged for the files this game ships byte-identical (leftover Tokyo pictures).
Part 2: this game's own pictures.
"""

STYLES = {
    # floor plans (R_PVxx frame 1): notes like the original's small type, crisp
    "plan": {"font": "Tahoma", "px": 11, "color": (16, 16, 16), "align": "l", "valign": "t", "lh": 12},
    # title screen LOGO.DAR: red block capitals like the original katakana (and its "THE"), crisp edges
    "logo_big": {"font": "Impact", "px": 205, "width": 58, "spacing": 6, "ss": 4, "threshold": 0.5,
                 "outline": [(206, 0, 49), 1],
                 "color": (206, 0, 49), "chars": [[3, 0], [-2, 4], [2, -2], [-3, 3], [2, 0], [-2, 2]]},
    "logo_sub": {"font": "Tahoma", "px": 24, "bold": True, "ss": 4, "threshold": 0.5,
                 "color": (255, 231, 214)},
    # event pictures (85x65)
    "land_sign": {"font": "Arial Black", "px": 20, "width": 5,
                  "color": (156, 0, 49)},
    "rank": {"font": "Small Fonts", "px": 8, "color": (49, 49, 49), "align": "l", "valign": "t"},
    "rank_us": {"base": "rank", "color": (255, 49, 49)},
    "letter": {"font": "Times New Roman", "px": 11, "width": 4, "bold": True, "ss": 4, "angle": 12, "lh": 14,
               "color": (0, 0, 0)},
    "rival_sign": {"font": "Arial", "px": 8, "bold": True, "ss": 4, "threshold": 0.5, "angle": -52,
                   "color": (191, 0, 0)},
    "plan_room": {"font": "Tahoma", "px": 11, "bold": True, "spacing": 2, "color": (0, 0, 0)},
    # magazine covers (80x100): Arial Black titles, Trebuchet MS Bold headlines, Small Fonts blurbs
    "mag_big": {"font": "Arial Black", "px": 14, "outline": [(0, 0, 0), 1],
                "fit": True, "min_px": 9},
    "mag_head": {"font": "Trebuchet MS", "px": 10, "bold": True, "fit": True, "min_px": 9},
    "mag_tiny": {"font": "Small Fonts", "px": 8, "align": "l", "valign": "t", "lh": 7},
    # town scenery (shop lots, overlays, property photos)
    "bill": {"font": "Arial Black", "px": 19, "lh": 22, "valign": "t", "outline": [(255, 255, 255), 2],
             "shadow": [2, 2, (66, 66, 66)]},
    "dir": {"font": "Arial", "px": 9, "bold": True, "angle": 90, "fit": True, "min_px": 7},
    # ---- Challenge Taiwan
    "tw_logo_big": {"font": "Georgia", "px": 96, "fit": True, "min_px": 40, "bold": True, "ss": 4, "threshold": 0.5, "spacing": 4,
                    "color": [(255, 255, 156), (156, 156, 49)], "outline": [(34, 9, 0), 2]},
    "tw_logo_small": {"font": "Georgia", "px": 40, "bold": True, "ss": 4, "threshold": 0.5, "spacing": 8,
                      "color": [(255, 255, 156), (156, 156, 49)], "outline": [(34, 9, 0), 2]},
    "tw_logo_sub": {"font": "Arial Black", "px": 30, "ss": 4, "threshold": 0.5, "color": (0, 0, 0),
                    "outline": [(255, 255, 255), 3]},
    "tw_land": {"font": "Arial Black", "px": 11, "lh": 10, "color": (206, 0, 49)},
    "tw_title": {"font": "Arial Black", "px": 11, "lh": 11, "outline": [(0, 0, 0), 1], "fit": True, "min_px": 7},
    "tw_head": {"font": "Trebuchet MS", "px": 10, "bold": True, "fit": True, "min_px": 7},
    "tw_tiny": {"font": "Small Fonts", "px": 8, "lh": 7, "fit": True, "min_px": 6},
    "tw_label": {"font": "Small Fonts", "px": 8, "bold": True, "color": (49, 49, 49), "fit": True, "min_px": 6},
    "tw_vsign": {"font": "Arial", "px": 10, "bold": True, "angle": 90, "fit": True, "min_px": 6},
    "tw_wall": {"font": "Arial Black", "px": 12, "ss": 4, "threshold": 0.5, "fit": True, "min_px": 7},
    "tw_carve": {"font": "Times New Roman", "px": 16, "bold": True, "ss": 4, "threshold": 0.5,
                 "color": (156, 49, 49), "fit": True, "min_px": 8},
}


# title screen ops, shared by LOGO.DAR and Info/Image/logo.DAR (same file)
TW_LOGO_OPS = [
    # the brown sign: everything that is not its own field colours is the lettering; regrow the field
    ("heal", (176, 150, 448, 312), {"notnear": [(99, 49, 33), (109, 48, 0), (42, 18, 0), (68, 19, 0), (34, 9, 0),
                                                (156, 99, 49), (156, 99, 0), (156, 49, 0), (156, 49, 49)],
                                    "tol": 6, "grow": 1, "noise": 10,
                                    "poly": [[176, 200], [244, 200], [244, 150], [388, 150], [388, 200],
                                             [448, 200], [448, 311], [176, 311]]}),
    ("text", (240, 150, 380, 202), "THE", "tw_logo_small"),
    ("text", (172, 198, 452, 306), "BISTRO", "tw_logo_big"),
    ("heal", (124, 340, 471, 392)),
    # the subtitle's right swoosh runs onto the white apron: remove only its dark stroke there
    ("heal", (471, 344, 502, 380), {"near": [(0, 0, 0), (49, 49, 49), (66, 66, 66), (99, 99, 99)], "tol": 40,
                                    "grow": 1}),
    # the small sign printed on the apron
    ("heal", (513, 198, 561, 226), {"notnear": [(239, 239, 239), (255, 255, 255), (255, 251, 240)], "tol": 6,
                                    "noise": 4}),
    ("text", (512, 198, 562, 226), "THE BISTRO", {"font": "Arial Black", "px": 9, "ss": 4, "threshold": 0.5,
                                                 "color": (165, 156, 156), "fit": True, "min_px": 7}),
    ("text", (110, 340, 498, 392), "~ Challenge Taiwan ~", "tw_logo_sub"),
]

IMAGES = [
    # ================================================================ part 1: from Bistro 1
    # ---------------------------------------------------------------- magazine covers (80x100)
    # Titles follow the magazine names in translation/b1/scripts_names.tsv. Blurbs too small to read in the
    # original are replaced by short generic English headlines.
    {"file": "Info/Image/AKIB_MG.DAR", "sha1": "4e2a9ba9a215", "group": "covers", "ops": [
        ("heal", (1, 1, 79, 29)),
        ("text", (3, 1, 40, 9), "MY", {"base": "mag_big", "px": 9, "align": "l", "color": (255, 206, 0)}),
        ("text", (1, 9, 79, 29), "AKIHABARA", {"base": "mag_big", "px": 16, "color": (255, 206, 0)}),
        ("heal", (1, 82, 79, 98)),
        ("text", (1, 82, 79, 98), "LUNCH IS HERE!", {"base": "mag_head", "color": (255, 0, 0),
                                                      "outline": [(0, 0, 0), 1]})]},
    {"file": "Info/Image/AOYA_MG.DAR", "sha1": "cce5166339c3", "group": "covers", "ops": [
        ("heal", (3, 7, 78, 22)),
        ("text", (2, 7, 78, 22), "AOYAMA LIFE", {"base": "mag_head", "px": 11, "spacing": 1,
                                                 "color": (255, 206, 0)}),
        ("heal", (3, 25, 44, 40)),
        ("text", (4, 26, 44, 40), "Adult cafes", {"base": "mag_tiny", "color": (255, 255, 255)})]},
    {"file": "Info/Image/ASAK_MG.DAR", "sha1": "79e902178445", "group": "covers", "ops": [
        ("heal", (4, 1, 24, 79)),
        ("text", (2, 2, 15, 79), "ASAKUSA", {"base": "mag_big", "px": 13, "angle": 90, "outline": None,
                                             "color": (255, 0, 128)}),
        ("text", (15, 2, 26, 79), "INFO BOOK", {"base": "mag_head", "px": 10, "angle": 90, "color": (255, 0, 128)}),
        ("heal", (41, 35, 70, 46)),
        ("text", (40, 35, 71, 46), "SOBA", {"base": "mag_head", "color": (0, 0, 0)})]},
    {"file": "Info/Image/EBIS_MG.DAR", "sha1": "f41b39defd7d", "group": "covers", "ops": [
        ("heal", (18, 12, 62, 27)),
        ("text", (12, 12, 68, 27), "EBISU", {"font": "Georgia", "px": 16, "bold": True, "ss": 4, "threshold": 0.5,
                                             "color": (66, 33, 0)}),
        ("heal", (8, 54, 62, 68)),
        ("text", (9, 54, 72, 68), "Lunch spots\nby the station", {"base": "mag_tiny", "color": (66, 33, 0)}),
        ("heal", (25, 83, 35, 96)),
        ("heal", (50, 83, 60, 96)),
        ("text", (20, 86, 35, 95), "No.", {"base": "mag_tiny", "align": "r", "valign": "b", "color": (66, 33, 0)})]},
    {"file": "Info/Image/GINZ_MG.DAR", "sha1": "7db4f2e9e1b1", "group": "covers", "ops": [
        ("heal", (39, 5, 76, 13)),
        ("text", (36, 5, 79, 13), "Ginza guide", {"base": "mag_tiny", "px": 7, "align": "r",
                                                        "color": (49, 49, 49)}),
        ("heal", (24, 72, 79, 97)),
        ("text", (26, 72, 79, 80), "Star picks:", {"base": "mag_tiny", "align": "r", "color": (99, 66, 0)}),
        ("text", (26, 81, 79, 97), "HIDDEN\nGEMS", {"base": "mag_head", "px": 9, "lh": 8, "align": "r",
                                                     "color": (255, 99, 0)}),
        ("heal", (13, 89, 26, 97)),
        ("text", (15, 90, 32, 97), "SEP", {"base": "mag_tiny", "px": 7, "color": (49, 49, 49)})]},
    {"file": "Info/Image/IKEB_MG.DAR", "sha1": "2642d83d6d2b", "group": "covers", "ops": [
        ("heal", (3, 1, 72, 15)),
        ("text", (3, 1, 72, 15), "IKEBUKURO", {"base": "mag_big", "px": 10, "align": "l", "color": (255, 255, 0)}),
        ("heal", (17, 37, 61, 99)),
        ("text", (6, 38, 74, 60), "THE TALK\nOF THE TOWN", {"base": "mag_head", "px": 10, "lh": 11,
                                                            "color": (255, 0, 0), "outline": [(0, 0, 0), 1]}),
        ("text", (6, 61, 74, 98), "THIS\nSHOP!", {"base": "mag_big", "px": 17, "lh": 18,
                                                  "color": (255, 206, 0)})]},
    {"file": "Info/Image/KAND_MG.DAR", "sha1": "2caec1f78f8a", "group": "covers", "ops": [
        ("heal", (5, 5, 36, 19)),
        ("heal", (16, 6, 62, 42), {"near": [(231, 214, 165), (255, 239, 189), (206, 189, 140)], "tol": 40,
                                   "grow": 1}),
        ("heal", (40, 37, 77, 50), {"near": [(231, 214, 165), (255, 239, 189), (206, 189, 140)], "tol": 40,
                                    "grow": 1}),
        ("text", (5, 4, 40, 15), "KANDA", {"base": "mag_head", "align": "l", "color": (239, 222, 173)}),
        ("text", (8, 15, 74, 38), "TOWN", {"font": "Georgia", "px": 19, "bold": True, "italic": True, "ss": 4,
                                           "threshold": 0.5, "color": (239, 222, 173),
                                           "shadow": [1, 1, (0, 0, 0)]}),
        ("text", (36, 38, 78, 50), "GUIDE", {"base": "mag_head", "px": 11, "align": "r", "spacing": 1,
                                             "color": (239, 222, 173)}),
        ("heal", (2, 59, 21, 70)),
        ("heal", (2, 70, 58, 80)),
        ("heal", (10, 81, 76, 98)),
        ("text", (3, 60, 40, 68), "SPECIAL", {"base": "mag_tiny", "color": (255, 255, 255)}),
        ("text", (3, 70, 70, 79), "Stars recommend:", {"base": "mag_tiny", "color": (255, 255, 255)}),
        ("text", (3, 81, 78, 98), "TASTY SHOPS", {"base": "mag_big", "px": 12, "outline": None,
                                                  "color": (255, 255, 255)})]},
    {"file": "Info/Image/KIBA_MG.DAR", "sha1": "ddc7f55a3a4a", "group": "covers", "ops": [
        ("heal", (4, 4, 78, 24)),
        ("text", (3, 4, 78, 24), "KIBA FLASH", {"base": "mag_head", "px": 14, "color": (140, 66, 16),
                                                "shadow": [1, 1, (189, 165, 140)]})]},
    {"file": "Info/Image/KITI_MG.DAR", "sha1": "b3994a7d7001", "group": "covers", "ops": [
        ("heal", (18, 13, 79, 33)),
        ("text", (18, 13, 79, 33), "KICHIJOJI", {"base": "mag_big", "px": 13, "color": (255, 255, 0)}),
        ("heal", (10, 73, 79, 99)),
        ("text", (28, 73, 79, 84), "FOR TWO:", {"base": "mag_head", "px": 9, "align": "r", "color": (255, 0, 0),
                                                "outline": [(255, 255, 255), 1]}),
        ("text", (8, 84, 79, 99), "QUIET SHOPS", {"base": "mag_big", "px": 11, "align": "r", "color": (255, 0, 0),
                                                   "outline": [(255, 255, 255), 1]})]},
    {"file": "Info/Image/ODAB_MG.DAR", "sha1": "677258bb7e5c", "group": "covers", "ops": [
        ("heal", (16, 5, 64, 44)),
        ("text", (8, 5, 72, 44), "ODAIBA\nCLUB", {"base": "mag_big", "px": 16, "lh": 18, "color": (255, 255, 0)})]},
    {"file": "Info/Image/OHTE_MG.DAR", "sha1": "16877f4d4982", "group": "covers", "ops": [
        ("heal", (46, 5, 76, 68)),
        ("text", (45, 4, 78, 68), "OTEMACHI", {"base": "mag_big", "px": 16, "angle": -90, "color": (99, 255, 99)}),
        ("heal", (0, 7, 21, 74)),
        ("text", (0, 7, 22, 74), "WHICH ONE?\nLUNCH POLL", {"base": "mag_head", "px": 9, "lh": 10, "angle": -90,
                                                             "color": (255, 0, 0), "outline": [(0, 0, 0), 1]})]},
    {"file": "Info/Image/SHIB_MG.DAR", "sha1": "500b8b90f0a5", "group": "covers", "ops": [
        ("heal", (1, 68, 74, 79)),
        ("text", (1, 68, 76, 79), "Meet the stars!", {"base": "mag_head", "px": 9, "align": "l",
                                                      "color": (99, 255, 255), "outline": [(0, 0, 0), 1]}),
        ("heal", (3, 80, 77, 98)),
        ("text", (1, 80, 79, 98), "SHOP HOPPING", {"base": "mag_big", "px": 11, "color": (255, 0, 0),
                                                   "outline": [(255, 255, 255), 1]})]},
    {"file": "Info/Image/SINB_MG.DAR", "sha1": "6d6dbae47554", "group": "covers", "ops": [
        ("heal", (4, 10, 77, 30)),
        ("text", (2, 10, 78, 21), "SHINBASHI", {"base": "mag_big", "px": 12, "outline": None,
                                                "color": (255, 255, 0)}),
        ("text", (2, 21, 78, 30), "REPORT", {"base": "mag_head", "px": 9, "spacing": 3, "color": (255, 255, 0)})]},
    {"file": "Info/Image/SINJ_MG.DAR", "sha1": "9ebf32d9490c", "group": "covers", "ops": [
        ("heal", (15, 3, 56, 15)),
        ("text", (3, 1, 56, 15), "SHINTOSHIN", {"font": "Arial Black", "px": 10, "width": 4,
                                                "color": (206, 206, 49),
                                                "outline": [(0, 0, 0), 1]}),
        ("heal", (1, 80, 40, 89)),
        ("text", (2, 80, 50, 89), "Look here!!", {"base": "mag_tiny", "color": (255, 255, 0)}),
        ("heal", (1, 89, 79, 100)),
        ("text", (0, 89, 80, 100), "OUR TOP PICK!", {"base": "mag_head", "px": 9, "color": (255, 255, 255),
                                                          "outline": [(0, 0, 0), 1]})]},
    {"file": "Info/Image/TAKA_MG.DAR", "sha1": "7f8dfdbac104", "group": "covers", "ops": [
        ("heal", (12, 42, 79, 61)),
        ("heal", (58, 60, 79, 98)),
        ("heal", (3, 77, 70, 98)),
        ("text", (8, 42, 79, 61), "Shops worth\na second visit", {"base": "mag_head", "px": 9, "lh": 9,
                                                                  "align": "r", "color": (255, 255, 255)}),
        ("text", (3, 77, 72, 98), "REDISCOVER\nBACK STREETS", {"base": "mag_head", "px": 9, "lh": 10,
                                                               "align": "l", "color": (255, 255, 255)})]},
    {"file": "Info/Image/TESTMAG.DAR", "sha1": "a243d2d2c938", "group": "covers", "ops": [
        ("heal", (3, 85, 74, 98)),
        ("text", (1, 85, 79, 98), "EAT THE TOWN!", {"base": "mag_head", "px": 10, "color": (206, 0, 49)})]},
    # magazine ranking: the player's restaurant in red (names are joke names, romanised/loosely Englished)
    {"file": "Info/Image/RANK.DAR", "sha1": "c35beefe6c1b", "group": "events", "ops": [
        ("heal", (20, 8, 70, 65), {"far": (165, 156, 156), "tol": 45}),
        ("text", (22, 8, 76, 15), "Hello Diner", "rank"),
        ("text", (22, 15, 76, 22), "Pleasure", "rank"),
        ("text", (22, 22, 76, 29), "Iyaan Bakaan", "rank"),
        ("text", (22, 29, 76, 36), "THE BISTRO", "rank_us"),
        ("text", (22, 36, 76, 43), "Kuronpa", "rank"),
        ("text", (22, 43, 76, 50), "Atai-sama", "rank"),
        ("text", (22, 50, 76, 57), "Usohanto", "rank"),
        ("text", (22, 57, 76, 64), "Gourmet Yama", "rank")]},
    # rival restaurant: tiny tilted roof sign (katakana unreadable even in the original; generic English)
    {"file": "Info/Image/RIVAL.DAR", "sha1": "d28472e40e79", "group": "events", "ops": [
        ("heal", (55, 13, 75, 34), {"near": [(191, 0, 0), (206, 49, 0), (255, 206, 0), (255, 255, 0), (206, 99, 0),
                                             (255, 206, 49)], "tol": 10}),
        ("text", (56, 15, 75, 34), "DINER", "rival_sign")]},
    # ---------------------------------------------------------------- floor plans (property viewer)
    {"file": "Info/Image/R_PV01.DAR", "sha1": "0e6e3e6cc4db", "frame": 1, "group": "plans", "ops": [
        ("replace", (2, 2, 88, 46), "Ginza 4-chome, shop use\n21 tsubo (69 m2)\nWater, power\nCity gas", "plan",
         (3, 3, 178, 48)),
        ("replace", (110, 136, 146, 149), "SHOP", "plan_room", (100, 136, 156, 149))]},
    {"file": "Info/Image/R_PV02.DAR", "sha1": "cd5653804c05", "frame": 1, "group": "plans", "ops": [
        ("replace", (3, 3, 124, 41), "Shibuya, shop lot\nCity gas, power, water\n32 tsubo (106 m2)", "plan",
         (4, 4, 176, 44)),
        ("replace", (91, 133, 127, 146), "SHOP", "plan_room", (81, 133, 137, 146))]},
    {"file": "Info/Image/R_PV03.DAR", "sha1": "7b8e8ec971a3", "frame": 1, "group": "plans", "ops": [
        ("replace", (3, 58, 133, 107), "Otemachi, shop use\nApprox. 34 tsubo (112 m2)\nCity gas, water, power\n"
         "Commercial", "plan", (4, 59, 138, 107)),
        ("replace", (88, 165, 125, 178), "SHOP", "plan_room", (78, 165, 135, 178))]},
    {"file": "Info/Image/R_PV04.DAR", "sha1": "f047b1bd59fa", "frame": 1, "group": "plans", "ops": [
        ("replace", (5, 5, 75, 39), "Kanda, shop use\nGas, power, water\n28 tsubo (93 m2)", "plan", (6, 6, 180, 40)),
        ("replace", (93, 170, 130, 183), "SHOP", "plan_room", (83, 170, 140, 183))]},
    {"file": "Info/Image/R_PV05.DAR", "sha1": "c630fdb3338a", "frame": 1, "group": "plans", "ops": [
        ("replace", (13, 8, 100, 52), "Akihabara\nDiner/shop property\n23 tsubo (76 m2)\nGas, power, water", "plan",
         (14, 9, 175, 57)),
        ("replace", (93, 175, 130, 188), "SHOP", "plan_room", (83, 175, 140, 188))]},
    {"file": "Info/Image/R_PV06.DAR", "sha1": "b3a911e4000a", "frame": 1, "group": "plans", "ops": [
        ("replace", (8, 99, 70, 132), "Roppongi, shop use\n30 tsubo (99 m2)\nGas, power, water", "plan",
         (9, 80, 120, 115)),
        ("replace", (98, 177, 135, 190), "SHOP", "plan_room", (88, 177, 145, 190))]},
    {"file": "Info/Image/R_PV07.DAR", "sha1": "a54c25de3f2c", "frame": 1, "group": "plans", "ops": [
        ("replace", (126, 7, 208, 40), "Ikebukuro, shop use\nGas, power, water\n29 tsubo (96 m2)", "plan",
         (110, 8, 229, 42)),
        ("replace", (98, 151, 135, 164), "SHOP", "plan_room", (88, 151, 145, 164))]},
    {"file": "Info/Image/R_PV08.DAR", "sha1": "7a8b9df22713", "frame": 1, "group": "plans", "ops": [
        ("replace", (125, 15, 227, 48), "Shinbashi, retail shop\n27 tsubo (89 m2)\nCity gas, power, water", "plan",
         (100, 16, 229, 50)),
        ("replace", (106, 152, 143, 165), "SHOP", "plan_room", (96, 152, 153, 165))]},
    {"file": "Info/Image/R_PV09.DAR", "sha1": "96e6ce38b0af", "frame": 1, "group": "plans", "ops": [
        ("replace", (5, 7, 107, 52), "Shinjuku Nishiguchi\nShop in Odakyu HALC\n37 tsubo (122 m2)\nGas, power, water",
         "plan", (6, 8, 112, 57)),
        ("replace", (98, 161, 135, 174), "SHOP", "plan_room", (88, 161, 145, 174))]},
    {"file": "Info/Image/R_PV10.DAR", "sha1": "aad7eda22e89", "frame": 1, "group": "plans", "ops": [
        ("replace", (3, 4, 65, 48), "Odaiba, restaurant property\nGas, water, power\n36 tsubo (119 m2)",
         {"base": "plan", "lh": 11}, (4, 2, 150, 36)),
        ("replace", (117, 134, 154, 147), "SHOP", "plan_room", (107, 134, 164, 147))]},
    {"file": "Info/Image/R_PV11.DAR", "sha1": "a08566e722b7", "frame": 1, "group": "plans", "ops": [
        ("replace", (10, 41, 82, 74), "Aoyama shop property\n28 tsubo (93 m2)\nGas, water, power", "plan",
         (5, 42, 119, 76)),
        ("replace", (130, 156, 167, 169), "SHOP", "plan_room", (120, 156, 177, 169))]},
    {"file": "Info/Image/R_PV12.DAR", "sha1": "556321359f20", "frame": 1, "group": "plans", "ops": [
        ("replace", (11, 14, 73, 47), "Asakusa, shop use\n27 tsubo (89 m2)\nGas, water, power", "plan",
         (12, 15, 160, 49)),
        ("replace", (111, 145, 148, 158), "SHOP", "plan_room", (101, 145, 158, 158))]},
    {"file": "Info/Image/R_PV13.DAR", "sha1": "466d83d93102", "frame": 1, "group": "plans", "ops": [
        ("replace", (84, 32, 146, 65), "Takadanobaba, shop use\n27 tsubo (89 m2)\nGas, water, power", "plan",
         (68, 4, 229, 41)),
        ("replace", (96, 167, 133, 180), "SHOP", "plan_room", (86, 167, 143, 180))]},
    {"file": "Info/Image/R_PV14.DAR", "sha1": "73ef9b3eb7bc", "frame": 1, "group": "plans", "ops": [
        ("replace", (4, 75, 125, 108), "Ebisu\nShop in Garden Place\n45 tsubo (149 m2)", "plan", (5, 76, 170, 110)),
        ("replace", (126, 146, 163, 159), "SHOP", "plan_room", (116, 146, 173, 159))]},
    {"file": "Info/Image/R_PV15.DAR", "sha1": "b4ea53e42c66", "frame": 1, "group": "plans", "ops": [
        ("replace", (2, 6, 64, 39), "Kichijoji, shop use\nGas, power, water\n30 tsubo (99 m2)", "plan",
         (95, 4, 186, 40)),
        ("replace", (98, 161, 135, 174), "SHOP", "plan_room", (88, 161, 145, 174))]},
    {"file": "Info/Image/R_PV16.DAR", "sha1": "23494a7d6f3e", "frame": 1, "group": "plans", "ops": [
        ("replace", (3, 4, 90, 37), "Kiba, shop lot\nGas, power, water & sewer\n10 tsubo (33 m2)", "plan",
         (4, 5, 200, 40))]},
    # ---------------------------------------------------------------- town scenery
    # Shop lots (R_BKxx), their foreground overlays (R_TRxx) and the property photos (R_PVxx frame 0).
    # Legible signs are re-lettered in English; illegible specks of signage texture are left.
    # Slanted signs use "shear" (isometric walls) and "poly" selections.
    {"file": "Info/Image/R_TR05.DAR", "sha1": "a7937d66dcdd", "group": "scenery", "ops": [
        # electrical-shop billboard: repaint the red/cream dithered face, then five upright columns
        ("checker", (439, 205, 632, 480), {"poly": [[441, 211], [629, 352], [629, 480], [592, 480], [441, 363]]},
         (191, 0, 0), (255, 251, 240)),
        ("text", (443, 226, 475, 362), "A\nI\nR\nC\nO\nN", {"base": "bill", "color": (0, 99, 255)}),
        ("text", (478, 242, 510, 378), "F\nR\nI\nD\nG\nE", {"base": "bill", "color": (0, 0, 255)}),
        ("text", (512, 266, 544, 378), "V\nI\nD\nE\nO", {"base": "bill", "color": (0, 173, 0)}),
        ("text", (546, 275, 578, 387), "A\nU\nD\nI\nO", {"base": "bill", "color": (255, 206, 0)}),
        ("text", (580, 290, 614, 470), "C\nO\nM\nP\nU\nT\nE\nR", {"base": "bill", "color": (239, 0, 0)}),
        # orange shop sign below: "home electronics" + a large katakana -> "TV" / "SALE"
        ("heal", (385, 428, 421, 480), {"near": [(255, 255, 255), (255, 251, 240), (239, 239, 239)], "tol": 40,
                                        "grow": 1}),
        ("recolor", (388, 413, 405, 442), {"poly": [[389, 425], [404, 415], [404, 431], [389, 440]]},
         (255, 206, 0)),
        ("recolor", (406, 400, 422, 427), {"poly": [[407, 410], [421, 401], [421, 417], [407, 425]]},
         (255, 206, 0)),
        ("text", (389, 417, 404, 438), "T", {"font": "Arial Black", "px": 12, "color": (206, 99, 0)}),
        ("text", (407, 403, 421, 424), "V", {"font": "Arial Black", "px": 12, "color": (206, 99, 0)}),
        ("text", (386, 438, 421, 474), "SALE", {"font": "Arial Black", "px": 10, "shear": -0.45,
                                                "color": (255, 255, 255)})]},
    {"file": "Info/Image/R_TR08.DAR", "sha1": "d9daa29f8bda", "group": "scenery", "ops": [
        # green bar sign "Uchide no Kozuchi" (lucky mallet) + a small yellow line; the mallet picture stays
        ("checker", (474, 270, 631, 440), {"poly": [[476, 277], [627, 388], [627, 432], [476, 318]]},
         (0, 82, 0), (49, 99, 49)),
        ("text", (478, 277, 627, 432), "LUCKY MALLET", {"font": "Arial Black", "px": 15, "shear": 0.745,
                                                        "color": (255, 49, 49), "outline": [(255, 251, 240), 1],
                                                        "dy": -5}),
        ("text", (478, 277, 627, 432), "snack & karaoke", {"font": "Arial", "bold": True, "px": 9,
                                                            "shear": 0.745, "color": (255, 206, 0), "dy": 12})]},
    {"file": "Info/Image/R_TR12.DAR", "sha1": "6eaf72086c1a", "group": "scenery", "ops": [
        # floor directory (8F English school, 7F offices, 6F a company, 5F karaoke); 4F/3F are English already
        ("checker", (470, 77, 490, 138), {"poly": [[471, 91], [488, 79], [488, 124], [471, 136]]},
         (255, 206, 49), (206, 206, 49)),
        ("text", (471, 80, 489, 135), "ENGLISH", {"base": "dir", "color": (255, 49, 0)}),
        ("checker", (470, 137, 490, 198), {"poly": [[471, 151], [488, 139], [488, 184], [471, 196]]},
         (206, 156, 49), (255, 156, 49)),
        ("text", (471, 140, 489, 195), "OFFICES", {"base": "dir", "color": (99, 49, 33)}),
        ("checker", (470, 197, 490, 258), {"poly": [[471, 211], [488, 199], [488, 244], [471, 256]]},
         (206, 99, 49), (231, 123, 82)),
        ("text", (471, 200, 489, 255), "MEIKO", {"base": "dir", "color": (99, 49, 33)}),
        ("checker", (470, 257, 490, 318), {"poly": [[471, 271], [488, 259], [488, 304], [471, 316]]},
         (206, 49, 49), (255, 49, 49)),
        ("text", (471, 260, 489, 315), "KARAOKE", {"base": "dir", "color": (255, 206, 0)}),
        # big red band across the glass front: yellow katakana "karaoke" (the window mullions stay)
        ("heal", (490, 182, 640, 340), {"near": [(255, 255, 156), (255, 255, 99), (255, 255, 0), (255, 206, 49),
                                                 (206, 206, 99), (206, 156, 99), (206, 156, 49),
                                                 (231, 123, 82), (255, 156, 49), (255, 206, 0)], "tol": 30,
                                        "grow": 1}),
        ("text", (494, 186, 640, 336), "KARAOKE", {"font": "Arial", "bold": True, "px": 20, "spacing": 1,
                                                   "shear": 0.75, "color": (255, 255, 156)})]},
    {"file": "Info/Image/R_TR13.DAR", "sha1": "a8a8d3ca2670", "group": "scenery", "ops": [
        # blue vertical sign at the left edge ("student loans")
        ("checker", (0, 290, 25, 480), {"poly": [[0, 311], [23, 294], [23, 480], [0, 480]]},
         (0, 99, 206), (49, 156, 255)),
        ("text", (0, 300, 24, 480), "L\nO\nA\nN\nS", {"font": "Arial Black", "px": 19, "lh": 32,
                                                     "color": (255, 206, 0), "outline": [(0, 0, 0), 1]}),
        # red roof sign cut by the right edge
        ("checker", (620, 40, 640, 206), {"poly": [[621, 45], [640, 58], [640, 203], [621, 189]]},
         (206, 49, 49), (156, 49, 49)),
        ("text", (621, 62, 640, 192), "H\nO\nT\nE\nL", {"font": "Arial Black", "px": 13, "lh": 24,
                                                       "color": (255, 251, 240)}),
        # small yellow sign low on the building
        ("checker", (446, 400, 463, 480), {"poly": [[447, 413], [462, 402], [462, 480], [447, 480]]},
         (206, 206, 49), (191, 191, 0)),
        ("text", (447, 410, 463, 480), "C\nA\nF\nE", {"font": "Arial Black", "px": 11, "lh": 16,
                                                     "color": (206, 0, 0)})]},
    {"file": "Info/Image/R_TR06.DAR", "sha1": "1b81bd2b6a4b", "group": "scenery", "ops": [
        # drinks poster on the bridge, cut by the left edge: red brush lettering
        ("heal", (0, 418, 52, 480), {"near": [(191, 0, 0), (206, 49, 49), (156, 0, 0), (239, 0, 0),
                                              (231, 123, 82), (206, 99, 99), (255, 99, 99)], "tol": 45,
                                     "grow": 1, "noise": 12}),
        ("text", (0, 418, 44, 466), "Cheers!", {"font": "Arial", "px": 11, "bold": True, "italic": True,
                                                "shear": -0.5, "color": (191, 0, 0)})]},
    {"file": "Info/Image/R_BK04.DAR", "sha1": "95015babc14e", "group": "scenery", "ops": [
        # vertical shop sign on the brick building ("Nagata Bookshop")
        ("checker", (1, 46, 17, 139), {"poly": [[1, 59], [16, 49], [16, 127], [1, 138]]},
         (239, 239, 239), (255, 251, 240)),
        ("text", (1, 58, 16, 137), "B\nO\nO\nK\nS", {"font": "Arial Black", "px": 12, "lh": 16,
                                                    "color": (66, 66, 66)})]},
    {"file": "Info/Image/R_BK05.DAR", "sha1": "390e93a354c7", "group": "scenery", "ops": [
        # vertical red-on-white sign at the left edge ("Nakagami Electric")
        ("checker", (0, 12, 14, 137), {"poly": [[1, 22], [13, 14], [13, 127], [1, 135]]},
         (255, 251, 240), (239, 239, 239)),
        ("text", (1, 22, 14, 133), "E\nL\nE\nC\nT\nR\nI\nC", {"font": "Arial Black", "px": 11, "lh": 13,
                                                              "color": (239, 0, 0)}),
        # yellow wall sign: used PCs, outlet, big stock clearance, we buy, Kobayashi & Co.
        ("recolor", (569, 4, 632, 113), {"poly": [[570, 7], [632, 55], [632, 112], [570, 66]]}, (255, 206, 0)),
        ("text", (573, 9, 629, 110), "USED PCs\nOUTLET\nWE BUY!", {"font": "Arial", "px": 10, "bold": True,
                                                                  "lh": 13, "shear": 0.74, "align": "l",
                                                                  "color": (239, 0, 0), "dy": -7}),
        ("text", (573, 9, 629, 110), "KOBAYASHI", {"font": "Arial", "px": 9, "bold": True, "shear": 0.74,
                                                   "align": "l", "color": (0, 0, 0), "dy": 19})]},
    {"file": "Info/Image/R_BK06.DAR", "sha1": "a711084dea4f", "group": "scenery", "ops": [
        # cream building on the right: "karaoke" (red, yellow rim, painted across a white band and its edge
        # line, cut by the top edge) and "sushi" on the green band
        ("recolor", (556, 0, 640, 62), {"near": [(255, 156, 0), (191, 0, 0), (255, 206, 0), (206, 49, 0), (206, 156, 49), (255, 49, 0), (239, 0, 0), (255, 99, 0), (206, 99, 0), (156, 0, 0), (255, 206, 49), (206, 156, 0), (255, 156, 49), (189, 189, 148), (198, 156, 132), (206, 206, 49), (206, 206, 156)], "tol": 20, "poly": [[561, 0], [640, 0], [640, 56]]},
         (255, 251, 240)),
        ("recolor", (556, 0, 640, 62), {"near": [(255, 156, 0), (191, 0, 0), (255, 206, 0), (206, 49, 0), (206, 156, 49), (255, 49, 0), (239, 0, 0), (255, 99, 0), (206, 99, 0), (156, 0, 0), (255, 206, 49), (206, 156, 0), (255, 156, 49), (189, 189, 148), (198, 156, 132), (206, 206, 49), (206, 206, 156)], "tol": 20,
                                        "poly": [[556, 0], [561, 0], [640, 56], [640, 62], [556, 62]]},
         (255, 222, 189)),
        ("line", (562, -1), (640, 55), (192, 192, 192)),
        ("line", (562, 0), (640, 56), (66, 57, 49)),
        ("line", (562, 1), (640, 57), (123, 99, 82)),
        ("text", (560, 0, 640, 62), "KARAOKE", {"font": "Arial Black", "px": 12, "shear": 0.72, "dy": -14,
                                                "overflow": True, "color": (191, 0, 0),
                                                "outline": [(255, 206, 0), 1]}),
        ("recolor", (546, 48, 640, 152), {"poly": [[547, 50], [640, 122], [640, 150], [547, 78]]}, (49, 206, 99)),
        ("recolor", (546, 36, 640, 165), {"near": (0, 0, 0), "tol": 50,
                                          "poly": [[546, 38], [640, 110], [640, 122], [546, 50]]}, (255, 251, 240)),
        ("recolor", (546, 36, 640, 165), {"near": (0, 0, 0), "tol": 50,
                                          "poly": [[546, 78], [640, 150], [640, 162], [546, 90]]}, (255, 251, 240)),
        ("text", (548, 52, 640, 148), "SUSHI", {"font": "Arial Black", "px": 17, "shear": 0.773,
                                                "color": (0, 0, 0)})]},
    {"file": "Info/Image/R_BK08.DAR", "sha1": "ed9484f27a62", "group": "scenery", "ops": [
        # yellow vertical sign at the left edge (cheap tickets, buying, stamps)
        ("checker", (0, 5, 17, 166), {"poly": [[0, 18], [16, 7], [16, 153], [0, 165]]},
         (206, 206, 49), (255, 255, 49)),
        ("text", (0, 16, 16, 156), "T\nI\nC\nK\nE\nT\nS", {"font": "Arial Black", "px": 11, "lh": 19,
                                                          "color": (49, 49, 0)}),
        # tilted label on the canned-drink poster ("oolong tea!!")
        ("recolor", (56, 12, 100, 75), {"poly": [[57, 54], [95, 13], [98, 33], [61, 73]]}, (255, 206, 0)),
        ("text", (58, 14, 98, 72), "OOLONG!", {"font": "Arial", "px": 10, "bold": True, "italic": True,
                                               "angle": 46, "color": (239, 0, 0)})]},
    {"file": "Info/Image/R_BK12.DAR", "sha1": "953a67f58a75", "group": "scenery", "ops": [
        # three white tiles on the corner, one katakana each ("hotel")
        ("heal", (40, 0, 58, 112), {"near": [(0, 0, 0), (49, 49, 49), (66, 66, 66), (99, 99, 99), (128, 128, 128), (115, 115, 115)], "tol": 30, "grow": 1,
                                    "poly": [[40, 0], [58, 0], [58, 17], [40, 31]]}),
        ("heal", (40, 0, 58, 112), {"near": [(0, 0, 0), (49, 49, 49), (66, 66, 66), (99, 99, 99), (128, 128, 128), (115, 115, 115)], "tol": 30, "grow": 1,
                                    "poly": [[40, 42], [58, 28], [58, 57], [40, 71]]}),
        ("heal", (40, 0, 58, 112), {"near": [(0, 0, 0), (49, 49, 49), (66, 66, 66), (99, 99, 99), (128, 128, 128), (115, 115, 115)], "tol": 30, "grow": 1,
                                    "poly": [[40, 82], [58, 68], [58, 97], [40, 111]]}),
        ("text", (40, 0, 58, 20), "I", {"font": "Arial Black", "px": 14, "color": (0, 0, 0)}),
        ("text", (40, 38, 58, 60), "N", {"font": "Arial Black", "px": 14, "color": (0, 0, 0)}),
        ("text", (40, 78, 58, 100), "N", {"font": "Arial Black", "px": 14, "color": (0, 0, 0)})]},
    {"file": "Info/Image/R_BK13.DAR", "sha1": "cda08688ce0b", "group": "scenery", "ops": [
        # big red hiragana "medicine" painted on the grey wall: patch the wall from 80 px lower (the tile
        # pattern repeats every 40 px), then paint "DRUGS" the same way, rising along the wall
        ("copy", (36, 80, 156, 140), 0, -80),
        ("copy", (36, 140, 110, 154), 0, -80),
        ("text", (38, 0, 156, 74), "DRUGS", {"font": "Arial Black", "px": 24, "shear": -0.75, "dy": -6,
                                             "overflow": True, "color": (239, 0, 0),
                                             "outline": [(140, 0, 0), 1], "shadow": [-3, 3, (66, 66, 66)]}),
        # orange vertical sign cut by the left edge ("... snack")
        ("checker", (0, 26, 12, 154), {"poly": [[0, 38], [12, 29], [12, 142], [0, 151]]},
         (255, 156, 0), (255, 99, 0)),
        ("text", (0, 36, 12, 144), "S\nN\nA\nC\nK", {"font": "Arial Black", "px": 11, "lh": 20,
                                                    "color": (191, 0, 0)}),
        # shop windows on the right (same isometric lattice as the clean window below them: one mullion
        # every 20 px across, 15 px down; one floor = 80 px, 90 px at the top right): glass patched from that window, new lettering,
        # mullions redrawn in front of it
        ("copy", (526, 104, 640, 234), -160, -120, {"poly": [[366, -16], [501, 88], [501, 129], [366, 25]]}),
        ("copy", (540, 114, 561, 175), -60, -45, {"poly": [[366, -16], [501, 88], [501, 129], [366, 25]]}),
        ("text", (368, 0, 500, 126), "RENTAL VIDEO", {"font": "Arial Black", "px": 15, "shear": 0.75, "dy": -3,
                                                     "fit": True, "min_px": 12, "color": (255, 206, 0),
                                                     "outline": [(34, 9, 0), 1]}),
        ("line", (367, 1), (367, 23), (255, 255, 255)),
        ("line", (386, 7), (386, 38), (255, 255, 255)),
        ("line", (406, 22), (406, 53), (255, 255, 255)),
        ("line", (426, 37), (426, 68), (255, 255, 255)),
        ("line", (446, 52), (446, 83), (255, 255, 255)),
        ("line", (466, 67), (466, 98), (255, 255, 255)),
        ("line", (486, 82), (486, 113), (255, 255, 255)),
        ("copy", (521, 102, 640, 234), 0, -80, {"poly": [[521, 22], [640, 112], [640, 153], [521, 63]]}),
        ("text", (528, 20, 640, 155), "DYNAMITE PREP", {"font": "Arial Black", "px": 17, "shear": 0.75,
                                                       "align": "l", "dy": 4, "overflow": True,
                                                       "color": (255, 156, 0), "outline": [(115, 0, 0), 1]}),
        ("line", (526, 32), (526, 63), (255, 255, 255)),
        ("line", (546, 47), (546, 78), (255, 255, 255)),
        ("line", (566, 62), (566, 93), (255, 255, 255)),
        ("line", (586, 77), (586, 108), (255, 255, 255)),
        ("line", (606, 92), (606, 123), (255, 255, 255)),
        ("line", (626, 107), (626, 138), (255, 255, 255)),
        # the two windows one floor up (cut by the top edge) carry green lettering: plain glass instead
        ("copy", (526, 190, 640, 252), -160, -200, {"poly": [[366, -96], [501, 8], [501, 49], [366, -55]]}),
        ("copy", (540, 114, 561, 175), -60, -125, {"poly": [[366, -96], [501, 8], [501, 49], [366, -55]]}),
        ("line", (486, 0), (486, 33), (255, 255, 255)),
        ("copy", (521, 102, 640, 234), 0, -170, {"poly": [[521, -68], [640, 22], [640, 63], [521, -27]]}),
        ("line", (586, 0), (586, 18), (255, 255, 255)),
        ("line", (606, 2), (606, 33), (255, 255, 255)),
        ("line", (626, 17), (626, 48), (255, 255, 255))]},
    {"file": "Info/Image/R_BK15.DAR", "sha1": "93f0b1b6f3fe", "group": "scenery", "ops": [
        # dark wooden signboard with brushed lettering at the left edge
        ("checker", (0, 62, 38, 138), {"poly": [[0, 87], [36, 65], [36, 107], [0, 136]]},
         (66, 57, 49), (99, 49, 33)),
        ("text", (0, 62, 36, 130), "BEEF", {"font": "Georgia", "px": 12, "bold": True, "shear": -0.6,
                                            "color": (198, 156, 132)})]},
    {"file": "Info/Image/R_BK01.DAR", "sha1": "6713ec6a7f8b", "group": "scenery", "ops": [
        # stone nameplate beside the gate at the left edge (five worn characters)
        ("heal", (4, 100, 12, 170), {"near": [(66, 66, 66), (99, 99, 99), (128, 128, 128), (49, 49, 49),
                                              (0, 0, 0)], "tol": 20, "grow": 1}),
        ("text", (4, 101, 12, 168), "O\nF\nF\nI\nC\nE", {"font": "Arial", "px": 9, "bold": True, "lh": 11,
                                                        "color": (66, 66, 66)})]},
    {"file": "Info/Image/R_PV13.DAR", "sha1": "466d83d93102", "frame": 0, "group": "scenery", "ops": [
        # property photo: small red-on-white shop sign above the counter (two characters)
        ("heal", (26, 32, 46, 44), {"near": [(206, 49, 49), (189, 82, 90), (214, 140, 115), (206, 115, 99),
                                             (247, 156, 123), (255, 206, 206), (239, 0, 0), (191, 0, 0)],
                                    "tol": 20}),
        ("text", (26, 32, 46, 44), "SAKE", {"font": "Arial", "px": 9, "bold": True, "fit": True, "min_px": 8, "color": (206, 49, 49)})]},
    # ================================================================ part 2: Challenge Taiwan
    # ---------------------------------------------------------------- title screen (LOGO.DAR at the root and the
    # identical Info/Image/logo.DAR): the sign's two lines of characters become THE / BISTRO in the sign's own
    # gold, re-growing the brown field under them; the subtitle becomes "~ Challenge Taiwan ~".
    {"file": "LOGO.DAR", "sha1": "dc6f0f5405f0", "group": "logo", "ops": "TW_LOGO_OPS"},
    {"file": "Info/Image/logo.DAR", "sha1": "dc6f0f5405f0", "group": "logo", "ops": "TW_LOGO_OPS"},
    # ---------------------------------------------------------------- event pictures
    {"file": "Info/Image/LAND.DAR", "sha1": "8a91b17f8886", "group": "tw_events", "ops": [
        ("heal", (11, 15, 60, 39), {"near": [(206, 0, 49), (189, 0, 0), (99, 49, 33), (156, 0, 49), (156, 49, 49)],
                                    "tol": 24, "grow": 1}),
        ("text", (11, 16, 65, 38), "DREAM\nSTREET", "tw_land")]},
    {"file": "Info/Image/JIHYO.DAR", "sha1": "485ceb4897dd", "group": "tw_events", "ops": [
        ("heal", (28, 18, 72, 64), {"far": (255, 251, 240), "tol": 30, "grow": 1}),
        ("text", (20, 16, 73, 64), "Letter of\nResignation", {"base": "letter", "px": 10})]},
    # ---------------------------------------------------------------- magazine covers (80x100)
    # Titles follow the magazine names in translation/tw/scripts_spot.tsv ([name] of SPOT*.MAG / LOCAL.MAG).
    # Note: the original pairs SPOT13 (name "Good Eaters") with MAG13 (cover "GO.GO") and SPOT14 ("Go Go") with
    # MAG14 (cover "Good Eaters"); each cover keeps its own printed title.
    {"file": "Info/Image/GMAG.DAR", "sha1": "5c4fb901f9ac", "group": "tw_covers", "ops": [
        ("fill", (2, 2, 79, 22), (0, 0, 0)),
        ("text", (2, 2, 79, 22), "GOURMET\nSPECIAL", {"base": "tw_title", "px": 11, "lh": 10,
                                                      "color": (255, 206, 49), "outline": None}),
        ("heal", (4, 28, 76, 76), {"near": (255, 49, 49), "tol": 40, "grow": 1}),
        ("text", (4, 30, 76, 74), "TODAY'S\nTOP PICKS", {"base": "tw_title", "px": 10, "lh": 12, "angle": -18,
                                                        "color": (255, 49, 49), "outline": [(0, 0, 0), 1]})]},
    {"file": "Info/Image/LOCMAG.DAR", "sha1": "500b0401b236", "group": "tw_covers", "ops": [
        ("heal", (0, 0, 80, 19), {"near": (99, 99, 0), "tol": 30, "grow": 1}),
        ("text", (1, 1, 79, 18), "FORMOSA\nFOODTIME", {"base": "tw_title", "px": 9, "lh": 8,
                                                      "color": (99, 99, 0), "outline": None}),
        ("heal", (14, 20, 28, 72), {"near": [(49, 49, 49), (49, 49, 0)], "tol": 20, "grow": 1}),
        ("heal", (8, 76, 24, 99), {"near": [(49, 49, 49), (49, 49, 0)], "tol": 20, "grow": 1}),
        ("heal", (46, 20, 76, 31), {"near": [(49, 49, 49), (49, 49, 0)], "tol": 20, "grow": 1}),
        ("heal", (60, 56, 77, 100), {"near": [(49, 49, 49), (49, 49, 0)], "tol": 20, "grow": 1}),
        ("text", (13, 20, 28, 74), "ALL TAIWAN", {"base": "tw_label", "angle": 90}),
        ("text", (4, 60, 22, 100), "NIGHT MKT", {"base": "tw_label", "angle": 90}),
        ("text", (44, 20, 79, 31), "FOOD ST.", "tw_label"),
        ("text", (60, 56, 78, 100), "RANKINGS", {"base": "tw_label", "angle": 90})]},
    {"file": "Info/Image/mag01.DAR", "sha1": "bd94c6adb41f", "group": "tw_covers", "ops": [
        ("heal", (1, 3, 79, 28)),
        ("text", (1, 4, 79, 27), "NIGHT MARKET\nSCOOP", {"base": "tw_title", "color": (255, 156, 0),
                                                        "outline": [(99, 0, 0), 1]}),
        ("heal", (4, 82, 77, 98)),
        ("text", (2, 83, 78, 97), "LATEST NEWS", {"base": "tw_head", "color": (99, 99, 255)})]},
    {"file": "Info/Image/mag02.DAR", "sha1": "012223f5b923", "group": "tw_covers", "ops": [
        ("heal", (1, 6, 79, 27)),
        ("text", (1, 6, 79, 27), "TAIWAN\nSNACKS", {"base": "tw_title", "color": (255, 156, 0)}),
        ("heal", (1, 83, 79, 99)),
        ("text", (1, 84, 79, 98), "LATEST NEWS!", {"base": "tw_head", "color": (206, 0, 0)})]},
    {"file": "Info/Image/mag03.DAR", "sha1": "aa9d0bfbd2da", "group": "tw_covers", "ops": [
        ("heal", (1, 6, 79, 27)),
        ("text", (1, 6, 79, 27), "KEELUNG\nEATS", {"base": "tw_title", "color": (255, 255, 255),
                                                  "outline": [(206, 0, 49), 1]}),
        ("heal", (16, 29, 64, 36)),
        ("text", (14, 29, 66, 36), "THIS ISSUE", {"base": "tw_tiny", "color": (255, 255, 255)}),
        ("heal", (1, 37, 52, 45)),
        ("heal", (2, 88, 78, 100)),
        ("text", (2, 89, 78, 99), "BEST LOCAL EATS", {"base": "tw_head", "color": (255, 255, 255)})]},
    {"file": "Info/Image/mag04.DAR", "sha1": "6053ccdf6f68", "group": "tw_covers", "ops": [
        ("heal", (1, 7, 79, 30)),
        ("text", (1, 7, 79, 17), "EAT ALL", {"base": "tw_head", "color": (255, 255, 255),
                                            "outline": [(0, 0, 0), 1]}),
        ("text", (1, 16, 79, 30), "TAIPEI", {"base": "tw_title", "px": 14, "color": (156, 0, 0),
                                            "outline": [(255, 255, 255), 1]}),
        ("heal", (33, 40, 79, 52)),
        ("text", (50, 40, 79, 51), "NEW!", {"base": "tw_head", "color": (255, 255, 255)})]},
    {"file": "Info/Image/mag05.DAR", "sha1": "6c0a7899f2a8", "group": "tw_covers", "ops": [
        ("fill", (7, 5, 73, 16), "edge"),
        ("text", (7, 5, 73, 14), "LANYANG REPORT", {"base": "tw_tiny", "color": (255, 255, 255)}),
        ("heal", (31, 21, 79, 32)),
        ("text", (31, 21, 79, 31), "WORLD NEWS", {"base": "tw_head", "color": (255, 255, 255),
                                                 "outline": [(0, 0, 99), 1]}),
        ("heal", (2, 20, 31, 36))]},
    {"file": "Info/Image/mag06.DAR", "sha1": "7ad02ca0bdc9", "group": "tw_covers", "ops": [
        ("fill", (1, 11, 56, 19), "edge"),
        ("text", (0, 10, 58, 18), "TOP RESTAURANTS", {"base": "tw_tiny", "color": (255, 255, 255)}),
        ("heal", (56, 8, 79, 74)),
        ("text", (56, 8, 79, 74), "EAT DRINK\nMAN WOMAN", {"base": "tw_title", "px": 9, "lh": 10, "angle": 90,
                                                         "color": (255, 255, 255), "outline": [(66, 66, 0), 1]})]},
    {"file": "Info/Image/mag07.DAR", "sha1": "7c64197aaa20", "group": "tw_covers", "ops": [
        ("fill", (4, 4, 40, 13), "edge"),
        ("heal", (16, 41, 51, 90)),
        ("text", (16, 42, 51, 88), "NEWS\nFLASH", {"base": "tw_title", "px": 11, "lh": 13, "angle": 8,
                                                   "color": (206, 255, 49), "outline": [(0, 0, 206), 1]}),
        ("text", (3, 3, 39, 14), "XIMENDING", {"base": "tw_tiny", "color": (0, 0, 0)}),
        ("heal", (56, 26, 79, 78)),
        ("text", (56, 24, 79, 78), "HOT TOPICS", {"base": "tw_title", "px": 10, "angle": 90,
                                                  "color": (255, 99, 206), "outline": [(255, 255, 255), 1]})]},
    {"file": "Info/Image/mag08.DAR", "sha1": "427c871bf681", "group": "tw_covers", "ops": [
        ("fill", (15, 15, 66, 27), "edge"),
        ("text", (14, 15, 67, 27), "TAINAN UP", {"base": "tw_title", "px": 10, "color": (255, 255, 49),
                                                "outline": None}),
        ("heal", (12, 29, 70, 39)),
        ("text", (6, 29, 74, 39), "TAINAN FOOD SERIES!", {"base": "tw_tiny", "color": (255, 255, 255),
                                                         "outline": [(206, 99, 0), 1]})]},
    {"file": "Info/Image/mag09.DAR", "sha1": "2a30c419bde6", "group": "tw_covers", "ops": [
        ("heal", (42, 3, 69, 71)),
        ("heal", (26, 27, 42, 93)),
        ("text", (42, 3, 69, 71), "CITY LIFE", {"base": "tw_title", "px": 13, "angle": 90,
                                               "color": (255, 49, 206), "outline": [(255, 255, 255), 1]}),
        ("text", (26, 27, 42, 88), "BEITOU\nSPECIAL", {"base": "tw_tiny", "lh": 8, "angle": 90,
                                                      "color": (206, 156, 255)})]},
    {"file": "Info/Image/mag10.DAR", "sha1": "5eb2a25aa5db", "group": "tw_covers", "ops": [
        ("heal", (2, 5, 53, 25)),
        ("text", (2, 5, 53, 25), "GOURMET\nSTYLE", {"base": "tw_title", "px": 9, "lh": 9,
                                                   "color": (255, 255, 255), "outline": [(156, 49, 0), 1]}),
        ("fill", (54, 14, 76, 21), "edge"),
        ("text", (53, 13, 77, 22), "MAG", {"base": "tw_tiny", "color": (255, 255, 255)}),
        ("heal", (8, 32, 72, 84), {"near": [(255, 255, 255), (255, 255, 206), (239, 239, 239)], "tol": 40,
                                   "grow": 1}),
        ("text", (9, 33, 70, 84), "EAST COAST\nSPECIAL\nTOP SHOPS\nNEW MENUS",
         {"base": "tw_tiny", "align": "l", "valign": "t", "lh": 11, "color": (255, 255, 255),
          "outline": [(0, 0, 0), 1]})]},
    {"file": "Info/Image/mag11.DAR", "sha1": "f483c1fdb32b", "group": "tw_covers", "ops": [
        ("heal", (37, 10, 75, 92)),
        ("text", (54, 10, 76, 90), "GOURMETISM", {"base": "tw_title", "px": 13, "angle": 90,
                                                 "color": (255, 255, 206), "outline": [(156, 49, 0), 1]}),
        ("text", (38, 30, 54, 92), "ALL-TAIWAN PICKS", {"base": "tw_tiny", "angle": 90,
                                                       "color": (255, 255, 255)})]},
    {"file": "Info/Image/mag12.DAR", "sha1": "2873b5b1db05", "group": "tw_covers", "ops": [
        ("heal", (8, 5, 72, 39)),
        ("text", (6, 5, 74, 39), "SOUTH\nTAIWAN\nCLUB", {"base": "tw_title", "px": 11, "lh": 11,
                                                       "color": (255, 156, 0)})]},
    {"file": "Info/Image/mag13.DAR", "sha1": "e90b58ae29d5", "group": "tw_covers", "ops": [
        ("heal", (7, 35, 73, 46)),
        ("heal", (11, 56, 46, 92), {"near": [(255, 255, 255), (206, 206, 206), (239, 239, 239)], "tol": 50,
                                    "grow": 1}),
        ("text", (12, 57, 46, 92), "TOP 10\nNEW SHOPS\nSET MEALS\nCOUPONS",
         {"base": "tw_tiny", "align": "l", "valign": "t", "lh": 9, "color": (255, 255, 255)}),
        ("text", (5, 35, 75, 46), "EAST SIDE EATS", {"base": "tw_head", "color": (255, 206, 0),
                                                    "outline": [(99, 49, 0), 1]})]},
    {"file": "Info/Image/mag14.DAR", "sha1": "088cf1dc4d5c", "group": "tw_covers", "ops": [
        ("heal", (31, 1, 79, 31)),
        ("text", (28, 1, 80, 31), "GOOD\nEATERS", {"base": "tw_title", "px": 12, "lh": 12,
                                                  "color": (255, 255, 255), "outline": [(0, 0, 0), 1]})]},
    # ---------------------------------------------------------------- floor plans (rt_pvXX frame 1: the property
    # viewer's plan). The only lettering is the room label; frame 0 is a real street photo and stays as it is.
    {"file": "Info/Image/rt_pv01.DAR", "sha1": "ba4c70e7deb3", "frame": 1, "group": "tw_plans", "ops": [
        ("replace", (156, 171, 193, 184), "SHOP", "plan_room", (146, 171, 203, 184))]},
    {"file": "Info/Image/rt_pv02.DAR", "sha1": "b71425146638", "frame": 1, "group": "tw_plans", "ops": [
        ("replace", (155, 157, 192, 170), "SHOP", "plan_room", (145, 157, 202, 170))]},
    {"file": "Info/Image/rt_pv03.DAR", "sha1": "a9c5615f641f", "frame": 1, "group": "tw_plans", "ops": [
        ("replace", (135, 166, 172, 179), "SHOP", "plan_room", (125, 166, 182, 179))]},
    {"file": "Info/Image/rt_pv04.DAR", "sha1": "c3a9b7b184c9", "frame": 1, "group": "tw_plans", "ops": [
        ("replace", (105, 179, 142, 192), "SHOP", "plan_room", (95, 179, 152, 192))]},
    {"file": "Info/Image/rt_pv05.DAR", "sha1": "b114f10a765d", "frame": 1, "group": "tw_plans", "ops": [
        ("replace", (119, 178, 156, 191), "SHOP", "plan_room", (109, 178, 166, 191))]},
    {"file": "Info/Image/rt_pv06.DAR", "sha1": "4e3c83c97484", "frame": 1, "group": "tw_plans", "ops": [
        ("replace", (125, 166, 162, 179), "SHOP", "plan_room", (115, 166, 172, 179))]},
    {"file": "Info/Image/rt_pv07.DAR", "sha1": "3c0627bf3b15", "frame": 1, "group": "tw_plans", "ops": [
        ("replace", (138, 158, 175, 171), "SHOP", "plan_room", (128, 158, 185, 171))]},
    {"file": "Info/Image/rt_pv08.DAR", "sha1": "7d15b3d92171", "frame": 1, "group": "tw_plans", "ops": [
        ("replace", (175, 114, 212, 127), "SHOP", "plan_room", (165, 114, 222, 127))]},
    {"file": "Info/Image/rt_pv09.DAR", "sha1": "49429ad6f094", "frame": 1, "group": "tw_plans", "ops": [
        ("replace", (85, 140, 122, 153), "SHOP", "plan_room", (75, 140, 132, 153))]},
    {"file": "Info/Image/rt_pv10.DAR", "sha1": "75eff012d809", "frame": 1, "group": "tw_plans", "ops": [
        ("replace", (113, 166, 150, 179), "SHOP", "plan_room", (103, 166, 160, 179))]},
    {"file": "Info/Image/rt_pv11.DAR", "sha1": "c0f0555be40d", "frame": 1, "group": "tw_plans", "ops": [
        ("replace", (145, 161, 182, 174), "SHOP", "plan_room", (135, 161, 192, 174))]},
    {"file": "Info/Image/rt_pv12.DAR", "sha1": "248e4d4dc7b5", "frame": 1, "group": "tw_plans", "ops": [
        ("replace", (109, 135, 146, 148), "SHOP", "plan_room", (99, 135, 156, 148))]},
    {"file": "Info/Image/rt_pv13.DAR", "sha1": "346fa880fd17", "frame": 1, "group": "tw_plans", "ops": [
        ("replace", (121, 142, 158, 155), "SHOP", "plan_room", (111, 142, 168, 155))]},
    {"file": "Info/Image/rt_pv14.DAR", "sha1": "502a9a2fd968", "frame": 1, "group": "tw_plans", "ops": [
        ("replace", (95, 108, 132, 121), "SHOP", "plan_room", (85, 108, 142, 121))]},
    # ---------------------------------------------------------------- town scenery (shop lots rt_bkXX, overlays
    # rt_trXX). Signs are re-lettered in English: the lettering is selected by colour (inside a polygon for
    # slanted faces), the face is re-grown, then English text in the sign's own colours ("shear" for isometric
    # walls, "angle": 90 for vertical signs). Shop names are generic English.
    {"file": "Info/Image/RT_BK04.DAR", "sha1": "2f916c2488db", "group": "tw_scenery", "ops": [
        ("face", [[0, -1], [12, -1], [12, 143], [0, 152]], (49, 99, 0)),
        ("text", (0, 2, 12, 142), "CRAM SCHOOL", {"base": "tw_vsign", "color": (255, 255, 255)}),
        ("face", [[0, 159], [17, 171], [17, 199], [0, 188]]),
        ("face", [[26, 40], [94, -11], [94, 16], [26, 66]]),
        ("text", (26, 0, 95, 60), "KANG YUAN\nENGLISH", {"base": "tw_wall", "px": 10, "lh": 11, "shear": -0.74,
                                                        "color": (156, 49, 0)}),
        ("face", [[20, 171], [111, 102], [111, 131], [20, 200]]),
        ("text", (20, 104, 112, 198), "WEI XIANG\nCRAM SCHOOL", {"base": "tw_wall", "px": 10, "lh": 12,
                                                                "shear": -0.75, "color": (239, 239, 239)})]},
    {"file": "Info/Image/rt_BK01.DAR", "sha1": "98b8b0ac2694", "group": "tw_scenery", "ops": [
        ("heal", (0, 18, 16, 150), {"near": [(0, 0, 0), (49, 49, 0), (99, 99, 0), (99, 99, 49)], "tol": 20,
                                    "grow": 1}),
        ("text", (0, 20, 16, 148), "NOODLE HOUSE", {"base": "tw_vsign", "color": (0, 0, 0)}),
        ("heal", (55, 20, 108, 80), {"notnear": [(206, 156, 0), (255, 206, 0), (255, 156, 0), (255, 206, 49)],
                                     "tol": 16, "poly": [[57, 50], [100, 22], [106, 46], [62, 76]]}),
        ("text", (55, 28, 106, 82), "COLA", {"base": "tw_wall", "px": 13, "angle": 40, "color": (206, 49, 49)}),
        ("heal", (100, 0, 172, 46), {"near": [(255, 251, 240), (239, 239, 239), (255, 255, 255), (214, 198, 189)],
                                     "tol": 24, "grow": 1}),
        ("text", (100, 0, 172, 46), "TEL\n3551172", {"base": "tw_wall", "px": 11, "lh": 13, "shear": -0.6,
                                                    "color": (255, 251, 240)})]},
    {"file": "Info/Image/rt_BK10.DAR", "sha1": "99d18a67eff8", "group": "tw_scenery", "ops": [
        ("heal", (38, 0, 92, 80), {"near": [(156, 49, 49), (165, 90, 66)], "tol": 30, "grow": 1, "noise": 14}),
        ("text", (42, 2, 76, 78), "TAROKO", {"base": "tw_carve", "px": 16, "angle": 90})]},
    {"file": "Info/Image/RT_bk09.DAR", "sha1": "40dfdd8d608a", "group": "tw_scenery", "ops": [
        ("heal", (1, 2, 14, 99), {"notnear": [(99, 49, 33), (68, 19, 0)], "tol": 8}),
        ("text", (0, 2, 14, 99), "HOT SPRING", {"base": "tw_vsign", "color": (189, 148, 140)})]},
    {"file": "Info/Image/rt_BK05.DAR", "sha1": "fd7bd0013eba", "group": "tw_scenery", "ops": [
        ("heal", (0, 9, 14, 156), {"near": [(99, 49, 33), (68, 19, 0)], "tol": 20}),
        ("text", (0, 17, 14, 154), "TEA HOUSE", {"base": "tw_vsign", "color": (99, 49, 33)})]},
    # a column of small vertical signs, one per floor
    {"file": "Info/Image/RT_TR04.DAR", "sha1": "5f1b8e8c8f6b", "group": "tw_scenery", "ops": [
        ("face", [[468, -1], [491, -1], [491, 1], [468, 17]], (0, 115, 0)),
        ("face", [[469, 35], [491, 19], [491, 61], [469, 77]]),
        ("text", (469, 25, 490, 71), "CLINIC", {"base": "tw_vsign", "color": (0, 49, 49)}),
        ("face", [[469, 95], [491, 79], [491, 121], [469, 137]]),
        ("text", (469, 85, 490, 131), "TUTOR", {"base": "tw_vsign", "color": (0, 0, 99)}),
        ("face", [[469, 155], [491, 139], [491, 181], [469, 197]]),
        ("text", (469, 145, 490, 191), "BEAUTY", {"base": "tw_vsign", "color": (255, 251, 240)}),
        ("face", [[469, 215], [491, 199], [491, 241], [469, 257]]),
        ("text", (469, 205, 490, 251), "DENTAL", {"base": "tw_vsign", "color": (239, 239, 239)}),
        ("face", [[469, 275], [491, 259], [491, 301], [469, 317]]),
        ("text", (469, 265, 490, 311), "LAWYER", {"base": "tw_vsign", "color": (49, 0, 99)}),
        ("face", [[469, 335], [491, 319], [491, 361], [469, 377]]),
        ("text", (469, 325, 490, 371), "KTV", {"base": "tw_vsign", "color": (206, 206, 49)}),
        ("face", [[469, 395], [491, 379], [491, 421], [469, 437]]),
        ("text", (469, 385, 490, 431), "TEA BAR", {"base": "tw_vsign", "color": (206, 0, 49)}),
        ("face", [[469, 455], [491, 439], [491, 481], [469, 497]], (49, 49, 206)),
        ("text", (469, 445, 490, 480), "SPA", {"base": "tw_vsign", "color": (206, 206, 49)})]},
    # roof billboard of a Zhongli eatery (thick meat soup, 35 dollars)
    {"file": "Info/Image/rt_TR01.DAR", "sha1": "9cebc190c33b", "group": "tw_scenery", "ops": [
        ("tile", (456, 0, 640, 250), {"notnear": [(189, 0, 0), (255, 251, 240), (140, 0, 0), (189, 82, 90),
                                                  (231, 189, 173), (206, 49, 49), (239, 239, 239), (247, 222, 206),
                                                  (214, 140, 115), (255, 206, 206), (214, 198, 189), (206, 0, 49),
                                                  (255, 189, 165), (189, 140, 115), (247, 156, 123)],
                                      "tol": 4, "grow": 1,
                                      "poly": [[462, 3], [507, 3], [636, 109], [636, 244], [462, 128]]},
         [[4, 3], [4, -9]]),
        ("text", (466, 14, 630, 96), "ZHONGLI", {"base": "tw_wall", "px": 24, "shear": 0.75, "color": (0, 0, 0)}),
        ("text", (466, 40, 640, 150), "MEAT SOUP", {"base": "tw_wall", "px": 22, "shear": 0.75,
                                                   "color": (0, 156, 206)}),
        ("text", (470, 100, 620, 215), "NT$35", {"base": "tw_wall", "px": 30, "shear": 0.75, "color": (0, 0, 0)}),
        ("heal", (420, 405, 442, 480), {"near": [(189, 82, 90), (206, 49, 49), (189, 0, 0), (156, 49, 49)],
                                        "tol": 30, "grow": 1}),
        ("text", (420, 405, 442, 480), "HOTEL", {"base": "tw_vsign", "color": (189, 82, 90)})]},
    # the Jiaoxi hot-spring stone
    {"file": "Info/Image/rt_TR05.DAR", "sha1": "6b3b3d93e311", "group": "tw_scenery", "ops": [
        ("heal", (526, 240, 640, 378), {"near": [(156, 49, 49), (165, 90, 66)], "tol": 30, "grow": 1,
                                        "noise": 14}),
        ("text", (538, 252, 640, 368), "JIAOXI\nHOT\nSPRING", {"base": "tw_carve", "px": 22, "lh": 26})]},
    {"file": "Info/Image/rt_TR10.DAR", "sha1": "c437b7f187f8", "group": "tw_scenery", "ops": [
        ("heal", (530, 190, 640, 312), {"notnear": [(165, 90, 66), (181, 107, 90), (156, 49, 49), (123, 99, 82),
                                                    (156, 107, 99), (173, 123, 107)], "tol": 10, "noise": 10,
                                        "poly": [[540, 196], [640, 248], [640, 302], [540, 243]]}),
        ("text", (542, 200, 640, 300), "TAROKO\nHOTEL", {"base": "tw_wall", "px": 14, "lh": 18, "shear": 0.53,
                                                        "color": (239, 239, 239)})]},
    {"file": "Info/Image/rt_bk03.DAR", "sha1": "9b5e92778acb", "group": "tw_scenery", "ops": [
        ("face", [[20, 110], [101, 52], [101, 89], [20, 146]], (165, 156, 156)),
        ("text", (22, 62, 100, 138), "TEMPURA", {"base": "tw_wall", "px": 14, "shear": -0.71, "color": (140, 0, 0)}),
        ("face", [[89, -1], [120, -1], [120, 18], [89, 40]], (0, 0, 173)),
        ("text", (90, 0, 120, 32), "INN", {"base": "tw_wall", "px": 12, "shear": -0.71, "color": (239, 239, 239)})]},
    {"file": "Info/Image/rt_bk02.DAR", "sha1": "3b6d3453962c", "group": "tw_scenery", "ops": [
        ("face", [[475, 18], [547, 71], [547, 102], [475, 49]]),
        ("text", (475, 18, 547, 100), "KUO FISH\nBALLS", {"base": "tw_wall", "font": "Arial", "bold": True, "px": 13, "lh": 12, "shear": 0.75,
                                                        "color": (239, 239, 239)}),
        ("face", [[550, 76], [640, 143], [640, 170], [550, 104]]),
        ("text", (552, 80, 638, 164), "SQUID SOUP", {"base": "tw_wall", "px": 13, "shear": 0.73,
                                                     "color": (49, 49, 206)}),
        ("face", [[411, -1], [455, -1], [472, 13], [472, 46]]),
        ("text", (434, 0, 472, 40), "MEAT\nBALLS", {"base": "tw_wall", "font": "Arial", "bold": True, "px": 10, "lh": 10, "shear": 0.73,
                                                    "color": (206, 49, 49)})]},
    {"file": "Info/Image/rt_bk06.DAR", "sha1": "4dee4e68ece4", "group": "tw_scenery", "ops": [
        ("face", [[0, -1], [16, -1], [16, 84], [0, 95]]),
        ("text", (0, 4, 16, 86), "NOODLES", {"base": "tw_vsign", "color": (115, 0, 0)}),
        ("face", [[17, 122], [95, 67], [95, 97], [17, 154]]),
        ("text", (17, 68, 96, 148), "CANTON\nKITCHEN", {"base": "tw_wall", "px": 11, "lh": 12, "shear": -0.7,
                                                       "color": (156, 49, 49)}),
        ("face", [[0, 112], [13, 122], [13, 152], [0, 143]]),
        ("text", (0, 114, 13, 150), "BBQ", {"base": "tw_vsign", "color": (156, 49, 49)}),
        ("face", [[411, -1], [455, -1], [472, 13], [472, 46]]),
        ("text", (434, 0, 472, 40), "SPRING\nROLLS", {"base": "tw_wall", "font": "Arial", "bold": True, "px": 10, "lh": 10, "shear": 0.73,
                                                      "color": (206, 0, 49)}),
        ("face", [[475, 18], [547, 71], [547, 102], [475, 49]]),
        ("text", (475, 18, 547, 100), "SHANGHAI\nTOFU", {"base": "tw_wall", "font": "Arial", "bold": True, "px": 13, "lh": 12, "shear": 0.75,
                                                       "color": (239, 239, 239)}),
        ("face", [[550, 76], [640, 143], [640, 170], [550, 104]]),
        ("text", (552, 80, 638, 164), "PAPAYA MILK", {"base": "tw_wall", "px": 13, "shear": 0.73,
                                                      "color": (206, 49, 49)})]},
    {"file": "Info/Image/rt_bk07.DAR", "sha1": "6472a938c589", "group": "tw_scenery", "ops": [
        ("heal", (1, 2, 45, 144), {"notnear": [(255, 206, 49), (206, 156, 49), (206, 206, 49), (156, 156, 49)],
                                   "tol": 8}),
        ("text", (2, 4, 45, 142), "WANNIAN", {"base": "tw_wall", "px": 30, "angle": 90, "color": (206, 0, 49)}),
        ("heal", (342, 0, 394, 72), {"near": [(214, 198, 189), (206, 206, 255), (189, 181, 165), (189, 148, 140),
                                              (239, 239, 239), (255, 251, 240)], "tol": 20, "grow": 1}),
        ("text", (346, 2, 392, 70), "CINEMA", {"base": "tw_wall", "px": 14, "angle": 90, "color": (214, 198, 189)}),
        # movie poster title
        ("heal", (420, 20, 630, 230), {"near": [(206, 99, 49), (255, 156, 49), (255, 99, 0), (206, 49, 0),
                                                (255, 206, 99), (239, 156, 99), (206, 49, 49), (255, 173, 107),
                                                (206, 0, 49), (255, 49, 0)], "tol": 20, "grow": 2, "noise": 12,
                                       "poly": [[425, 22], [480, 22], [628, 190], [628, 230], [570, 230], [425, 72]]}),
        ("text", (430, 40, 625, 225), "IRON BLOOD\nALLIANCE II", {"base": "tw_wall", "px": 20, "lh": 26,
                                                                 "shear": 0.9, "color": (255, 156, 49),
                                                                 "outline": [(66, 0, 0), 1]})]},
    {"file": "Info/Image/rt_bk08.DAR", "sha1": "2f1815c84e07", "group": "tw_scenery", "ops": [
        ("heal", (142, 30, 158, 101), {"near": [(49, 49, 156), (99, 99, 156), (0, 49, 206), (99, 49, 156),
                                                (0, 0, 173)], "tol": 24, "grow": 1}),
        ("text", (142, 32, 158, 100), "CAFE", {"base": "tw_vsign", "color": (49, 49, 156)}),
        ("heal", (0, 30, 7, 102), {"notnear": [(0, 0, 206), (0, 0, 255), (49, 49, 206), (0, 49, 206)], "tol": 30})]},
    {"file": "Info/Image/rt_bk12.DAR", "sha1": "6b7dfdea8583", "group": "tw_scenery", "ops": [
        ("heal", (340, 0, 500, 114), {"poly": [[362, 1], [400, 1], [489, 66], [494, 84], [484, 106], [362, 20]]}),
        ("text", (362, 0, 494, 94), "CAESAR PARK\nHOTEL", {"base": "tw_wall", "px": 13, "lh": 15, "shear": 0.72,
                                                           "color": (140, 140, 82)})]},
    {"file": "Info/Image/rt_bk02.DAR", "sha1": "3b6d3453962c", "group": "tw_scenery", "ops": [
        ("heal", (24, 176, 42, 210), {"near": [(239, 239, 239), (255, 251, 240), (214, 198, 189), (247, 222, 206),
                                               (255, 173, 132)], "tol": 40, "grow": 1})]},
    {"file": "Info/Image/rt_tr02.DAR", "sha1": "a01a3278bb38", "group": "tw_scenery", "ops": [
        ("face", [[406, 398], [515, 479], [515, 481], [470, 481], [406, 431]], (255, 251, 240)),
        ("text", (410, 406, 480, 480), "SNACKS", {"base": "tw_wall", "px": 14, "shear": 0.74,
                                                 "color": (239, 0, 0)})]},
    {"file": "Info/Image/rt_tr03.DAR", "sha1": "615071c66a29", "group": "tw_scenery", "ops": [
        ("face", [[366, 405], [466, 479], [466, 481], [416, 481], [366, 438]], (255, 251, 240)),
        ("text", (364, 410, 432, 480), "SUB\nSANDWICH", {"base": "tw_wall", "font": "Arial", "bold": True, "px": 12, "lh": 12, "shear": 0.74,
                                                       "color": (239, 0, 0)})]},
    {"file": "Info/Image/rt_tr06.DAR", "sha1": "f6e4eb8e3dbd", "group": "tw_scenery", "ops": [
        ("heal", (498, 90, 640, 342), {"notnear": [(206, 49, 49), (189, 82, 90), (156, 49, 49), (198, 107, 74), (189, 0, 0), (206, 0, 49), (165, 90, 66)], "tol": 10, "grow": 1, "noise": 22,
                                        "poly": [[503, 126], [640, 219], [640, 346], [503, 263]]}),
        ("text", (504, 130, 640, 320), "KING\nOF FUN", {"base": "tw_wall", "px": 26, "lh": 32, "shear": 0.5,
                                                       "color": (49, 0, 255), "outline": [(239, 239, 239), 1]}),
        ("heal", (410, 270, 460, 480), {"notnear": [(206, 49, 49), (189, 82, 90), (156, 49, 49), (198, 107, 74), (189, 0, 0), (206, 0, 49), (165, 90, 66)], "tol": 10, "grow": 1, "noise": 22,
                                        "poly": [[414, 304], [457, 287], [457, 480], [414, 480]]}),
        ("text", (414, 306, 457, 478), "KARAOKE", {"base": "tw_wall", "px": 22, "angle": 90, "color": (0, 0, 115)})]},
    {"file": "Info/Image/rt_tr07.DAR", "sha1": "1821744f30a9", "group": "tw_scenery", "ops": [
        ("heal", (446, 236, 596, 404), {"near": [(255, 251, 240), (239, 239, 239), (214, 198, 189), (189, 181, 165),
                                                 (165, 156, 156), (160, 160, 164), (123, 123, 107), (247, 222, 206),
                                                 (189, 148, 140)], "tol": 12, "grow": 2, "noise": 16,
                                        "poly": [[447, 222], [458, 222], [599, 328], [599, 420], [516, 415], [447, 365]]}),
        ("text", (450, 240, 594, 400), "NOW\nSHOWING", {"base": "tw_wall", "px": 18, "lh": 24, "shear": 0.75,
                                                       "color": (255, 251, 240)})]},
    {"file": "Info/Image/rt_tr08.DAR", "sha1": "a488975d740e", "group": "tw_scenery", "ops": [
        ("heal", (466, 300, 640, 480), {"notnear": [(206, 49, 49), (189, 82, 90), (156, 49, 49), (198, 107, 74), (189, 0, 0), (206, 0, 49), (165, 90, 66)], "tol": 10, "grow": 1, "noise": 22,
                                        "poly": [[479, 327], [640, 446], [640, 480], [479, 480]]}),
        ("text", (482, 336, 632, 478), "XIAOBEI\nNIGHT MARKET", {"base": "tw_wall", "px": 15, "lh": 18,
                                                                "shear": 0.74, "color": (239, 239, 239)}),
        ("text", (481, 384, 571, 476), "SNACKS\n& BETEL NUT", {"base": "tw_wall", "px": 11, "lh": 14, "shear": 0.74,
                                                             "color": (255, 206, 0)})]},
    {"file": "Info/Image/rt_tr14.DAR", "sha1": "7af10ff0a70c", "group": "tw_scenery", "ops": [
        ("tile", (500, 360, 640, 480), {"notnear": [(0, 49, 156), (49, 49, 156), (255, 251, 240), (99, 99, 99),
                                                    (123, 123, 107), (49, 49, 99), (99, 156, 206), (247, 222, 206),
                                                    (189, 189, 148), (206, 206, 255), (164, 200, 240), (0, 0, 115)],
                                        "tol": 6, "grow": 1,
                                        "poly": [[500, 364], [640, 441], [640, 480], [500, 480]]}, [[0, 4], [4, 3]]),
        ("text", (502, 380, 640, 480), "TAILOR\nKING", {"base": "tw_wall", "px": 20, "lh": 24, "shear": 0.55,
                                                       "color": (255, 206, 0), "outline": [(156, 99, 0), 1]})]},
]

PIXEL_FONTS = {
    "icon9": {
        "B": ["###.", "##.#", "##.#", "##.#", "###.", "##.#", "##.#", "##.#", "###."],
        "I": ["##", "##", "##", "##", "##", "##", "##", "##", "##"],
        "S": [".###", "##..", "##..", "##..", ".##.", "..##", "..##", "..##", "###."],
        "T": ["####", ".##.", ".##.", ".##.", ".##.", ".##.", ".##.", ".##.", ".##."],
        "R": ["###.", "##.#", "##.#", "##.#", "###.", "##.#", "##.#", "##.#", "##.#"],
        "O": [".##.", "##.#", "##.#", "##.#", "##.#", "##.#", "##.#", "##.#", ".##."],
    },
    "icon5": {
        "B": ["##.", "#.#", "##.", "#.#", "##."],
        "I": ["#", "#", "#", "#", "#"],
        "S": [".##", "#..", ".#.", "..#", "##."],
    },
    "icon4": {
        "T": ["###", ".#.", ".#.", ".#."],
        "R": ["##.", "#.#", "##.", "#.#"],
        "O": ["###", "#.#", "#.#", "###"],
    },
}

ICONS = [
    {"id": 1, "sha1": "2ac7ac26f966", "sha1_en": "1f4eed5cdf40", "ops": [  # 32x32, 16 colours
        ("recolor", (2, 11, 30, 22), {"near": (255, 0, 0), "tol": 10}, (255, 255, 0)),
        ("pixels", 2, 12, "BISTRO", "icon9", (255, 0, 0))]},
    {"id": 2, "sha1": "7e1cce211596", "sha1_en": "8df12a4988ab", "ops": [  # 16x16: THE bar + katakana -> BIS / TRO
        ("recolor", (2, 3, 14, 13), {"near": (255, 0, 0), "tol": 10}, (255, 255, 0)),
        ("pixels", 4, 3, "BIS", "icon5", (255, 0, 0)),
        ("pixels", 3, 9, "TRO", "icon4", (255, 0, 0))]},
]

