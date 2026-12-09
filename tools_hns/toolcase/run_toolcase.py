"""TOOL CASE acceptance run (mGBA GDB harness, test clone built by make_clone.sh).
Usage: PORT=2392 python3 run_toolcase.py [section ...]    sections: migrate fresh menu actions badges
Evidence -> scratchpad/toolcase/{jt.log,results_main.json}, screenshots -> <worktree>/screens_toolcase/"""
import atexit, re
from ht import *
import jt
atexit.register(jt.stop)
PORT = int(os.environ.get('PORT', '2392'))
SHOTS = os.environ.get('SHOTS', '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-toolcase/screens_toolcase')
os.makedirs(SHOTS, exist_ok=True)
TOOLS = ['ITEM_LANTERN', 'ITEM_MACHETE', 'ITEM_FLY_WHISTLE', 'ITEM_PUSH_BRACE', 'ITEM_RAFT', 'ITEM_PICKAXE', 'ITEM_ASCENDER']
NAMES = ['LANTERN', 'MACHETE', 'FLY WHISTLE', 'PUSH BRACE', 'RAFT', 'PICKAXE', 'ASCENDER']
MOVES = ['FLASH', 'CUT', 'FLY', 'STRENGTH', 'SURF', 'ROCK SMASH', 'WATERFALL']
HMFLAGS = ['FLAG_GOT_HM05', 'FLAG_GOT_HM01', 'FLAG_GOT_HM02', 'FLAG_GOT_HM04', 'FLAG_GOT_HM03', 'FLAG_GOT_HM06', 'FLAG_HIDE_FOUR_ISLAND_ICEFALL_CAVE_1F_HM07']
CASE = 'ITEM_TOOL_CASE'

def count(item):
    poke(GJT + 112, (val(item) if isinstance(item, str) else item).to_bytes(2, 'little')); time.sleep(0.4); return S()['item']
def give(item, n=1): command(12, val(item), n, 1)
def take(item, n=1): command(12, val(item), n, 0)
def slots(): command(101); r = S()['res']; return dict(free=r[0], used=r[1], reg=r[2])
def var_set(n, v): command(10, val(n) if isinstance(n, str) else n, v)
def badges(n):
    for i in range(1, 9): (setflag if i <= n else clrflag)('FLAG_BADGE0%d_GET' % i)
def hm_flags(on=True, only=None):
    for i, f in enumerate(HMFLAGS):
        if only is None or i in only: (setflag if on else clrflag)(f)
def field_running(n=3, timeout=90):
    t0 = time.time(); k = 0
    while time.time() - t0 < timeout:
        t1 = S()['tick']; time.sleep(0.4); s = S()
        if s['tick'] != t1 and s['idle'] and not s['battle'] and s['magic'] == 0x4A545354:
            k += 1
            if k >= n: return True
        else:
            k = 0; tap(B, 0.3)
    raise RuntimeError('field did not come back')
def fillers(n):
    import json
    d = json.load(open(WT + '/src/data/items.json'))
    ks = [i['itemId'] for i in d['items'] if i['pocket'] == 'POCKET_KEY_ITEMS' and i['itemId'] not in TOOLS + [CASE, 'ITEM_CERULEAN_KEY']]
    return ks[:n]
def texts_until_idle(timeout=60, shot_path=None, shot_at=None):
    """tap A until the script ends; return the distinct message texts seen"""
    seen = []; t0 = time.time(); idle_n = 0; shot_done = False
    while time.time() - t0 < timeout:
        s = S()
        t = sv4()
        if t and t not in seen: seen.append(t)
        if shot_path and not shot_done and shot_at and shot_at in t:
            time.sleep(0.6); shot(shot_path); shot_done = True
        if s['idle'] and not s['battle']:
            idle_n += 1
            if idle_n >= 4: break
            time.sleep(0.2); continue
        idle_n = 0
        tap(A, 0.12)
    return seen

