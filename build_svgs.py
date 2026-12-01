"""Generates the custom SVG artwork for Nisha's GitHub profile README."""
from pathlib import Path

INK = "#0F1C2E"      # blueprint ink (card background)
FLOOR = "#13283F"    # plan floor
PANEL = "#13233A"    # icon / title-bar panel
TEAL = "#5EEAD4"     # primary line colour
AMBER = "#F5B841"    # camera / highlight colour
PAPER = "#E8EEF5"    # primary text
MUTED = "#9FB0C6"    # secondary text
SLATE = "#7C8BA1"    # tertiary lines

SANS = "'Segoe UI Variable Display','Segoe UI','SF Pro Display',-apple-system,'Helvetica Neue',Ubuntu,Arial,sans-serif"
MONO = "'JetBrains Mono','SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

out = Path(__file__).parent / "assets"


# ---------------------------------------------------------------- header
def cone(cx, cy, angle, begin):
    return f"""
    <g transform="translate({cx} {cy}) rotate({angle})">
      <path d="M0 0L196.6 -137.7A240 240 0 0 1 196.6 137.7Z" fill="url(#cone)" stroke="{AMBER}" stroke-opacity="0.35" stroke-width="1">
        <animateTransform attributeName="transform" type="rotate" values="-9;9;-9" dur="9s" begin="{begin}" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/>
      </path>
    </g>"""


header = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 340" width="1200" height="340" role="img" aria-labelledby="title desc">
  <title id="title">Nisha Karthikeyan, Software Engineer at Xenovex Technologies</title>
  <desc id="desc">Python backends, AI applications and full-stack products. Drawn as a floor plan where backend, AI and frontend rooms are fully covered.</desc>
  <style>
    .name {{ font: 700 72px {SANS}; fill: {PAPER}; letter-spacing: -1.5px; }}
    .role {{ font: 600 22px {SANS}; fill: {TEAL}; }}
    .desc {{ font: 400 16px {SANS}; fill: {MUTED}; }}
    .chip {{ font: 500 15px {SANS}; fill: {PAPER}; }}
    .room {{ font: 500 13px {SANS}; fill: {MUTED}; paint-order: stroke; stroke: {FLOOR}; stroke-width: 5px; }}
    .cam  {{ font: 500 12px {MONO}; fill: {AMBER}; paint-order: stroke; stroke: {FLOOR}; stroke-width: 5px; }}
    .legend {{ font: 500 13px {MONO}; }}
  </style>
  <defs>
    <clipPath id="card"><rect width="1200" height="340" rx="20"/></clipPath>
    <clipPath id="building"><rect x="660" y="40" width="490" height="260"/></clipPath>
    <pattern id="minor" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M24 0H0V24" fill="none" stroke="{TEAL}" stroke-opacity="0.07"/>
    </pattern>
    <pattern id="major" width="120" height="120" patternUnits="userSpaceOnUse">
      <path d="M120 0H0V120" fill="none" stroke="{TEAL}" stroke-opacity="0.14"/>
    </pattern>
    <pattern id="samples" x="660" y="40" width="20" height="20" patternUnits="userSpaceOnUse">
      <circle cx="10" cy="10" r="1.6" fill="{TEAL}" fill-opacity="0.6"/>
    </pattern>
    <radialGradient id="cone" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="240">
      <stop offset="0" stop-color="{AMBER}" stop-opacity="0.55"/>
      <stop offset="1" stop-color="{AMBER}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="veil" x1="0" x2="1">
      <stop offset="0" stop-color="{INK}" stop-opacity="0.95"/>
      <stop offset="0.75" stop-color="{INK}" stop-opacity="0.85"/>
      <stop offset="1" stop-color="{INK}" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <g clip-path="url(#card)">
    <rect width="1200" height="340" fill="{INK}"/>
    <rect width="1200" height="340" fill="url(#minor)"/>
    <rect width="1200" height="340" fill="url(#major)"/>
    <rect width="640" height="340" fill="url(#veil)"/>

    <!-- Floor plan: three rooms, each covered by a sweeping camera -->
    <g clip-path="url(#building)">
      <rect x="660" y="40" width="490" height="260" fill="{FLOOR}"/>
      <rect x="660" y="40" width="490" height="260" fill="url(#samples)" opacity="0">
        <animate attributeName="opacity" from="0" to="1" begin="0.6s" dur="1.8s" fill="freeze"/>
      </rect>
      {cone(666, 46, 52, "0s")}
      {cone(1144, 46, 150, "-3s")}
      {cone(1144, 294, 212, "-6s")}
    </g>

    <g fill="none" stroke="{PAPER}" stroke-opacity="0.85" stroke-width="4" stroke-linecap="square">
      <rect x="660" y="40" width="490" height="260"/>
      <path d="M860 40V150M860 195V300M860 180H990M1035 180H1150"/>
    </g>
    <g fill="none" stroke="{SLATE}" stroke-width="1.5">
      <path d="M860 195H815"/>
      <path d="M860 150A45 45 0 0 0 815 195" stroke-dasharray="3 4"/>
      <path d="M1035 180V225"/>
      <path d="M990 180A45 45 0 0 0 1035 225" stroke-dasharray="3 4"/>
    </g>

    <text class="room" x="760" y="252" text-anchor="middle">Backend</text>
    <text class="room" x="1005" y="120" text-anchor="middle">AI lab</text>
    <text class="room" x="960" y="252" text-anchor="middle">Frontend</text>

    <g fill="{AMBER}" stroke="{INK}" stroke-width="3">
      <circle cx="666" cy="46" r="7"/>
      <circle cx="1144" cy="46" r="7"/>
      <circle cx="1144" cy="294" r="7"/>
    </g>
    <text class="cam" x="680" y="72">cam 1</text>
    <text class="cam" x="1132" y="72" text-anchor="end">cam 2</text>
    <text class="cam" x="1132" y="280" text-anchor="end">cam 3</text>

    <text class="legend" x="660" y="326"><tspan fill="{AMBER}">3 disciplines</tspan><tspan fill="{TEAL}" dx="28">full-stack coverage</tspan><tspan fill="{MUTED}" dx="28">0 blind spots</tspan></text>

    <!-- Name block -->
    <text class="name" x="60" y="112">Nisha</text>
    <text class="name" x="60" y="184">Karthikeyan</text>
    <text class="role" x="64" y="228">Software Engineer at Xenovex Technologies</text>
    <text class="desc" x="64" y="258">Python backends, AI applications and full-stack products</text>
    <rect x="64" y="278" width="404" height="34" rx="17" fill="{AMBER}" fill-opacity="0.08" stroke="{AMBER}" stroke-opacity="0.6"/>
    <circle cx="84" cy="295" r="5" fill="{AMBER}"/>
    <text class="chip" x="98" y="300">Python · Django · FastAPI · Angular · PostgreSQL</text>
  </g>
