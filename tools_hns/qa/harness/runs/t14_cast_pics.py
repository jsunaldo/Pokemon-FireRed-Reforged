from qa import *
B1, JF, HARD = fl('FLAG_BADGE01_GET', 'FLAG_BADGE_JOHTO_FIRST', 'FLAG_HARD_MODE')
NPCS = [('GOLD', 'AzaleaTown', (52, 9), 'RIGHT'), ('SILVER', 'DragonsDen_Cavern', (24, 48), 'UP'), ('ELM', 'NewBarkTown_Lab', (6, 4), 'UP')]
jt.start(2350)
try:
    jt.boot(); jt.command(1)
    clrflag(HARD); setflag('FLAG_SYS_GAME_CLEAR')
    for i in range(8): setflag(B1 + i)
    for (n, mp, pos, face) in NPCS:
        clrflag('FLAG_CAST_%s_COOLDOWN' % n); clrflag('FLAG_CAST_%s_MET' % n)
        wait_idle(); command(1)
        goto(mp, pos[0], pos[1], face)
        command(3, FACE[face]); tap(A, 0.3)
        t0 = time.time(); s = S()
        while not s['battle'] and time.time() - t0 < 60:
            tap(A, 0.3); s = S()
        log(n, 'battle', s['battle'])
        for k in range(14):
            time.sleep(0.25)
            jt.shot('pic_%s_%02d' % (n, k))
        finish_battle()
finally:
    jt.stop()
