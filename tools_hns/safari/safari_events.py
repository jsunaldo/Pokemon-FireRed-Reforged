#!/usr/bin/env python3
"""v3 Johto Safari: hand-authored events for the gate maps (objects, coord events, warps).  Run after hns_safari_port.py.
The port script leaves these three maps' object lists empty; this script fills them.  Idempotent."""
import json
from pathlib import Path

WT = Path(__file__).resolve().parent.parent.parent


def obj(gfx, x, y, script, local_id=None, move="MOVEMENT_TYPE_FACE_DOWN", elev=0, rx=0, ry=0):
    o = {"type": "object", "graphics_id": "OBJ_EVENT_GFX_" + gfx, "x": x, "y": y, "elevation": elev, "movement_type": move,
         "movement_range_x": rx, "movement_range_y": ry, "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
         "script": script, "flag": "0"}
    if local_id:
        o = dict([("local_id", local_id)] + list(o.items()))
    return o


EVENTS = {
    "JohtoSafariGate_Lobby": {
        "object_events": [
            obj("GENTLEMAN", 5, 10, "JohtoSafariGate_Lobby_EventScript_Baoba", "LOCALID_JOHTO_SAFARI_BAOBA", "MOVEMENT_TYPE_FACE_LEFT"),
            obj("WORKER_M", 15, 3, "JohtoSafariGate_Lobby_EventScript_WelcomeAttendant", "LOCALID_JOHTO_SAFARI_ATTENDANT", "MOVEMENT_TYPE_NONE"),
            obj("WORKER_M", 12, 2, "JohtoSafariGate_Lobby_EventScript_InfoAttendant", "LOCALID_JOHTO_SAFARI_INFO", "MOVEMENT_TYPE_FACE_LEFT"),
        ],
        "coord_events": [
            {"type": "trigger", "x": 9, "y": 2, "elevation": 0, "var": "VAR_TEMP_0", "var_value": "0",
             "script": "JohtoSafariGate_Lobby_EventScript_EntranceCounterTrigger"}],
    },
    "JohtoSafariGate_PokemonCenter": {
        "object_events": [obj("NURSE", 7, 2, "JohtoSafariGate_PokemonCenter_EventScript_Nurse", "LOCALID_JOHTO_SAFARI_NURSE")],
        "coord_events": [],
    },
    "JohtoSafariGate": {"object_events": [], "coord_events": []},
}

for name, ev in EVENTS.items():
    p = WT / "data/maps" / name / "map.json"
    m = json.loads(p.read_text())
    for k, v in ev.items():
        m[k] = v
    p.write_text(json.dumps(m, indent=2) + "\n")
print("events written for", ", ".join(EVENTS))
