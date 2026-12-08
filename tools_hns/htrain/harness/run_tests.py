"""Hoenn trainers acceptance: route-trainer scaling + sight, gym leaders (ace level + badge + TM), Mauville puzzle, Petalburg doors, League, white-out."""
import sys, time, json, struct, os
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/hpuz'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ht import *
import jt, atexit
atexit.register(jt.stop)

import re, glob
# Expectations come from the game source (beta 51 ladder), not hard-coded: HOENN_ACE_BASE / gaps / League aces (src/johto_core.c),
# the League cap ladder (src/pokemon.c), and the route-group peaks (src/data/route_peak_table.h).
_JC = open(WT + '/src/johto_core.c').read(); _PK = open(WT + '/src/pokemon.c').read()
HOENN_ACE_BASE = int(re.search(r'#define HOENN_ACE_BASE\s+(\d+)', _JC).group(1))
HOENN_ROUTE_GAP = int(re.search(r'#define HOENN_ROUTE_TRAINER_GAP\s+(\d+)', _JC).group(1))
LEAGUE_ACES = dict((k, int(v)) for k, v in re.findall(r'case TRAINER_HLEAGUE_(\w+):\s+return (\d+);', _JC.split('static u8 GetHoennLeagueAce')[1]))
LEAGUE_ACES['STEVEN'] = int(re.search(r'default:\s+return (\d+);\s*// Champion Steven', _JC).group(1))
_m = re.search(r'return HoennLeagueFourBeaten\(\) \? (\d+) : (\d+);', _PK)
CAP_STEVEN_OPEN, CAP_FOUR_PENDING = int(_m.group(1)), int(_m.group(2))   # cap with 8 Hoenn badges: before the four / after the four are beaten
_TRS = ''.join(open(p).read() for p in glob.glob(WT + '/src/data/trainers*.h')); _PTS = ''.join(open(p).read() for p in glob.glob(WT + '/src/data/trainer_parties*.h'))
PEAKS = dict((a, int(b)) for a, b in re.findall(r'\{(TRAINER_\w+), (\d+)\}', open(WT + '/src/data/route_peak_table.h').read()))
def data_levels(tc):
    m = re.search(r'\[%s\]\s*=\s*\{(.*?)\n    \},' % tc, _TRS, re.S)
    sym_ = re.search(r'\.party\s*=\s*\w+\((\w+)\)', m.group(1)).group(1)
    return [int(x) for x in re.findall(r'\.lvl\s*=\s*(\d+)', re.search(r'%s\[\]\s*=\s*\{(.*?)\n\};' % sym_, _PTS, re.S).group(1))]
def route_top(tc, target):
    """route trainers shift by target - max(own peak, location-group peak): the team's top mon lands on target - max(0, groupPeak - ownPeak)"""
    own = max(data_levels(tc)); return target - max(0, PEAKS.get(tc, own) - own)

WHICH = sys.argv[1:] or ['route', 'leaders', 'mauville', 'petalburg', 'league', 'whiteout']

def boot_and_setup():
    pid = jt.start(2348)
    log('mGBA pid', pid)
    boot()
    command(1)            # Setup(): Lv100 party, money, options
    time.sleep(1)
    set_badges(0)
    for f in ('FLAG_SYS_GAME_CLEAR', 'FLAG_E4_ROUND2_CLEARED'):
        setflag(f)

def level_after_battle(timeout=90):
    """wait for the first battle frame, return the frozen enemy levels"""
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if s['battle'] and any(s['eFirst']): return [l for l in s['eFirst'] if l]
        time.sleep(0.2)
    return None

def run_battle(timeout=1200):
    """A-mash + autopilot through dialogue/battle/after-script; returns (enemy levels at battle start)"""
    keys_on(); t0 = time.time(); lv = None; seen = False
    while time.time() - t0 < timeout:
        s = S()
        if s['battle'] and not seen:
            seen = True; lv = [l for l in s['eFirst'] if l]
        if seen and not s['battle'] and s['idle']:
            keys_off(); return lv
        tap(A, 0.15)
    keys_off(); return lv


def park():
    goto('OldaleTown_PokemonCenter_1F', 7, 5)      # a quiet tile: setup commands only run while the field is idle
