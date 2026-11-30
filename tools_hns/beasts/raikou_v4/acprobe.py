"""AC-only probe: is a crop (x0,y0,x1,y1) of a design drawable? Pads with rock. Prints wipe or OK."""
import sys; sys.path.insert(0, "..") ; sys.path.insert(0, ".")
import csolve, ctxdom as C, tilesolve as T
P = T.Pair(C.PAIR)
def probe(rows, x0, y0, x1, y1, nodes=1):
    sub = ["#" * (x1 - x0 + 3)] + ["#" + rows[y][x0:x1 + 1] + "#" for y in range(y0, y1 + 1)] + ["#" * (x1 - x0 + 3)]
    H, W = len(sub), len(sub[0])
    dom, fb = C.domains(sub, loose={(x, y) for x in range(W) for y in range(H)})
    try:
        csolve.solve(P, W, H, dom, (0x71,) * 4, max_nodes=nodes, log=lambda *a: None)
        return "OK"
    except csolve.Unsat as e:
        if "node limit" in str(e):
            return "AC-OK"
        return "WIPE " + str([(x + x0 - 1, y + y0 - 1) for x, y in e.cells])
if __name__ == "__main__":
    rows = open(sys.argv[1]).read().split()
    x0, y0, x1, y1 = map(int, " ".join(sys.argv[2:]).split()[:4])
    print(probe(rows, x0, y0, x1, y1))
