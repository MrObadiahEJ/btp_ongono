"""Génère les icônes PWA et l'image de partage (exécution ponctuelle).

Usage : .venv/bin/python tools/make_brand_assets.py
Dépendance : Pillow (uniquement pour la génération d'assets).
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
STATIC = ROOT / "app" / "static"
ICONS = STATIC / "icons"
IMAGES = STATIC / "img"

NAVY = (11, 37, 69, 255)
NAVY_DARK = (6, 24, 43, 255)
NAVY_LIGHT = (18, 58, 99, 255)
ORANGE = (242, 140, 40, 255)
ORANGE_DARK = (217, 119, 6, 255)
WHITE = (255, 255, 255, 255)
MUTED = (159, 179, 199, 255)

FONT_CANDIDATES = {
    True: [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ],
    False: [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ],
}


def font(size: int, bold: bool = False):
    for candidate in FONT_CANDIDATES[bold]:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def grid(draw, width, height, step, color, opacity=16):
    for x in range(0, width, step):
        draw.line([(x, 0), (x, height)], fill=color[:3] + (opacity,), width=1)
    for y in range(0, height, step):
        draw.line([(0, y), (width, y)], fill=color[:3] + (opacity,), width=1)


def draw_mark(draw, scale, offset_x, offset_y, stroke=34):
    """Dessine le monogramme bâtiment dans un carré de 1024*scale."""
    ox, oy = offset_x, offset_y
    s = scale

    def p(x, y):
        return (ox + x * s, oy + y * s)

    # Structure
    draw.line([p(230, 720), p(230, 440), p(512, 286), p(794, 440), p(794, 720)],
              fill=ORANGE, width=stroke, joint="curve")
    draw.line([p(230, 440), p(512, 598), p(794, 440)], fill=ORANGE, width=stroke, joint="curve")
    # Baies
    draw.line([p(360, 720), p(360, 575), p(470, 575), p(470, 720)], fill=WHITE, width=stroke)
    draw.line([p(555, 720), p(555, 625), p(640, 625), p(640, 720)], fill=WHITE, width=stroke)
    # Sol
    draw.line([p(190, 760), p(834, 760)], fill=(255, 255, 255, 70), width=max(2, stroke // 3))
    # Antenne
    draw.line([p(512, 286), p(512, 210)], fill=ORANGE, width=stroke)


def make_icon(path: Path, size: int, maskable: bool = False):
    master = 1024
    image = Image.new("RGBA", (master, master), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    if maskable:
        draw.rectangle([0, 0, master, master], fill=NAVY)
        draw_mark(draw, 0.58, 216, 224, stroke=40)
    else:
        draw.rounded_rectangle([0, 0, master, master], radius=220, fill=NAVY)
        draw_mark(draw, 0.74, 133, 140, stroke=38)
    image = image.resize((size, size), Image.LANCZOS)
    image.save(path)


def vertical_gradient(width, height, top, bottom):
    image = Image.new("RGB", (width, height), top[:3])
    draw = ImageDraw.Draw(image)
    for y in range(height):
        ratio = y / max(1, height - 1)
        color = tuple(int(top[i] + (bottom[i] - top[i]) * ratio) for i in range(3))
        draw.line([(0, y), (width, y)], fill=color)
    return image.convert("RGBA")


def make_og_cover():
    width, height = 1200, 630
    image = vertical_gradient(width, height, NAVY_LIGHT, NAVY_DARK)
    draw = ImageDraw.Draw(image, "RGBA")
    grid(draw, width, height, 60, WHITE, 10)

    # Halo orange
    halo = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    halo_draw = ImageDraw.Draw(halo)
    halo_draw.ellipse([820, -220, 1400, 360], fill=(242, 140, 40, 34))
    image = Image.alpha_composite(image, halo)
    draw = ImageDraw.Draw(image, "RGBA")

    # Bâtiment à droite
    draw_mark(draw, 0.62, 720, 130, stroke=26)

    # Accent vertical
    draw.rectangle([80, 120, 88, 510], fill=ORANGE)

    # Textes
    draw.text((126, 132), "CAMEROUN BTP ONGONO", font=font(24, True), fill=ORANGE)
    draw.text((126, 188), "Construire durable,", font=font(64, True), fill=WHITE)
    draw.text((126, 266), "livrer fiable.", font=font(64, True), fill=ORANGE)
    draw.text(
        (128, 372),
        "Bâtiment · Travaux publics · Rénovation",
        font=font(28, False),
        fill=(198, 214, 230),
    )
    draw.line([(128, 432), (560, 432)], fill=(255, 255, 255, 50), width=2)
    draw.text(
        (128, 462),
        "Devis et visite de chantier au Cameroun",
        font=font(24, False),
        fill=MUTED,
    )

    image.convert("RGB").save(IMAGES / "og-cover.png", optimize=True)


def main():
    ICONS.mkdir(parents=True, exist_ok=True)
    IMAGES.mkdir(parents=True, exist_ok=True)
    make_icon(ICONS / "icon-192.png", 192)
    make_icon(ICONS / "icon-512.png", 512)
    make_icon(ICONS / "maskable-512.png", 512, maskable=True)
    make_icon(ICONS / "apple-touch-icon.png", 180)
    make_og_cover()
    print("Assets générés :", ICONS, IMAGES / "og-cover.png")


if __name__ == "__main__":
    main()
