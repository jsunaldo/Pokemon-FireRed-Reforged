"""auto.py - 'what a human mapper would place' per cell, used only as the solver's value-order hint."""
def auto_ids(rows):
    H, W = len(rows), len(rows[0])
    g = lambda x, y: rows[y][x] if 0 <= x < W and 0 <= y < H else "T"
    out = {}
    # tree runs: position inside the vertical run
    for y in range(H):
        for x in range(W):
            c = g(x, y)
            if c == "T":
                edge = (y == H - 1)
                bottom = (g(x, y + 1) != "T") and not edge
                if bottom:
                    out[(x, y)] = 0x024 if x % 2 == 0 else 0x025
                elif y % 2 == 1:
                    out[(x, y)] = 0x014 if x % 2 == 0 else 0x015
                else:
                    out[(x, y)] = 0x01C if x % 2 == 0 else 0x01D
            elif c in "G":
                out[(x, y)] = [[0x000, 0x001], [0x008, 0x009]][y % 2][x % 2]
            elif c == "t":
                out[(x, y)] = 0x00D
            elif c == "~":
                n, s, w, e = (g(x, y - 1) in "~i", g(x, y + 1) in "~i", g(x - 1, y) in "~i", g(x + 1, y) in "~i")
                if not n:
                    out[(x, y)] = 0x122 if not w else (0x124 if not e else 0x123)
                elif not s:
                    out[(x, y)] = 0x224 if not w else (0x226 if not e else 0x225)
                elif not w:
                    out[(x, y)] = 0x12A
                elif not e:
                    out[(x, y)] = 0x12C
                else:
                    out[(x, y)] = 0x12B
            elif c == "i":
                dx = 0 if g(x - 1, y) != "i" else 1
                dy = 0 if g(x, y - 1) != "i" else 1
                out[(x, y)] = [[0x308, 0x309], [0x310, 0x311]][dy][dx]
            elif c == "S":
                out[(x, y)] = 0x005
    return out
