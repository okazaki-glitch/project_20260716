from PIL import Image, ImageDraw, ImageFont
import random
from pathlib import Path


# A4縦 300dpi 相当
W, H = 2480, 3508
OUT_DIR = Path("worksheets")
FONT_REG = r"C:\Windows\Fonts\meiryo.ttc"
FONT_BOLD = r"C:\Windows\Fonts\meiryob.ttc"
FONT_SYMBOL = r"C:\Windows\Fonts\seguisym.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(draw, box, text, fnt, fill):
    x1, y1, x2, y2 = box
    b = draw.textbbox((0, 0), text, font=fnt)
    tx = x1 + (x2 - x1 - (b[2] - b[0])) / 2
    ty = y1 + (y2 - y1 - (b[3] - b[1])) / 2 - b[1]
    draw.text((tx, ty), text, font=fnt, fill=fill)


def rounded_rect(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def draw_cute_header(draw, title, subtitle, accent):
    title_f = font(FONT_BOLD, 82)
    sub_f = font(FONT_REG, 34)
    draw.text((165, 105), title, font=title_f, fill=(66, 70, 94))
    draw.text((170, 205), subtitle, font=sub_f, fill=(96, 101, 125))
    rounded_rect(draw, (1720, 126, 2305, 225), 28, (255, 255, 255), (190, 197, 215), 4)
    draw.text((1758, 149), "なまえ", font=font(FONT_BOLD, 38), fill=(84, 91, 113))
    draw.line((1905, 192, 2260, 192), fill=(120, 128, 152), width=4)

    # かわいい星とリボン
    for x, y, r, c in [
        (2020, 315, 22, (255, 198, 87)),
        (2105, 285, 16, accent),
        (2190, 335, 20, (120, 202, 177)),
    ]:
        draw_star(draw, x, y, r, c)
    draw.polygon([(1830, 305), (1905, 255), (1905, 355)], fill=accent)
    draw.polygon([(1990, 305), (1915, 255), (1915, 355)], fill=accent)
    draw.ellipse((1890, 270, 1930, 340), fill=(255, 245, 250), outline=accent, width=4)


def draw_star(draw, cx, cy, r, fill):
    pts = []
    for i in range(10):
        a = -90 + i * 36
        rr = r if i % 2 == 0 else r * 0.45
        x = cx + rr * __import__("math").cos(__import__("math").radians(a))
        y = cy + rr * __import__("math").sin(__import__("math").radians(a))
        pts.append((x, y))
    draw.polygon(pts, fill=fill)


def draw_cat(draw, x, y, scale=1.0):
    # 印刷しても邪魔にならない小さな応援キャラクター
    s = scale
    face = (255, 243, 226)
    line = (82, 78, 92)
    draw.ellipse((x, y, x + 185*s, y + 160*s), fill=face, outline=line, width=int(5*s))
    draw.polygon([(x+35*s, y+18*s), (x+55*s, y-48*s), (x+86*s, y+24*s)], fill=face, outline=line)
    draw.polygon([(x+103*s, y+24*s), (x+137*s, y-48*s), (x+154*s, y+20*s)], fill=face, outline=line)
    draw.ellipse((x+52*s, y+62*s, x+70*s, y+82*s), fill=line)
    draw.ellipse((x+118*s, y+62*s, x+136*s, y+82*s), fill=line)
    draw.polygon([(x+93*s, y+83*s), (x+83*s, y+96*s), (x+103*s, y+96*s)], fill=(232, 126, 145))
    draw.arc((x+70*s, y+85*s, x+95*s, y+118*s), 20, 165, fill=line, width=int(4*s))
    draw.arc((x+93*s, y+85*s, x+118*s, y+118*s), 15, 160, fill=line, width=int(4*s))
    for dy in [78, 95]:
        draw.line((x+25*s, y+dy*s, x+70*s, y+(dy-5)*s), fill=line, width=int(3*s))
        draw.line((x+118*s, y+(dy-5)*s, x+162*s, y+dy*s), fill=line, width=int(3*s))


def math_problem(kind):
    if kind == "add":
        a = random.randint(0, 99)
        b = random.randint(0, 99 - a)
        return f"{a} + {b} ="
    if kind == "sub":
        a = random.randint(0, 99)
        b = random.randint(0, a)
        return f"{a} - {b} ="
    if kind == "mul":
        a = random.randint(1, 9)
        b = random.randint(1, 9)
        return f"{a} × {b} ="
    a = random.randint(1, 9)
    b = random.randint(1, 9)
    return f"{a * b} ÷ {a} ="


def make_math_sheet(path):
    random.seed(20260716)
    img = Image.new("RGB", (W, H), (255, 253, 248))
    d = ImageDraw.Draw(img)
    draw_cute_header(d, "算数チャレンジ 1", "たし算・ひき算・かけ算・わり算をランダムに20問", (246, 137, 158))
    draw_cat(d, 2055, 90, 0.82)

    rounded_rect(d, (150, 300, 2330, 3230), 36, (255, 255, 255), (229, 215, 204), 4)
    d.text((205, 338), "こたえは右の四角に書きましょう。", font=font(FONT_REG, 34), fill=(109, 96, 88))

    kinds = (["add", "sub", "mul", "div"] * 5)
    random.shuffle(kinds)
    prob_f = font(FONT_BOLD, 48)
    num_f = font(FONT_BOLD, 34)
    start_y = 445
    row_h = 245
    col_x = [230, 1300]

    for i, k in enumerate(kinds):
        col = 0 if i < 10 else 1
        row = i if i < 10 else i - 10
        x = col_x[col]
        y = start_y + row * row_h
        rounded_rect(d, (x, y, x + 900, y + 165), 18, (255, 250, 252) if col == 0 else (249, 253, 255), (232, 220, 226), 3)
        d.text((x + 28, y + 25), f"{i+1}.", font=num_f, fill=(101, 98, 118))
        d.text((x + 125, y + 42), math_problem(k), font=prob_f, fill=(55, 58, 75))
        d.rectangle((x + 625, y + 40, x + 850, y + 128), outline=(141, 147, 170), width=4)

    for x, y in [(210, 3165), (2180, 3145), (2050, 3000)]:
        draw_star(d, x, y, 24, (255, 207, 92))
    img.save(path)


TREBLE_NOTES = [
    ("ド", 0), ("レ", 1), ("ミ", 2), ("ファ", 3), ("ソ", 4), ("ラ", 5),
    ("シ", 6), ("ド", 7), ("レ", 8), ("ミ", 9), ("ファ", 10), ("ソ", 11)
]
BASS_NOTES = [
    ("ド", 0), ("レ", 1), ("ミ", 2), ("ファ", 3), ("ソ", 4), ("ラ", 5),
    ("シ", 6), ("ド", 7), ("レ", 8), ("ミ", 9), ("ファ", 10), ("ソ", 11)
]


def note_y(clef, step, bottom_y, gap):
    # ト音記号は下第1線ドを0、ヘ音記号は下第2間ドを0として相対位置を置く
    if clef == "treble":
        return bottom_y + gap * 2 - step * (gap / 2)
    return bottom_y - gap * 1.5 - step * (gap / 2)


def draw_note(draw, cx, cy, gap, stem_up=True):
    rx, ry = gap * 0.55, gap * 0.38
    draw.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=(48, 52, 69), outline=(48, 52, 69), width=3)
    if stem_up:
        draw.line((cx + rx * 0.8, cy, cx + rx * 0.8, cy - gap * 3.2), fill=(48, 52, 69), width=5)
    else:
        draw.line((cx - rx * 0.8, cy, cx - rx * 0.8, cy + gap * 3.2), fill=(48, 52, 69), width=5)


