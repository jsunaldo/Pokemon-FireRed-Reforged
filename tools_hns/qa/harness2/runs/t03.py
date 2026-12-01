from common import *
jt.start(2352)
try:
    jt.boot(); post_e4()
    # (1) walk off the dock properly: arrive (10,13), down then right x2 onto the warp mat (11,14)
    goto('SlateportCity_Harbor', 10, 13)
    tap(DOWN, 0.5); time.sleep(0.4); tap(RIGHT, 0.5); time.sleep(0.4); tap(RIGHT, 0.5); time.sleep(0.5); log('on mat', pos()); tap(DOWN, 0.5)
    time.sleep(3); wait_idle(); shotn('t03_a_offdock'); log(pos())
    check('t01_walk_off_dock', pos()[0] == 'SlateportCity', str(pos()))
    # (3) Birch's lab through the real door
    goto('LittlerootTown', 7, 17, 'UP')
    tap(UP, 0.5); time.sleep(3); wait_idle(); log(pos())
    check('t03_lab_door', pos()[0] == 'LittlerootTown_ProfessorBirchsLab', str(pos()))
    for k in range(2): tap(UP, 0.5); time.sleep(0.3)
    log('scene should have started', pos(), S()['script'])
    shotn('t03_b_scene_start')
    BM, BI = val('TRAINER_HC_BRENDAN_MAY'), val('TRAINER_HC_BIRCH')
    seen = []
    t0 = time.time(); k = 0
    while time.time() - t0 < 420:
        s = S()
        if s['battle']:
            seen.append(('battle', tuple(s['eSp'][:2]), tuple(s['eFirst'][:2]))); 
            if len(seen) in (1,):
                time.sleep(1); shotn('t03_c_battle_%d' % len(seen))
            autopilot(True); time.sleep(0.5); continue
        autopilot(False)
        if s['idle'] and pos()[0] == 'LittlerootTown_ProfessorBirchsLab' and not s['script']:
            k += 1
            if k > 5: break
            time.sleep(0.3); continue
        k = 0; tap(A, 0.15)
    autopilot(False)
    log('battle samples', seen[:3], 'n', len(seen))
    log('pos', pos(), 'caps', caps())
    c = caps(BM); d = caps(BI)
    log('trainer flags BM', c['trainerflag'], 'BIRCH', d['trainerflag'], 'lab done', getflag('FLAG_HCAST_LAB_DONE'), 'birch met', getflag('FLAG_HCAST_BIRCH_MET'), 'scene var', getvar('VAR_HCAST_LAB_SCENE'))
    shotn('t03_d_after')
    check('t03_recap_and_tag_battle', c['trainerflag'] and getflag('FLAG_HCAST_LAB_DONE') and getvar('VAR_HCAST_LAB_SCENE') == 1, 'BM flag %s' % c['trainerflag'])
    check('t03_birch_battle', d['trainerflag'] and getflag('FLAG_HCAST_BIRCH_MET'), 'birch flag %s' % d['trainerflag'])
finally:
    jt.stop()
