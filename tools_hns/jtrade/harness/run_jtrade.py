"""v3-jtrade acceptance: 4 Johto trades + Goldenrod move tutor (headless mGBA via gJT mailbox). Results -> results_main.json, jt.log, shots/."""
import sys, os, re, time, json, subprocess
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/jtrade/h'
SHOTS = H + '/../shots'
os.makedirs(SHOTS, exist_ok=True)
sys.path.insert(0, H)
import ht
from ht import *
import jt
WTC = jt.WT
def nm(name):
    out = subprocess.run(['arm-none-eabi-nm', WTC + '/pokefirered_modern.elf'], capture_output=True, text=True).stdout
    return int(re.search(r'^([0-9a-f]{8}) \w ' + re.escape(name) + r'$', out, re.M).group(1), 16)
CB2_PARTY, CB2_SUMMARY_SYM = nm('CB2_UpdatePartyMenu'), None
GMAIN = sym('gMain')
def cb2(): return int.from_bytes(peek(GMAIN + 4, 4), 'little') & ~1
def in_party(): return cb2() == CB2_PARTY & ~1
def gstr(symname, n=16):
    out = ''
    for c in peek(sym(symname), n):
        if c == 0xFF: break
        out += jt._CM.get(c, '?')
    return out
def cmd_res(c, *a):
    command(c, *a); return S()['res']
def clear_party(): command(20)
def give(species, level, gender=0, item=0): return cmd_res(21, val(species), level, gender, val(item) if isinstance(item, str) else item)
def inspect(slot):
    r1 = cmd_res(23, slot); nick, ot = gstr('gJTNick'), gstr('gJTOT')
    r2 = cmd_res(24, slot); r3 = cmd_res(27, slot)
    return dict(species=r1[0], item=r1[1], level=r1[2], gender=r1[3], iv=r1[4:8] + r2[0:2], nick=nick, ot=ot, tid=r2[2], met=r2[3], moves=r2[4:8], pers=r3[0] | r3[1] << 16, otid=r3[2] | r3[3] << 16)
def state():
    r = cmd_res(26); return dict(coins=r[0], count=r[1], done=r[2])
def set_moves(slot, *mv): command(22, slot, *[val(m) if isinstance(m, str) else m for m in (list(mv) + [0] * 4)[:4]])
def text(): return sv4()
SEEN = []
def mash(done_fn, timeout=120, key=A):
    t0 = time.time(); idle = 0; taps = 0
    while time.time() - t0 < timeout:
        s = S()
        if s['idle'] and not s['battle'] and taps > 2:
            idle += 1
            if idle >= 3: return done_fn() if done_fn else True
            time.sleep(0.25); continue
        idle = 0
        t = text()
        if t and t not in SEEN: SEEN.append(t)
        tap(key, 0.15); taps += 1
    return False
def until_text(sub, timeout=40):
    t0 = time.time()
    while time.time() - t0 < timeout:
        t = text()
        if sub.lower() in t.lower(): return True
        tap(A, 0.2)
    return False
def norm(t): return t.replace('?', ' ').replace('’', "'").replace('\\', ' ').lower()
def has(w): return any(w.lower() in norm(t) for t in SEEN)
def spec(s): return val('SPECIES_' + s)
def item(s): return val('ITEM_' + s)
def mv(m): return val('MOVE_' + m) if False else MOVES[m]
MOVES = {}
for l in open(WTC + '/include/constants/moves.h'):
    m = re.match(r'#define MOVE_(\w+)\s+(\d+)', l)
    if m: MOVES[m.group(1)] = int(m.group(2))
SP = {}
for l in open(WTC + '/include/constants/species.h'):
    m = re.match(r'#define SPECIES_(\w+)\s+(\d+)\s*$', l)
    if m: SP[m.group(1)] = int(m.group(2))
IT = {}
for l in open(WTC + '/include/constants/items.h'):
    m = re.match(r'#define ITEM_(\w+)\s+(\d+)\s*$', l)
    if m: IT[m.group(1)] = int(m.group(2))
def G(sp, lvl, gender=0, it=0): return cmd_res(21, SP[sp], lvl, gender, IT[it] if isinstance(it, str) else it)
def SM(slot, *names): command(22, slot, *([MOVES[n] for n in names] + [0] * 4)[:4])

