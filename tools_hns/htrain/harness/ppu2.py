"""Tiny GBA PPU renderer (mode 0, text BGs + regular sprites + windows) from raw IO/PAL/VRAM/OAM dumps."""
import numpy as np, struct
from PIL import Image
def c555(v): return ((v & 31) << 3 | (v & 31) >> 2, (v >> 5 & 31) << 3 | (v >> 5 & 31) >> 2, (v >> 10 & 31) << 3 | (v >> 10 & 31) >> 2)
SPR = {0: {0: (8, 8), 1: (16, 8), 2: (8, 16)}, 1: {0: (16, 16), 1: (32, 8), 2: (8, 32)}, 2: {0: (32, 32), 1: (32, 16), 2: (16, 32)}, 3: {0: (64, 64), 1: (64, 32), 2: (32, 64)}}
def render(io, pal, vram, oam, win0h=None):
    r16 = lambda b, o: struct.unpack_from('<H', b, o)[0]
    dispcnt = r16(io, 0)
    P = np.array([c555(r16(pal, i * 2)) for i in range(512)], dtype=np.uint8)
    bd = P[0]
    H, W = 160, 240
    layers = []  # (prio, order, rgb[H,W,3], mask[H,W], kind)
    def tile_px(base, tile, pal4, bpp8, hf, vf):
        if bpp8:
            d = np.frombuffer(vram[base + tile * 64: base + tile * 64 + 64], dtype=np.uint8).reshape(8, 8)
            idx = d
        else:
            d = np.frombuffer(vram[base + tile * 32: base + tile * 32 + 32], dtype=np.uint8)
            idx = np.empty(64, dtype=np.uint8); idx[0::2] = d & 15; idx[1::2] = d >> 4; idx = idx.reshape(8, 8)
        if hf: idx = idx[:, ::-1]
        if vf: idx = idx[::-1, :]
        return idx
    # window masks
    def win_masks():
        enabled = (dispcnt >> 13) & 3
        full = np.full((H, W), 0x3F, dtype=np.uint8)
        if not enabled: return full
        winin, winout = r16(io, 0x48), r16(io, 0x4A)
        m = np.full((H, W), winout & 0x3F, dtype=np.uint8)
        for w in (1, 0):
            if dispcnt >> (13 + w) & 1:
                h = r16(io, 0x40 + 2 * w); v = r16(io, 0x44 + 2 * w)
                x1, x2, y1, y2 = h >> 8, h & 255, v >> 8, v & 255
                if x2 > W or x1 > x2: x2 = W
                if y2 > H or y1 > y2: y2 = H
                if win0h is not None and w == 1: continue
                if w == 0 and win0h is not None:       # per-scanline WIN0H (flash darkness uses a scanline-effect DMA); WIN0V is whatever the last scanline left
                    for yy in range(0, H):
                        a, b = win0h[yy] >> 8, win0h[yy] & 255
                        if b > W or a > b: b = W
                        m[yy, a:b] = (winin >> (8 * w)) & 0x3F
                    continue
                m[y1:y2, x1:x2] = (winin >> (8 * w)) & 0x3F
        return m
    wm = win_masks()
    for bg in range(4):
        if not (dispcnt >> (8 + bg)) & 1: continue
        cnt = r16(io, 8 + 2 * bg); prio = cnt & 3; cb = ((cnt >> 2) & 3) * 0x4000; bpp8 = (cnt >> 7) & 1
        sb = ((cnt >> 8) & 31) * 0x800; size = cnt >> 14
        hs, vs = r16(io, 0x10 + 4 * bg) & 511, r16(io, 0x12 + 4 * bg) & 511
        bw = 512 if size & 1 else 256; bh = 512 if size & 2 else 256
        img = np.zeros((bh, bw), dtype=np.int32); pb = np.zeros((bh, bw), dtype=np.int32)
        for ty in range(bh // 8):
            for tx in range(bw // 8):
                blk = [0, tx // 32, ty // 32, tx // 32 + 2 * (ty // 32)][size]
                e = r16(vram, sb + blk * 0x800 + ((ty % 32) * 32 + tx % 32) * 2)
                t = e & 0x3FF
                idx = tile_px(cb, t, 0, bpp8, e >> 10 & 1, e >> 11 & 1).astype(np.int32)
                img[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8] = idx
                pb[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8] = e >> 12
        ys = (np.arange(H) + vs) % bh; xs = (np.arange(W) + hs) % bw
        idx = img[np.ix_(ys, xs)]; pbk = pb[np.ix_(ys, xs)]
        pi = idx if bpp8 else pbk * 16 + idx
        rgb = P[pi]; mask = idx != 0
        mask &= ((wm >> bg) & 1).astype(bool)
        layers.append((prio, bg, rgb, mask))
    # sprites
    spr_layers = {p: (np.zeros((H, W, 3), np.uint8), np.zeros((H, W), bool)) for p in range(4)}
    if (dispcnt >> 12) & 1:
        one_d = (dispcnt >> 6) & 1
        for i in range(127, -1, -1):
            a0, a1, a2 = struct.unpack_from('<HHH', oam, i * 8)
            aff = bool(a0 & 0x100)
            if (not aff) and (a0 & 0x200): continue
            if (a0 >> 10) & 3 == 2: continue
            shape = a0 >> 14; size = a1 >> 14
            if shape == 3: continue
            w, h = SPR[size][shape]
            y = a0 & 255; x = a1 & 511
            if x >= 256: x -= 512
            if y >= 160: y -= 256
            hf, vf = a1 >> 12 & 1, a1 >> 13 & 1
            bpp8 = a0 >> 13 & 1; tile = a2 & 0x3FF; pr = a2 >> 10 & 3; pb = a2 >> 12
            if aff:
                tex = np.zeros((h, w), np.uint8)
                for ty in range(h // 8):
                    for tx in range(w // 8):
                        t = (tile + ty * (w // 8) + tx if one_d else tile + ty * 32 + tx) & 0x3FF
                        d = np.frombuffer(vram[0x10000 + t * 32: 0x10000 + t * 32 + 32], dtype=np.uint8)
                        if len(d) < 32: continue
                        idx = np.empty(64, np.uint8); idx[0::2] = d & 15; idx[1::2] = d >> 4
                        tex[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8] = idx.reshape(8, 8)
                g = (a1 >> 9) & 31
                pa, pb_, pc, pd = struct.unpack_from('<hhhh', oam, g * 32 + 6) if False else (struct.unpack_from('<h', oam, g * 32 + 6)[0], struct.unpack_from('<h', oam, g * 32 + 14)[0], struct.unpack_from('<h', oam, g * 32 + 22)[0], struct.unpack_from('<h', oam, g * 32 + 30)[0])
                dbl = bool(a0 & 0x200)
                bw, bh = (w * 2, h * 2) if dbl else (w, h)
                for dy in range(bh):
                    for dx in range(bw):
                        x0, y0 = dx - bw // 2, dy - bh // 2
                        u = (pa * x0 + pb_ * y0) // 256 + w // 2
                        v = (pc * x0 + pd * y0) // 256 + h // 2
                        if 0 <= u < w and 0 <= v < h and tex[v, u]:
                            X = x + dx; Y = y + dy
                            if 0 <= X < W and 0 <= Y < H and (wm[Y, X] >> 4) & 1:
                                spr_layers[pr][0][Y, X] = P[256 + pb * 16 + int(tex[v, u])]; spr_layers[pr][1][Y, X] = True
                continue
            for ty in range(h // 8):
                for tx in range(w // 8):
                    sx, sy = (w // 8 - 1 - tx) if hf else tx, (h // 8 - 1 - ty) if vf else ty
                    if one_d: t = tile + sy * (w // 8) * (2 if bpp8 else 1) + sx * (2 if bpp8 else 1)
                    else: t = tile + sy * 32 + sx * (2 if bpp8 else 1)
                    t &= 0x3FF
                    base = 0x10000
                    if bpp8: px = np.frombuffer(vram[base + t * 32: base + t * 32 + 64], dtype=np.uint8).reshape(8, 8) if False else None
                    d = np.frombuffer(vram[base + t * 32: base + t * 32 + 32], dtype=np.uint8)
                    if len(d) < 32: continue
                    idx = np.empty(64, np.uint8); idx[0::2] = d & 15; idx[1::2] = d >> 4; idx = idx.reshape(8, 8)
                    if hf: idx = idx[:, ::-1]
                    if vf: idx = idx[::-1, :]
                    for yy in range(8):
                        for xx in range(8):
                            if int(idx[yy, xx]) == 0: continue
                            X = x + tx * 8 + xx; Y = y + ty * 8 + yy
                            if 0 <= X < W and 0 <= Y < H and (wm[Y, X] >> 4) & 1:
                                spr_layers[pr][0][Y, X] = P[256 + pb * 16 + int(idx[yy, xx])]; spr_layers[pr][1][Y, X] = True
    out = np.empty((H, W, 3), np.uint8); out[:] = bd
    for prio in (3, 2, 1, 0):
        for l in sorted([l for l in layers if l[0] == prio], key=lambda l: -l[1]):
            out[l[3]] = l[2][l[3]]
        m = spr_layers[prio]; out[m[1]] = m[0][m[1]]
    return Image.fromarray(out)
