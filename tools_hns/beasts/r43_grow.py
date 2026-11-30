"""Route 43 cave-mouth edit by growing-free-region: only cells the vanilla windows force to change are freed."""
import sys, time; sys.path.insert(0,'.'); import scan_r43 as s, tilesolve as T, lib
R=lib.raw
allids=sorted(set(s.cur.values()))
def stamp_for(dx0,dy0):
    st={}
    for dx,mid in zip(range(-2,3),(0x068,0x069,0x069,0x069,0x06A)): st[(dx0+dx,dy0-1)]=mid
    for dx,mid in zip(range(-2,3),(0x078,0x079,0x0A9,0x079,0x07A)): st[(dx0+dx,dy0)]=mid
    return st
def grow(dx0,dy0,extra_fixed=None,rad=1,maxit=200,log=print):
    st=stamp_for(dx0,dy0)
    if extra_fixed: st.update(extra_fixed)
    F=set()
    for (x,y) in st:
        for a in (-1,0,1):
            for b in (-1,0,1): F.add((x+a,y+b))
    F-=set(st)
    for it in range(maxit):
        dom={c:([v] ) for c,v in s.cur.items()}
        for c in F:
            if c in dom: dom[c]=allids
        for c,v in st.items(): dom[c]=[v]
        try:
            out=T.solve(s.P,s.W,s.H,dom,border=s.bord,pref=lambda c,v:1 if v==s.cur[c] else 0,log=lambda *a:None,max_nodes=20000)
            return out,F,st
        except T.Fail as e:
            if not e.cells: log("fail",str(e)[:100]); return None
            n0=len(F)
            for (cx,cy) in e.cells:
                for a in range(-rad,rad+1):
                    for b in range(-rad,rad+1):
                        c=(cx+a,cy+b)
                        if c in s.cur and c not in st: F.add(c)
            if len(F)==n0: rad+=1
    return None
if __name__=="__main__":
    for d in [(7,39),(8,39),(6,39),(7,40)]:
        t=time.time(); r=grow(*d)
        if r:
            out,F,st=r; ch=[c for c in out if out[c]!=s.cur[c] and c not in st]
            print(d,"free",len(F),"changed",len(ch),round(time.time()-t,1),flush=True)
        else: print(d,"fail",flush=True)
