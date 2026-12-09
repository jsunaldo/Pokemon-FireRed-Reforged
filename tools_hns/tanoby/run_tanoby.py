"""Tanoby Chambers upgrade acceptance run (letters, researcher, walls, phantom Entei, save/reload).
Usage: PORT=2350 python3 run_tanoby.py        Evidence -> scratchpad/tanoby/{jt.log,results_main.json,shots/*.png}"""
import atexit
from ht import *
import jt
atexit.register(jt.stop)
PORT = int(os.environ.get('PORT', '2350'))
SHOTS = H + '/shots'; os.makedirs(SHOTS, exist_ok=True)
OUTDIR = SHOTS
def var(n): command(11, 0, val(n) if isinstance(n, str) else n); return S()['res'][1]
def setvar(n, v): command(10, val(n) if isinstance(n, str) else n, v)
def count(item):
    poke(GJT + 112, val(item).to_bytes(2, 'little')); time.sleep(0.4); return S()['item']
def give(item, n=1): command(12, val(item), n, 1)
def talk(timeout=120, until=None, shot_at=None):
    """Press A once to start the conversation, then tap A while a script runs; optional screenshot when sv4() contains shot_at[0]."""
    tap(A, 0.2); t0 = time.time(); seen = False; idle_n = 0
    while time.time() - t0 < timeout:
        s = S()
        if shot_at and not shot_at[2] and shot_at[0] in sv4():
            time.sleep(0.5); shot(shot_at[1]); shot_at[2] = True; LAST_TEXT[0] = sv4()
        if s['battle']: return s
        if not s['idle']:
            seen = True; idle_n = 0
            if shot_at and not shot_at[2] and shot_at[0] in sv4(): continue
            tap(A, 0.15); continue
        idle_n += 1
        if idle_n >= 6 and (seen or time.time() - t0 > 3): return settle(timeout=90, need=4)
        time.sleep(0.15)
    raise RuntimeError('talk timeout')
LAST_TEXT = ['']
def letters():
    lo, hi = var('VAR_TANOBY_LETTERS_LO'), var('VAR_TANOBY_LETTERS_HI')
    return lo | (hi << 16)
def set_letters(mask): setvar('VAR_TANOBY_LETTERS_LO', mask & 0xFFFF); setvar('VAR_TANOBY_LETTERS_HI', (mask >> 16) & 0xFFF)
def bits(*ls):
    m = 0
    for l in ls: m |= 1 << l
    return m
