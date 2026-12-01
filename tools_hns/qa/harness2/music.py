import re, subprocess
from qa import *
NMT = subprocess.run(['arm-none-eabi-nm', jt.CL + '/pokefirered_modern.elf'], capture_output=True, text=True).stdout
def _s(n): return int(re.search(r'^([0-9a-f]+) . ' + n + '$', NMT, re.M).group(1), 16)
BGM, ST = _s('gMPlayInfo_BGM'), _s('gSongTable')
SONGS = {m.group(1): int(m.group(2)) for m in re.finditer(r'#define (MUS_\w+)\s+(\d+)', open(jt.CL + '/include/constants/songs.h').read())}
def playing():
    hdr = u(peek(BGM, 4), 0, 4)
    tab = peek(ST, 8 * 600)
    ids = [i for i in range(600) if u(tab, 8 * i, 4) == hdr]
    names = [[k for k, v in SONGS.items() if v == i] for i in ids]
    return ids, names
