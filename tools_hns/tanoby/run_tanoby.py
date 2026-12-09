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
_SYMN = {}
def esym(n):
    if n not in _SYMN: _SYMN[n] = jt.sym(n)
    return _SYMN[n]
def pcount(): return peek(esym('gPlayerPartyCount'), 1)[0]
def battle_type():
    lv = peek(GJT + 120, 8); return lv[0] | lv[1] << 8 | lv[2] << 16 | lv[3] << 24
def trainer_opp():
    lv = peek(GJT + 120, 8); return lv[4] | lv[5] << 8
def btext():
    out = ''
    for c in peek(esym('gDisplayedStringBattle'), 200):
        if c == 0xFF: break
        out += jt._CM.get(c, '?')
    return out
def wait_text(sub, timeout=30):
    t0 = time.time()
    while time.time() - t0 < timeout:
        if sub in btext(): return True
        time.sleep(0.25)
    return False
def throw(item):
    """Wait for the action menu, then make the (clone-only) battle controller throw `item` through the real Cmd_handleballthrow path."""
    t0 = time.time()
    while 'What will' not in btext() and time.time() - t0 < 90:
        tap(A, 0.15); time.sleep(0.4)
    time.sleep(0.3)
    poke(esym('gJTBall'), val(item).to_bytes(2, 'little'))
def run_away():
    t0 = time.time(); ok = 0; time.sleep(2)
    while time.time() - t0 < 120:
        s = S()
        if s['idle'] and not s['battle']:
            ok += 1
            if ok >= 4: break
            time.sleep(0.4); continue
        ok = 0
        tap(DOWN, 0.15); tap(RIGHT, 0.15); tap(A, 0.5); time.sleep(0.5)
    return S()

def body():
    story0 = [flag(f) for f in STORY]
    for t in ['TRAINER_RUIN_MANIAC_BRANDON', 'TRAINER_RUIN_MANIAC_BENJAMIN', 'TRAINER_PAINTER_EDNA', 'TRAINER_GENTLEMAN_CLIFFORD']:
        command(18, val(t))      # the exterior's trainers would otherwise spot the player at (120,11) and start a battle mid-test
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
    # battle 1: wild Entei Lv 70, every ball (Master Ball too) passes through, then run away: the phantom stays
    give('ITEM_MASTER_BALL', 2); give('ITEM_POKE_BALL', 2)
    tap(A, 0.2); t0 = time.time(); s = S()
    while not s['battle'] and time.time() - t0 < 60:
        tap(A, 0.2); s = S()
    check('phantom_battle_starts', s['battle'] == 1, '')
    time.sleep(3.0); s = S(); btf = battle_type(); 
    check('phantom_is_wild_battle', not (btf & 8), 'battleType=%#x opponent=%d' % (btf, trainer_opp()))
    check('phantom_species_level', s['eSp'][0] == val('SPECIES_ENTEI') and s['eFirst'][0] == 70 and s['eSp'][1] == 0, 'sp=%s lv=%s' % (s['eSp'][:2], s['eFirst'][:2]))
    shot(os.path.join(SHOTS, 'phantom_battle_start.png'))
    pc0 = pcount()
    for k, ball in enumerate(['ITEM_MASTER_BALL', 'ITEM_POKE_BALL']):
        throw(ball)
        okmsg = wait_text('passed right through', 25)
        if k == 0:
            for _ in range(8):
                time.sleep(0.4); shot(os.path.join(SHOTS, 'phantom_ball_passed_through.png'))
                from PIL import Image
                if Image.open(os.path.join(SHOTS, 'phantom_ball_passed_through.png')).convert('L').getextrema()[1] > 60 and 'passed right' in btext(): break
        s = S()
        check('phantom_%s_fails' % ball.split('_')[1].lower(), okmsg and s['battle'] == 1 and s['eSp'][0] == val('SPECIES_ENTEI'), 'text %r battle=%d enemy=%d' % (okmsg, s['battle'], s['eSp'][0]))
    check('phantom_not_caught_party_unchanged', pcount() == pc0, 'party %d -> %d' % (pc0, pcount()))
    run_away()
    check('phantom_run_allowed_phantom_stays', flag('FLAG_TANOBY_HIDE_PHANTOM') == 0 and flag('FLAG_TANOBY_PHANTOM_DEFEATED') == 0, '')
    check('phantom_battle_flag_cleared_after_run', flag('FLAG_TANOBY_PHANTOM_BATTLE') == 0, '')
    # battle 2: lose -> whiteout, phantom stays, no ash
    goto(VIA, 11, 9, 'UP')
    poke(GKEYS, (0x4000).to_bytes(2, 'little'))
    tap(A, 0.2); t0 = time.time(); s = S()
    while not s['battle'] and time.time() - t0 < 60:
        tap(A, 0.2); s = S()
    t0 = time.time()
    while time.time() - t0 < 120:
        s = S()
        if s['magic'] == 0x4A545354 and s['idle'] and not s['battle'] and mapname(s['group'], s['num']) != VIA: break
        tap(A, 0.3)
    poke(GKEYS, (0).to_bytes(2, 'little')); settle()
    s = S()
    check('lose_whiteout_leaves_chamber', mapname(s['group'], s['num']) != VIA, mapname(s['group'], s['num']))
    check('lose_phantom_stays', flag('FLAG_TANOBY_PHANTOM_DEFEATED') == 0 and count('ITEM_SACRED_ASH') == 0, '')
    command(1); setflag('FLAG_SYS_UNLOCKED_TANOBY_RUINS')   # restore full-health party after the white-out
    goto(VIA, 11, 14)
    check('lose_phantom_still_visible', flag('FLAG_TANOBY_HIDE_PHANTOM') == 0, '')
    check('lose_stale_battle_flag_cleared_on_reentry', flag('FLAG_TANOBY_PHANTOM_BATTLE') == 0, '')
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
    check('win_defeated_flag', flag('FLAG_TANOBY_PHANTOM_DEFEATED') == 1 and flag('FLAG_TANOBY_PHANTOM_BATTLE') == 0, '')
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
    # a normal wild battle afterwards can still catch (flag cleared): real ball throw at a wild Unown hits the catch hook
    set_letters(0); give('ITEM_MASTER_BALL', 2); goto(EXT, 120, 12, 'UP')
    command(74, L['J'], 45); t0 = time.time()
    while not S()['battle'] and time.time() - t0 < 30: time.sleep(0.3)
    throw('ITEM_MASTER_BALL')
    t0 = time.time()
    while time.time() - t0 < 90:
        s = S()
        if s['idle'] and not s['battle'] and s['magic'] == 0x4A545354: break
        tap(B, 0.3)
    settle()
    check('normal_wild_battle_catch_works', letters() == bits(L['J']), 'letters=%#x (expect %#x)' % (letters(), bits(L['J'])))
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
