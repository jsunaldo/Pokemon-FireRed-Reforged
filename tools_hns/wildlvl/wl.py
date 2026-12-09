"""Wild-levels harness helpers on top of jt.py: screenshots, intro driver, region scan."""
import sys, os, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jt
from jt import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import shot
SHOTS = H + '/shots'
os.makedirs(SHOTS, exist_ok=True)
shot.GPUBUF = int(subprocess.run(['arm-none-eabi-nm', CL + '/pokefirered_modern.elf'], capture_output=True, text=True).stdout.split(' b sGpuRegBuffer\n')[0].split('\n')[-1].split()[0], 16)
def snap(name):
    p = '%s/%s.png' % (SHOTS, name); shot.render(jt, p); return p
