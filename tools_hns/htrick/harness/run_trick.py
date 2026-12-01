"""v3-trick-house emulator acceptance: walks Puzzles 2..8 from the Entrance door sign to the scroll to the exit stairs to the End room prize.
  python3 -B tools_hns/htrick/harness/run_trick.py 2 5 8        (private mGBA on port 2349; scratch dir H from th.py)
Keys come from tools_hns/htrick/model.py (the same state-space model that proves each puzzle solvable)."""
import sys, re
sys.path.insert(0, '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-trick/tools_hns/htrick')
sys.path.insert(0, '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-trick/tools_hns/htrick/harness')
from th import *
import model

PRIZE = {2: 'ITEM_TIMER_BALL', 3: 'ITEM_HARD_STONE', 4: 'ITEM_SMOKE_BALL', 5: 'ITEM_TM12_TAUNT', 6: 'ITEM_MAGNET', 7: 'ITEM_PP_MAX'}
BADGES = ['STONE', 'KNUCKLE', 'DYNAMO', 'HEAT', 'BALANCE', 'FEATHER', 'MIND', 'RAIN']
GJT = jt.GJT

def bag(item):
    poke(GJT + 112, val(item).to_bytes(2, 'little')); time.sleep(0.6)
    return S()['item']

QUIZ = {}      # normalised start of the question text -> index of the correct answer
def norm(t): return re.sub(r'[^a-z0-9]', '', t.lower())
def load_quiz():
    t = open(WT + '/data/maps/Route110_TrickHousePuzzle5/scripts.inc').read()
    txt = {}
    for m in re.finditer(r'^(Route110_TrickHousePuzzle5_Text_Mechadoll\d+Quiz\d+):\n((?:\t\.string.*\n)+)', t, re.M):
        txt[m.group(1)] = ''.join(re.findall(r'\.string "(.*)"', m.group(2)))
    for m in re.finditer(r'Mechadoll(\d)Quiz(\d)::\n\tmsgbox (\w+), MSGBOX_DEFAULT\n\tmultichoice 0, 0, \w+, TRUE\n\tswitch VAR_RESULT\n\tcase (\d),', t):
        QUIZ[norm(re.sub(r'\\[nlp]|\$', '', txt[m.group(3)]))] = int(m.group(4))

def quiz_idx():
    v = norm(sv4())
    best = None
    for k, i in QUIZ.items():            # the whole question text must be in gStringVar4 (the three questions of a doll share their first words)
        if v.startswith(k) and (best is None or len(k) > len(best[0])): best = (k, i)
    return best[1] if best else None

def settle_q(timeout=300):
    """like settle(), but answers the Mechadoll quizzes correctly: once the question text is in gStringVar4, cycle A (closes the text / opens the menu or
    picks) + DOWN x answer (moves the menu cursor once it is open)"""
    t0 = time.time(); k = 0
    while time.time() - t0 < timeout:
        s = S()
        if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']:
            k += 1
            if k >= 2: autopilot(False); return s
            time.sleep(0.2); continue
        k = 0
        if s['battle']:
            autopilot(True); tap(A, 0.15); continue
        qi = quiz_idx()
        if qi is not None:
            log('    quiz -> answer index %d' % qi)
            tap(A, 0.7)
            for _ in range(qi): tap(DOWN, 0.4)
            continue
        tap(B if int(time.time() * 2) % 2 else A, 0.15)
    raise RuntimeError('settle_q timeout at %s %s' % cur())

def steady():
    """wait until the player has stopped (an ice slide is not a field-control lock, so 'idle' alone can be read mid-slide)"""
    last = None; same = 0
    for _ in range(40):
        s = S(); p = (s['group'], s['num'], s['x'], s['y'])
        same = same + 1 if p == last else 0
        if same >= 2: return
        last = p; time.sleep(0.25)

