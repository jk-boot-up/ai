"""Draws the pictures of the animations and documents as SVG.

A picture is a dict with a type and its content, for example

    dict(type="array", cells=[3, 8, 5], marks={"1": "hi"}, title="three numbers")

Types: array, stack, tree, graph, grid, plane, chart, bars, heat, net, words, flow, group, and a few more.
A mark colours one part: hi (amber, looked at now), ok (green), bad (red), new (purple), cold (blue), dim (faded).
Colours are variables of the page, so its light, medium and dark themes change every picture.
"""

import math
from html import escape

PAL = {
    "bg": "0f172a", "cell": "1e293b", "line": "475569", "text": "e2e8f0", "muted": "94a3b8",
    "hi": "fbbf24", "hi_bg": "2a2110", "ok": "34d399", "ok_bg": "10261f", "bad": "f87171",
    "bad_bg": "3f1d24", "new": "a78bfa", "new_bg": "1e1b4b", "cold": "38bdf8", "cold_bg": "0c2b3d",
}
FONT = "ui-sans-serif, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', Menlo, Consolas, monospace"


def c(name):
    h = PAL[name]
    return "var(--vk-%s, #%s)" % (h, h)


def _style(mark):
    """(fill, stroke, text colour, stroke width) for a mark."""
    if mark in ("hi", "ok", "bad", "new", "cold"):
        return c(mark + "_bg"), c(mark), c(mark), 3
    if mark == "dim":
        return "none", c("line"), c("muted"), 1.5
    return c("cell"), c("line"), c("text"), 2


def _mark(p, key):
    return (p.get("marks") or {}).get(str(key))


class Svg:
    def __init__(self):
        self.parts = []

    def rect(self, x, y, w, h, mark=None, r=8, dash=False):
        fill, stroke, _, sw = _style(mark)
        self.parts.append('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" style="fill:%s;stroke:%s;'
                          'stroke-width:%g%s"/>' % (x, y, w, h, r, fill, stroke, sw,
                                                    ";stroke-dasharray:6 5" if dash else ""))

    def circle(self, x, y, r, mark=None, fill=None):
        f, stroke, _, sw = _style(mark)
        self.parts.append('<circle cx="%g" cy="%g" r="%g" style="fill:%s;stroke:%s;stroke-width:%g"/>'
                          % (x, y, r, fill or f, stroke, sw))

    def text(self, x, y, s, size=22, colour=None, mono=True, bold=False, anchor="middle"):
        self.parts.append('<text x="%g" y="%g" text-anchor="%s" dominant-baseline="central" style="'
                          'font-family:%s;font-size:%gpx;font-weight:%s;fill:%s">%s</text>'
                          % (x, y, anchor, MONO if mono else FONT, size, 700 if bold else 400,
                             colour or c("text"), escape(str(s))))

    def line(self, x1, y1, x2, y2, colour=None, width=2.5, dash=False, head=False, head2=False):
        colour = colour or c("muted")
        self.parts.append('<line x1="%g" y1="%g" x2="%g" y2="%g" style="stroke:%s;stroke-width:%g%s"/>'
                          % (x1, y1, x2, y2, colour, width, ";stroke-dasharray:6 5" if dash else ""))
        if head:
            self._head(x1, y1, x2, y2, colour)
        if head2:
            self._head(x2, y2, x1, y1, colour)

    def path(self, d, colour=None, width=2.5, head_at=None):
        colour = colour or c("muted")
        self.parts.append('<path d="%s" style="fill:none;stroke:%s;stroke-width:%g"/>' % (d, colour, width))
        if head_at:
            self._head(*head_at, colour)

    def _head(self, x1, y1, x2, y2, colour):
        a = math.atan2(y2 - y1, x2 - x1)
        L, W = 13, 6.5
        pts = [(x2, y2), (x2 - L * math.cos(a) + W * math.sin(a), y2 - L * math.sin(a) - W * math.cos(a)),
               (x2 - L * math.cos(a) - W * math.sin(a), y2 - L * math.sin(a) + W * math.cos(a))]
        self.parts.append('<polygon points="%s" style="fill:%s"/>'
                          % (" ".join("%g,%g" % p for p in pts), colour))

    def body(self):
        return "\n".join(self.parts)


# ------------------------------------------------------------ drawers ----
# Each drawer takes the picture and an origin, draws into svg, and returns the
# (width, height) it used, so a group can place several side by side.

CELL = 64


def draw_array(s, p, x0, y0):
    cells = p.get("cells", [])
    size = p.get("size", len(cells))
    longest = max((len(str(v)) for v in cells if v not in ("", None)), default=1)
    w = max(CELL * p.get("scale", 1), longest * 13 + 26)
    y = y0 + (28 if p.get("index", True) else 0)
    for i, v in enumerate(cells):
        x = x0 + i * w
        mark = _mark(p, i)
        empty = i >= size
        s.rect(x + 2, y, w - 4, CELL - 4, mark if not empty else (mark or "dim"), r=6, dash=empty and not mark)
        if v not in ("", None):
            s.text(x + w / 2, y + (CELL - 4) / 2, v, size=22 if len(str(v)) > 3 else 24,
                   colour=_style(mark)[2] if mark else (c("muted") if empty else c("text")))
        if p.get("index", True):
            s.text(x + w / 2, y0 + 12, p.get("first_index", 0) + i, size=15, colour=c("muted"))
    h = (y - y0) + CELL
    for idx, label in p.get("pointers", []):
        x = x0 + idx * w + w / 2
        s.line(x, h + y0 + 40, x, h + y0 + 8, colour=c("hi"), head=True)
        half = len(str(label)) * 4.6      # a long label stays inside the picture
        s.text(max(x, x0 + half), h + y0 + 56, label, size=17, colour=c("hi"), mono=False, bold=True)
    if p.get("pointers"):
        h += 70
    return max(len(cells), 1) * w, h


