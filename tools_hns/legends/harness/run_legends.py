"""Johto legendaries acceptance run (Ho-Oh, Lugia, wings, GS Ball, Kurt, Celebi shrine). Evidence -> jt.log, results.json"""
import sys, time, json, os
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/legends'
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-legends'
sys.path.insert(0, H)
import jt
from jt import *
from consts import val
os.chdir(WT)
RES = {}
def check(name, ok, detail=''):
    RES[name] = {'ok': bool(ok), 'detail': detail}
    log('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
    json.dump(RES, open(H + '/results.json', 'w'), indent=1)
def flag(n):
    command(11, val(n), 0); return S()['res'][0]
def var(n):
    command(11, 0, val(n)); return S()['res'][1]
def setflag(n, on=True): command(4 if on else 5, val(n))
def setvar(n, v): command(10, val(n), v)
def give(item, on=True): command(12, val(item), 1, 1 if on else 0)
def count(item):
    poke(GJT + 112, val(item).to_bytes(2, 'little')); time.sleep(0.4); return S()['item']
def goto(name, x, y, face=None):
    g_, n_ = mapid(name)
    wait_idle(); command(2, g_, n_, x, y)
    t0 = time.time()
    while time.time() - t0 < 40:
        s = S()
        if s['magic'] == 0x4A545354 and s['group'] == g_ and s['num'] == n_ and s['idle'] and (s['x'], s['y']) == (x, y): break
        time.sleep(0.4)
    s = wait_idle()
    if face: command(3, FACE[face])
    time.sleep(0.3); return s
def talk(stop_on_battle=False, timeout=60):
    """Tap A until the script finishes (idle) or a battle starts."""
    tap(A, 0.2); t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if s['battle']: return s
        if s['idle']:
            time.sleep(0.5); s = S()
            if s['idle'] and not s['battle']: return s
        tap(A, 0.15)
    raise RuntimeError('talk timeout %s' % (script_where(),))
def to_battle(timeout=60):
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if s['battle']:
            time.sleep(1.0); return S()
        tap(A, 0.2)
    raise RuntimeError('no battle %s' % (script_where(),))
def win_battle():
    autopilot(True); t0 = time.time()
    while time.time() - t0 < 150:
        s = S()
        if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']: break
        time.sleep(0.5)
    autopilot(False)
    for _ in range(4): tap(B, 0.2)
    wait_idle(timeout=90)
def run_away():
    """Select RUN (bottom right of the fight menu) until the battle ends."""
    t0 = time.time(); time.sleep(4)
    while time.time() - t0 < 90 and S()['battle']:
        tap(DOWN, 0.15); tap(RIGHT, 0.15); tap(A, 0.4); time.sleep(0.6)
    for _ in range(6): tap(B, 0.2)
    return wait_idle(timeout=90)

def legend_case(label, map_, spot, face, item, hide_flag, fought_flag, species, level, obj_xy):
    log('=== %s' % label)
    # 1. no item: hidden
    setflag(fought_flag, False); give(item, False)
    s = goto(map_, *spot, face)
    check(label + '_hidden_without_item', flag(hide_flag) == 1, 'hide flag=%d' % flag(hide_flag))
    # 2. with item: visible
    give(item, True)
    other, (gx, gy) = 'GoldenrodCity_PokemonCenter', (7, 7)
    goto(other, gx, gy); goto(map_, *spot, face)
    check(label + '_visible_with_item', flag(hide_flag) == 0, 'hide flag=%d' % flag(hide_flag))
    # 3. flee first (Mewtwo pattern: stays)
    tap(A, 0.2)
    s = to_battle()
    check(label + '_battle_species_level', s['eFirst'][0] == level and s['eSp'][0] == val(species), 'species %d level %d (expected %d/%d)' % (s['eSp'][0], s['eFirst'][0], val(species), level))
    s = run_away()
    check(label + '_flee_leaves_it', flag(fought_flag) == 0, 'fought flag=%d after fleeing' % flag(fought_flag))
    goto(other, gx, gy); goto(map_, *spot, face)
    check(label + '_reappears_after_flee', flag(hide_flag) == 0, 'hide flag=%d on re-entry' % flag(hide_flag))
    # 4. win
    command(3, FACE[face.upper()]); tap(A, 0.2)
    s = to_battle()
    win_battle()
    check(label + '_fought_flag_after_win', flag(fought_flag) == 1, 'fought flag=%d' % flag(fought_flag))
    goto(other, gx, gy); goto(map_, *spot, face)
    check(label + '_gone_after_win', flag(hide_flag) == 1, 'hide flag=%d on re-entry' % flag(hide_flag))

def main():
    jt.start(); log('booting...'); boot()
    command(1)
    try:
        legend_case('hooh', 'TinTower_RoofDay', (10, 7), 'UP', 'ITEM_RAINBOW_WING', 'FLAG_LEGENDS_HIDE_HOOH', 'FLAG_LEGENDS_FOUGHT_HOOH', 'SPECIES_HO_OH', 60, (10, 6))
        legend_case('lugia', 'WhirlIslands_LugiaChamber', (29, 13), 'UP', 'ITEM_SILVER_WING', 'FLAG_LEGENDS_HIDE_LUGIA', 'FLAG_LEGENDS_FOUGHT_LUGIA', 'SPECIES_LUGIA', 60, (29, 12))
    finally:
        jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
main()
