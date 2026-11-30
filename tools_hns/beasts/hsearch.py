"""hsearch.py - random-restart hollow2.py masks in parallel (seeds) like search.py. Prints OK seed.
    KEEP=.. MASK_FILE=.. python3 hsearch.py NSEEDS [MAXN]"""
import sys, os, time
from multiprocessing import Pool
sys.path.insert(0, ".")
os.environ["WRITE"] = "0"
import hollow2, tilesolve as T

rows = hollow2.load_mask(open(os.environ["MASK_FILE"]).read())


def run(seed):
    try:
        hollow2.main(rows, seed=seed, maxn=int(sys.argv[2]) if len(sys.argv) > 2 else 1500)
        return seed, True
    except Exception as e:
        return seed, False


if __name__ == "__main__":
    os.environ["RESTARTS"] = "1"
    t = time.time()
    with Pool(10) as pool:
        for s, ok in pool.imap_unordered(run, range(1, int(sys.argv[1]) + 1)):
            if ok:
                print("OK", s, round(time.time() - t), flush=True)
                pool.terminate()
                break
    print("done", round(time.time() - t), flush=True)