def draw_stack(s, p, x0, y0):
    cells = p.get("cells", [])            # bottom first
    w, ch = p.get("width", 200), 50
    label = p.get("top_label", "top")
    lw = max(60, len(label) * 10 + 24)    # room for the label left of the arrow
    n = max(len(cells), 1)
    top_y = y0 + 10
    for k, v in enumerate(reversed(cells)):
        i = len(cells) - 1 - k
        y = top_y + k * ch
        mark = _mark(p, i)
        s.rect(x0 + lw, y, w, ch - 6, mark, r=6)
        s.text(x0 + lw + w / 2, y + (ch - 6) / 2, v, size=20, colour=_style(mark)[2] if mark else None)
    if cells:
        s.line(x0 + lw - 10, top_y + (ch - 6) / 2, x0 + lw - 2, top_y + (ch - 6) / 2, colour=c("hi"), head=True)
        s.text(x0 + (lw - 14) / 2, top_y + (ch - 6) / 2, label, size=17, colour=c("hi"), mono=False, bold=True)
    base = top_y + n * ch
    s.line(x0 + lw - 10, base, x0 + lw + 10 + w, base, colour=c("line"), width=4)
    return w + lw + 20, base - y0 + 10


def draw_linked(s, p, x0, y0):
    """Boxes with arrows. Optional: double, circular, null_end, pointers above,
    loops = [[from, to]] for an arrow that goes back to an earlier box (or the same one),
    cut = [i, ...] to leave out the link after node i, and back = [i, ...] to draw the link between
    node i and node i + 1 pointing left (as in a list being reversed)."""
    nodes = p.get("nodes", [])
    double, circular = p.get("double"), p.get("circular")
    bh, gap = 56, 58
    widths = [max(92, len(str(v)) * 12 + 46) for v in nodes]
    xs, x = [], x0
    for w in widths:
        xs.append(x)
        x += w + gap
    loops = p.get("loops", [])
    cut = set(p.get("cut", []))       # no link drawn after these nodes
    back = set(p.get("back", []))     # the link after these nodes points backwards
    top = y0 + 40 + (46 if loops else 0)
    y = top
    for i, v in enumerate(nodes):
        bx, bw = xs[i], widths[i]
        mark = _mark(p, i)
        s.rect(bx, y, bw, bh, mark, r=10)
        s.text(bx + (bw - 26) / 2, y + bh / 2, v, size=20, colour=_style(mark)[2] if mark else None)
        s.line(bx + bw - 26, y + 6, bx + bw - 26, y + bh - 6, colour=c("line"), width=1.5)
        if i < len(nodes) - 1 and i not in cut:
            nx = xs[i + 1]
            if i in back:                     # the link points left: node i + 1's next is node i
                s.line(nx - 2, y + bh / 2, bx + bw - 12, y + bh / 2, head=True, colour=c("ok"))
            elif double:
                s.line(bx + bw - 12, y + bh / 2 - 9, nx - 2, y + bh / 2 - 9, head=True)
                s.line(nx, y + bh / 2 + 9, bx + bw + 2, y + bh / 2 + 9, head=True, colour=c("cold"))
            else:
                s.line(bx + bw - 12, y + bh / 2, nx - 2, y + bh / 2, head=True)
    end_x = (xs[-1] + widths[-1]) if nodes else x0
    if nodes and circular:
        s.path("M %g %g C %g %g, %g %g, %g %g" % (end_x - 12, y + bh, end_x + 30, y + bh + 80,
                                                   x0 - 30, y + bh + 80, x0 + widths[0] / 2, y + bh + 2),
               head_at=(x0 + widths[0] / 2 - 2, y + bh + 20, x0 + widths[0] / 2, y + bh + 2))
    elif nodes and p.get("null_end", True):
        s.line(end_x - 12, y + bh / 2, end_x + 34, y + bh / 2, head=True)
        s.text(end_x + 64, y + bh / 2, "null", size=17, colour=c("muted"))
        end_x += 90
    for loop in loops:
        f, t = loop[0], loop[1]
        colour = c(loop[2]) if len(loop) > 2 else c("bad")
        fx = xs[f] + widths[f] - 13
        tx = xs[t] + widths[t] / 2
        lift = 44
        s.path("M %g %g C %g %g, %g %g, %g %g" % (fx, y, fx + 10, y - lift, tx, y - lift, tx, y - 2),
               colour=colour, width=3, head_at=(tx, y - 16, tx, y - 2))
    for idx, label in p.get("pointers", []):
        px = xs[idx] + widths[idx] / 2
        s.line(px, y0 + 8, px, y0 + 32, colour=c("hi"), head=True)
        s.text(px, y0, label, size=16, colour=c("hi"), mono=False, bold=True)
    return max(end_x - x0, 92), (top - y0) + bh + (100 if circular else 20)


