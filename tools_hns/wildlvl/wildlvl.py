"""WILD LEVELS acceptance: intro toggle (default AS IS, flips, persists in the save), per-region scaling against an INDEPENDENT
implementation of the spec, full 446-header scan, and real StandardWildEncounter battles with screenshots.
Usage: python3 wildlvl.py   (needs ./make_clone.sh first)   Results: scratchpad/wildlvl/results_main.json"""
import sys, os, json, glob, math, time, subprocess, re
from wl import *
from ht import check, goto, settle, wait_idle, RES
import atexit; atexit.register(jt.stop)
PORT = int(os.environ.get('PORT', '2352'))
WILD_BIT = 1 << 0; SCALED_BIT = 1 << 14
VAR_SETTINGS = int(subprocess.run(['arm-none-eabi-gcc', '-E', '-P', '-x', 'c', '-'], input='#include "constants/vars.h"\nVAR_0x408E\n', capture_output=True, text=True, cwd=CL, env=dict(os.environ, CPATH=CL + '/include')).stdout.split()[-1], 0)
NM = subprocess.run(['arm-none-eabi-nm', CL + '/pokefirered_modern.elf'], capture_output=True, text=True).stdout
def nsym(n): return int(re.search(r'^([0-9a-f]+) . %s$' % n, NM, re.M).group(1), 16)
TASKS, PAGE, TOG = nsym('gTasks'), nsym('sRandoPage'), nsym('sRandoToggles')
F_YN, F_TOG = nsym('Task_OakSpeechLegacy_HandleRandomizerYesNoInput') | 1, nsym('Task_OakSpeechLegacy_HandleRandomizerToggleInput') | 1
ROW_WILDLVL = 12
def active_funcs():
    raw = peek(TASKS, 16 * 40)
    return {u(raw, i * 40, 4) for i in range(16) if raw[i * 40 + 4]}
def page(): return peek(PAGE, 1)[0]
def tog(i): return peek(TOG + i, 1)[0]
def wait_page(p, t=10):
    t0 = time.time()
    while time.time() - t0 < t:
        if page() == p and F_TOG in active_funcs(): return True
        time.sleep(0.1)
    return False

def intro(choice, scaled=False, tag=''):
    """Fresh game -> overworld. choice: 'no' | 'yes'. scaled: flip WILD LEVELS to SCALED on the last toggles page (with flip/flip-back checks)."""
    base = H + '/base.sav'
    if os.path.exists(base): os.remove(base)
    jt.start(PORT); time.sleep(3)
    t0 = time.time(); handled = False; n = 0; visited = False
    while time.time() - t0 < 400:
        if S()['magic'] == 0x4A545354: break
        fs = active_funcs()
        if F_YN in fs and not handled:
            if choice == 'yes' and scaled: snap('journey_options_question')
            time.sleep(0.8)
            if choice == 'yes': tap(DOWN, 0.4)
            tap(A, 0.5)
            if choice == 'yes':
                handled = True
                assert wait_page(0), 'toggle page 1 did not open'
            continue
        if F_TOG in fs:
            visited = True; p = page(); rows = [3, 2, 1, 4, 3][p]
            if p == 0:
                if scaled: snap('journey_options_page1')
                check('intro%s: WILD LEVELS defaults to AS IS (toggle row off before any input)' % tag, tog(ROW_WILDLVL) == 0, 'toggle=%d' % tog(ROW_WILDLVL))
            if p == 4:
                snap('randomizer_wildlevels_as_is' if not scaled else 'randomizer_wildlevels_as_is_before_flip')
                for _ in range(2): tap(DOWN, 0.25)
                if scaled:
                    tap(A, 0.3); a = tog(ROW_WILDLVL)
                    tap(A, 0.3); b = tog(ROW_WILDLVL)
                    tap(A, 0.3); c = tog(ROW_WILDLVL)
                    check('intro%s: A flips WILD LEVELS AS IS -> SCALED -> AS IS -> SCALED' % tag, (a, b, c) == (1, 0, 1), (a, b, c))
                    tap(LEFT, 0.3); d = tog(ROW_WILDLVL); tap(RIGHT, 0.3); e = tog(ROW_WILDLVL)
                    check('intro%s: LEFT/RIGHT flip WILD LEVELS too' % tag, (d, e) == (0, 1), (d, e))
                    snap('randomizer_wildlevels_scaled')
                tap(DOWN, 0.25); tap(A, 0.6)    # START!
                handled = True
            else:
                for _ in range(rows): tap(DOWN, 0.2)
                tap(A, 0.4)
                assert wait_page(p + 1), 'page %d did not advance' % (p + 1)
            continue
        tap(A, 0.12)
    if choice == 'yes': assert visited, 'never reached the toggle pages (YES not chosen)'
    s = settle(); return s
