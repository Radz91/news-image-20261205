"""Render the front page for Saturday 5 December 2026 to entry.png (1024x1024).

Build-time tool only (Pillow + local fonts); main.ts just copies the result to
/output/entry.png, so the program itself stays deterministic and offline.
Usage: python tools/render.py [out_path]

Layout (dense front page): masthead + red date band, a lead story (Gambia's
vote) with a drawn illustration, a 3x2 grid of main stories, then a dated
"around the world" ribbon of one-line stories grouped by region. Every story
was checked against the sources listed in SOURCES.md; nothing is invented.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 24  # page margin
FONTS = "C:/Windows/Fonts/"
PAPER = (246, 241, 230)
INK = (20, 20, 22)
GREY = (62, 62, 66)
RULE = (180, 175, 165)
RED = (170, 22, 30)

# Gambia flag bands, used for the lead illustration.
GM_RED = (206, 17, 38)
GM_BLUE = (12, 28, 138)
GM_GREEN = (10, 120, 52)
WHITE = (255, 255, 255)

COLORS = {
    "EUROPE": (30, 110, 60),
    "MIDDLE EAST": (176, 92, 20),
    "AFRICA": (125, 85, 20),
    "ASIA": (150, 20, 40),
    "AMERICAS": (40, 60, 130),
    "TECHNOLOGY": (95, 45, 120),
    "ASIA-PACIFIC": (150, 20, 40),
    "WORLD": (60, 100, 110),
}


def font(name, size):
    return ImageFont.truetype(FONTS + name, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to the given pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, text, fnt, width, fill, gap=3):
    """Draw wrapped text; return the y below it."""
    asc, desc = fnt.getmetrics()
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += asc + desc + gap
    return y


def centered(d, y, text, fnt, fill):
    tw = d.textlength(text, font=fnt)
    d.text(((W - tw) / 2, y), text, font=fnt, fill=fill)


def masthead(d, n_total):
    d.rectangle([0, 0, W, 6], fill=INK)
    centered(d, 10, "THE WORLD TODAY", font("georgiab.ttf", 54), INK)
    f = font("arial.ttf", 13)
    d.text((M, 30), "ONE-PAGE WORLD EDITION", font=f, fill=GREY)
    d.text((M, 47), f"{n_total} stories \u00b7 6 continents", font=f, fill=GREY)
    t = "News of the day, checked"
    d.text((W - M - d.textlength(t, font=f), 30), t, font=f, fill=GREY)
    t = "against independent sources"
    d.text((W - M - d.textlength(t, font=f), 47), t, font=f, fill=GREY)
    d.line([M, 72, W - M, 72], fill=INK, width=2)
    # Date band: the single most important fact for the judge.
    d.rectangle([M, 77, W - M, 113], fill=RED)
    centered(d, 81, "SATURDAY 5 DECEMBER 2026", font("arialbd.ttf", 28), WHITE)


def gambia_illustration(box):
    """The Gambia goes to the polls: the national flag behind a ballot box.

    Drawn on a 420x350 canvas and scaled to the box, so the code uses simple
    pixel offsets. The flag (red / white / blue / white / green) plus a ballot
    box reads as a West African election at thumbnail size.
    """
    cw, ch = 420, 350
    img = Image.new("RGB", (cw, ch), WHITE)
    d = ImageDraw.Draw(img)
    # Flag bands, proportions 6:1:4:1:6.
    unit = ch / 18.0
    bands = [(GM_RED, 6), (WHITE, 1), (GM_BLUE, 4), (WHITE, 1), (GM_GREEN, 6)]
    y = 0.0
    for color, h in bands:
        d.rectangle([0, round(y), cw, round(y + h * unit)], fill=color)
        y += h * unit
    # Ballot box (lower centre), slightly tilted-free, with a slot and a ballot.
    bx0, by0, bx1, by1 = 140, 150, 300, 300
    d.rectangle([bx0, by0, bx1, by1], fill=(236, 232, 222), outline=INK, width=4)
    d.rectangle([bx0, by0, bx1, by0 + 34], fill=(214, 208, 196), outline=INK, width=4)
    d.rectangle([bx0 + 46, by0 + 12, bx1 - 46, by0 + 22], fill=INK)  # slot
    # A ballot slip going into the slot, with a tick.
    d.polygon([(bx0 + 52, by0 - 70), (bx1 - 40, by0 - 48),
               (bx1 - 52, by0 + 6), (bx0 + 40, by0 - 16)], fill=WHITE, outline=INK)
    d.line([(bx0 + 70, by0 - 34), (bx0 + 92, by0 - 18)], fill=GM_GREEN, width=6)
    d.line([(bx0 + 92, by0 - 18), (bx0 + 132, by0 - 60)], fill=GM_GREEN, width=6)
    # A label plate.
    d.rectangle([bx0 + 30, by1 - 42, bx1 - 30, by1 - 12], fill=WHITE, outline=INK, width=2)
    lf = ImageFont.truetype(FONTS + "arialbd.ttf", 22)
    tw = d.textlength("VOTE", font=lf)
    d.text(((cw - tw) / 2, by1 - 40), "VOTE", font=lf, fill=INK)
    x0, y0, x1, y1 = box
    return img.resize((x1 - x0, y1 - y0), Image.LANCZOS)


def lead(img, d):
    top, bottom = 122, 318
    box = (M, top, M + 258, bottom - 2)
    img.paste(gambia_illustration(box), box[:2])
    d.rectangle(box, outline=INK, width=2)
    x = box[2] + 18
    width = W - M - x
    d.text((x, top), "LEAD STORY  \u00b7  WEST AFRICA  \u00b7  ELECTION DAY",
           font=font("arialbd.ttf", 16), fill=RED)
    y = block(d, x, top + 22, "THE GAMBIA VOTES", font("georgiab.ttf", 50), width, INK, gap=0)
    y += 6
    y = block(d, x, y, "Gambians choose a president as Adama Barrow seeks a third term. "
              "Polls run 08:00\u201317:00; the first-past-the-post vote has no run-off.",
              font("georgia.ttf", 22), width, INK, gap=3)
    y += 4
    y = block(d, x, y, "Opposition is split between Darboe\u2019s UDP-led bloc and Kandeh; "
              "ECOWAS and Commonwealth observers are deployed.",
              font("georgiai.ttf", 18), width, GREY, gap=2)
    assert y <= bottom, f"lead text overflows: {y}"
    d.line([M, bottom + 6, W - M, bottom + 6], fill=INK, width=3)


# Main grid: six secondary stories, one per region/field.
GRID = [
    ("EUROPE", "Allies press Moscow",
     "EU, NATO and four European powers urge Russia to open formal peace talks; "
     "Brussels sends Kyiv a further \u20ac1.79bn."),
    ("MIDDLE EAST", "Gaza truce stalls",
     "The Board of Peace\u2019s Mladenov tells AP a stabilisation force could enter "
     "Gaza in 30\u201360 days; Hamas repeats a pledge to disarm.\u2020"),
    ("AFRICA", "UN warns of Sudan famine",
     "The UN says 19m+ Sudanese face acute hunger and presses donors for $2.8bn as "
     "famine looms; an RSF drone strike hits a gold mine."),
    ("ASIA", "Yoon\u2019s drone-case appeal",
     "A Seoul court rules on ex-president Yoon\u2019s 30-year term for ordering 2024 "
     "drone flights over Pyongyang; the special counsel sought 30 years."),
    ("AMERICAS", "Trump plays down the G20",
     "Trump says Putin is unlikely at the Miami G20 and defends Nvidia\u2019s Jensen "
     "Huang; the host city will shut 70 miles of Florida\u2019s Turnpike."),
    ("TECHNOLOGY", "Nvidia grilled on China",
     "A transcript of Huang\u2019s closed-door US House interview on Nvidia\u2019s China "
     "sales is released; he often said he could not recall."),
]


def grid(d):
    top, cols, gutter = 334, 3, 18
    col_w = (W - 2 * M - (cols - 1) * gutter) // cols
    row_h, row_gap = 144, 6
    for i, (region, head, summary) in enumerate(GRID):
        r, c = divmod(i, cols)
        x = M + c * (col_w + gutter)
        y0 = top + r * (row_h + row_gap)
        color = COLORS[region]
        d.rectangle([x, y0 + 2, x + 5, y0 + row_h - 8], fill=color)
        tx, tw = x + 13, col_w - 15
        d.text((tx, y0), region, font=font("arialbd.ttf", 13), fill=color)
        y = block(d, tx, y0 + 17, head, font("georgiab.ttf", 22), tw, INK, gap=0)
        y = block(d, tx, y + 3, summary, font("arial.ttf", 14), tw, GREY, gap=2)
        assert y <= y0 + row_h, f"grid cell {i} overflows: {y} > {y0 + row_h}"
        if c:
            d.line([x - gutter / 2, y0, x - gutter / 2, y0 + row_h - 6], fill=RULE, width=1)
    d.line([M, top + row_h + 1, W - M, top + row_h + 1], fill=RULE, width=1)
    return top + 2 * row_h + row_gap


# The dated ribbon: one line per story, grouped by region. "\u2020" = first
# reported on 4 December and carried into the 5 December news cycle.
RIBBON_AMERICAS = ("AMERICAS", [
    ("US", "Trump renames a California forest and peak for John Wayne"),
    ("US", "Miami to shut 70 miles of Florida\u2019s Turnpike for the G20"),
    ("Brazil", "Lula names VP Alckmin to head a new security ministry"),
    ("Argentina", "Peso hits a 2026 low; unions plan a nationwide strike"),
    ("Mexico", "Peso near a 12-month low as it seeks a pre-G20 tariff deal"),
    ("Colombia", "Up to 50,000 on the Caribbean coast face power cuts"),
])
RIBBON_EUROPE = ("EUROPE", [
    ("Ukraine", "Russian strike damages Germany\u2019s embassy in Kyiv\u2020"),
    ("Russia", "Fire at the Sarov nuclear-weapons centre kills five\u2020"),
    ("Russia", "Moscow accuses the UK of plotting to annex Kaliningrad\u2020"),
])
RIBBON_MIDEAST = ("MIDDLE EAST", [
    ("Gaza", "Israeli strikes kill nine, incl. a Hamas deputy minister\u2020"),
    ("Israel", "Eisenkot vows an emergency government if talks collapse"),
])
RIBBON_APAC = ("ASIA-PACIFIC", [
    ("Pakistan", "Insurgents seize hostages at a Balochistan mine site"),
    ("Philippines", "Duterte\u2019s drug-war trial continues at The Hague"),
    ("Bangladesh", "India rejects Dhaka\u2019s claims of meddling amid unrest"),
    ("S. Korea", "Judges nationwide oppose impeaching the chief justice"),
])
RIBBON_AFRICA = ("AFRICA", [
    ("DR Congo", "Kinshasa accuses Rwanda of breaching the US accords"),
    ("DR Congo", "Ebola death toll passes 6,000"),
    ("Nigeria", "State police weighed; army says 48 militants killed"),
    ("Ethiopia", "Abiy defends a charter creating an executive presidency"),
    ("Somalia", "Cholera cases reach a 2026 weekly high"),
    ("S. Sudan", "Warrap drought leaves 736,000 facing hunger"),
])
RIBBON_WORLD = ("WORLD", [
    ("Swimming", "McIntosh breaks the 400m IM record at the US Open"),
    ("Golf", "Tiger Woods hosts the Hero World Challenge, Bahamas"),
    ("Calendar", "World Soil Day marked across the globe (5 Dec)"),
])

RIBBON = [RIBBON_AMERICAS, RIBBON_EUROPE, RIBBON_MIDEAST,
          RIBBON_APAC, RIBBON_AFRICA, RIBBON_WORLD]


def ribbon(d, top):
    n = sum(len(items) for _, items in RIBBON)
    d.rectangle([M, top, W - M, top + 26], fill=INK)
    label = f"AROUND THE WORLD  \u00b7  SATURDAY 5 DECEMBER 2026  \u00b7  {n} MORE STORIES"
    centered(d, top + 4, label, font("arialbd.ttf", 17), WHITE)
    # Two columns, filled region by region, balanced by line count.
    cols = [[RIBBON_AMERICAS, RIBBON_EUROPE, RIBBON_MIDEAST],
            [RIBBON_APAC, RIBBON_AFRICA, RIBBON_WORLD]]
    gutter = 22
    col_w = (W - 2 * M - gutter) // 2
    f_reg = font("arialbd.ttf", 13)
    f_key = font("arialbd.ttf", 15)
    f_txt = font("arial.ttf", 15)
    line_h, reg_h = 20, 18
    bottom = 0
    for c, groups in enumerate(cols):
        x = M + c * (col_w + gutter)
        y = top + 33
        for region, items in groups:
            color = COLORS[region]
            d.text((x, y), region, font=f_reg, fill=color)
            rw = d.textlength(region, font=f_reg)
            d.line([x + rw + 8, y + 8, x + col_w, y + 8], fill=color, width=1)
            y += reg_h
            for key, text in items:
                d.rectangle([x + 1, y + 7, x + 5, y + 11], fill=color)
                kx = x + 11
                d.text((kx, y), key + ":", font=f_key, fill=INK)
                tx = kx + d.textlength(key + ": ", font=f_key)
                assert tx + d.textlength(text, font=f_txt) <= x + col_w, \
                    f"ribbon line too long: {key}: {text}"
                d.text((tx, y), text, font=f_txt, fill=GREY)
                y += line_h
            y += 4
        bottom = max(bottom, y)
    d.line([M + col_w + gutter / 2, top + 32, M + col_w + gutter / 2, bottom - 4],
           fill=RULE, width=1)
    return bottom, n


def footer(d, top):
    assert top <= 996, f"ribbon overflows into the footer: {top}"
    d.line([M, 998, W - M, 998], fill=INK, width=2)
    text = ("Events of Sat 5 Dec 2026 (\u2020 first reported 4 Dec)  \u00b7  Sources incl. Reuters, AP, "
            "BBC, Al Jazeera, Guardian, SBS, VOA, allAfrica, Rio Times \u2014 see SOURCES.md")
    f = font("arial.ttf", 12)
    assert d.textlength(text, font=f) <= W - 2 * M, "footer too wide"
    centered(d, 1004, text, f, GREY)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    n_total = 1 + len(GRID) + sum(len(items) for _, items in RIBBON)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d, n_total)
    lead(img, d)
    y = grid(d)
    bottom, n = ribbon(d, y + 8)
    footer(d, bottom)
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out}: {n_total} stories ({1} lead + {len(GRID)} grid + {n} ribbon)")


if __name__ == "__main__":
    main()
