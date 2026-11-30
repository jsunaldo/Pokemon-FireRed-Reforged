import sys, json; sys.path.insert(0,'.')
import psearch as PS, final5 as F5
FAM=[
 ("summit patch W",[(x,y,x+3,y+2,"g") for y in (9,8,4) for x in (7,8,12,10)]),
 ("summit patch E",[(x,y,x+3,y+2,"g") for y in (9,8,4) for x in (18,17,16,19)]),
 ("tier3 pillar 2",[(x,y,x+2,y+2,"#") for y in (21,22) for x in (23,22,21,24)]),
 ("tier3 mound 2x2",[(x,y,x+1,y+1,"#") for y in (22,23,21) for x in (9,16,25)]),
 ("tier2 pillar 2",[(x,y,x+2,y+2,"#") for y in (35,36) for x in (15,16,14,17)]),
 ("tier2 mound 2x2",[(x,y,x+1,y+1,"#") for y in (36,37,35) for x in (28,27,19,20)]),
 ("lawn pillar",[(x,y,x+2,y+2,"#") for y in (47,46,48) for x in (16,15,17,33,32)]),
 ("lawn mound 2x2",[(x,y,x+1,y+1,"#") for y in (49,48,47) for x in (22,23,32,15)]),
 ("tier3 ledge long",[(x,y,x+w-1,y,"L") for y in (27,28) for w in (6,8,5) for x in (20,22,24)]),
]
if __name__=="__main__":
    cur=list(F5.FEATS); acc=[]
    for name,cl in FAM:
        got=None
        for c in cl:
            r=PS.evaluate(cur+[c])
            if r==[]: got=c; break
        print(name,got,flush=True)
        if got: cur.append(got); acc.append(got)
    print("ACC",json.dumps(acc))