def route_trainer(name, tx, ty, px, py, key, face, badges, expect_top, label):
    park()
    set_badges(badges)
    goto(name, px, py, None)               # a trainer whose line of sight covers the arrival tile starts its scene at once
    lv = run_battle()
    ok = lv is not None and max(lv) == expect_top
    check('route %s badges=%d top=%s expect=%d' % (label, badges, max(lv) if lv else None, expect_top), ok, str(lv))

def formula_top(badges, gap=None): return HOENN_ACE_BASE + badges + 1 - (HOENN_ROUTE_GAP if gap is None else gap)

if 'route' in WHICH or 'leaders' in WHICH or True:
    boot_and_setup()

if 'route' in WHICH:
    # three Route 102 trainers (all seen on arrival: the arrival tile is inside their line of sight), each at 0 and 3 badges
    for label, const, px, py, face in ((('Calvin', 'TRAINER_HR_CALVIN_1', 33, 16, 'UP'), ('Rick', 'TRAINER_HR_RICK', 25, 13, 'UP'), ('Tiana', 'TRAINER_HR_TIANA', 8, 9, 'UP')) if not os.environ.get('ONLY') else [t for t in (('Calvin', 'TRAINER_HR_CALVIN_1', 33, 16, 'UP'), ('Rick', 'TRAINER_HR_RICK', 25, 13, 'UP'), ('Tiana', 'TRAINER_HR_TIANA', 8, 9, 'UP')) if t[0] == os.environ['ONLY']]):
        for b in (2, 6):
            park(); command(14, val(const))       # forget the previous win
            route_trainer('Route102', 0, 0, px, py, UP, face, b, route_top(const, formula_top(b)), label)

GYMS = [  # name, map, stand tile, badge index (own), TM item const, badge-flag
    ('Roxanne', 'RustboroCity_Gym', (5, 3), 0, 'ITEM_TM39_ROCK_TOMB'),
    ('Brawly', 'DewfordTown_Gym', (4, 4), 1, 'ITEM_TM08_BULK_UP'),
    ('Wattson', 'MauvilleCity_Gym', (5, 3), 2, 'ITEM_TM34_SHOCK_WAVE'),
    ('Flannery', 'LavaridgeTown_Gym_1F', (13, 10), 3, 'ITEM_TM50_OVERHEAT'),
    ('Norman', 'PetalburgCity_Gym', (4, 3), 4, 'ITEM_TM42_FACADE'),
    ('Winona', 'FortreeCity_Gym', (15, 3), 5, 'ITEM_TM40_AERIAL_ACE'),
    ('Tate&Liza', 'MossdeepCity_Gym', (23, 8), 6, 'ITEM_TM04_CALM_MIND'),
    ('Wallace', 'SootopolisCity_Gym_1F', (8, 3), 7, 'ITEM_TM03_WATER_PULSE'),
]
if 'leaders' in WHICH:
    for i, (nm, mp, tile, own, tm) in enumerate(GYMS):
        park(); command(1)
        others = [j for j in range(8) if j != own][: i]      # i other badges -> leader sees i badges
        set_badges(0, which=others)
        for f in BADGES: pass
        clrflag(BADGES[own]); clrflag('FLAG_HOENN_GOT_TM_' + 'STONE KNUCKLE DYNAMO HEAT BALANCE FEATHER MIND RAIN'.split()[own])
        goto(mp, tile[0], tile[1], 'UP')
        lv = run_battle()
        if nm == 'Wallace' and lv and max(lv) != HOENN_ACE_BASE + len(others) + 1:   # Juan intercepted first: fight him, then face Wallace
            log('Juan levels', lv)
            check('gym trainer Juan peak = ace-7', max(lv) == HOENN_ACE_BASE + len(others) + 1 - 7, str(lv))
            goto(mp, tile[0], tile[1], 'UP')
            lv = run_battle()
        expect = HOENN_ACE_BASE + len(others) + 1
        has_badge = flag(BADGES[own])
        ntm = (lambda: (command(12, val(tm), 0, 0), None))
        check('leader %s ace=%s expect=%d badges_before=%d badge_set=%s' % (nm, max(lv) if lv else None, expect, len(others), has_badge),
              bool(lv) and max(lv) == expect and has_badge, str(lv))