def open_case_menu(pocket_shot=None, menu_shot=None):
    """bag (key items pocket) -> first item (the TOOL CASE is item 0) -> USE -> field + tool list"""
    command(80, 1); time.sleep(2.5)
    if pocket_shot: shot(pocket_shot)
    tap(A, 0.9); tap(A, 1.0)               # context menu -> USE
    time.sleep(3.5)
    if menu_shot: shot(menu_shot)
def pick(idx_in_list):
    for _ in range(idx_in_list): tap(DOWN, 0.3)
    tap(A, 0.6)
def only_case_in_bag():
    command(86); give(CASE)

def mname(s): return mapname(s['group'], s['num'])
def stand_next_to(mapn, ox, oy, passable_only=True):
    """warp near the object, read the live grid, return a (stand_x, stand_y, face) next to (ox, oy) or None"""
    g_, n_ = mapid(mapn)
    goto(mapn, ox, oy + 1 if False else oy, None) if False else None
    return None

def boot_fresh(keep=False):
    jt.start(PORT, keep=keep); boot(); command(1)

# ---------------------------------------------------------------- migration
def old_fill(ids):
    for i in range(30): command(108, i, 0, 0)
    for i, it in enumerate(ids): command(108, i, val(it) if isinstance(it, str) else it, 1)
def section_migrate():
    sl = slots(); command(101)
    check('boot_from_base_sav_old_array_empty', S()['res'][3] == 0, 'ext used=%d old=%d' % (sl['used'], S()['res'][3]))
    # 1. old-format save: all 30 old slots full (23 key items + the 7 tools), HM flags set, new pocket empty
    command(86)
    fl = fillers(23)
    old_fill(fl + TOOLS)
    hm_flags(True)
    sl = slots(); check('migrate_pre_old_array_full_new_pocket_empty', sl['used'] == 0 and sl['free'] == 80 and
                        all(True for _ in [0]), str(sl))
    command(101); check('migrate_pre_old_slots_30', S()['res'][3] == 30, str(S()['res'][:4]))
    command(9); time.sleep(3)
    jt.stop(); time.sleep(2)
    jt.start(PORT, keep=True); boot()                 # real Continue
    check('continue_old_array_zeroed', slots()['reg'] == 0 and (command(101) or S()['res'][3]) == 0, str(S()['res'][:4]))
    check('continue_tool_case_present', count(CASE) == 1, '')
    check('continue_seven_tools_gone', all(count(t) == 0 for t in TOOLS), str([count(t) for t in TOOLS]))
    check('continue_every_old_item_present_in_new_pocket', all(count(it) == 1 for it in fl), '')
    sl = slots(); check('continue_slot_count_23_items_plus_case', sl['used'] == 24 and sl['free'] == 56, str(sl))
    check('continue_item_order_kept', all((command(109, i) or S()['res'][0]) == val(fl[i]) for i in range(23)), '')
    check('continue_quantities_decode_to_1', all((command(109, i) or S()['res'][1]) == 1 for i in range(24)), '')
    command(100); sl2 = slots(); check('continue_migration_idempotent', sl2 == sl and count(CASE) == 1, str(sl2))
    # survives another save -> reload round trip
    command(9); time.sleep(3)
    jt.stop(); time.sleep(2)
    jt.start(PORT, keep=True); boot()
    sl3 = slots(); check('roundtrip_reload_same_contents', sl3['used'] == 24 and all(count(it) == 1 for it in fl) and count(CASE) == 1, str(sl3))
    check('roundtrip_old_array_still_empty', (command(101) or S()['res'][3]) == 0, '')
    # 2. duplicate in old + new: skipped, not doubled
    command(86); give('ITEM_RED_SCALE'); old_fill(['ITEM_RED_SCALE', 'ITEM_CLEAR_BELL']); command(113)
    command(101); r = S()['res']
    check('migrate_duplicate_not_doubled', count('ITEM_RED_SCALE') == 1 and count('ITEM_CLEAR_BELL') == 1 and r[1] == 2 and r[3] == 0, 'used=%d old=%d' % (r[1], r[3]))
    # Celio hands over the key
    var_set('VAR_MAP_SCENE_ONE_ISLAND_POKEMON_CENTER_1F', 6); setflag('FLAG_GOT_JOHTO_TICKET'); clrflag('FLAG_CERULEAN_CAVE_UNSEALED')
    goto('OneIsland_PokemonCenter_1F', 15, 7, 'UP'); command(3, FACE['UP'])
    tap(A, 0.3); seen = texts_until_idle(90)
    check('celio_gives_cerulean_key_after_migration', count('ITEM_CERULEAN_KEY') == 1, 'texts=%r' % seen[:3])
    # registered tool -> registered case
    command(86); give('ITEM_PICKAXE'); command(106, val('ITEM_PICKAXE')); command(100)
    sl = slots(); check('migrate_registered_tool_becomes_case', sl['reg'] == val(CASE) and count('ITEM_PICKAXE') == 0, str(sl))
    # no HM flags: tools stripped, no case granted
    command(86); hm_flags(False); give('ITEM_LANTERN'); give('ITEM_RAFT'); command(100)
    check('migrate_no_hm_no_case_tools_stripped', count(CASE) == 0 and count('ITEM_LANTERN') == 0 and count('ITEM_RAFT') == 0, '')
    setflag(HMFLAGS[1]); command(100); check('migrate_one_hm_flag_grants_case', count(CASE) == 1, '')
    command(100); check('migrate_case_not_duplicated', count(CASE) == 1, '')

