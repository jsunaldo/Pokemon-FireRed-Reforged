"""Which feature breaks drawability? AC-probe the full design with each feature blob flattened to sand."""
import sys; sys.path.insert(0, ".")
import csolve, ctxdom as C, tilesolve as T
P = T.Pair(C.PAIR)
def ac(rows):
    H, W = len(rows), len(rows[0])
    dom, fb = C.domains(rows, loose={(x, y) for x in range(W) for y in range(H)})
    try:
        csolve.solve(P, W, H, dom, (0x71,) * 4, max_nodes=1, log=lambda *a: None); return None
    except csolve.Unsat as e:
        return None if "node limit" in str(e) else e.cells
rows = open(sys.argv[1]).read().split()
H, W = len(rows), len(rows[0])
print("full:", ac(rows))
seen = set(); blobs = []
for y in range(H):
    for x in range(W):
        c = rows[y][x]
        if c in "gd,LS" and (x, y) not in seen:
            st = [(x, y)]; seen.add((x, y)); b = []
            while st:
                p = st.pop(); b.append(p)
                for a, bb in ((1,0),(-1,0),(0,1),(0,-1)):
                    q = (p[0]+a, p[1]+bb)
                    if 0 <= q[0] < W and 0 <= q[1] < H and q not in seen and rows[q[1]][q[0]] == c:
                        seen.add(q); st.append(q)
            blobs.append((c, b))
for c, b in blobs:
    if c in "LS": continue
    r2 = [list(r) for r in rows]
    for (x, y) in b: r2[y][x] = "."
    r2 = ["".join(r) for r in r2]
    if C.check2(r2): continue
    res = ac(r2)
    print(c, min(b), len(b), "PASS" if res is None else "still " + str(res[:1]))
