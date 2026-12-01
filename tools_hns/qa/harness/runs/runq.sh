#!/bin/zsh
cd /private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/qa
for t in "$@"; do
  echo "=== $t $(date +%T)" >> queue.log
  perl -e 'alarm 1500; exec @ARGV' python3 $t.py > $t.out 2>&1
  echo "=== $t done rc=$? $(date +%T)" >> queue.log
  pid=$(lsof -nP -iTCP:2352 -sTCP:LISTEN -t); [ -n "$pid" ] && kill $pid
  sleep 2
done
