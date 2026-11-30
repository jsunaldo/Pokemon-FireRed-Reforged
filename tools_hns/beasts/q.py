"""q.py - corpus queries for HnsJohtoNorthEast+HnsMahoganyTown.
   python3 q.py nb ID            neighbours on 4 sides
   python3 q.py has a b c d      window present?
   python3 q.py win ID           windows containing id
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "lint" / "crown_v2"))
import kit
PAIR=("gTileset_HnsJohtoNorthEast","gTileset_HnsMahoganyTown")
C=kit.corpus(*PAIR)
h=lambda v:int(v,16)
f=lambda d:" ".join(f"{k:03X}:{v}" for k,v in d.items())
a=sys.argv[1:]
if a[0]=="nb":
    for m in a[1:]:
        for s in "NSWE": print(m,s,f(C.neighbours(h(m),s)))
elif a[0]=="has":
    w=tuple(map(h,a[1:5])); print(C.has(w), C.win.get(w))
elif a[0]=="win":
    for w,n,src in C.windows_with(h(a[1]),int(a[2]) if len(a)>2 else 40): print(" ".join(f"{v:03X}" for v in w),n,src)
if a[0]=="pat":
    # pat A B C D with '*' wildcard or comma lists
    S=set(C.win)|kit.primary_windows(PAIR[0])
    def ok(v,p): return p=="*" or v in [h(t) for t in p.split(",")]
    for w in sorted(S):
        if all(ok(w[i],a[1+i]) for i in range(4)): print(" ".join(f"{v:03X}" for v in w))
