"""Compose the Bigfin listing art from the licensed upstream sprite."""

from pathlib import Path
import sys

from PIL import Image, ImageDraw, ImageFont

assets = Path(sys.argv[1]) / "mods/tuxemon"
output = Path(sys.argv[2])
sheet = Image.open(assets / "gfx/sprites/battle/bigfin-sheet.png").convert("RGBA")
sprite = sheet.crop((0, 0, 64, 44))
sprite = sprite.crop(sprite.getbbox())


def artwork(size):
    width, height = size
    image = Image.new("RGB", size, "#123C43")
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, height * 0.7, width, height), fill="#18585B")
    draw.rectangle((0, height * 0.86, width, height), fill="#216C66")
    midpoint = (width * (0.50 if width == height else 0.76), height * 0.48)
    radius = int(height * 0.36)
    draw.ellipse((midpoint[0] - radius, midpoint[1] - radius,
                  midpoint[0] + radius, midpoint[1] + radius), fill="#75BB94")
    enlarged = sprite.copy()
    enlarged.thumbnail((radius * 2, radius * 2))
    scale = max(1, radius * 2 // max(enlarged.size))
    enlarged = enlarged.resize((enlarged.width * scale, enlarged.height * scale), Image.Resampling.NEAREST)
    image.paste(enlarged, (int(midpoint[0]) - enlarged.width // 2,
                          int(midpoint[1]) - enlarged.height // 2), enlarged)
    return image


artwork((512, 512)).save(output / "icon.png")
cover = artwork((1280, 720))
font = ImageFont.truetype(str(assets / "font/PressStart2P.ttf"), 66)
ImageDraw.Draw(cover).text((75, 300), "Tuxemon", fill="#F5E9B7", font=font)
cover.save(output / "cover.png")
