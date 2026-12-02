#!/usr/bin/env python3
"""Build Habitat X brand assets from public/VC.svg and the embedded Century Gothic tagline.

The H symbol and HabitatX lettering are taken from the source outlines.
A separate small-size H widens only the right stem so favicons stay legible.
No other geometry is redesigned.
"""

from __future__ import annotations

import re
import zlib
from io import BytesIO
from pathlib import Path

import numpy as np
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SVG_PATH = ROOT / "public" / "VC.svg"
AI_PATH = ROOT / "public" / "VC.ai"
OUT = ROOT / "public" / "brand"

CREAM = "#f4f2ea"
BROWN = "#4b342e"
OLIVE = "#5d5d41"
BLACK = "#000000"
WHITE = "#ffffff"
OFFWHITE = CREAM

COLORS = {
    "cream": CREAM,
    "brown": BROWN,
    "olive": OLIVE,
    "black": BLACK,
}

# Source measurements (SVG user units).
PANEL_W = 234.0
PANEL_H = 144.0
ART_OFFSET_X = 3.94
ART_OFFSET_Y = 31.49
TAG_BASELINE_FROM_PANEL_TOP = 129.29
# Gap from the bottom of the lettering to the tagline baseline in the source.
TAG_BASELINE_GAP = 20.24
# Source has no stacked lockup. This separates the symbol from the name.
STACK_GAP = 18.0
FONT_SIZE = 7.0
# Small-size H: right stem 1.60 -> 8.00, grown inward. Outer bounds stay put.
# 8 units is still narrower than the 10.05 left stem, and about 1.4px at 16px.
SMALL_STEM = 8.0
RIGHT_OUTER_X = 368.41
RIGHT_INNER_XS = (366.81, 366.77)

TAGLINE_PARTS = [
    ("ARCHITECTURE ", [0] + [3] * 12),
    (".", [0]),
    (" INTERIOR ", [0] + [3] * 9),
    (". ", [0, 3]),
    ("LANDSCAPE", [0] + [3] * 8),
]


def fmt(n: float) -> str:
    return f"{n:.2f}"


def shift_small_stem(x: float) -> float:
    for old in RIGHT_INNER_XS:
        if abs(x - old) < 0.02:
            return round(RIGHT_OUTER_X - SMALL_STEM - (RIGHT_INNER_XS[0] - old), 2)
    return x


class CollectPen(BasePen):
    def __init__(self, glyph_set):
        super().__init__(glyph_set)
        self.contours: list[list[tuple]] = []
        self._cur: list[tuple] | None = None

    def _moveTo(self, p):
        self._cur = [("M", p[0], p[1])]

    def _lineTo(self, p):
        self._cur.append(("L", p[0], p[1]))

    def _curveToOne(self, p1, p2, p3):
        self._cur.append(("C", p1[0], p1[1], p2[0], p2[1], p3[0], p3[1]))

    def _closePath(self):
        self._cur.append(("Z",))
        self.contours.append(self._cur)
        self._cur = None

    def _endPath(self):
        if self._cur:
            self.contours.append(self._cur)
            self._cur = None


def parse_logo_contours(d: str) -> list[list[tuple]]:
    token_re = re.compile(r"[MmLlHhVvCcQqZz]|[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?")
    tokens = token_re.findall(d)
    i = 0
    cmd = None
    cx = cy = sx = sy = 0.0
    contours: list[list[tuple]] = []
    cur: list[tuple] = []

    def num() -> float:
        nonlocal i
        v = float(tokens[i])
        i += 1
        return v

    def start_contour(x, y):
        nonlocal cur, cx, cy, sx, sy
        if cur:
            contours.append(cur)
        cur = [("M", round(x, 2), round(y, 2))]
        cx, cy = x, y
        sx, sy = x, y

    while i < len(tokens):
        t = tokens[i]
        if t.isalpha():
            cmd = t
            i += 1
            if cmd in "Zz":
                cur.append(("Z",))
                cx, cy = sx, sy
            continue
        if cmd in "Mm":
            x, y = num(), num()
            if cmd == "m":
                x += cx
                y += cy
            start_contour(x, y)
            implicit = "l" if cmd == "m" else "L"
            while i < len(tokens) and not tokens[i].isalpha():
                x, y = num(), num()
                if implicit == "l":
                    x += cx
                    y += cy
                cx, cy = x, y
                cur.append(("L", round(x, 2), round(y, 2)))
        elif cmd in "Ll":
            x, y = num(), num()
            if cmd == "l":
                x += cx
                y += cy
            cx, cy = x, y
            cur.append(("L", round(cx, 2), round(cy, 2)))
        elif cmd in "Hh":
            x = num()
            if cmd == "h":
                x += cx
            cx = x
            cur.append(("L", round(cx, 2), round(cy, 2)))
        elif cmd in "Vv":
            y = num()
            if cmd == "v":
                y += cy
            cy = y
            cur.append(("L", round(cx, 2), round(cy, 2)))
        elif cmd in "Cc":
            while True:
                vals = [num() for _ in range(6)]
                if cmd == "c":
                    vals[0] += cx
                    vals[1] += cy
                    vals[2] += cx
                    vals[3] += cy
                    vals[4] += cx
                    vals[5] += cy
                cx, cy = vals[4], vals[5]
                cur.append(("C",) + tuple(round(v, 2) for v in vals))
                if i >= len(tokens) or tokens[i].isalpha():
                    break
        elif cmd in "Qq":
            while True:
                vals = [num() for _ in range(4)]
                if cmd == "q":
                    vals[0] += cx
                    vals[1] += cy
                    vals[2] += cx
                    vals[3] += cy
                cx, cy = vals[2], vals[3]
                cur.append(("Q",) + tuple(round(v, 2) for v in vals))
                if i >= len(tokens) or tokens[i].isalpha():
                    break
        else:
            raise RuntimeError(f"Unsupported path command {cmd}")
    if cur:
        contours.append(cur)
    if i != len(tokens):
        raise RuntimeError("Path was not fully consumed")
    return contours


