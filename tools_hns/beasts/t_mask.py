import sys; sys.path.insert(0,".")
import lib, design, build_suicune as B
def test(rows, show=True):
    try:
        blocks,ids=design.build(B.PAIR,rows,B.LEG,B.CLASSES)
    except Exception as e:
        print("FAIL",str(e)[:400]); return None
    if show:
        for y in range(len(rows)): print(" ".join(f"{ids[(x,y)]:03X}" for x in range(len(rows[0]))))
    return ids
if __name__=="__main__":
    rows=["#"*14]*2+["##"+"."*10+"##"]*6+["#"*14]*2
    test(rows)