def _tree_layout(node, depth, pos, out, wide=False):
    """In-order x positions, so a binary tree's left and right children stay on their sides.
    wide: a parent stands above the middle of its children, and an empty child (None) keeps a gap."""
    if node is None:
        return
    if isinstance(node, (str, int, float)):
        node = [node]
    label, kids = node[0], list(node[1:])
    if wide:
        ids = []
        for k in kids:
            ids.append(_tree_layout(k, depth + 1, pos, out, True) if k is not None else None)
            if k is None:
                pos[0] += .6
        me, ids = len(out), [k for k in ids if k is not None]
        xs = [out[k]["x"] for k in ids]
        middle = out[ids[0]]["x"] if len(ids) == 1 else (xs[0] + xs[-1]) / 2 if xs else pos[0]
        out.append(dict(label=label, x=middle, depth=depth, kids=ids))
        if not xs:
            pos[0] += 1
        return me
    binary = len(kids) == 2 or any(k is None for k in kids)
    ids = []
    if binary:
        left, right = (kids + [None, None])[:2]
        li = _tree_layout(left, depth + 1, pos, out) if left is not None else None
        me = len(out)
        out.append(dict(label=label, x=pos[0], depth=depth, kids=[]))
        pos[0] += 1
        ri = _tree_layout(right, depth + 1, pos, out) if right is not None else None
        out[me]["kids"] = [k for k in (li, ri) if k is not None]
        return me
    kid_ids = [_tree_layout(k, depth + 1, pos, out) for k in kids]
    me = len(out)
    xs = [out[k]["x"] for k in kid_ids]
    out.append(dict(label=label, x=(sum(xs) / len(xs)) if xs else pos[0], depth=depth, kids=kid_ids))
    if not xs:
        pos[0] += 1
    return me


def draw_box_tree(s, p, x0, y0):
    """A tree of boxes, for nodes with several keys or with whole words. A label may be "id~text": marks use
    the id, the text is shown. Two neighbours in the lowest row are joined by an arrow with p["chain"]."""
    out = []
    _tree_layout(p["tree"], 0, [0], out, True)
    ident = lambda n: str(n["label"]).split("~")[0]
    text = lambda n: str(n["label"]).split("~")[-1]
    size, dy, bh = p.get("text", 18), p.get("dy", 88), p.get("box_h", 40)
    width = lambda n: max(p.get("box_w", 36), len(text(n)) * size * .62 + 16)
    dx = p.get("dx") or max(width(n) for n in out if not n["kids"]) + 16
    left = min(n["x"] * dx - width(n) / 2 for n in out)
    for n in out:
        n["cx"], n["cy"] = x0 + n["x"] * dx - left + 4, y0 + n["depth"] * dy + bh / 2 + 4
    for n in out:
        for k in n["kids"]:
            m = out[k]
            hot = _mark(p, ident(m)) if _mark(p, ident(m)) and _mark(p, ident(n)) else None
            s.line(n["cx"], n["cy"] + bh / 2, m["cx"], m["cy"] - bh / 2, colour=_style(hot)[2] if hot else c("line"), width=2)
    for n in out:
        mark = _mark(p, ident(n))
        s.rect(n["cx"] - width(n) / 2, n["cy"] - bh / 2, width(n), bh, mark, r=7)
        s.text(n["cx"], n["cy"], text(n), size=size, colour=_style(mark)[2] if mark else None)
    if p.get("chain"):
        low = sorted((n for n in out if not n["kids"]), key=lambda n: n["cx"])
        for a, b in zip(low, low[1:]):
            y = a["cy"] + bh / 2 + 12
            s.line(a["cx"], y, b["cx"] - 4, y, colour=c("cold"), head=True)
    return (max(n["cx"] + width(n) / 2 for n in out) - x0 + 6,
            max(n["cy"] for n in out) - y0 + bh / 2 + (24 if p.get("chain") else 6))


def draw_labelled_tree(s, p, x0, y0):
    """A tree with words on its branches: nodes are (id, text[, mark]), the root first; edges are (parent, child[, text])."""
    size, bh = p.get("text", 17), 40
    dy = p.get("dy", 104 if any(len(e) > 2 for e in p["edges"]) else 82)
    nodes = {n[0]: dict(text=str(n[1]), mark=n[2] if len(n) > 2 else None, kids=[], depth=0) for n in p["nodes"]}
    for e in p["edges"]:
        nodes[e[0]]["kids"].append((e[1], e[2] if len(e) > 2 else ""))
    wide = lambda n: max(48, len(n["text"]) * size * .58 + 20)
    edge = [0]

    def place(n, depth):
        n["depth"] = depth
        if not n["kids"]:
            n["x"] = edge[0] + wide(n) / 2
            edge[0] += wide(n) + 18
            return
        begin = edge[0]
        for k, _ in n["kids"]:
            place(nodes[k], depth + 1)
        n["x"] = (nodes[n["kids"][0][0]]["x"] + nodes[n["kids"][-1][0]]["x"]) / 2
        edge[0] = max(edge[0], begin + wide(n) + 18)

    place(nodes[p["nodes"][0][0]], 0)
    left = min(n["x"] - wide(n) / 2 for n in nodes.values())
    for n in nodes.values():
        n["cx"], n["cy"] = x0 + n["x"] - left + 4, y0 + n["depth"] * dy + bh / 2 + 4
    for n in nodes.values():
        for k, label in n["kids"]:
            m = nodes[k]
            s.line(n["cx"], n["cy"] + bh / 2, m["cx"], m["cy"] - bh / 2, colour=c("line"), width=2)
            if label:
                x, y = (n["cx"] + m["cx"]) / 2, (n["cy"] + m["cy"]) / 2
                side = -1 if m["cx"] < n["cx"] else 1
                s.text(x + side * (len(label) * 4.4 + 12), y, label, size=14, colour=c("muted"))
    for n in nodes.values():
        s.rect(n["cx"] - wide(n) / 2, n["cy"] - bh / 2, wide(n), bh, n["mark"], r=7)
        s.text(n["cx"], n["cy"], n["text"], size=size, colour=_style(n["mark"])[2] if n["mark"] else None)
    return max(n["cx"] + wide(n) / 2 for n in nodes.values()) - x0 + 6, max(n["cy"] for n in nodes.values()) - y0 + bh / 2 + 6


