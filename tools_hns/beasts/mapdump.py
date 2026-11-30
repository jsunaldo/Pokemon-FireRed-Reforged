import sys, json
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent / "lint" / "crown_v2"))
import kit
def dump(name, x0=0,y0=0,x1=None,y1=None, ids=True):
    mj=kit.map_json(name); lay=kit.current_layout(mj["layout"])
    x1=x1 or lay.W; y1=y1 or lay.H
    print("     "+" ".join(f"{x:^5}" for x in range(x0,x1)))
    for y in range(y0,y1):
        row=[]
        for x in range(x0,x1):
            row.append(f"{lay.mid(x,y):03X}{'#' if lay.col(x,y) else ' '}{lay.elev(x,y):X}")
        print(f"{y:3}  "+" ".join(row))
if __name__=="__main__":
    a=sys.argv[1:]; dump(a[0],*[int(v) for v in a[1:5]])