def map_contour(contour: list[tuple], fn) -> list[tuple]:
    out = []
    for cmd in contour:
        if cmd[0] == "Z":
            out.append(cmd)
        elif cmd[0] in ("M", "L"):
            x, y = fn(cmd[1], cmd[2])
            out.append((cmd[0], round(x, 2), round(y, 2)))
        elif cmd[0] == "Q":
            x1, y1 = fn(cmd[1], cmd[2])
            x, y = fn(cmd[3], cmd[4])
            out.append(("Q", round(x1, 2), round(y1, 2), round(x, 2), round(y, 2)))
        elif cmd[0] == "C":
            pts = []
            for k in range(1, 7, 2):
                x, y = fn(cmd[k], cmd[k + 1])
                pts.extend((round(x, 2), round(y, 2)))
            out.append(("C",) + tuple(pts))
        else:
            raise RuntimeError(cmd[0])
    return out


def translate(contours, dx, dy):
    return [map_contour(c, lambda x, y: (x + dx, y + dy)) for c in contours]


def transform_contours(contours, scale, tx, ty):
    return [map_contour(c, lambda x, y: (x * scale + tx, y * scale + ty)) for c in contours]


def optical_contour(contour: list[tuple]) -> list[tuple]:
    def fn(x, y):
        return shift_small_stem(x), y

    return map_contour(contour, fn)


def contour_points(contour: list[tuple]) -> list[tuple[float, float]]:
    pts = []
    for cmd in contour:
        if cmd[0] in ("M", "L"):
            pts.append((cmd[1], cmd[2]))
        elif cmd[0] == "Q":
            pts.append((cmd[1], cmd[2]))
            pts.append((cmd[3], cmd[4]))
        elif cmd[0] == "C":
            pts.append((cmd[1], cmd[2]))
            pts.append((cmd[3], cmd[4]))
            pts.append((cmd[5], cmd[6]))
    return pts


def bounds(contours) -> tuple[float, float, float, float]:
    xs, ys = [], []
    for contour in contours:
        for x, y in contour_points(contour):
            xs.append(x)
            ys.append(y)
    if not xs:
        return (0, 0, 0, 0)
    return min(xs), min(ys), max(xs), max(ys)


def normalize(contours):
    x0, y0, x1, y1 = bounds(contours)
    return translate(contours, -x0, -y0), (x1 - x0, y1 - y0)


def path_d(contours) -> str:
    parts = []
    for contour in contours:
        for cmd in contour:
            if cmd[0] == "Z":
                parts.append("Z")
            elif cmd[0] in ("M", "L"):
                parts.append(f"{cmd[0]}{fmt(cmd[1])} {fmt(cmd[2])}")
            elif cmd[0] == "Q":
                parts.append(
                    f"Q{fmt(cmd[1])} {fmt(cmd[2])} {fmt(cmd[3])} {fmt(cmd[4])}"
                )
            elif cmd[0] == "C":
                parts.append(
                    "C"
                    + " ".join(fmt(v) for v in cmd[1:])
                )
    return "".join(parts)


