"""run6: build the final Raikou storm plateau (v3 fix round) and write layout + map.json, then render.
Chain: prim (tileset pair + solver helpers) -> bisect2 (strict class-domain solve) -> design2 (tier/band mask + feature grid)
-> assemble (solve with local widening, blocks, write, render) -> final5 (feature list, door, Raikou) -> final6 (vanilla ridge stamps).
Every feature in final5.FEATS / final6.PLACE was accepted only after the exact-seam solver and the 6x6 originality check passed
(psearch.evaluate / accept.py). Verify with: python3 lint/map_lint.py Route43_StormPlateau ; python3 reach_raikou.py"""
import sys; sys.path.insert(0,'.')
import final6 as F6, assemble as A, final5 as F5
place=[("A",27,3),("C",26,13),("D",29,18)]
rows,ids,cls,allf,acc=F6.build(place,verbose=True)
blocks=A.to_blocks(ids,cls,{c:((m,1,0) if m!=0xA9 else (m,0,3)) for c,(m,_,_) in allf.items()})
A.write(blocks,F5.DOOR,F5.RAIKOU)
print(A.render())
