"""search.py - random-restart the exact solver (seeds x pads) until the design tiles. Prints OK seed pads."""
import sys, json, itertools, time, os
from multiprocessing import Pool
sys.path.insert(0, ".")
import summit
OFF = os.environ.get('OFF', '').split(',')
if 'stairs' in OFF: summit.STAIRS = []
if 'mouth' in OFF: summit.MOUTH = (-50, -50)
if 'ledge' in OFF: summit.LEDGE = (-50, 0, -1)
if 'boul' in OFF: summit.BOULDERS = []
if 'walls' in OFF: summit.WALLS = []

def run(a):
    seed, pads = a
    try:
        summit.build(log=lambda *x: None, seed=seed, pads=pads, maxn=int(os.environ.get("MAXN", "2000")))
        return a, True
    except Exception as e:
        return a, False

if __name__ == "__main__":
    pads = eval(sys.argv[1]) if len(sys.argv) > 1 else (0, 0, 0, 0)
    seeds = range(1, int(sys.argv[2]) + 1)
    t = time.time()
    with Pool(9) as pool:
        for a, ok in pool.imap_unordered(run, [(s, pads) for s in seeds]):
            if ok:
                print("OK", a, round(time.time() - t), flush=True)
    print("done", round(time.time() - t))
