"""Fast drawability probe: AC over the whole design with fuzzy-L context domains. Prints OK or the wiped window."""
import sys, time; sys.path.insert(0, ".")
import csolve, ctxdom as C, tilesolve as T
def run(rows, L=1, nodes=1):
    P = T.Pair(C.PAIR)
    H, W = len(rows), len(rows[0])
    bad = C.check2(rows)
    if bad: return "CLASS " + str(bad)
    base, fb = C.domains(rows, loose={(x, y) for x in range(W) for y in range(H)})
    dom = {c: (base[c] | C.fuzzy(rows, c[0], c[1], L)) if L and rows[c[1]][c[0]] not in "SLDd" else base[c] for c in base}
    try:
        ids = csolve.solve(P, W, H, dom, (0x71,) * 4, max_nodes=nodes, log=lambda *a: None)
        return ids
    except csolve.Unsat as e:
        return "WIPE " + str(e.cells[:1]) if e.cells else "AC-OK (" + str(e) + ")"
if __name__ == "__main__":
    rows = open(sys.argv[1]).read().split()
    L = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    t = time.time(); r = run(rows, L); print(r if isinstance(r, str) else "SOLVED", f"{time.time()-t:.1f}s")
