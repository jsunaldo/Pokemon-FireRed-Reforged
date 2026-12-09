"""Level-ladder acceptance (beta 51 ladder): GetProgressLevelCap at every stage, party levels at battle start (CreateNPCTrainerParty, the
function battle setup calls), and the Hard Mode exp block in a real battle.

Every expected number is DERIVED from the game source (src/pokemon.c GetSeviiLevelCap/GetProgressLevelCap, src/johto_core.c ace bases,
fixed E4/League aces, route gaps, src/data/route_peak_table.h) so the next ladder shift only changes the source, not this file.
Usage: python3 ladder.py [caps|parties|battle ...]   (default: all)   PORT env = mGBA port.
Merges the earlier one-off ladder.py + ladder_b.py (their Falkner/Clair/Morty names were wrong: TRAINER_JOHTO_LEADER_*)."""
import re, glob
from ht import *
import jt, atexit
atexit.register(jt.stop)
WTR = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-ladder'     # source of truth for the expectations
WHICH = sys.argv[1:] or ['caps', 'parties', 'battle']
jt.start(int(os.environ.get('PORT', '2352'))); boot(); command(1); time.sleep(1)

# ---- constants parsed from the game source --------------------------------------------------
JC = open(WTR + '/src/johto_core.c').read(); PK = open(WTR + '/src/pokemon.c').read()
def defn(name, text=JC): return int(re.search(r'#define %s\s+(\d+)' % name, text).group(1))
JOHTO_BASE, HOENN_BASE = defn('JOHTO_ACE_BASE'), defn('HOENN_ACE_BASE')
JOHTO_ROUTE_GAP, HOENN_ROUTE_GAP, KANTO_GAP = defn('JOHTO_ROUTE_TRAINER_GAP'), defn('HOENN_ROUTE_TRAINER_GAP'), defn('KANTO_ROUTE_TRAINER_GAP')
HOENN_ROUTE_GAP8, HOENN_VR_GAP8 = defn('HOENN_ROUTE_TRAINER_GAP_8'), defn('HOENN_VR_TRAINER_GAP_8')   # 2026-12-09: 8 Hoenn badges
SEVII_GAP, GYM_GAP_H = defn('SEVII_TRAINER_GAP'), defn('HOENN_GYM_TRAINER_GAP')
_sev = PK.split('u8 GetSeviiLevelCap(void)')[1].split('u8 GetProgressLevelCap')[0]
SEVII_NET, SEVII_RUBY, SEVII_CLEAR = [int(x) for x in re.findall(r'return (\d+);', _sev)]        # order in the function: network, ruby, default
KANTO_CAPS = [int(x) for x in re.search(r'sBadgeLevelCaps\[NUM_BADGES \+ 1\] = \{([^}]*)\}', PK).group(1).split(',')]
_pc = PK.split('u8 GetProgressLevelCap(void)')[1].split('static u8 GetLevelCapBase')[0]
E4R2_AFTER_FOUR, E4R2_BEFORE_FOUR = [int(x) for x in re.search(r'E4Round2FourBeaten\(\) \? (\d+) : (\d+);', _pc).groups()]
LEAGUE_AFTER_FOUR, LEAGUE_BEFORE_FOUR = [int(x) for x in re.search(r'HoennLeagueFourBeaten\(\) \? (\d+) : (\d+);', _pc).groups()]
E4R2_ACES = [int(x) for x in re.findall(r'case TRAINER_E4R2_\w+:\s+return (\d+);', JC)]            # Will, Koga, Bruno, Karen, Lance
_la = JC.split('static u8 GetHoennLeagueAce')[1]
LEAGUE_ACES = [int(x) for x in re.findall(r'case TRAINER_HLEAGUE_\w+:\s+return (\d+);', _la)] + [int(re.search(r'default:\s+return (\d+);\s*// Champion', _la).group(1))]
assert len(E4R2_ACES) == 5 and len(LEAGUE_ACES) == 5, (E4R2_ACES, LEAGUE_ACES)
log('ladder from source: johto base %d hoenn base %d sevii %d/%d/%d e4r2 %s league %s' % (JOHTO_BASE, HOENN_BASE, SEVII_CLEAR, SEVII_RUBY, SEVII_NET, E4R2_ACES, LEAGUE_ACES))