</svg>
"""
(out / "header.svg").write_text(header)


# ---------------------------------------------------------------- terminal
CHAR = 9.2      # generous monospace advance at 15px, so typing never clips a glyph
TOP, STEP, X = 82, 27, 28
lines = [
    # (kind, segments, start time)
    ("cmd", [("$ ", TEAL), ("whoami", PAPER)], 0.3),
    ("out", [("Nisha Karthikeyan, software engineer at Xenovex Technologies, Chennai", MUTED)], 1.1),
    ("cmd", [("$ ", TEAL), ("cat focus.txt", PAPER)], 1.6),
    ("out", [("Backend systems in Python, Django and FastAPI", MUTED)], 2.6),
    ("out", [("AI applications with LLMs, RAG and measured accuracy", MUTED)], 2.75),
    ("out", [("Production frontends in Angular and React", MUTED)], 2.9),
    ("cmd", [("$ ", TEAL), ("./ship --checks tests,ci,security,docs", PAPER)], 3.4),
    ("out", [("✓ ", TEAL), ("tested   ", PAPER), ("✓ ", TEAL), ("containerised   ", PAPER),
             ("✓ ", TEAL), ("deployed on AWS   ", PAPER), ("✓ ", TEAL), ("documented", PAPER)], 4.9),
    ("cmd", [("$ ", TEAL), ("echo $MOTTO", PAPER)], 5.4),
    ("out", [("Build it right, test it hard, ship it clean.", AMBER)], 6.3),
]

clips, texts = [], []
for i, (kind, segs, t) in enumerate(lines):
    y = TOP + i * STEP
    tspans = "".join(f'<tspan fill="{c}">{s.replace("&", "&amp;")}</tspan>' for s, c in segs)
    if kind == "cmd":
        n = sum(len(s) for s, _ in segs)
        widths = ";".join(f"{k * CHAR:.1f}" for k in range(2, n + 1)) + ";880"
        dur = 0.06 * (n - 1)
        clips.append(
            f'<clipPath id="type{i}"><rect x="{X}" y="{y - 19}" height="{STEP}" width="0">'
            f'<animate attributeName="width" values="{widths}" calcMode="discrete" begin="{t}s" dur="{dur:.2f}s" fill="freeze"/>'
            f"</rect></clipPath>")
        texts.append(f'<text x="{X}" y="{y}" clip-path="url(#type{i})">{tspans}</text>')
    else:
        texts.append(
            f'<text x="{X}" y="{y}" opacity="0">{tspans}'
            f'<animate attributeName="opacity" from="0" to="1" begin="{t}s" dur="0.25s" fill="freeze"/></text>')

prompt_y = TOP + len(lines) * STEP
height = prompt_y + 30
terminal = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {height}" width="900" height="{height}" role="img" aria-labelledby="title">
  <title id="title">whoami: Nisha Karthikeyan, software engineer at Xenovex Technologies, Chennai. Focus: backend systems in Python, Django and FastAPI; AI applications with LLMs, RAG and measured accuracy; production frontends in Angular and React. Every build tested, containerised, deployed on AWS and documented. Motto: build it right, test it hard, ship it clean.</title>
  <style>
    text {{ font: 400 15px {MONO}; white-space: pre; }}
    .bar {{ font: 500 13px {MONO}; fill: {SLATE}; }}
  </style>
  <defs>
    <clipPath id="frame"><rect width="900" height="{height}" rx="16"/></clipPath>
    {"".join(clips)}
  </defs>
  <g clip-path="url(#frame)">
    <rect width="900" height="{height}" fill="{INK}"/>
    <rect width="900" height="40" fill="{PANEL}"/>
    <text class="bar" x="{X}" y="25">nisha@xenovex: ~/profile</text>
    <circle cx="852" cy="20" r="4" fill="{TEAL}"/>
    <text class="bar" x="842" y="25" text-anchor="end">online</text>
    {"".join(texts)}
    <text x="{X}" y="{prompt_y}" opacity="0"><tspan fill="{TEAL}">$</tspan><animate attributeName="opacity" from="0" to="1" begin="6.6s" dur="0.1s" fill="freeze"/></text>
    <rect x="{X + 2 * CHAR}" y="{prompt_y - 15}" width="9" height="19" fill="{AMBER}" opacity="0">
      <animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.01;0.5;0.51;1" begin="6.6s" dur="1.1s" repeatCount="indefinite"/>
    </rect>
  </g>
  <rect x="0.5" y="0.5" width="899" height="{height - 1}" rx="16" fill="none" stroke="{TEAL}" stroke-opacity="0.18"/>
</svg>
"""
(out / "terminal.svg").write_text(terminal)


