"""assemble.py: solve the composed mask strictly (class domains), turn ids into blocks, write layout + map.json, render."""
import sys, json; sys.path.insert(0,'.')
import lib, tilesolve as T, build_raikou3 as B
from prim import P
W_,H_=36,54
def solve_rows(rows, fixed=None, widen_cells=(), max_nodes=9000, full_cells=()):
    H,W=len(rows),len(rows[0])
    cls_at={(x,y):B.LEG[rows[y][x]] for y in range(H) for x in range(W)}
    dom={c:sorted(B.CLASSES[cls_at[c]]["domain"]) for c in cls_at}
    for c in widen_cells:
        dom[c]=sorted(set(dom[c])|(B.RW if cls_at[c]=="W" and c not in full_cells else B.EXPAND))
    for c,(m,_,_) in (fixed or {}).items(): dom[c]=[m]
    ids=T.solve(P,W,H,dom,border=(0x71,)*4,log=lambda *a:None,max_nodes=max_nodes)
    return ids,cls_at
def to_blocks(ids,cls_at,fixed=None,W=40,H=56):
    blocks=[]
    for y in range(H):
        for x in range(W):
            mid=ids[(x,y)]
            if fixed and (x,y) in fixed: _,col,el=fixed[(x,y)]
            else:
                cl=B.CLASSES[cls_at[(x,y)]]
                if mid in cl["domain"]: _,col,el=P.block(mid,cl.get("elev"),cl.get("col"))
                elif mid in B.RW: _,col,el=P.block(mid,0,1)
                else: _,col,el=P.block(mid,3,0)
            blocks.append(lib.raw(mid,col,el))
    return blocks
def write(blocks,door,raikou,W=40,H=56):
    l=lib.register_layout(B.NAME,W,H,*B.PAIR,blocks,(0x071,)*4)
    p=lib.ROOT/"data/maps"/B.NAME/"map.json"
    mj=json.loads(p.read_text()); mj["layout"]=l; mj["weather"]="WEATHER_RAIN_THUNDERSTORM"
    for o in mj["object_events"]: o["x"],o["y"],o["elevation"]=raikou[0],raikou[1],3
    w=mj["warp_events"][0]; w["x"],w["y"],w["elevation"]=door[0],door[1],0
    p.write_text(json.dumps(mj,indent=2)+"\n")
def render():
    import render_maps
    layouts={l["id"]:l for l in __import__("lib").kit.layouts_json()["layouts"] if l}
    im=render_maps.render(B.NAME,layouts)
    out="/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/raikou_render.png"
    im.save(out); return out
if __name__=="__main__":
    feats=json.loads(sys.argv[1]) if len(sys.argv)>1 else []
