#!/usr/bin/env python3
"""Generates every visual in /assets for the profile README.  Run: python3 gen.py

Colour grade (teal in the shadows, copper as the light source):
  Copper Tide  (complementary): Ink #0A0F14  Deep #0F3D3E  Teal #2E6F73  Mist #7FB3B8  Cream #FCE9D8  Copper #A14E22
  Burnt Copper (signature)    : Burnt #3B1F0E Rust #6A2E14  Copper #A14E22 Ember #D2693C Amber #E8A067 Cream #FCE9D8
Roles: Ink = frame, Deep/Teal = shadow + structure, Mist = quiet text, Cream = main text,
       Ember/Amber = practical lights (the only warm accents), Copper = solid warm surfaces.
"""
import os, math
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)

INK, DEEP, TEAL, MIST, CREAM = "#0A0F14", "#0F3D3E", "#2E6F73", "#7FB3B8", "#FCE9D8"
BURNT, RUST, COPPER, EMBER, AMBER = "#3B1F0E", "#6A2E14", "#A14E22", "#D2693C", "#E8A067"
MONO = "'SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"
SERIF = "Georgia,'Times New Roman',serif"
SANS = "'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"


def esc(s):
    return escape(s, {'"': "&quot;"})


COMMON = f"""
<linearGradient id="hair" x1="0" x2="1"><stop offset="0" stop-color="{MIST}" stop-opacity="0"/><stop offset=".15" stop-color="{MIST}" stop-opacity=".5"/><stop offset=".85" stop-color="{TEAL}" stop-opacity=".45"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></linearGradient>
<linearGradient id="warm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{AMBER}"/><stop offset="1" stop-color="{COPPER}"/></linearGradient>
<linearGradient id="rule" x1="0" x2="1"><stop offset="0" stop-color="{EMBER}"/><stop offset="1" stop-color="{EMBER}" stop-opacity="0"/></linearGradient>
<linearGradient id="flare" x1="0" x2="1"><stop offset="0" stop-color="{AMBER}" stop-opacity="0"/><stop offset=".5" stop-color="{CREAM}" stop-opacity=".95"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></linearGradient>
<radialGradient id="gW" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{EMBER}" stop-opacity=".36"/><stop offset=".55" stop-color="{COPPER}" stop-opacity=".12"/><stop offset="1" stop-color="{COPPER}" stop-opacity="0"/></radialGradient>
<radialGradient id="gC" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{TEAL}" stop-opacity=".5"/><stop offset=".6" stop-color="{DEEP}" stop-opacity=".28"/><stop offset="1" stop-color="{DEEP}" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="{INK}" stop-opacity="0"/><stop offset="1" stop-color="{INK}" stop-opacity=".78"/></radialGradient>
<filter id="blur2" x="-20%" y="-400%" width="140%" height="900%"><feGaussianBlur stdDeviation="2.5"/></filter>
<filter id="blur6" x="-50%" y="-100%" width="200%" height="300%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="7"/><feColorMatrix type="matrix" values="0 0 0 0 .99  0 0 0 0 .91  0 0 0 0 .85  1.6 0 0 0 -.62"/></filter>
"""


def svg(name, w, h, body, label, defs=""):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
         f'role="img" aria-label="{esc(label)}"><title>{esc(label)}</title><defs>{COMMON}{defs}</defs>{body}</svg>')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(s)


def T(x, y, s, size=14, fill=CREAM, fam=SANS, anchor="start", ls=0, w="normal", op=1, style="normal", kids=""):
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'letter-spacing="{ls}" font-weight="{w}" font-style="{style}" opacity="{op}">{esc(s)}{kids}</text>')


def page(name, w, h, inner, label, defs="", rx=14):
    clip = f'<clipPath id="cp"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath>'
    body = (f'<g clip-path="url(#cp)"><rect width="{w}" height="{h}" fill="{INK}"/>{inner}</g>'
            f'<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="{rx-.5}" fill="none" '
            f'stroke="{MIST}" stroke-opacity=".2" stroke-width="1.5"/>')
    svg(name, w, h, body, label, clip + defs)


def brackets(x1, y1, x2, y2, l=16, c=MIST, op=.4):
    return (f'<path d="M{x1} {y1+l}V{y1}H{x1+l} M{x2-l} {y1}H{x2}V{y1+l} M{x2} {y2-l}V{y2}H{x2-l} M{x1+l} {y2}H{x1}V{y2-l}" '
            f'fill="none" stroke="{c}" stroke-opacity="{op}" stroke-width="1.5"/>')


