#!/usr/bin/env python3
"""render FR maps (converted files) to PNG for puzzle analysis: render_map.py Map1 Map2 ... (writes to $OUT or /tmp/gymrender)"""
import os, sys
os.environ.setdefault("HOENN_FR", os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import hoenn_render as R, hoenn_interiors as I, hoenn_int_render as IR
from PIL import Image
out = os.environ.get("OUT", "/private/tmp/claude-501/gymrender")
for n in sys.argv[1:]:
    img, errs, blocks, layout, _ = R.render_fr(n)
    Image.fromarray(img).save("%s/%s.png" % (out, n))
    print(n, img.shape, len(errs))