def section_pocket():
    from PIL import Image
    keys = fillers(80) + ['ITEM_CERULEAN_KEY']
    real = [k for k in keys if k not in ('ITEM_RANGER_PASS',)]
    command(86); command(101); check('pocket_cleared_empty', S()['res'][1] == 0 and S()['res'][3] == 0, str(S()['res'][:4]))
    # 79 slots filled with real key items (as many distinct ones as exist, rest duplicates direct-written)
    distinct = fillers(80)
    n = 0
    for it in distinct[:60]:
        give(it); n += 1
    for i in range(60, 79): command(110, i, val(distinct[i % 60]))
    check('pocket_79_used', slots()['used'] == 79, str(slots()))
    ok80 = (command(111, val(CASE)) or S()['res'][0]); check('pocket_80th_item_fits', ok80 == 1 and slots()['used'] == 80 and slots()['free'] == 0, str(slots()))
    command(102, val('ITEM_CERULEAN_KEY')); check('pocket_81st_has_no_space', S()['res'][0] == 0, '')
    command(111, val('ITEM_CERULEAN_KEY')); check('pocket_81st_add_refused', S()['res'][0] == 0 and slots()['used'] == 80 and count('ITEM_CERULEAN_KEY') == 0, str(slots()))
    check('pocket_80_all_decode_qty1', all((command(109, i) or S()['res'][1]) == 1 for i in range(80)), '')
    # bag UI scroll through all 80
    command(80, 1); time.sleep(2.5); shot(os.path.join(SHOTS, 'bag_key_pocket_top_of_80.png'))
    for _ in range(40): tap(DOWN, 0.12)
    time.sleep(0.5); shot(os.path.join(SHOTS, 'bag_key_pocket_scrolled_mid.png'))
    for _ in range(45): tap(DOWN, 0.12)
    time.sleep(0.5); shot(os.path.join(SHOTS, 'bag_key_pocket_bottom_of_80.png'))
    for f in ('bag_key_pocket_top_of_80', 'bag_key_pocket_scrolled_mid', 'bag_key_pocket_bottom_of_80'):
        check('shot_not_black_' + f, Image.open(os.path.join(SHOTS, f + '.png')).convert('L').getextrema()[1] > 60, f)
    a, b2, c = [Image.open(os.path.join(SHOTS, f + '.png')).tobytes() for f in ('bag_key_pocket_top_of_80', 'bag_key_pocket_scrolled_mid', 'bag_key_pocket_bottom_of_80')]
    check('bag_list_scrolls_three_distinct_views', a != b2 and b2 != c and a != c, '')
    tap(B, 0.8); field_running()
    # save -> reload keeps all 80
    command(9); time.sleep(3); jt.stop(); time.sleep(2); jt.start(PORT, keep=True); boot()
    check('pocket_80_survive_reload', slots()['used'] == 80, str(slots()))
    # brand-new game state
    command(112); command(1); sl = slots(); command(101)   # NewGameInitData wipes the party: re-run Setup so later sections have one
    check('new_game_key_pocket_empty', S()['res'][1] == 0 and S()['res'][3] == 0 and count(CASE) == 0, str(S()['res'][:4]))

