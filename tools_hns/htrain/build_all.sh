#!/bin/sh
# Regenerates every Hoenn-trainers artefact from the pre-job maps. Run from the worktree root.
set -e
git checkout 0c0b65b8b -- data/maps
python3 -B tools_hns/htrain/gen_trainers.py
python3 -B tools_hns/htrain/gen_gyms.py
# v3-hoenn-puzzles: the three formerly simplified gym puzzles (run after gen_gyms; each is idempotent; engine code is in src/)
python3 -B tools_hns/htrain/port_dewford_dark.py
python3 -B tools_hns/htrain/port_sootopolis_ice.py
python3 -B tools_hns/htrain/port_fortree_gates.py
[ -f tools_hns/htrain/gen_league.py ] && python3 -B tools_hns/htrain/gen_league.py
python3 -B tools_hns/htrain/heal_locations.py
