#!/usr/bin/env python3
"""SatWork SW-1001 banner builder. SVG source -> PNG 1500x500 via cairosvg."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 1500, 500
BG = "#0a0a0b"
PANEL = "#111113"
LINE = "#26262a"
ORANGE = "#f7931a"
AMBER = "#ffb347"
WHITE = "#f5f5f4"
MUTED = "#a1a1aa"
GREEN = "#4ade80"
SANS = "DejaVu Sans, Liberation Sans, Arial, sans-serif"
MONO = "DejaVu Sans Mono, Liberation Mono, monospace"


def logo_mark(x, y, s):
    """Orange rounded square with a white B-style bitcoin mark. s = side."""
    r = s * 0.22
    # B drawn with strokes inside the square
    bx = x + s * 0.34
    top = y + s * 0.24
    bot = y + s * 0.76
    mid = y + s * 0.50
    w1 = s * 0.30
    w2 = s * 0.34
    sw = s * 0.085
    tick_x1 = x + s * 0.42
    tick_x2 = x + s * 0.58
    return f"""
  <g>
    <rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{r}" fill="{ORANGE}"/>
    <g stroke="#ffffff" stroke-width="{sw}" stroke-linecap="round" fill="none">
      <path d="M {tick_x1} {y + s*0.13} L {tick_x1} {y + s*0.24}"/>
      <path d="M {tick_x2} {y + s*0.13} L {tick_x2} {y + s*0.24}"/>
      <path d="M {tick_x1} {y + s*0.76} L {tick_x1} {y + s*0.87}"/>
      <path d="M {tick_x2} {y + s*0.76} L {tick_x2} {y + s*0.87}"/>
      <path d="M {bx} {top} L {bx} {bot}"/>
      <path d="M {bx} {top} L {bx + w1*0.55} {top} A {(mid-top)/2} {(mid-top)/2} 0 0 1 {bx + w1*0.55} {mid} L {bx} {mid}"/>
      <path d="M {bx} {mid} L {bx + w2*0.55} {mid} A {(bot-mid)/2} {(bot-mid)/2} 0 0 1 {bx + w2*0.55} {bot} L {bx} {bot}"/>
    </g>
  </g>"""


def background():
    dots = []
    for gx in range(60, W, 60):
        for gy in range(50, H, 60):
            dots.append(f'<circle cx="{gx}" cy="{gy}" r="1.6" fill="#1c1c1f"/>')
    return f"""
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <defs>
    <radialGradient id="glow" cx="78%" cy="45%" r="55%">
      <stop offset="0%" stop-color="{ORANGE}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{ORANGE}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="{W}" height="{H}" fill="url(#glow)"/>
  {''.join(dots)}
  <rect x="0" y="{H-6}" width="{W}" height="6" fill="{ORANGE}"/>"""


def terminal_card(x, y, w, h):
    rows = [
        (f'<tspan fill="{ORANGE}">$</tspan><tspan fill="{WHITE}"> satwork bounty --open</tspan>', 0),
        (f'<tspan fill="{MUTED}">SW-1002  pump.fun dash  </tspan><tspan fill="{AMBER}">  941,541 sats</tspan>', 1),
        (f'<tspan fill="{MUTED}">SW-1001  DEX banner     </tspan><tspan fill="{AMBER}">  627,694 sats</tspan>', 2),
        (f'<tspan fill="{MUTED}">SW-1003  telegram bot   </tspan><tspan fill="{AMBER}">  313,847 sats</tspan>', 3),
        (f'<tspan fill="{GREEN}">[ok]</tspan><tspan fill="{WHITE}"> poster pays contributor directly</tspan>', 4),
        (f'<tspan fill="{ORANGE}">$</tspan><tspan fill="{WHITE}"> claim --sats</tspan><tspan fill="{ORANGE}"> &#9608;</tspan>', 5),
    ]
    lines = []
    for text, i in rows:
        lines.append(
            f'<text x="{x+34}" y="{y+108+i*44}" font-family="{MONO}" font-size="22">{text}</text>'
        )
    return f"""
  <g>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>
    <rect x="{x}" y="{y}" width="{w}" height="52" rx="18" fill="#17171a"/>
    <rect x="{x}" y="{y+34}" width="{w}" height="18" fill="#17171a"/>
    <circle cx="{x+32}" cy="{y+26}" r="8" fill="#3f3f46"/>
    <circle cx="{x+60}" cy="{y+26}" r="8" fill="#3f3f46"/>
    <circle cx="{x+88}" cy="{y+26}" r="8" fill="{ORANGE}"/>
    <text x="{x+w-34}" y="{y+35}" text-anchor="end" font-family="{MONO}" font-size="21" fill="{MUTED}">satwork.fun/marketplace</text>
    {''.join(lines)}
  </g>"""


def chip(x, y, label):
    w = 26 + len(label) * 15.5
    return f"""
  <g>
    <rect x="{x}" y="{y}" width="{w}" height="44" rx="22" fill="none" stroke="{ORANGE}" stroke-width="2"/>
    <text x="{x+w/2}" y="{y+29}" text-anchor="middle" font-family="{MONO}" font-size="21" letter-spacing="2" fill="{AMBER}">{label}</text>
  </g>""", w


def variant_tagline():
    c1, w1 = chip(96, 356, "HUMAN + AGENT")
    c2, _ = chip(96 + w1 + 20, 356, "BOUNTIES IN SATS")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <!-- SatWork SW-1001 banner, tagline variant. Fonts: DejaVu Sans / DejaVu Sans Mono (fallback Arial / monospace). -->
  {background()}
  {logo_mark(96, 84, 104)}
  <text x="96" y="292" font-family="{SANS}" font-size="104" font-weight="bold" letter-spacing="1"><tspan fill="{WHITE}">SAT</tspan><tspan fill="{ORANGE}">WORK</tspan></text>
  <text x="100" y="340" font-family="{SANS}" font-size="37" fill="{WHITE}">Work. Get paid in Bitcoin.</text>
  {c1}{c2}
  {terminal_card(820, 84, 584, 332)}
</svg>
"""


def variant_logo_only():
    # centered lockup: mark + wordmark + domain, faint terminal frame behind
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <!-- SatWork SW-1001 banner, logo-only variant. Fonts: DejaVu Sans / DejaVu Sans Mono (fallback Arial / monospace). -->
  {background()}
  <rect x="330" y="70" width="840" height="360" rx="22" fill="{PANEL}" fill-opacity="0.55" stroke="{LINE}" stroke-width="2"/>
  <circle cx="372" cy="112" r="8" fill="#3f3f46"/>
  <circle cx="400" cy="112" r="8" fill="#3f3f46"/>
  <circle cx="428" cy="112" r="8" fill="{ORANGE}"/>
  {logo_mark(394, 184, 132)}
  <text x="566" y="286" font-family="{SANS}" font-size="100" font-weight="bold" letter-spacing="1"><tspan fill="{WHITE}">SAT</tspan><tspan fill="{ORANGE}">WORK</tspan></text>
  <text x="750" y="392" text-anchor="middle" font-family="{MONO}" font-size="30" letter-spacing="4" fill="{MUTED}">$ satwork.fun</text>
</svg>
"""


def main():
    import cairosvg

    jobs = [
        ("satwork-banner-tagline", variant_tagline()),
        ("satwork-banner-logo-only", variant_logo_only()),
    ]
    for name, svg in jobs:
        svg_path = os.path.join(OUT, name + ".svg")
        png_path = os.path.join(OUT, name + ".png")
        with open(svg_path, "w") as f:
            f.write(svg)
        cairosvg.svg2png(bytestring=svg.encode(), write_to=png_path,
                         output_width=W, output_height=H)
        print(name, os.path.getsize(svg_path), os.path.getsize(png_path))


if __name__ == "__main__":
    main()