# ---------------------------------------------------------------- fresh game givefieldtool
def run_script(name):
    ptr = sym(name); command(45, ptr & 0xFFFF, ptr >> 16)
def section_fresh():
    command(86); hm_flags(False)
    var_set(0x8005, val('ITEM_LANTERN'))
    ptr = sym('EventScript_GiveFieldTool'); poke(GJT + 16, struct.pack('<HH', ptr & 0xFFFF, ptr >> 16)); poke(GJT + 4, bytes([45]))
    seen = texts_until_idle(60, os.path.join(SHOTS, 'fresh_case_given.png'), 'TOOL CASE')
    log('fresh texts', seen)
    check('fresh_first_tool_gives_case', count(CASE) == 1, 'texts=%r' % seen)
    check('fresh_first_tool_text_order', any('TOOL CASE' in t and 'Obtained' in t.title() or 'put' in t for t in seen) and 'The LANTERN was added to' in ' '.join(seen), repr(seen))
    check('fresh_tool_item_not_in_bag', count('ITEM_LANTERN') == 0, '')
    sl1 = slots()
    var_set(0x8005, val('ITEM_MACHETE'))
    poke(GJT + 16, struct.pack('<HH', ptr & 0xFFFF, ptr >> 16)); poke(GJT + 4, bytes([45]))
    seen2 = texts_until_idle(60, os.path.join(SHOTS, 'fresh_tool_added.png'), 'was added')
    check('fresh_second_tool_adds_to_case', count(CASE) == 1 and 'The MACHETE was added to' in ' '.join(seen2) and not any('Obtained' in t for t in seen2), repr(seen2))
    check('fresh_second_tool_uses_no_slot', slots()['used'] == sl1['used'], '%s -> %s' % (sl1, slots()))
    # full bag except for one slot: the case still fits
    command(86)
    for i in range(79): command(110, i, val('ITEM_RED_SCALE'))
    check('fresh_prep_79_used', slots()['free'] == 1, str(slots()))
    var_set(0x8005, val('ITEM_ASCENDER'))
    poke(GJT + 16, struct.pack('<HH', ptr & 0xFFFF, ptr >> 16)); poke(GJT + 4, bytes([45]))
    seen3 = texts_until_idle(60)
    check('fresh_givefieldtool_with_one_free_slot', count(CASE) == 1 and slots()['free'] == 0 and 'ASCENDER was added' in ' '.join(seen3), repr(seen3))

