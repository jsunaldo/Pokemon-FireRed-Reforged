from common import *
jt.start(2352)
try:
    jt.boot(); post_e4()
    goto('VermilionCity', 23, 35, 'UP'); log(pos())
    tap(UP, 0.5); time.sleep(0.5); tap(UP, 0.5); time.sleep(1.5); shotn('t01_a_after_step'); log(pos(), S()['script'])
    tap(DOWN, 0.4); shotn('t01_b_menu_slateport'); tap(A, 0.5)
    for k in range(60):
        s_ = S(); m = mapname(s_['group'], s_['num'])
        if m.startswith('Slateport') and s_['idle']: break
        if m == 'VermilionCity' and k > 30: break
        time.sleep(1); 
        if k > 8: tap(A, 0.3)
    time.sleep(1.5); log('arrived', pos()); shotn('t01_c_arrive')
    check('t01_ship_arrive', pos()[0].startswith('Slateport'), str(pos()))
finally:
    jt.stop()