def var_settings():
    command(11, 0, VAR_SETTINGS); return S()['res'][1]

# ---- independent spec (NOT read from the game source) ---------------------------------------------------------------
def rhu(x): return int(math.floor(x + 0.5))
MAPS = {}
for f in glob.glob(CL + '/data/maps/*/map.json'):
    j = json.load(open(f)); MAPS[os.path.basename(os.path.dirname(f))] = j['id']
G = json.load(open(CL + '/data/maps/map_groups.json'))
def group_of(folder):
    for g in G['group_order']:
        if folder in G[g]: return g
def region_bonus(mid, group):
    if group in ('gMapGroup_JohtoHnS', 'gMapGroup_JohtoHnSInterior', 'gMapGroup_JohtoHnSInterior2', 'gMapGroup_JohtoSafari'): return 'johto'
    if group in ('gMapGroup_Hoenn', 'gMapGroup_HoennInterior1', 'gMapGroup_HoennInterior2', 'gMapGroup_HoennInterior3'): return 'hoenn'
    if re.match(r'MAP_(FOUR|FIVE|SIX|SEVEN)_ISLAND', mid):
        late = (mid.startswith('MAP_FIVE_ISLAND_LOST_CAVE') or mid == 'MAP_SIX_ISLAND_ALTERING_CAVE' or mid == 'MAP_SEVEN_ISLAND_SEVAULT_CANYON'
                or (mid.startswith('MAP_SEVEN_ISLAND_TANOBY_RUINS_') and mid.endswith('_CHAMBER'))
                or mid in ('MAP_FOUR_ISLAND_ICEFALL_CAVE_B1F', 'MAP_FOUR_ISLAND_ICEFALL_CAVE_BACK'))
        return 'sevii14' if late else 'sevii11'
    return 'same'
def expect(kind, lv):
    if kind == 'johto': return min(84, rhu(52 + 0.52 * lv))
    if kind == 'hoenn': return min(94, rhu(70 + 0.5 * lv))
    if kind == 'sevii11': return max(56, lv + 11)
    if kind == 'sevii14': return max(56, lv + 14)
    return lv
def kind_of_folder(folder): return region_bonus(MAPS[folder], group_of(folder))

# ---- encounter suite ------------------------------------------------------------------------------------------------
WJ = json.load(open(CL + '/src/data/wild_encounters.json'))['wild_encounter_groups'][0]['encounters']
ID2F = {v: k for k, v in MAPS.items()}
def slot_range(mid):
    """a land (else water/rock/fish) slot with the widest table range for this map, from the JSON"""
    for e in WJ:
        if e['map'] == mid:
            for k in ('land_mons', 'water_mons', 'rock_smash_mons', 'fishing_mons'):
                if k in e:
                    m = e[k]['mons']; w = max(m, key=lambda x: abs(x['max_level'] - x['min_level']))
                    return min(w['min_level'], w['max_level']), max(w['min_level'], w['max_level']), k
def roll_test(mid, scaled, label):
    folder = ID2F[mid]; lo, hi, k = slot_range(mid)
    g_, n_ = mapid(folder); goto(folder, 5, 5); settle()
    s_ = S(); assert mapname(s_['group'], s_['num']) == folder, 'map script moved the player: %s' % mapname(s_['group'], s_['num'])
    command(71, lo, hi, 400); r = S()['res']
    kind = kind_of_folder(folder)
    elo, ehi = (expect(kind, lo), expect(kind, hi)) if scaled else (lo, hi)
    check('%s %s %s: table %d-%d -> %d-%d' % ('SCALED' if scaled else 'AS IS', label, mid, lo, hi, elo, ehi), (r[0], r[1]) == (elo, ehi), 'observed %d-%d (%s, mapsec %d)' % (r[0], r[1], kind, r[2]))
