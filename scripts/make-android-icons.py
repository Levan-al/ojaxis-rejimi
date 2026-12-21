from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "android" / "app" / "src" / "main" / "res"
NAVY = (30, 58, 95, 255)
WHITE = (255, 255, 255, 255)
BLUE = (37, 99, 235, 255)
RED = (220, 60, 60, 255)
CREAM = (232, 240, 248, 255)
NAVY_DARK = (15, 36, 64, 255)


def draw_calendar(draw, box, fill_body=WHITE):
    left, top, right, bottom = box
    size = right - left
    radius = max(6, size // 10)
    draw.rounded_rectangle(box, radius=radius, fill=fill_body)
    header_h = int(size * 0.28)
    draw.rectangle((left, top + header_h // 2, right, top + header_h), fill=BLUE)
    draw.rounded_rectangle((left, top, right, top + header_h), radius=radius, fill=BLUE)
    draw.rectangle((left, top + header_h - radius, right, top + header_h), fill=BLUE)
    ring_w = max(3, size // 16)
    ring_h = int(size * 0.16)
    ring_y = top - ring_h // 3
    for cx in (left + size * 0.28, left + size * 0.72):
        x0 = int(cx - ring_w / 2)
        draw.rounded_rectangle((x0, ring_y, x0 + ring_w, ring_y + ring_h), radius=ring_w, fill=CREAM)
    cols, rows = 4, 3
    grid_top = top + header_h + int(size * 0.08)
    grid_bottom = bottom - int(size * 0.1)
    grid_left = left + int(size * 0.12)
    grid_right = right - int(size * 0.12)
    cell_w = (grid_right - grid_left) / cols
    cell_h = (grid_bottom - grid_top) / rows
    dot = max(2, int(size * 0.045))
    for r in range(rows):
        for c in range(cols):
            cx = int(grid_left + cell_w * (c + 0.5))
            cy = int(grid_top + cell_h * (r + 0.5))
            color = RED if (r, c) == (1, 2) else NAVY_DARK
            draw.ellipse((cx - dot, cy - dot, cx + dot, cy + dot), fill=color)


def launcher(size):
    img = Image.new("RGBA", (size, size), NAVY)
    draw = ImageDraw.Draw(img)
    pad = int(size * 0.18)
    draw_calendar(draw, (pad, int(size * 0.22), size - pad, size - pad))
    return img


def foreground(size):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    pad = int(size * 0.22)
    draw_calendar(draw, (pad, int(size * 0.26), size - pad, size - int(size * 0.18)))
    return img


def status_icon(size=96):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    pad = int(size * 0.12)
    # Status bar icons must be white silhouettes.
    draw.rounded_rectangle((pad, int(size * 0.28), size - pad, size - pad), radius=size // 10, fill=WHITE)
    draw.rectangle((pad, int(size * 0.28), size - pad, int(size * 0.46)), fill=WHITE)
    ring_w = max(3, size // 14)
    for cx in (size * 0.34, size * 0.66):
        x0 = int(cx - ring_w / 2)
        draw.rounded_rectangle((x0, int(size * 0.12), x0 + ring_w, int(size * 0.34)), radius=ring_w, fill=WHITE)
    return img


def main():
    densities = {
        "mipmap-mdpi": 48,
        "mipmap-hdpi": 72,
        "mipmap-xhdpi": 96,
        "mipmap-xxhdpi": 144,
        "mipmap-xxxhdpi": 192,
    }
    fg = {
        "mipmap-mdpi": 108,
        "mipmap-hdpi": 162,
        "mipmap-xhdpi": 216,
        "mipmap-xxhdpi": 324,
        "mipmap-xxxhdpi": 432,
    }
    for folder, size in densities.items():
        out = RES / folder
        launcher(size).save(out / "ic_launcher.png")
        launcher(size).save(out / "ic_launcher_round.png")
    for folder, size in fg.items():
        foreground(size).save(RES / folder / "ic_launcher_foreground.png")
    drawable = RES / "drawable"
    drawable.mkdir(exist_ok=True)
    status_icon().save(drawable / "ic_stat_notify.png")
    print("Android icons written")


if __name__ == "__main__":
    main()
