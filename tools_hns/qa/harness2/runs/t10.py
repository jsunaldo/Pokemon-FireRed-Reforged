from common import *
def run_frames(label, n=300):
    t0 = S()['tick']; t = time.time()
    while time.time() - t < 90:
        s = S()
        if s['magic'] != 0x4A545354: break
        if s['tick'] - t0 >= n: break
        time.sleep(0.3)
    s = S(); ok = s['magic'] == 0x4A545354 and s['tick'] - t0 >= n
    return ok, s['tick'] - t0
jt.start(2352)
try:
    jt.boot(); post_e4(); hoenn_badges(7)
    for (m, x, y) in (('LilycoveCity', 24, 15), ('MauvilleCity', 22, 6), ('FortreeCity', 5, 7), ('MossdeepCity', 28, 17)):
        goto(m, x, y)
        ok, n = run_frames(m); p = pos()
        shotn('t10_' + m)
        check('t10_' + m, ok and p[0] == m, '%s: %d frames, still in %s at (%d,%d)' % ('ran', n, p[0], p[1], p[2]))
    # Sootopolis via Steven's flight setup
    clrflag('FLAG_HCAST_STEVEN_MET')
    goto('MossdeepCity_StevensHouse', 5, 6, 'UP')
    s = S(); log('house', pos())
    t0 = time.time(); 
    from_obj = None
    for k in range(40):
        tap(A, 0.5)
        if mapname(S()['group'], S()['num']) == 'SootopolisCity': break
    time.sleep(1)
    wait_idle(); p = pos(); log('after steven', p); shotn('t10_Sootopolis_flight')
    ok, n = run_frames('Sootopolis')
    check('t10_SootopolisCity_via_Steven', p[0] == 'SootopolisCity' and ok, 'arrived %s (%d,%d); %d frames' % (p[0], p[1], p[2], n))
finally:
    jt.stop()
