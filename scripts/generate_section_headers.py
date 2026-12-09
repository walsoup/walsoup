#!/usr/bin/env python3
"""
scripts/generate_section_headers.py
Generate the six protocol-style section headers used by README.md.

Run from the repo root:

    python scripts/generate_section_headers.py

Writes assets/sec-*.svg. No dependencies.
"""

import html
from pathlib import Path

SECTIONS = [
    ("whois", "whois://", "walsoup"),
    ("tcp",   "tcp://",   "building"),
    ("hf",    "hf://",    "walsoup"),
    ("udp",   "udp://",   "smaller-stuff"),
    ("eth0",  "eth0://",  "stack"),
    ("icmp",  "icmp://",  "numbers"),
]

TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 34" width="860" height="34">
  <defs>
    <linearGradient id="rule" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#e0526a" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#54313e" stop-opacity="0.75"/>
      <stop offset="100%" stop-color="#54313e" stop-opacity="0.25"/>
    </linearGradient>
  </defs>
  <style>
    .uri  {{ font: 700 15.5px 'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
    .host {{ fill: #f4e3e8; }}
    @media (prefers-color-scheme: light) {{
      .host {{ fill: #1f0f14; }}
    }}
  </style>
  <polygon points="6,11 12,17 6,23 0,17" fill="#e0526a"/>
  <rect x="5" y="16" width="2" height="2" fill="#67e8f9"/>
  <text x="22" y="22" class="uri"><tspan fill="#e0526a">{scheme}</tspan><tspan class="host">{name}</tspan></text>
  <line x1="{x1:.0f}" y1="17" x2="846" y2="17" stroke="url(#rule)" stroke-width="1"/>
</svg>
"""

out = Path("assets")
out.mkdir(exist_ok=True)

for key, scheme, name in SECTIONS:
    x1 = 22 + len(scheme + name) * 10.2 + 14
    svg = TEMPLATE.format(
        scheme=html.escape(scheme),
        name=html.escape(name),
        x1=x1,
    )
    (out / f"sec-{key}.svg").write_text(svg, encoding="utf-8")

print("generated 6 headers in ./assets/")
