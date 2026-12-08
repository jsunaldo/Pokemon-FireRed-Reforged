"""Slot machine (Mauville Game Corner) bet buttons, beta 50+: DOWN bets 1 coin, R ALWAYS tops the wager up to the maximum (3) -- also in the
default Options 'Button Mode: Help' (before beta 50 R opened the Help screen there). A with no bet does nothing. Rounds then deduct exactly 3.
Usage: python3 slots_rbet.py   (PORT env = mGBA port; BM env = force Options button mode 0 Help (default) / 1 LR / 2 L=A before opening)"""
from ht import *
import jt, atexit
atexit.register(jt.stop)
RB = 1 << 8
os.makedirs(H + '/shots', exist_ok=True)
jt.start(int(os.environ.get('PORT', '2351'))); boot(); command(1)
G = 'MauvilleCity_GameCorner'
command(12, val('ITEM_COIN_CASE'), 1, 1)
def coins():
    p = int.from_bytes(peek(sym('gSaveBlock1Ptr'), 4), 'little'); p2 = int.from_bytes(peek(sym('gSaveBlock2Ptr'), 4), 'little')
    key = int.from_bytes(peek(p2 + 0xF20, 4), 'little') & 0xFFFF
    return int.from_bytes(peek(p + 0x294, 2), 'little') ^ key
def stable(n=4, gap=0.7):
    last = None; k = 0
    while True:
        c = coins()
        if c == last: k += 1
        else: k = 0; last = c
        if k >= n: return c
        time.sleep(gap)
gd = objs_of(G)
sm = [b for b in gd['bg_events'] if b['script'].endswith('SlotMachine0')][0]
dx = {'BG_EVENT_PLAYER_FACING_EAST': (-1, 0, 'RIGHT'), 'BG_EVENT_PLAYER_FACING_WEST': (1, 0, 'LEFT')}[sm['player_facing_dir']]
p2 = int.from_bytes(peek(sym('gSaveBlock2Ptr'), 4), 'little'); mode = peek(p2 + 0x13, 1)[0]
BM = int(os.environ.get('BM', '-1'))
if BM >= 0: poke(p2 + 0x13, bytes([BM])); mode = BM
log('optionsButtonMode', mode, '(0 = Help, the default)')
command(47, 500); c_start = coins()
goto(G, sm['x'] + dx[0], sm['y'] + dx[1], dx[2]); tap(A, 0.3)
for _ in range(3): time.sleep(0.5); tap(A, 0.2)
time.sleep(2.0)
check('slot: machine opens with coin case (coins=%d unchanged by opening)' % c_start, coins() == c_start, 'coins %d' % coins())
tap(A, 0.4); time.sleep(0.5)
check('slot: pressing A with no bet does not spin or take coins', coins() == c_start, 'coins %d' % coins())
tap(DOWN, 0.8); c1 = coins()
check('slot: DOWN deducts 1 coin (%d -> %d)' % (c_start, c1), c1 == c_start - 1, '')
tap(RB, 0.8); c3 = coins()
check('slot: R tops the wager up to 3 in Button Mode %d, deducting the 2 more (%d -> %d)' % (mode, c1, c3), c3 == c_start - 3, '')
PAYS = {0}
for a in range(1, 6):
    PAYS |= {x + y for x in list(PAYS) for y in (2, 6, 8, 15, 100, 300)}
wins = []; results = []
for rnd in range(40):
    cb = coins()
    if rnd > 0: tap(RB, 0.8)             # next round: max bet again with R
    cbet = coins()
    tap(A, 0.6)                          # start reels
    for _ in range(3):
        time.sleep(1.2); tap(A, 0.3)     # stop reels 1..3
    t0 = time.time()
    while time.time() - t0 < 6: tap(START, 0.5)
    cf = stable(); pay = cf - cbet
    results.append((rnd, cb, cbet, cf, pay)); log('round', rnd, 'coins before bet', cb, 'after bet', cbet, 'final', cf, 'payout', pay)
    if pay > 0: wins.append(pay)
    if rnd >= 5 and wins: break
    if cf < 5: break
check('slot: every max-bet round deducts exactly 3 at wager time (%d rounds)' % len(results), all(r[2] == r[1] - 3 or (r[0] == 0 and r[2] == r[1]) for r in results), 'rounds %s' % [(r[1], r[2]) for r in results][:8])
check('slot: every round pays 0 or a table sum {2,6,8,15,100,300 combos}', all(r[4] in PAYS for r in results), 'payouts %s' % [r[4] for r in results])
check('slot: at least one winning round paid out coins', len(wins) > 0, 'wins %s of %d rounds' % (wins, len(results)))
tap(B, 0.6); time.sleep(0.6); tap(A, 0.6)
for _ in range(6): tap(B, 0.3); time.sleep(0.4)
try: wait_idle(timeout=30); back = True
except Exception: back = False
command(46) if back else None
check('slot: quit returns to the field and the coin case matches the machine total', back and S()['res'][0] == coins(), 'field coins %s' % (S()['res'][0] if back else None))
