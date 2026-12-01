#!/usr/bin/env python3
"""Per-region wild catchability check for FireRed Reforged v3.

Rule (Jason, 2026-11-29): every species of a region's generation must be catchable WILD
in that region (Kanto+Sevii = Gen 1, Johto = Gen 2, Hoenn = Gen 3). A species is satisfied
if it, or any pre-evolution (recursively), is wild there. Babies must be wild; breeding
does not count. Legendaries/gifts are reported separately as "event" coverage.

Region of a wild header comes from its base_label: gHns* = Johto, gHoenn* = Hoenn,
everything else = Kanto/Sevii.

Run from the repo root: python3 tools_hns/babies/coverage_regions.py [--write]
(--write writes tools_hns/babies/coverage_report.md). Python 3.9 compatible.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
GENS = {"Kanto/Sevii": (1, 151), "Johto": (152, 251), "Hoenn": (277, 411)}

# Non-wild canon sources that count as "event" coverage (legendary statics, canon gifts).
# Canon gift/prize roots: later evolutions of these count as covered (Eevee from Bill,
# Porygon from the Goldenrod Game Corner). They are NOT wild coverage for the root itself.
# v3-dialog: Eevee is wild on Route 37 now (Bill only tips you off); Togepi is the Route 34 Day-Care Man's egg.
GIFT_ROOTS = {"Johto": {"PORYGON": "prize, Goldenrod Game Corner", "TOGEPI": "gift egg, Route 34 Day-Care Man"}}

EVENT = {
    "Johto": {
        "RAIKOU": "roaming static, Johto (port_legendaries)",
        "ENTEI": "static, Burned Tower",
        "SUICUNE": "static, Johto",
        "LUGIA": "static, Whirl Islands",
        "HO_OH": "static, Bell/Tin Tower",
        "CELEBI": "event, Ilex Forest",
        "SUDOWOODO": "static battle at the Route 36 tree (Squirtbottle flow)",
        "TOGEPI": "gift egg, Route 34 Day-Care Man",
    },
    "Hoenn": {
        # legendaries and event Pokemon (Jason 2026-11-29: gifts and events cover legendaries); not wild
        "REGIROCK": "static, Desert Ruins (sealed for now)", "REGICE": "static, Island Cave (sealed for now)",
        "REGISTEEL": "static, Ancient Tomb (sealed for now)",
        "KYOGRE": "static, Cave of Origin / Marine Cave", "GROUDON": "static, Cave of Origin / Terra Cave",
        "RAYQUAZA": "static, Sky Pillar (sealed for now)", "LATIAS": "roamer / event", "LATIOS": "roamer / event",
        "JIRACHI": "event", "DEOXYS": "event, Birth Island (not in v3)",
    },
    "Kanto/Sevii": {
        "LAPRAS": "gift, Silph Co.",
        "PORYGON": "prize, Celadon Game Corner",
        "AERODACTYL": "fossil revival",
        "SNORLAX": "static (two)",
        "ARTICUNO": "static, Seafoam", "ZAPDOS": "static, Power Plant", "MOLTRES": "static, Mt. Ember/Victory Road",
        "MEWTWO": "static, Cerulean Cave", "MEW": "postgame quest",
    },
}


def species_ids():
    text = (ROOT / "include/constants/species.h").read_text()
    out = {}
    for m in re.finditer(r"#define SPECIES_(\w+) (\d+)\s*$", text, re.M):
        n, i = m.group(1), int(m.group(2))
        if n.startswith("OLD_UNOWN") or n in ("EGG", "NONE"):
            continue
        out[n] = i
    return out


def evo_back():
    text = (ROOT / "src/data/pokemon/evolution.h").read_text()
    back = {}
    for m in re.finditer(r"\[SPECIES_(\w+)\]\s*=\s*(\{\{.*?\}\}),", text, re.S):
        for p in re.findall(r"SPECIES_(\w+)", m.group(2)):
            back.setdefault(p, set()).add(m.group(1))
    return back


def region_of(label):
    if label.startswith("gHns"):
        return "Johto"
    if label.startswith("gHoenn"):
        return "Hoenn"
    return "Kanto/Sevii"


def wild_by_region():
    d = json.loads((ROOT / "src/data/wild_encounters.json").read_text())
    out = {r: {} for r in GENS}
    for e in d["wild_encounter_groups"][0]["encounters"]:
        r = region_of(e["base_label"])
        for k, blk in e.items():
            if not k.endswith("_mons"):
                continue
            for m in blk["mons"]:
                sp = m["species"].replace("SPECIES_", "")
                out[r].setdefault(sp, set()).add(e["map"].replace("MAP_", "") + ":" + k[:-5])
    return out


def analyse():
    ids = species_ids()
    back = evo_back()
    wild = wild_by_region()
    res = {}
    for region, (lo, hi) in GENS.items():
        w = wild[region]

        gifts = GIFT_ROOTS.get(region, {})

        def ok(sp, seen=()):
            if sp in w:
                return sp
            if sp in gifts and seen:
                return sp
            for pre in back.get(sp, ()):
                if pre in seen:
                    continue
                r = ok(pre, seen + (sp,))
                if r:
                    return r
            return None

        rows = []
        for name, i in sorted(ids.items(), key=lambda kv: kv[1]):
            if not (lo <= i <= hi):
                continue
            if name.startswith("UNOWN_"):
                continue
            via = ok(name)
            rows.append((i, name, "wild" if name in w else ("evo" if via else None), via))
        res[region] = (rows, w)
    return res


def report(res):
    L = ["# Per-region wild catchability", "",
         "Rule: every species of a region's generation is catchable wild in that region; "
         "a species counts if it or a pre-evolution is wild there. Babies must be wild.",
         "Generated by `tools_hns/babies/coverage_regions.py`.", ""]
    summary = []
    for region, (rows, w) in res.items():
        gaps = [r for r in rows if r[2] is None]
        event = [g for g in gaps if g[1] in EVENT.get(region, {})]
        real = [g for g in gaps if g[1] not in EVENT.get(region, {})]
        n = len(rows)
        wildn = sum(1 for r in rows if r[2] == "wild")
        evon = sum(1 for r in rows if r[2] == "evo")
        summary.append((region, n, wildn, evon, len(event), len(real)))
    L.append("| Region | Species | Wild | Via pre-evo | Event-only (legend/gift) | Gaps |")
    L.append("|---|---|---|---|---|---|")
    for s in summary:
        L.append("| %s | %d | %d | %d | %d | %d |" % s)
    L.append("")
    for region, (rows, w) in res.items():
        L.append("## " + region)
        gaps = [r for r in rows if r[2] is None]
        if not rows:
            L += ["No species of this generation to check.", ""]
            continue
        if region == "Hoenn":
            L += ["Hoenn maps are not ported yet (only Route 101). Every Gen 3 species "
                  "except those on Route 101 is a gap until the Hoenn port; notes:",
                  "- Azurill: Route 104 ponds (approved 2026-11-29, rare slot).",
                  "- Wynaut: already wild in Emerald Legacy.", ""]
        if gaps:
            L.append("Gaps (%d):" % len(gaps))
            for i, n, _, _ in gaps:
                tag = " (event: %s)" % EVENT[region][n] if n in EVENT.get(region, {}) else ""
                L.append("- #%d %s%s" % (i, n, tag))
        else:
            L.append("No gaps: 100%.")
        L.append("")
        babies = ["PICHU", "CLEFFA", "IGGLYBUFF", "TOGEPI", "TYROGUE", "SMOOCHUM", "ELEKID",
                  "MAGBY", "AZURILL", "WYNAUT"]
        L.append("Baby wild spots in this region:")
        any_ = False
        for b in babies:
            if b in w:
                any_ = True
                L.append("- %s: %s" % (b, ", ".join(sorted(w[b]))))
        if not any_:
            L.append("- none")
        L.append("")
    return "\n".join(L), summary


def main():
    res = analyse()
    text, summary = report(res)
    print(text if "--quiet" not in sys.argv else "")
    for s in summary:
        print("%s: %d/%d covered (wild %d + evo %d), event-only %d, gaps %d" %
              (s[0], s[2] + s[3], s[1], s[2], s[3], s[4], s[5]))
    if "--write" in sys.argv:
        (ROOT / "tools_hns/babies/coverage_report.md").write_text(text + "\n")


if __name__ == "__main__":
    main()
