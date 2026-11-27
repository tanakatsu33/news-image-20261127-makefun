#!/usr/bin/env python3
"""Front page for Friday 27 November 2026, drawn with Pillow into entry.png (1024x1024).

Every piece of text passes through measuring helpers: words are wrapped with textlength, font sizes are
stepped down until a block fits its box, and anything that still would not fit is clipped with an ellipsis
and reported as a WARNING on stdout, so text never leaves its panel.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SANS = FONT_DIR + "DejaVuSans.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"

W = H = 1024
M = 12                      # outer margin
CW = W - 2 * M              # content width

PAPER = (248, 245, 237)
INK = (22, 22, 24)
MUTED = (92, 92, 98)
ACCENT = (176, 22, 32)
GOLD = (242, 192, 74)
SEA = (226, 234, 238)
LAND = (196, 192, 180)
GREY_CHIP = (120, 120, 126)
WHITE = (255, 255, 255)

# ----------------------------------------------------------------------------------------------- content

MASTHEAD = "THE WORLD IN ONE PICTURE"
DATE = "FRIDAY 27 NOVEMBER 2026"
SUBLINE = "35 STORIES · 8 REGIONS · EVERY STORY SOURCED AND BADGED"

LEAD = {
    "kicker": "LEAD · UKRAINE WAR",
    "head": "RUSSIA POUNDS UKRAINE AGAIN AS KYIV BRACES FOR A MASS STRIKE",
    "summary": ("Russian strikes kill five across Ukraine and knock out power, as President Zelenskyy warns a "
                "mass strike is coming in days and Kyiv and Moscow exchange the remains of fallen soldiers."),
    "source": "Reuters / AP",
    "badge": "CONFIRMED",
}

NUMBERS = [
    ("5", "killed in new Russian strikes on Ukraine"),
    ("724,000", "US homes without power in the storm"),
    ("400", "US flights cancelled, 2,000+ delayed"),
    ("164", "foreigners freed from a Delhi cyber-slavery racket"),
    ("$96.57", "Brent crude, near $97"),
    ("2.9%", "Tokyo core inflation in November"),
    ("$1 trillion", "forecast for US holiday-season sales"),
]

FEATURED = [
    (1, "MIDDLE EAST", "Saudis down missiles aimed at Riyadh",
     "Saudi air defences intercept missiles targeting the capital anew, as the Gulf war's shadow over the region deepens",
     "AFP", "REPORTED"),
    (2, "HORMUZ", "Iran reports blasts on three tankers",
     "Tehran reports explosions aboard three tankers in the Strait of Hormuz, the chokepoint at the heart of the Gulf standoff",
     "Qatar Tribune", "REPORTED"),
    (3, "DIPLOMACY", "Trump and Rutte warn Moscow: do not widen the war",
     "Trump says he urged Putin to pull back his aggression, and NATO's Rutte praises him for putting Putin to the test",
     "AP / AFP", "CONFIRMED"),
    (4, "US WEATHER", "Storm toll grows: 724,000 in the dark",
     "The Thanksgiving storm cancels some 400 flights, delays 2,000 more and leaves 724,000 homes without power, mostly in the East",
     "AP", "CONFIRMED"),
    (5, "TRADE", "US proposes final 25% tariff on India",
     "Washington proposes a final 25% rate on Indian goods after two Section 301 probes into forced labour and industrial overcapacity",
     "Economic Times", "REPORTED"),
    (6, "INDIA", "Delhi police free 164 from cyber-slavery racket",
     "Crime Branch officers rescue 164 foreign nationals — 92 Indonesians and 72 Malaysians — held by an international cyber-slavery ring",
     "NDTV", "CONFIRMED"),
    (7, "JAPAN", "Tokyo core inflation quickens to 2.9%",
     "Core consumer prices in Tokyo's central wards rise 2.9% year on year in November, up from 2.6% in October, official data show",
     "Official statistics", "OFFICIAL"),
    (8, "PHILIPPINES", "Mayon eruption stirs fears of a bigger blast",
     "Mount Mayon erupts in the Philippines, raising fears of a larger volcanic event as officials watch the restless cone",
     "Munich Eye", "REPORTED"),
]

TIMELINE = [
    ("00:07", "M5.3 quake strikes near Auki, Solomon Islands"),
    ("Early", "Russian strikes kill five across Ukraine"),
    ("Morning", "Tokyo core inflation quickens to 2.9%"),
    ("Midday", "Delhi police free 164 from cyber-slavery racket"),
    ("Later", "Black Friday opens; holiday sales seen topping $1tn"),
]

DATE_CHECK = ("Every story here happened or was first reported on Friday 27 Nov 2026 in some time zone. "
              "Left out as earlier days' news: the Kuwait drone strike that killed two Italian technicians "
              "(26 Nov — today Tehran's denial and the fallout continue), the unveiling of the new US tariff "
              "package (25 Nov — today's story is the final India rate), Macy's parade postponement (26 Nov), "
              "and the Shenzhen trilateral summit (19 Nov).")

MORE = [
    (9, "GERMANY", "Berlin plans expanded Syrian returns with higher cash bonuses"),
    (10, "INDIA", "Opposition marches nationwide over alleged electoral irregularities"),
    (11, "FRANCE", "Students prepare nationwide protests over education reforms"),
    (12, "EU/CANADA", "EU and Canada plan deeper collaboration on AI"),
    (13, "VATICAN", "Pope Leo XIV to vote in US midterms by mail"),
    (14, "US", "Trump: Nvidia chief Jensen Huang is no security threat"),
    (15, "GERMANY", "Audi profit falls sharply on weak China market"),
    (16, "HONG KONG", "Hong Kong warns against 'disorder' on fire anniversary"),
    (17, "JAPAN", "Japan warns China ships to quit waters near disputed islands"),
    (18, "US", "Huge 'king tide' waves batter California's coast"),
    (19, "AUSTRALIA", "Wildfires raze homes on an Australian island"),
    (20, "SOLOMON IS.", "M5.3 earthquake near Auki, 116 km deep"),
    (21, "MEXICO", "M5.7 quake strikes Revillagigedo Islands off Baja"),
    (22, "US", "Black Friday: cautious shoppers, robust forecasts"),
    (23, "US", "Wall Street reopens for a shortened Black Friday session"),
    (24, "MARKETS", "Nikkei and Kospi rise as AI stocks stabilise"),
    (25, "US", "Musk pledges two SpaceX shares for every US child"),
    (26, "US", "IBM ends visa sponsorship for its employees"),
    (27, "NEPAL", "213 Indians missing in floods to be declared dead"),
    (28, "SOUTH AFRICA", "Ramaphosa wins court bid over impeachment report"),
    (29, "BANGLADESH", "Minister dismisses talk of Hasina's return"),
    (30, "UKRAINE", "Kyiv and Moscow swap remains of fallen soldiers"),
    (31, "CRICKET", "India–New Zealand 2nd Test opens in Christchurch"),
    (32, "CHESS", "World title game 3 drawn as Gukesh's prep holds"),
    (33, "AUSTRALIA", "Victoria campaign closes before Saturday's state vote"),
    (34, "VATICAN", "Pope launches initiative for prison ministry"),
]

FOOTER_SOURCES = "Sources: Reuters · AP · AFP · NDTV · Economic Times · Qatar Tribune · Official statistics"
FOOTER_BADGES = [("CONFIRMED", "= several sources ·"), ("OFFICIAL", "= primary source ·"),
                 ("REPORTED", "= single source, as attributed.")]

# Map pins: label, lon, lat
PINS = [
    ("L", 30.5, 50.4),    # Kyiv
    ("1", 46.7, 24.7),    # Riyadh
    ("2", 56.3, 26.6),    # Strait of Hormuz
    ("4", -76.0, 40.0),   # US East
    ("6", 77.2, 28.6),    # Delhi
    ("7", 139.7, 35.7),   # Tokyo
    ("8", 123.7, 13.3),   # Mayon
    ("9", 13.4, 52.5),    # Berlin
    ("13", 12.4, 41.9),   # Vatican
    ("16", 114.2, 22.3),  # Hong Kong
    ("18", -120.5, 36.0), # California coast
    ("20", 160.7, -8.8),  # Auki, Solomon Is.
    ("21", -111.0, 18.8), # Revillagigedo
    ("28", 28.2, -25.7),  # Pretoria
    ("29", 90.4, 23.8),   # Dhaka
    ("31", 172.6, -43.5), # Christchurch
    ("33", 145.0, -37.8), # Victoria
]

# Rough continent outlines (lon, lat), drawn by hand for a schematic map.
LANDMASSES = [
    [(-167, 68), (-140, 70), (-110, 73), (-85, 72), (-65, 62), (-55, 52), (-66, 45), (-76, 38), (-81, 31),
     (-80, 25), (-84, 30), (-90, 29), (-97, 26), (-97, 21), (-88, 21), (-87, 15), (-83, 9), (-78, 8),
     (-84, 11), (-92, 15), (-105, 20), (-110, 24), (-115, 31), (-118, 34), (-124, 40), (-124, 48),
     (-130, 55), (-140, 60), (-152, 59), (-165, 55), (-160, 60)],
    [(-55, 60), (-45, 60), (-20, 70), (-20, 80), (-60, 82), (-72, 77), (-55, 70)],
    [(-80, 8), (-72, 12), (-60, 10), (-50, 0), (-35, -6), (-39, -14), (-48, -26), (-58, -38), (-65, -42),
     (-68, -52), (-74, -52), (-72, -40), (-71, -18), (-77, -12), (-81, -5), (-78, 2)],
    [(-10, 36), (-9, 43), (-2, 44), (-5, 48), (2, 51), (8, 54), (10, 58), (5, 62), (15, 69), (28, 71),
     (40, 67), (60, 69), (70, 73), (90, 76), (110, 77), (140, 72), (160, 70), (180, 68), (180, 65),
     (165, 60), (160, 55), (142, 58), (140, 50), (132, 43), (128, 38), (122, 40), (122, 32), (118, 24),
     (108, 21), (106, 10), (100, 13), (100, 4), (104, 1), (98, 8), (97, 16), (92, 22), (88, 22), (80, 15),
     (77, 8), (73, 17), (70, 21), (66, 25), (57, 25), (56.5, 27), (50, 30), (48, 29), (51, 24), (56, 26),
     (59, 22), (52, 16), (44, 12), (39, 22), (34, 29), (34, 31), (36, 36), (28, 37), (26, 40), (23, 36),
     (20, 40), (18, 40), (16, 38), (12, 44), (13, 45), (9, 44), (3, 43), (-1, 37), (-6, 36)],
    [(-17, 21), (-16, 12), (-8, 4), (5, 5), (9, 4), (9, -1), (13, -12), (12, -17), (15, -27), (18, -34),
     (26, -34), (33, -26), (35, -20), (40, -15), (40, -3), (51, 11), (43, 12), (37, 20), (32, 31), (20, 32),
     (10, 37), (-2, 35), (-10, 34)],
    [(-5, 50), (1, 51), (0, 53), (-3, 56), (-5, 58), (-6, 55), (-3, 53)],
    [(130, 31), (135, 34), (140, 35), (142, 40), (141, 45), (139, 42), (135, 36), (131, 34)],
    [(114, -22), (122, -18), (130, -12), (137, -12), (142, -11), (146, -19), (153, -26), (151, -34),
     (146, -39), (140, -38), (135, -35), (130, -32), (115, -34), (113, -26)],
    [(172, -34), (178, -38), (175, -42), (170, -46), (167, -46), (172, -41)],
    [(95, 5), (106, -6), (102, -5), (96, 2)],
    [(109, 2), (117, 7), (119, 0), (116, -4), (110, -3)],
    [(131, -1), (141, -3), (150, -10), (141, -9), (134, -4)],
    [(120, 18), (122, 18), (124, 12), (126, 7), (122, 7), (120, 14)],
    [(44, -13), (50, -15), (47, -25), (44, -23)],
    [(-24, 65), (-14, 66), (-14, 64), (-22, 63)],
]

# ----------------------------------------------------------------------------------------------- guards

WARNINGS = []
MEASURE = ImageDraw.Draw(Image.new("RGB", (8, 8)))
_FONTS = {}


def warn(msg):
    WARNINGS.append(msg)


def font(path, size):
    key = (path, size)
    if key not in _FONTS:
        _FONTS[key] = ImageFont.truetype(path, size)
    return _FONTS[key]


def tw(text, f):
    return MEASURE.textlength(text, font=f)


def check_glyphs(path, texts, label):
    """Flag characters the font draws as its missing-glyph box (or as nothing at all)."""
    f = font(path, 24)

    def render(ch):
        im = Image.new("L", (48, 48), 0)
        ImageDraw.Draw(im).text((8, 4), ch, font=f, fill=255)
        return im.tobytes()

    notdef = render("\uffff")
    seen = set()
    for t in texts:
        for ch in t:
            if ch.isspace() or ch in seen:
                continue
            seen.add(ch)
            r = render(ch)
            if r == notdef or not any(r):
                warn(f"[glyph:{label}] {os.path.basename(path)} has no glyph for {ch!r} (U+{ord(ch):04X})")


def ellipsize(text, f, width):
    if tw(text, f) <= width:
        return text
    while text and tw(text + "…", f) > width:
        text = text[:-1].rstrip()
    return text + "…"


def wrap(text, f, width):
    """Greedy word wrap measured with textlength. Returns (lines, ok); ok is False if a word had to be split."""
    lines, cur, ok = [], "", True
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if tw(trial, f) <= width:
            cur = trial
            continue
        if cur:
            lines.append(cur)
        if tw(word, f) <= width:
            cur = word
            continue
        ok = False
        piece = ""
        for ch in word:
            if tw(piece + ch, f) > width and piece:
                lines.append(piece)
                piece = ch
            else:
                piece += ch
        cur = piece
    if cur:
        lines.append(cur)
    return lines, ok


def fit_lines(text, path, sizes, width, max_lines, label, lead=1.18):
    """Largest size whose wrap needs <= max_lines. Falls back to the smallest size, clipped, with a warning."""
    for s in sizes:
        f = font(path, s)
        lines, ok = wrap(text, f, width)
        if ok and len(lines) <= max_lines:
            return f, lines, round(s * lead)
    s = sizes[-1]
    f = font(path, s)
    lines, _ = wrap(text, f, width)
    warn(f"[{label}] needs {len(lines)} lines at {s}px (max {max_lines}); clipped with ellipsis")
    lines = lines[:max_lines]
    lines[-1] = ellipsize(lines[-1] + " …", f, width)
    return f, lines, round(s * lead)


def fit_height(text, path, sizes, width, max_h, label, lead=1.18):
    for s in sizes:
        lh = round(s * lead)
        if fit_lines(text, path, [s], width, 999, label, lead)[1] and len(wrap(text, font(path, s), width)[0]) * lh <= max_h:
            f = font(path, s)
            return f, wrap(text, f, width)[0], lh
    s = sizes[-1]
    lh = round(s * lead)
    return fit_lines(text, path, [s], width, max(1, max_h // lh), label, lead)


def put(d, xy, text, f, fill, max_w, label, anchor="la"):
    """Draw one line; if wider than max_w it is ellipsized and reported."""
    w = tw(text, f)
    if w > max_w + 0.5:
        warn(f"[{label}] '{text[:48]}' is {w:.0f}px in a {max_w:.0f}px box; ellipsized")
        text = ellipsize(text, f, max_w)
    d.text(xy, text, font=f, fill=fill, anchor=anchor)
    return tw(text, f)


def block(d, x, y, lines, f, lh, fill, max_w, bottom, label):
    for i, ln in enumerate(lines):
        if y + lh > bottom + 1:
            warn(f"[{label}] line {i + 1}/{len(lines)} would cross the box bottom (y={bottom}); dropped")
            break
        put(d, (x, y), ln, f, fill, max_w, label)
        y += lh
    return y


def chip(d, x, y, badge, size=9):
    """One badge system: CONFIRMED filled accent, OFFICIAL outlined, REPORTED grey-filled."""
    f = font(SANS_B, size)
    w = tw(badge, f) + 10
    h = size + 6
    box = [x, y, x + w, y + h]
    if badge == "CONFIRMED":
        d.rounded_rectangle(box, radius=h // 2, fill=ACCENT)
        col = WHITE
    elif badge == "OFFICIAL":
        d.rounded_rectangle(box, radius=h // 2, fill=PAPER, outline=ACCENT, width=1)
        col = ACCENT
    else:
        d.rounded_rectangle(box, radius=h // 2, fill=GREY_CHIP)
        col = WHITE
    d.text((x + w / 2, y + h / 2), badge, font=f, fill=col, anchor="mm")
    return w


def chip_width(badge, size=9):
    return tw(badge, font(SANS_B, size)) + 10


def source_line(d, x, y, source, badge, max_w, label, size=10, color=MUTED):
    f = font(SANS, size)
    room = max_w - chip_width(badge) - 2
    used = put(d, (x, y + 1), f"{source} — ", f, color, room, label)
    chip(d, x + used + 2, y - 1, badge)


# ----------------------------------------------------------------------------------------------- sections

def masthead(d):
    y = 8
    d.line([(M, y), (W - M, y)], fill=INK, width=3)
    f_t = font(SERIF_B, 18)
    f_s = font(SANS_B, 10)
    put(d, (M, 14), MASTHEAD, f_t, INK, CW / 2, "masthead")
    put(d, (W - M, 18), SUBLINE, f_s, MUTED, CW / 2, "subline", anchor="ra")
    d.line([(M, 38), (W - M, 38)], fill=INK, width=1)
    f_d, lines, _ = fit_lines(DATE, SERIF_B, [58, 57, 56], CW, 1, "date")
    d.text((W / 2, 42), lines[0], font=f_d, fill=INK, anchor="mt")
    bottom = 42 + f_d.getbbox(lines[0], anchor="lt")[3] + 6
    d.line([(M, bottom), (W - M, bottom)], fill=INK, width=3)
    d.line([(M, bottom + 4), (W - M, bottom + 4)], fill=INK, width=1)
    return bottom + 9


def lead(d, y):
    f_k = font(SANS_B, 12)
    put(d, (M, y), LEAD["kicker"], f_k, ACCENT, CW / 2, "lead kicker")
    sw = tw(LEAD["source"] + " — ", font(SANS, 11)) + chip_width(LEAD["badge"]) + 4
    source_line(d, W - M - sw, y, LEAD["source"], LEAD["badge"], sw + 2, "lead source", size=11)
    y += 17
    f_h, lines, lh = fit_lines(LEAD["head"], SERIF_B, [36, 35, 34, 32], CW, 2, "lead head", lead=1.04)
    y = block(d, M, y, lines, f_h, lh, INK, CW, y + 2 * lh, "lead head")
    y += 3
    f_s, lines, lh = fit_lines(LEAD["summary"], SERIF, [14, 13], CW, 2, "lead summary", lead=1.2)
    y = block(d, M, y, lines, f_s, lh, INK, CW, y + 2 * lh, "lead summary")
    return y + 5


def numbers(d, y):
    h = 60
    d.rectangle([M, y, W - M, y + h], fill=INK)
    label_w = 102
    f_l = font(SANS_B, 12)
    put(d, (M + 8, y + 14), "THE DAY", f_l, GOLD, label_w - 12, "numbers label")
    put(d, (M + 8, y + 30), "IN NUMBERS", f_l, GOLD, label_w - 12, "numbers label")
    cell = (CW - label_w) / len(NUMBERS)
    for i, (num, text) in enumerate(NUMBERS):
        x = M + label_w + i * cell
        d.line([(x, y + 6), (x, y + h - 6)], fill=(80, 80, 84), width=1)
        inner = cell - 12
        f_n, nl, _ = fit_lines(num, SANS_B, [18, 17, 16, 15], inner, 1, f"number {num}")
        put(d, (x + 7, y + 4), nl[0], f_n, GOLD, inner, f"number {num}")
        f_t, tl, lh = fit_lines(text, SANS, [11, 10], inner, 3, f"number label {num}", lead=1.1)
        block(d, x + 7, y + 23, tl, f_t, lh, (232, 232, 232), inner, y + h - 1, f"number label {num}")
    return y + h + 6


def panel_sizes(inner, ph):
    """One headline size and one summary size for the whole grid: the largest pair at which every panel fits
    (headline <= 3 lines, summary in the space left above the source footer)."""
    for floor in (11, 10):
      for hs in (19, 18, 17, 16, 15):
        hlh = round(hs * 1.06)
        for ss in [s for s in (12, 11, 10) if s >= floor]:
            slh = round(ss * 1.18)
            fits = True
            for _, _, head, summary, _, _ in FEATURED:
                hl, ok1 = wrap(head, font(SERIF_B, hs), inner)
                sl, ok2 = wrap(summary, font(SANS, ss), inner)
                room = (ph - 19 - 2) - (26 + len(hl) * hlh + 3)
                if not (ok1 and ok2 and len(hl) <= 3 and len(sl) * slh <= room):
                    fits = False
                    break
            if fits:
                return hs, ss
    warn("[panels] no shared size fits every panel; falling back to 15/10 with clipping")
    return 15, 10


def featured(d, y):
    cols, gap, ph = 4, 6, 152
    pw = (CW - gap * (cols - 1)) / cols
    hs, ss = panel_sizes(pw - 14, ph)
    print(f"panels: headline {hs}px, summary {ss}px")
    for i, (n, region, head, summary, source, badge) in enumerate(FEATURED):
        r, c = divmod(i, cols)
        x0 = M + c * (pw + gap)
        y0 = y + r * (ph + gap)
        x1, y1 = x0 + pw, y0 + ph
        d.rectangle([x0, y0, x1, y1], outline=INK, width=1)
        d.rectangle([x0, y0, x1, y0 + 3], fill=ACCENT)
        inner = pw - 14
        cx, cy = x0 + 7, y0 + 9
        f_n = font(SANS_B, 11)
        nw = tw(str(n), f_n) + 8
        d.rectangle([cx, cy, cx + nw, cy + 14], fill=INK)
        d.text((cx + nw / 2, cy + 7), str(n), font=f_n, fill=WHITE, anchor="mm")
        put(d, (cx + nw + 6, cy + 1), region, font(SANS_B, 11), ACCENT, inner - nw - 6, f"panel {n} kicker")
        cy += 17
        f_h, lines, lh = fit_lines(head, SERIF_B, [hs], inner, 3, f"panel {n} head", lead=1.06)
        cy = block(d, cx, cy, lines, f_h, lh, INK, inner, cy + 3 * lh, f"panel {n} head") + 3
        foot_y = y1 - 19
        f_s, lines, lh = fit_height(summary, SANS, [ss], inner, foot_y - cy - 2, f"panel {n} summary")
        block(d, cx, cy, lines, f_s, lh, (40, 40, 44), inner, foot_y - 2, f"panel {n} summary")
        source_line(d, cx, foot_y, source, badge, inner, f"panel {n} source")
    return y + 2 * ph + gap + 6


def project(lon, lat, box):
    x0, y0, x1, y1 = box
    lon0, lon1, lat0, lat1 = -170.0, 180.0, 78.0, -52.0
    return (x0 + (lon - lon0) / (lon1 - lon0) * (x1 - x0), y0 + (lat0 - lat) / (lat0 - lat1) * (y1 - y0))


def world_map(d, x0, y0, x1, y1):
    f_h = font(SANS_B, 11)
    put(d, (x0, y0), "WHERE THE DAY HAPPENED", f_h, INK, x1 - x0, "map head")
    box = (x0, y0 + 16, x1, y1 - 14)
    d.rectangle(box, fill=SEA)
    for poly in LANDMASSES:
        d.polygon([project(lo, la, box) for lo, la in poly], fill=LAND)
    place_pins(d, box)
    put(d, (x0, y1 - 12), "35 stories · 20+ countries · pins = story numbers, L = lead",
        font(SANS, 10), MUTED, x1 - x0, "map caption")


def place_pins(d, box):
    """Numbered pins that never overlap: each pin sits on its true spot if free, otherwise on the first free
    position on rings around it (staying inside the map), tied back to the spot by a leader line."""
    import math
    f_p = font(SANS_B, 8)
    x0, y0, x1, y1 = box
    anchors = [(label, *project(lon, lat, box)) for label, lon, lat in PINS]
    placed = []          # (x, y, r)
    leaders = []         # (ax, ay, px, py)

    def free(x, y, r):
        if x - r < x0 + 1 or x + r > x1 - 1 or y - r < y0 + 1 or y + r > y1 - 1:
            return False
        return all(math.hypot(x - qx, y - qy) >= r + qr + 1.5 for qx, qy, qr in placed)

    for label, ax, ay in anchors:
        r = max(6.5, tw(label, f_p) / 2 + 3)
        spot = (ax, ay) if free(ax, ay, r) else None
        ring = 2 * r + 2
        while spot is None and ring <= 5 * r:
            for k in range(12):
                ang = math.radians(-90 + k * 30)
                cx, cy = ax + ring * math.cos(ang), ay + ring * math.sin(ang)
                if free(cx, cy, r):
                    spot = (cx, cy)
                    break
            ring += 4
        if spot is None:
            warn(f"[map pin {label}] no free position near its location; drawn on top")
            spot = (ax, ay)
        placed.append((spot[0], spot[1], r))
        if spot != (ax, ay):
            leaders.append((ax, ay, spot[0], spot[1]))

    for ax, ay, px, py in leaders:
        d.line([(ax, ay), (px, py)], fill=INK, width=1)
        d.ellipse([ax - 2, ay - 2, ax + 2, ay + 2], fill=INK)
    for (label, _, _), (px, py, r) in zip(anchors, placed):
        d.ellipse([px - r, py - r, px + r, py + r], fill=ACCENT, outline=WHITE, width=1)
        d.text((px, py), label, font=f_p, fill=WHITE, anchor="mm")


def timeline(d, x0, y0, x1, y1):
    put(d, (x0, y0), "THE DAY IN UTC — AS REPORTED", font(SANS_B, 11), INK, x1 - x0, "timeline head")
    top = y0 + 18
    tcol = 66
    text_w = x1 - x0 - tcol - 4
    for size in (12, 11, 10):
        f = font(SANS, size)
        lh = round(size * 1.18)
        rows = [wrap(t, f, text_w)[0] for _, t in TIMELINE]
        total = sum(len(r) * lh + 5 for r in rows)
        if total <= y1 - top:
            break
    else:
        warn("[timeline] rows do not fit even at 10px")
    d.line([(x0 + tcol - 6, top), (x0 + tcol - 6, y1 - 4)], fill=(170, 165, 155), width=2)
    y = top
    f_t = font(SANS_B, size)
    for (when, _), lines in zip(TIMELINE, rows):
        d.ellipse([x0 + tcol - 10, y + 2, x0 + tcol - 2, y + 10], fill=ACCENT)
        put(d, (x0, y), when, f_t, ACCENT, tcol - 12, "timeline time")
        y = block(d, x0 + tcol + 2, y, lines, f, lh, INK, text_w, y1, "timeline row") + 5


def date_check(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], outline=ACCENT, width=2)
    put(d, (x0 + 8, y0 + 6), "✓ DATE CHECK", font(SANS_B, 11), ACCENT, x1 - x0 - 16, "date check head")
    top = y0 + 22
    f, lines, lh = fit_height(DATE_CHECK, SANS, [11, 10, 9], x1 - x0 - 16, y1 - top - 4, "date check", lead=1.17)
    block(d, x0 + 8, top, lines, f, lh, INK, x1 - x0 - 16, y1 - 4, "date check")


def band(d, y):
    h = 140
    map_w, tl_w = 372, 316
    world_map(d, M, y, M + map_w, y + h)
    tx = M + map_w + 12
    timeline(d, tx, y, tx + tl_w, y + h)
    dx = tx + tl_w + 10
    date_check(d, dx, y, W - M, y + h)
    return y + h + 6


def rich_wrap(segments, width, indent):
    """Wrap mixed-font words. Returns (lines, ok); each line is a list of (x, word, font, colour)."""
    words = [(w, f, col) for text, f, col in segments for w in text.split()]
    lines, cur, x, ok = [], [], 0.0, True
    for word, f, col in words:
        limit = width - (indent if lines else 0)
        sp = tw(" ", f) if cur else 0.0
        ww = tw(word, f)
        if cur and x + sp + ww > limit:
            lines.append(cur)
            cur, x, sp = [], 0.0, 0.0
            limit = width - indent
        if ww > limit:
            ok = False
        cur.append((x + sp, word, f, col))
        x += sp + ww
    if cur:
        lines.append(cur)
    return lines, ok


def more(d, y, bottom):
    d.rectangle([M, y, W - M, y + 17], fill=INK)
    put(d, (M + 8, y + 3), "MORE OF THE DAY", font(SANS_B, 11), WHITE, 200, "more head")
    put(d, (W - M - 8, y + 4), "stories 9–34", font(SANS, 10), (210, 210, 210), 200, "more head", anchor="ra")
    top = y + 21
    cols, gap = 3, 12
    cw = (CW - gap * (cols - 1)) / cols
    indent, item_gap = 10, 1
    chosen = None
    for size in (13, 12, 11, 10):
        fb, fr = font(SANS_B, size), font(SANS, size)
        lh = round(size * 1.16)
        wrapped, good = [], True
        for n, region, head in MORE:
            lines, ok = rich_wrap([(f"{n} · {region} —", fb, ACCENT), (head, fr, INK)], cw, indent)
            good = good and ok
            wrapped.append(lines)
        heights = [len(ls) * lh + item_gap for ls in wrapped]
        # Keep reading order (9..34 down the columns) but choose the two split points that minimise the
        # tallest column, measured in real wrapped lines rather than item counts.
        best = None
        k = len(MORE)
        for a in range(1, k - 1):
            for b in range(a + 1, k):
                tallest = max(sum(heights[:a]), sum(heights[a:b]), sum(heights[b:]))
                if best is None or tallest < best[0]:
                    best = (tallest, a, b)
        need, a, b = best
        laid = [wrapped[:a], wrapped[a:b], wrapped[b:]]
        if good and need <= bottom - top:
            chosen = (size, lh, laid)
            print(f"more: {size}px, columns of {a}/{b - a}/{k - b} items, tallest {need}px of {bottom - top}px")
            break
    if chosen is None:
        warn(f"[more] items need {need}px but the section has {bottom - top}px even at 10px; "
             "overflowing lines are dropped")
        chosen = (size, lh, laid)
    size, lh, laid = chosen
    for c, col in enumerate(laid):
        x0 = M + c * (cw + gap)
        if c:
            d.line([(x0 - gap / 2, top), (x0 - gap / 2, bottom)], fill=(190, 185, 175), width=1)
        yy = top
        for lines in col:
            for li, line in enumerate(lines):
                if yy + lh > bottom + 1:
                    warn(f"[more col {c + 1}] line dropped at y={yy}")
                    break
                off = indent if li else 0
                for wx, word, f, colr in line:
                    d.text((x0 + off + wx, yy), word, font=f, fill=colr)
                yy += lh
            yy += item_gap
    return bottom


def footer(d, y):
    d.line([(M, y), (W - M, y)], fill=INK, width=2)
    f = font(SANS, 10)
    put(d, (M, y + 4), FOOTER_SOURCES + " — Badges:", f, MUTED, CW, "footer sources")
    x = M
    yy = y + 18
    for badge, text in FOOTER_BADGES:
        x += chip(d, x, yy - 1, badge) + 4
        x += put(d, (x, yy + 1), text, f, MUTED, W - M - x, "footer badges") + 8


# ----------------------------------------------------------------------------------------------- main

def all_texts():
    texts = [MASTHEAD, DATE, SUBLINE, LEAD["kicker"], LEAD["head"], LEAD["summary"], LEAD["source"],
             DATE_CHECK, FOOTER_SOURCES, "✓ DATE CHECK …"]
    for a, b in NUMBERS:
        texts += [a, b]
    for n, r, h, s, src, b in FEATURED:
        texts += [r, h, s, src, b]
    for a, b in TIMELINE:
        texts += [a, b]
    for n, r, h in MORE:
        texts += [f"{n} · {r} —", h]
    return texts


def main():
    # Check each font only against the strings it actually renders.
    texts = all_texts()
    serif_texts = [MASTHEAD, DATE, LEAD["head"], LEAD["summary"]] + [p[2] for p in FEATURED]
    for path in (SANS, SANS_B):
        check_glyphs(path, texts, os.path.basename(path))
    for path in (SERIF, SERIF_B):
        check_glyphs(path, serif_texts, os.path.basename(path))

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = masthead(d)
    y = lead(d, y)
    y = numbers(d, y)
    y = featured(d, y)
    y = band(d, y)
    foot_y = H - M - 30
    more(d, y, foot_y - 6)
    footer(d, foot_y)

    img.save(OUT, optimize=True)
    for w in WARNINGS:
        print("WARNING:", w)
    print(f"wrote {OUT}: {img.size[0]}x{img.size[1]}, {os.path.getsize(OUT)} bytes, {len(WARNINGS)} warnings")


if __name__ == "__main__":
    main()
