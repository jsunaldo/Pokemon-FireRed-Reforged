#!/bin/sh
# Regenerates every Hoenn-trainers artefact from the pre-job maps. Run from the worktree root.
set -e
git checkout 0c0b65b8b -- data/maps
python3 -B tools_hns/htrain/gen_trainers.py
python3 -B tools_hns/htrain/gen_gyms.py
[ -f tools_hns/htrain/gen_league.py ] && python3 -B tools_hns/htrain/gen_league.py
python3 -B tools_hns/htrain/heal_locations.py