# ---------------------------------------------------------------- the menu (bag + SELECT), screenshots
def section_menu():
    badges(8); hm_flags(True)
    only_case_in_bag()
    goto('PalletTown', 8, 8)
    open_case_menu(os.path.join(SHOTS, 'bag_tool_case.png'), os.path.join(SHOTS, 'tool_case_menu_all_seven.png'))
    for f in ('bag_tool_case', 'tool_case_menu_all_seven'):
        from PIL import Image
        check('shot_not_black_' + f, Image.open(os.path.join(SHOTS, f + '.png')).convert('L').getextrema()[1] > 60, f)
    tap(B, 0.8); field_running()
    s = S(); check('menu_cancel_with_b_returns_control', s['idle'], 'idle=%s' % s['idle'])
    x0, y0 = s['x'], s['y']; tap(RIGHT, 0.5); tap(RIGHT, 0.5); s = S()
    check('menu_cancel_player_can_walk', (s['x'], s['y']) != (x0, y0), '(%d,%d)->(%d,%d)' % (x0, y0, s['x'], s['y']))
    # fewer tools: list shrinks, CANCEL entry works
    hm_flags(False); hm_flags(True, only=[1, 4])
    open_case_menu(None, os.path.join(SHOTS, 'tool_case_menu_two_tools.png'))
    pick(2)                                  # CANCEL is the 3rd row
    field_running(); check('menu_cancel_row_returns_control', S()['idle'], '')
    # empty case
    hm_flags(False)
    open_case_menu(None, None); time.sleep(0.8); t = sv4(); shot(os.path.join(SHOTS, 'tool_case_empty.png'))
    check('menu_empty_case_message', 'case is empty' in t, repr(t))
    tap(A, 0.6); field_running(); check('menu_empty_case_returns_control', S()['idle'], '')
    # SELECT registration path
    hm_flags(True); command(106, val(CASE)); goto('PalletTown', 8, 8)
    tap(SELECT, 0.5); time.sleep(1.5); shot(os.path.join(SHOTS, 'tool_case_menu_via_select.png'))
    check('menu_select_registered_opens_menu', S()['script'] == 0 and not S()['idle'], str(S()['idle']))
    tap(B, 0.8); field_running(); check('menu_select_cancel_returns_control', S()['idle'], '')

# ---------------------------------------------------------------- the seven actions, no mon knows the move
def mon_knows_none():
    for slot in range(6):
        command(41, slot); r = S()['res']
        if r[4] and any(m in (15, 19, 57, 70, 91, 127, 148) for m in r[:4]): return False
    return True
def facing_tile(s):
    d = {'DOWN': (0, 1), 'UP': (0, -1), 'LEFT': (-1, 0), 'RIGHT': (1, 0)}
    return {1: (0, 1), 2: (0, -1), 3: (-1, 0), 4: (1, 0)}[s['facing']]
def approach(mapn, ox, oy):
    """land next to object (ox, oy) on the live grid, facing it; returns the stand tile"""
    g_, n_ = mapid(mapn)
    s0 = goto(mapn, ox, oy, None)            # onto the object's own tile: only to load the map + read the grid
    gr = grid()
    for d, face in (((0, 1), 'UP'), ((0, -1), 'DOWN'), ((-1, 0), 'RIGHT'), ((1, 0), 'LEFT')):
        sx, sy = ox + d[0], oy + d[1]
        if passable(gr, sx, sy):
            goto(mapn, sx, sy, face); return (sx, sy, face)
    raise RuntimeError('no free neighbour for %s (%d,%d)' % (mapn, ox, oy))