def draw_tree(s, p, x0, y0):
    if p.get("nodes"):
        return draw_labelled_tree(s, p, x0, y0)
    if p.get("boxes") and p.get("tree") is not None:
        return draw_box_tree(s, p, x0, y0)
    out = []
    root = _tree_layout(p["tree"], 0, [0], out)
    if root is None:
        s.text(x0 + 80, y0 + 40, "(empty)", size=20, colour=c("muted"))
        return 160, 80
    dx, dy, r = p.get("dx", 64), p.get("dy", 92), p.get("r", 26)
    for n in out:
        n["cx"], n["cy"] = x0 + r + 8 + n["x"] * dx, y0 + r + 8 + n["depth"] * dy
    for n in out:
        for k in n["kids"]:
            m = out[k]
            s.line(n["cx"], n["cy"] + r, m["cx"], m["cy"] - r, colour=c("line"), width=2)
    for n in out:
        lab = n["label"]
        sub = None
        if isinstance(lab, str) and "|" in lab:
            lab, sub = lab.split("|", 1)
        mark = _mark(p, lab)
        colour = (p.get("colours") or {}).get(str(lab))
        fill = {"red": "var(--vk-3f1d24, #3f1d24)", "black": "var(--vk-020617, #020617)"}.get(colour)
        if p.get("wide") and len(str(lab)) > 4:         # a long text gets a box that is wide enough
            half = len(str(lab)) * 4.8 + 12
            s.rect(n["cx"] - half, n["cy"] - r, 2 * half, 2 * r, mark)
            s.text(n["cx"], n["cy"], lab, size=16, colour=_style(mark)[2] if mark else None)
            continue
        s.circle(n["cx"], n["cy"], r, mark, fill=fill if not mark else None)
        if colour == "red" and not mark:
            s.circle(n["cx"], n["cy"], r, "bad")
        s.text(n["cx"], n["cy"], lab, size=min(20, 90 / max(2, len(str(lab))) + 6),
               colour=_style(mark)[2] if mark else (c("bad") if colour == "red" else None))
        if sub:
            s.text(n["cx"] + r + 4, n["cy"] - r + 2, sub, size=13, colour=c("muted"), anchor="start")
    w = max(n["cx"] for n in out) - x0 + r + 40
    if p.get("wide"):
        w += max(len(str(n["label"])) for n in out) * 5
    h = max(n["cy"] for n in out) - y0 + r + 12
    return w, h


def draw_graph(s, p, x0, y0):
    unit = p.get("unit", 90)
    pos = {str(n[0]): (x0 + 40 + n[1] * unit, y0 + 40 + n[2] * unit) for n in p["nodes"]}
    r = 28
    for e in p.get("edges", []):
        a, b = str(e[0]), str(e[1])
        (x1, y1), (x2, y2) = pos[a], pos[b]
        ang = math.atan2(y2 - y1, x2 - x1)
        sx, sy = x1 + r * math.cos(ang), y1 + r * math.sin(ang)
        ex, ey = x2 - r * math.cos(ang), y2 - r * math.sin(ang)
        mark = _mark(p, "%s-%s" % (a, b)) or (None if p.get("directed") else _mark(p, "%s-%s" % (b, a)))
        colour = {"hi": c("hi"), "ok": c("ok"), "bad": c("bad"), "new": c("new"), "dim": c("line")}.get(mark, c("muted"))
        s.line(sx, sy, ex, ey, colour=colour, width=4 if mark and mark != "dim" else 2.5,
               head=bool(p.get("directed")), dash=mark == "dim")
        if len(e) > 2 and e[2] not in ("", None):
            mx, my = (sx + ex) / 2, (sy + ey) / 2
            s.rect(mx - 17, my - 13, 34, 26, None, r=5)
            s.text(mx, my, e[2], size=15, colour=colour if mark else c("hi"))
    for n in p["nodes"]:
        x, y = pos[str(n[0])]
        mark = _mark(p, n[0])
        s.circle(x, y, r, mark)
        s.text(x, y, n[3] if len(n) > 3 else n[0],
               size=min(18, 80 / max(4, len(str(n[3] if len(n) > 3 else n[0])))), colour=_style(mark)[2] if mark else None)
    w = max(v[0] for v in pos.values()) - x0 + 70
    h = max(v[1] for v in pos.values()) - y0 + 70
    return w, h


def draw_buckets(s, p, x0, y0):
    rows = p["buckets"]
    longest = max((len(str(v)) for ch in rows for v in ch), default=0)
    bw, bh, gap = max(110, longest * 11 + 16), 44, 36
    names = p.get("names")                  # names for the rows, in place of their numbers
    iw = max(56, max(map(len, names)) * 11 + 18) if names else 56
    for b, chain in enumerate(rows):
        y = y0 + b * (bh + 12)
        s.rect(x0, y, iw, bh, _mark(p, b), r=5)
        s.text(x0 + iw / 2, y + bh / 2, names[b] if names else b, size=17, colour=c("muted"))
        x = x0 + iw
        if not chain:
            s.text(x + 30, y + bh / 2, p.get("empty", "·"), size=18, colour=c("line"))
        for i, v in enumerate(chain):
            s.line(x + 2, y + bh / 2, x + gap - 2, y + bh / 2, head=True)
            x += gap
            mark = _mark(p, "%d:%d" % (b, i))
            s.rect(x, y, bw, bh, mark, r=8)
            s.text(x + bw / 2, y + bh / 2, v, size=min(18, 160 / max(2, len(str(v))) + 4),
                   colour=_style(mark)[2] if mark else None)
            x += bw
    width = iw + max((len(ch) for ch in rows), default=0) * (bw + gap) + 20
    return width, len(rows) * (bh + 12)


