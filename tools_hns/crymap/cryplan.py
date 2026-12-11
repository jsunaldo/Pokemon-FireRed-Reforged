"""Crystal -> class plan with art-level tags: F fence, T tree, B building, S sign, '.' path, ',' grass, '^' tall, L ledge, '~' water, 'u' unreachable floor."""
import crylib as C
import check_map_edges as CE
C._AT = CE.Attrs()
FENCE_BLK = {64, 65, 66, 68, 70, 72, 73, 74}
TREE_BLK = {5, 60, 92, 93, 101}
BLD_BLK = {8, 9, 14, 16, 17, 20, 21, 24, 25, 26}
SIGN_BLK = {71, 120}


def plan(name):
    idx = C.cry_map_index()
    info, ts, blk = C.cry_load(name, idx)
    W, H = info["w"], info["h"]
    raw = C.cry_steps(name, idx)
    fine, img = C.cry_fine(name, idx)
    P = [[None] * (2 * W) for _ in range(2 * H)]
    for y in range(2 * H):
        for x in range(2 * W):
            b = blk[(y // 2) * W + x // 2]
            c = fine[y][x]
            if raw[y][x] == "wall":
                if b in FENCE_BLK: P[y][x] = "F"
                elif b in TREE_BLK: P[y][x] = "T"
                elif b in BLD_BLK: P[y][x] = "B"
                elif b in SIGN_BLK: P[y][x] = "S"
                elif c == "tree": P[y][x] = "T"
                else: P[y][x] = "#"
            else:
                P[y][x] = {"path": ".", "grass": ",", "tall": "^", "water": "~", "tree": "T", "rock": "u", "door": "D", "ice": ".", "ledge": "L"}[c]
    return P


if __name__ == "__main__":
    import sys
    for n in sys.argv[1:]:
        P = plan(n); print(n, len(P[0]), len(P))
        print("    " + "".join(str(x % 10) for x in range(len(P[0]))))
        for y, r in enumerate(P): print("%3d " % y + "".join(r))