SHORE_MAP = None
def section_actions():
    global SHORE_MAP
    badges(8); hm_flags(True); only_case_in_bag()
    check('actions_no_mon_knows_a_field_move', mon_knows_none(), '')
    for i in range(7):
        command(105, 0, 0, val('MOVE_' + MOVES[i].replace(' ', '_'))); check('hasformove_%s_true' % MOVES[i].lower().replace(' ', '_'), S()['res'][3] == 1, '')
    hm_flags(False, only=[1]); command(105, 0, 0, val('MOVE_CUT')); check('hasformove_cut_false_without_hm_flag', S()['res'][3] == 0, '')
    hm_flags(True); take(CASE); command(105, 0, 0, val('MOVE_CUT')); check('hasformove_cut_false_without_case', S()['res'][3] == 0, '')
    give(CASE)
    # --- CUT via the passive path (face the tree, A): Viridian tree
    clrflag('FLAG_CUT_TREE_44')
    sx, sy, face = approach('ViridianCity', 11, 24)
    tap(A, 0.3); seen = texts_until_idle(60)
    check('cut_passive_tree_cut_by_machete', flag('FLAG_CUT_TREE_44') == 1 and any('MACHETE' in t for t in seen), repr(seen[:3]))
    # --- CUT via the case menu
    clrflag('FLAG_CUT_TREE_45')
    sx, sy, face = approach('ViridianCity', 18, 5)
    open_case_menu(); pick(1)                # list: FLASH CUT ...  -> CUT
    seen = texts_until_idle(60)
    check('cut_via_case_menu', flag('FLAG_CUT_TREE_45') == 1 and any('MACHETE' in t for t in seen), repr(seen[:3]))
    # --- FLASH via the case menu (dark cave)
    goto('RockTunnel_1F', 17, 3); clrflag('FLAG_SYS_FLASH_ACTIVE')
    open_case_menu(); pick(0); seen = texts_until_idle(60)
    check('flash_via_case_menu', flag('FLAG_SYS_FLASH_ACTIVE') == 1 and any('LANTERN' in t for t in seen), repr(seen[:3]))
    # --- STRENGTH via the case menu + passive boulder
    clrflag('FLAG_SYS_USE_STRENGTH'); goto('SeafoamIslands_1F', 22, 13, 'UP')
    open_case_menu(); pick(3); seen = texts_until_idle(60)
    check('strength_via_case_menu', flag('FLAG_SYS_USE_STRENGTH') == 1 and any('PUSH BRACE' in t for t in seen), repr(seen[:3]))
    clrflag('FLAG_SYS_USE_STRENGTH')
    sx, sy, face = approach('SeafoamIslands_1F', 22, 12)
    tap(A, 0.3); seen = texts_until_idle(60)
    check('strength_passive_boulder', flag('FLAG_SYS_USE_STRENGTH') == 1 and any('PUSH BRACE' in t for t in seen), repr(seen[:3]))
    # --- ROCK SMASH via passive + case menu
    clrflag('FLAG_TEMP_1F'); keys_on()
    sx, sy, face = approach('DarkCave_SouthSide', 23, 19)
    tap(A, 0.3); seen = texts_until_idle(90); settle()
    check('rock_smash_passive', flag('FLAG_TEMP_1F') == 1 and any('PICKAXE' in t for t in seen), repr(seen[:3]))
    clrflag('FLAG_TEMP_1E')
    sx, sy, face = approach('DarkCave_SouthSide', 18, 19)
    open_case_menu(); pick(5); seen = texts_until_idle(90); settle()
    check('rock_smash_via_case_menu', flag('FLAG_TEMP_1E') == 1 and any('PICKAXE' in t for t in seen), repr(seen[:3]))
    keys_off()
    # --- SURF (passive: face water, A, Yes) and again via case menu; then WATERFALL via case menu
    r = [0xFFFF]
    for SM, wx0, wy0 in (('Route21_North', 10, 10), ('Route21_South', 10, 10), ('CinnabarIsland', 10, 10), ('Route19', 10, 10), ('Route20', 40, 10), ('FuchsiaCity', 10, 10), ('SaffronCity', 10, 10), ('VermilionCity', 10, 10)):
        goto(SM, wx0, wy0); command(103); r = S()['res']
        if r[0] != 0xFFFF: SHORE_MAP = SM; break
    log('shore', SHORE_MAP if r[0] != 0xFFFF else None, r)
    check('surf_found_shore', r[0] != 0xFFFF, str(r))
    shx, shy = r[0], r[1]
    goto(SHORE_MAP, shx, shy, 'UP')
    tap(A, 0.4); seen = []; t0 = time.time()
    while time.time() - t0 < 40:                      # "The water is deep... Want to use SURF?" -> YES
        t = sv4()
        if t and t not in seen: seen.append(t)
        s = S()
        if s['idle'] and time.time() - t0 > 6: break
        tap(A, 0.3)
    settle(); command(105, 0, 0, 0)
    check('surf_passive_raft', bool(S()['res'][1] & val('PLAYER_AVATAR_FLAG_SURFING') if False else S()['res'][1] & 8) and S()['y'] == shy - 1, 'avatar flags %#x pos (%d,%d) texts=%r' % (S()['res'][1], S()['x'], S()['y'], seen[:3]))
    # off the water and again through the case menu
    goto(SHORE_MAP, shx, shy, 'UP'); command(3, FACE['UP'])
    open_case_menu(); pick(4); seen = texts_until_idle(60); settle(); command(105, 0, 0, 0)
    check('surf_via_case_menu', S()['res'][1] & 8 and S()['y'] == shy - 1, 'flags %#x pos (%d,%d) texts=%r' % (S()['res'][1], S()['x'], S()['y'], seen[:3]))
    # --- WATERFALL: inject a waterfall metatile two tiles north of the surfing player
    s = S(); wx, wy = s['x'], s['y'] - 1
    command(104, wx, wy, 295); command(3, FACE['UP']); time.sleep(0.5)
    command(105, wx, wy, 0); check('waterfall_tile_behavior_injected', S()['res'][2] == 0x13, 'behavior %#x' % S()['res'][2])
    y0 = S()['y']
    open_case_menu(); pick(6); seen = texts_until_idle(90); settle()
    check('waterfall_via_case_menu', S()['y'] < y0 and any('ASCENDER' in t for t in seen), 'y %d -> %d texts=%r' % (y0, S()['y'], seen[:3]))
    # --- FLY via the case menu: the town map opens; cancel returns to the field
    goto('PalletTown', 8, 8)
    open_case_menu(None, None); pick(2); time.sleep(3.5)
    fl = int.from_bytes(peek(sym('gFlyMapOpenedByFieldTool'), 1), 'little')
    shot(os.path.join(SHOTS, 'fly_map_from_case.png'))
    check('fly_via_case_menu_opens_map', fl == 1, 'openedByTool=%d' % fl)
    tap(B, 1.0); field_running(); check('fly_cancel_returns_to_field', S()['idle'] and mname(S()) == 'PalletTown', mname(S()))