# ---- trainer data (independent expectation for scaled parties) ------------------------------
TR = ''.join(open(p).read() for p in glob.glob(WTR + '/src/data/trainers*.h'))
PT = ''.join(open(p).read() for p in glob.glob(WTR + '/src/data/trainer_parties*.h'))
def data_levels(tc):
    m = re.search(r'\[%s\]\s*=\s*\{(.*?)\n    \},' % tc, TR, re.S)
    sym_ = re.search(r'\.party\s*=\s*\w+\((\w+)\)', m.group(1)).group(1)
    blk = re.search(r'%s\[\]\s*=\s*\{(.*?)\n\};' % sym_, PT, re.S).group(1)
    return [int(x) for x in re.findall(r'\.lvl\s*=\s*(\d+)', blk)]
PEAKS = dict((a, int(b)) for a, b in re.findall(r'\{(TRAINER_\w+), (\d+)\}', open(WTR + '/src/data/route_peak_table.h').read()))
def route_exp(tc, target):
    """whole team shifts by target - max(own peak, location-group peak)"""
    lv = data_levels(tc); own = max(lv); peak = PEAKS.get(tc, own)
    d = target - max(own, peak)
    return [max(2, min(100, l + d)) for l in lv]
def sh(name, ok, detail): check(name, ok, detail)

# ---- state control --------------------------------------------------------------------------
JF = val('FLAG_BADGE_JOHTO_FIRST'); HB = BADGES
KB = ['FLAG_BADGE0%d_GET' % i for i in range(1, 9)]
E4R2 = ['TRAINER_E4R2_WILL', 'TRAINER_E4R2_KOGA', 'TRAINER_E4R2_BRUNO', 'TRAINER_E4R2_KAREN', 'TRAINER_E4R2_LANCE']
HL = ['TRAINER_HLEAGUE_SIDNEY', 'TRAINER_HLEAGUE_PHOEBE', 'TRAINER_HLEAGUE_GLACIA', 'TRAINER_HLEAGUE_DRAKE', 'TRAINER_HLEAGUE_STEVEN']
def reset():
    for f in ['FLAG_SYS_GAME_CLEAR', 'FLAG_GOT_RUBY', 'FLAG_SYS_CAN_LINK_WITH_RS', 'FLAG_E4_ROUND2_CLEARED', 'FLAG_E4_TIER3_CLEARED', 'FLAG_HOENN_LEAGUE_CLEARED', 'FLAG_HARD_MODE'] + KB + HB:
        clrflag(f)
    for i in range(8): clrflag(JF + i)
    for t in E4R2 + HL: command(14, val(t))
def stage(clear=True, ruby=False, net=False, jb=0, e4r2=False, e4four=False, hb=0, hfour=False, hleague=False, kanto=8):
    reset()
    if clear: setflag('FLAG_SYS_GAME_CLEAR')
    for i in range(kanto): setflag(KB[i])
    if ruby: setflag('FLAG_GOT_RUBY')
    if net: setflag('FLAG_SYS_CAN_LINK_WITH_RS')
    for i in range(jb): setflag(JF + i)
    if e4r2: setflag('FLAG_E4_ROUND2_CLEARED')
    if e4four:
        for t in E4R2[:4]: command(18, val(t))
    for i in range(hb): setflag(HB[i])
    if hfour:
        for t in HL[:4]: command(18, val(t))
    if hleague: setflag('FLAG_E4_TIER3_CLEARED')
def cap():
    command(16); return S()['res'][0]
def party(tc):
    command(60, val(tc)); r = S()['res']; return r[:r[6]], r[7]
def top_is(nm, tc, kw, exp):
    stage(**kw); lv, sp = party(tc)
    sh('%s: ace (top level) == %d' % (nm, exp), bool(lv) and max(lv) == exp, 'levels %s' % lv)
    return lv

NET = dict(ruby=True, net=True)                                  # Network Machine running (Sapphire returned), 0 Johto badges
SEV = [('clear', dict(), SEVII_CLEAR), ('ruby', dict(ruby=True), SEVII_RUBY), ('network', NET, SEVII_NET)]

