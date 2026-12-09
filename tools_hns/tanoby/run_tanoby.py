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
    ('SevenIsland_TanobyRuins_MoneanChamber',  [L['A'], Q_],                                   'ITEM_BOTTLE_CAP',     'FLAG_TANOBY_PRIZE_MONEAN'),
    ('SevenIsland_TanobyRuins_LiptooChamber',  [L[c] for c in 'CDHUO'],                        'ITEM_BOTTLE_CAP',      'FLAG_TANOBY_PRIZE_LIPTOO'),
    ('SevenIsland_TanobyRuins_WeepthChamber',  [L[c] for c in 'NSIE'],                         'ITEM_BOTTLE_CAP', 'FLAG_TANOBY_PRIZE_WEEPTH'),
    ('SevenIsland_TanobyRuins_DilfordChamber', [L[c] for c in 'PLJRQ'],                        'ITEM_BOTTLE_CAP', 'FLAG_TANOBY_PRIZE_DILFORD'),
    ('SevenIsland_TanobyRuins_ScufibChamber',  [L[c] for c in 'YTGFK'],                        'ITEM_BOTTLE_CAP',      'FLAG_TANOBY_PRIZE_SCUFIB'),
    ('SevenIsland_TanobyRuins_RixyChamber',    [L[c] for c in 'VWXMB'],                        'ITEM_BOTTLE_CAP',     'FLAG_TANOBY_PRIZE_RIXY'),
    ('SevenIsland_TanobyRuins_ViapoisChamber', [L['Z'], EX],                                   'ITEM_BOTTLE_CAP', 'FLAG_TANOBY_PRIZE_VIAPOIS'),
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
    for it in ['ITEM_MASTER_BALL', 'ITEM_ABILITY_CAPSULE', 'ITEM_GOLD_BOTTLE_CAP', 'ITEM_BOTTLE_CAP', 'ITEM_SHINY_CHARM', 'ITEM_SACRED_ASH']:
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
    MB, AC, GB = 'ITEM_MASTER_BALL', 'ITEM_ABILITY_CAPSULE', 'ITEM_GOLD_BOTTLE_CAP'
    set_letters(bits(*range(6))); talk()
    check('milestone_none_at_6', count(MB) == 0 and flag('FLAG_TANOBY_REWARD_7') == 0, 'mb=%d' % count(MB))
    sa7 = ["a MASTER BALL. It", os.path.join(SHOTS, 'researcher_prize_7_master_ball.png'), False]
    set_letters(bits(*range(7))); talk(shot_at=sa7)
    check('milestone_7_master_ball', count(MB) == 1 and count(AC) == 0 and count(GB) == 0 and flag('FLAG_TANOBY_REWARD_7') == 1, 'mb=%d' % count(MB))
    check('milestone_7_text_names_item', "MASTER BALL" in LAST_TEXT[0], repr(LAST_TEXT[0][:60]))
    talk()
    check('milestone_7_once', count(MB) == 1, 'mb=%d after 2nd talk' % count(MB))
    # full bag keeps 14 pending
    set_letters(bits(*range(14)))
    space = fillbag(AC)
    check('bag_filled', space == 0, 'space for ABILITY CAPSULE=%d' % space)
    talk()
    check('milestone_14_full_bag_pending', count(AC) == 0 and flag('FLAG_TANOBY_REWARD_14') == 0, 'ac=%d flag14=%d' % (count(AC), flag('FLAG_TANOBY_REWARD_14')))
    emptybag(AC)
    sa14 = ["an ABILITY CAPSULE. It", os.path.join(SHOTS, 'researcher_prize_14_ability_capsule.png'), False]
    talk(shot_at=sa14)
    check('milestone_14_ability_capsule', count(AC) == 1 and flag('FLAG_TANOBY_REWARD_14') == 1, 'ac=%d' % count(AC))
    check('milestone_14_text_names_item', "ABILITY CAPSULE" in LAST_TEXT[0], repr(LAST_TEXT[0][:60]))
    talk()
    check('milestone_14_once', count(AC) == 1 and count(MB) == 1, 'ac=%d mb=%d' % (count(AC), count(MB)))
    sa21 = ["a GOLD BOTTLE CAP. It", os.path.join(SHOTS, 'researcher_prize_21_gold_bottle_cap.png'), False]
    set_letters(bits(*range(21))); talk(shot_at=sa21)
    check('milestone_21_gold_bottle_cap', count(GB) == 1 and flag('FLAG_TANOBY_REWARD_21') == 1, 'gb=%d' % count(GB))
    check('milestone_21_text_names_item', "GOLD BOTTLE CAP" in LAST_TEXT[0], repr(LAST_TEXT[0][:60]))
    talk()
    check('milestone_21_once', count(GB) == 1, 'gb=%d' % count(GB))
    check('all_letters_flag_not_yet', flag('FLAG_TANOBY_ALL_LETTERS') == 0, '')
    set_letters(bits(*range(28))); talk()
    check('milestone_28_flag', flag('FLAG_TANOBY_ALL_LETTERS') == 1 and count(GB) == 1 and count(MB) == 1 and count(AC) == 1, 'flag=%d' % flag('FLAG_TANOBY_ALL_LETTERS'))
    talk()
    check('milestone_28_repeat_quiet', count(GB) == 1 and count(AC) == 1 and count(MB) == 1, '')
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
    check('walls_seven_bottle_caps_total', count('ITEM_BOTTLE_CAP') == 7, 'caps=%d' % count('ITEM_BOTTLE_CAP'))
    # wall with full bag: pending until room
    reset_state(); setflag('FLAG_TANOBY_PRIZE_MONEAN', ) if False else None
    set_letters(bits(*CHAMBERS[1][1])); goto(CHAMBERS[1][0], 9, 2, 'UP')
    fillbag('ITEM_BOTTLE_CAP'); talk()
    check('wall_full_bag_pending', count('ITEM_BOTTLE_CAP') == 0 and flag('FLAG_TANOBY_PRIZE_LIPTOO') == 0, '')
    emptybag('ITEM_BOTTLE_CAP'); talk()
    check('wall_after_room_given', count('ITEM_BOTTLE_CAP') == 1 and flag('FLAG_TANOBY_PRIZE_LIPTOO') == 1, '')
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
    autopilot(False)
    t0 = time.time(); shotted = False                     # mash through the win text; screenshot the SHINY CHARM explanation
    while time.time() - t0 < 120:
        s = S()
        if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']:
            if time.time() - t0 > 3: break
            time.sleep(0.2); continue            # idle blip right after the battle: do NOT press A (the ash ball is in front of the player)
        if not shotted and "a SHINY CHARM. While" in sv4():
            time.sleep(0.5); shot(os.path.join(SHOTS, 'phantom_won_shiny_charm.png')); shotted = True
        tap(A, 0.2)
    settle()
    check('win_charm_text_shown', shotted, '')
    check('win_shiny_charm_given_once', count('ITEM_SHINY_CHARM') == 1 and flag('FLAG_TANOBY_CHARM_GIVEN') == 1, 'charm=%d' % count('ITEM_SHINY_CHARM'))
    check('win_defeated_flag', flag('FLAG_TANOBY_PHANTOM_DEFEATED') == 1 and flag('FLAG_TANOBY_PHANTOM_BATTLE') == 0, '')
    check('win_phantom_removed', flag('FLAG_TANOBY_HIDE_PHANTOM') == 1, '')
    check('win_ash_ball_visible_not_given', flag('FLAG_TANOBY_HIDE_ASH') == 0 and count('ITEM_SACRED_ASH') == 0, 'hide_ash=%d ash=%d' % (flag('FLAG_TANOBY_HIDE_ASH'), count('ITEM_SACRED_ASH')))
    shot(os.path.join(SHOTS, 'phantom_won_ash_ball.png'))
    # full bag: ash stays; then room: ash once
    fillbag('ITEM_SACRED_ASH'); command(3, FACE['UP']); talk()
    check('ash_full_bag_pending', count('ITEM_SACRED_ASH') == 0 and flag('FLAG_TANOBY_HIDE_ASH') == 0, '')
    emptybag('ITEM_SACRED_ASH'); command(3, FACE['UP']); talk()
    check('ash_given_once', count('ITEM_SACRED_ASH') == 1 and flag('FLAG_TANOBY_HIDE_ASH') == 1, 'ash=%d' % count('ITEM_SACRED_ASH'))
    check('charm_still_exactly_one', count('ITEM_SHINY_CHARM') == 1, 'charm=%d' % count('ITEM_SHINY_CHARM'))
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
    before = {f: flag(f) for f in ALLFLAGS}; fld = letters(); sash = count('ITEM_SACRED_ASH'); scharm = count('ITEM_SHINY_CHARM')
    command(9); time.sleep(3)
    check('save_ok', S()['res'][0] == 1, 'res=%d' % S()['res'][0])
    jt.stop(); time.sleep(2)
    jt.start(PORT, keep=True); boot()
    after = {f: flag(f) for f in ALLFLAGS}
    check('reload_flags_preserved', before == after, '%s' % {f: (before[f], after[f]) for f in ALLFLAGS if before[f] != after[f]})
    check('reload_bitfield_preserved', letters() == fld, '%#x vs %#x' % (letters(), fld))
    check('reload_ash_preserved', count('ITEM_SACRED_ASH') == sash, 'ash=%d' % count('ITEM_SACRED_ASH'))
    check('reload_charm_preserved', count('ITEM_SHINY_CHARM') == scharm == 1, 'charm=%d' % count('ITEM_SHINY_CHARM'))
    goto(VIA, 11, 14)
    check('reload_phantom_stays_gone', flag('FLAG_TANOBY_HIDE_PHANTOM') == 1 and flag('FLAG_TANOBY_HIDE_ASH') == 1, '')

