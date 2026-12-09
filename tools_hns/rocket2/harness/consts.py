"""Resolve FLAG_/VAR_/ITEM_ constants from the worktree headers via the C preprocessor."""
import re, subprocess, os
WT = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/rocket2/clone'  # make_clone.sh builds the clone here
_cache = {}
def val(*names):
    todo = [n for n in names if n not in _cache]
    if todo:
        src = '#include "constants/flags.h"\n#include "constants/vars.h"\n#include "constants/items.h"\n#include "constants/seagallop.h"\n#include "constants/opponents.h"\n#include "constants/moves.h"\n#include "constants/species.h"\n' + ''.join('@@%d@@ %s\n' % (i, n) for i, n in enumerate(todo))
        out = subprocess.run(['arm-none-eabi-gcc', '-E', '-P', '-x', 'c', '-', '-I', WT + '/include'], input=src, capture_output=True, text=True, cwd=WT).stdout
        for l in out.splitlines():
            m = re.match(r'@@(\d+)@@ (.*)$', l)
            if m: _cache[todo[int(m.group(1))]] = eval(m.group(2))
    r = [_cache[n] for n in names]
    return r[0] if len(r) == 1 else r
if __name__ == '__main__':
    import sys
    for n in sys.argv[1:]: print(n, hex(val(n)))