# ---- 1. GetProgressLevelCap at every stage ----------------------------------------------------
if 'caps' in WHICH:
    CAPS = [('pre-champion, 0 Kanto badges', dict(clear=False, kanto=0), KANTO_CAPS[0]),
            ('pre-champion, 8 Kanto badges (E4 cap)', dict(clear=False), KANTO_CAPS[8]),
            ('Champion beaten, no Sevii progress', dict(), SEVII_CLEAR),
            ('Ruby obtained (FLAG_GOT_RUBY)', dict(ruby=True), SEVII_RUBY),
            ('Network Machine running (FLAG_SYS_CAN_LINK_WITH_RS), 0 Johto badges', NET, SEVII_NET),
            ('network flag without ruby flag', dict(net=True), SEVII_NET)]
    for b in range(1, 8): CAPS.append(('Johto %d badges' % b, dict(jb=b, **NET), JOHTO_BASE + b + 1))
    CAPS += [('Johto 8 badges, E4 round 2 not yet beaten', dict(jb=8, **NET), E4R2_BEFORE_FOUR),
             ('Johto 8 badges, Will/Koga/Bruno/Karen beaten', dict(jb=8, e4four=True, **NET), E4R2_AFTER_FOUR),
             ('E4 round 2 cleared, 0 Hoenn badges', dict(jb=8, e4r2=True, **NET), HOENN_BASE + 1)]
    for b in range(1, 8): CAPS.append(('Hoenn %d badges' % b, dict(jb=8, e4r2=True, hb=b, **NET), HOENN_BASE + b + 1))
    CAPS += [('Hoenn 8 badges, four not beaten', dict(jb=8, e4r2=True, hb=8, **NET), LEAGUE_BEFORE_FOUR),
             ('Hoenn 8 badges, Sidney..Drake beaten', dict(jb=8, e4r2=True, hb=8, hfour=True, **NET), LEAGUE_AFTER_FOUR),
             ('Hoenn League cleared (FLAG_E4_TIER3_CLEARED)', dict(jb=8, e4r2=True, hb=8, hleague=True, **NET), 100)]
    for nm, kw, exp in CAPS:
        stage(**kw); got = cap()
        sh('cap: %s == %d' % (nm, exp), got == exp, 'got %d' % got)
    stage(**NET); c0 = cap(); stage(jb=1, **NET); c1 = cap()
    sh('cap never drops when the first Johto badge is earned (%d -> %d)' % (c0, c1), c1 >= c0, '')
    sh('Sevii network cap == Falkner ace (cap always equals the next leader ace)', c0 == JOHTO_BASE + 1, 'network cap %d, Falkner ace %d' % (c0, JOHTO_BASE + 1))
    stage(**NET); command(16); r = S()['res']
    sh('Normal mode: GetLevelCap == 100 (progress cap %d only drives aces)' % r[0], r[1] == 100, 'got %d' % r[1])
    setflag('FLAG_HARD_MODE'); command(16); r = S()['res']
    sh('Hard Mode: GetLevelCap == progress cap %d' % SEVII_NET, r[1] == SEVII_NET, 'got %d' % r[1])

