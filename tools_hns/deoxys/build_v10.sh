#!/bin/zsh
# build_v10.sh - rebuilds the shipped SpaceAsteroid (v10 "round asteroid", 40x42) from scratch.
# 1. v10/design.py: class map - lumpy round silhouette, floating chunks/debris, serpentine terraces (pit grammar)
# 2. v10/two.py: stage 1 solves the interior in a solid-rock world (every 2x2 window exact vanilla) + lnsclean;
#    stage 2 cuts the silhouette and autotiles the Birth Island rim (27A/27B/27C, 073/075, 07B/07C/07D, lips).
#    Windows touching the void, the rim ring or a lip are the owner-approved outer-edge exception (2026-11-30).
# 3. v10/allow.py: writes those exceptions into lint/map_lint_allow.json (one entry per window, with a why)
# 4. write_asteroid.py: layout + map.json events (object coordinates live there); reach_ast.py: BFS
set -e
cd "${0:A:h}"
python3 v10/design.py v10/d.txt > /dev/null
python3 v10/two.py v10/d.txt asteroid_ids.json
python3 write_asteroid.py asteroid_ids.json
python3 v10/allow.py
python3 reach_ast.py