def draw_grid(s, p, x0, y0):
    rows = p["rows"]
    size = p.get("text", 16)
    longest = lambda values, k: max((len(str(v)) * k + 12 for v in values if len(str(v)) > 1), default=0)
    ch = p.get("cell_h", 44)
    cw = max(p.get("cell_w", 64), longest([v for row in rows for v in row if v is not None], size * .61), longest(p.get("col_labels", []), 9.2))
    left = max(60, longest(p["row_labels"], 9.2)) if p.get("row_labels") else 0       # as wide as the longest label needs
    ox = x0 + (left + 10 if left else 0)
    oy = y0 + (30 if p.get("col_labels") else 0)
    for j, lab in enumerate(p.get("col_labels", [])):
        s.text(ox + j * cw + cw / 2, y0 + 12, lab, size=15, colour=c("muted"))
    for i, row in enumerate(rows):
        if p.get("row_labels"):
            s.text(x0 + left, oy + i * ch + ch / 2, p["row_labels"][i], size=15, colour=c("muted"), anchor="end")
        for j, v in enumerate(row):
            mark = _mark(p, "%d,%d" % (i, j))
            empty = v in ("", None, 0) and p.get("sparse")
            s.rect(ox + j * cw + 1, oy + i * ch + 1, cw - 2, ch - 2, mark or ("dim" if empty else None), r=3)
            if v not in ("", None):
                s.text(ox + j * cw + cw / 2, oy + i * ch + ch / 2, v, size=size,
                       colour=_style(mark)[2] if mark else (c("line") if empty else None))
    return (ox - x0) + len(rows[0]) * cw if rows else 100, (oy - y0) + len(rows) * ch


def draw_plane(s, p, x0, y0):
    """Points, boxes and split lines on a square, for k-d trees and quadtrees."""
    size = p.get("size", 420)
    span = p.get("span", 10)
    k = size / span
    X = lambda v: x0 + v * k
    Y = lambda v: y0 + size - v * k
    s.rect(x0, y0, size, size, None, r=4)
    for r_ in p.get("rects", []):
        x1, y1, x2, y2 = r_[:4]
        s.rect(X(x1), Y(y2), (x2 - x1) * k, (y2 - y1) * k, r_[4] if len(r_) > 4 else "dim", r=2,
               dash=not (len(r_) > 4))
    for ln in p.get("lines", []):
        x1, y1, x2, y2 = ln[:4]
        s.line(X(x1), Y(y1), X(x2), Y(y2), colour=c(ln[4]) if len(ln) > 4 else c("line"), width=2)
    for pt in p.get("points", []):
        x, y, lab = pt[0], pt[1], pt[2] if len(pt) > 2 else ""
        mark = _mark(p, lab)
        s.circle(X(x), Y(y), 9, mark)
        if lab:
            left = len(pt) > 3 and pt[3] == "left"      # the name on the other side, away from a neighbour
            s.text(X(x) + (-14 if left else 14), Y(y) - (0 if left else 12), lab, size=15,
                   colour=_style(mark)[2] if mark else c("text"), anchor="end" if left else "start")
    return size, size


def draw_ring(s, p, x0, y0):
    """A circle with points on it: points = [[degrees, label], ...], clockwise from the top.
    Big points are `nodes` (named in p["nodes"]), and way = [[from, to], ...] is a walk clockwise in amber."""
    r, ox, oy = p.get("r", 170), x0 + 300, y0 + 210
    at = lambda deg, k=1.0: (ox + r * k * math.sin(math.radians(deg)), oy - r * k * math.cos(math.radians(deg)))
    s.circle(ox, oy, r, "dim")
    for a, b in p.get("way", []):
        b = b if b > a else b + 360
        (x1, y1), (x2, y2) = at(a, 1.13), at(b, 1.13)
        (x3, y3) = at(b - 4, 1.13)
        s.path("M %g %g A %g %g 0 %d 1 %g %g" % (x1, y1, r * 1.13, r * 1.13, b - a > 180, x2, y2), colour=c("hi"),
               width=3, head_at=(x3, y3, x2, y2))
    for deg, label in p["points"]:
        x, y = at(deg)
        big, mark = label in p.get("nodes", []), _mark(p, label)
        s.circle(x, y, 15 if big else 8, mark or ("cold" if big else None))
        tx, ty = at(deg, 1.3)
        side = math.sin(math.radians(deg))
        s.text(tx, ty, label, size=17, colour=_style(mark)[2] if mark else c("cold") if big else None, mono=False, bold=big,
               anchor="start" if side > .25 else "end" if side < -.25 else "middle")
    return 600, 420


GROUP_MAX_W = 1300   # wider than this side by side, and the items are stacked instead