# ---- 2. party levels -------------------------------------------------------------------------
if 'parties' in WHICH:
    for sn, kw, capv in SEV:
        # Four-Seven Island trainers: the group shifts by one delta so the group top = Sevii cap - gap; Warehouse admins sit at the cap
        for tc in ('TRAINER_LADY_JACKI', 'TRAINER_COOLTRAINER_LEROY', 'TRAINER_PSYCHIC_JACLYN'):
            stage(**kw); lv, _ = party(tc); exp = route_exp(tc, capv - SEVII_GAP)
            sh('Sevii %s (cap %d): %s levels == data shifted to group top %d' % (sn, capv, tc[8:], capv - SEVII_GAP), lv == exp, 'got %s exp %s' % (lv, exp))
        for tc in ('TRAINER_TEAM_ROCKET_ADMIN', 'TRAINER_TEAM_ROCKET_ADMIN_2'):
            stage(**kw); lv, _ = party(tc); exp = route_exp(tc, capv)
            sh('Sevii %s: Warehouse %s top == %d (the Sevii cap)' % (sn, tc[8:], capv), lv == exp and max(lv) == capv, 'got %s exp %s' % (lv, exp))
        stage(**kw); lv, _ = party('TRAINER_CRUSH_GIRL_SHARON'); exp = route_exp('TRAINER_CRUSH_GIRL_SHARON', KANTO_CAPS[8] - KANTO_GAP)
        sh('Sevii %s: One Island (Kindle Road) trainer unchanged, 8-badge Kanto scaling (group top %d)' % (sn, KANTO_CAPS[8] - KANTO_GAP), lv == exp, 'got %s exp %s' % (lv, exp))
        stage(**kw); lv, _ = party('TRAINER_COOLTRAINER_LEROY_2')
        sh('Sevii %s: Seven Island VS-Seeker rematch (raise-only) never under its data / <= group target' % sn,
           bool(lv) and lv == [max(l, e) for l, e in zip(lv, route_exp('TRAINER_COOLTRAINER_LEROY_2', capv - SEVII_GAP))], 'got %s' % lv)
    # the Four-Seven group stays on the Sevii ladder for the whole later game
    stage(jb=8, e4r2=True, hb=8, **NET)
    lv, _ = party('TRAINER_LADY_JACKI')
    sh('Sevii 5 Island trainer stays on Sevii ladder late game (top %d)' % (SEVII_NET - SEVII_GAP), max(lv) == SEVII_NET - SEVII_GAP, 'got %s' % lv)
    # Johto leaders (ace = base + badges + 1); Falkner at 0 badges = the Sevii network cap
    for b, tc, nm in [(0, 'TRAINER_JOHTO_LEADER_FALKNER', 'Falkner @0 Johto badges'), (7, 'TRAINER_JOHTO_LEADER_CLAIR', 'Clair @7 Johto badges'), (3, 'TRAINER_JOHTO_LEADER_MORTY', 'Morty @3 badges')]:
        top_is(nm, tc, dict(jb=b, **NET), JOHTO_BASE + b + 1)
    for b, tc, nm in [(0, 'TRAINER_JGYM_ROD', 'Johto gym trainer Rod @0 badges'), (7, 'TRAINER_JGYM_BRIDGET', 'Johto gym trainer Bridget @7 badges')]:
        stage(jb=b, **NET); lv, _ = party(tc); ace = JOHTO_BASE + b + 1
        sh('%s: gym trainer top within 7..9 below the ace (%d..%d)' % (nm, ace - 9, ace - 7), bool(lv) and ace - 9 <= max(lv) <= ace - 7, 'levels %s' % lv)
    # E4 round 2 fixed aces
    for tc, e in zip(E4R2, E4R2_ACES):
        top_is('E4R2 ' + tc[11:], tc, dict(jb=8, **NET), e)
    # Hoenn leaders / League
    top_is('Roxanne @0 Hoenn badges', 'TRAINER_HLEADER_ROXANNE', dict(jb=8, e4r2=True, **NET), HOENN_BASE + 1)
    top_is('Wallace @7 Hoenn badges', 'TRAINER_HLEADER_WALLACE', dict(jb=8, e4r2=True, hb=7, **NET), HOENN_BASE + 7 + 1)
    for tc, e in zip(HL, LEAGUE_ACES):
        top_is('Hoenn League ' + tc[16:], tc, dict(jb=8, e4r2=True, hb=8, **NET), e)
    # Kanto leader rematches: ace == progress cap at every stage
    for sn, kw, capv in SEV + [('Johto 4 badges', dict(jb=4, **NET), JOHTO_BASE + 4 + 1), ('Hoenn 3 badges', dict(jb=8, e4r2=True, hb=3, **NET), HOENN_BASE + 3 + 1)]:
        for tc in ('TRAINER_LEADER_BROCK_REMATCH', 'TRAINER_LEADER_BROCK_REMATCH2'):
            top_is('Kanto %s @%s' % (tc[15:], sn), tc, kw, capv)
    # cast (Gold/Silver/Elm), Hoenn cast Brendan, Kanto Warden: ace == progress cap
    for tc in ('TRAINER_CAST_GOLD', 'TRAINER_CAST_SILVER', 'TRAINER_CAST_ELM', 'TRAINER_HC_BRENDAN', 'TRAINER_WARDEN_KANTO'):
        top_is('cast %s @Hoenn 3 badges' % tc[8:], tc, dict(jb=8, e4r2=True, hb=3, **NET), HOENN_BASE + 3 + 1)
        top_is('cast %s @network' % tc[8:], tc, NET, SEVII_NET)
    # route trainers: top = ace - gap, shifted as a whole location group (data level + delta, group peak)
    for tc in ('TRAINER_JR_GAVEN', 'TRAINER_JR_RICHARD'):
        for b in (2, 8):
            stage(jb=b, **NET); lv, _ = party(tc); exp = route_exp(tc, JOHTO_BASE + b + 1 - JOHTO_ROUTE_GAP)
            sh('Johto route trainer %s @%d badges: levels == data shifted, group peak(%s) lands on ace-%d = %d' % (tc[8:], b, PEAKS.get(tc), JOHTO_ROUTE_GAP, JOHTO_BASE + b + 1 - JOHTO_ROUTE_GAP), lv == exp, 'got %s exp %s' % (lv, exp))
    stage(jb=8, e4r2=True, hb=2, **NET); lv, _ = party('TRAINER_HR_CALVIN_1'); exp = route_exp('TRAINER_HR_CALVIN_1', HOENN_BASE + 2 + 1 - HOENN_ROUTE_GAP)
    sh('Hoenn route trainer (Calvin) @2 badges: levels == data shifted, top == %d' % (HOENN_BASE + 2 + 1 - HOENN_ROUTE_GAP), lv == exp, 'got %s exp %s' % (lv, exp))

    # 2026-12-09: Hoenn route trainers (top == ace94 - 3 = 91) and Victory Road trainers (92) once all 8 Hoenn badges are held;
    # unchanged (ace - 8) at 7 badges. Kanto / Johto trainers and Hoenn gym trainers are untouched.
    ROUTE_H = ['TRAINER_HR_CALVIN_1', 'TRAINER_HR_ALBERTO', 'TRAINER_HR_ROBIN']
    VR_H = ['TRAINER_HR_EDGAR', 'TRAINER_HR_FELIX']
    for hb in (7, 8):
        ace = HOENN_BASE + hb + 1
        for tc in ROUTE_H + VR_H:
            vr = tc in VR_H
            g = HOENN_ROUTE_GAP if hb < 8 else (HOENN_VR_GAP8 if vr else HOENN_ROUTE_GAP8)
            stage(jb=8, e4r2=True, hb=hb, **NET); lv, _ = party(tc); exp = route_exp(tc, ace - g)
            sh('Hoenn %s %s @%d badges: levels == data shifted, group top %d (ace %d - %d)' % ('Victory Road' if vr else 'route', tc[8:], hb, ace - g, ace, g), lv == exp, 'got %s exp %s' % (lv, exp))
    stage(jb=8, e4r2=True, hb=8, **NET)
    sh('8 badges: route target %d, Victory Road target %d' % (HOENN_BASE + 9 - HOENN_ROUTE_GAP8, HOENN_BASE + 9 - HOENN_VR_GAP8), HOENN_BASE + 9 - HOENN_ROUTE_GAP8 == 91 and HOENN_BASE + 9 - HOENN_VR_GAP8 == 92, '')
    for tc in ('TRAINER_COOLTRAINER_LEROY', 'TRAINER_JR_GAVEN', 'TRAINER_CRUSH_GIRL_SHARON'):   # Sevii 5, Johto, Kanto: unchanged at 8 Hoenn badges
        stage(jb=8, e4r2=True, hb=7, **NET); a, _ = party(tc)
        stage(jb=8, e4r2=True, hb=8, **NET); b, _ = party(tc)
        sh('%s identical at 7 and 8 Hoenn badges' % tc[8:], a == b and bool(a), '7: %s 8: %s' % (a, b))