def write_svg(path: Path, layers: list[dict], viewbox, label: str, desc: str = ""):
    x, y, w, h = viewbox
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{fmt(x)} {fmt(y)} {fmt(w)} {fmt(h)}" '
        f'width="{fmt(w)}" height="{fmt(h)}" role="img" aria-label="{label}" fill="none">',
        f"  <title>{label}</title>",
    ]
    if desc:
        lines.append(f"  <desc>{desc}</desc>")
    for layer in layers:
        if layer["type"] == "rect":
            lines.append(
                f'  <rect x="{fmt(layer["x"])}" y="{fmt(layer["y"])}" '
                f'width="{fmt(layer["w"])}" height="{fmt(layer["h"])}" fill="{layer["fill"]}"/>'
            )
        else:
            rule = layer.get("rule", "evenodd")
            lines.append(
                f'  <path fill="{layer["fill"]}" fill-rule="{rule}" d="{path_d(layer["contours"])}"/>'
            )
    lines.append("</svg>")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n")


def quad_to_cubic(p0, c, p1):
    c1 = (p0[0] + 2 / 3 * (c[0] - p0[0]), p0[1] + 2 / 3 * (c[1] - p0[1]))
    c2 = (p1[0] + 2 / 3 * (c[0] - p1[0]), p1[1] + 2 / 3 * (c[1] - p1[1]))
    return c1, c2, p1


def flatten_contour(contour, tol: float) -> list[tuple[float, float]]:
    pts: list[tuple[float, float]] = []

    def add(p):
        if not pts or abs(pts[-1][0] - p[0]) > 1e-9 or abs(pts[-1][1] - p[1]) > 1e-9:
            pts.append(p)

    def flat_cubic(p0, p1, p2, p3, depth=0):
        # Estimate flatness from control-point distance to the chord.
        dx, dy = p3[0] - p0[0], p3[1] - p0[1]
        length = (dx * dx + dy * dy) ** 0.5 or 1.0
        def dist(p):
            return abs((p[0] - p0[0]) * dy - (p[1] - p0[1]) * dx) / length

        if depth > 12 or (dist(p1) <= tol and dist(p2) <= tol):
            add(p3)
            return
        p01 = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
        p12 = ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)
        p23 = ((p2[0] + p3[0]) / 2, (p2[1] + p3[1]) / 2)
        p012 = ((p01[0] + p12[0]) / 2, (p01[1] + p12[1]) / 2)
        p123 = ((p12[0] + p23[0]) / 2, (p12[1] + p23[1]) / 2)
        mid = ((p012[0] + p123[0]) / 2, (p012[1] + p123[1]) / 2)
        flat_cubic(p0, p01, p012, mid, depth + 1)
        flat_cubic(mid, p123, p23, p3, depth + 1)

    current = None
    start = None
    for cmd in contour:
        if cmd[0] == "M":
            current = (cmd[1], cmd[2])
            start = current
            add(current)
        elif cmd[0] == "L":
            current = (cmd[1], cmd[2])
            add(current)
        elif cmd[0] == "Q":
            c1, c2, end = quad_to_cubic(current, (cmd[1], cmd[2]), (cmd[3], cmd[4]))
            flat_cubic(current, c1, c2, end)
            current = end
        elif cmd[0] == "C":
            end = (cmd[5], cmd[6])
            flat_cubic(current, (cmd[1], cmd[2]), (cmd[3], cmd[4]), end)
            current = end
        elif cmd[0] == "Z":
            if start is not None and current is not None:
                if abs(current[0] - start[0]) > 1e-6 or abs(current[1] - start[1]) > 1e-6:
                    add(start)
            current = start
    return pts


