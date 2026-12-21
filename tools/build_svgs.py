#!/usr/bin/env python3
"""Builds the animated README graphics in assets/ (light and dark variants)."""
import json
import random, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
TITLE = json.loads((OUT / "title-path.json").read_text())
# README graphics are transparent so they sit on GitHub's own canvas (light, dark and
# dimmed). Tiles are translucent ink rather than a solid grey that clashes with it.
PAL = {
    "light": dict(bg="#f4f4f2", well="#1f2328", wo=".07", a="#ff4a1c", b="#2340ff", ink="#1f2328"),
    "dark": dict(bg="#0e0e0f", well="#e6edf3", wo=".08", a="#ff4a1c", b="#5a74ff", ink="#e6edf3"),
}
for _p in PAL.values():
    _p["wf"] = f'fill="{_p["well"]}" fill-opacity="{_p["wo"]}"'

PIPS = {1: [4], 2: [2, 6], 3: [2, 4, 6], 4: [0, 2, 6, 8], 5: [0, 2, 4, 6, 8], 6: [0, 2, 3, 5, 6, 8]}


def die(x, y, s, v, cls="", fill=None, pip="#fff"):
    inner = s * 0.66
    step = inner / 3
    r = step * 0.31
    dots = "".join(
        f'<circle cx="{x + s * .17 + step * (k % 3 + .5):.1f}" cy="{y + s * .17 + step * (k // 3 + .5):.1f}" r="{r:.1f}" fill="{pip}"/>'
        for k in PIPS[v])
    f = f' fill="{fill}"' if fill else ""
    return (f'<g class="{cls}" style="transform-origin:{x + s / 2:.1f}px {y + s / 2:.1f}px">'
            f'<rect class="body" x="{x}" y="{y}" width="{s}" height="{s}" rx="{s * .22:.1f}"{f}/>'
            f'{dots}</g>')


def svg(w, h, body, css, p, bg=False):
    back = f'<rect width="{w}" height="{h}" fill="{p["bg"]}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
            f'{back}{body}</svg>')


def kf(name, frames):
    return f"@keyframes {name}{{" + "".join(f"{pct:.2f}%{{{props}}}" for pct, props in frames) + "}"


# ---------- hero ----------
MOVES = [(12, 0, 4, []), (13, 1, 5, [12]), (7, 0, 6, [12]), (11, 1, 3, []), (16, 0, 1, []),
         (17, 1, 6, [12, 16]), (18, 0, 1, [17]), (6, 1, 4, []), (14, 0, 6, [13]), (2, 1, 5, [])]
T = 11.0