# ======================================================================================================================
# Tanoby prize items: ABILITY CAPSULE / BOTTLE CAP / GOLD BOTTLE CAP / SHINY CHARM. The items are used through the real UI
# (bag -> USE -> party menu -> stat menu), state is read back through the test hook (cmds 80-92).
# ======================================================================================================================
AC, BC, GB, SC = 'ITEM_ABILITY_CAPSULE', 'ITEM_BOTTLE_CAP', 'ITEM_GOLD_BOTTLE_CAP', 'ITEM_SHINY_CHARM'
ROW_TO_IVFIELD = [0, 1, 2, 4, 5, 3]      # menu rows HP ATK DEF SP.ATK SP.DEF SPEED -> IV field order HP ATK DEF SPEED SPATK SPDEF
ROW_NAMES = ['HP', 'ATTACK', 'DEFENSE', 'SP_ATK', 'SP_DEF', 'SPEED']
def mon_info(slot=0):
    command(81, slot); r = S()['res']; return dict(num=r[0], ab=r[1], iv=r[2:8])
def mon_stats(slot=0): command(84, slot); return S()['res'][:6]
def sp_abilities(sp): command(85, val(sp)); r = S()['res']; return r[0], r[1]
def set_party(*species): command(43, *species)
def field_running(n=3, timeout=90):
    """True once the overworld hook is ticking again (menus do not run it) for n consecutive reads"""
    t0 = time.time(); k = 0
    while time.time() - t0 < timeout:
        t1 = S()['tick']; time.sleep(0.4); s = S()
        if s['tick'] != t1 and s['idle'] and not s['battle'] and s['magic'] == 0x4A545354:
            k += 1
            if k >= n: return True
        else:
            k = 0; tap(B, 0.3)
    raise RuntimeError('field did not come back')
