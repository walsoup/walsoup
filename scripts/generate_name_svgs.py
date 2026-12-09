#!/usr/bin/env python3
"""
scripts/generate_name_svgs.py
Generate the tiny wordmark SVGs used for README table names.

GitHub sanitizes README HTML, so text links always render in GitHub's
blue. Rendering each project/model name as a small SVG image (linked)
keeps the name in the profile palette instead.

Run from the repo root:

    python scripts/generate_name_svgs.py

Writes assets/name-*.svg. No dependencies.
"""

import html
from pathlib import Path

# (label as shown in the README)
NAMES = [
    # tcp://building
    "serifu",
    "ditto",
    "easypan",
    "gemwallet",
    "agent-base",
    "f680-repeater",
    "bobby-bot",
    # hf://walsoup
    "chess-sft-reasoning",
    "chess-qwen35-4b-rl",
    "smollm2-135m-chess-sanity",
    "anon-reasoning",
    # udp://smaller-stuff
    "teardown",
    "orbiter-movement-intelligence",
    "morocco-transit-map",
    "antigravity-proxy-rust",
    "throttlestop-hp-linux",
    "clawbackmd",
    "discord-architect",
    "discord-mcp",
    "paste-sloth",
]

# Approximate advance widths (px) for a bold system sans at 16px, used to
# size each SVG. textLength in the template absorbs font differences.
_NARROW = {"i": 5.6, "l": 5.6, "j": 5.6, ".": 4.4, ",": 4.4, ":": 4.4,
           "'": 3.5, "!": 5.6, "|": 5.6, "-": 5.6, " ": 5.6,
           "t": 6.1, "f": 5.6, "r": 7.3, "m": 15.3, "w": 14.3}


def text_width(label: str) -> float:
    width = sum(_NARROW.get(ch, 10.5 if ch.isupper() else 9.2) for ch in label)
    return width - 0.25 * len(label)  # letter-spacing: -0.25px


TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 22" width="{w}" height="22" role="img" aria-label="{label}">
  <style>
    .n {{ font: 700 16px ui-sans-serif, -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; fill: #f4e3e8; letter-spacing: -0.25px; }}
    @media (prefers-color-scheme: light) {{
      .n {{ fill: #1f0f14; }}
    }}
  </style>
  <text class="n" x="3" y="17" textLength="{tw:.0f}" lengthAdjust="spacingAndGlyphs">{label}</text>
</svg>
"""

out = Path("assets")
out.mkdir(exist_ok=True)

for label in NAMES:
    tw = text_width(label)
    w = round(tw) + 6
    svg = TEMPLATE.format(w=w, tw=round(tw), label=html.escape(label))
    (out / f"name-{label}.svg").write_text(svg, encoding="utf-8")

print(f"generated {len(NAMES)} name svgs in ./assets/")