def hero(mode):
    p = PAL[mode]
    W, H = 960, 360
    x1, y1, x2, y2 = TITLE["bb"]
    sc = 0.86
    th = (x2 - x1) * sc
    tx, ty = -0.30 * (y2 - y1) * sc, (H - th) / 2 + x2 * sc
    title = (f'<g class="title"><g transform="translate({tx - y1 * sc:.1f} {ty:.1f}) scale({sc}) rotate(-90)">'
             f'<defs><linearGradient id="tg" gradientUnits="userSpaceOnUse" x1="{x1:.0f}" y1="0" x2="{x2:.0f}" y2="0">'
             f'<stop offset="0" stop-color="{p["b"]}"/><stop offset="1" stop-color="{p["a"]}"/></linearGradient></defs>'
             f'<path fill="url(#tg)" d="{TITLE["d"]}"/></g></g>')
    s, g = 50, 8
    bw = 5 * s + 4 * g
    bx, by = 520, (H - bw) / 2
    cells = "".join(f'<rect x="{bx + (i % 5) * (s + g)}" y="{by + (i // 5) * (s + g)}" width="{s}" height="{s}" rx="{s * .22:.1f}" {p["wf"]}/>' for i in range(25))
    owner = {}
    events = {}
    for k, (c, o, v, fl) in enumerate(MOVES):
        t = 0.7 + k * 0.85
        events.setdefault(c, {"v": v, "o": o, "t": t, "flips": []})
        for j in fl:
            events[j]["flips"].append(t + 0.18)
    css = [".title{animation:rise 1.4s cubic-bezier(.2,.8,.2,1) both}@keyframes rise{from{opacity:0;transform:translateY(60px)}}"]
    dice = []
    pct = lambda t: t / T * 100
    end_a, end_b = 10.0, 10.6
    for n, (c, e) in enumerate(sorted(events.items())):
        x, y = bx + (c % 5) * (s + g), by + (c // 5) * (s + g)
        col = [p["a"], p["b"]]
        o = e["o"]
        fr = [(0, f"opacity:0;transform:scale(.4);fill:{col[o]}"),
              (pct(e["t"]), f"opacity:0;transform:scale(.4);fill:{col[o]}"),
              (pct(e["t"] + .25), f"opacity:1;transform:scale(1);fill:{col[o]}")]
        for ft in e["flips"]:
            fr += [(pct(ft), f"transform:scale(1);fill:{col[o]}"),
                   (pct(ft + .2), f"transform:scale(1.14);fill:{col[1 - o]}"),
                   (pct(ft + .36), f"transform:scale(1);fill:{col[1 - o]}")]
            o = 1 - o
        fr += [(pct(end_a), f"opacity:1;transform:scale(1);fill:{col[o]}"), (pct(end_b), f"opacity:0;transform:scale(.9);fill:{col[o]}"), (100, f"opacity:0;fill:{col[o]}")]
        # fill animates the rect, transform the group: split
        css.append(kf(f"g{n}", [(q, ";".join(x for x in pr.split(";") if not x.startswith("fill"))) for q, pr in fr]))
        css.append(kf(f"f{n}", [(q, ";".join(x for x in pr.split(";") if x.startswith("fill"))) for q, pr in fr]))
        css.append(f".c{n}{{animation:g{n} {T}s linear infinite}}.c{n} .body{{animation:f{n} {T}s linear infinite}}")
        dice.append(die(x, y, s, e["v"], f"c{n}"))
    return svg(W, H, title + cells + "".join(dice), "".join(css), p)


# ---------- rule panels ----------
# Transparent 300x160 panels. Every loop fades in, plays, fades out, and resets colours
# only while invisible, so no frame ever shows a half-blended (muddy) die.
PW, PH, DUR = 300, 160, "4.4s"
LIFE = kf("life", [(0, "opacity:0"), (6, "opacity:1"), (86, "opacity:1"), (92, "opacity:0"), (100, "opacity:0")])


def well(x, y, w, h, r, p):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" {p["wf"]}/>'


def life(inner):
    return f'<g class="life">{inner}</g>'


def label(x, y, text, p):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" '
            f'font-size="13" font-weight="500" fill="{p["ink"]}" fill-opacity=".5">{text}</text>')


def panel_pick(p):
    t, gap, s = 40, 8, 46
    x0, ty = 150 - (3 * t + 2 * gap) / 2, 14
    board = "".join(well(x0 + i * (t + gap), ty, t, t, 9, p) for i in range(3))
    hy = 98
    xa, xb = 150 - s - 8, 150 + 8
    dx, dy = (x0 + t + gap + t / 2) - (xb + s / 2), (ty + t / 2) - (hy + s / 2)
    css = (LIFE
           + kf("ring", [(0, "opacity:0"), (14, "opacity:0"), (20, "opacity:1"), (30, "opacity:1"), (36, "opacity:0"), (100, "opacity:0")])
           + kf("up", [(0, "transform:none"), (28, "transform:none"),
                       (48, f"transform:translate({dx:.1f}px,{dy:.1f}px) scale({t / s:.3f})"),
                       (100, f"transform:translate({dx:.1f}px,{dy:.1f}px) scale({t / s:.3f})")])
           + f".life{{animation:life {DUR} linear infinite}}.r{{animation:ring {DUR} ease infinite}}"
           f".u{{animation:up {DUR} cubic-bezier(.5,0,.15,1) infinite}}")
    ring = f'<rect class="r" x="{xb - 5}" y="{hy - 5}" width="{s + 10}" height="{s + 10}" rx="14" fill="none" stroke="{p["a"]}" stroke-width="2"/>'
    return svg(PW, PH, board + life(ring + die(xa, hy, s, 2, "", p["a"]) + die(xb, hy, s, 5, "u", p["a"])), css, p)


