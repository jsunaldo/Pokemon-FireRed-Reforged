import struct,re,json,sys
EM="../Pokemon_Emerald_Legacy"
L={l["id"]:l for l in json.load(open(EM+"/data/layouts/layouts.json"))["layouts"]}
a=open(EM+"/data/tilesets/secondary/trick_house_puzzle/metatile_attributes.bin","rb").read()
at=struct.unpack("<%dH"%(len(a)//2),a)
pa=open(EM+"/data/tilesets/primary/building/metatile_attributes.bin","rb").read()
pat=struct.unpack("<%dH"%(len(pa)//2),pa)
mb=dict((int(m.group(2),16),m.group(1)) for m in re.finditer(r"#define (MB_\w+)\s+(0x[0-9A-Fa-f]+)",open(EM+"/include/constants/metatile_behaviors.h").read()))
def beh(v): 
    return (at[v-512] if v>=512 else pat[v])&0xFF
n=int(sys.argv[1])
j=json.load(open(EM+"/data/maps/Route110_TrickHousePuzzle%d/map.json"%n))
l=L[j["layout"]]
b=struct.unpack("<%dH"%(l["width"]*l["height"]),open(EM+"/"+l["blockdata_filepath"],"rb").read())
ids=sorted({x&0x3FF for x in b})
sym={}
chars="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
for k,i in enumerate(ids): sym[i]=chars[k]
objs={(o["x"],o["y"]):"@" for o in j["object_events"]}
for w in j["warp_events"]: objs[(w["x"],w["y"])]="w"
for c in j["coord_events"]: objs[(c["x"],c["y"])]="t"
for c in j["bg_events"]: objs[(c["x"],c["y"])]="s"
print("   "+"".join("%x"%(x%16) for x in range(l["width"])))
for y in range(l["height"]):
    print("%2d "%y+"".join(objs.get((x,y)) or sym[b[y*l["width"]+x]&0x3FF] for x in range(l["width"])))
print({sym[i]:(i,mb.get(beh(i),hex(beh(i)))) for i in ids})
