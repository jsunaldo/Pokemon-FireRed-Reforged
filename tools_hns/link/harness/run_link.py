"""Region-link acceptance run (headless mGBA via the jcore GDB harness). Evidence: jt.log + results.json in the scratch dir."""
import sys, time, json, os
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/link'
sys.path.insert(0, H)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jt
from jt import *
from consts import val
RES = {}
(F_JT, F_JT_SAPPH, F_HT, F_ERIKA, F_RLEFT, F_E4R, F_HIDE_CELIO, F_SAPPHIRE, F_HIDE_CELIO2) = val(
    'FLAG_GOT_JOHTO_TICKET', 'FLAG_RECOVERED_SAPPHIRE', 'FLAG_GOT_HOENN_TICKET', 'FLAG_DEFEATED_ERIKA',
    'FLAG_GOT_RESTAURANT_LEFTOVERS', 'FLAG_E4_REMATCH_CLEARED', 'FLAG_HIDE_ONE_ISLAND_POKECENTER_CELIO', 'FLAG_RECOVERED_SAPPHIRE', 'FLAG_HIDE_ONE_ISLAND_POKECENTER_CELIO')
V_PASS, V_VERM = val('VAR_MAP_SCENE_ONE_ISLAND_POKEMON_CENTER_1F', 'VAR_MAP_SCENE_VERMILION_CITY')
I_JT, I_HT, I_LEFT = val('ITEM_JOHTO_TICKET', 'ITEM_HOENN_TICKET', 'ITEM_LEFTOVERS')

