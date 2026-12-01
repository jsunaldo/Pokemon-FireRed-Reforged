import sys, os, time, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ht import *
import jt
jt.start(2348); boot(); command(1); time.sleep(1)
try:
    M='DewfordTown_Gym'; goto(M, 1, 17, 'UP'); time.sleep(1)
    g=grid(); print('blocked', sorted(live_objs()))
    for y in range(0,28):
        print('%2d '%y+''.join(('#' if not passable(g,x,y) else '.') for x in range(18)))
    print(bfs(g,(1,17),{(4,4)},live_objs()))
    print(bfs(g,(1,17),{(4,4)},()))
finally:
    jt.stop()
