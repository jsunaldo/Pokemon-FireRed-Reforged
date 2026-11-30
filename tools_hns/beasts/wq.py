"""wq.py - query vanilla 2x2 windows on General+SeviiIslands123.  python3 wq.py 'A B / C D'  (use * as wildcard, hex ids)"""
import sys, pickle, os
sys.path.insert(0, ".")
import tilesolve as T, summit
CACHE = "/tmp/_wq_S.pkl" if False else os.path.join(os.environ.get("TMPDIR", "/tmp"), "_wq_S.pkl")
def S():
    if os.path.exists(CACHE):
        return pickle.load(open(CACHE, "rb"))
    s = T.Pair(summit.PAIR).S
    pickle.dump(s, open(CACHE, "wb")); return s
if __name__ == "__main__":
    pat = sys.argv[1].replace("/", " ").split()
    want = [None if p == "*" else int(p, 16) for p in pat]
    res = [t for t in S() if all(w is None or w == t[i] for i, w in enumerate(want))]
    for t in sorted(res)[:80]:
        print(f"{t[0]:03X} {t[1]:03X} / {t[2]:03X} {t[3]:03X}")
    print(len(res), "matches")