def draw_staff(draw, x1, y_top, width, clef, row_num):
    gap = 26
    line_color = (64, 68, 86)
    y_lines = [y_top + i * gap for i in range(5)]
    for y in y_lines:
        draw.line((x1, y, x1 + width, y), fill=line_color, width=3)
    for i in range(5):
        mx = x1 + i * width / 4
        draw.line((mx, y_lines[0], mx, y_lines[-1]), fill=line_color, width=3)

    clef_font = font(FONT_SYMBOL, 118)
    clef_char = "𝄞" if clef == "treble" else "𝄢"
    draw.text((x1 + 22, y_top - 45), clef_char, font=clef_font, fill=(45, 50, 68))
    draw.text((x1 - 80, y_top + 25), f"{row_num}", font=font(FONT_BOLD, 30), fill=(116, 116, 136))

    notes = TREBLE_NOTES if clef == "treble" else BASS_NOTES
    chosen = random.sample(notes, 4)
    bottom_y = y_lines[-1]
    for i, (_name, step) in enumerate(chosen):
        cx = x1 + width * (i + 0.5) / 4
        cy = note_y(clef, step, bottom_y, gap)
        # 五線から外れた音には加線を入れる
        if cy > bottom_y + gap * 0.55:
            draw.line((cx - 42, bottom_y + gap, cx + 42, bottom_y + gap), fill=line_color, width=3)
        if cy < y_lines[0] - gap * 0.55:
            draw.line((cx - 42, y_lines[0] - gap, cx + 42, y_lines[0] - gap), fill=line_color, width=3)
        draw_note(draw, cx, cy, gap, stem_up=(cy > y_top + gap * 2))
        rounded_rect(draw, (cx - 95, y_top + 150, cx + 95, y_top + 215), 10, (255, 255, 255), (187, 195, 214), 3)


