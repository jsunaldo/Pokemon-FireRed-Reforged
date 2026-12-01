from common import *
jt.start(2352)
try:
    jt.boot(); post_e4(); hoenn_badges(7); clrflag('FLAG_HLEAGUE_ENTERED')
    goto('EverGrandeCity_PokemonLeague_1F', 9, 3, 'UP')
    tap(UP, 0.5); time.sleep(0.5); log(pos())
    tap(A, 0.4); time.sleep(3.5); shotn('t09_a_guard_text'); log('script', S()['script'])
    for k in range(10): tap(A, 0.4)
    time.sleep(2); mash_idle(40, battles=False); log('after', pos()); shotn('t09_b_after')
    for k in range(3): tap(UP, 0.5)
    time.sleep(2); log('after2', pos())
    check('t09_guards_refuse_7_badges', pos()[0] == 'EverGrandeCity_PokemonLeague_1F', 'badges %d, position %s' % (caps()['hoenn'], pos()))
    # control: 8 badges let the player through
    hoenn_badges(8); clrflag('FLAG_HLEAGUE_ENTERED')
    goto('EverGrandeCity_PokemonLeague_1F', 9, 3, 'UP'); tap(UP, 0.5); time.sleep(0.5); tap(A, 0.4)
    for k in range(14): tap(A, 0.4)
    time.sleep(2); mash_idle(40, battles=False)
    for k in range(4): tap(UP, 0.5); time.sleep(0.3)
    time.sleep(2.5); log('with 8', pos(), getflag('FLAG_HLEAGUE_ENTERED'))
    check('t09_control_8_badges_admitted', getflag('FLAG_HLEAGUE_ENTERED') == 1, 'position %s' % (pos(),))
finally:
    jt.stop()
