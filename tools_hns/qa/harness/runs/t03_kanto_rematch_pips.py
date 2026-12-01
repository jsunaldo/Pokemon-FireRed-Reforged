import faulthandler, sys
faulthandler.dump_traceback_later(100, repeat=True, file=open("/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/qa/fh.txt","w"))
from qa import *
B1, T = fl('FLAG_BADGE01_GET','FLAG_TIER_BASE')
G12 = lambda n: T + n
G123 = lambda n: T + 8 + n
SC = [('PewterCity_Gym_EventScript_BrockRematch', 0, 'Brock'), ('CeruleanCity_Gym_EventScript_MistyRematch', 1, 'Misty'),
      ('VermilionCity_Gym_EventScript_LtSurgeRematch', 2, 'Surge'), ('CeladonCity_Gym_EventScript_ErikaRematch', 3, 'Erika'),
      ('SaffronCity_Gym_EventScript_SabrinaRematch', 5, 'Sabrina'), ('CinnabarIsland_Gym_EventScript_BlaineRematch', 6, 'Blaine')]
def run_rematch(label, check_flag):
    log("run", label)
    wait_idle(); command(1)
    runscript(label)
    t0 = time.time(); lv = None
    while time.time() - t0 < 240:
        s = S()
        if s['battle']:
            lv = [x for x in s['eFirst'] if x]; finish_battle(); continue
        watch(check_flag); time.sleep(0.3)
        if int(time.time()) % 10 == 0: log("  st", s["battle"], s["idle"], s["script"], script_where(), wres(), mapname_of(s) if False else "")
        if wres()[0] and s["idle"]: return lv
        if not s["idle"]: tap(A, 0.3)
        else: time.sleep(0.3)
    raise RuntimeError('rematch timeout')
jt.start(2352)
try:
    jt.boot(); jt.command(1)
    goto('PewterCity_Gym', 5, 10)
    for i in range(8): setflag(B1 + i)
    setflag('FLAG_SYS_GAME_CLEAR')
    for label, n, nm in SC:
        log('begin', nm)
        clrflag(G12(n)); clrflag(G123(n))
        lv = run_rematch(label, G12(n))
        check('rematch_G12_' + nm, getflag(G12(n)) and not getflag(G123(n)), 'levels %s caps %s' % (lv, caps()))
    setflag('FLAG_E4_ROUND2_CLEARED')
    for label, n, nm in SC:
        lv = run_rematch(label, G123(n))
        check('rematch_G123_' + nm, getflag(G123(n)), 'levels %s caps %s' % (lv, caps()))
    # card shot with Johto/Hoenn tickets off -> Kanto only
    command(10); time.sleep(3.5)
    shotn('7_card_after_rematches')
    to_field()
finally:
    jt.stop()
