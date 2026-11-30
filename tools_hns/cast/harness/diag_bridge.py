"""Does the Dragon's Den shrine bridge (row 47, elev 3) accept entry from its west end / east end / from the floor below?"""
import sys, time, os
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/cast'
sys.path.insert(0, H)
import jt
from jt import *
def goto(name, x, y):
    g_, n_ = mapid(name); wait_idle(); command(2, g_, n_, x, y)
    t0 = time.time()
    while time.time() - t0 < 40:
        s = S()
        if s['magic'] == 0x4A545354 and s['group'] == g_ and s['num'] == n_ and s['idle'] and (s['x'], s['y']) == (x, y): break
        time.sleep(0.4)
    wait_idle()
def walk(key, secs=1.2):
    poke(GKEYS, key.to_bytes(2, 'little')); time.sleep(secs); poke(GKEYS, (0).to_bytes(2, 'little')); time.sleep(0.5)
    s = S(); return (s['x'], s['y'])
jt.start(); boot(); command(1)
try:
    for (start, key, nm) in (((24, 47), RIGHT, 'west end -> east'), ((38, 47), LEFT, 'east end -> west'), ((24, 48), UP, 'floor (24,48) -> up'), ((30, 48), UP, 'floor (30,48) -> up'), ((31, 47), UP, 'bridge (31,47) -> up (door)')):
        goto('DragonsDen_Cavern', *start)
        log('DIAG', nm, 'start', start, '->', walk(key))
finally:
    jt.stop()