def ui_use(item, pocket=0, row=None, shots=None):
    """bag -> item (index 0) -> USE -> party slot 0 [-> stat row] -> dismiss messages -> back in the field. shots = {'bag':path,'stat':path,'msg':path}"""
    shots = shots or {}
    command(86); give(item)
    command(80, pocket); time.sleep(2.5)
    if 'bag' in shots: shot(shots['bag'])
    tap(A, 0.9); tap(A, 1.0); time.sleep(3.0)            # context menu -> USE -> fade to the party menu
    tap(A, 1.2)                                          # slot 0
    if row is not None:
        time.sleep(0.8)
        if 'stat' in shots: shot(shots['stat'])
        for _ in range(row): tap(DOWN, 0.3)
        tap(A, 0.9)
    time.sleep(0.6)
    if 'msg' in shots: shot(shots['msg'])
    field_running()
def open_summary(path=None):
    command(87, 0); time.sleep(3.0); tap(RIGHT, 1.0); time.sleep(1.0)
    if path: shot(path)
    field_running()
def nonblack(path):
    from PIL import Image
    return Image.open(path).convert('L').getextrema()[1] > 60

def item_tests():
    from PIL import Image
    reset_state(); goto(EXT, 120, 12, 'UP')
    command(86)
    # ---- ability capsule
    p0, p1 = sp_abilities('SPECIES_RATTATA'); b0, b1 = sp_abilities('SPECIES_BULBASAUR')
    check('items_rattata_has_two_abilities_bulbasaur_one', p0 and p1 and p0 != p1 and b0 and (b1 == 0 or b1 == b0), 'rattata %d/%d bulba %d/%d' % (p0, p1, b0, b1))
    set_party(val('SPECIES_RATTATA')); command(91, 0, 0)
    m0 = mon_info(); check('capsule_pre_ability0', m0['num'] == 0 and m0['ab'] == p0, str(m0))
    ui_use(AC, shots={'bag': os.path.join(SHOTS, 'bag_ability_capsule.png'), 'msg': os.path.join(SHOTS, 'ability_capsule_result.png')})
    m1 = mon_info(); check('capsule_switches_0_to_1', m1['num'] == 1 and m1['ab'] == p1, str(m1))
    check('capsule_not_consumed', count(AC) == 1, 'ac=%d' % count(AC))
    ui_use(AC)
    m2 = mon_info(); check('capsule_switches_1_to_0', m2['num'] == 0 and m2['ab'] == p0, str(m2))
    check('capsule_not_consumed_again', count(AC) == 1, 'ac=%d' % count(AC))
    set_party(val('SPECIES_BULBASAUR')); mb = mon_info()
    ui_use(AC, shots={'msg': os.path.join(SHOTS, 'ability_capsule_no_effect.png')})
    mb2 = mon_info(); check('capsule_one_ability_no_change', mb2['num'] == mb['num'] and mb2['ab'] == mb['ab'] == b0, '%s -> %s' % (mb, mb2))
    check('capsule_one_ability_not_consumed', count(AC) == 1, 'ac=%d' % count(AC))
    # ---- bottle cap: every menu row sets exactly its IV, consumes one cap
    for row in range(6):
        set_party(val('SPECIES_PIDGEY')); command(82, 0, 0)
        st0 = mon_stats()
        shots = {}
        if row == 1:
            shots = {'bag': os.path.join(SHOTS, 'bag_bottle_cap.png'), 'stat': os.path.join(SHOTS, 'bottle_cap_stat_menu.png'), 'msg': os.path.join(SHOTS, 'bottle_cap_result.png')}
            open_summary(os.path.join(SHOTS, 'summary_before_bottle_cap.png'))
        ui_use(BC, row=row, shots=shots)
        if row == 1: open_summary(os.path.join(SHOTS, 'summary_after_bottle_cap.png'))
        m = mon_info(); want = [31 if i == ROW_TO_IVFIELD[row] else 0 for i in range(6)]
        check('bottle_cap_%s_sets_iv' % ROW_NAMES[row], m['iv'] == want, 'iv=%s want %s' % (m['iv'], want))
        check('bottle_cap_%s_consumed' % ROW_NAMES[row], count(BC) == 0, 'caps=%d' % count(BC))
        st1 = mon_stats()
        check('bottle_cap_%s_stats_recalculated' % ROW_NAMES[row], st1 != st0 and all(a >= b for a, b in zip(st1, st0)), '%s -> %s' % (st0, st1))
    # refuses at 31
    set_party(val('SPECIES_PIDGEY')); command(82, 0, 7); command(83, 0, 1, 31)
    st0 = mon_stats(); ui_use(BC, row=1, shots={'msg': os.path.join(SHOTS, 'bottle_cap_no_effect.png')})
    m = mon_info()
    check('bottle_cap_refused_at_31_iv_unchanged', m['iv'] == [7, 31, 7, 7, 7, 7] and mon_stats() == st0, 'iv=%s' % m['iv'])
    check('bottle_cap_refused_at_31_not_consumed', count(BC) == 1, 'caps=%d' % count(BC))
    # ---- gold bottle cap
    command(82, 0, 5); command(83, 0, 3, 0)
    ui_use(GB, shots={'bag': os.path.join(SHOTS, 'bag_gold_bottle_cap.png'), 'msg': os.path.join(SHOTS, 'gold_bottle_cap_result.png')})
    m = mon_info(); check('gold_bottle_cap_all_31', m['iv'] == [31] * 6, 'iv=%s' % m['iv'])
    check('gold_bottle_cap_consumed', count(GB) == 0, 'gb=%d' % count(GB))
    ui_use(GB)
    check('gold_bottle_cap_refused_when_all_31', mon_info()['iv'] == [31] * 6 and count(GB) == 1, 'gb=%d' % count(GB))
    # ---- bag screenshot for the key item
    command(86); give(SC); command(80, 1); time.sleep(2.5); shot(os.path.join(SHOTS, 'bag_shiny_charm.png')); tap(B, 0.5); field_running()
    check('shiny_charm_in_key_items_pocket', count(SC) == 1, '')
    for f in ['bag_ability_capsule', 'bag_bottle_cap', 'bag_gold_bottle_cap', 'bag_shiny_charm', 'bottle_cap_stat_menu', 'summary_before_bottle_cap', 'summary_after_bottle_cap', 'ability_capsule_no_effect', 'bottle_cap_no_effect', 'ability_capsule_result', 'bottle_cap_result', 'gold_bottle_cap_result']:
        check('shot_not_black_' + f, nonblack(os.path.join(SHOTS, f + '.png')), f)
    # ---- shiny charm odds
    command(86)
    def trials(n_k):
        k = 0
        for _ in range(n_k // 100):
            command(88, 100); k += S()['res'][0]
        return k
    base = trials(1000); check('shiny_no_charm_extra_rolls_0', S()['res'][1] == 0, '')
    give(SC); chm = trials(1000); check('shiny_charm_extra_rolls_2', S()['res'][1] == 2, '')
    check('shiny_odds_without_charm_1_in_8192', 80 <= base <= 170, 'base %d / 1M (expect ~122 = 8/65536)' % base)
    check('shiny_odds_with_charm_tripled', 290 <= chm <= 450 and 2.3 <= chm / max(base, 1) <= 4.2, 'charm %d / 1M (expect ~366), ratio %.2f' % (chm, chm / max(base, 1)))
    # deterministic: replay a seed whose Random32 draws are known; the charm keeps the first shiny among 3 draws (1 + 2 rerolls)
    for pat, w_charm, w_none in [(1, (1, 1), (1, 1)), (2, (1, 2), (0, 1)), (3, (1, 3), (0, 1)), (4, (0, 3), (0, 1)), (0, (0, 3), (0, 1))]:
        command(89, pat); r = S()['res']
        if not r[2]: check('shiny_seed_pattern_%d_found' % pat, False, 'no seed'); continue
        seed = (r[0], r[1])
        command(86); command(90, *seed); a = S()['res']
        command(86); give(SC); command(90, *seed); b = S()['res']
        check('shiny_pattern_%d_without_charm' % pat, (a[0], a[1]) == w_none and a[2] == 0, 'shiny=%d draw=%d' % (a[0], a[1]))
        check('shiny_pattern_%d_with_charm' % pat, (b[0], b[1]) == w_charm and b[2] == 2, 'shiny=%d draw=%d' % (b[0], b[1]))
    command(86); command(92); n0 = S()['res'][0]; give(SC); command(92); n1 = S()['res'][0]
    check('shiny_constrained_nature_path_ok', n0 == 300 and n1 == 300, 'without %d with charm %d (of 300)' % (n0, n1))

if __name__ == '__main__':
    jt.start(PORT); log('booting...'); boot(); command(1); time.sleep(1)
    try:
        body()
        item_tests()
    finally: jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
