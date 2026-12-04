# Фоновий візерунок: тонкі контури людей у позах із картинок вправ (img/blog) -> img/bg-poses.webp.
# Запускати вручну (python make_pattern.py), коли треба змінити набір поз. Потрібен Pillow.
import pathlib
from PIL import Image, ImageChops, ImageFilter, ImageOps

ROOT = pathlib.Path(__file__).parent
POSES = ["dog", "m_squat", "butterfly", "triangle",
         "m_plank", "reach", "pigeon", "m_lunge",
         "cobra", "m_pushup", "halflotus", "p_deadlift"]
COLS, ROWS, CELL_W, CELL_H = 4, 3, 360, 340
BOX = 250                      # найбільший бік фігури в плитці
LINE = (196, 227, 169)         # колір ліній


def outline(name):
    g = Image.open(ROOT / "img" / "blog" / f"{name}.jpg").convert("L")
    # білий фон -> маска фігури; обрізаємо по фігурі
    mask = g.point(lambda v: 255 if v < 232 else 0)
    box = mask.filter(ImageFilter.MinFilter(3)).getbbox()
    g = g.crop((max(box[0] - 6, 0), max(box[1] - 6, 0), min(box[2] + 6, g.width), min(box[3] + 6, g.height)))
    s = BOX / max(g.size)
    g = g.resize((round(g.width * s), round(g.height * s)), Image.LANCZOS)
    g = ImageOps.expand(g, 8, fill=255).filter(ImageFilter.GaussianBlur(0.7))
    e = g.filter(ImageFilter.FIND_EDGES)
    e = ImageOps.expand(ImageOps.crop(e, 3), 3, fill=0)          # прибрати артефакт рамки
    return e.point(lambda v: 0 if v < 18 else min(255, (v - 18) * 5))


alpha = Image.new("L", (COLS * CELL_W, ROWS * CELL_H), 0)
for i, name in enumerate(POSES):
    f = outline(name).rotate((-7, 6, -4, 8)[(i + i // COLS) % 4], expand=True, resample=Image.BICUBIC)
    col, row = i % COLS, i // COLS
    x = col * CELL_W + (CELL_W - f.width) // 2 + (CELL_W // 2 if row % 2 else 0)   # шаховий зсув
    y = row * CELL_H + (CELL_H - f.height) // 2
    for dx in (0, -alpha.width):                                                # безшовний перенос по ширині
        layer = Image.new("L", alpha.size, 0)
        layer.paste(f, (x + dx, y))
        alpha = ImageChops.lighter(alpha, layer)

tile = Image.new("RGBA", alpha.size, LINE + (0,))
tile.putalpha(alpha)
tile.save(ROOT / "img" / "bg-poses.webp", "WEBP", quality=80, method=6)
print(tile.size, (ROOT / "img" / "bg-poses.webp").stat().st_size)