# ---------------------------------------------------------------- badge gates
def section_badges():
    hm_flags(True); only_case_in_bag(); goto('PalletTown', 8, 8)
    for i in range(7):
        badges(i)                                         # one short of the badge this move needs
        open_case_menu(); pick(i); time.sleep(0.8)
        t = sv4(); shot(os.path.join(SHOTS, 'badge_needed_%s.png' % MOVES[i].lower().replace(' ', '_'))) if i in (0, 4) else None
        check('badge_gate_%s_blocked_at_%d_badges' % (MOVES[i].lower().replace(' ', '_'), i), 'BADGE' in t and NAMES[i] in t, repr(t))
        tap(A, 0.6); field_running()
        check('badge_gate_%s_control_returns' % MOVES[i].lower().replace(' ', '_'), S()['idle'], '')
    # passive path without the badge: the cut tree refuses
    badges(1); clrflag('FLAG_CUT_TREE_44')
    approach('ViridianCity', 11, 24); tap(A, 0.3); seen = texts_until_idle(60)
    check('badge_gate_cut_passive_refuses', flag('FLAG_CUT_TREE_44') == 0, repr(seen[:3]))

if __name__ == '__main__':
    only = sys.argv[1:] or ['migrate', 'pocket', 'fresh', 'menu', 'actions', 'badges']
    log('== TOOL CASE acceptance =='); boot_fresh()
    for n in only:
        try:
            globals()['section_' + n]()
        except Exception as ex:
            import traceback; traceback.print_exc()
            check(n + '_exception', False, repr(ex)[:300])
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
