"""sub.py DESIGN y0 y1 OUT : keep floor/stairs only in rows y0..y1 (others -> rock)."""
import sys
rows=open(sys.argv[1]).read().rstrip('\n').split('\n'); y0,y1=int(sys.argv[2]),int(sys.argv[3])
out=[]
for y,r in enumerate(rows):
    out.append(r if y0<=y<=y1 else r.replace('.','#').replace('=','#'))
open(sys.argv[4],'w').write('\n'.join(out)+'\n')