A_, Q_, EX = 0, 27, 26
L = {c: i for i, c in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ')}
CHAMBERS = [  # (map, letters, prize item, prize flag)   letters per the task spec, independent of sUnownLetterSlots
    ('SevenIsland_TanobyRuins_MoneanChamber',  [L['A'], Q_],                                   'ITEM_NUGGET',     'FLAG_TANOBY_PRIZE_MONEAN'),
    ('SevenIsland_TanobyRuins_LiptooChamber',  [L[c] for c in 'CDHUO'],                        'ITEM_PP_UP',      'FLAG_TANOBY_PRIZE_LIPTOO'),
    ('SevenIsland_TanobyRuins_WeepthChamber',  [L[c] for c in 'NSIE'],                         'ITEM_STAR_PIECE', 'FLAG_TANOBY_PRIZE_WEEPTH'),
    ('SevenIsland_TanobyRuins_DilfordChamber', [L[c] for c in 'PLJRQ'],                        'ITEM_MAX_REVIVE', 'FLAG_TANOBY_PRIZE_DILFORD'),
    ('SevenIsland_TanobyRuins_ScufibChamber',  [L[c] for c in 'YTGFK'],                        'ITEM_PP_UP',      'FLAG_TANOBY_PRIZE_SCUFIB'),
    ('SevenIsland_TanobyRuins_RixyChamber',    [L[c] for c in 'VWXMB'],                        'ITEM_NUGGET',     'FLAG_TANOBY_PRIZE_RIXY'),
    ('SevenIsland_TanobyRuins_ViapoisChamber', [L['Z'], EX],                                   'ITEM_MAX_ELIXIR', 'FLAG_TANOBY_PRIZE_VIAPOIS'),
]
assert sorted(sum((c[1] for c in CHAMBERS), [])) == list(range(28))
EXT = 'SevenIsland_TanobyRuins'
VIA = 'SevenIsland_TanobyRuins_ViapoisChamber'
ALLFLAGS = ['FLAG_TANOBY_HIDE_RESEARCHER', 'FLAG_TANOBY_REWARD_7', 'FLAG_TANOBY_REWARD_14', 'FLAG_TANOBY_REWARD_21', 'FLAG_TANOBY_ALL_LETTERS',
            'FLAG_TANOBY_PRIZE_MONEAN', 'FLAG_TANOBY_PRIZE_LIPTOO', 'FLAG_TANOBY_PRIZE_WEEPTH', 'FLAG_TANOBY_PRIZE_DILFORD', 'FLAG_TANOBY_PRIZE_SCUFIB',
            'FLAG_TANOBY_PRIZE_RIXY', 'FLAG_TANOBY_PRIZE_VIAPOIS', 'FLAG_TANOBY_HIDE_PHANTOM', 'FLAG_TANOBY_PHANTOM_DEFEATED', 'FLAG_TANOBY_HIDE_ASH']
STORY = ['FLAG_BEASTS_RELEASED', 'FLAG_BEASTS_HIDE_CUTSCENE']
def reset_state():
    settle()
    for f in ALLFLAGS: clrflag(f)
    set_letters(0)
    for it in ['ITEM_TM10', 'ITEM_PP_MAX', 'ITEM_RARE_CANDY', 'ITEM_NUGGET', 'ITEM_PP_UP', 'ITEM_STAR_PIECE', 'ITEM_MAX_REVIVE', 'ITEM_MAX_ELIXIR', 'ITEM_SACRED_ASH']:
        n = count(it)
        if n: command(12, val(it), n, 0)
    command(73); command(1); setflag('FLAG_SYS_UNLOCKED_TANOBY_RUINS') if False else None
def fillbag(target): command(75, val(target)); return S()['res'][0]
def emptybag(target): command(76, val(target)); return S()['res'][0]
def tr_flag(): command(17, val('TRAINER_TANOBY_PHANTOM_ENTEI')); return S()['res'][2]

def body():
    story0 = [flag(f) for f in STORY]
    # ---- 0. static facts
    reset_state()
    # ---- 1. before the Tanoby Key
    clrflag('FLAG_SYS_UNLOCKED_TANOBY_RUINS')
    goto(EXT, 120, 12, 'UP')
    check('pre_key_researcher_hidden', flag('FLAG_TANOBY_HIDE_RESEARCHER') == 1, 'hide=%d' % flag('FLAG_TANOBY_HIDE_RESEARCHER'))
    for (m, ls, item, pf) in CHAMBERS[:2]:
        set_letters(bits(*ls))      # every letter of the chamber, yet the key is not turned
        goto(m, 9, 2, 'UP'); n0 = count(item); talk()
        check('pre_key_wall_no_prize_' + m.split('_')[-1], count(item) == n0 and flag(pf) == 0, 'item %d->%d flag=%d' % (n0, count(item), flag(pf)))
    set_letters(0)
    # ---- 2. unlock; researcher appears after re-entering the map
    setflag('FLAG_SYS_UNLOCKED_TANOBY_RUINS')
    goto('SevenIsland_SevaultCanyon', 16, 70); goto(EXT, 120, 12, 'UP')
    check('post_key_researcher_visible', flag('FLAG_TANOBY_HIDE_RESEARCHER') == 0, 'hide=%d' % flag('FLAG_TANOBY_HIDE_RESEARCHER'))
    # reachability: walk from the stairs to the Monean door with the researcher standing at (119,11)
    ok, info = walk_to(EXT, {(120, 10)}, maxsteps=30)
    check('researcher_does_not_block_door', ok and S()['num'] == mapid('SevenIsland_TanobyRuins_MoneanChamber')[1], info)
    goto(EXT, 120, 12, 'UP')
    # ---- 3. catch tracking
    set_letters(0)
    command(70, L['J']); r = S()['res'][0]
    check('catch_sets_bit', letters() == bits(L['J']), 'field=%#x (expect %#x) given=%d' % (letters(), bits(L['J']), r))
    command(70, Q_); command(70, EX)
    check('catch_sets_bits_hi', letters() == bits(L['J'], Q_, EX), 'field=%#x' % letters())
    command(70, L['J'])
    check('catch_same_letter_idempotent', letters() == bits(L['J'], Q_, EX), 'field=%#x' % letters())
    set_letters(0); command(73)
    # party + PC scan: Unown placed WITHOUT GiveMonToPlayer (old save / trade / hatch)
    command(72, L['M'], 5); command(71, L['B'], 0, 0); command(71, L['Z'], 5, 7); command(71, Q_, 13, 29)
    check('scan_precondition_field_empty', letters() == 0, 'field=%#x' % letters())
    goto(EXT, 120, 11, 'LEFT')
    sa = [("of the 28", os.path.join(SHOTS, 'researcher_dialogue.png'), False)][0]
    talk(shot_at=list(sa))
    want = bits(L['M'], L['B'], L['Z'], Q_)
    check('scan_party_and_pc_picked_up', letters() == want, 'field=%#x want %#x' % (letters(), want))
    check('researcher_reports_count', 'found 4 of the 28' in LAST_TEXT[0], repr(LAST_TEXT[0][:50]))
    command(10, 0, 0)
    # ---- 4. milestones
    reset_state(); setflag('FLAG_SYS_UNLOCKED_TANOBY_RUINS')
    goto(EXT, 120, 11, 'LEFT')
    set_letters(bits(*range(6))); talk()
    check('milestone_none_at_6', count('ITEM_TM10') == 0 and flag('FLAG_TANOBY_REWARD_7') == 0, 'tm10=%d' % count('ITEM_TM10'))
    set_letters(bits(*range(7))); talk()
    check('milestone_7_tm10', count('ITEM_TM10') == 1 and flag('FLAG_TANOBY_REWARD_7') == 1, 'tm10=%d' % count('ITEM_TM10'))
    talk()
    check('milestone_7_once', count('ITEM_TM10') == 1, 'tm10=%d after 2nd talk' % count('ITEM_TM10'))
    # full bag keeps 14 pending
    set_letters(bits(*range(14)))
    space = fillbag('ITEM_PP_MAX')
    check('bag_filled', space == 0, 'space for PP MAX=%d' % space)
    talk()
    check('milestone_14_full_bag_pending', count('ITEM_PP_MAX') == 0 and flag('FLAG_TANOBY_REWARD_14') == 0, 'ppmax=%d flag14=%d' % (count('ITEM_PP_MAX'), flag('FLAG_TANOBY_REWARD_14')))
    emptybag('ITEM_PP_MAX'); talk()
    check('milestone_14_after_room', count('ITEM_PP_MAX') == 1 and flag('FLAG_TANOBY_REWARD_14') == 1, 'ppmax=%d' % count('ITEM_PP_MAX'))
    talk()
    check('milestone_14_once', count('ITEM_PP_MAX') == 1 and count('ITEM_TM10') == 1, 'ppmax=%d tm10=%d' % (count('ITEM_PP_MAX'), count('ITEM_TM10')))
    set_letters(bits(*range(21))); talk()
    check('milestone_21_three_candy', count('ITEM_RARE_CANDY') == 3 and flag('FLAG_TANOBY_REWARD_21') == 1, 'candy=%d' % count('ITEM_RARE_CANDY'))
    talk()
    check('milestone_21_once', count('ITEM_RARE_CANDY') == 3, 'candy=%d' % count('ITEM_RARE_CANDY'))
    check('all_letters_flag_not_yet', flag('FLAG_TANOBY_ALL_LETTERS') == 0, '')
    set_letters(bits(*range(28))); talk()
    check('milestone_28_flag', flag('FLAG_TANOBY_ALL_LETTERS') == 1 and count('ITEM_RARE_CANDY') == 3 and count('ITEM_TM10') == 1 and count('ITEM_PP_MAX') == 1, 'flag=%d' % flag('FLAG_TANOBY_ALL_LETTERS'))
    talk()
    check('milestone_28_repeat_quiet', count('ITEM_RARE_CANDY') == 3 and count('ITEM_PP_MAX') == 1, '')
    # ---- 5. walls
    reset_state(); setflag('FLAG_SYS_UNLOCKED_TANOBY_RUINS')
    for k, (m, ls, item, pf) in enumerate(CHAMBERS):
        nm = m.split('_')[-1]
        part = bits(*ls[1:])          # one letter missing
        set_letters(part)
        goto(m, 9, 2, 'UP'); n0 = count(item)
        shotinfo = ["The wall is covered", os.path.join(SHOTS, 'wall_read_%s.png' % nm), False] if k == 3 else None
        talk(shot_at=shotinfo)
        check('wall_incomplete_no_prize_' + nm, count(item) == n0 and flag(pf) == 0, 'item %d->%d' % (n0, count(item)))
        if k == 0:      # complete via a PC Unown placed directly: reading the wall scans the PC (no researcher visit)
            set_letters(0); command(71, ls[0], 2, 3); command(71, ls[1], 2, 4)
        else:
            set_letters(bits(*ls))
        n0 = count(item); talk()
        check('wall_complete_prize_' + nm, count(item) == n0 + 1 and flag(pf) == 1, 'item %d->%d flag=%d' % (n0, count(item), flag(pf)))
        talk()
        check('wall_prize_once_' + nm, count(item) == n0 + 1, 'item=%d after 3rd read' % count(item))
    # wall with full bag: pending until room
    reset_state(); setflag('FLAG_TANOBY_PRIZE_MONEAN', ) if False else None
    set_letters(bits(*CHAMBERS[1][1])); goto(CHAMBERS[1][0], 9, 2, 'UP')
    fillbag('ITEM_PP_UP'); talk()
    check('wall_full_bag_pending', count('ITEM_PP_UP') == 0 and flag('FLAG_TANOBY_PRIZE_LIPTOO') == 0, '')
    emptybag('ITEM_PP_UP'); talk()
    check('wall_after_room_given', count('ITEM_PP_UP') == 1 and flag('FLAG_TANOBY_PRIZE_LIPTOO') == 1, '')
    # ---- 6. phantom Entei
    reset_state(); setflag('FLAG_SYS_UNLOCKED_TANOBY_RUINS')
    goto(VIA, 11, 14); check('phantom_absent_before_28', flag('FLAG_TANOBY_HIDE_PHANTOM') == 1, 'hide=%d' % flag('FLAG_TANOBY_HIDE_PHANTOM'))
    setflag('FLAG_TANOBY_ALL_LETTERS')
    goto(EXT, 120, 12); goto(VIA, 11, 14)
    check('phantom_present_after_28', flag('FLAG_TANOBY_HIDE_PHANTOM') == 0, 'hide=%d' % flag('FLAG_TANOBY_HIDE_PHANTOM'))
    ok, info = walk_to(VIA, {(11, 9)}, maxsteps=120)
    s = S(); check('phantom_reachable_on_foot', ok and (s['x'], s['y']) == (11, 9), '%s at (%d,%d)' % (info, s['x'], s['y']))
    command(3, FACE['UP']); time.sleep(0.5); shot(os.path.join(SHOTS, 'phantom_entei_on_map.png'))
    # lose first: phantom stays, no ash
    poke(GKEYS, (0x4000).to_bytes(2, 'little'))
    tap(A, 0.2); t0 = time.time(); s = S()
    while not s['battle'] and time.time() - t0 < 60:
        tap(A, 0.2); s = S()
    check('phantom_battle_starts', s['battle'] == 1, '')
    time.sleep(3.0); s = S(); lv = peek(GJT + 120, 8); btf = lv[0] | lv[1] << 8 | lv[2] << 16 | lv[3] << 24; opp = lv[4] | lv[5] << 8
    check('phantom_is_trainer_battle', bool(btf & 8) and opp == val('TRAINER_TANOBY_PHANTOM_ENTEI'), 'battleType=%#x opponent=%d' % (btf, opp))
    check('phantom_species_level', s['eSp'][0] == val('SPECIES_ENTEI') and s['eFirst'][0] == 70 and s['eSp'][1] == 0, 'sp=%s lv=%s' % (s['eSp'][:2], s['eFirst'][:2]))
    poke(GKEYS, (0).to_bytes(2, 'little'))
    shot(os.path.join(SHOTS, 'phantom_battle_start.png'))
    poke(GKEYS, (0x4000).to_bytes(2, 'little'))
    t0 = time.time()
    while time.time() - t0 < 120:
        s = S()
        if s['magic'] == 0x4A545354 and s['idle'] and not s['battle'] and mapname(s['group'], s['num']) != VIA: break
        tap(A, 0.3)
    poke(GKEYS, (0).to_bytes(2, 'little')); settle()
    s = S()
    check('lose_whiteout_leaves_chamber', mapname(s['group'], s['num']) != VIA, mapname(s['group'], s['num']))
    check('lose_phantom_stays', flag('FLAG_TANOBY_PHANTOM_DEFEATED') == 0 and tr_flag() == 0 and count('ITEM_SACRED_ASH') == 0, '')
    command(1); setflag('FLAG_SYS_UNLOCKED_TANOBY_RUINS')   # restore full-health party after the white-out
    goto(VIA, 11, 14)
    check('lose_phantom_still_visible', flag('FLAG_TANOBY_HIDE_PHANTOM') == 0, '')
    # win
    goto(VIA, 11, 9, 'UP')
    talk_to_battle = talk()
    s = S(); check('phantom_battle_again', s['battle'] == 1, '')
    autopilot(True); t0 = time.time()
    while time.time() - t0 < 200:
        s = S()
        if s['idle'] and not s['battle'] and s['magic'] == 0x4A545354: break
        time.sleep(0.4)
    autopilot(False); settle()
    check('win_defeated_flag', flag('FLAG_TANOBY_PHANTOM_DEFEATED') == 1 and tr_flag() == 1, '')
    check('win_phantom_removed', flag('FLAG_TANOBY_HIDE_PHANTOM') == 1, '')
    check('win_ash_ball_visible_not_given', flag('FLAG_TANOBY_HIDE_ASH') == 0 and count('ITEM_SACRED_ASH') == 0, 'hide_ash=%d ash=%d' % (flag('FLAG_TANOBY_HIDE_ASH'), count('ITEM_SACRED_ASH')))
    shot(os.path.join(SHOTS, 'phantom_won_ash_ball.png'))
    # full bag: ash stays; then room: ash once
    fillbag('ITEM_SACRED_ASH'); command(3, FACE['UP']); talk()
    check('ash_full_bag_pending', count('ITEM_SACRED_ASH') == 0 and flag('FLAG_TANOBY_HIDE_ASH') == 0, '')
    emptybag('ITEM_SACRED_ASH'); command(3, FACE['UP']); talk()
    check('ash_given_once', count('ITEM_SACRED_ASH') == 1 and flag('FLAG_TANOBY_HIDE_ASH') == 1, 'ash=%d' % count('ITEM_SACRED_ASH'))
    goto(EXT, 120, 12); goto(VIA, 11, 14)
    check('reenter_phantom_gone_ash_gone', flag('FLAG_TANOBY_HIDE_PHANTOM') == 1 and flag('FLAG_TANOBY_HIDE_ASH') == 1, '')
    check('story_flags_untouched', [flag(f) for f in STORY] == story0, '%s -> %s' % (story0, [flag(f) for f in STORY]))
    # ---- 7. save / reload
    set_letters(bits(*range(28)) & ~bits(5, 17)); setflag('FLAG_TANOBY_REWARD_7'); setflag('FLAG_TANOBY_REWARD_14'); setflag('FLAG_TANOBY_PRIZE_RIXY')
    before = {f: flag(f) for f in ALLFLAGS}; fld = letters(); sash = count('ITEM_SACRED_ASH')
    command(9); time.sleep(3)
    check('save_ok', S()['res'][0] == 1, 'res=%d' % S()['res'][0])
    jt.stop(); time.sleep(2)
    jt.start(PORT, keep=True); boot()
    after = {f: flag(f) for f in ALLFLAGS}
    check('reload_flags_preserved', before == after, '%s' % {f: (before[f], after[f]) for f in ALLFLAGS if before[f] != after[f]})
    check('reload_bitfield_preserved', letters() == fld, '%#x vs %#x' % (letters(), fld))
    check('reload_ash_preserved', count('ITEM_SACRED_ASH') == sash, 'ash=%d' % count('ITEM_SACRED_ASH'))
    goto(VIA, 11, 14)
    check('reload_phantom_stays_gone', flag('FLAG_TANOBY_HIDE_PHANTOM') == 1 and flag('FLAG_TANOBY_HIDE_ASH') == 1, '')

if __name__ == '__main__':
    jt.start(PORT); log('booting...'); boot(); command(1); time.sleep(1)
    try: body()
    finally: jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