def check(name, ok, detail=''):
    RES[name] = {'ok': bool(ok), 'detail': detail}
    log('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
def goto(name, x, y, face=None):
    g_, n_ = mapid(name)
    wait_idle()
    command(2, g_, n_, x, y)
    t0 = time.time()
    while time.time() - t0 < 40:
        s = S()
        if s['magic'] == 0x4A545354 and s['group'] == g_ and s['num'] == n_ and s['idle'] and (s['x'], s['y']) == (x, y): break
        time.sleep(0.4)
    s = wait_idle()
    if face: command(3, FACE[face])
    time.sleep(0.3)
    return s
def flag(f): command(11, f, 0); return S()['res'][0]
def var(v): command(11, 0, v); return S()['res'][1]
def itemcount(i):
    poke(GJT + 112, i.to_bytes(2, 'little')); time.sleep(1.0); return S()['item']
def mash_until(done, timeout=120, key=A, pages=None):
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if pages is not None:
            t = sv4()
            if t and (not pages or pages[-1] != t): pages.append(t)
        if done(s): return s
        tap(key, 0.15)
    s = S(); raise RuntimeError('timeout: map=%s pos=(%d,%d) idle=%s script=%s text=%r' % (mapname(s['group'], s['num']), s['x'], s['y'], s['idle'], s['script'], sv4()[:60]))
def watch_ferry(done, timeout=90, key=A, pages=None):
    """Mash A until done(); record gMain.callback2 symbols seen (proves the ferry scene ran)."""
    seen = set(); GM = sym('gMain'); t0 = time.time()
    while time.time() - t0 < timeout:
        cb2 = u(peek(GM + 4, 4), 0, 4); seen.add(where_ptr(cb2).split('+')[0])
        s = S()
        if pages is not None:
            t = sv4()
            if t and (not pages or pages[-1] != t): pages.append(t)
        if done(s): return s, seen
        tap(key, 0.1)
    raise RuntimeError('ferry timeout; seen=%s text=%r' % (sorted(seen), sv4()[:60]))
def at(name, s, x=None, y=None):
    return mapname(s['group'], s['num']) == name and (x is None or (s['x'], s['y']) == (x, y))
def uniq(pages): return list(dict.fromkeys(pages))

def main():
    jt.start()
    log('booting...')
    boot()
    command(8, 500000 & 0xFFFF, 500000 >> 16)
    command(12, I_JT, 1, 0); command(12, I_HT, 1, 0)
    for f in (F_JT, F_HT): command(5, f)
    try:
        # ---- 2a Celio gives the JOHTO TICKET after the Sapphire
        command(5, F_HIDE_CELIO); command(4, F_JT_SAPPH); command(10, V_PASS, 5)
        before = (itemcount(I_JT), flag(F_JT))
        goto('OneIsland_PokemonCenter_1F', 15, 7, 'UP')
        pages = []
        tap(A, 0.3)
        mash_until(lambda s: s['idle'] and not s['battle'] and var(V_PASS) == 6 and itemcount(I_JT) >= 1, 300, A, pages)
        wait_idle()
        txt = ' | '.join(uniq(pages)).replace('\n', ' ')
        check('celio_johto_ticket', before == (0, 0) and itemcount(I_JT) == 1 and flag(F_JT) == 1 and var(V_PASS) == 6,
              'before item/flag=%s after item=%d flag=%d scene=%d' % (before, itemcount(I_JT), flag(F_JT), var(V_PASS)))
        check('celio_text', 'JOHTO' in txt and 'S.S. AQUA' in txt, txt[-260:])
        # talking to Celio again must not give a second ticket
        tap(A, 0.3); mash_until(lambda s: s['idle'] and not s['battle'], 40, A)
        check('celio_no_duplicate', itemcount(I_JT) == 1, 'ticket count %d after talking again' % itemcount(I_JT))

        # ---- 2b Vermilion -> Olivine (S.S. AQUA, same ferry scene)
        command(10, V_VERM, 3); command(4, F_E4R)   # E4R flag = the OLD Crown unlock; must change nothing now
        goto('VermilionCity', 23, 32, 'DOWN')
        pages = []
        tap(DOWN, 0.2)     # step onto the ticket-check trigger (23,33)
        t0 = time.time()
        while time.time() - t0 < 30 and 'sail' not in sv4(): time.sleep(0.3)
        time.sleep(2.0)    # menu draws after the message
        s, seen = watch_ferry(lambda s: at('OlivineCity_PortOutside', s) and s['idle'], 240, A, pages)
        ferry = [n for n in seen if 'eagallop' in n or 'SeaGallop' in n]
        check('verm_to_olivine_ferry_scene', len(ferry) > 0, 'callbacks seen during the trip: %s' % sorted(seen))
        check('verm_to_olivine_lands_at_port', at('OlivineCity_PortOutside', s, 15, 7), 'map=%s pos=(%d,%d)' % (mapname(s['group'], s['num']), s['x'], s['y']))
        check('verm_menu_text', any('Where do you want to sail' in p or 'S.S. AQUA' in p for p in pages), ' | '.join(uniq(pages)).replace('\n', ' ')[:200])

        # ---- 2c return trip (the E4-rematch flag is set: the old Crown menu must not appear either way)
        tap(DOWN, 0.5); command(3, FACE['LEFT']); time.sleep(0.3)
        pages = []
        tap(A, 0.4)
        s, seen = watch_ferry(lambda s: at('VermilionCity', s) and s['idle'], 240, A, pages)
        ferry = [n for n in seen if 'eagallop' in n or 'SeaGallop' in n]
        check('olivine_to_verm_ferry_scene', len(ferry) > 0, 'callbacks seen: %s' % sorted(seen))
        check('olivine_to_verm_lands', at('VermilionCity', s, 23, 32), 'map=%s pos=(%d,%d)' % (mapname(s['group'], s['num']), s['x'], s['y']))
        check('olivine_sailor_text', any('S.S. AQUA' in p for p in pages), ' | '.join(uniq(pages)).replace('\n', ' ')[:200])

        # ---- 2e Crown route gone: with the old unlock flag set, the SECOND menu entry is a Sevii port, not a Crown list
        wait_idle()
        goto('VermilionCity', 23, 32, 'DOWN')
        tap(DOWN, 0.2)
        t0 = time.time()
        while time.time() - t0 < 30 and 'sail' not in sv4(): time.sleep(0.3)
        time.sleep(2.0)
        tap(DOWN, 0.4); tap(A, 0.4)    # entry 2 (entry 1 = OLIVINE CITY)
        s, seen = watch_ferry(lambda s: not at('VermilionCity', s) and s['idle'], 240, A)
        check('crown_route_gone_menu', at('OneIsland_Harbor', s), 'entry 2 of the Vermilion list took us to %s' % mapname(s['group'], s['num']))
        maptxt = open(CL + '/pokefirered_modern.map').read()
        bad = [w for w in ('JohtoIsle', 'CrownLeague', 'SkyreachIsle', 'WyrmspireIsle', 'HollowIsle', 'IronfistIsle', 'MeadowmooIsle', 'ChitinIsle', 'FoundryIsle', 'GlacierIsle') if w in maptxt]
        check('crown_symbols_absent_from_rom', not bad, 'found: %s' % bad)
        mg = open(WT + '/data/maps/map_groups.json').read()
        check('crown_maps_absent_from_map_groups', not any(w in mg for w in ('JohtoIsle', 'CrownLeague', 'Skyreach', 'Wyrmspire')), 'map_groups.json')

        # ---- 2d without the ticket the sailor refuses
        command(12, I_JT, 1, 0); command(10, V_PASS, 0); command(5, F_E4R)
        check('ticket_removed', itemcount(I_JT) == 0, 'count %d' % itemcount(I_JT))
        goto('VermilionCity', 23, 32, 'DOWN')
        tap(DOWN, 0.2)
        t0 = time.time(); txt = ''
        while time.time() - t0 < 20:
            txt = sv4()
            if 'JOHTO TICKET' in txt: break
            time.sleep(0.3)
        check('no_ticket_sailor_refuses', 'JOHTO TICKET' in txt and 'board' in txt and 'S.S. AQUA' in txt, repr(txt))
        mash_until(lambda s: s['idle'], 40, A)
        s = S(); check('no_ticket_stays_in_vermilion', at('VermilionCity', s), 'map=%s' % mapname(s['group'], s['num']))

        # ---- 2f Four Island mart has no Leftovers (read the live mart list out of the ROM)
        def rom_list(symname):
            a = sym(symname); out = []
            for i in range(40):
                v = u(peek(a + 2 * i, 2), 0, 2)
                if v == 0: break
                out.append(v)
            return out
        four, oliv = rom_list('FourIsland_Mart_Items'), rom_list('OlivineCity_Cafe_Items')
        check('four_island_no_leftovers', len(four) > 0 and I_LEFT not in four, 'FourIsland_Mart_Items=%s (LEFTOVERS=%d)' % (four, I_LEFT))
        check('olivine_cafe_has_leftovers', I_LEFT in oliv, 'OlivineCity_Cafe_Items=%s' % oliv)

        # ---- 2g Celadon chef line (first visit after Erika, then the repeat visit)
        command(4, F_ERIKA); command(5, F_RLEFT)
        goto('CeladonCity_Restaurant', 12, 7, 'LEFT')
        pages = []; l0 = itemcount(I_LEFT)
        tap(A, 0.3)
        mash_until(lambda s: s['idle'] and not s['battle'] and itemcount(I_LEFT) > l0, 90, A, pages)
        mash_until(lambda s: s['idle'], 40, A, pages)
        txt = ' | '.join(uniq(pages)).replace('\n', ' ')
        check('chef_first_visit_flow', itemcount(I_LEFT) == l0 + 1 and 'received LEFTOVERS' in txt, 'leftovers %d -> %d' % (l0, itemcount(I_LEFT)))
        check('chef_olivine_line', 'OLIVINE' in txt and 'JOHTO' in txt and 'nibbles' in txt and txt.index('nibbles') < txt.index('OLIVINE'), txt[-330:])
        pages = []
        command(3, FACE['LEFT']); tap(A, 0.3)
        mash_until(lambda s: s['idle'] and not s['battle'], 150, A, pages)
        txt2 = ' | '.join(uniq(pages)).replace('\n', ' ')
        check('chef_repeat_visit_line', 'OLIVINE' in txt2 and 'nibbles' in txt2, txt2[-330:])

        # ---- 2h Hoenn ticket hook
        check('hoenn_ticket_before', itemcount(I_HT) == 0 and flag(F_HT) == 0, 'item %d flag %d' % (itemcount(I_HT), flag(F_HT)))
        wait_idle(); command(13)
        mash_until(lambda s: s['idle'] and not s['battle'] and flag(F_HT) == 1, 60, A)
        mash_until(lambda s: s['idle'], 20, A)
        check('hoenn_ticket_hook', itemcount(I_HT) == 1 and flag(F_HT) == 1, 'item %d flag %d' % (itemcount(I_HT), flag(F_HT)))
        wait_idle(); command(13); mash_until(lambda s: s['idle'], 20, A)
        check('hoenn_ticket_no_duplicate', itemcount(I_HT) == 1, 'item %d' % itemcount(I_HT))
    except Exception as e:
        import traceback; log('EXCEPTION', traceback.format_exc())
        try: log('script at', script_where(), 'state', S())
        except Exception as e2: log('dbg fail', e2)
        RES['exception'] = {'ok': False, 'detail': repr(e)}
    finally:
        json.dump(RES, open(H + '/results.json', 'w'), indent=1)
        jt.stop()
main()
