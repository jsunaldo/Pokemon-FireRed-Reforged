from qa import *
import re
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-qa'
PT = open(WT + '/src/data/trainer_parties_johto_cast.h').read()
def data_levels(party):
    m = re.search(party + r'\[\] = \{(.*?)\n\};', PT, re.S)
    return [int(x) for x in re.findall(r'\.lvl = (\d+)', m.group(1))]
def expected(party, cap):
    lv = data_levels(party); peak = max(lv)
    return [max(2, min(100, cap - (peak - l))) for l in lv]
B1, JF, HARD = fl('FLAG_BADGE01_GET', 'FLAG_BADGE_JOHTO_FIRST', 'FLAG_HARD_MODE')
def set_prog(kanto, johto):
    for i in range(8):
        (setflag if i < kanto else clrflag)(B1 + i)
        (setflag if i < johto else clrflag)(JF + i)
def battle(mapname, pos, face):
    wait_idle(); command(1)
    goto(mapname, pos[0], pos[1], face)
    command(3, FACE[face]); tap(A, 0.3)
    t0 = time.time(); s = S()
    while not s['battle'] and time.time() - t0 < 60:
        tap(A, 0.3); s = S()
    time.sleep(1.0); s = S()
    if not s['battle']: return None
    lv = [s['eFirst'][i] for i in range(6) if s['eSp'][i]]
    sp = [s['eSp'][i] for i in range(6) if s['eSp'][i]]
    finish_battle()
    return lv, sp
NPCS = [('GOLD', 'AzaleaTown', (52, 9), 'RIGHT', 'sParty_CastGold'), ('SILVER', 'DragonsDen_Cavern', (24, 48), 'UP', 'sParty_CastSilver'),
        ('ELM', 'NewBarkTown_Lab', (6, 4), 'UP', 'sParty_CastElm')]
jt.start(2352)
try:
    jt.boot(); jt.command(1)
    clrflag(HARD); setflag('FLAG_SYS_GAME_CLEAR')
    for (kanto, johto, label) in ((8, 0, 'progA'), (8, 5, 'progB')):
        set_prog(kanto, johto)
        c = caps(); log('caps', label, c)
        check('normal_mode_caps_' + label, c['levelcap'] == 100 and c['progress'] == (66 if johto == 0 else 71), str(c))
        for (n, mp, pos, face, party) in NPCS:
            tid = val('TRAINER_CAST_' + n)
            clrflag('FLAG_CAST_%s_COOLDOWN' % n); clrflag('FLAG_CAST_%s_MET' % n)
            r = battle(mp, pos, face)
            cap = caps(tid)['progress']
            ok = r is not None and r[0] == expected(party, cap) and max(r[0]) == cap
            check('%s_ace_at_progress_%s_cap%d' % (n, label, cap), ok, 'got %s expected %s species %s' % (r and r[0], expected(party, cap), r and r[1]))
finally:
    jt.stop()
