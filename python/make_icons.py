"""Draw the line icons used on the KPI cards and the globe emblem in the header. Original drawings, no outside artwork."""
import math
from pathlib import Path
import cairocffi as cairo

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "powerbi" / "assets" / "icons"
OUT.mkdir(parents=True, exist_ok=True)
S = 128


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def canvas(size=S):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size)
    c = cairo.Context(surf)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    return surf, c


def pen(c, col, w=8):
    c.set_source_rgb(*hexrgb(col))
    c.set_line_width(w)


def globe(c, col, cx=64, cy=64, r=46, w=8):
    pen(c, col, w)
    c.arc(cx, cy, r, 0, 2 * math.pi); c.stroke()
    c.save(); c.translate(cx, cy); c.scale(0.45, 1); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); c.stroke()
    c.move_to(cx - r, cy); c.line_to(cx + r, cy); c.stroke()
    for dy in (-r * 0.5, r * 0.5):
        half = math.sqrt(r * r - dy * dy)
        c.move_to(cx - half, cy + dy); c.line_to(cx + half, cy + dy); c.stroke()


def growth(c, col):
    pen(c, col)
    c.move_to(18, 104); c.line_to(110, 104); c.stroke()
    c.move_to(22, 86); c.line_to(52, 58); c.line_to(72, 74); c.line_to(106, 34); c.stroke()
    c.move_to(84, 32); c.line_to(106, 32); c.line_to(106, 54); c.stroke()


def coins(c, col):
    pen(c, col)
    for i, y in enumerate((92, 72, 52)):
        c.save(); c.translate(54, y); c.scale(1, 0.38); c.arc(0, 0, 34, 0, 2 * math.pi); c.restore(); c.stroke()
    c.move_to(20, 52); c.line_to(20, 92); c.stroke(); c.move_to(88, 52); c.line_to(88, 92); c.stroke()
    c.arc(96, 36, 20, 0, 2 * math.pi); c.stroke()


def people(c, col):
    pen(c, col)
    for cx, s in ((44, 1.0), (88, 0.82)):
        c.arc(cx, 40 * s + 4, 16 * s, 0, 2 * math.pi); c.stroke()
        c.arc(cx, 112, 30 * s, math.pi, 2 * math.pi); c.stroke()


def heart(c, col):
    pen(c, col)
    c.move_to(64, 108)
    c.curve_to(10, 70, 14, 22, 46, 24); c.curve_to(56, 25, 62, 32, 64, 40)
    c.curve_to(66, 32, 72, 25, 82, 24); c.curve_to(114, 22, 118, 70, 64, 108); c.stroke()
    pen(c, col, 6)
    c.move_to(28, 64); c.line_to(48, 64); c.line_to(56, 50); c.line_to(66, 78); c.line_to(74, 62); c.line_to(100, 62); c.stroke()


def baby(c, col):
    pen(c, col)
    c.arc(64, 50, 30, 0, 2 * math.pi); c.stroke()
    c.arc(52, 46, 3, 0, 2 * math.pi); c.fill(); c.arc(76, 46, 3, 0, 2 * math.pi); c.fill()
    c.arc(64, 58, 9, 0.2, math.pi - 0.2); c.stroke()
    c.move_to(30, 112); c.curve_to(36, 88, 92, 88, 98, 112); c.stroke()


def wifi(c, col):
    pen(c, col)
    for r in (20, 42, 64):
        c.arc(64, 104, r, math.pi * 1.22, math.pi * 1.78); c.stroke()
    c.arc(64, 104, 6, 0, 2 * math.pi); c.fill()


def bolt(c, col):
    pen(c, col)
    c.move_to(74, 12); c.line_to(32, 72); c.line_to(62, 72); c.line_to(52, 116); c.line_to(96, 52); c.line_to(66, 52); c.close_path(); c.stroke()


def briefcase(c, col):
    pen(c, col)
    c.rectangle(16, 40, 96, 68); c.stroke()
    c.move_to(46, 40); c.line_to(46, 26); c.line_to(82, 26); c.line_to(82, 40); c.stroke()
    c.move_to(16, 70); c.line_to(112, 70); c.stroke()