TESTS = [('Johto', 'MAP_ROUTE29'), ('Johto Mt. Silver', 'MAP_MT_SILVER_2F'), ('Johto', 'MAP_ROUTE46'), ('Hoenn', 'MAP_ROUTE101'), ('Hoenn', 'MAP_ROUTE120'), ('Hoenn', 'MAP_HOENN_VICTORY_ROAD_1F'),
         ('Four Island Icefall entrance +11', 'MAP_FOUR_ISLAND_ICEFALL_CAVE_ENTRANCE'), ('Four Island Icefall B1F +14', 'MAP_FOUR_ISLAND_ICEFALL_CAVE_B1F'),
         ('Six Island Altering Cave +14', 'MAP_SIX_ISLAND_ALTERING_CAVE'), ('Six Island Pattern Bush +11', 'MAP_SIX_ISLAND_PATTERN_BUSH'),
         ('Seven Island Sevault +14', 'MAP_SEVEN_ISLAND_SEVAULT_CANYON'), ('Seven Island Tanoby ruins +11', 'MAP_SEVEN_ISLAND_TANOBY_RUINS'),
         ('One Island (never)', 'MAP_ONE_ISLAND_KINDLE_ROAD'), ('Two Island (never)', 'MAP_TWO_ISLAND_CAPE_BRINK'), ('Three Island (never)', 'MAP_THREE_ISLAND_BOND_BRIDGE'),
         ('Kanto', 'MAP_ROUTE1'), ('Kanto cave', 'MAP_CERULEAN_CAVE_1F'), ('Kanto Mt. Ember', 'MAP_MT_EMBER_EXTERIOR')]
def suite(scaled):
    for label, mid in TESTS: roll_test(mid, scaled, label)

def scan_all():
    rows = []; i = 0
    while True:
        command(70, i); r = S()['res']
        if not r[7]: break
        rows.append(r[:7]); i += 1
    return rows
def full_scan(scaled):
    """every wild header through the real ChooseWildMonLevel vs the independent formula; returns observed ranges per region"""
    command(10, VAR_SETTINGS, (var_settings() | SCALED_BIT) if scaled else (var_settings() & ~SCALED_BIT))
    rows = scan_all(); bad = []; rng = {}
    for g_, n_, sec, amin, amax, smin, smax in rows:
        if amax == 0: continue   # map header with no tables at all (e.g. a Shoal Cave tide room)
        folder = mapname(g_, n_); mid = MAPS[folder]; kind = kind_of_folder(folder)
        em, eM = (expect(kind, amin), expect(kind, amax)) if scaled else (amin, amax)
        if (smin, smax) != (em, eM): bad.append((mid, amin, amax, smin, smax, em, eM))
        r = rng.setdefault(kind, [999, 0, None, None]); r[0] = min(r[0], smin); r[1] = max(r[1], smax)
        if smax == r[1]: r[3] = mid
        if smin == r[0]: r[2] = mid
    per = {}
    for g_, n_, sec, amin, amax, smin, smax in rows:
        if amax: per[MAPS[mapname(g_, n_)]] = (amin, amax, smin, smax)
    json.dump(per, open(H + '/per_map_%s.json' % ('scaled' if scaled else 'asis'), 'w'), indent=0)
    check('%s: all %d wild headers match the spec formula exactly' % ('SCALED' if scaled else 'AS IS', len(rows)), not bad and len(rows) > 300, 'headers=%d mismatches=%s' % (len(rows), bad[:5]))
    return rng

