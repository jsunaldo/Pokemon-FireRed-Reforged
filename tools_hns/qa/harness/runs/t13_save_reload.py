from qa import *
import subprocess, shutil, struct
B1, JF, HF = fl('FLAG_BADGE01_GET'), fl('FLAG_BADGE_JOHTO_FIRST'), fl('FLAG_BADGE_HOENN_FIRST')
T = fl('FLAG_TIER_BASE'); X = fl('FLAGS_EXT_START') if False else 0x900
_TS, _TE, _TL = val('TRAINER_FLAGS_START', 'TRAINER_FLAGS_EXT_START', 'TRAINER_FLAGS_LEGACY_COUNT')
def tflag(i): return _TS + i if i < _TL else _TE + i - _TL
FLAGS = {'kanto_b1': B1, 'kanto_b5': B1 + 4, 'kanto_b8': B1 + 7, 'johto_b1': JF, 'johto_b3': JF + 2, 'johto_b8': JF + 7, 'hoenn_b1': HF, 'hoenn_b8': HF + 7,
         'tier_kanto3_g12': T + 2, 'tier_johto3_g123': T + 16 + 8 + 2, 'tier_hoenn2_g12': T + 32 + 1, 'e4r2': fl('FLAG_E4_ROUND2_CLEARED'),
         'johto_ticket': fl('FLAG_GOT_JOHTO_TICKET'), 'hoenn_ticket': fl('FLAG_GOT_HOENN_TICKET'), 'hoenn_hidden_104': fl('FLAG_HHID_ROUTE_104_SUPER_POTION'),
         'ext_1024': X + 1024, 'ext_1279': X + 1279, 'ext_1439': X + 1439, 'ext_beast848': X + 848, 'ext_rocket16': X + 16, 'ext_stamp912': X + 912,
         'ext_2047': X + 2047, 'sys_game_clear': fl('FLAG_SYS_GAME_CLEAR')}
VARS = {'VAR_ROCKET_ARC': 6, 'VAR_UI_JOHTO_FLY': 0x155, 'VAR_UI_HOENN_FLY': 0x0A0F}
TRN = {'kanto_legacy_300': 300, 'johto_route_1100': 1100, 'e4r2_koga_1301': val('TRAINER_E4R2_KOGA'), 'entei_guard_1550': 1550, 'raikou_1560': 1560, 'high_1599': 1599}
def verify(tag):
    bad = []
    for k, f in FLAGS.items():
        if getflag(f) != 1: bad.append('flag ' + k)
    for k, v in VARS.items():
        got = getvar(v)
        if got != VARS[k]: bad.append('var %s=%x' % (k, got))
    for k, t in TRN.items():
        if getflag(tflag(t)) != 1: bad.append('trainer ' + k)
    ctl = getflag(X + 1500)   # control flag never set
    if ctl: bad.append('control flag leaked')
    return bad
jt.start(2352)
try:
    jt.boot(); jt.command(1)
    goto('VioletCity', 39, 46)
    for k, f in FLAGS.items(): setflag(f)
    for k, v in VARS.items(): setvar(k, v)
    for k, t in TRN.items(): setflag(tflag(t))
    additem('ITEM_WHIRL_PADDLE'); additem('ITEM_RADIO_CARD_KEY')
    bad0 = verify('before')
    check('save_flags_set_before_save', not bad0, str(bad0))
    command(9); time.sleep(2); ok = S()['res'][0]
    log('TrySavingData result', ok)
    time.sleep(3)
    sav = H + '/test_2352.sav'; shutil.copy(sav, H + '/t13_saved.sav')
    check('save_succeeds', ok == 1, 'TrySavingData(SAVE_NORMAL) -> %d, sav %d bytes' % (ok, os.path.getsize(sav)))
finally:
    jt.stop()
time.sleep(2)
# reload in a fresh process with the saved .sav
shutil.copy(H + '/t13_saved.sav', H + '/test_2352.sav')
jt.start(2352, keep_sav=True)
try:
    s = jt.boot()
    m = mapname(s['group'], s['num']); log('reloaded into', m, s['x'], s['y'])
    check('reload_position_violet', m == 'VioletCity', '%s (%d,%d)' % (m, s['x'], s['y']))
    bad = verify('after')
    check('reload_flags_vars_trainers_persist', not bad, 'mismatches: %s' % bad)
    check('reload_items_persist', count('ITEM_WHIRL_PADDLE') == 1 and count('ITEM_RADIO_CARD_KEY') == 1, 'paddle %d card %d' % (count('ITEM_WHIRL_PADDLE'), count('ITEM_RADIO_CARD_KEY')))
    c = caps(); log('caps after reload', c)
    check('reload_badge_counts', c['kanto'] == 3 and c['johto'] == 3 and c['hoenn'] == 2, str(c))
finally:
    jt.stop()