def cap(c, col):
    pen(c, col)
    c.move_to(64, 24); c.line_to(118, 50); c.line_to(64, 76); c.line_to(10, 50); c.close_path(); c.stroke()
    c.move_to(34, 62); c.line_to(34, 92); c.curve_to(50, 108, 78, 108, 94, 92); c.line_to(94, 62); c.stroke()
    c.move_to(118, 50); c.line_to(118, 84); c.stroke()


def scale(c, col):
    pen(c, col)
    c.move_to(64, 18); c.line_to(64, 108); c.stroke(); c.move_to(40, 110); c.line_to(88, 110); c.stroke()
    c.move_to(22, 34); c.line_to(106, 34); c.stroke()
    for x in (28, 100):
        c.move_to(x - 18, 72); c.line_to(x, 36); c.line_to(x + 18, 72); c.stroke()
        c.arc(x, 72, 18, 0, math.pi); c.stroke()


def parliament(c, col):
    pen(c, col)
    c.move_to(12, 44); c.line_to(64, 14); c.line_to(116, 44); c.close_path(); c.stroke()
    for x in (28, 52, 76, 100):
        c.move_to(x, 54); c.line_to(x, 96); c.stroke()
    c.move_to(12, 110); c.line_to(116, 110); c.stroke()


def venus(c, col):
    pen(c, col)
    c.arc(64, 46, 28, 0, 2 * math.pi); c.stroke()
    c.move_to(64, 74); c.line_to(64, 116); c.stroke(); c.move_to(46, 98); c.line_to(82, 98); c.stroke()


def dollar(c, col):
    pen(c, col)
    c.arc(64, 64, 50, 0, 2 * math.pi); c.stroke()
    c.move_to(84, 44); c.curve_to(76, 32, 44, 32, 44, 50); c.curve_to(44, 66, 84, 60, 84, 78); c.curve_to(84, 96, 50, 96, 42, 84); c.stroke()
    c.move_to(64, 26); c.line_to(64, 102); c.stroke()


def rank(c, col):
    pen(c, col)
    c.rectangle(14, 66, 30, 46); c.stroke(); c.rectangle(49, 34, 30, 78); c.stroke(); c.rectangle(84, 82, 30, 30); c.stroke()


def down(c, col):
    pen(c, col)
    c.move_to(18, 104); c.line_to(110, 104); c.stroke()
    c.move_to(22, 30); c.line_to(52, 60); c.line_to(72, 46); c.line_to(106, 86); c.stroke()
    c.move_to(84, 88); c.line_to(106, 88); c.line_to(106, 66); c.stroke()


ICONS = {"globe": globe, "growth": growth, "coins": coins, "people": people, "heart": heart, "baby": baby, "wifi": wifi,
         "bolt": bolt, "briefcase": briefcase, "cap": cap, "scale": scale, "parliament": parliament, "venus": venus,
         "dollar": dollar, "rank": rank, "down": down}

if __name__ == "__main__":
    for name, fn in ICONS.items():
        for tag, colour in (("", "#3B3486"), ("_teal", "#0E8C79"), ("_alert", "#D1495B")):
            surf, c = canvas()
            fn(c, colour)
            surf.write_to_png(str(OUT / f"icon_{name}{tag}.png"))
    # Header emblem: a white globe inside a soft ring, for the indigo header band
    surf, c = canvas(160)
    c.set_source_rgba(1, 1, 1, 0.14); c.arc(80, 80, 76, 0, 2 * math.pi); c.fill()
    globe(c, "#FFFFFF", 80, 80, 50, 7)
    pen(c, "#7FD6C6", 6)
    c.save(); c.translate(80, 80); c.rotate(-0.5); c.scale(1, 0.32); c.arc(0, 0, 72, 0.15 * math.pi, 0.95 * math.pi); c.restore(); c.stroke()
    surf.write_to_png(str(OUT / "emblem.png"))
    print("icons written:", len(list(OUT.glob("*.png"))))