def draw_group(s, p, x0, y0):
    """Several pictures side by side, or one above another when `vertical = true` or when side by
    side would be too wide to read at video size."""
    gap = p.get("gap", 70)
    sizes = [draw_any(Svg(), item, 0, 0) for item in p["items"]]     # measure first
    vertical = p.get("vertical", sum(w for w, _ in sizes) + gap * (len(sizes) - 1) > GROUP_MAX_W)
    x, y, w_all, h_all = x0, y0, 0, 0
    for item in p["items"]:
        w, hh = draw_any(s, item, x, y)
        if vertical:
            y += hh + 40
            w_all, h_all = max(w_all, w), y - y0 - 40
        else:
            x += w + gap
            w_all, h_all = x - x0 - gap, max(h_all, hh)
    return w_all, h_all


def nice_ticks(lo, hi, n=5):
    raw = (hi - lo) / n
    mag = 10 ** math.floor(math.log10(raw))
    size = next(k * mag for k in (1, 2, 2.5, 5, 10) if k * mag >= raw * .999)
    first = math.ceil(lo / size - 1e-9)
    return [round(k * size, 10) for k in range(first, math.floor(hi / size + 1e-9) + 1)]


def colour_of(mark, default="cold"):
    return c("muted" if mark == "dim" else mark or default)


def draw_chart(s, p, x0, y0):
    """A chart. x, y = (low, high); points = [(x, y, mark, label)], lines = [([(x, y), ...], mark, label)],
    segments = [(x1, y1, x2, y2, mark)], labels = [(x, y, text, mark)], areas = [([(x, y), ...], mark)]."""
    w, h = p.get("w", 560), p.get("h", 340)
    (xa, xb), (ya, yb) = p["x"], p["y"]
    ox, oy = x0 + 70, y0 + 10
    px = lambda v: ox + (v - xa) / (xb - xa) * w
    py = lambda v: oy + h - (v - ya) / (yb - ya) * h
    fmt = lambda v: "%g" % v
    s.rect(ox, oy, w, h, None, r=4)
    for t in p.get("xticks", nice_ticks(xa, xb)):
        lab = t if isinstance(t, tuple) else (t, fmt(t))
        s.line(px(lab[0]), oy, px(lab[0]), oy + h, colour=c("line"), width=.5)
        s.text(px(lab[0]), oy + h + 16, lab[1], size=14, colour=c("muted"), mono=False)
    for t in p.get("yticks", nice_ticks(ya, yb)):
        lab = t if isinstance(t, tuple) else (t, fmt(t))
        s.line(ox, py(lab[0]), ox + w, py(lab[0]), colour=c("line"), width=.5)
        s.text(ox - 8, py(lab[0]), lab[1], size=14, colour=c("muted"), mono=False, anchor="end")
    for pts, mark in p.get("areas", []):
        s.parts.append('<polygon points="%s" style="fill:%s;fill-opacity:.18"/>'
                       % (" ".join("%g,%g" % (px(a), py(b)) for a, b in pts), colour_of(mark)))
    for x1, y1, x2, y2, *m in p.get("segments", []):
        s.line(px(x1), py(y1), px(x2), py(y2), colour=colour_of(m[0] if m else None, "muted"), width=2,
               head=len(m) > 1 and m[1] == "head")
    used = 0
    for line in p.get("lines", []):
        pts, mark, label = (list(line) + [None, None])[:3]
        inside = [(a, min(max(b, ya), yb)) for a, b in pts]
        s.parts.append('<polyline points="%s" style="fill:none;stroke:%s;stroke-width:3;stroke-linejoin:round%s"/>'
                       % (" ".join("%g,%g" % (px(a), py(b)) for a, b in inside), colour_of(mark),
                          ";stroke-dasharray:7 6" if len(line) > 3 else ""))
        if label:
            s.line(ox + w + 14, oy + 14 + used * 26, ox + w + 40, oy + 14 + used * 26, colour=colour_of(mark), width=4)
            s.text(ox + w + 48, oy + 14 + used * 26, label, size=16, mono=False, anchor="start", colour=colour_of(mark))
            used += 1
    r = p.get("r", 6)
    for pt in p.get("points", []):
        a, b, mark, label = (list(pt) + [None, None])[:4]
        s.parts.append('<circle cx="%g" cy="%g" r="%g" style="fill:%s;stroke:%s;stroke-width:1.5"/>'
                       % (px(a), py(b), r, colour_of(mark, "text"), c("cell")))
        if label not in (None, ""):
            s.text(px(a) + r + 5, py(b) - r - 4, label, size=15, mono=False, anchor="start", colour=colour_of(mark, "text"))
    for a, b, text, *m in p.get("labels", []):
        s.text(px(a), py(b), text, size=16, mono=False, bold=True, colour=colour_of(m[0] if m else None, "text"))
    height = h + 34
    if p.get("xlabel"):
        s.text(ox + w / 2, oy + h + 40, p["xlabel"], size=16, colour=c("muted"), mono=False)
        height += 24
    if p.get("ylabel"):
        s.parts.append('<text transform="translate(%g %g) rotate(-90)" text-anchor="middle" dominant-baseline="central" '
                       'style="font-family:%s;font-size:16px;fill:%s">%s</text>'
                       % (x0 + 6, oy + h / 2, FONT, c("muted"), escape(p["ylabel"])))
    names = [len(line[2]) for line in p.get("lines", []) if len(line) > 2 and line[2]]
    return 70 + w + (56 + max(names) * 9 if names else 14), height + 10