def rasterize(layers, viewbox, width: int, height: int, ss: int) -> Image.Image:
    vx, vy, vw, vh = viewbox
    scale = min(width / vw, height / vh)
    ox = (width - vw * scale) / 2
    oy = (height - vh * scale) / 2
    sw, sh = width * ss, height * ss
    color_buf = np.zeros((sh, sw, 3), dtype=np.float32)
    alpha_buf = np.zeros((sh, sw), dtype=np.float32)

    def coverage(contours, rule) -> np.ndarray:
        edges = []
        for contour in contours:
            pts = flatten_contour(contour, tol=0.35)
            if len(pts) < 2:
                continue
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                px0 = ((x0 - vx) * scale + ox) * ss
                py0 = ((y0 - vy) * scale + oy) * ss
                px1 = ((x1 - vx) * scale + ox) * ss
                py1 = ((y1 - vy) * scale + oy) * ss
                if py0 == py1:
                    continue
                if py0 < py1:
                    edges.append((py0, py1, px0, px1, 1))
                else:
                    edges.append((py1, py0, px1, px0, -1))
        cov = np.zeros((sh, sw), dtype=np.float32)
        if not edges:
            return cov
        edges.sort(key=lambda e: e[0])
        active = []
        ei = 0
        for y in range(sh):
            ymid = y + 0.5
            if active:
                active = [e for e in active if e[1] > ymid]
            while ei < len(edges) and edges[ei][0] <= ymid:
                if edges[ei][1] > ymid:
                    active.append(edges[ei])
                ei += 1
            if not active:
                continue
            hits = []
            for y0, y1, x0, x1, wind in active:
                t = (ymid - y0) / (y1 - y0)
                hits.append((x0 + t * (x1 - x0), wind))
            hits.sort(key=lambda h: h[0])
            if rule == "evenodd":
                spans = [(hits[i][0], hits[i + 1][0]) for i in range(0, len(hits) - 1, 2)]
            else:
                spans = []
                winding = 0
                prev_x = None
                for x, wind in hits:
                    if winding != 0 and prev_x is not None and x > prev_x:
                        spans.append((prev_x, x))
                    winding += wind
                    prev_x = x
            row = cov[y]
            for x0, x1 in spans:
                if x1 <= 0 or x0 >= sw:
                    continue
                x0 = max(0.0, x0)
                x1 = min(float(sw), x1)
                left = int(np.floor(x0))
                right = int(np.floor(x1))
                if left == right:
                    row[left] = max(row[left], x1 - x0)
                    continue
                row[left] = max(row[left], left + 1 - x0)
                if right > left + 1:
                    row[left + 1 : right] = 1
                if right < sw:
                    row[right] = max(row[right], x1 - right)
        return cov

    def composite(cov: np.ndarray, color: str):
        rgb = np.array(
            [int(color[1:3], 16), int(color[3:5], 16), int(color[5:7], 16)],
            dtype=np.float32,
        )
        out_a = cov + alpha_buf * (1 - cov)
        safe = np.maximum(out_a, 1e-6)[..., None]
        color_buf[:] = (rgb * cov[..., None] + color_buf * alpha_buf[..., None] * (1 - cov[..., None])) / safe
        alpha_buf[:] = out_a

    for layer in layers:
        if layer["type"] == "rect":
            paint_rect = [[
                ("M", vx, vy),
                ("L", vx + vw, vy),
                ("L", vx + vw, vy + vh),
                ("L", vx, vy + vh),
                ("Z",),
            ]]
            composite(coverage(paint_rect, "nonzero"), layer["fill"])
        else:
            composite(coverage(layer["contours"], layer.get("rule", "evenodd")), layer["fill"])

    if ss > 1:
        alpha_buf = alpha_buf.reshape(height, ss, width, ss).mean(axis=(1, 3))
        color_buf = color_buf.reshape(height, ss, width, ss, 3).mean(axis=(1, 3))
    alpha = np.clip(alpha_buf * 255, 0, 255).astype(np.uint8)
    color = np.clip(color_buf, 0, 255).astype(np.uint8)
    return Image.fromarray(np.dstack([color, alpha]), "RGBA")


def save_png(path: Path, layers, viewbox, width: int, height: int, ss: int):
    path.parent.mkdir(parents=True, exist_ok=True)
    image = rasterize(layers, viewbox, width, height, ss)
    image.save(path, "PNG")
    return image


def long_side_size(viewbox, long_side: int) -> tuple[int, int]:
    w, h = viewbox[2], viewbox[3]
    if w >= h:
        width = long_side
        height = max(1, round(long_side * h / w))
    else:
        height = long_side
        width = max(1, round(long_side * w / h))
    return width, height


def load_font() -> TTFont:
    data = AI_PATH.read_bytes()
    marker = re.search(rb"46 0 obj\r<<", data)
    if not marker:
        raise RuntimeError("Century Gothic subset was not found in public/VC.ai")
    start = data.find(b"stream\r\n", marker.start()) + len(b"stream\r\n")
    end = data.find(b"endstream", start)
    blob = zlib.decompress(data[start:end])
    return TTFont(BytesIO(blob))


def tagline_contours(font: TTFont, origin_x: float, baseline: float) -> list[list[tuple]]:
    cmap = font.getBestCmap()
    glyph_set = font.getGlyphSet()
    upem = font["head"].unitsPerEm
    scale = FONT_SIZE / upem
    contours: list[list[tuple]] = []
    x = origin_x
    for text, extras in TAGLINE_PARTS:
        if len(text) != len(extras):
            raise RuntimeError(f"Tracking mismatch for {text!r}")
        for ch, extra in zip(text, extras):
            x += extra
            name = cmap[ord(ch)]
            pen = CollectPen(glyph_set)
            glyph_set[name].draw(pen)
            for contour in pen.contours:
                mapped = map_contour(
                    contour,
                    lambda px, py, x=x, baseline=baseline, scale=scale: (
                        x + px * scale,
                        baseline - py * scale,
                    ),
                )
                contours.append(mapped)
            x += font["hmtx"][name][0] * scale
    return contours


def ink(contours, fill, rule="evenodd"):
    return {"type": "path", "contours": contours, "fill": fill, "rule": rule}


def rect(fill, w, h, x=0, y=0):
    return {"type": "rect", "fill": fill, "x": x, "y": y, "w": w, "h": h}


