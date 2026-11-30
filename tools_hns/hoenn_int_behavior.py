#!/usr/bin/env python3
"""Behaviour check + mechanics-gap report for the Hoenn INTERIOR/CAVE maps (wraps hoenn_behavior_report.py).
Writes docs/hoenn_maps/behavior_remap_interiors.md and mechanics_gaps_interiors.json; the outdoor files are untouched."""
import json, shutil, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoenn_int_render as XR           # patches hoenn_render
import hoenn_render as R
import hoenn_behavior_report as BR

FR = R.FR
rn = json.loads((FR / "docs/hoenn_maps/interior_scope.json").read_text())
orig_fr = R.render_fr
R.render_fr = lambda n: orig_fr(rn["renamed"].get(n, n))
tmp = Path(tempfile.mkdtemp()) / "render"
tmp.mkdir()
R.OUT = tmp
problems = BR.main(rn["interiors"])
shutil.copy(tmp.parent / "behavior_remap.md", FR / "docs/hoenn_maps/behavior_remap_interiors.md")
shutil.copy(tmp.parent / "mechanics_gaps.json", FR / "docs/hoenn_maps/mechanics_gaps_interiors.json")
print("mismatches", len(problems))
