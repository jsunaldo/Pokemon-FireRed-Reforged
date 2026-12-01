import sys, json
import gr
ids={tuple(map(int,k.split(','))):v for k,v in json.load(open(sys.argv[1])).items()}
W=max(x for x,_ in ids)+1; H=max(y for _,y in ids)+1
g=[[ids[(x,y)] for x in range(W)] for y in range(H)]
out=gr.SCR+'v9_'+sys.argv[1].split('/')[-1].replace('.json','.png')
gr.render(g,'grid' if '--ids' not in sys.argv else 'ids',2 if '--ids' not in sys.argv else 3).save(out); print(out)
