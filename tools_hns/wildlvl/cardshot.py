"""Trainer-card back with the JOURNEY label: normal settings and the worst case (all letters + gens). Needs base.sav from a full wildlvl.py run."""
import os, sys
from wl import *
import atexit; atexit.register(jt.stop)
from wildlvl import VAR_SETTINGS
from ht import settle
PORT = int(os.environ.get('PORT', '2362'))
jt.start(PORT); boot(); settle()
cur = var_settings = None
def run(tag, val, downs):
    command(10, VAR_SETTINGS, val); time.sleep(0.5)
    tap(START, 0.8)
    for k in range(downs): tap(DOWN, 0.3)
    tap(A, 1.5)           # trainer card front
    tap(A, 1.0)           # flip to back
    time.sleep(1.5); snap('trainer_card_back_' + tag)
    tap(B, 1.0); tap(B, 1.0); tap(B, 0.8); settle()
run('normal', 0x409f, 1)
run('worstcase', 0x09ff | 0x4000, 0)   # menu cursor is remembered on the name row