TRADES = [  # name, map, stand, face, want species, give species, nick, ot, item, otid, ivs(hp,atk,def,spd,spa,spd), gender(1 male 2 female 0 none), bit
    ('mike', 'GoldenrodCity_DepartmentStore_5F', (15, 8), 'UP', 'ABRA', 'MACHOP', 'MUSCLE', 'MIKE', 'SITRUS_BERRY', 37460, [25, 7, 15, 13, 13, 13], 2, 0),
    ('kyle', 'VioletCity_House1', (7, 6), 'RIGHT', 'BELLSPROUT', 'ONIX', 'ROCKY', 'KYLE', 'HARD_STONE', 48926, [17, 19, 13, 13, 13, 13], 1, 1),
    ('tim', 'OlivineCity_House1', (8, 6), 'UP', 'KRABBY', 'VOLTORB', 'VOLTY', 'TIM', 'MAGNET', 29189, [17, 19, 17, 17, 17, 17], 0, 2),
    ('emy', 'BlackthornCity_House2', (9, 6), 'UP', 'DODRIO', 'MR_MIME', 'DORIS', 'EMY', 'TWISTED_SPOON', 283, [25, 15, 15, 13, 13, 13], 2, 3),
]
def trade_test(t, shot_intro=None, shot_sum=None):
    name, mp, (sx, sy), face, want, give_sp, nick, ot, it, otid, ivs, gen, bit = t
    clear_party()
    G('PIKACHU', 50)                           # decoy: must NOT be accepted
    wg = 2 if name == 'emy' else 0
    # wrong mon first: slot 0 is Pikachu
    goto(mp, sx, sy, face); time.sleep(0.5)
    tap(A, 0.4)
    SEEN.clear()
    if shot_intro:
        time.sleep(2.5); tap(A, 0.3); time.sleep(2.5); ht.shot(shot_intro)
    ok = mash(lambda: True)
    st = state()
    check(f'{name}_wrong_mon_refused', ok and st['count'] == 1 and (st['done'] >> bit & 1) == 0 and inspect(0)['species'] == SP['PIKACHU'] and (has("that's no") or has("that's not") or has('not a ') or has("isn't") or has('hmm')),
          f'count={st["count"]} done={st["done"]:#x} pages={SEEN[-2:]}')
    # right mon: requested species goes to slot 0
    clear_party(); G(want, 73, wg, 0); G('PIKACHU', 50)
    goto(mp, sx, sy, face); time.sleep(0.4); tap(A, 0.4)
    SEEN.clear(); ok = mash(lambda: True, timeout=180)
    d0 = inspect(0); st = state()
    shot_ok = True
    if shot_sum:
        command(28, 0); time.sleep(3.0); ht.shot(shot_sum); tap(B, 0.5); time.sleep(1.0)
        s = wait_idle(); 
    check(f'{name}_trade_gives_exact_mon', ok and d0['species'] == SP[give_sp] and d0['nick'] == nick and d0['ot'] == ot and d0['item'] == IT[it] and d0['level'] == 73
          and d0['iv'] == ivs and d0['otid'] & 0xFFFF == otid and (gen == 0 or d0['gender'] == (0 if gen == 1 else 254)) and st['count'] == 2,
          f'{d0} state={st}')
    check(f'{name}_marked_done', (st['done'] >> bit) & 1 == 1, f'done={st["done"]:#x}')
    # once only: bring another requested mon, talk again: no second trade
    clear_party(); G(want, 60, wg, 0); 
    command(10, val('VAR_JOHTO_TRADES_DONE'), st['done'])   # clear_party does not touch the var; restate it for clarity
    goto(mp, sx, sy, face); time.sleep(0.4); tap(A, 0.4)
    SEEN.clear(); ok = mash(lambda: True)
    d1 = inspect(0); st2 = state()
    check(f'{name}_only_once', ok and d1['species'] == SP[want] and st2['count'] == 1 and st2['done'] == st['done'], f'slot0={d1["species"]} pages={SEEN[-1:]}')

def main():
    jt.start(2391); log('booting...'); boot(); command(1)
    try:
        # sanity: setup state
        for i, t in enumerate(TRADES):
            if t[0] == 'mike': trade_test(t, SHOTS + '/trade_intro_mike.png', SHOTS + '/trade_summary_machop.png')
            else: trade_test(t)
        # emy: male Dodrio must be refused, female accepted (already) -> test gender gate
        clear_party(); command(10, val('VAR_JOHTO_TRADES_DONE'), 0)
        G('DODRIO', 73, 1)
        goto('BlackthornCity_House2', 9, 6, 'UP'); time.sleep(0.4); tap(A, 0.4)
        SEEN.clear(); ok = mash(lambda: True)
        st = state()
        check('emy_male_dodrio_refused', ok and inspect(0)['species'] == SP['DODRIO'] and (st['done'] >> 3 & 1) == 0 and has('not female'), f'pages={SEEN[-1:]} done={st["done"]:#x}')
        # reachability: standing tiles are walkable and the NPC is where the map says
        for name, mp, (sx, sy), face, *_ in TRADES:
            s = goto(mp, sx, sy, face)
            check(f'{name}_npc_reachable', (s['x'], s['y']) == (sx, sy) and s['idle'], f'at ({s["x"]},{s["y"]})')
    finally:
        pass
    bad = [k for k, v in ht.RES.items() if not v['ok']]
    log('TRADES DONE %d checks, %d failed %s' % (len(ht.RES), len(bad), bad))

if __name__ == '__main__':
    try:
        main()
    finally:
        jt.stop()