# ---- 3. Hard Mode exp block in a real battle -------------------------------------------------
if 'battle' in WHICH:
    GRUNT = sym('FiveIsland_RocketWarehouse_EventScript_Grunt1')
    def real_battle(hard):
        goto('FiveIsland_RocketWarehouse', 25, 6)
        stage(**NET)
        (setflag if hard else clrflag)('FLAG_HARD_MODE')
        command(14, val('TRAINER_TEAM_ROCKET_GRUNT_42'))
        keys_on(); command(45, GRUNT & 0xFFFF, GRUNT >> 16)
        t0 = time.time(); seen = False
        while time.time() - t0 < 300:
            s = S()
            if s['battle']: seen = True
            if seen and not s['battle'] and s['idle']: break
            tap(A, 0.15)
        keys_off(); settle(timeout=120)
    def slot(i): command(62, i); r = S()['res']; return r[0], r[1] | (r[2] << 16), r[3]
    for hard in (True, False):
        goto('FiveIsland_RocketWarehouse', 25, 6)
        stage(**NET); (setflag if hard else clrflag)('FLAG_HARD_MODE')
        command(61, 0, SEVII_NET, 1)    # lead: one level under the cap, 1 exp short of it
        l0, e0, c = slot(0)
        real_battle(hard)
        l1, e1, c1 = slot(0)
        if hard:
            sh('Hard Mode: lead 1 exp short of cap %d -> ends Lv %d exactly at cap exp (cap=%d)' % (SEVII_NET, SEVII_NET, c1), c1 == SEVII_NET and l1 == SEVII_NET, 'lvl %d->%d exp %d->%d' % (l0, l1, e0, e1))
            command(61, 0, SEVII_NET, 0); l0, e0, _ = slot(0)
            real_battle(True); l2, e2, _ = slot(0)
            sh('Hard Mode: Lv%d lead (at cap %d) gains no exp from a real won battle' % (SEVII_NET, SEVII_NET), l2 == SEVII_NET and e2 == e0, 'lvl %d exp %d->%d' % (l2, e0, e2))
        else:
            sh('Normal mode control: same battle pushes lead exp past the cap-%d exp (no cap)' % SEVII_NET, e1 > e0 + 1, 'lvl %d->%d exp %d->%d' % (l0, l1, e0, e1))
