from qa import *
jt.start(2352)
try:
    jt.boot(); jt.command(1)
    # ---- 6. Bill's text
    goto('GoldenrodCity_BillsHouse', 4, 4, 'RIGHT')
    tap(A, 0.5)
    t0 = time.time(); txt = ''
    while time.time() - t0 < 20 and 'EEVEE' not in txt:
        time.sleep(0.4); txt = sv4full()
    log('BILL BUFFER: ' + txt.replace('\n', '|'))
    check('bill_text_has_route37_eevee', 'ROUTE 37' in txt and 'EEVEE' in txt and 'Wild EEVEE' in txt, txt[-160:])
    mash_until(lambda s: s['idle'], A, 60, 0.4)
    # ---- 5. Porygon prize
    additem('ITEM_COIN_CASE'); setflag('FLAG_GOT_COIN_CASE'); command(21, 1000)
    n0 = count_species(val('SPECIES_PORYGON') if False else 137)
    c0 = coins(); p0 = party()
    goto('GoldenrodCity_GameCorner', 16, 3, 'UP')
    tap(A, 0.4)
    t0 = time.time(); texts = []
    while time.time() - t0 < 90:
        s = S()
        if s['idle'] and time.time() - t0 > 4: break
        t = sv4full()
        if not texts or texts[-1] != t: texts.append(t)
        if 'nickname' in t.lower(): tap(B, 0.4)
        else: tap(A, 0.4)
    for t in texts: log('PRIZE TEXT: ' + t.replace('\n', '|'))
    wait_idle(timeout=60)
    c1 = coins(); n1 = count_species(137); p1 = party()
    check('porygon_prize_given', n1[0] + n1[1] == n0[0] + n0[1] + 1, 'porygon party/pc before %s after %s; party before %s after %s' % (n0, n1, p0, p1))
    check('porygon_coins_deducted', c1 == c0 - 800, 'coins %d -> %d' % (c0, c1))
    # not enough coins -> nothing given
    command(21, 100)
    tap(A, 0.4); t0 = time.time()
    while time.time() - t0 < 40:
        s = S()
        if s['idle'] and time.time() - t0 > 4: break
        tap(A, 0.4)
    wait_idle(timeout=60)
    n2 = count_species(137); c2 = coins()
    check('porygon_not_enough_coins_no_give', n2 == n1 and c2 == 100, 'porygon %s coins %d' % (n2, c2))
finally:
    jt.stop()