def panel_pass(p):
    s, tw, th, ty = 46, 124, 70, 30
    lx, rx = 150 - 10 - tw, 150 + 10
    trays = well(lx, ty, tw, th, 16, p) + well(rx, ty, tw, th, 16, p)
    labels = label(lx + tw / 2, ty + th + 24, "you", p) + label(rx + tw / 2, ty + th + 24, "them", p)
    dy = ty + (th - s) / 2
    x_left = lx + (tw - s) / 2
    x1 = rx + (tw - 2 * s - 8) / 2
    x2 = x1 + s + 8
    css = (LIFE
           + kf("slide", [(0, "transform:none"), (18, "transform:none"), (46, f"transform:translateX({x1 - x_left:.1f}px)"), (100, f"transform:translateX({x1 - x_left:.1f}px)")])
           + kf("tint", [(0, f"fill:{p['a']}"), (30, f"fill:{p['a']}"), (33, f"fill:{p['b']}"), (95, f"fill:{p['b']}"), (96, f"fill:{p['a']}"), (100, f"fill:{p['a']}")])
           + kf("roll", [(0, "opacity:0;transform:scale(.4) rotate(-40deg)"), (52, "opacity:0;transform:scale(.4) rotate(-40deg)"),
                         (60, "opacity:1;transform:scale(1.08) rotate(6deg)"), (65, "opacity:1;transform:none"), (100, "opacity:1;transform:none")])
           + f".life{{animation:life {DUR} linear infinite}}.s{{animation:slide {DUR} cubic-bezier(.5,0,.15,1) infinite}}"
           f".s .body{{animation:tint {DUR} linear infinite}}.n{{animation:roll {DUR} cubic-bezier(.2,.9,.3,1.2) infinite}}")
    return svg(PW, PH, trays + labels + life(die(x_left, dy, s, 2, "s", p["a"]) + die(x2, dy, s, 4, "n", p["b"])), css, p)


def panel_flip(p, mine, theirs):
    s, gap = 54, 12
    y = (PH - s) / 2
    xa, xb = 150 - s - gap / 2, 150 + gap / 2
    css = (LIFE
           + kf("drop", [(0, "opacity:0;transform:translateY(-28px) scale(.85)"), (14, "opacity:0;transform:translateY(-28px) scale(.85)"),
                         (26, "opacity:1;transform:none"), (100, "opacity:1;transform:none")])
           + kf("pop", [(0, "transform:none"), (36, "transform:none"), (41, "transform:scale(1.14)"), (48, "transform:none"), (100, "transform:none")])
           + kf("col", [(0, f"fill:{p['b']}"), (39, f"fill:{p['b']}"), (41, f"fill:{p['a']}"), (95, f"fill:{p['a']}"), (96, f"fill:{p['b']}"), (100, f"fill:{p['b']}")])
           + f".life{{animation:life {DUR} linear infinite}}.m{{animation:drop {DUR} cubic-bezier(.2,.9,.3,1.2) infinite}}"
           f".t{{animation:pop {DUR} ease-in-out infinite}}.t .body{{animation:col {DUR} linear infinite}}")
    wells = well(xa, y, s, s, 12, p) + well(xb, y, s, s, 12, p)
    return svg(PW, PH, wells + life(die(xa, y, s, mine, "m", p["a"]) + die(xb, y, s, theirs, "t", p["b"])), css, p)


