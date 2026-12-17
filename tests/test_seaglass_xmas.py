#!/usr/bin/env python3
"""
test_seaglass_xmas.py - Regression pins for the sea-glass Christmas theme.

The winter photo backdrop is dark where the beach photo is bright, so:
- the glass shader's milky veil must not follow backdrop luminance there
  (it rendered the card and nav pills muddy grey over the pines);
- the beach rock cut-outs positioned over open sand must not float over
  the Christmas treetops;
- pebble photo frames must be positioned relative to their wrap, or a
  resize strands them scattered across the card until the next relayout.
"""

import os
import re
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
INDEX_PATH = os.path.join(REPO_ROOT, "index.html")


def _read_index():
    with open(INDEX_PATH, "r", encoding="utf-8") as f:
        return f.read()


class TestSeaglassXmasTheme(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = _read_index()

    def assertPattern(self, pattern, msg):
        self.assertIsNotNone(re.search(pattern, self.html), msg)

    def test_glass_shader_knows_xmas_and_floors_milk(self):
        self.assertIn("uniform float uXmas;", self.html,
                      "GLASS_FRAG must declare uXmas")
        # Milk brightness floor must rise for xmas instead of tracking bgLum.
        self.assertPattern(
            r"milkLum\s*=\s*max\(mix\(0\.18,\s*0\.\d+,\s*uXmas\)",
            "xmas milk must floor high so dark pines do not drag the veil grey",
        )
        # Veil must thicken for xmas so pale frost covers the photo.
        self.assertPattern(
            r"veil\s*\*=\s*mix\(1\.0,\s*1\.\d+,\s*uXmas\)",
            "xmas veil must thicken over the winter photo",
        )
        # But only a touch: 1.45x washed the card out to milky grey, so the
        # frost blur must dial back for xmas and let the pines read through.
        self.assertPattern(
            r"blurPx\s*\*=\s*mix\(1\.0,\s*0\.\d+,\s*uXmas\)",
            "xmas frost blur must scale down so the winter photo reads through",
        )

    def test_glass_pass_uploads_xmas_uniform(self):
        self.assertPattern(
            r'uniform1f\(this\.#loc\(this\.glassProg,\s*"uXmas"\)',
            "glass draw must upload uXmas like the backdrop pass does",
        )

    def test_xmas_hides_beach_rocks_on_treetops(self):
        # rc1/rc2 sit at 68-72vh: open sand on the beach, treetops in winter.
        self.assertPattern(
            r'body:not\(\.theme-banana\):not\(\.no-xmas\)[^{}]*\.sg-rockcut\.rc[12][^{}]*\{[^}]*display:\s*none',
            "rc1/rc2 must be hidden in the xmas theme (they float on the pines)",
        )

    def test_garland_reaches_screen_edges(self):
        # The garland used to cap at its 1800px natural width, leaving bare
        # margins on wider screens. It must stretch edge to edge.
        garland = re.search(r"#xmas-garland\s*\{([^}]*)\}", self.html)
        self.assertIsNotNone(garland, "#xmas-garland rule not found")
        body = garland.group(1)
        self.assertIn("width: 100vw", body)
        self.assertIsNone(re.search(r"max-width\s*:\s*1800px", body),
                          "garland must not cap at its natural width")

    def test_xmas_snow_overlay(self):
        # Falling snow: a canvas overlay shown only in the Christmas theme.
        # The animation loop must honor reduced-motion (static field, no
        # loop), stop when Christmas is toggled off, and cancel cleanly.
        self.assertIn('<canvas id="xmas-snow"', self.html,
                      "snow canvas element missing")
        self.assertPattern(
            r"body\.no-xmas\s+#xmas-snow\s*\{[^}]*display:\s*none",
            "snow must hide when the Christmas theme is off",
        )
        snow = self.html[self.html.index("function initXmasSnow"):]
        self.assertIn("(prefers-reduced-motion: reduce)", snow,
                      "snow must check prefers-reduced-motion")
        self.assertIn("requestAnimationFrame(frame)", snow,
                      "snow must animate via requestAnimationFrame")
        self.assertIn("cancelAnimationFrame(raf)", snow,
                      "snow loop must cancel when Christmas is toggled off")

    def test_pebble_frames_use_relative_positions(self):
        # Scatter must place pebbles in % of the wrap so a resize after the
        # scatter cannot strand them outside the photo frame.
        scatter = re.search(
            r"function scatter\(wrap,seed\)\{(.*?)\n        \}\n        // Shell ring",
            self.html, re.S)
        self.assertIsNotNone(scatter, "scatter(wrap,seed) not found")
        body = scatter.group(1)
        self.assertIn("img.style.left=", body)
        self.assertIn("'%'", body,
                      "scatter pebble left/top/width must be % of the wrap")
        self.assertIsNone(
            re.search(r"img\.style\.(left|top|width)=[^\n]*\+'px'", body),
            "scatter must not position pebbles in fixed px")


if __name__ == "__main__":
    unittest.main()