def draw_bars(s, p, x0, y0):
    """Bars that lie down: items = [(name, value, mark, text)]. top = the value of a full bar."""
    items = [(list(i) + [None, None])[:4] for i in p["items"]]
    top = p.get("top") or max(abs(i[1]) for i in items) or 1
    names = max(len(str(i[0])) for i in items) * 9.5 + 14
    w, bh = p.get("w", 420), p.get("bar_h", 30)
    low = min(0, min(i[1] for i in items))
    zero = x0 + names + (-low / top * w if low < 0 else 0)
    longest = 0
    for k, (name, value, mark, text) in enumerate(items):
        y = y0 + k * (bh + 10)
        s.text(x0 + names - 10, y + bh / 2, name, size=17, mono=False, anchor="end", colour=colour_of(mark, "text"))
        width = max(abs(value) / top * w, 1.5)
        s.parts.append('<rect x="%g" y="%g" width="%g" height="%g" rx="4" style="fill:%s;fill-opacity:.85"/>'
                       % (zero if value >= 0 else zero - width, y, width, bh, colour_of(mark)))
        label = text if text is not None else "%g" % value
        s.text(zero + (width if value >= 0 else 0) + 9, y + bh / 2, label, size=16, mono=False, anchor="start")
        longest = max(longest, zero + (width if value >= 0 else 0) + 20 + len(str(label)) * 9 - x0)
    return longest, len(items) * (bh + 10)


def draw_heat(s, p, x0, y0):
    """A grid of numbers as colours: rows, with top = the strongest value, and text=False to hide the numbers."""
    rows = p["rows"]
    cw = p.get("cell", 44)
    ch = p.get("cell_h", cw)
    top = p.get("top") or max(abs(v) for r in rows for v in r) or 1
    left = max(map(len, map(str, p["row_labels"]))) * 9.5 + 12 if p.get("row_labels") else 0
    up = 26 if p.get("col_labels") else 0
    fmt = p.get("fmt", "%g")
    for j, lab in enumerate(p.get("col_labels") or []):
        s.text(x0 + left + j * cw + cw / 2, y0 + 10, lab, size=15, colour=c("muted"), mono=False)
    for i, row in enumerate(rows):
        if p.get("row_labels"):
            s.text(x0 + left - 8, y0 + up + i * ch + ch / 2, p["row_labels"][i], size=15, colour=c("muted"), mono=False, anchor="end")
        for j, v in enumerate(row):
            x, y = x0 + left + j * cw, y0 + up + i * ch
            mark = _mark(p, "%d,%d" % (i, j))
            s.parts.append('<rect x="%g" y="%g" width="%g" height="%g" style="fill:%s"/>' % (x, y, cw - 1, ch - 1, c("cell")))
            s.parts.append('<rect x="%g" y="%g" width="%g" height="%g" style="fill:%s;fill-opacity:%.3f;stroke:%s;stroke-width:%g"/>'
                           % (x, y, cw - 1, ch - 1, c(p.get("colour", "cold")) if v >= 0 else c("bad"),
                              min(abs(v) / top, 1) * .75, c(mark) if mark else c("line"), 3 if mark else .5))
            if p.get("text", True):
                s.text(x + cw / 2, y + ch / 2, fmt % v, size=p.get("size", 15))
    return left + len(rows[0]) * cw, up + len(rows) * ch


def draw_net(s, p, x0, y0):
    """Layers of units with lines between them. layers = [["a", "b"], ...], weights = [matrix, ...] makes strong
    links thick and negative ones red, names = a word under each layer. Marks: "layer:unit"."""
    layers, gx, gy, r = p["layers"], p.get("gx", 170), p.get("gy", 74), p.get("r", 26)
    most = max(map(len, layers))
    at = {}
    for a, layer in enumerate(layers):
        for b in range(len(layer)):
            at[a, b] = x0 + r + 6 + a * gx, y0 + r + 6 + (b + (most - len(layer)) / 2) * gy
    for a in range(len(layers) - 1):
        for b in range(len(layers[a])):
            for d in range(len(layers[a + 1])):
                weight = p["weights"][a][b][d] if p.get("weights") else None
                hot = _mark(p, "%d:%d-%d" % (a, b, d))
                colour = c(hot) if hot else c("line") if weight is None else c("cold" if weight >= 0 else "bad")
                (x1, y1), (x2, y2) = at[a, b], at[a + 1, d]
                s.line(x1 + r, y1, x2 - r, y2, colour=colour, width=3.5 if hot else 1.5 if weight is None else .5 + min(abs(weight), 4) * 1.2)
                if weight is not None and p.get("show_weights"):
                    s.text(x1 + (x2 - x1) * .34, y1 + (y2 - y1) * .34 - 9, "%.1f" % weight, size=13, colour=colour)
    for (a, b), (x, y) in at.items():
        mark = _mark(p, "%d:%d" % (a, b))
        s.circle(x, y, r, mark)
        s.text(x, y, layers[a][b], size=min(19, 90 / max(3, len(str(layers[a][b]))) + 3), colour=_style(mark)[2] if mark else None)
    h = most * gy + 6
    for a, name in enumerate(p.get("names", [])):
        s.text(x0 + r + 6 + a * gx, y0 + h + 8, name, size=16, colour=c("muted"), mono=False)
    return (len(layers) - 1) * gx + 2 * r + 60, h + (26 if p.get("names") else 0)