def battle_shot(mid, name, scaled_kind):
    """real StandardWildEncounter on the map; screenshot the battle with the enemy level box"""
    folder = ID2F[mid]; goto(folder, 5, 5)
    command(1)  # Setup party (strong team, battle scene off)
    jt.autopilot(False)
    command(73, 1, 0, 0); r = S()['res']
    assert r[1] == 1, 'no encounter started'
    t0 = time.time()
    while time.time() - t0 < 60:
        s = S()
        if s['battle'] and s['eSp'][0] and s['eLv'][0]:
            time.sleep(4.0); s = S(); break
        time.sleep(0.3)
    lv = s['eLv'][0]
    # advance the intro text one A at a time until the enemy level box is on screen, then screenshot BEFORE anything attacks
    from PIL import Image
    for _ in range(8):
        p = snap(name); im = Image.open(p).convert('RGB').crop((20, 30, 220, 90))
        dark = sum(1 for px in im.getdata() if max(px) < 90)
        if dark > 250: break
        tap(A, 0.2); time.sleep(0.8)
    else:
        raise AssertionError('enemy level box never appeared')
    return lv

if __name__ == '__main__' and sys.argv[1:] == ['asis']:
    intro('yes', scaled=False, tag=' (defaults)'); v = var_settings()
    check('YES + defaults: WILD set, SCALED bit clear (AS IS)', (v & WILD_BIT) and not (v & SCALED_BIT), hex(v))
    suite(False); full_scan(False); jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]; log('TOTAL(asis) checks %d, failed %d %s' % (len(RES), len(bad), bad)); sys.exit(1 if bad else 0)
if __name__ == '__main__' and sys.argv[1:] == ['battles']:
    # quick re-shoot of the two battle screenshots from the saved SCALED game (base.sav left by a full run)
    PORT = int(os.environ.get('PORT', '2352')); jt.start(PORT); boot(); v2 = var_settings()
    assert v2 & SCALED_BIT, hex(v2)
    for mid, nm, lo, hi in (('MAP_ROUTE29', 'scaled_battle_johto_route29', 53, 62), ('MAP_ROUTE120', 'scaled_battle_hoenn_route120', 70, 94)):
        lv = battle_shot(mid, nm, None); check('real battle %s level %d in %d-%d' % (mid, lv, lo, hi), lo <= lv <= hi, lv)
    jt.stop(); sys.exit(0)
if __name__ == '__main__':
    # --- run C: NO to the randomizer -> settings 0, AS IS
    intro('no'); v = var_settings()
    check('NO to randomizer: settings var == 0 (AS IS)', v == 0, hex(v)); jt.stop()
    # --- run A: YES, every default -> AS IS
    intro('yes', scaled=False, tag=' (defaults)'); v = var_settings()
    check('YES + defaults: WILD set, SCALED bit clear (AS IS)', (v & WILD_BIT) and not (v & SCALED_BIT), hex(v))
    suite(False); full_scan(False); jt.stop()
    # --- run B: YES, WILD LEVELS -> SCALED
    intro('yes', scaled=True, tag=' (scaled)'); v = var_settings()
    check('YES + SCALED: settings var has the SCALED bit and WILD', (v & SCALED_BIT) and (v & WILD_BIT), hex(v))
    command(9); time.sleep(3)
    subprocess.run(['cp', H + '/test_%d.sav' % PORT, H + '/base.sav'], check=True); jt.stop()
    jt.start(PORT); boot(); v2 = var_settings()
    check('SCALED persists across save + reload', v2 == v, '%s -> %s' % (hex(v), hex(v2)))
    suite(True); rng = full_scan(True)
    log('OBSERVED SCALED RANGES (min, max, min-map, max-map):', json.dumps(rng))
    command(10, VAR_SETTINGS, v2)   # restore the saved scaled setting for the battles
    lj = battle_shot('MAP_ROUTE29', 'scaled_battle_johto_route29', 'johto'); log('Johto battle enemy level', lj)
    check('real Johto battle (Route 29) level is a scaled value', 53 <= lj <= 62, lj)
    lh = battle_shot('MAP_ROUTE120', 'scaled_battle_hoenn_route120', 'hoenn'); log('Hoenn battle enemy level', lh)
    check('real Hoenn battle (Route 120) level is a scaled value', 70 <= lh <= 94, lh)
    bad = [k for k, v in RES.items() if not v['ok']]
    log('TOTAL checks %d, failed %d %s' % (len(RES), len(bad), bad)); jt.stop(); sys.exit(1 if bad else 0)