def press(seq, n):
    """press a key string; 'A' interacts (the key before it only turns the player to face the scroll); returns the keys pressed before the map changed"""
    g0 = S()['group'], S()['num']
    st = settle_q if n == 5 else settle
    for i, k in enumerate(seq):
        if k == 'A':
            tap(A, 0.5); st(); continue
        turn = i + 1 < len(seq) and seq[i + 1] == 'A'
        for _ in range(2 if turn else 3):
            s0 = S()
            tap(KEY[k], 0.3); st(); steady()
            s = S()
            if os.environ.get('TRICK_V'): log('      key %s #%d %s -> %s' % (k, i, (s0['x'], s0['y']), (s['x'], s['y'])))
            if (s['group'], s['num']) != g0: return i + 1
            if (s['x'], s['y']) != (s0['x'], s0['y']) or turn: break
    return len(seq)

def run(n):
    P = 'Route110_TrickHousePuzzle%d' % n
    r = model.solve(n)
    check('P%d_model' % n, r['ok'], 'scroll %d keys, exit %d keys' % (len(r['scroll_keys'] or []), len(r['exit_keys'] or [])))
    if not r['ok']: return
    # state: puzzle n-1 done, enough badges, scroll unread
    for b in BADGES[:max(3, n + 1) if n < 8 else 8]: setflag('FLAG_BADGE_HOENN_' + b)
    if n == 8: setflag('FLAG_HOENN_LEAGUE_CLEARED')
    setvar('VAR_TRICK_HOUSE_LEVEL', n - 1); setvar('VAR_TRICK_HOUSE_SCROLL', 0)
    defeat_trainers(P)
    # the Entrance door sign (5,1) from (5,2), YES
    goto('Route110_TrickHouseEntrance', 5, 2, 'UP')
    tap(A, 0.6); time.sleep(0.8)
    mash(lambda s: mapname_of(s) == P and s['idle'], A, 60)
    s = settle()
    check('P%d_entrance' % n, mapname_of(s) == P and (s['x'], s['y']) == (0, 21), 'door sign (5,1) -> %s %s' % (mapname_of(s), (s['x'], s['y'])))
    # to the scroll and read it
    done = press(r['scroll_keys'], n)
    s = settle() if n != 5 else settle_q()
    ok = var('VAR_TRICK_HOUSE_SCROLL') == 1
    check('P%d_scroll' % n, ok, 'read the scroll after %d keys: VAR_TRICK_HOUSE_SCROLL=%d at %s' % (done, var('VAR_TRICK_HOUSE_SCROLL'), cur()))
    # exit stairs
    done = press(r['exit_keys'], n)
    s = settle()
    check('P%d_exit' % n, mapname_of(s) == 'Route110_TrickHouseEnd', 'stairs -> %s %s' % (mapname_of(s), (s['x'], s['y'])))
    # prize from the Trick Master
    item = PRIZE.get(n)
    before = bag(item) if n != 8 else bag('ITEM_STAR_PIECE')
    if n != 8: pass
    goto('Route110_TrickHouseEnd', 5, 5, 'LEFT')
    tap(A, 0.6)
    mash(lambda s: s['idle'] and not s['script'], A, 120)
    settle(120)
    if n == 8:
        # Eevee (party/PC) then the STAR PIECE
        check('P8_eevee_flag', flag('FLAG_TRICK_HOUSE_PRIZE_EEVEE'), 'EEVEE handed over')
        after = bag('ITEM_STAR_PIECE')
    else:
        after = bag(item)
    lvl = var('VAR_TRICK_HOUSE_LEVEL')
    check('P%d_prize' % n, after == before + 1 and lvl == n, '%s %d -> %d, level %d, scroll var %d' % ('STAR PIECE' if n == 8 else item, before, after, lvl, var('VAR_TRICK_HOUSE_SCROLL')))

if __name__ == '__main__':
    load_quiz()
    only = [int(a) for a in sys.argv[1:]] or [2, 5, 8]
    log('== v3-trick-house emulator acceptance ==')
    jt.start(2349); boot()
    for n in only:
        try: run(n)
        except Exception as ex:
            check('P%d_exception' % n, False, repr(ex)[:300])
    log('RESULTS', json.dumps({k: v['ok'] for k, v in RES.items()}))
    jt.stop()