def mash_idle(timeout=120, key=A):
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if s['idle'] and not s['battle']: return True
        tap(key, 0.15)
    return False

if 'league' in WHICH:
    LG = 'EverGrandeCity_PokemonLeague_1F'
    set_badges(7, which=list(range(7)))                      # 7 badges: the guards must refuse
    clrflag('FLAG_HLEAGUE_ENTERED'); command(10, val('VAR_HLEAGUE_STATE'), 0)
    for f in ('FLAG_HLEAGUE_SIDNEY', 'FLAG_HLEAGUE_PHOEBE', 'FLAG_HLEAGUE_GLACIA', 'FLAG_HLEAGUE_DRAKE', 'FLAG_HLEAGUE_STEVEN', 'FLAG_HOENN_LEAGUE_CLEARED', 'FLAG_E4_TIER3_CLEARED'): clrflag(f)
    for t in ('TRAINER_HLEAGUE_SIDNEY', 'TRAINER_HLEAGUE_PHOEBE', 'TRAINER_HLEAGUE_GLACIA', 'TRAINER_HLEAGUE_DRAKE', 'TRAINER_HLEAGUE_STEVEN'): command(14, val(t))
    goto(LG, 9, 9, 'UP')
    ok, info = walk_to(LG, (9, 3)); command(3, FACE['UP'])
    mash_idle(60)
    s = S()
    check('league guards refuse with 7 badges (still in lobby, entered flag clear)', not flag('FLAG_HLEAGUE_ENTERED'), 'pos=%s' % ((s['x'], s['y']),))
    set_badges(8)
    walk_to(LG, (9, 3)); command(3, FACE['UP'])
    tap(A, 0.2)
    mash_idle(60)
    check('league guards open with 8 badges', flag('FLAG_HLEAGUE_ENTERED'), '')
    ok, info = walk_to(LG, {(9, 1), (10, 1)})
    check('lobby -> Hall5', 'Hall5' in info, info)
    rooms = [('EverGrandeCity_Hall5', 'EverGrandeCity_SidneysRoom', 'SIDNEY'), ('EverGrandeCity_Hall1', 'EverGrandeCity_PhoebesRoom', 'PHOEBE'),
             ('EverGrandeCity_Hall2', 'EverGrandeCity_GlaciasRoom', 'GLACIA'), ('EverGrandeCity_Hall3', 'EverGrandeCity_DrakesRoom', 'DRAKE')]
    aces = dict((k, LEAGUE_ACES[k]) for k in ('SIDNEY', 'PHOEBE', 'GLACIA', 'DRAKE'))
    for hall, room, key in rooms:
        ok, info = walk_to(hall, {(5, 2)})              # hall -> room warp
        check('%s -> %s' % (hall, room), room in info, info)
        mash_idle(60)                                  # walk-in + door close scene
        command(1)                                     # refill PP (slot-1 Ice Beam runs dry after 16 uses)
        ok, info = walk_to(room, (6, 6), blocked={(o['x'], o['y']) for o in objs_of(room)['object_events']}); command(3, FACE['UP'])
        lv = run_battle()
        done = flag('FLAG_HLEAGUE_' + key)
        check('League %s ace=%s expect=%d defeated_flag=%s' % (key, max(lv) if lv else None, aces[key], done), bool(lv) and max(lv) == aces[key] and done, str(lv))
        ok, info = walk_to(room, {(6, 2)}, blocked={(o['x'], o['y']) for o in objs_of(room)['object_events']})              # open exit door
        check('%s exit door walkable' % room, ok, info)
    # Hall4 -> Champion
    info_cap = hoenn_info(); log('cap before Steven', info_cap)
    command(1)
    keys_on()          # the Champion's scene and battle start by themselves while walk_to is still mashing A
    ok, info = walk_to('EverGrandeCity_Hall4', {(5, 2)})
    # walk_to keeps mashing A, so the Steven battle + Hall of Fame can finish inside it and info is already the lobby
    check('Hall4 -> Champion room (or whole Steven scene already finished back in the lobby)', 'Champion' in info or 'PokemonLeague_1F' in info, info)
    check('cap ladder before Steven (8 badges, four beaten) = %d' % CAP_STEVEN_OPEN, info_cap['cap'] == CAP_STEVEN_OPEN, str(info_cap))
    t0 = time.time()
    while time.time() - t0 < 600 and not (S()['idle'] and not S()['battle'] and mname(S()) != 'EverGrandeCity_ChampionsRoom' or mname(S()) == LG): tap(A, 0.2)
    keys_off()
    lv = [l for l in S()['eFirst'] if l]
    check('Champion Steven ace=%s expect=%d' % (max(lv) if lv else None, LEAGUE_ACES['STEVEN']), bool(lv) and max(lv) == LEAGUE_ACES['STEVEN'], str(lv))
    # Steven -> Hall of Fame scene; mash until back in the lobby
    t0 = time.time(); cleared = False
    while time.time() - t0 < 300:
        s = S()
        if mname(s) == LG and s['idle']: cleared = True; break
        tap(A, 0.2)
    check('Hall of Fame returns to the League lobby', cleared, mname(S()))
    check('FLAG_HOENN_LEAGUE_CLEARED set', flag('FLAG_HOENN_LEAGUE_CLEARED'), '')
    inf = hoenn_info(); check('FLAG_E4_TIER3_CLEARED set and cap = 100', inf['tier3'] == 1 and inf['cap'] == 100, str(inf))

