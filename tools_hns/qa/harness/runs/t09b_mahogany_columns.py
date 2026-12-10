from qa import *
VR = val('VAR_ROCKET_ARC')
jt.start(2352)
try:
    jt.boot(); jt.command(1)
    for i in range(4): setflag(val('FLAG_BADGE_JOHTO_FIRST') + i)
    setflag('FLAG_SYS_GAME_CLEAR')
    for col in (4, 6, 2, 8, 1, 3, 7, 5):
        setvar(VR, 2)
        goto('MahoganyTown_Shop', col, 10, 'UP')
        hold(UP, 0.7)
        try: mash_idle(timeout=120)
        except Exception as e: log('mash', e)
        v = getvar(VR)
        check('mahogany_scene_from_col_%d' % col, v == 3 and count('ITEM_WHIRL_PADDLE') == 0, 'VAR_ROCKET_ARC=%d pos=%s paddle=%d' % (v, pos(), count('ITEM_WHIRL_PADDLE')))
finally:
    jt.stop()
