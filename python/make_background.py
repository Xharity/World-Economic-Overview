"""Draw the page background: a soft grey canvas with an indigo header band carrying faint lines of latitude and longitude,
and a thin teal rule under the band. Original drawing."""
import math
from pathlib import Path
import cairocffi as cairo

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "powerbi" / "assets"
W, H, BAND = 1920, 1080, 92

surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
c = cairo.Context(surf)
c.set_source_rgb(0xEE / 255, 0xF1 / 255, 0xF6 / 255)
c.paint()

g = cairo.LinearGradient(0, 0, W, 0)
g.add_color_stop_rgb(0, 0x24 / 255, 0x1F / 255, 0x55 / 255)
g.add_color_stop_rgb(1, 0x3B / 255, 0x34 / 255, 0x86 / 255)
c.set_source(g)
c.rectangle(0, 0, W, BAND)
c.fill()

# A large faint globe grid sitting to the right of the band
c.save()
c.rectangle(0, 0, W, BAND)
c.clip()
c.set_source_rgba(1, 1, 1, 0.07)
c.set_line_width(1.5)
cx, cy, r = 1500, 260, 420
for k in range(-6, 7):
    c.save(); c.translate(cx, cy); c.scale(abs(k) / 6 + 0.02, 1); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); c.stroke()
for k in range(1, 12):
    y = cy - r + k * (2 * r / 12)
    half = math.sqrt(max(r * r - (y - cy) ** 2, 0))
    c.move_to(cx - half, y); c.line_to(cx + half, y); c.stroke()
c.restore()

c.set_source_rgb(0x13 / 255, 0xA0 / 255, 0x8B / 255)
c.rectangle(0, BAND, W, 4)
c.fill()
# hairline above the footer
c.set_source_rgb(0xD5 / 255, 0xDA / 255, 0xE6 / 255)
c.rectangle(24, 1044, W - 48, 1)
c.fill()
surf.write_to_png(str(OUT / "page_bg.png"))
print("background written")