def pulse(attr, values, dur, begin="0s"):
    return f'<animate attributeName="{attr}" values="{values}" dur="{dur}" begin="{begin}" repeatCount="indefinite"/>'


# ---------------------------------------------------------------- header
def header():
    w, h, cx, cy, rx, ry = 880, 340, 690, 170, 190, 74
    s = [f'<rect x="-220" y="110" width="760" height="380" fill="url(#gC)"/>',
         f'<rect x="420" y="30" width="540" height="280" fill="url(#gW)"/>',
         f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{TEAL}" stroke-opacity=".6" stroke-dasharray="2 6"/>']
    for i in range(12):
        a = 2 * math.pi * i / 12
        s.append(f'<rect x="{cx+rx*math.cos(a)-2.5:.1f}" y="{cy+ry*math.sin(a)-2.5:.1f}" width="5" height="5" rx="1" fill="{MIST}" opacity=".7"/>')
    for i in range(3):
        b = f"{i*2}s"
        s.append(f'<ellipse cx="{cx}" cy="{cy}" rx="8" ry="3" fill="none" stroke="{MIST}" stroke-width="1.2" opacity="0">'
                 + pulse("rx", f"8;{rx}", "6s", b) + pulse("ry", f"3;{ry}", "6s", b)
                 + f'<animate attributeName="opacity" values="0;.75;0" keyTimes="0;.15;1" dur="6s" begin="{b}" repeatCount="indefinite"/></ellipse>')
    for a, b, dur, col, r, k in [(125, 46, 17, AMBER, 4.5, .1), (165, 62, 26, EMBER, 5.5, .55), (78, 28, 11, CREAM, 3.5, .8)]:
        path = f"M{cx-a},{cy} a{a},{b} 0 1,0 {2*a},0 a{a},{b} 0 1,0 {-2*a},0"
        s.append(f'<g><circle r="{r*2.6:.1f}" fill="{col}" opacity=".18"/><circle r="{r}" fill="{col}"/>'
                 f'<animateMotion dur="{dur}s" begin="-{dur*k:.1f}s" repeatCount="indefinite" path="{path}"/></g>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="3" fill="{CREAM}"/><circle cx="{cx}" cy="{cy}" r="8" fill="none" stroke="{CREAM}" stroke-opacity=".4"/>')
    s.append(f'<g><rect x="{cx-330}" y="{cy-3}" width="660" height="6" fill="url(#flare)" filter="url(#blur2)" opacity=".55"/>'
             f'<rect x="{cx-260}" y="{cy-.5}" width="520" height="1" fill="url(#flare)" opacity=".7"/>'
             f'<animate attributeName="opacity" values=".5;1;.5" dur="7s" repeatCount="indefinite"/></g>')
    s.append(brackets(40, 46, 840, 294))
    s.append(T(58, 124, "Software Engineer", 20, AMBER, SERIF, style="italic"))
    s.append(f'<text x="54" y="192" font-family="{SERIF}" font-size="74" fill="{CREAM}" letter-spacing="1">Hirushikanth'
             f'<animate attributeName="opacity" from="0" to="1" dur="1.8s" begin=".2s" fill="freeze"/></text>')
    s.append(f'<rect x="58" y="212" width="280" height="2" fill="url(#rule)"/>'
             f'<circle cy="213" r="2.4" fill="{CREAM}"><animate attributeName="cx" values="58;338" dur="5s" repeatCount="indefinite"/></circle>')
    x = 58
    for i, t in enumerate(["Full-Stack", "AI Systems", "Spatial Audio"]):
        s.append(T(x, 248, t, 17, MIST))
        x += len(t) * 8.6
        if i < 2:
            s.append(f'<rect x="{x+16:.1f}" y="234" width="1" height="16" fill="{EMBER}" opacity=".8"/>')
            x += 33
    s.append(f'<rect width="{w}" height="{h}" fill="url(#vig)"/>')
    s.append(f'<rect width="{w}" height="30" fill="{INK}"/><rect y="{h-30}" width="{w}" height="30" fill="{INK}"/>'
             f'<rect y="30" width="{w}" height=".6" fill="{MIST}" opacity=".15"/><rect y="{h-30.6}" width="{w}" height=".6" fill="{MIST}" opacity=".15"/>')
    s.append(T(56, 20, "TC 00:00:00:00", 10, MIST, MONO, ls=1.5, op=.7))
    s.append(f'<circle cx="788" cy="15" r="3.5" fill="{EMBER}">{pulse("opacity", "1;.2;1", "2s")}</circle>')
    s.append(T(840, 19, "REC", 10, CREAM, MONO, "end", 1.5, op=.85))
    s.append(f'<rect x="56" y="{h-15}" width="700" height="1" fill="{MIST}" opacity=".25"/>'
             f'<rect x="56" y="{h-15.5}" height="2" fill="{EMBER}"><animate attributeName="width" values="0;700" dur="16s" repeatCount="indefinite"/></rect>'
             f'<circle cy="{h-15}" r="3" fill="{CREAM}"><animate attributeName="cx" values="56;756" dur="16s" repeatCount="indefinite"/></circle>')
    s.append(T(840, h - 11, "24 fps", 10, MIST, MONO, "end", 1, op=.7))
    s.append(f'<rect width="{w}" height="{h}" filter="url(#grain)" opacity=".08"/>')
    page("header.svg", w, h, "".join(s), "Hirushikanth, Software Engineer. Full-Stack, AI Systems, Spatial Audio.")


# ---------------------------------------------------------------- intro (subtitles)
def intro():
    w, h = 880, 150
    L = ["I build across the whole stack: interfaces, APIs, data models and the systems behind them.",
         "I like understanding how things work under the hood, and most of what I make",
         "is dark, cinematic and a little obsessive about detail."]
    s = [f'<rect x="170" y="10" width="540" height="130" fill="url(#gC)" opacity=".5"/>',
         f'<rect x="40" y="18" width="800" height="1" fill="url(#hair)"/><rect x="40" y="131" width="800" height="1" fill="url(#hair)"/>']
    for i, l in enumerate(L):
        s.append(T(440, 62 + i * 30, l, 17, CREAM, anchor="middle", op=.94,
                   kids=f'<animate attributeName="opacity" from="0" to=".94" dur="1.2s" begin="{.4+.7*i:.1f}s" fill="freeze"/>'))
    page("intro.svg", w, h, "".join(s),
         "I build across the whole stack: interfaces, APIs, data models and the systems behind them. "
         "I like understanding how things work under the hood, and most of what I make is dark, cinematic and a little obsessive about detail.")


# ---------------------------------------------------------------- nav buttons
def nav(name, label):
    w, h = int(34 + len(label) * 9.2 + 30), 46
    body = (f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="22" fill="{DEEP}" fill-opacity=".55" stroke="{COPPER}" stroke-width="1.5"/>'
            f'<circle cx="22" cy="23" r="3.2" fill="{EMBER}">{pulse("opacity", "1;.25;1", "2.4s")}</circle>'
            + T(36, 28, label, 14.5, CREAM, w="600", ls=.6))
    svg(name, w, h, body, label)


# ---------------------------------------------------------------- section headers
def head(name, title, tc):
    w, h = 880, 64
    icon = (f'<g transform="translate(34,32)"><circle r="9" fill="none" stroke="{EMBER}" stroke-width="1.5"/>'
            f'<g stroke="{AMBER}" stroke-width="1" opacity=".8"><path d="M-9 0H9M-4.5 -7.8L4.5 7.8M-4.5 7.8L4.5 -7.8"/>'
            f'<animateTransform attributeName="transform" type="rotate" values="0;360" dur="14s" repeatCount="indefinite"/></g>'
            f'<circle r="2.2" fill="{CREAM}"/></g>')
    body = (icon + T(58, 40, title, 27, CREAM, SERIF, style="italic")
            + T(848, 38, "TC " + tc, 11, MIST, MONO, "end", 1.5, op=.75)
            + f'<rect x="20" y="53" width="840" height="1" fill="url(#hair)"/>'
            + f'<circle cy="53.5" r="6" fill="{AMBER}" opacity=".22"><animate attributeName="cx" values="20;860" dur="9s" repeatCount="indefinite"/></circle>'
            + f'<circle cy="53.5" r="2" fill="{AMBER}"><animate attributeName="cx" values="20;860" dur="9s" repeatCount="indefinite"/></circle>')
    svg(name, w, h, body, title)


# ---------------------------------------------------------------- about (a lit panel, no props)
def about():
    w, h, top = 880, 356, 28
    fields = [("Role", ["Software Engineer"]), ("Focus", ["Full-stack, AI agents,", "backend systems"]),
              ("Obsessed with", ["Spatial audio, clean ledgers"]), ("Learning", ["Rust, systems programming,", "architecture"]),
              ("Building", ["Spatial-audio tools, AI fact-checking,", "ledger-based finance apps"]), ("Exploring", ["Local LLMs,", "multi-agent workflows"]),
              ("Geeking out on", ["Audio codec internals,", "home theater tech"]), ("On the side", ["Investing, mostly the", "Colombo Stock Exchange"])]
    defs = f'<linearGradient id="scan" x1="0" x2="1"><stop offset="0" stop-color="{AMBER}" stop-opacity=".11"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></linearGradient>'
    s = [f'<rect x="-260" y="-220" width="780" height="540" fill="url(#gW)" opacity=".5"/>',
         f'<rect x="400" y="30" width="720" height="440" fill="url(#gC)" opacity=".75"/>']
    for k in range(5):
        s.append(f'<rect x="40" y="{top+76*k}" width="800" height="1" fill="url(#hair)"/>')
    s.append(f'<rect x="440" y="{top+12}" width="1" height="{76*4-24}" fill="{TEAL}" opacity=".4"/>')
    s.append(f'<g><rect x="40" y="{top+1}" width="800" height="75" fill="url(#scan)"/><circle cx="31" cy="{top+38}" r="2.4" fill="{EMBER}"/>'
             f'<animateTransform attributeName="transform" type="translate" calcMode="discrete" values="0 0;0 76;0 152;0 228" keyTimes="0;.25;.5;.75" dur="10s" repeatCount="indefinite"/></g>')
    for i, (lab, lines) in enumerate(fields):
        r, c = divmod(i, 2)
        x, y0 = 60 + c * 400, top + r * 76
        s.append(T(x, y0 + 28, lab, 13.5, AMBER, SERIF, style="italic"))
        for j, ln in enumerate(lines):
            s.append(T(x, y0 + 50 + j * 19, ln, 15.5, CREAM))
    page("about.svg", w, h, "".join(s),
         "Software Engineer focused on full-stack, AI agents and backend systems. Obsessed with spatial audio and clean ledgers. "
         "Learning Rust, systems programming and architecture. Building spatial-audio tools, AI fact-checking and ledger-based finance apps. "
         "Exploring local LLMs and multi-agent workflows. Geeking out on audio codec internals and home theater tech. "
         "Investing on the side, mostly the Colombo Stock Exchange.", defs)


# ---------------------------------------------------------------- project art (330 x 200)
def art_atmos():
    s = [f'<rect x="-30" y="10" width="390" height="260" fill="url(#gW)" opacity=".75"/>',
         f'<rect x="95" y="20" width="140" height="12" fill="{CREAM}" opacity=".1" filter="url(#blur6)"/><rect x="108" y="25" width="114" height="3" rx="1.5" fill="{CREAM}"/>',
         f'<rect x="62" y="44" width="206" height="132" rx="6" fill="{DEEP}" fill-opacity=".28" stroke="{TEAL}" stroke-opacity=".8"/>']
    for y in (70, 100, 130, 156):
        s.append(f'<rect x="59" y="{y-3}" width="6" height="6" rx="1" fill="{MIST}"/><rect x="265" y="{y-3}" width="6" height="6" rx="1" fill="{MIST}"/>')
    for x in (115, 165, 215):
        s.append(f'<rect x="{x-3}" y="173" width="6" height="6" rx="1" fill="{MIST}"/>')
    for x, y in ((120, 88), (210, 88), (120, 146), (210, 146)):
        s.append(f'<circle cx="{x}" cy="{y}" r="4" fill="none" stroke="{AMBER}" stroke-opacity=".65" stroke-dasharray="1.5 2"/>')
    s.append(f'<circle cx="165" cy="116" r="2.5" fill="{CREAM}" opacity=".8"/>')
    for path, dur, col, k in (("M95,80 C150,55 230,75 240,115 C245,155 170,160 125,140 C85,125 85,95 95,80 Z", 14, AMBER, .0),
                              ("M230,70 C200,100 150,100 110,150 C150,165 215,150 230,70 Z", 19, EMBER, .5)):
        s.append(f'<g><circle r="3.6" fill="{col}"/><circle r="3" fill="none" stroke="{col}" stroke-width="1.2" opacity="0">'
                 f'{pulse("r", "3;22", "2.4s")}<animate attributeName="opacity" values=".8;0" dur="2.4s" repeatCount="indefinite"/></circle>'
                 f'<animateMotion dur="{dur}s" begin="-{dur*k:.1f}s" repeatCount="indefinite" path="{path}"/></g>')
    return "".join(s)


def art_factcheck():
    N = {"A": (44, 100), "B": (118, 50), "C": (118, 150), "D": (208, 100), "E": (286, 100)}
    edges = [("A", "B", 0), ("A", "C", 0), ("B", "D", 1), ("C", "D", 1), ("D", "E", 2)]
    s = [f'<rect x="-60" y="-20" width="420" height="260" fill="url(#gC)" opacity=".9"/>']
    for a, b, _ in edges:
        (x1, y1), (x2, y2) = N[a], N[b]
        s.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{TEAL}" stroke-width="1.5" fill="none"/>')
    for a, b, k in edges:
        (x1, y1), (x2, y2) = N[a], N[b]
        t0, t1 = .05 + k * .3, .35 + k * .3
        s.append(f'<g opacity="0"><circle r="7" fill="{AMBER}" opacity=".25"/><circle r="3" fill="{AMBER}"/>'
                 f'<animateMotion dur="3.6s" repeatCount="indefinite" path="M{x1},{y1} L{x2},{y2}" calcMode="linear" keyPoints="0;0;1;1" keyTimes="0;{t0:.2f};{t1:.2f};1"/>'
                 f'<animate attributeName="opacity" calcMode="discrete" values="0;1;0" keyTimes="0;{t0:.2f};{t1:.2f}" dur="3.6s" repeatCount="indefinite"/></g>')
    for key, (x, y) in N.items():
        if key == "E":
            s.append(f'<circle cx="{x}" cy="{y}" r="22" fill="url(#gW)"/><circle cx="{x}" cy="{y}" r="9" fill="{EMBER}"/>')
        else:
            s.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{INK}" stroke="{MIST}" stroke-width="1.5"/><circle cx="{x}" cy="{y}" r="2.5" fill="{MIST}"/>')
    return "".join(s)


def art_tally():
    ws = [40, 70, 28, 86, 52, 62, 34, 76]
    s = [f'<rect x="-30" y="-10" width="390" height="260" fill="url(#gC)" opacity=".75"/>',
         T(148, 30, "Debit", 12.5, MIST, SERIF, "end", style="italic"), T(184, 30, "Credit", 12.5, AMBER, SERIF, style="italic"),
         f'<rect x="165.5" y="38" width="1" height="132" fill="{CREAM}" opacity=".35"/>']
    for i, v in enumerate(ws):
        y, b = 42 + i * 16.5, f"{i*.5}s"
        kt = 'keyTimes="0;.12;.82;1"'
        s.append(f'<rect x="165" y="{y}" width="0" height="9" rx="2" fill="{MIST}" opacity=".85">'
                 f'<animate attributeName="width" values="0;{v};{v};0" {kt} dur="7s" begin="{b}" repeatCount="indefinite"/>'
                 f'<animate attributeName="x" values="165;{165-v};{165-v};165" {kt} dur="7s" begin="{b}" repeatCount="indefinite"/></rect>'
                 f'<rect x="167" y="{y}" width="0" height="9" rx="2" fill="{AMBER}">'
                 f'<animate attributeName="width" values="0;{v};{v};0" {kt} dur="7s" begin="{b}" repeatCount="indefinite"/></rect>')
    s.append(T(165, 188, "Always balanced", 12.5, AMBER, SERIF, "middle", style="italic", op=.9))
    return "".join(s)


def wave(ph):
    pts = []
    for i in range(0, 49):
        x = 20 + i * 6
        env = math.sin(math.pi * (x - 20) / 288)
        y = 54 + env * (20 * math.sin(x / 20 + ph) + 8 * math.sin(x / 8 + 2 * ph))
        pts.append(f"{x},{y:.1f}")
    return "M" + " L".join(pts)


def art_sim():
    vp = (165, 100)
    s = [f'<rect x="-40" y="70" width="410" height="70" fill="url(#gW)" opacity=".7"/>',
         f'<rect x="0" y="{vp[1]}" width="330" height="1" fill="{MIST}" opacity=".6"/>']
    for xb in range(-180, 520, 60):
        s.append(f'<path d="M{vp[0]},{vp[1]} L{xb},200" stroke="{TEAL}" stroke-opacity=".6" fill="none"/>')
    for t in (.1, .22, .38, .58, .8, 1.0):
        y = vp[1] + 100 * t * t
        s.append(f'<rect x="0" y="{y:.1f}" width="330" height="1" fill="{TEAL}" opacity=".55"/>')
    vals = ";".join(wave(p) for p in (0, math.pi / 2, math.pi, 3 * math.pi / 2, 2 * math.pi))
    s.append(f'<path d="{wave(0)}" fill="none" stroke="{AMBER}" stroke-width="1.7" stroke-linecap="round"><animate attributeName="d" values="{vals}" dur="5s" repeatCount="indefinite"/></path>')
    return "".join(s)


def project(fname, title, status, desc, chips, art, label, dot=False):
    w, h = 880, 200
    s = [art(), f'<rect x="330" y="0" width="1" height="{h}" fill="{MIST}" opacity=".18"/>',
         T(366, 76, title, 28, CREAM, SERIF)]
    if dot:
        sx = 848 - len(status) * 7.2 - 16
        s.append(f'<circle cx="{sx:.1f}" cy="36" r="3.2" fill="{EMBER}">{pulse("opacity", "1;.25;1", "2s")}</circle>')
    s.append(T(848, 41, status, 14, AMBER, SERIF, "end", style="italic"))
    for i, d in enumerate(desc):
        s.append(T(366, 108 + i * 22, d, 14.5, CREAM, op=.82))
    x = 366
    for c in chips:
        cw = len(c) * 7.4 + 22
        s.append(f'<rect x="{x:.1f}" y="152" width="{cw:.1f}" height="26" rx="13" fill="{DEEP}" fill-opacity=".5" stroke="{TEAL}" stroke-opacity=".9"/>')
        s.append(T(f"{x+cw/2:.1f}", 169.5, c, 12.5, MIST, anchor="middle"))
        x += cw + 8
    page(fname, w, h, "".join(s), label)


# ---------------------------------------------------------------- experiments
def experiments():
    w, h = 880, 150
    s = [f'<rect x="-60" y="-40" width="560" height="240" fill="url(#gC)" opacity=".6"/>',
         f'<rect x="440" y="24" width="1" height="102" fill="{MIST}" opacity=".18"/>']
    ticks = "".join(f'<path d="M0 -26V-38" transform="rotate({k*30})"/>' for k in range(12))
    s.append(f'<g transform="translate(72,75)"><circle r="40" fill="none" stroke="{TEAL}" stroke-width="1.5"/><circle r="26" fill="none" stroke="{MIST}" stroke-opacity=".7"/>'
             f'<g stroke="{MIST}" stroke-opacity=".8">{ticks}</g><circle r="31" fill="none" stroke="{AMBER}" stroke-opacity=".7" stroke-dasharray="1.5 7"/>'
             f'<animateTransform attributeName="transform" type="rotate" additive="sum" values="0;360" dur="50s" repeatCount="indefinite"/>'
             f'<circle r="5" fill="{EMBER}"/></g>')
    s.append(T(140, 66, "Vedic Horoscope App", 22, CREAM, SERIF))
    s.append(T(140, 92, "High-precision Kundali Matching", 14.5, MIST))
    A = [18, 40, 26, 52, 34, 60, 22, 46, 30]
    M = [18, 26, 22, 40, 30, 34, 52, 46, 60]
    B = sorted(A)
    for i in range(9):
        v = [A[i], M[i], B[i], B[i], A[i]]
        s.append(f'<rect x="{456+i*13}" y="{105-v[0]}" width="8" height="{v[0]}" rx="2" fill="{MIST}">'
                 f'<animate attributeName="height" values="{";".join(map(str, v))}" dur="7s" repeatCount="indefinite"/>'
                 f'<animate attributeName="y" values="{";".join(str(105-q) for q in v)}" dur="7s" repeatCount="indefinite"/>'
                 f'<animate attributeName="fill" values="{MIST};{MIST};{AMBER};{AMBER};{MIST}" dur="7s" repeatCount="indefinite"/></rect>')
    s.append(T(590, 66, "Algorithm Visualizer", 22, CREAM, SERIF))
    s.append(T(590, 92, "Algorithms made visible", 14.5, MIST))
    page("experiments.svg", w, h, "".join(s),
         "More experiments: the Vedic Horoscope App with high-precision Kundali Matching, and an Algorithm Visualizer.")


# ---------------------------------------------------------------- stack (credits)
def stack():
    w, h = 880, 330
    rows = [("Languages", "JavaScript, TypeScript, Python, Java, Rust, C++, C#"), ("Frontend", "React, Vite, Tailwind CSS, Electron"),
            ("Backend", "Node.js, NestJS, FastAPI, .NET"), ("Data", "PostgreSQL, Prisma, SQLite"),
            ("AI", "LangGraph, Ollama, local LLMs"), ("Graphics and audio", "Three.js, wgpu, egui, CPAL"),
            ("Tooling", "Git, GitHub, Docker, Linux")]
    s = [f'<rect x="-120" y="40" width="620" height="340" fill="url(#gC)" opacity=".6"/>',
         f'<rect x="330" y="34" width="1" height="{h-68}" fill="{TEAL}" opacity=".6"/>',
         f'<circle cx="330.5" r="2.4" fill="{AMBER}"><animate attributeName="cy" values="34;{h-34}" dur="8s" repeatCount="indefinite"/></circle>']
    for i, (a, b) in enumerate(rows):
        y = 62 + i * 38
        s.append(T(310, y, a, 16, AMBER, SERIF, "end", style="italic"))
        s.append(T(352, y, b, 16, CREAM))
    page("stack.svg", w, h, "".join(s),
         "Languages: JavaScript, TypeScript, Python, Java, Rust, C++, C#. Frontend: React, Vite, Tailwind CSS, Electron. "
         "Backend: Node.js, NestJS, FastAPI, .NET. Data: PostgreSQL, Prisma, SQLite. AI: LangGraph, Ollama, local LLMs. "
         "Graphics and audio: Three.js, wgpu, egui, CPAL. Tooling: Git, GitHub, Docker, Linux.")


# ---------------------------------------------------------------- education (timeline)
def education():
    w, h = 880, 214
    cards = [(56, "2025", "Higher Diploma in Computing", "and Software Engineering", "Cardiff Metropolitan University"),
             (456, "2026", "BSc (Hons) Software Engineering", "Cardiff Metropolitan University programme", "ICBT Campus Colombo")]
    s = [f'<rect x="300" y="20" width="540" height="240" fill="url(#gW)" opacity=".55"/>',
         f'<rect x="40" y="76" width="800" height="1" fill="url(#hair)"/>',
         f'<circle cy="76.5" r="6" fill="{AMBER}" opacity=".22"><animate attributeName="cx" values="40;840" dur="9s" repeatCount="indefinite"/></circle>'
         f'<circle cy="76.5" r="2" fill="{AMBER}"><animate attributeName="cx" values="40;840" dur="9s" repeatCount="indefinite"/></circle>']
    for x, yr, a, b, c in cards:
        s.append(T(x, 56, yr, 34, AMBER, SERIF))
        s.append(f'<circle cx="{x+5}" cy="76.5" r="5" fill="{INK}" stroke="{EMBER}" stroke-width="1.5"/>')
        s.append(f'<rect x="{x}" y="96" width="368" height="96" rx="10" fill="{DEEP}" fill-opacity=".32" stroke="{TEAL}" stroke-opacity=".6"/>')
        s.append(T(x + 20, 126, a, 16.5, CREAM, w="600"))
        s.append(T(x + 20, 148, b, 15, CREAM, op=.85))
        s.append(T(x + 20, 174, c, 14, MIST))
    page("education.svg", w, h, "".join(s),
         "2026: BSc (Hons) Software Engineering, Cardiff Metropolitan University programme at ICBT Campus Colombo. "
         "2025: Higher Diploma in Computing and Software Engineering, Cardiff Metropolitan University.")



def spectro(cy=112):
    import random
    rnd, out = random.Random(11), []
    n = 18
    for side in (-1, 1):
        for i in range(n):
            x = 184 - i * 8 if side < 0 else 692 + i * 8
            env = (1 - i / n) ** .8
            top = 46 * env + 4
            hs = [top * rnd.uniform(.2, 1) for _ in range(4)]
            hs.append(hs[0])
            dur = rnd.uniform(1.5, 2.9)
            out.append(f'<rect x="{x}" y="{cy-hs[0]:.1f}" width="4.5" height="{2*hs[0]:.1f}" rx="2" fill="url(#warm)" opacity="{.3+.65*env:.2f}">'
                       f'<animate attributeName="height" values="{";".join(f"{2*q:.1f}" for q in hs)}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
                       f'<animate attributeName="y" values="{";".join(f"{cy-q:.1f}" for q in hs)}" dur="{dur:.2f}s" repeatCount="indefinite"/></rect>')
    return "".join(out)


# ---------------------------------------------------------------- footer (end card)
def footer():
    w, h = 880, 240
    s = [f'<rect x="-200" y="40" width="700" height="360" fill="url(#gC)"/>',
         f'<rect x="300" y="60" width="700" height="260" fill="url(#gW)" opacity=".8"/>',
         f'<g><rect x="140" y="111" width="600" height="6" fill="url(#flare)" filter="url(#blur2)" opacity=".5"/><rect x="200" y="113.5" width="480" height="1" fill="url(#flare)" opacity=".6"/>'
         f'<animateTransform attributeName="transform" type="translate" values="-90 0;90 0;-90 0" dur="14s" repeatCount="indefinite"/></g>',
         spectro(),
         brackets(40, 44, 840, 196),
         T(440, 128, "Let\u2019s build something.", 48, CREAM, SERIF, "middle"),
         T(440, 164, "hirushi123m@gmail.com", 17, AMBER, SANS, "middle", ls=.5),
         T(440, 190, "Curiosity-driven. Build-focused. Always improving.", 14, MIST, SANS, "middle", ls=1),
         f'<rect width="{w}" height="{h}" fill="url(#vig)"/>',
         f'<rect width="{w}" height="26" fill="{INK}"/><rect y="{h-26}" width="{w}" height="26" fill="{INK}"/>',
         T(440, h - 8, "Fin", 13, MIST, SERIF, "middle", style="italic", op=.8),
         f'<rect width="{w}" height="{h}" filter="url(#grain)" opacity=".08"/>']
    page("footer.svg", w, h, "".join(s),
         "Let\u2019s build something. hirushi123m@gmail.com. Curiosity-driven. Build-focused. Always improving.")


if __name__ == "__main__":
    header(); intro()
    nav("nav-linkedin.svg", "LinkedIn"); nav("nav-email.svg", "Email")
    for n, t, tc in [("about", "About", "00:00:12:00"), ("projects", "Featured Projects", "00:01:04:12"),
                     ("experiments", "More Experiments", "00:02:18:00"), ("stack", "Tech Stack", "00:03:02:08"),
                     ("education", "Education", "00:03:40:00"), ("activity", "GitHub Activity", "00:04:10:00")]:
        head(f"h-{n}.svg", t, tc)
    about()
    project("p-visualizer.svg", "Dolby Atmos Theater Visualizer", "Featured",
            ["A desktop object-based audio visualizer,", "successor to the Rust Theater Simulator."],
            ["Electron", "React", "Three.js"], art_atmos,
            "Dolby Atmos Theater Visualizer (featured): a desktop object-based audio visualizer, successor to the Rust Theater Simulator. Electron, React, Three.js.")
    project("p-factcheck.svg", "FactCheck AI", "Final year project",
            ["My final year project, an autonomous multi-agent", "fact-checking system on local LLMs."],
            ["Python", "FastAPI", "LangGraph", "Ollama", "React"], art_factcheck,
            "FactCheck AI: my final year project, an autonomous multi-agent fact-checking system on local LLMs. Python, FastAPI, LangGraph, Ollama, React.")
    project("p-tally.svg", "Tally", "Group expenses",
            ["A collaborative group expense tracker on a", "double-entry-inspired immutable event ledger."],
            ["NestJS", "Prisma", "PostgreSQL", "React"], art_tally,
            "Tally: a collaborative group expense tracker on a double-entry-inspired immutable event ledger. NestJS, Prisma, PostgreSQL, React.")
    project("p-simulator.svg", "Rust Theater Simulator", "In development",
            ["A lightweight spatial-audio player and simulator", "on a native Rust stack."],
            ["Rust", "wgpu", "egui", "CPAL"], art_sim,
            "Rust Theater Simulator (in development): a lightweight spatial-audio player and simulator on a native Rust stack. Rust, wgpu, egui, CPAL.", dot=True)
    experiments(); stack(); education(); footer()
    print("wrote", len(os.listdir(OUT)), "svgs to", OUT)
