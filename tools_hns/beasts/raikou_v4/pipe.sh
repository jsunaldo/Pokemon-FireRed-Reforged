#!/bin/zsh
# soft solve (MRV) then LNS repair: pipe.sh d4
cd "/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-b-raikou/tools_hns/beasts"
D=$1
RASTER=0 NODES=${NODES:-6000} python3 -u raikou_v4/soft.py raikou_v4/$D.txt raikou_v4/${D}s.png > raikou_v4/$D.log 2>&1 && \
ROUNDS=${ROUNDS:-3} python3 -u raikou_v4/lns.py raikou_v4/$D.txt raikou_v4/${D}s.json raikou_v4/${D}L.png >> raikou_v4/$D.log 2>&1
echo PIPEDONE >> raikou_v4/$D.log
