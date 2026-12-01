"""Generates SVG artwork for Nisha's GitHub profile README — website-style design."""
from pathlib import Path

BG      = "#0B1121"
SURFACE = "#111827"
PANEL   = "#1A2332"
INK     = "#E2E8F0"
MUTED   = "#94A3B8"
DIM     = "#64748B"
ACCENT  = "#22D3EE"
WARM    = "#FBBF24"

SANS = "'Inter','Segoe UI Variable Display','Segoe UI','SF Pro Display',-apple-system,'Helvetica Neue',sans-serif"
MONO = "'JetBrains Mono','SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

out = Path(__file__).parent / "assets"
out.mkdir(exist_ok=True)
(out / "icons").mkdir(exist_ok=True)


# ───────────────────────────────────────────── HERO ─────────────────
NODES = [
    (850, 105, 30, "API",   0.35),
    (1015, 78, 20, "Auth",  0.20),
    (1115, 155, 24, "DB",   0.28),
    (760, 225, 24, "AI",    0.30),
    (950, 198, 18, "Jobs",  0.18),
    (1078, 268, 16, "Cache",0.15),
    (878, 318, 26, "UI",    0.25),
]
EDGES = [(0,1),(0,2),(0,3),(0,4),(0,6),(1,2),(3,4),(4,5),(4,2),(6,3)]
PULSES = [(0, 4.5, 0.0), (2, 5.0, 1.5), (6, 4.0, 3.0)]
DOTS = [(0,2, 8.0, 0.0), (3,4, 6.0, 2.0), (0,6, 10.0, 4.0), (4,5, 5.0, 1.0)]

net_lines, net_nodes, net_dots = [], [], []

for a, b in EDGES:
    net_lines.append(
        f'    <line x1="{NODES[a][0]}" y1="{NODES[a][1]}" '
        f'x2="{NODES[b][0]}" y2="{NODES[b][1]}" '
        f'stroke="{ACCENT}" stroke-opacity="0.12" stroke-width="1.5"/>')

for i, (x, y, r, label, op) in enumerate(NODES):
    pulse = ""
    for pi, dur, delay in PULSES:
        if pi == i:
            pulse = (f'<animate attributeName="fill-opacity" '
                     f'values="{op};{op+0.12};{op}" dur="{dur}s" begin="{delay}s" repeatCount="indefinite"/>')
    net_nodes.append(
        f'    <circle cx="{x}" cy="{y}" r="{r}" fill="{ACCENT}" fill-opacity="{op}">{pulse}</circle>')
    net_nodes.append(
        f'    <text x="{x}" y="{y+4}" text-anchor="middle" '
        f'style="font:500 10px {SANS};fill:{INK};fill-opacity:0.55;">{label}</text>')

for a, b, dur, delay in DOTS:
    ax, ay = NODES[a][0], NODES[a][1]
    bx, by = NODES[b][0], NODES[b][1]
    net_dots.append(
        f'    <circle r="2" fill="{ACCENT}" fill-opacity="0.5">'
        f'<animateMotion path="M{ax},{ay} L{bx},{by}" dur="{dur}s" begin="{delay}s" repeatCount="indefinite"/>'
        f'</circle>')

header = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 400" width="1200" height="400" role="img" aria-labelledby="htitle hdesc">
  <title id="htitle">Nisha Karthikeyan — Software Engineer at Xenovex Technologies</title>
  <desc id="hdesc">Python backends, AI applications and full-stack products.</desc>
  <defs>
    <clipPath id="hclip"><rect width="1200" height="400" rx="16"/></clipPath>
  </defs>
  <g clip-path="url(#hclip)">
    <rect width="1200" height="400" fill="{BG}"/>
    <rect x="700" y="30" width="470" height="340" rx="20" fill="{SURFACE}"/>
{chr(10).join(net_lines)}
{chr(10).join(net_nodes)}
{chr(10).join(net_dots)}
    <text x="80" y="150" style="font:800 86px {SANS};fill:{INK};letter-spacing:-2.5px;">Nisha</text>
    <text x="80" y="242" style="font:800 86px {SANS};fill:{INK};letter-spacing:-2.5px;">Karthikeyan</text>
    <rect x="84" y="262" width="100" height="5" rx="2.5" fill="{ACCENT}"/>
    <text x="84" y="300" style="font:600 22px {SANS};fill:{ACCENT};">Software Engineer at Xenovex Technologies</text>
    <text x="84" y="332" style="font:400 17px {SANS};fill:{MUTED};">Python backends · AI applications · Full-stack products</text>
    <text x="84" y="370" style="font:400 15px {SANS};fill:{DIM};"><tspan fill="{WARM}">●</tspan>  Chennai, India</text>
  </g>
