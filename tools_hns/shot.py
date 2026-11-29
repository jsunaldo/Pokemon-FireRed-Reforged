# Render the GBA screen (mode 0 BGs + regular OBJs) from live VRAM over the GDB stub.
import struct
from PIL import Image

GPUBUF = 0x03001208   # sGpuRegBuffer (gpu_regs.o .bss start) - hoenn spike build

def _col(c):
    return ((c & 31) << 3, ((c >> 5) & 31) << 3, ((c >> 10) & 31) << 3)

def render(ld, path):
    g = ld.g; g.halt()
    try:
        io = g.read(0x04000000, 0x60)
        buf = g.read(GPUBUF, 0x60)
        vram = g.read(0x06000000, 0x18000)
        pal = g.read(0x05000000, 0x400)
        oam = g.read(0x07000000, 0x400)
    finally:
        g.go()
    reg = lambda b, o: struct.unpack_from('<H', b, o)[0]
    dispcnt = reg(io, 0)
    if reg(buf, 0) != dispcnt and reg(buf, 0): dispcnt = reg(buf, 0)
    P = [_col(reg(pal, i * 2)) for i in range(512)]
    img = Image.new('RGB', (240, 160), P[0]); px = img.load()
    layers = []   # (priority, kind, idx)
    for i in range(4):
        if dispcnt >> (8 + i) & 1:
            layers.append((reg(io, 8 + 2 * i) & 3, 1, i))
    prio_of = {}
    # draw from back (prio 3) to front; BG with lower index wins ties, OBJ above BG of same prio
    order = sorted(layers, key=lambda t: (-t[0], -t[2]))
    def draw_bg(i):
        cnt = reg(io, 8 + 2 * i)
        cb = ((cnt >> 2) & 3) * 0x4000; sb = ((cnt >> 8) & 31) * 0x800; bpp8 = cnt >> 7 & 1; size = cnt >> 14
        hofs = reg(buf, 0x10 + 4 * i) & 511; vofs = reg(buf, 0x12 + 4 * i) & 511
        W = 512 if size in (1, 3) else 256; H = 512 if size in (2, 3) else 256
        for y in range(160):
            yy = (y + vofs) % H
            for x in range(240):
                xx = (x + hofs) % W
                blk = (xx // 256) + ((yy // 256) * (2 if W == 512 else 1))
                e = reg(vram, sb + blk * 0x800 + ((yy % 256) // 8 * 32 + (xx % 256) // 8) * 2)
                t = e & 0x3FF; hf = e >> 10 & 1; vf = e >> 11 & 1; pb = e >> 12
                tx = xx % 8; ty = yy % 8
                if hf: tx = 7 - tx
                if vf: ty = 7 - ty
                if bpp8:
                    o = cb + t * 64 + ty * 8 + tx
                    if o >= 0x10000: continue
                    c = vram[o]
                    if c: px[x, y] = P[c]
                else:
                    o = cb + t * 32 + ty * 4 + tx // 2
                    if o >= 0x10000: continue
                    c = (vram[o] >> ((tx & 1) * 4)) & 15
                    if c: px[x, y] = P[pb * 16 + c]
    SIZES = {(0, 0): (8, 8), (0, 1): (16, 16), (0, 2): (32, 32), (0, 3): (64, 64), (1, 0): (16, 8), (1, 1): (32, 8),
             (1, 2): (32, 16), (1, 3): (64, 32), (2, 0): (8, 16), (2, 1): (8, 32), (2, 2): (16, 32), (2, 3): (32, 64)}
    def draw_obj(prio):
        if not dispcnt >> 12 & 1: return
        one_d = dispcnt >> 6 & 1
        for n in range(127, -1, -1):
            a0, a1, a2 = struct.unpack_from('<HHH', oam, n * 8)
            aff = a0 >> 8 & 1
            if not aff and a0 >> 9 & 1: continue
            if (a2 >> 10 & 3) != prio: continue
            shape = a0 >> 14; sz = a1 >> 14
            if shape == 3: continue
            w, h = SIZES[(shape, sz)]
            y0 = a0 & 255; x0 = a1 & 511
            if y0 >= 160: y0 -= 256
            if x0 >= 240: x0 -= 512
            dbl = aff and (a0 >> 9 & 1)
            if dbl: x0 += w // 2; y0 += h // 2
            bpp8 = a0 >> 13 & 1; tile = a2 & 0x3FF; pb = a2 >> 12
            hf = (not aff) and (a1 >> 12 & 1); vf = (not aff) and (a1 >> 13 & 1)
            for yy in range(h):
                sy = y0 + yy
                if not 0 <= sy < 160: continue
                for xx in range(w):
                    sx = x0 + xx
                    if not 0 <= sx < 240: continue
                    tx = w - 1 - xx if hf else xx; ty = h - 1 - yy if vf else yy
                    if bpp8:
                        t = tile + ((ty // 8) * (w // 8) * 2 if one_d else (ty // 8) * 32) + (tx // 8) * 2
                        o = 0x10000 + (t & 0x3FF) * 32 + (ty % 8) * 8 + tx % 8
                        c = vram[o] if o < 0x18000 else 0
                        if c: px[sx, sy] = P[256 + c]
                    else:
                        t = tile + ((ty // 8) * (w // 8) if one_d else (ty // 8) * 32) + tx // 8
                        o = 0x10000 + (t & 0x3FF) * 32 + (ty % 8) * 4 + (tx % 8) // 2
                        c = (vram[o] >> ((tx & 1) * 4)) & 15 if o < 0x18000 else 0
                        if c: px[sx, sy] = P[256 + pb * 16 + c]
    for p in (3, 2, 1, 0):
        for pr, _, i in sorted([l for l in layers if l[0] == p], key=lambda t: -t[2]):
            draw_bg(i)
        draw_obj(p)
    img = img.resize((480, 320), Image.NEAREST)
    img.save(path)
    return path
