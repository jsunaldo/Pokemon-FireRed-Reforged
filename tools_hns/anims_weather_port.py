#!/usr/bin/env python3
"""v3 anims job: port the ambient weather triggers that the Hoenn / Heart & Soul map ports dropped (Python 3.9, idempotent).

Source scripts are `coord trigger -> setweather X / doweather`; Reforged has weather coord events (src/coord_event_weather.c), so each
trigger becomes {"type": "weather"} at the same tile.  Maps: WhirlIslands_B1F + Descent (HnS), MtPyre_Exterior + JaggedPass (Emerald Legacy),
plus the two Hoenn map-header weathers that were left at NONE (Cave of Origin B1F fog, Southern Island interior shade).
Run from the repo root:  python3 tools_hns/anims_weather_port.py"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT.parent
HNS, EL = SRC / "pokemonHnS", SRC / "Pokemon_Emerald_Legacy"
WMAP = {"WEATHER_SUNNY": "SUNNY", "WEATHER_RAIN": "RAIN", "WEATHER_SHADE": "SHADE", "WEATHER_FOG_HORIZONTAL": "FOG_HORIZONTAL",
        "WEATHER_VOLCANIC_ASH": "VOLCANIC_ASH"}
# (source root, map) -> script labels that are plain setweather+doweather triggers
HEADER_WEATHER = {"CaveOfOrigin_B1F": "WEATHER_FOG_HORIZONTAL", "SouthernIsland_Interior": "WEATHER_SHADE"}


def label_body(text, label):
    m = re.search(r"^%s::?\s*\n((?:[ \t]+.*\n|\n)*)" % re.escape(label), text, re.M)
    return m.group(1) if m else ""


def trigger_events(src, name):
    mj = json.loads((src / "data/maps" / name / "map.json").read_text())
    txt = (src / "data/maps" / name / "scripts.inc").read_text(errors="ignore")
    out = []
    for c in mj.get("coord_events", []):
        if c["type"] == "weather":
            out.append((c["x"], c["y"], c["weather"].replace("COORD_EVENT_WEATHER_", "")))
        elif c["type"] == "trigger":
            w = re.findall(r"setweather (\w+)", label_body(txt, c["script"]))
            if len(w) == 1 and w[0] in WMAP:
                out.append((c["x"], c["y"], WMAP[w[0]]))
    return out


def add_events(name, evs):
    p = ROOT / "data/maps" / name / "map.json"
    mj = json.loads(p.read_text())
    have = {(c["x"], c["y"]) for c in mj.get("coord_events", []) if c["type"] == "weather"}
    ce = mj.setdefault("coord_events", [])
    n = 0
    for x, y, w in evs:
        if (x, y) in have:
            continue
        ce.append({"type": "weather", "x": x, "y": y, "elevation": 0, "weather": "COORD_EVENT_WEATHER_" + w})
        n += 1
    p.write_text(json.dumps(mj, indent=2) + "\n")
    return n


def main():
    print("WhirlIslands_B1F", add_events("WhirlIslands_B1F", trigger_events(HNS, "WhirlIslands_B1F")))
    # Descent: its triggers call the B1F shade label and the B2F fog label (defined in Descent's own script file)
    mj = json.loads((HNS / "data/maps/WhirlIslands_Descent/map.json").read_text())
    ev = []
    for c in mj["coord_events"]:
        ev.append((c["x"], c["y"], "SHADE" if c["script"] == "WhirlIslands_B1F_Trigger_Shade" else "FOG_HORIZONTAL"))
    print("WhirlIslands_Descent", add_events("WhirlIslands_Descent", ev))
    print("JaggedPass", add_events("JaggedPass", trigger_events(EL, "JaggedPass")))
    print("MtPyre_Exterior", add_events("MtPyre_Exterior", trigger_events(EL, "MtPyre_Exterior")))
    for n, w in HEADER_WEATHER.items():
        p = ROOT / "data/maps" / n / "map.json"
        mj = json.loads(p.read_text())
        if mj["weather"] != w:
            mj["weather"] = w
            p.write_text(json.dumps(mj, indent=2) + "\n")
            print(n, "weather ->", w)
    # Mt Pyre Exterior: arriving from the summit (y < 12) starts in fog (EL ON_TRANSITION)
    sp = ROOT / "data/maps/MtPyre_Exterior/scripts.inc"
    t = sp.read_text()
    if "OnTransition" not in t:
        t = t.replace("MtPyre_Exterior_MapScripts::\n\t.byte 0\n",
                      "MtPyre_Exterior_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, MtPyre_Exterior_OnTransition\n\t.byte 0\n\n"
                      "MtPyre_Exterior_OnTransition:\n\tgetplayerxy VAR_TEMP_0, VAR_TEMP_1\n\tgoto_if_lt VAR_TEMP_1, 12, MtPyre_Exterior_EventScript_EnterFromSummit\n\tend\n\n"
                      "MtPyre_Exterior_EventScript_EnterFromSummit::\n\tsetweather WEATHER_FOG_HORIZONTAL\n\tend\n", 1)
        sp.write_text(t)
        print("MtPyre_Exterior OnTransition added")


if __name__ == "__main__":
    main()
