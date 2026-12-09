import sys; from wl import *
import atexit; atexit.register(jt.stop)
jt.start(2352)
t0=time.time(); n=0
keys=[int(x) for x in sys.argv[1:]] if len(sys.argv)>1 else []
time.sleep(4)
for i in range(200):
    tap(A, 0.15)
    if i%10==9: snap('x%03d'%i)
    if S()['magic']==0x4A545354: break
