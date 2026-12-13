import html, textwrap, random, os

# Copper Tide (complementary) x Burnt Copper (signature)
BG, RAISED, LINE = "#0A0F14", "#3B1F0E", "#6A2E14"   # ink, raised, hairline
IVORY, GOLD, LILAC = "#FCE9D8", "#D2693C", "#7FB3B8"  # cream, ember, mist
COPPER, AMBER, TEAL = "#A14E22", "#E8A067", "#2E6F73"
SANS = "'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
SERIF = "Georgia,'Times New Roman',serif"
MONO = "'SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"
W = 880
OUT = "assets"

def esc(s): return html.escape(s, quote=False)

def svg(w, h, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img">\n<defs>\n{defs}\n</defs>\n{body}\n</svg>\n')

def save(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)

COMMON_DEFS = f'''
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{AMBER}"/><stop offset="1" stop-color="{COPPER}"/></linearGradient>
<linearGradient id="panel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{RAISED}" stop-opacity="0.95"/><stop offset="1" stop-color="{RAISED}" stop-opacity="0.35"/></linearGradient>
<radialGradient id="glowG" cx="0.8" cy="0.2" r="0.7"><stop offset="0" stop-color="{COPPER}" stop-opacity="0.30"/><stop offset="1" stop-color="{COPPER}" stop-opacity="0"/></radialGradient>
<radialGradient id="glowL" cx="0.1" cy="0.9" r="0.7"><stop offset="0" stop-color="{TEAL}" stop-opacity="0.42"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>
'''

def bars(x0, x1, cy, maxh, n, seed, dur_base=1.6):
    random.seed(seed)
    step = (x1 - x0) / n
    out = []
    for i in range(n):
        x = x0 + i * step
        env = 0.35 + 0.65 * abs(__import__("math").sin(i / n * 3.14159 * 1.15 + 0.4))
        hs = [max(6, maxh * env * random.uniform(0.25, 1.0)) for _ in range(4)]
        hs.append(hs[0])
        ys = [cy - h / 2 for h in hs]
        dur = dur_base + random.uniform(0, 1.2)
        out.append(
            f'<rect x="{x:.1f}" y="{ys[0]:.1f}" width="{step*0.55:.1f}" height="{hs[0]:.1f}" rx="2" fill="url(#gold)" opacity="{0.35+0.6*env:.2f}">'
            f'<animate attributeName="height" values="{";".join(f"{h:.1f}" for h in hs)}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{";".join(f"{y:.1f}" for y in ys)}" dur="{dur:.2f}s" repeatCount="indefinite"/></rect>')
    return "\n".join(out)

def wrap_text(x, y, text, size, width_chars, fill, lh=1.5, family=SANS, opacity=1.0, weight="400"):
    lines = textwrap.wrap(text, width_chars)
    t = [f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" fill="{fill}" fill-opacity="{opacity}" font-weight="{weight}">']
    for i, ln in enumerate(lines):
        t.append(f'<tspan x="{x}" dy="{0 if i == 0 else size*lh:.1f}">{esc(ln)}</tspan>')
    t.append("</text>")
    return "\n".join(t), len(lines)

def pills(x, y, tags, maxw, stroke=LILAC, fill=BG, text=IVORY, size=11):
    out, cx, cy = [], x, y
    for t in tags:
        w = len(t) * size * 0.62 + 22
        if cx + w > x + maxw:
            cx, cy = x, cy + 30
        out.append(f'<rect x="{cx:.1f}" y="{cy}" width="{w:.1f}" height="24" rx="12" fill="{fill}" fill-opacity="0.7" stroke="{stroke}" stroke-opacity="0.55"/>')
        out.append(f'<text x="{cx + w/2:.1f}" y="{cy+16}" text-anchor="middle" font-family="{MONO}" font-size="{size}" fill="{text}">{esc(t)}</text>')
        cx += w + 8
    return "\n".join(out), cy + 24

# ───────── header ─────────
def header():
    h = 260
    body = f'''
<rect width="{W}" height="{h}" rx="18" fill="{BG}"/>
<rect width="{W}" height="{h}" rx="18" fill="url(#glowG)"/>
<rect width="{W}" height="{h}" rx="18" fill="url(#glowL)"/>
<rect x="0.75" y="0.75" width="{W-1.5}" height="{h-1.5}" rx="17.5" fill="none" stroke="{LILAC}" stroke-opacity="0.35" stroke-width="1.5"/>
{bars(540, 850, 130, 150, 28, 7)}
<text x="48" y="78" font-family="{MONO}" font-size="12" letter-spacing="3.5" fill="{GOLD}">SOFTWARE ENGINEER</text>
<text x="46" y="142" font-family="{SERIF}" font-size="68" fill="{IVORY}">Hirushikanth</text>
<text x="48" y="182" font-family="{SANS}" font-size="18" fill="{LILAC}" letter-spacing="0.5">Full-Stack  ·  AI Systems  ·  Spatial Audio</text>
<rect x="48" y="204" width="64" height="3" rx="1.5" fill="{GOLD}"/>
<rect x="120" y="204" width="14" height="3" rx="1.5" fill="{LILAC}"/>
'''
    save("header.svg", svg(W, h, body, COMMON_DEFS))

# ───────── intro ─────────
def intro():
    txt = ("I build across the whole stack: interfaces, APIs, data models and the systems behind them. "
           "I like understanding how things work under the hood, and most of what I make is dark, cinematic "
           "and a little obsessive about detail.")
    t, n = wrap_text(36, 40, txt, 17, 88, IVORY, lh=1.55)
    h = 40 + int(17 * 1.55) * (n - 1) + 34
    body = f'''
<rect width="{W}" height="{h}" rx="14" fill="{BG}"/>
<rect width="{W}" height="{h}" rx="14" fill="url(#panel)" fill-opacity="0.5"/>
<rect x="0" y="14" width="4" height="{h-28}" rx="2" fill="{GOLD}"/>
{t}
'''
    save("intro.svg", svg(W, h, body, COMMON_DEFS))

# ───────── nav buttons ─────────
def nav(name, label, primary=False):
    w, h = 190, 46
    fill = GOLD if primary else RAISED
    tc = BG if primary else IVORY
    stroke = GOLD if primary else LILAC
    body = f'''
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="23" fill="{fill}" stroke="{stroke}" stroke-opacity="0.8" stroke-width="1.5"/>
<text x="{w/2}" y="29" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="600" letter-spacing="0.6" fill="{tc}">{label}  ↗</text>
'''
    save(f"nav-{name}.svg", svg(w, h, body))

# ───────── section heading ─────────
def heading(name, num, title):
    h = 64
    tw = len(title) * 28 * 0.52
    body = f'''
<text x="2" y="26" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{GOLD}">{num}</text>
<text x="0" y="54" font-family="{SERIF}" font-size="30" fill="{IVORY}">{esc(title)}</text>
<rect x="{tw+24:.0f}" y="45" width="{W-tw-24:.0f}" height="1.5" fill="{LINE}"/>
<rect x="{tw+24:.0f}" y="44.5" width="60" height="2.5" rx="1" fill="{GOLD}"/>
'''
    save(f"h-{name}.svg", svg(W, h, body, COMMON_DEFS))

# ───────── about (code + now) ─────────
def about():
    h = 424
    K, S, T, P, C = LILAC, GOLD, IVORY, "#B9AEA3", LILAC
    lines = [
        (0, [("struct ", K), ("Hirushikanth ", T), ("{", P)]),
        (1, [("role", T), (": ", P), ("&'static str", K), (",", P)]),
        (1, [("focus", T), (": ", P), ("Vec<&'static str>", K), (",", P)]),
        (1, [("obsessed", T), (": ", P), ("Vec<&'static str>", K), (",", P)]),
        (1, [("learning", T), (": ", P), ("Vec<&'static str>", K), (",", P)]),
        (0, [("}", P)]),
        (0, []),
        (0, [("impl ", K), ("Hirushikanth ", T), ("{", P)]),
        (1, [("fn ", K), ("now", T), ("() -> ", P), ("Self ", K), ("{", P)]),
        (2, [("Self ", K), ("{", P)]),
        (3, [("role", T), (": ", P), ('"Software Engineer"', S), (",", P)]),
        (3, [("focus", T), (": ", P), ("vec!", K), ("[", P), ('"Full-Stack"', S), (", ", P), ('"AI Agents"', S), ("],", P)]),
        (3, [("obsessed", T), (": ", P), ("vec!", K), ("[", P), ('"Spatial Audio"', S), (", ", P), ('"Clean Ledgers"', S), ("],", P)]),
        (3, [("learning", T), (": ", P), ("vec!", K), ("[", P), ('"Rust"', S), (", ", P), ('"Systems"', S), (", ", P), ('"Architecture"', S), ("],", P)]),
        (2, [("}", P)]),
        (1, [("}", P)]),
        (0, [("}", P)]),
    ]
    cw = 7.7
    code = []
    for i, (ind, toks) in enumerate(lines):
        y = 78 + i * 20
        x = 28 + ind * 2 * cw
        ts = "".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for t, c in toks)
        code.append(f'<text x="{x:.1f}" y="{y}" xml:space="preserve" font-family="{MONO}" font-size="13">{ts}</text>')
    cw_panel = 520
    rows = [
        ("BUILDING", "Spatial-audio tools, AI fact-checking and ledger-based finance apps"),
        ("EXPLORING", "Local LLMs on consumer hardware and multi-agent workflows"),
        ("GEEKING OUT ON", "Audio codec internals (TrueHD, EAC-3, Atmos metadata) and home theater tech"),
        ("ON THE SIDE", "Investing, mostly the Colombo Stock Exchange"),
        ("DIGGING INTO", "Backend engineering, systems programming and architecture"),
    ]
    rx = cw_panel + 20
    rw = W - rx
    right = []
    y = 64
    for lab, txt in rows:
        right.append(f'<text x="{rx+24}" y="{y}" font-family="{MONO}" font-size="11" letter-spacing="2.5" fill="{GOLD}">{lab}</text>')
        t, n = wrap_text(rx + 24, y + 20, txt, 13, 40, IVORY, lh=1.45, opacity=0.9)
        right.append(t)
        y += 36 + 19 * n
    body = f'''
<rect width="{cw_panel}" height="{h}" rx="16" fill="{BG}"/>
<rect x="0.75" y="0.75" width="{cw_panel-1.5}" height="{h-1.5}" rx="15.5" fill="url(#panel)" fill-opacity="0.45" stroke="{LILAC}" stroke-opacity="0.35" stroke-width="1.5"/>
<circle cx="26" cy="24" r="5" fill="{LILAC}" fill-opacity="0.6"/><circle cx="44" cy="24" r="5" fill="{GOLD}" fill-opacity="0.8"/><circle cx="62" cy="24" r="5" fill="{IVORY}" fill-opacity="0.5"/>
<text x="{cw_panel-24}" y="28" text-anchor="end" font-family="{MONO}" font-size="11" fill="{LILAC}">hirushikanth.rs</text>
<rect x="0" y="44" width="{cw_panel}" height="1" fill="{LILAC}" fill-opacity="0.25"/>
{"".join(code)}
<g transform="translate({rx},0)"></g>
<rect x="{rx}" y="0" width="{rw}" height="{h}" rx="16" fill="{BG}"/>
<rect x="{rx+0.75}" y="0.75" width="{rw-1.5}" height="{h-1.5}" rx="15.5" fill="url(#panel)" fill-opacity="0.45" stroke="{LILAC}" stroke-opacity="0.35" stroke-width="1.5"/>
<rect x="{rx}" y="24" width="4" height="30" rx="2" fill="{GOLD}"/>
{"".join(right)}
'''
    save("about.svg", svg(W, h, body, COMMON_DEFS))

# ───────── project cards ─────────
def card(name, idx, domain, title, desc, tags, status=None, featured=False):
    w, h = 430, 262
    stroke = GOLD if featured else LILAC
    sw = 1.8 if featured else 1.3
    so = 0.9 if featured else 0.4
    top = f'<text x="24" y="38" font-family="{MONO}" font-size="11" letter-spacing="2.5" fill="{GOLD}">{idx}  /  {domain}</text>'
    badge = ""
    if status:
        label, kind = status
        bw = len(label) * 7.2 + 24
        if kind == "gold":
            badge = (f'<rect x="{w-24-bw:.1f}" y="22" width="{bw:.1f}" height="22" rx="11" fill="{GOLD}"/>'
                     f'<text x="{w-24-bw/2:.1f}" y="37" text-anchor="middle" font-family="{MONO}" font-size="10" letter-spacing="1.5" font-weight="700" fill="{BG}">{label}</text>')
        else:
            badge = (f'<rect x="{w-24-bw:.1f}" y="22" width="{bw:.1f}" height="22" rx="11" fill="none" stroke="{LILAC}"/>'
                     f'<text x="{w-24-bw/2:.1f}" y="37" text-anchor="middle" font-family="{MONO}" font-size="10" letter-spacing="1.5" fill="{IVORY}">{label}</text>')
    d, n = wrap_text(24, 112, desc, 13, 55, IVORY, lh=1.55, opacity=0.88)
    tg, _ = pills(24, h - 50, tags, w - 48)
    glow = f'<rect width="{w}" height="{h}" rx="16" fill="url(#glowG)"/>' if featured else ""
    body = f'''
<rect width="{w}" height="{h}" rx="16" fill="{BG}"/>
<rect width="{w}" height="{h}" rx="16" fill="url(#panel)"/>
{glow}
<rect x="0.9" y="0.9" width="{w-1.8}" height="{h-1.8}" rx="15" fill="none" stroke="{stroke}" stroke-opacity="{so}" stroke-width="{sw}"/>
<rect x="24" y="0" width="56" height="3" rx="1.5" fill="{GOLD}" fill-opacity="{1 if featured else 0.5}"/>
{top}
{badge}
<text x="24" y="82" font-family="{SERIF}" font-size="21" fill="{IVORY}">{esc(title)}</text>
{d}
{tg}
'''
    save(f"p-{name}.svg", svg(w, h, body, COMMON_DEFS))

# ───────── experiments ─────────
def experiments():
    items = [
        ("Vedic Horoscope App", "FastAPI + React/TypeScript, with Kundali Matching (Ashta Koota Milan) to high precision"),
        ("Algorithm Visualizer", "React frontend with a plain Java backend; an early learning project"),
    ]
    rh = 58
    h = 28 + rh * len(items)
    rows = []
    for i, (n, d) in enumerate(items):
        y = 18 + i * rh
        if i:
            rows.append(f'<rect x="28" y="{y-4}" width="{W-56}" height="1" fill="{LILAC}" fill-opacity="0.2"/>')
        rows.append(f'<circle cx="38" cy="{y+22}" r="4" fill="{GOLD}"/>')
        rows.append(f'<text x="58" y="{y+26}" font-family="{MONO}" font-size="14" fill="{GOLD}">{esc(n)}</text>')
        rows.append(f'<text x="58" y="{y+46}" font-family="{SANS}" font-size="13" fill="{IVORY}" fill-opacity="0.82">{esc(d)}</text>')
    body = f'''
<rect width="{W}" height="{h}" rx="16" fill="{BG}"/>
<rect x="0.75" y="0.75" width="{W-1.5}" height="{h-1.5}" rx="15.5" fill="url(#panel)" fill-opacity="0.45" stroke="{LILAC}" stroke-opacity="0.35" stroke-width="1.5"/>
{"".join(rows)}
'''
    save("experiments.svg", svg(W, h, body, COMMON_DEFS))

# ───────── stack ─────────
def stack():
    groups = [
        ("LANGUAGES", ["JavaScript", "TypeScript", "Python", "Java", "Rust", "C++", "C#"]),
        ("FRONTEND", ["React", "Vite", "Tailwind CSS", "Electron"]),
        ("BACKEND", ["Node.js", "NestJS", "FastAPI", ".NET"]),
        ("DATA", ["PostgreSQL", "Prisma", "SQLite"]),
        ("AI", ["LangGraph", "Ollama", "Local LLMs"]),
        ("GRAPHICS & AUDIO", ["Three.js", "wgpu", "egui", "CPAL"]),
        ("TOOLING", ["Git", "GitHub", "Docker", "Linux"]),
    ]
    y = 26
    parts = []
    for i, (lab, tags) in enumerate(groups):
        p, bottom = pills(200, y, tags, W - 200 - 28, stroke=GOLD if i % 2 == 0 else LILAC)
        parts.append(f'<text x="30" y="{y+16}" font-family="{MONO}" font-size="11" letter-spacing="2.5" fill="{GOLD}">{esc(lab)}</text>')
        parts.append(p)
        y = bottom + 22
    h = y + 4
    body = f'''
<rect width="{W}" height="{h}" rx="16" fill="{BG}"/>
<rect x="0.75" y="0.75" width="{W-1.5}" height="{h-1.5}" rx="15.5" fill="url(#panel)" fill-opacity="0.45" stroke="{LILAC}" stroke-opacity="0.35" stroke-width="1.5"/>
{"".join(parts)}
'''
    save("stack.svg", svg(W, h, body, COMMON_DEFS))

# ───────── education ─────────
def education():
    items = [
        ("2026", "BSc (Hons) Software Engineering", "Cardiff Metropolitan University programme  ·  ICBT Campus Colombo"),
        ("2025", "Higher Diploma in Computing & Software Engineering", "Cardiff Metropolitan University, UK"),
    ]
    rh = 72
    h = 36 + rh * len(items) - 20
    parts = [f'<rect x="141" y="40" width="2" height="{rh*(len(items)-1)}" fill="{LILAC}" fill-opacity="0.4"/>']
    for i, (yr, t, s) in enumerate(items):
        y = 34 + i * rh
        parts.append(f'<text x="112" y="{y+10}" text-anchor="end" font-family="{MONO}" font-size="15" fill="{GOLD}">{yr}</text>')
        parts.append(f'<circle cx="142" cy="{y+6}" r="6" fill="{BG}" stroke="{GOLD}" stroke-width="2"/>')
        parts.append(f'<text x="172" y="{y+10}" font-family="{SERIF}" font-size="18" fill="{IVORY}">{esc(t)}</text>')
        parts.append(f'<text x="172" y="{y+32}" font-family="{SANS}" font-size="13" fill="{LILAC}">{esc(s)}</text>')
    body = f'''
<rect width="{W}" height="{h}" rx="16" fill="{BG}"/>
<rect x="0.75" y="0.75" width="{W-1.5}" height="{h-1.5}" rx="15.5" fill="url(#panel)" fill-opacity="0.45" stroke="{LILAC}" stroke-opacity="0.35" stroke-width="1.5"/>
{"".join(parts)}
'''
    save("education.svg", svg(W, h, body, COMMON_DEFS))

# ───────── footer ─────────
def footer():
    h = 210
    body = f'''
<rect width="{W}" height="{h}" rx="18" fill="{BG}"/>
<rect width="{W}" height="{h}" rx="18" fill="url(#glowL)"/>
<rect width="{W}" height="{h}" rx="18" fill="url(#glowG)"/>
<rect x="0.75" y="0.75" width="{W-1.5}" height="{h-1.5}" rx="17.5" fill="none" stroke="{LILAC}" stroke-opacity="0.35" stroke-width="1.5"/>
{bars(470, 850, 105, 110, 30, 21)}
<text x="48" y="62" font-family="{MONO}" font-size="12" letter-spacing="3.5" fill="{GOLD}">GET IN TOUCH</text>
<text x="46" y="112" font-family="{SERIF}" font-size="40" fill="{IVORY}">Let's build something.</text>
<text x="48" y="146" font-family="{MONO}" font-size="15" fill="{GOLD}">hirushi123m@gmail.com</text>
<text x="48" y="180" font-family="{SERIF}" font-style="italic" font-size="14" fill="{LILAC}">Curiosity-driven. Build-focused. Always improving.</text>
'''
    save("footer.svg", svg(W, h, body, COMMON_DEFS))

header(); intro()
nav("github", "GitHub"); nav("linkedin", "LinkedIn"); nav("email", "Email", primary=True)
for n, num, t in [("about","01","About"),("projects","02","Featured Projects"),("experiments","03","More Experiments"),
                  ("stack","04","Tech Stack"),("education","05","Education"),("activity","06","GitHub Activity")]:
    heading(n, num, t)
about()
card("visualizer","01","AUDIO / DESKTOP","Dolby Atmos Theater Visualizer",
     "A desktop object-based audio visualizer that brings Atmos spatial audio to life on screen. The successor to my Rust-based Theater Simulator.",
     ["Electron","React","Three.js"], status=("FEATURED","gold"), featured=True)
card("factcheck","02","AI / MULTI-AGENT","FactCheck AI",
     "My final year project: an autonomous multi-agent fact-checking system (Extractor, Verifier, Reporter, Dialogue, Orchestrator) on local LLMs, running on a single 8 GB GPU.",
     ["Python","FastAPI","LangGraph","Ollama","React"])
card("tally","03","FINTECH / LEDGER","Tally",
     "A collaborative group expense tracker built on a double-entry-inspired, immutable event ledger. A zero-sum invariant across members keeps every balance provable.",
     ["NestJS","Prisma","PostgreSQL","React"])
card("simulator","04","AUDIO / NATIVE","Theater Simulator",
     "A lightweight spatial-audio player and simulator on a fully native Rust graphics and audio stack. Still in development, and the origin of the Visualizer.",
     ["Rust","wgpu","egui","CPAL"], status=("IN DEVELOPMENT","outline"))
experiments(); stack(); education(); footer()
print("ok")
