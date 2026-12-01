from qa import *
jt.start(2352)
try:
    jt.boot(); jt.command(1)
    # Kanto hidden item (renewable Route 20 Stardust) -- also exercises the widened packing on a vanilla flag
    fK = fl('FLAG_HIDDEN_ITEM_ROUTE20_STARDUST'); fH = fl('FLAG_HHID_ROUTE_104_SUPER_POTION')
    log('flags kanto %d hoenn %d (0x%x)' % (fK, fH, fH))
    clrflag(fK); clrflag(fH)
    n0 = count('ITEM_STARDUST')
    goto('Route20', 23, 7, 'UP'); tap(A, 0.4)
    txt = ''
    t0 = time.time()
    while time.time() - t0 < 30 and not S()['idle']: tap(A, 0.3)
    mash_idle(60)
    n1 = count('ITEM_STARDUST'); fl1 = getflag(fK)
    check('hidden_kanto_route20_stardust', n1 == n0 + 1 and fl1 == 1, 'stardust %d -> %d, flag %d' % (n0, n1, fl1))
    # second press: nothing
    tap(A, 0.4); mash_idle(30); n2 = count('ITEM_STARDUST')
    check('hidden_kanto_not_repeatable', n2 == n1, 'stardust %d' % n2)
    # Hoenn hidden item
    h0 = count('ITEM_SUPER_POTION')
    goto('Route104', 7, 7, 'UP'); tap(A, 0.4)
    t0 = time.time()
    while time.time() - t0 < 30 and not S()['idle']: tap(A, 0.3)
    mash_idle(60)
    h1 = count('ITEM_SUPER_POTION'); fh1 = getflag(fH)
    check('hidden_hoenn_route104_super_potion', h1 == h0 + 1 and fh1 == 1, 'super potion %d -> %d, flag %d' % (h0, h1, fh1))
    # renewable: with the step counter at 1500 each Route 20 entry re-rolls; the Stardust (uncommon) must come back at least once in 25 tries
    back = None
    for i in range(25):
        setvar('VAR_RENEWABLE_ITEM_STEP_COUNTER', 1500)
        goto('Route20', 23, 8, 'UP')
        if getflag(fK) == 0: back = i; break
    check('hidden_kanto_renewable_still_renews', back is not None, 'Stardust flag cleared on entry %s of 25' % back)
    if back is not None:
        n3 = count('ITEM_STARDUST'); goto('Route20', 23, 7, 'UP'); tap(A, 0.4); mash_idle(60)
        check('hidden_kanto_renewed_pickup', count('ITEM_STARDUST') == n3 + 1, 'stardust %d -> %d' % (n3, count('ITEM_STARDUST')))
finally:
    jt.stop()
