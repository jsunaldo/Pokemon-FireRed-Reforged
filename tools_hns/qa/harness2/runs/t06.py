from common import *
import re, subprocess
NMT = subprocess.run(['arm-none-eabi-nm', jt.CL + '/pokefirered_modern.elf'], capture_output=True, text=True).stdout
def _s(n): return int(re.search(r'^([0-9a-f]+) . ' + n + '$', NMT, re.M).group(1), 16)
TASKS, DOORFN = _s('gTasks'), _s('Task_AnimateDoor') | 1
def door_task():
    b = peek(TASKS, 16 * 40)
    return any(u(b, i * 40, 4) == DOORFN and b[i * 40 + 4] for i in range(16))
def door(name, front, face='UP', sub=''):
    goto(name, front[0], front[1], face)
    g0 = S()['group'], S()['num']
    poke(jt.GKEYS, UP.to_bytes(2, 'little')); seen = 0; shots = 0; t0 = time.time()
    while time.time() - t0 < 6:
        time.sleep(0.2)
        if door_task(): seen += 1
        if (S()['group'], S()['num']) != g0: break
    poke(jt.GKEYS, b'\0\0'); time.sleep(2.0); wait_idle()
    ok = seen > 0 and pos()[0] != name
    check('t06_door_' + name, ok, 'door animation task seen in %d polls, entered %s' % (seen, pos()[0]))
    return ok
os.environ['QA_FPS'] = '60'
jt.start(2352)
try:
    jt.boot(); post_e4()
    door('LittlerootTown', (7, 17))
    door('RustboroCity', (16, 39))
    door('MauvilleCity', (22, 6))
    door('LilycoveCity', (27, 7))
finally:
    jt.stop()
