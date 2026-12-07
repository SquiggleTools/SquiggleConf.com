"""Regenerate logo_paths.py from assets/SquiggleConf-Logo.svg (run if the logo changes)."""
import os, re
here = os.path.dirname(os.path.abspath(__file__))
svg = open(os.path.join(here, '..', 'assets', 'SquiggleConf-Logo.svg')).read()
squiggle, text = re.findall(r'<path d="([^"]+)"', svg)[:2]   # 1st = red squiggle stroke, 2nd = white wordmark
open(os.path.join(here, 'logo_paths.py'), 'w').write(f"SQUIGGLE_D = {squiggle!r}\nTEXT_D = {text!r}\n")