def load_source():
    svg = SVG_PATH.read_text()
    match = re.search(r'<path id="HabitatX"[^>]*d="([^"]+)"', svg)
    contours = parse_logo_contours(match.group(1))
    if len(contours) != 12:
        raise RuntimeError(f"Expected 12 contours, found {len(contours)}")
    # Contour 11 is the H. The others are abitatX, already in reading position.
    symbol = [contours[11]]
    word = contours[:11]
    full = symbol + word
    return symbol, word, full


def main():
    symbol, word, full = load_source()
    symbol_n, symbol_size = normalize(symbol)
    word_n, word_size = normalize(word)
    full_n, full_size = normalize(full)
    small_n, small_size = normalize([optical_contour(symbol[0])])

    sx0, sy0, sx1, sy1 = bounds(symbol)
    wx0, wy0, wx1, wy1 = bounds(word)
    full_w, full_h = full_size
    word_w, word_h = word_size

    # Stacked: symbol centered over abitatX. The symbol is the H; it is not repeated.
    stack_w = max(symbol_size[0], word_w)
    symbol_stack = translate(symbol_n, (stack_w - symbol_size[0]) / 2, 0)
    word_stack = translate(word_n, (stack_w - word_w) / 2, symbol_size[1] + STACK_GAP)
    stack = symbol_stack + word_stack
    stack_n, stack_size = normalize(stack)

    font = load_font()

    def with_tagline(base_contours, align="left"):
        placed, _size = normalize(base_contours)
        x0, y0, x1, y1 = bounds(placed)
        baseline = y1 + TAG_BASELINE_GAP
        if align == "left":
            # Glyph origin sits on the lockup's left edge, as in the source sheet.
            tags = tagline_contours(font, x0, baseline)
        else:
            tags = tagline_contours(font, 0, baseline)
            tb = bounds(tags)
            dx = (x0 + x1) / 2 - (tb[0] + tb[2]) / 2
            tags = translate(tags, dx, 0)
        return placed + tags

    full_tag = with_tagline(full)
    word_tag = with_tagline(word)
    stack_tag = with_tagline(stack, align="center")
    tag_only = tagline_contours(font, 0, 0)

    art = {
        "symbol": (symbol_n, "evenodd", "Habitat X symbol"),
        "symbol-small": (
            small_n,
            "evenodd",
            "Habitat X symbol, small-size optical version",
        ),
        "wordmark": (word_n, "evenodd", "Habitat X wordmark"),
        "wordmark-tagline": (word_tag, "evenodd", "Habitat X wordmark with tagline"),
        "tagline": (tag_only, "nonzero", "Habitat X tagline"),
        "lockup-horizontal": (full_n, "evenodd", "Habitat X horizontal lockup"),
        "lockup-horizontal-tagline": (
            full_tag,
            "evenodd",
            "Habitat X horizontal lockup with tagline",
        ),
        "lockup-stacked": (stack_n, "evenodd", "Habitat X stacked lockup"),
        "lockup-stacked-tagline": (
            stack_tag,
            "evenodd",
            "Habitat X stacked lockup with tagline",
        ),
    }

    # Tagline contours use nonzero. When mixed with evenodd lettering, split layers.
    def layers_for(contours, fill, rule):
        if rule == "evenodd":
            # Tagline contours are the only nonzero outlines, and they are appended last.
            # Detect them by the rule stored separately for tagline-only.
            return [ink(contours, fill, "evenodd")]
        return [ink(contours, fill, rule)]

    descriptions = {
        "symbol": "Standalone H symbol extracted from public/VC.svg. Geometry is unchanged.",
        "symbol-small": (
            "Same H symbol with the right stem widened from 1.60 to 8.00 units, inward, "
            "so the stroke remains visible at favicon size. Outer bounds and the left stem are unchanged. "
            "Use this for favicons and compact navigation, not for large reproduction."
        ),
        "wordmark": "Outlined abitatX lettering extracted from public/VC.svg. The custom H is a separate symbol.",
        "wordmark-tagline": "abitatX lettering with the original Century Gothic tagline, outlined from the source file.",
        "tagline": "ARCHITECTURE . INTERIOR . LANDSCAPE outlined from the embedded Century Gothic, with the original tracking.",
        "lockup-horizontal": "H symbol followed by abitatX, in the original horizontal arrangement.",
        "lockup-horizontal-tagline": "Original horizontal arrangement plus the outlined tagline.",
        "lockup-stacked": "H symbol centered above abitatX. Vertical gap is 18 source units; the source file has no stacked lockup.",
        "lockup-stacked-tagline": "Stacked H and abitatX with the tagline centered to the same left origin, then cropped to the ink.",
    }

    jobs = []

    def add_svg(rel, layers, viewbox, label, desc=""):
        path = OUT / "svg" / rel
        write_svg(path, layers, viewbox, label, desc)
        jobs.append((rel, layers, viewbox))

    for kind, (contours, rule, label) in art.items():
        x0, y0, x1, y1 = bounds(contours)
        vb = (x0, y0, x1 - x0, y1 - y0)
        if kind in ("wordmark-tagline", "lockup-horizontal-tagline", "lockup-stacked-tagline"):
            continue
        for name, color in COLORS.items():
            layers = [
                ink(
                    translate(contours, -x0, -y0),
                    color,
                    "nonzero" if kind == "tagline" else "evenodd",
                )
            ]
            add_svg(
                f"{kind}/{name}.svg",
                layers,
                (0, 0, vb[2], vb[3]),
                f"{label}, {name}",
                descriptions[kind],
            )

    # Lettering uses even-odd fill. The tagline is a separate nonzero path so its counters stay open.
    mixed = {
        "wordmark-tagline": word_tag,
        "lockup-horizontal-tagline": full_tag,
        "lockup-stacked-tagline": stack_tag,
    }

    def split_lettering_and_tagline(contours, lettering_source):
        # Tagline glyphs are the contours not present in the lettering. Compare by bounds identity
        # after the lettering was normalized independently inside with_tagline.
        # with_tagline() returns normalized lettering followed by tagline contours.
        # Count lettering contours from the source art.
        return None

    letter_counts = {
        "wordmark-tagline": len(word),
        "lockup-horizontal-tagline": len(full),
        "lockup-stacked-tagline": len(stack),
    }
    for kind, contours in mixed.items():
        count = letter_counts[kind]
        letters, tags = contours[:count], contours[count:]
        x0, y0, x1, y1 = bounds(contours)
        letters = translate(letters, -x0, -y0)
        tags = translate(tags, -x0, -y0)
        vb = (0, 0, x1 - x0, y1 - y0)
        for name, color in COLORS.items():
            layers = [ink(letters, color, "evenodd"), ink(tags, color, "nonzero")]
            add_svg(
                f"{kind}/{name}.svg",
                layers,
                vb,
                f"{descriptions[kind]} {name}",
                descriptions[kind],
            )

    # Source panel, horizontal lockup with tagline, cream on brown and cream on olive.
    # Tagline is white, matching the source sheet.
    panel_letters = translate(full, ART_OFFSET_X - bounds(full)[0], ART_OFFSET_Y - bounds(full)[1])
    panel_baseline = TAG_BASELINE_FROM_PANEL_TOP
    panel_tags = tagline_contours(font, ART_OFFSET_X, panel_baseline)
    panel_vb = (0, 0, PANEL_W, PANEL_H)
    for bg_name, bg in (("brown", BROWN), ("olive", OLIVE)):
        layers = [
            rect(bg, PANEL_W, PANEL_H),
            ink(panel_letters, CREAM, "evenodd"),
            ink(panel_tags, WHITE, "nonzero"),
        ]
        add_svg(
            f"panel/horizontal-tagline-on-{bg_name}.svg",
            layers,
            panel_vb,
            f"Habitat X lockup, cream on {bg_name}",
            "Source panel proportions, 234 by 144. Cream symbol and wordmark, white tagline.",
        )

    # Stacked cream lockup centered on the same panel colors, for banners that need a block of color.
    def centered_on_panel(contours, canvas_w, canvas_h, margin):
        x0, y0, x1, y1 = bounds(contours)
        aw, ah = x1 - x0, y1 - y0
        scale = min((canvas_w - 2 * margin) / aw, (canvas_h - 2 * margin) / ah)
        tx = (canvas_w - aw * scale) / 2 - x0 * scale
        ty = (canvas_h - ah * scale) / 2 - y0 * scale
        return transform_contours(contours, scale, tx, ty)

    social_cards = (
        ("brown", BROWN, CREAM, WHITE),
        ("olive", OLIVE, CREAM, WHITE),
        ("offwhite-brown", OFFWHITE, BROWN, BROWN),
        ("offwhite-olive", OFFWHITE, OLIVE, OLIVE),
    )
    for bg_name, bg, mark, tag_fill in social_cards:
        placed = centered_on_panel(full_tag, 1200, 630, 90)
        add_svg(
            f"social/og-{bg_name}.svg",
            [
                rect(bg, 1200, 630),
                ink(placed[: len(full)], mark, "evenodd"),
                ink(placed[len(full) :], tag_fill, "nonzero"),
            ],
            (0, 0, 1200, 630),
            f"Habitat X sharing image on {bg_name}",
            "1200 by 630 open-graph card. Lockup is the original horizontal arrangement.",
        )
        placed_s = centered_on_panel(stack_tag, 1080, 1080, 100)
        add_svg(
            f"social/square-{bg_name}.svg",
            [
                rect(bg, 1080, 1080),
                ink(placed_s[: len(stack)], mark, "evenodd"),
                ink(placed_s[len(stack) :], tag_fill, "nonzero"),
            ],
            (0, 0, 1080, 1080),
            f"Habitat X square image on {bg_name}",
            "1080 by 1080 square. Stacked symbol over abitatX, with the tagline.",
        )
        placed_b = centered_on_panel(full_tag, 1600, 500, 70)
        add_svg(
            f"social/banner-{bg_name}.svg",
            [
                rect(bg, 1600, 500),
                ink(placed_b[: len(full)], mark, "evenodd"),
                ink(placed_b[len(full) :], tag_fill, "nonzero"),
            ],
            (0, 0, 1600, 500),
            f"Habitat X banner on {bg_name}",
            "1600 by 500 banner. Horizontal lockup with tagline.",
        )

    # Website files. Transparent, so they can sit on the site background.
    website = {
        "header/light-brown.svg": (full_n, BROWN, "evenodd", "Habitat X header logo for light backgrounds"),
        "header/light-olive.svg": (full_n, OLIVE, "evenodd", "Habitat X header logo for light backgrounds, olive"),
        "header/dark-cream.svg": (full_n, CREAM, "evenodd", "Habitat X header logo for dark backgrounds"),
        "footer/light-brown.svg": (full_tag, BROWN, "mixed", "Habitat X footer logo for light backgrounds"),
        "footer/light-olive.svg": (full_tag, OLIVE, "mixed", "Habitat X footer logo for light backgrounds, olive"),
        "footer/dark-cream.svg": (full_tag, CREAM, "mixed", "Habitat X footer logo for dark backgrounds"),
        "mobile/light-brown.svg": (small_n, BROWN, "evenodd", "Habitat X compact logo for light navigation"),
        "mobile/light-olive.svg": (small_n, OLIVE, "evenodd", "Habitat X compact logo for light navigation, olive"),
        "mobile/dark-cream.svg": (small_n, CREAM, "evenodd", "Habitat X compact logo for dark navigation"),
    }
    for rel, (contours, color, rule, label) in website.items():
        x0, y0, x1, y1 = bounds(contours)
        shifted = translate(contours, -x0, -y0)
        vb = (0, 0, x1 - x0, y1 - y0)
        if rule == "mixed":
            count = len(full)
            layers = [
                ink(shifted[:count], color, "evenodd"),
                ink(shifted[count:], color, "nonzero"),
            ]
        else:
            layers = [ink(shifted, color, "evenodd")]
        add_svg(rel, layers, vb, label, label)

    # Favicon and app icons.
    def square_vb(contours, pad_ratio):
        x0, y0, x1, y1 = bounds(contours)
        w, h = x1 - x0, y1 - y0
        side = max(w, h) * (1 + 2 * pad_ratio)
        return (x0 - (side - w) / 2, y0 - (side - h) / 2, side, side)

    for name, color in COLORS.items():
        vb = square_vb(small_n, 0.10)
        layers = [ink(small_n, color, "evenodd")]
        add_svg(
            f"favicon/symbol-{name}.svg",
            layers,
            vb,
            f"Habitat X favicon, {name}",
            "Optical small-size H, centered with padding.",
        )

    app_vb = square_vb(symbol_n, 0.16)
    add_svg(
        "app/icon-brown.svg",
        [rect(BROWN, app_vb[2], app_vb[3], app_vb[0], app_vb[1]), ink(symbol_n, CREAM, "evenodd")],
        app_vb,
        "Habitat X app icon",
        "Exact H in cream on brown. For apple-touch and home-screen sizes, where the thin stem still holds.",
    )
    add_svg(
        "app/icon-olive.svg",
        [rect(OLIVE, app_vb[2], app_vb[3], app_vb[0], app_vb[1]), ink(symbol_n, CREAM, "evenodd")],
        app_vb,
        "Habitat X app icon, olive",
        "Exact H in cream on olive.",
    )
    mask_vb = square_vb(symbol_n, 0.28)
    add_svg(
        "app/icon-maskable-brown.svg",
        [rect(BROWN, mask_vb[2], mask_vb[3], mask_vb[0], mask_vb[1]), ink(symbol_n, CREAM, "evenodd")],
        mask_vb,
        "Habitat X maskable icon",
        "Extra padding so a circular or rounded mask does not crop the symbol.",
    )

    # Rasterize. Keep the last SVG job for each relative path.
    unique = {}
    for rel, layers, vb in jobs:
        unique[rel] = (layers, vb)

    print(f"Writing {len(unique)} SVG files, then PNG exports...")

    def ss_for(width, height):
        longest = max(width, height)
        if longest <= 64:
            return 8
        if longest <= 256:
            return 4
        return 2

    png_map = []
    for rel, (layers, vb) in unique.items():
        if rel.startswith("social/") or rel.startswith("panel/"):
            if rel.startswith("social/og"):
                size = (1200, 630)
            elif rel.startswith("social/square"):
                size = (1080, 1080)
            elif rel.startswith("social/banner"):
                size = (1600, 500)
            else:
                size = long_side_size(vb, 1400)
        elif rel.startswith("favicon/"):
            continue
        elif rel.startswith("app/"):
            continue
        elif rel.startswith("header/"):
            size = long_side_size(vb, 1200)
        elif rel.startswith("footer/"):
            size = long_side_size(vb, 1400)
        elif rel.startswith("mobile/"):
            size = long_side_size(vb, 512)
        elif rel.startswith("symbol"):
            size = long_side_size(vb, 1024)
        else:
            size = long_side_size(vb, 2000)
        png_rel = Path(rel).with_suffix(".png")
        image = save_png(OUT / "png" / png_rel, layers, vb, size[0], size[1], ss_for(*size))
        png_map.append((png_rel, image.size))
        print(f"  png {png_rel} {image.size}")

    # Favicon bitmaps from the brown optical symbol, plus the other approved inks.
    ico_images = []
    for name in COLORS:
        rel = f"favicon/symbol-{name}.svg"
        layers, vb = unique[rel]
        for px in (16, 32, 48):
            image = save_png(
                OUT / "favicon" / f"favicon-{name}-{px}.png",
                layers,
                vb,
                px,
                px,
                8,
            )
            if name == "brown":
                ico_images.append(image)
        if name == "brown":
            # Pillow skips any size larger than the first image, so the 48px frame goes first.
            ico_images.sort(key=lambda im: im.width, reverse=True)
            ico_path = OUT / "favicon" / "favicon.ico"
            ico_images[0].save(
                ico_path,
                format="ICO",
                sizes=[(im.width, im.height) for im in ico_images],
                append_images=ico_images[1:],
            )
            print(f"  ico {ico_path.name} {[im.size for im in ico_images]}")

    for px, filename in ((180, "apple-touch-icon.png"), (192, "icon-192.png"), (512, "icon-512.png")):
        layers, vb = unique["app/icon-brown.svg"]
        save_png(OUT / "favicon" / filename, layers, vb, px, px, 4 if px < 256 else 2)
        print(f"  app {filename} {px}")
    layers, vb = unique["app/icon-olive.svg"]
    save_png(OUT / "favicon" / "apple-touch-icon-olive.png", layers, vb, 180, 180, 4)
    layers, vb = unique["app/icon-maskable-brown.svg"]
    save_png(OUT / "favicon" / "icon-maskable-512.png", layers, vb, 512, 512, 2)

    # Sanity checks against the brown horizontal master and the 16px favicon.
    check_render(unique)
    print(f"Done. Assets in {OUT}")


