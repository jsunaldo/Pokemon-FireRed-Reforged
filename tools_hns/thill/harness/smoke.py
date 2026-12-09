import sys
from ht import *
import jt
jt.start(2481)
s = jt.boot(); print(s['x'], s['y'], mname(s))
command(1)           # Setup party
goto('Route40', 10, 10)
print(mname(S()), S()['x'], S()['y'])
jt.stop()
