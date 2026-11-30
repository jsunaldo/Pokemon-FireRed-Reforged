"""One mGBA session for everything (the shared gdb port is scarce): legends first, then events."""
import sys, importlib
sys.argv_orig = sys.argv[1:]; sys.argv = [sys.argv[0]]
import run_legends as L, run_events as E
import jt
from jt import *
E.RES = L.RES
jt.start(); log('booting...'); boot(); command(1)
try:
    if 'events' not in sys.argv_orig: L.body()
    E.body()
finally:
    jt.stop()
bad = [k for k, v in L.RES.items() if not v['ok']]
log('DONE %d checks, %d failed %s' % (len(L.RES), len(bad), bad))