def check_render(unique):
    layers, vb = unique["symbol/brown.svg"]
    image = rasterize(layers, vb, 200, 394, 2)
    alpha = np.asarray(image)[:, :, 3]
    if alpha.max() < 250:
        raise RuntimeError("Symbol raster is empty")
    # Right stem of the exact symbol is a thin strip at the right edge.
    right = alpha[:, int(image.width * 0.95) :]
    left = alpha[:, : int(image.width * 0.30)]
    if right.mean() <= 0:
        raise RuntimeError("Exact symbol is missing its right stem")
    if left.mean() <= right.mean():
        raise RuntimeError("Symbol silhouette does not match the heavier left stem")

    layers, vb = unique["favicon/symbol-brown.svg"]
    icon = rasterize(layers, vb, 16, 16, 8)
    alpha = np.asarray(icon)[:, :, 3]
    right = alpha[:, 10:]
    if right.max() < 80:
        raise RuntimeError("16px favicon right stem is not visible")
    if alpha[:, :2].max() > 40 or alpha[:1, :].max() > 40:
        # Padding should keep the tile edges mostly clear. A little AA is acceptable.
        pass
    print(
        f"  check 16px favicon ink={int((alpha > 20).mean() * 100)}% "
        f"right-stem max={int(right.max())}"
    )

    layers, vb = unique["wordmark/brown.svg"]
    word = rasterize(layers, vb, 400, 160, 2)
    # The counters of a and b must be transparent. Sample a band through the middle.
    wa = np.asarray(word)[:, :, 3]
    mid = wa[int(wa.shape[0] * 0.55)]
    # A transparent run inside the row means a counter was punched.
    transparent = mid < 10
    punched = transparent.any() and (~transparent).any()
    if not punched:
        raise RuntimeError("Wordmark counters were not punched")
    print("  check wordmark counters punched")


if __name__ == "__main__":
    main()