</svg>
"""
(out / "header.svg").write_text(header)


# ───────────────────────────────────────── TERMINAL ─────────────────
CHAR = 9.2
TOP, STEP, TX = 82, 27, 28
term_lines = [
    ("cmd", [("$ ", ACCENT), ("whoami", INK)], 0.3),
    ("out", [("Nisha Karthikeyan, software engineer at Xenovex Technologies, Chennai", MUTED)], 1.1),
    ("cmd", [("$ ", ACCENT), ("cat focus.txt", INK)], 1.6),
    ("out", [("Backend systems in Python, Django and FastAPI", MUTED)], 2.6),
    ("out", [("AI applications with LLMs, RAG and measured accuracy", MUTED)], 2.75),
    ("out", [("Production frontends in Angular and React", MUTED)], 2.9),
    ("cmd", [("$ ", ACCENT), ("./ship --checks tests,ci,security,docs", INK)], 3.4),
    ("out", [("✓ ", ACCENT), ("tested   ", INK), ("✓ ", ACCENT), ("containerised   ", INK),
             ("✓ ", ACCENT), ("deployed   ", INK), ("✓ ", ACCENT), ("documented", INK)], 4.9),
    ("cmd", [("$ ", ACCENT), ("echo $MOTTO", INK)], 5.4),
    ("out", [("Build it right, test it hard, ship it clean.", WARM)], 6.3),
]

clips, texts = [], []
for i, (kind, segs, t) in enumerate(term_lines):
    y = TOP + i * STEP
    tspans = "".join(f'<tspan fill="{c}">{s.replace("&", "&amp;")}</tspan>' for s, c in segs)
    if kind == "cmd":
        n = sum(len(s) for s, _ in segs)
        widths = ";".join(f"{k * CHAR:.1f}" for k in range(2, n + 1)) + ";880"
        dur = 0.06 * (n - 1)
        clips.append(
            f'<clipPath id="type{i}"><rect x="{TX}" y="{y-19}" height="{STEP}" width="0">'
            f'<animate attributeName="width" values="{widths}" calcMode="discrete" '
            f'begin="{t}s" dur="{dur:.2f}s" fill="freeze"/></rect></clipPath>')
        texts.append(f'<text x="{TX}" y="{y}" clip-path="url(#type{i})">{tspans}</text>')
    else:
        texts.append(
            f'<text x="{TX}" y="{y}" opacity="0">{tspans}'
            f'<animate attributeName="opacity" from="0" to="1" begin="{t}s" dur="0.25s" fill="freeze"/></text>')

prompt_y = TOP + len(term_lines) * STEP
term_h = prompt_y + 30

terminal = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {term_h}" width="900" height="{term_h}" role="img" aria-labelledby="ttitle">
  <title id="ttitle">Terminal: whoami → Nisha Karthikeyan, software engineer. Focus: backends, AI, frontends. Motto: build it right, test it hard, ship it clean.</title>
  <style>
    text {{ font: 400 15px {MONO}; white-space: pre; }}
    .bar {{ font: 500 13px {MONO}; fill: {DIM}; }}
  </style>
  <defs>
    <clipPath id="tframe"><rect width="900" height="{term_h}" rx="12"/></clipPath>
    {"".join(clips)}
  </defs>
  <g clip-path="url(#tframe)">
    <rect width="900" height="{term_h}" fill="{BG}"/>
    <rect width="900" height="40" fill="{PANEL}"/>
    <text class="bar" x="{TX}" y="25">nisha@xenovex: ~/profile</text>
    <circle cx="852" cy="20" r="4" fill="{ACCENT}"/>
    <text class="bar" x="842" y="25" text-anchor="end">online</text>
    {"".join(texts)}
    <text x="{TX}" y="{prompt_y}" opacity="0"><tspan fill="{ACCENT}">$</tspan><animate attributeName="opacity" from="0" to="1" begin="6.6s" dur="0.1s" fill="freeze"/></text>
    <rect x="{TX + 2*CHAR}" y="{prompt_y-15}" width="9" height="19" fill="{WARM}" opacity="0">
      <animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.01;0.5;0.51;1" begin="6.6s" dur="1.1s" repeatCount="indefinite"/>
    </rect>
  </g>
</svg>
"""
(out / "terminal.svg").write_text(terminal)