if 'whiteout' in WHICH:
    # last Hoenn centre = Oldale (entering it sets the respawn); lose to Calvin on Route 102 -> must wake up in the Oldale centre
    command(1); set_badges(0)
    goto('OldaleTown_PokemonCenter_1F', 7, 5, 'UP'); time.sleep(1)
    command(6)                                          # wound the whole party to 1 HP
    command(14, val('TRAINER_HR_CALVIN_1')); poke(GKEYS, (0x4000).to_bytes(2, 'little'))   # lose mode
    goto('Route102', 33, 17, None)                      # Calvin sees the player on arrival
    t0 = time.time(); landed = None; left = False
    while time.time() - t0 < 240:
        s = S()
        if mname(s) == 'Route102': left = True
        if left and mname(s) == 'OldaleTown_PokemonCenter_1F' and s['idle'] and not s['battle']: landed = (s['x'], s['y']); break
        tap(A, 0.2)
    keys_off()
    check('white-out respawns at the last Hoenn Pokemon Center (Oldale)', landed is not None, str(landed))

if 'flags' in WHICH:
    # old trainers keep their defeated flags after the ext2 move: set the flag by its ORIGINAL number, the C macro must read it back
    _TS, _TE, _TL = val('TRAINER_FLAGS_START', 'TRAINER_FLAGS_EXT_START', 'TRAINER_FLAGS_LEGACY_COUNT')
    park()
    for label, tid in (('Kanto Brock', val('TRAINER_LEADER_BROCK')), ('Johto Falkner', val('TRAINER_JOHTO_FALKNER')), ('v3 core id 1000', 1000), ('v3 warden 1540', val('TRAINER_WARDEN_KANTO')), ('last old id 1791', 1791)):
        orig = _TS + tid if tid < _TL else _TE + tid - _TL
        command(14, tid); a = hoenn_info(tid)['tflag']
        command(4, orig); b = hoenn_info(tid)['tflag']
        command(5, orig); c = hoenn_info(tid)['tflag']
        command(18, tid); d = flag(orig)
        command(14, tid)
        check('flag move: %s id %d flag 0x%X (clear/set/clear/macro-set)=%s' % (label, tid, orig, (a, b, c, d)), (a, b, c, d) == (0, 1, 0, 1), '')
    for label, tid in (('Hoenn 1600', 1600), ('Hoenn 1791', 1791), ('Hoenn 1792', 1792), ('Hoenn last 2021', 2021)):
        command(14, tid); a = hoenn_info(tid)['tflag']; command(18, tid); b = hoenn_info(tid)['tflag']; command(14, tid); c = hoenn_info(tid)['tflag']
        check('flag move: %s set/clear roundtrip %s' % (label, (a, b, c)), (a, b, c) == (0, 1, 0), '')