# ---------------------------------------------------------------- footer
footer = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 130" width="1200" height="130" role="img" aria-labelledby="title">
  <title id="title">Thanks for stopping by. Let's build something reliable. nishakarithikeyan@gmail.com</title>
  <defs>
    <clipPath id="card"><rect width="1200" height="130" rx="20"/></clipPath>
    <pattern id="minor" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M24 0H0V24" fill="none" stroke="{TEAL}" stroke-opacity="0.07"/>
    </pattern>
  </defs>
  <g clip-path="url(#card)">
    <rect width="1200" height="130" fill="{INK}"/>
    <rect width="1200" height="130" fill="url(#minor)"/>
    <g stroke="{SLATE}" stroke-width="1.5">
      <path d="M80 26H1120"/>
      <path d="M80 18V34M1120 18V34"/>
      <path d="M74 32L86 20M1114 32L1126 20"/>
    </g>
    <text x="600" y="76" text-anchor="middle" style="font: 600 24px {SANS}; fill: {PAPER};">Thanks for stopping by. Let’s build something reliable.</text>
    <text x="600" y="106" text-anchor="middle" style="font: 500 14px {MONO}; fill: {TEAL};">nishakarithikeyan@gmail.com</text>
  </g>
</svg>
"""
(out / "footer.svg").write_text(footer)


# ---------------------------------------------------------------- icons
G = f'fill="none" stroke="{TEAL}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
A = f'fill="none" stroke="{AMBER}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
icons = {
    "about": f'<path {G} d="M9 11l5 5-5 5"/><path {A} d="M16 22h7"/>',
    "build": f'<path {G} d="M16 7l8 4.5v9L16 25l-8-4.5v-9z"/><path {A} d="M8 11.5l8 4.5 8-4.5M16 16v9"/>',
    "stack": f'<path {G} d="M16 7l9 4.5-9 4.5-9-4.5z"/><path {A} d="M7 16l9 4.5 9-4.5"/><path {G} d="M7 20.5l9 4.5 9-4.5"/>',
        "architecture": f'<path {A} d="M10 10L22 10M10 10l6 12M22 10l-6 12"/><circle cx="10" cy="10" r="3" fill="{PANEL}" stroke="{TEAL}" stroke-width="2"/><circle cx="22" cy="10" r="3" fill="{PANEL}" stroke="{TEAL}" stroke-width="2"/><circle cx="16" cy="22" r="3" fill="{PANEL}" stroke="{TEAL}" stroke-width="2"/>',
    "experience": f'<rect {G} x="7" y="12" width="18" height="12" rx="2"/><path {G} d="M13 12v-2a1.5 1.5 0 0 1 1.5-1.5h3A1.5 1.5 0 0 1 19 10v2"/><path {A} d="M7 17h18"/>',
    "education": f'<path {G} d="M16 9l10 5-10 5-10-5z"/><path {G} d="M11 16.5v4c0 1.5 2.5 3 5 3s5-1.5 5-3v-4"/><path {A} d="M26 14v5"/>',
    "activity": f'<path {G} d="M6 17h4l2.5-6 4 11 2.5-6H26"/><circle cx="26" cy="16" r="1.5" fill="{AMBER}"/>',
}
for name, glyph in icons.items():
    (out / "icons" / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32" aria-hidden="true">'
        f'<rect width="32" height="32" rx="8" fill="{PANEL}"/>{glyph}</svg>\n')

print("SVGs written")