# ---------- square cover (static, rendered to PNG) ----------
COVER = {0: (1, 5), 1: (0, 2), 3: (1, 4), 4: (0, 6), 6: (0, 3), 7: (1, 6), 8: (1, 2), 10: (0, 5), 11: (0, 1),
         13: (0, 4), 14: (1, 5), 15: (1, 1), 16: (0, 6), 18: (1, 3), 20: (0, 2), 21: (1, 4), 22: (0, 5), 25: (1, 6),
         26: (0, 3), 27: (0, 4), 29: (1, 2), 30: (0, 1), 32: (1, 5), 33: (0, 6), 35: (1, 3)}
B = 6  # board size


def cover(mode):
    p = PAL[mode]
    W = H = 560
    x1, y1, x2, y2 = TITLE["bb"]
    sc = 0.9
    tw, th = (x2 - x1) * sc, (y2 - y1) * sc
    s, g = 54, 7
    bw = B * s + (B - 1) * g
    top = (H - (th + 20 + bw)) / 2
    tx, ty = (W - tw) / 2 - x1 * sc, top - y1 * sc
    title = (f'<defs><linearGradient id="tg" gradientUnits="userSpaceOnUse" x1="{x1:.0f}" y1="0" x2="{x2:.0f}" y2="0">'
             f'<stop offset="0" stop-color="{p["b"]}"/><stop offset="1" stop-color="{p["a"]}"/></linearGradient></defs>'
             f'<path transform="translate({tx:.1f} {ty:.1f}) scale({sc})" fill="url(#tg)" d="{TITLE["d"]}"/>')
    bx, by = (W - bw) / 2, top + th + 20
    body = title
    for i in range(B * B):
        x, y = bx + (i % B) * (s + g), by + (i // B) * (s + g)
        body += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s * .22:.1f}" {p["wf"]}/>'
        if i in COVER:
            o, v = COVER[i]
            body += die(x, y, s, v, "", [p["a"], p["b"]][o])
    return svg(W, H, body, "", p)


def og(mode):
    """1200x630 social card: title on the left, board on the right."""
    p = PAL[mode]
    W, H = 1200, 630
    x1, y1, x2, y2 = TITLE["bb"]
    sc = 1.35
    tw, th = (x2 - x1) * sc, (y2 - y1) * sc
    tx, ty = 70 - x1 * sc, (H - th) / 2 - y1 * sc
    body = (f'<defs><linearGradient id="tg" gradientUnits="userSpaceOnUse" x1="{x1:.0f}" y1="0" x2="{x2:.0f}" y2="0">'
            f'<stop offset="0" stop-color="{p["b"]}"/><stop offset="1" stop-color="{p["a"]}"/></linearGradient></defs>'
            f'<path transform="translate({tx:.1f} {ty:.1f}) scale({sc})" fill="url(#tg)" d="{TITLE["d"]}"/>')
    s, g = 70, 8
    bw = B * s + (B - 1) * g
    bx, by = W - bw - 70, (H - bw) / 2
    for i in range(B * B):
        x, y = bx + (i % B) * (s + g), by + (i // B) * (s + g)
        body += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s * .22:.1f}" {p["wf"]}/>'
        if i in COVER:
            o, v = COVER[i]
            body += die(x, y, s, v, "", [p["a"], p["b"]][o])
    return svg(W, H, body, "", p, bg=True)


# ---------- winning ----------
WIN = json.loads((OUT / "win-text.json").read_text())


