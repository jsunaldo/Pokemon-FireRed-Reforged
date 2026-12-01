"""Hoenn cast acceptance run (private mGBA port 2346). usage: run_cast.py [ship] [lab] [birch] [rematch] [wally] [steven] [pyre]"""
import sys, time, json, os, atexit
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/hc/h'
sys.path.insert(0, H)
from ht import *
import jt
atexit.register(jt.stop)
WHICH = sys.argv[1:] or ['ship', 'lab', 'birch', 'rematch', 'wally', 'steven', 'pyre']
RES = {}
def check(name, ok, detail=''):
    RES[name] = {'ok': bool(ok), 'detail': detail}
    log('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
    json.dump(RES, open(H + '/results.json', 'w'), indent=1)
def pos():
    s = S(); return mname(s), (s['x'], s['y'])
def addpos(): pass
def mash_to_map(name, timeout=120):
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if s['magic'] == 0x4A545354 and mname(s) == name and s['idle']: return True
        tap(A, 0.2)
    return False
def talk(map_, x, y, face):
    goto(map_, x, y, face); tap(A, 0.4)
def txt():
    return sv4()[:90]
def mash(n=1, d=0.35):
    for _ in range(n): tap(A, d)
def party_levels():
    return S()['pMax']

pid = jt.start(2346); log('mGBA pid', pid)
boot()
command(1); time.sleep(1)
set_badges(0)
for f in ('FLAG_SYS_GAME_CLEAR', 'FLAG_E4_ROUND2_CLEARED', 'FLAG_GOT_HOENN_TICKET'): setflag(f)
command(12, val('ITEM_HOENN_TICKET'), 1, 1)
setvar = lambda v, n: command(10, val(v), n)
log('booted; ticket in bag:', live())
goto('OldaleTown_PokemonCenter_1F', 7, 5)

if 'ship' in WHICH:
    setvar('VAR_MAP_SCENE_VERMILION_CITY', 3)
    goto('VermilionCity', 24, 34, 'UP')
    tap(A, 0.5)
    t0 = time.time(); seen = []
    # mash until we land in the Slateport harbor
    ok = False
    for i in range(150):
        s = S()
        if mname(s) == 'SlateportCity_Harbor' and s['idle']: ok = True; break
        if i % 4 == 0: seen.append(txt())
        tap(A, 0.3)
    check('ship Vermilion->Slateport arrives in harbor', ok, 'pos=%s texts=%s' % (pos(), [t for t in dict.fromkeys(seen) if t][:5]))
    s = S(); check('ship arrival tile (10,13)', (s['x'], s['y']) == (10, 13), str((s['x'], s['y'])))
    # back
    tap(UP, 0.4); tap(A, 0.5)
    t = txt(); log('slateport sailor says:', t)
    back = False
    for i in range(150):
        s = S()
        if mname(s) == 'VermilionCity' and s['idle'] and i > 5: back = True; break
        tap(A, 0.3)
    check('ship Slateport->Vermilion', back, 'pos=%s' % (pos(),))
    # ticketless sailor check
    command(12, val('ITEM_HOENN_TICKET'), 1, 0)
    goto('SlateportCity_Harbor', 10, 13, 'UP'); tap(A, 0.5)
    nt = txt(); settle()
    check('slateport sailor without ticket refuses', 'HOENN TICKET' in nt, nt)
    command(12, val('ITEM_HOENN_TICKET'), 1, 1)

def enemy_at_battle_start(timeout=120):
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if s['battle'] and any(s['eFirst']):
            time.sleep(1.0); s = S()
            return [(s['eSp'][i], s['eFirst'][i]) for i in range(6) if s['eSp'][i]]
        tap(A, 0.25)
    return None
def win_battle():
    """win the CURRENT battle only (autopilot until it ends), leave the scene dialogue to the caller"""
    keys_on(); t0 = time.time()
    while time.time() - t0 < 300:
        s = S()
        if not s['battle'] and time.time() - t0 > 2: break
        time.sleep(0.4)
    keys_off(); time.sleep(0.5)
    return True
def mashing_until(cond, timeout=90):
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if cond(s): return True
        tap(A, 0.25)
    return False
def spname(n):
    import re
    if not hasattr(spname, 'tbl'):
        spname.tbl = {}
        for l in open(WT + '/include/constants/species.h'):
            m = re.match(r'#define SPECIES_(\w+)\s+(\d+)', l)
            if m: spname.tbl[int(m.group(2))] = m.group(1)
    return spname.tbl.get(n, n)
def caps_info():
    command(16); r = S()['res']; return dict(progress=r[0], cap=r[1], hoenn=r[2])
def flagv(n): return flag(n)

if 'lab' in WHICH:
    log('caps', caps_info())
    goto('LittlerootTown_ProfessorBirchsLab', 6, 11, 'UP')
    tap(UP, 0.4)
    seen = []
    en = None
    t0 = time.time()
    while time.time() - t0 < 150:
        s = S()
        if s['battle'] and any(s['eFirst']):
            time.sleep(1.0); s = S(); en = [(spname(s['eSp'][i]), s['eFirst'][i]) for i in range(6) if s['eSp'][i]]; break
        t = txt()
        if not seen or seen[-1] != t: seen.append(t)
        tap(A, 0.3)
    check('lab scene reaches tag battle', en is not None, str(en))
    for t in seen: log('  lab text:', t)
    log('tag battle enemy at start:', en)
    cap = 81
    check('tag battle: double, 6 mons, aces at cap, Birch lab', en is not None and len(en) == 6 and max(l for _, l in en) == cap and en[4][0] == 'SCEPTILE' and en[5][0] == 'BLAZIKEN', str(en))
    win_battle()
    seen2 = []
    en2 = None
    t0 = time.time()
    while time.time() - t0 < 150:
        s = S()
        if s['battle'] and any(s['eFirst']):
            time.sleep(1.0); s = S(); en2 = [(spname(s['eSp'][i]), s['eFirst'][i]) for i in range(6) if s['eSp'][i]]; break
        t = txt()
        if not seen2 or seen2[-1] != t: seen2.append(t); log('  lab text 2:', t)
        tap(A, 0.3)
    check('Birch battle starts after the offer (YES)', en2 is not None, str(en2))
    check('Birch team Mightyena..Swampert, ace at cap', en2 is not None and [n for n, _ in en2] == ['MIGHTYENA', 'TROPIUS', 'BRELOOM', 'WAILORD', 'AGGRON', 'SWAMPERT'] and max(l for _, l in en2) == cap, str(en2))
    win_battle()
    settle()
    check('lab done flag set', flag('FLAG_HCAST_LAB_DONE') == 1)
    check('lab rivals hidden', flag('FLAG_HIDE_HCAST_LAB_RIVALS') == 1)
    check('lab var scene = 1', command(11, 0, val('VAR_HCAST_LAB_SCENE')) is None and S()['res'][1] == 1, str(S()['res'][:2]))
    check('Birch cooldown flag set after win', flag('FLAG_HCAST_BIRCH_COOLDOWN') == 1)
    log('birch tail texts:', seen2[-3:])
    # talk to Birch while on cooldown, then leave and re-enter: cooldown clears
    goto('LittlerootTown_ProfessorBirchsLab', 6, 5, 'UP')
    goto('LittlerootTown', 5, 9); goto('LittlerootTown_ProfessorBirchsLab', 6, 5, 'UP')
    check('Birch cooldown cleared on re-entry', flag('FLAG_HCAST_BIRCH_COOLDOWN') == 0)
    tap(A, 0.5); t = txt(); log('birch again text:', t); check('Birch rematch offered again', 'Back for another' in t, t)
    en3 = enemy_at_battle_start(60)
    check('Birch rematch battle starts', en3 is not None, str(en3))
    win_battle(); settle()

def post_test(label, mapn, px, py, trainer_flag_pfx, hide_flag, expect_names, expect_cap=81, face='UP', obj_xy=None, double=False):
    """a cast post: hidden before the lab is done, visible after, battle at cap, cooldown dialogue, cooldown cleared by re-entry"""
    setflag('FLAG_HCAST_LAB_DONE') if False else None
    clrflag('FLAG_HCAST_LAB_DONE')
    goto(mapn, px, py, face)
    hidden = obj_xy not in live_objs()
    check('%s hidden before the lab scene' % label, hidden, str(sorted(live_objs())))
    setflag('FLAG_HCAST_LAB_DONE')
    goto('OldaleTown_PokemonCenter_1F', 7, 5)
    goto(mapn, px, py, face)
    vis = obj_xy in live_objs()
    check('%s visible once the lab scene is done' % label, vis, str(sorted(live_objs())))
    tap(A, 0.5); t1 = txt(); log(label, 'intro:', t1)
    en = enemy_at_battle_start(90)
    nm = [(spname(a), b) for a, b in (en or [])]
    check('%s battle: %s, ace at cap %d' % (label, expect_names, expect_cap), en is not None and [n for n, _ in nm] == expect_names and max(l for _, l in nm) == expect_cap, str(nm))
    win_battle()
    # after-battle text, then cooldown talk in the same visit
    for _ in range(14):
        s = S()
        if s['idle'] and not s['battle']: break
        tap(A, 0.3)
    settle()
    command(3, FACE[face]); time.sleep(0.3)      # same visit: do NOT re-warp (a map load clears the cooldown)
    tap(A, 0.5); t2 = txt(); log(label, 'same-visit:', t2)
    check('%s on cooldown right after the win' % label, 'breather' in t2 or 'rest' in t2 or 'catching' in t2, t2)
    settle()

if 'rematch' in WHICH:
    post_test('Brendan', 'CaveOfOrigin_Entrance', 9, 17, 'BRENDAN', 'FLAG_HIDE_HCAST_BRENDAN', ['KECLEON', 'GRUMPIG', 'HERACROSS', 'TORKOAL', 'SCEPTILE'], obj_xy=(9, 16))
    post_test('May', 'LilycoveCity_ContestLobby', 14, 7, 'MAY', 'FLAG_HIDE_HCAST_MAY', ['KECLEON', 'GRUMPIG', 'DONPHAN', 'WAILORD', 'BLAZIKEN'], obj_xy=(14, 6))

if 'wally' in WHICH:
    g = None
    goto('HoennVictoryRoad_1F', 38, 5, 'UP')
    gr = grid()
    log('VR passable around Wally: ', {(x, y): passable(gr, x, y) for x in range(36, 41) for y in range(3, 7)})
    log('live objs', sorted(live_objs()))
    tap(A, 0.5); log('wally intro:', txt())
    en = enemy_at_battle_start(90)
    nm = [(spname(a), b) for a, b in (en or [])]
    check('Wally team Clefable..Meganium, ace at cap', en is not None and [n for n, _ in nm] == ['CLEFABLE', 'SWELLOW', 'AZUMARILL', 'ALTARIA', 'GARDEVOIR', 'MEGANIUM'] and max(l for _, l in nm) == 81, str(nm))
    win_battle()
    for _ in range(14):
        s = S()
        if s['idle'] and not s['battle']: break
        tap(A, 0.3)
    settle(); log('wally after done')

if 'steven' in WHICH:
    set_badges(0)
    goto('MossdeepCity_StevensHouse', 5, 6, 'UP')
    log('steven house objs', sorted(live_objs()))
    tap(A, 0.5); t0 = txt(); log('steven 0 badges:', t0)
    check('Steven refuses with fewer than 7 badges', '7' in t0 and 'BADGES' in t0 or 'Welcome to my home' in t0, t0)
    settle()
    set_badges(7)
    goto('MossdeepCity_StevensHouse', 5, 6, 'UP')
    tap(A, 0.5); t1 = txt(); log('steven 7 badges:', t1)
    ok = False
    for i in range(80):
        s = S()
        if mname(s) == 'SootopolisCity' and s['idle']: ok = True; break
        tap(A, 0.3)
    s = S()
    check('Steven flies the player to Sootopolis', ok, 'pos=%s' % (pos(),))
    command(11, 0, val('VAR_UI_HOENN_FLY')); fly = S()['res'][1]
    check('Sootopolis fly bit set (Fly works after the visit)', (fly >> 14) & 1 == 1, bin(fly))

if 'pyre' in WHICH:
    goto('MtPyre_Summit', 22, 8, 'UP')
    log('pyre objs', sorted(live_objs()))
    tap(A, 0.5); log('pyre intro:', txt())
    en = enemy_at_battle_start(240)
    nm = [(spname(a), b) for a, b in (en or [])]
    check('Maxie & Archie double: Navel team, all at cap', en is not None and len(nm) == 6 and all(l == 81 for _, l in nm), str(nm))
    win_battle()
    for _ in range(14):
        s = S()
        if s['idle'] and not s['battle']: break
        tap(A, 0.3)
    settle()
    command(3, FACE['UP']); time.sleep(0.3); tap(A, 0.5); t = txt(); log('pyre same visit:', t)
    check('Maxie & Archie cooldown after win', 'rest' in t, t); settle()
    goto('OldaleTown_PokemonCenter_1F', 7, 5); goto('MtPyre_Summit', 23, 8, 'UP'); tap(A, 0.5); t = txt(); log('pyre again:', t)
    check('Maxie & Archie rematchable after re-entry', 'returned' in t, t)
    en = enemy_at_battle_start(240)
    check('Maxie & Archie rematch battle starts', en is not None)
    win_battle(); settle()

if 'reach' in WHICH:
    def reach(label, mapn, start, goals, blocked=()):
        goto('OldaleTown_PokemonCenter_1F', 7, 5)
        goto(mapn, start[0], start[1])
        gr = grid()
        res = {}
        for g in goals:
            p = bfs(gr, start, g, blocked=set(blocked))
            res[g] = None if p is None else len(p)
        check('reach %s %s' % (label, res), all(v is not None for v in res.values()))
    reach('Wally post + exit', 'HoennVictoryRoad_1F', (15, 39), [(38, 5), (39, 5)], [(38, 4)])
    reach('Maxie&Archie', 'MtPyre_Summit', (23, 30), [(22, 8), (23, 8)], [(22, 7), (23, 7)])
    reach('Pyre orb elders still reachable', 'MtPyre_Summit', (23, 30), [(22, 6), (23, 6)], [(22, 7), (23, 7)])
    reach('Steven', 'MossdeepCity_StevensHouse', (3, 6), [(5, 6)], [(5, 5)])
    reach('Birch', 'LittlerootTown_ProfessorBirchsLab', (6, 11), [(6, 5), (6, 6), (7, 7)], [(6, 4), (5, 6), (7, 6)])
    reach('Brendan', 'CaveOfOrigin_Entrance', (9, 19), [(9, 17), (9, 6)], [(9, 16)])
    reach('May', 'LilycoveCity_ContestLobby', (14, 10), [(14, 7)], [(14, 6)])
    reach('Slateport sailor', 'SlateportCity_Harbor', (10, 13), [(10, 13), (11, 14)], [(10, 12)])
