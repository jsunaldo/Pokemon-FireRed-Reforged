"""Old-save location repair (beta 51, src/overworld.c RepairSavedLocation): a save whose location map is out of range (the removed Crown Isles:
group 2 / map >= 60, or a group past the end) must Continue at continueGameWarp -> else lastHealLocation -> else Pallet Town (6,8), not on an
unrelated map past the end of the group. A save on a valid map must be left alone.
Method: patch SaveBlock1's location / continueGameWarp / lastHealLocation in sector 1 of H/base.sav (checksum recomputed), boot -> title ->
Continue with the real game, read the map the player ends on. One mGBA boot per case.   Usage: python3 saveloc.py   (PORT env)"""
from ht import *
import jt, atexit, shutil, struct
atexit.register(jt.stop)
PORT = int(os.environ.get('PORT', '2351'))
ORIG = H + '/base.orig.sav'
if not os.path.exists(ORIG): shutil.copy(H + '/base.sav', ORIG)

def patch_save(dst, loc=None, cont=None, heal=None):
    """each warp = (group, num, warpId, x, y); written into SaveBlock1 (sector 1): location +4, continueGameWarp +0xC, lastHealLocation +0x1C"""
    d = bytearray(open(ORIG, 'rb').read()); best = None
    for s in range(2):
        for i in range(14):
            o = s * 0xE000 + i * 0x1000
            sid, ck, sig, c = struct.unpack('<HHII', d[o + 0xFF4:o + 0x1000])
            if sig == 0x8012025 and sid == 1 and (best is None or c > best[1]): best = (o, c)
    o = best[0]
    for off, w in ((4, loc), (0xC, cont), (0x1C, heal)):
        if w: struct.pack_into('<BBbxhh', d, o + off, w[0], w[1], w[2], w[3], w[4])
    v = sum(struct.unpack('<%dI' % (0xF80 // 4), bytes(d[o:o + 0xF80]))) & 0xFFFFFFFF
    struct.pack_into('<H', d, o + 0xFF6, ((v >> 16) + v) & 0xFFFF)
    open(dst, 'wb').write(d)

def warp(name, x, y, wid=-1):
    g_, n_ = mapid(name); return (g_, n_, wid, x, y)
CONT = warp('ViridianCity_PokemonCenter_1F', 7, 5)
HEAL = warp('PewterCity_PokemonCenter_1F', 7, 5)
PALLET = warp('PalletTown', 6, 8)
BAD_SPECIAL = (mapid('PalletTown')[0] * 0 + 2, 99, -1, 13, 22)        # group 2 (SpecialArea, 60 maps), map 99: the old Crown Isles slot range
BAD_GROUP = (200, 3, -1, 13, 22)                                       # group past the end of the table
VALID_LOC = warp('PalletTown', 6, 8)

def run_case(name, expect_map, expect_xy, **kw):
    patch_save(H + '/base.sav', **kw)
    jt.start(PORT); boot()
    time.sleep(1.5)
    s = S(); got = (mapname(s['group'], s['num']), (s['x'], s['y']))
    check('saveloc %s: lands on %s %s' % (name, expect_map, expect_xy), got[0] == expect_map and (expect_xy is None or got[1] == expect_xy), 'got %s' % (got,))
    jt.stop(); time.sleep(2)

try:
    run_case('valid location is left alone (Continue point NOT used)', 'PalletTown', (6, 8), loc=VALID_LOC, cont=CONT, heal=HEAL)
    run_case('location on removed Crown Isles map (group 2, map 99) -> continueGameWarp', 'ViridianCity_PokemonCenter_1F', (7, 5), loc=BAD_SPECIAL, cont=CONT, heal=HEAL)
    run_case('location group past the table -> continueGameWarp', 'ViridianCity_PokemonCenter_1F', (7, 5), loc=BAD_GROUP, cont=CONT, heal=HEAL)
    run_case('location + continue point invalid -> lastHealLocation', 'PewterCity_PokemonCenter_1F', (7, 5), loc=BAD_SPECIAL, cont=BAD_GROUP, heal=HEAL)
    run_case('every warp invalid -> Pallet Town (6,8)', 'PalletTown', (6, 8), loc=BAD_SPECIAL, cont=BAD_GROUP, heal=(2, 77, -1, 1, 1))
finally:
    jt.stop(); shutil.copy(ORIG, H + '/base.sav')
