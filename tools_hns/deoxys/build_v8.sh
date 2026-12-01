#!/bin/zsh
# build_v8.sh - rebuilds the shipped SpaceAsteroid (v8 "serpentine terraces") from scratch.
# 1. class design (design8.py) in a solid-rock world, dirt floors, Sevault Canyon stair grammar
# 2. ssolve.py: exact 2x2 vanilla-window solve (padded windows = map_lint's rule) with soft wall/floor edges
# 3. lnsclean.py: local repair turning stray far-rock cliffs back into plain 071 fill
# 4. pad by 2, ssil.py: cut the asteroid silhouette (mksil2.py: rectangle + 10-cell top-right diagonal) into space
# 5. write_asteroid.py: layout + map.json events (object coordinates live there)
set -e
cd "${0:A:h}"
SL=5 SR=16 SX=10 AX=19 R1Y=18 R2Y=24 CB=30 python3 design8.py /tmp/d9.txt
sed -i '' 's/,/./g' /tmp/d9.txt
python3 soft2.py /tmp/d9.txt /tmp/d9s.txt
BORD=071 PAD=1 MAXN=150000 python3 ssolve.py /tmp/d9s.txt /tmp/d9r.json > /dev/null
ROUNDS=3 python3 lnsclean.py /tmp/d9r.json /tmp/d9c.json 1
python3 - <<'PY'
import json
ids={tuple(map(int,k.split(','))):v for k,v in json.load(open('/tmp/d9c.json')).items()}
json.dump({f"{x},{y}":ids.get((x-2,y-2),0x71) for y in range(38) for x in range(38)},open('/tmp/d9q.json','w'))
PY
W=38 H=38 BLD=0 BRD=0 TOP=2 BOT=35 L=3 R=34 TRD=10 python3 mksil2.py /tmp/sil.txt
B=2 python3 ssil.py /tmp/d9q.json /tmp/sil.txt /tmp/s11.json > /dev/null
ROUNDS=3 python3 lnsclean.py /tmp/s11.json asteroid_ids.json 1 276
python3 write_asteroid.py asteroid_ids.json
python3 reach_ast.py
