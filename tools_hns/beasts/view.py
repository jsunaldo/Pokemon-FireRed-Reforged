"""view.py MAP x0 y0 x1 y1 [scale] -> scratch crop with grid + metatile ids"""
import sys, subprocess
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent / "lint" / "crown_v2"))
import kit, render_maps
SCR = "/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/suicune/"
def main():
    name = sys.argv[1]; x0, y0, x1, y1 = map(int, sys.argv[2:6]); sc = int(sys.argv[6]) if len(sys.argv) > 6 else 3
    layouts = {l["id"]: l for l in kit.layouts_json()["layouts"] if l}
    im = render_maps.render(name, layouts)
    mj = kit.map_json(name); lay = kit.current_layout(mj["layout"])
    c = im.crop((x0*16, y0*16, x1*16, y1*16)).resize(((x1-x0)*16*sc, (y1-y0)*16*sc), Image.NEAREST)
    d = ImageDraw.Draw(c)
    for y in range(y0, y1):
        for x in range(x0, x1):
            px, py = (x-x0)*16*sc, (y-y0)*16*sc
            d.rectangle([px, py, px+16*sc, py+16*sc], outline=(255,255,255,60))
            d.text((px+2, py+2), f"{lay.mid(x,y):03X}", fill=(255,255,0))
            if lay.col(x,y): d.text((px+2, py+12), "#", fill=(255,80,80))
        if True: d.text((2,(y-y0)*16*sc+16*sc-12), str(y), fill=(0,255,255))
    for x in range(x0,x1): d.text(((x-x0)*16*sc+20, 2), str(x), fill=(0,255,255))
    out = SCR + f"view_{name}_{x0}_{y0}.png"
    c.save(out); print(out)
main()