def draw_bunny(draw, x, y):
    line = (82, 78, 92)
    fill = (255, 245, 248)
    draw.ellipse((x + 30, y - 95, x + 78, y + 25), fill=fill, outline=line, width=5)
    draw.ellipse((x + 95, y - 95, x + 143, y + 25), fill=fill, outline=line, width=5)
    draw.ellipse((x, y, x + 175, y + 150), fill=fill, outline=line, width=5)
    draw.ellipse((x + 50, y + 60, x + 68, y + 80), fill=line)
    draw.ellipse((x + 107, y + 60, x + 125, y + 80), fill=line)
    draw.ellipse((x + 78, y + 83, x + 98, y + 100), fill=(232, 126, 145))
    draw.arc((x + 58, y + 85, x + 88, y + 122), 20, 160, fill=line, width=4)
    draw.arc((x + 88, y + 85, x + 118, y + 122), 20, 160, fill=line, width=4)


def make_music_sheet(path):
    random.seed(20260717)
    img = Image.new("RGB", (W, H), (250, 253, 255))
    d = ImageDraw.Draw(img)
    draw_cute_header(d, "おんぷ読み 1", "音の名前をドレミで書きましょう（シャープ・フラットなし）", (115, 185, 221))
    draw_bunny(d, 2050, 80)

    rounded_rect(d, (150, 300, 2330, 3230), 36, (255, 255, 255), (212, 224, 236), 4)
    y = 420
    staff_w = 1900
    for row in range(7):
        clef = "treble" if row % 2 == 0 else "bass"
        draw_staff(d, 330, y + row * 385, staff_w, clef, row + 1)
        label = "ト音記号" if clef == "treble" else "ヘ音記号"
        d.text((172, y + row * 385 + 45), label, font=font(FONT_BOLD, 28), fill=(94, 103, 125))

    for x, y2, c in [(205, 3160, (255, 203, 100)), (2200, 3055, (246, 137, 158)), (2120, 3205, (120, 202, 177))]:
        draw_star(d, x, y2, 24, c)
    img.save(path)


def main():
    OUT_DIR.mkdir(exist_ok=True)
    make_math_sheet(OUT_DIR / "math_sample_01.png")
    make_music_sheet(OUT_DIR / "music_sample_01.png")
    print(OUT_DIR / "math_sample_01.png")
    print(OUT_DIR / "music_sample_01.png")


if __name__ == "__main__":
    main()