# ───────────────────────────────────────── FOOTER ───────────────────
footer = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 140" width="1200" height="140" role="img" aria-labelledby="ftitle">
  <title id="ftitle">Thanks for stopping by. Let's build something reliable. nishakarithikeyan@gmail.com</title>
  <defs>
    <clipPath id="fclip"><rect width="1200" height="140" rx="16"/></clipPath>
  </defs>
  <g clip-path="url(#fclip)">
    <rect width="1200" height="140" fill="{BG}"/>
    <rect x="80" y="20" width="5" height="100" rx="2.5" fill="{ACCENT}" fill-opacity="0.4"/>
    <text x="104" y="62" style="font:700 28px {SANS};fill:{INK};">Thanks for stopping by.</text>
    <text x="104" y="92" style="font:400 17px {SANS};fill:{MUTED};">Let's build something reliable.</text>
    <text x="104" y="118" style="font:500 14px {SANS};fill:{ACCENT};">nishakarithikeyan@gmail.com</text>
  </g>
</svg>
"""
(out / "footer.svg").write_text(footer)


# ───────────────────────────────────── SECTION ICONS ────────────────
G = f'fill="none" stroke="{ACCENT}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
A = f'fill="none" stroke="{WARM}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
icon_set = {
    "about": f'<path {G} d="M9 11l5 5-5 5"/><path {A} d="M16 22h7"/>',
    "build": f'<path {G} d="M16 7l8 4.5v9L16 25l-8-4.5v-9z"/><path {A} d="M8 11.5l8 4.5 8-4.5M16 16v9"/>',
    "stack": f'<path {G} d="M16 7l9 4.5-9 4.5-9-4.5z"/><path {A} d="M7 16l9 4.5 9-4.5"/><path {G} d="M7 20.5l9 4.5 9-4.5"/>',
    "architecture": (
        f'<path {A} d="M10 10L22 10M10 10l6 12M22 10l-6 12"/>'
        f'<circle cx="10" cy="10" r="3" fill="{PANEL}" stroke="{ACCENT}" stroke-width="2"/>'
        f'<circle cx="22" cy="10" r="3" fill="{PANEL}" stroke="{ACCENT}" stroke-width="2"/>'
        f'<circle cx="16" cy="22" r="3" fill="{PANEL}" stroke="{ACCENT}" stroke-width="2"/>'),
    "experience": (
        f'<rect {G} x="7" y="12" width="18" height="12" rx="2"/>'
        f'<path {G} d="M13 12v-2a1.5 1.5 0 0 1 1.5-1.5h3A1.5 1.5 0 0 1 19 10v2"/>'
        f'<path {A} d="M7 17h18"/>'),
    "education": (
        f'<path {G} d="M16 9l10 5-10 5-10-5z"/>'
        f'<path {G} d="M11 16.5v4c0 1.5 2.5 3 5 3s5-1.5 5-3v-4"/>'
        f'<path {A} d="M26 14v5"/>'),
    "activity": (
        f'<path {G} d="M6 17h4l2.5-6 4 11 2.5-6H26"/>'
        f'<circle cx="26" cy="16" r="1.5" fill="{WARM}"/>'),
}
for name, glyph in icon_set.items():
    (out / "icons" / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32" aria-hidden="true">'
        f'<rect width="32" height="32" rx="8" fill="{PANEL}"/>{glyph}</svg>\n')

print("SVGs written")
