"""All-free AC probe: rock/floor cells take any rock/sand/green/grass id; only stamps, S/L/D/d and grass keep classes."""
import sys, json, os; sys.path.insert(0, "."); sys.path.insert(0, "raikou_v4")
import ctxdom as C, csolve, tilesolve as T
P = T.Pair(C.PAIR)
U = C.ROCK | C.SAND | C.GREEN
def probe(rows, fx, grassfree=False):
    H, W = len(rows), len(rows[0])
    base, fb = C.domains(rows, fixed=fx, loose={(x, y) for x in range(W) for y in range(H)})
    dom = {}
    for c in base:
        k = rows[c[1]][c[0]]
        if c in fx: dom[c] = {fx[c]}
        elif k in "#.,": dom[c] = set(U)
        elif k == "g": dom[c] = (C.GRASS | C.SAND | C.GREEN) | (U if grassfree else set())
        elif k == "L": dom[c] = C.LEDGE | C.SAND | C.GREEN
        elif k == "d": dom[c] = C.DEADTREE | (U if grassfree else set())
        else: dom[c] = base[c]
    try:
        csolve.solve(P, W, H, dom, (0x71,) * 4, max_nodes=1, log=lambda *a: None); return "SOLVED"
    except csolve.Unsat as e:
        return str(e)[:80]
def ed(rows, cells, ch):
    r = [list(x) for x in rows]
    for (x, y) in cells: r[y][x] = ch
    return ["".join(x) for x in r]
if __name__ == "__main__":
    rows = open(sys.argv[1]).read().split()
    fp = sys.argv[1].replace(".txt", ".fix.json")
    fx = {tuple(map(int, k.split(","))): v for k, v in json.load(open(fp)).items()} if os.path.exists(fp) else {}
    H, W = len(rows), len(rows[0])
    print("as is      ", probe(rows, fx))
    print("grass/d free", probe(rows, fx, True))
    print("no trees   ", probe(ed(rows, [(x, y) for y in range(H) for x in range(W) if rows[y][x] == "d"], "."), fx))
    print("no ledges  ", probe(ed(rows, [(x, y) for y in range(H) for x in range(W) if rows[y][x] == "L"], "."), fx))
    print("no door    ", probe(ed(rows, [(x, y) for y in range(H) for x in range(W) if rows[y][x] == "D"], "#"), fx))
