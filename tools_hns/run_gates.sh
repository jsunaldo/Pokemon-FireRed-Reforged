#!/bin/bash
# Run every release gate, 6 at a time. One result line per gate; exit 1 if any gate fails.
#   tools_hns/run_gates.sh            logs go to a temp directory (printed at the end)
#   GATE_LOGS=dir tools_hns/run_gates.sh
cd "$(dirname "$0")/.." || exit 2

GATES="check_ext_ids check_key_pocket check_map_edges check_world check_wild_legacy check_anims
check_scene_framing check_obj_positions check_obj_standing check_empty_interiors check_script_softlock
check_trainer_sprites check_reach check_surf_shores check_ladder_direction check_npc_pacing
check_trainer_ids lava_entei_check check_ground_seams check_dead_doors check_signs check_records_signs
check_dex check_save_compat"

export GATE_LOGS="${GATE_LOGS:-$(mktemp -d "${TMPDIR:-/tmp}/gates.XXXXXX")}"
mkdir -p "$GATE_LOGS" || exit 2
rm -f "$GATE_LOGS"/*.log "$GATE_LOGS"/*.rc

printf '%s\n' $GATES | xargs -P 6 -n 1 sh -c '
    python3 "tools_hns/$0.py" > "$GATE_LOGS/$0.log" 2>&1
    echo $? > "$GATE_LOGS/$0.rc"
'

failed=0
for g in $GATES; do
    rc=$(cat "$GATE_LOGS/$g.rc" 2>/dev/null || echo missing)
    last=$(grep -v '^[[:space:]]*$' "$GATE_LOGS/$g.log" 2>/dev/null | tail -1 | cut -c1-110)
    if [ "$rc" = 0 ]; then
        printf 'PASS  %-24s %s\n' "$g" "$last"
    else
        printf 'FAIL  %-24s (exit %s) %s\n' "$g" "$rc" "$last"
        failed=$((failed + 1))
    fi
done
echo "gates: $(echo $GATES | wc -w | tr -d ' ') run, $failed failed; logs in $GATE_LOGS"
[ "$failed" = 0 ]
