#!/usr/bin/env python3
"""
scripts/generate_project_icons.py
Generate the tiny 16x16 project icons used in README.md tables.

Run from the repo root:

    python scripts/generate_project_icons.py

Writes assets/icon-*.svg. No dependencies.
"""

from pathlib import Path

TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" width="16" height="16" role="img" aria-label="{label}">
  <style>
    .s {{ fill: none; stroke: #e0526a; stroke-width: 1.5; stroke-linecap: round; stroke-linejoin: round; }}
    .a {{ fill: #67e8f9; }}
    @media (prefers-color-scheme: light) {{
      .s {{ stroke: #c24560; }}
      .a {{ fill: #0e7490; }}
    }}
  </style>
{body}
</svg>
"""

ICONS = [
    ("serifu", "serifu", """  <path class="s" d="M3 2.5h10A1.5 1.5 0 0 1 14.5 4v6a1.5 1.5 0 0 1-1.5 1.5H8.5L5 14v-2.5H3A1.5 1.5 0 0 1 1.5 10V4A1.5 1.5 0 0 1 3 2.5Z"/>
  <path class="s" d="M4.5 6h7M4.5 8.5h4.5"/>
  <circle class="a" cx="12" cy="8.5" r="1"/>"""),
    ("ditto", "ditto", """  <rect class="s" x="6" y="1.5" width="4" height="7" rx="2"/>
  <path class="s" d="M4 7a4 4 0 0 0 8 0M8 11v2.5M5.5 13.5h5"/>
  <circle class="a" cx="12" cy="2.5" r="1"/>"""),
    ("easypan", "easypan", """  <path class="s" d="M8 1.5v13M8 1.5 12 5 4 12M8 14.5 12 11 4 4"/>
  <circle class="a" cx="13.5" cy="2" r="1"/>"""),
    ("gemwallet", "gemwallet", """  <rect class="s" x="1.5" y="4" width="13" height="9.5" rx="2"/>
  <path class="s" d="M1.5 7h13"/>
  <circle class="a" cx="12" cy="9.75" r="1"/>"""),
    ("agent-base", "agent-base", """  <path class="s" d="M13 8a5 5 0 1 1-1.5-3.5"/>
  <path class="s" d="M8.5 4.5h3v-3"/>
  <circle class="a" cx="8" cy="8" r="1.3"/>"""),
    ("f680-repeater", "f680-repeater", """  <path class="s" d="M2 5.5a8.5 8.5 0 0 1 12 0M4.5 8a5 5 0 0 1 7 0M7 10.4a1.6 1.6 0 0 1 2 0"/>
  <circle class="a" cx="8" cy="12.5" r="1"/>"""),
    ("bobby-bot", "bobby-bot", """  <path class="s" d="M8 4.5v-2"/>
  <circle class="a" cx="8" cy="2" r="1"/>
  <rect class="s" x="2.5" y="4.5" width="11" height="8" rx="2.5"/>
  <circle class="a" cx="6" cy="8" r="1"/>
  <circle class="a" cx="10" cy="8" r="1"/>
  <path class="s" d="M6.5 10.5h3"/>"""),
    ("teardown", "teardown", """  <circle class="s" cx="8" cy="8" r="3"/>
  <circle class="s" cx="8" cy="8" r="1"/>
  <path class="s" d="M8 2v2M8 12v2M2 8h2M12 8h2M3.8 3.8l1.4 1.4M10.8 10.8l1.4 1.4M12.2 3.8l-1.4 1.4M5.2 10.8l-1.4 1.4"/>"""),
    ("orbiter", "orbiter", """  <circle class="s" cx="8" cy="8" r="2.3"/>
  <ellipse class="s" cx="8" cy="8" rx="6.5" ry="2.6" transform="rotate(-28 8 8)"/>
  <circle class="a" cx="13.6" cy="5.1" r="1"/>"""),
    ("morocco-transit-map", "morocco-transit-map", """  <rect class="s" x="4" y="1.5" width="8" height="9.5" rx="2"/>
  <path class="s" d="M5.5 4h5M5.5 8.5h5"/>
  <circle class="a" cx="6" cy="12.3" r="1"/>
  <circle class="a" cx="10" cy="12.3" r="1"/>
  <path class="s" d="M5 14.5 4 16M11 14.5 12 16"/>"""),
    ("antigravity-proxy-rust", "antigravity-proxy-rust", """  <path class="s" d="M8 1.5c2.6 2 2.6 5.8 0 9-2.6-3.2-2.6-7 0-9Z"/>
  <circle class="a" cx="8" cy="5" r="1"/>
  <path class="s" d="M6.3 8.2 4.2 11l2.6-.9M9.7 8.2 11.8 11l-2.6-.9"/>
  <path class="a" d="M8 11c-.8 1-.8 2 0 3 .8-1 .8-2 0-3Z"/>"""),
    ("throttlestop-hp-linux", "throttlestop-hp-linux", """  <path class="s" d="M2 12a6 6 0 0 1 12 0"/>
  <path class="s" d="M8 12 11 7.5"/>
  <circle class="a" cx="8" cy="12" r="1"/>
  <path class="s" d="M4 9.5h.01M8 7h.01M12 9.5h.01"/>"""),
    ("clawbackmd", "clawbackmd", """  <path class="s" d="M4 1.5h5l3 3v10H4z"/>
  <path class="s" d="M9 1.5v3h3"/>
  <path class="s" d="M6 7h4M6 9.5h4M6 12h2.5"/>"""),
    ("discord-architect", "discord-architect", """  <rect class="s" x="2.5" y="2" width="11" height="3.5" rx="1"/>
  <rect class="s" x="2.5" y="6.25" width="11" height="3.5" rx="1"/>
  <rect class="s" x="2.5" y="10.5" width="11" height="3.5" rx="1"/>
  <circle class="a" cx="11.5" cy="3.75" r=".8"/>
  <circle class="a" cx="11.5" cy="8" r=".8"/>
  <circle class="a" cx="11.5" cy="12.25" r=".8"/>"""),
    ("discord-mcp", "discord-mcp", """  <path class="s" d="M6 2v3M10 2v3"/>
  <path class="s" d="M4.5 5h7v2.5a3.5 3.5 0 0 1-7 0Z"/>
  <path class="s" d="M8 11v3"/>
  <circle class="a" cx="8" cy="7" r="1"/>"""),
    ("paste-sloth", "paste-sloth", """  <rect class="s" x="3.5" y="2.5" width="9" height="12" rx="1.5"/>
  <rect class="s" x="6" y="1.5" width="4" height="2.5" rx="1"/>
  <path class="s" d="M5.5 7h5M5.5 9.5h5M5.5 12h3"/>
  <circle class="a" cx="12.5" cy="12.5" r="1"/>"""),
    ("hf-dataset", "chess sft dataset", """  <ellipse class="s" cx="8" cy="3.5" rx="5" ry="2"/>
  <path class="s" d="M3 3.5v8c0 1.1 2.2 2 5 2s5-.9 5-2v-8"/>
  <path class="s" d="M3 7.5c0 1.1 2.2 2 5 2s5-.9 5-2"/>"""),
    ("hf-chess", "chess model", """  <path class="s" d="M3 11.5h10L14 5.5l-3.2 2L8 3 5.2 7.5 2 5.5Z"/>
  <path class="s" d="M4 13.5h8"/>
  <circle class="a" cx="8" cy="6.8" r=".9"/>"""),
    ("hf-smollm2", "small chess model", """  <rect class="s" x="4" y="4" width="8" height="8" rx="1.5"/>
  <rect class="s" x="6.5" y="6.5" width="3" height="3" rx=".5"/>
  <path class="s" d="M6 1.5v2M10 1.5v2M6 12.5v2M10 12.5v2M1.5 6h2M1.5 10h2M12.5 6h2M12.5 10h2"/>"""),
    ("hf-anon", "anon reasoning", """  <path class="s" d="M8 1.5a4.5 4.5 0 0 1 2.6 8.2V11H5.4V9.7A4.5 4.5 0 0 1 8 1.5Z"/>
  <path class="s" d="M6 13h4M6.7 14.5h2.6"/>
  <circle class="a" cx="8" cy="7.5" r="1"/>"""),
]

out = Path("assets")
out.mkdir(exist_ok=True)

for key, label, body in ICONS:
    svg = TEMPLATE.format(label=label, body=body)
    (out / f"icon-{key}.svg").write_text(svg, encoding="utf-8")

print(f"generated {len(ICONS)} icons in ./assets/")