def draw_words(s, p, x0, y0):
    """Pieces of text side by side. under = a small word below each. arcs = [(from, to, strength, mark)] above."""
    words, size = p["words"], p.get("size", 19)
    widths = [max(p.get("min_w", 40), len(str(w)) * size * .62 + 20) for w in words]
    lift = 100 if p.get("arcs") else 0
    limit, x, y, spots = p.get("wrap", 1100), x0, y0 + lift, []
    row = 48 + (24 if p.get("under") else 0)
    for i, (w, word) in enumerate(zip(widths, words)):
        if x + w > x0 + limit and x > x0:
            x, y = x0, y + row + 8
        mark = _mark(p, i)
        s.rect(x, y, w, 42, mark, r=6)
        s.text(x + w / 2, y + 21, word, size=size, colour=_style(mark)[2] if mark else None)
        if p.get("under"):
            s.text(x + w / 2, y + 58, p["under"][i], size=14, colour=c("muted"), mono=False)
        spots.append(x + w / 2)
        x += w + 8
    for a, b, strength, *m in p.get("arcs", []):
        up = 24 + min(abs(spots[a] - spots[b]) * .22, 72)
        s.path("M %g %g C %g %g, %g %g, %g %g" % (spots[a], y0 + lift - 2, spots[a], y0 + lift - up, spots[b], y0 + lift - up, spots[b], y0 + lift - 2),
               colour=c(m[0] if m else "hi"), width=max(.6, strength * 7))
    width = min(sum(widths) + 8 * len(words), limit + max(widths))
    return width, (y - y0) + row


def draw_flow(s, p, x0, y0):
    """Boxes joined by arrows, from left to right or downwards: steps = [(text, mark, small text)]. back = a loop."""
    steps = [((i if isinstance(i, tuple) else (i,)) + (None, None))[:3] for i in p["steps"]]
    down = p.get("down", len(steps) > 5)
    needs = max(max(len(str(t)) * 10.0, len(str(u or "")) * 8) for t, _, u in steps)
    bw = max(p["box_w"], needs + 14) if p.get("box_w") else needs * 1.05 + 30
    bh, gap = 60 if any(u for _, _, u in steps) else 48, 36 if down else 44
    for i, (text, mark, small) in enumerate(steps):
        x, y = (x0, y0 + i * (bh + gap)) if down else (x0 + i * (bw + gap), y0)
        s.rect(x, y, bw, bh, mark, r=9)
        s.text(x + bw / 2, y + (bh / 2 if not small else 21), text, size=18, mono=False, bold=True, colour=_style(mark)[2] if mark else None)
        if small:
            s.text(x + bw / 2, y + 43, small, size=14, mono=False, colour=c("muted"))
        if i:
            a = (x + bw / 2, y - gap + 2, x + bw / 2, y - 3) if down else (x - gap + 2, y + bh / 2, x - 3, y + bh / 2)
            s.line(*a, head=True)
    n = len(steps)
    w, h = (bw, n * (bh + gap) - gap) if down else (n * (bw + gap) - gap, bh)
    if p.get("back"):
        if down:
            s.path("M %g %g h 50 V %g h -46" % (x0 + bw, y0 + h - bh / 2, y0 + bh / 2), colour=c("hi"), head_at=(x0 + bw + 40, y0 + bh / 2, x0 + bw + 2, y0 + bh / 2))
            s.text(x0 + bw + 62, y0 + h / 2, p["back"], size=16, mono=False, colour=c("hi"), anchor="start")
            w += 70 + len(p["back"]) * 9
        else:
            s.path("M %g %g v 40 H %g v -36" % (x0 + w - bw / 2, y0 + bh, x0 + bw / 2), colour=c("hi"), head_at=(x0 + bw / 2, y0 + bh + 30, x0 + bw / 2, y0 + bh + 2))
            s.text(x0 + w / 2, y0 + bh + 58, p["back"], size=16, mono=False, colour=c("hi"))
            h += 72
    return w, h


DRAW = dict(array=draw_array, stack=draw_stack, linked=draw_linked, tree=draw_tree, graph=draw_graph,
            buckets=draw_buckets, grid=draw_grid, plane=draw_plane, group=draw_group,
            ring=draw_ring, chart=draw_chart, bars=draw_bars, heat=draw_heat, net=draw_net, words=draw_words,
            flow=draw_flow)


def draw_any(s, p, x0, y0):
    top = 0
    if p.get("title"):
        s.text(x0, y0 + 12, p["title"], size=18, colour=c("muted"), mono=False, bold=True, anchor="start")
        top = 36
    w, h = DRAW[p["type"]](s, p, x0, y0 + top)
    h += top
    if p.get("note"):
        s.text(x0, y0 + h + 22, p["note"], size=17, colour=c("hi"), mono=False, anchor="start")
        h += 44
    # Titles and notes are drawn from the left edge; make room for them too.
    for text, px in ((p.get("title"), 9.6), (p.get("note"), 9.0)):
        if text:
            w = max(w, len(str(text)) * px + 8)
    return w, h


def svg(picture, pad=24):
    """The picture as a standalone, scalable SVG string."""
    s = Svg()
    w, h = draw_any(s, picture, pad, pad)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
            'role="img" style="max-width:100%%;height:auto">%s</svg>'
            % (w + 2 * pad, h + 2 * pad, w + 2 * pad, h + 2 * pad, s.body()))


def file_svg(picture):
    """The picture for a file of its own: fixed colours and a dark background, so it reads on any page."""
    import re
    text = re.sub(r"var\(--[\w-]+, *([^()]+)\)", r"\1", svg(picture))
    w, h = re.search(r'viewBox="0 0 (\d+) (\d+)"', text).groups()
    head = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %s %s" width="%s" height="%s" role="img">' % (w, h, w, h)
    return head + '<rect width="%s" height="%s" rx="12" fill="#0f172a"/>' % (w, h) + text[text.index(">") + 1:] + "\n"
