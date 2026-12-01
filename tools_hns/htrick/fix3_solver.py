import sys; sys.path.insert(0,'tools_hns/htrick')
import model
from model import *
def solve3b():
    P=Puz(3)
    btn={xy:i+1 for i,xy in enumerate(sorted(P.trig, key=lambda t: int(P.trig[t][-1])))}
    btn={xy:int(P.trig[xy][-1]) for xy in P.trig}
    E0=P.setmetatiles("%s_EventScript_SetDoorsState0"%P.name);E1=P.setmetatiles("%s_EventScript_SetDoorsState1"%P.name)
    cos=[{(x,y):(1 if i else 0) for x,y,i in E} for E in (E0,E1)]
    blk=blockers_static(P,removed=P.removable)
    def succ(s):
        x,y,par,last=s; out=[]
        for k in "udlr":
            r=walk_step(P,x,y,k,cos[par],blk)
            if r:
                if r in btn and btn[r]!=last: out.append(((r[0],r[1],par^1,btn[r]),k))
                else: out.append(((r[0],r[1],par,last),k))
        return out
    tg=facing_goal(P,P.scroll); st=(P.start[0],P.start[1],0,0)
    p1=bfs(st,succ,lambda s:(s[0],s[1]) in tg)
    s=st
    for k in p1: s=[t for t,kk in succ(s) if kk==k][0]
    p1=p1+[tg[(s[0],s[1])],"A"]
    p2=bfs(s,succ,lambda t:(t[0],t[1])==(P.exit[0],P.exit[1]+1))
    return {"ok":p2 is not None,"scroll_keys":p1,"exit_keys":p2+["u"] if p2 is not None else None}
if __name__=='__main__':
    r=solve3b(); print(r['ok'],''.join(r['scroll_keys']),''.join(r['exit_keys'] or []))