def winning(mode):
    """Two endings: a plain win and a tie, which orange also wins."""
    p = PAL[mode]
    W, H = 720, 300
    s, g = 22, 4
    bw = B * s + (B - 1) * g
    rng = random.Random(7)
    cases = [(20, 16, ""), (18, 18, "tie")]
    css = [kf("pop", [(0, "opacity:0;transform:scale(.5)"), (6, "opacity:0;transform:scale(.5)"), (14, "opacity:1;transform:none"),
                      (92, "opacity:1;transform:none"), (98, "opacity:0;transform:none"), (100, "opacity:0")]),
           kf("dim", [(0, "opacity:1"), (45, "opacity:1"), (52, "opacity:.35"), (92, "opacity:.35"), (98, "opacity:0"), (100, "opacity:0")]),
           kf("txt", [(0, "opacity:0;transform:translateY(10px)"), (48, "opacity:0;transform:translateY(10px)"),
                      (58, "opacity:1;transform:none"), (92, "opacity:1;transform:none"), (98, "opacity:0"), (100, "opacity:0")]),
           ".t{animation:txt 6s cubic-bezier(.2,.8,.2,1) infinite}.k1{animation:dim 6s infinite}"]
    t = WIN["Orange wins"]
    x1, y1, x2, y2 = t["bb"]
    sc = 0.4
    body = ""
    for n, (o_ct, b_ct, note) in enumerate(cases):
        cx = W / 4 + n * W / 2
        bx, by = cx - bw / 2, 28
        owners = [0] * o_ct + [1] * b_ct
        rng.shuffle(owners)
        for i, o in enumerate(owners):
            x, y = bx + (i % B) * (s + g), by + (i // B) * (s + g)
            d = (i % B + i // B) * .05 + n * .15
            css.append(f".c{n}_{i}{{animation:pop 6s {d:.2f}s cubic-bezier(.2,.9,.3,1.3) infinite backwards}}")
            body += (f'<g class="k{o}"><rect class="c{n}_{i}" style="transform-origin:{x + s / 2}px {y + s / 2}px" x="{x}" y="{y}" '
                     f'width="{s}" height="{s}" rx="{s * .22:.1f}" fill="{[p["a"], p["b"]][o]}"/></g>')
        tx = cx - (x1 + x2) / 2 * sc
        ty = by + bw + 30 - y1 * sc
        tail = f'<tspan fill="{p["ink"]}" fill-opacity=".45" font-weight="600" dx="10">{note}</tspan>' if note else ""
        body += (f'<g class="t"><g transform="translate({tx:.1f} {ty:.1f}) scale({sc})" fill="{p["a"]}">{t["svg"]}</g>'
                 f'<text x="{cx}" y="{ty + 50:.1f}" text-anchor="middle" font-family="Archivo, Helvetica Neue, Arial, sans-serif" '
                 f'font-weight="800" font-size="26" fill="{p["a"]}">{o_ct}<tspan fill="{p["ink"]}" fill-opacity=".35"> – </tspan>'
                 f'<tspan fill="{p["b"]}">{b_ct}</tspan>{tail}</text></g>')
    return svg(W, H, body, "".join(css), p)

def main():
    for mode in PAL:
        p = PAL[mode]
        files = {"rule-pick": panel_pick(p), "rule-pass": panel_pass(p),
                 "rule-flip": panel_flip(p, 5, 3), "rule-one": panel_flip(p, 1, 6),
                 "cover": cover(mode), "og": og(mode), "win": winning(mode)}
        for name, data in files.items():
            (OUT / f"{name}-{mode}.svg").write_text(data)
    import shutil, subprocess
    if shutil.which("rsvg-convert"):
        for mode in PAL:
            if mode == "light":
                subprocess.run(["rsvg-convert", "-o", str(OUT / f"og-{mode}.png"), str(OUT / f"og-{mode}.svg")], check=True)
            (OUT / f"og-{mode}.svg").unlink()
            subprocess.run(["rsvg-convert", "-z", "2", "-o", str(OUT / f"cover-{mode}.png"), str(OUT / f"cover-{mode}.svg")], check=True)
            (OUT / f"cover-{mode}.svg").unlink()
    print("ok", sorted(f.name for f in OUT.glob("*.svg")))


if __name__ == "__main__":
    main()
