#!/usr/bin/env python3
"""Builds crymap/johto_map_table.json: every Johto map in data/maps (map groups JohtoHnS, JohtoHnSInterior, JohtoHnSInterior2, JohtoSafari,
JohtoTrainerHill) with kind (outdoor / cave / interior), and its Crystal counterpart(s).  Re-running keeps previously recorded offsets.
Counterparts: same normalised name (Route29 -> Route29), plus the hand table ALIAS below.  conf: exact / high / med / low (low = name guess,
alignment decides which candidate wins).  [] = HGSS/hack-only map with no Crystal original."""
import json, re, sys
from pathlib import Path
import crylib as C

HERE = Path(__file__).resolve().parent
TABLE = HERE / "johto_map_table.json"
GROUPS = ["gMapGroup_JohtoHnS", "gMapGroup_JohtoHnSInterior", "gMapGroup_JohtoHnSInterior2", "gMapGroup_JohtoSafari", "gMapGroup_JohtoTrainerHill"]

# ours -> (crystal candidates, confidence)
A = {}
def a(ours, cry, conf="high"): A[ours] = (cry if isinstance(cry, list) else [cry], conf)
# outdoors / caves (from survey.py)
for o, c, cf in [("NationalPark_Normal", "NationalPark", "high"), ("NationalPark_BugContest", "NationalParkBugContest", "high"),
        ("MtMortar_1F_North", "MountMortar1FOutside", "low"), ("MtMortar_1F_South", "MountMortar1FInside", "low"), ("MtMortar_2F", "MountMortar2FInside", "med"),
        ("MtMortar_B1F", "MountMortarB1F", "med"), ("IcePath_B2F", ["IcePathB2FMahoganySide", "IcePathB2FBlackthornSide"], "low"),
        ("IcePath_B4F", "IcePathB2FBlackthornSide", "low"),
        ("WhirlIslands_LugiaChamber", "WhirlIslandLugiaChamber", "med"), ("WhirlIslands_B1F", "WhirlIslandB1F", "low"), ("WhirlIslands_B2F", "WhirlIslandB2F", "low"),
        ("WhirlIslands_1F", ["WhirlIslandNW", "WhirlIslandNE", "WhirlIslandSW", "WhirlIslandSE", "WhirlIslandCave"], "low"),
        ("MtSilver_Outside", "SilverCaveOutside", "high"), ("DarkCave_NorthSide", "DarkCaveVioletEntrance", "med"), ("DarkCave_SouthSide", "DarkCaveBlackthornEntrance", "med"),
        ("DragonsDen_Cavern", ["DragonsDen1F", "DragonsDenB1F"], "low"), ("DragonsDen_Shrine", "DragonShrine", "med"), ("TohjoFalls_Cavern", "TohjoFalls", "med"),
        ("OlivineCity_PortOutside", "OlivinePort", "med"), ("OlivineCity_PortInside", "OlivinePortPassage", "low"), ("TinTower_RoofDay", "TinTowerRoof", "high"),
        ("Mahoganytown", "MahoganyTown", "high"), ("MtSilver_1F_WaterfallRoom", "SilverCaveRoom1", "low"), ("MtSilver_2F", "SilverCaveRoom2", "low"),
        ("MtSilver_3F", "SilverCaveRoom3", "low"), ("MtSilver_1F_ItemRoom", "SilverCaveItemRooms", "low"),
        ("BurnedTower_1F", "BurnedTower1F", "exact"), ("BurnedTower_B1F", "BurnedTowerB1F", "exact"),
        ("MahoganyHideout_B1F", "TeamRocketBaseB1F", "med"), ("MahoganyHideout_B2F", "TeamRocketBaseB2F", "med"), ("MahoganyHideout_B3F", "TeamRocketBaseB3F", "med"),
        ("RuinsOfAlph_Outside", "RuinsOfAlphOutside", "exact"), ("RuinsOfAlph_Lab", "RuinsOfAlphResearchCenter", "high"),
        ("RuinsOfAlph_B1F", "RuinsOfAlphInnerChamber", "low"),
        ("RuinsOfAlph_WordsRoom1", "RuinsOfAlphKabutoWordRoom", "low"), ("RuinsOfAlph_WordsRoom2", "RuinsOfAlphOmanyteWordRoom", "low"),
        ("RuinsOfAlph_WordsRoom3", "RuinsOfAlphAerodactylWordRoom", "low"), ("RuinsOfAlph_WordsRoom4", "RuinsOfAlphHoOhWordRoom", "low"),
        ("RuinsOfAlph_PuzzleAndRewardChambers", ["RuinsOfAlphKabutoChamber", "RuinsOfAlphOmanyteChamber", "RuinsOfAlphAerodactylChamber", "RuinsOfAlphHoOhChamber"], "low"),
        ("SlowpokeWell_B1F", "SlowpokeWellB1F", "exact"), ("SlowpokeWell_B2F", "SlowpokeWellB2F", "exact"),
        ("SproutTower_1F", "SproutTower1F", "exact"), ("SproutTower_2F", "SproutTower2F", "exact"), ("SproutTower_3F", "SproutTower3F", "exact"),
        ("UnionCave_1F", "UnionCave1F", "exact"), ("UnionCave_B1F", "UnionCaveB1F", "exact"), ("UnionCave_B2F", "UnionCaveB2F", "exact"),
        ("IcePath_1F", "IcePath1F", "exact"), ("IcePath_B1F", "IcePathB1F", "exact"), ("IcePath_B3F", "IcePathB3F", "exact"),
        ("OlivineCity_Lighthouse", ["OlivineLighthouse1F", "OlivineLighthouse2F", "OlivineLighthouse3F", "OlivineLighthouse4F", "OlivineLighthouse5F", "OlivineLighthouse6F"], "low"),
        # interiors
        ("NewBarkTown_Lab", "ElmsLab", "high"), ("NewBarkTown_PlayersHouse_1F", "PlayersHouse1F", "high"), ("NewBarkTown_PlayersHouse_2F", "PlayersHouse2F", "high"),
        ("NewBarkTown_House1", "PlayersNeighborsHouse", "med"), ("NewBarkTown_House2", "ElmsHouse", "med"),
        ("CherrygroveCity_Mart", "CherrygroveMart", "high"), ("CherrygroveCity_PokemonCenter", "CherrygrovePokecenter1F", "high"),
        ("CherrygroveCity_House1", ["GuideGentsHouse", "CherrygroveGymSpeechHouse", "CherrygroveEvolutionSpeechHouse"], "low"),
        ("CherrygroveCity_House2", ["GuideGentsHouse", "CherrygroveGymSpeechHouse", "CherrygroveEvolutionSpeechHouse"], "low"),
        ("CherrygroveCity_House3", ["GuideGentsHouse", "CherrygroveGymSpeechHouse", "CherrygroveEvolutionSpeechHouse"], "low"),
        ("VioletCity_Gym", "VioletGym", "high"), ("VioletCity_Mart", "VioletMart", "high"), ("VioletCity_PokemonCenter", "VioletPokecenter1F", "high"),
        ("VioletCity_TrainerSchool", "EarlsPokemonAcademy", "high"), ("VioletCity_House1", ["VioletKylesHouse", "VioletNicknameSpeechHouse"], "low"),
        ("VioletCity_House2", ["VioletKylesHouse", "VioletNicknameSpeechHouse"], "low"),
        ("AzaleaTown_Gym", "AzaleaGym", "high"), ("AzaleaTown_Mart", "AzaleaMart", "high"), ("AzaleaTown_PokemonCenter", "AzaleaPokecenter1F", "high"),
        ("AzaleaTown_KurtsHouse", "KurtsHouse", "high"), ("AzaleaTown_House1", "CharcoalKiln", "low"),
        ("GoldenrodCity_Gym", "GoldenrodGym", "high"), ("GoldenrodCity_BikeShop", "GoldenrodBikeShop", "high"), ("GoldenrodCity_FlowerShop", "GoldenrodFlowerShop", "high"),
        ("GoldenrodCity_GameCorner", "GoldenrodGameCorner", "high"), ("GoldenrodCity_PokemonCenter", "GoldenrodPokecenter1F", "high"),
        ("GoldenrodCity_TrainStation", "GoldenrodMagnetTrainStation", "high"), ("GoldenrodCity_BillsHouse", "BillsFamilysHouse", "high"),
        ("GoldenrodCity_House1", ["GoldenrodHappinessRater", "GoldenrodPPSpeechHouse", "GoldenrodNameRater"], "low"),
        ("GoldenrodCity_House2", ["GoldenrodHappinessRater", "GoldenrodPPSpeechHouse", "GoldenrodNameRater"], "low"),
        ("GoldenrodCity_House3", ["GoldenrodHappinessRater", "GoldenrodPPSpeechHouse", "GoldenrodNameRater"], "low"),
        ("GoldenrodCity_DepartmentStoreBasement", "GoldenrodDeptStoreB1F", "med"), ("GoldenrodCity_DepartmentStoreElevator", "GoldenrodDeptStoreElevator", "med"),
        ("GoldenrodCity_DepartmentStore_7F", "GoldenrodDeptStoreRoof", "low"),
        ("GoldenrodCity_UndergroundTunnel", "GoldenrodUnderground", "med"), ("GoldenrodCity_UndergroundStorage", "GoldenrodUndergroundWarehouse", "med"),
        ("GoldenrodCity_UndergroundSwitches", "GoldenrodUndergroundSwitchRoomEntrances", "med"),
        ("EcruteakCity_Gym", "EcruteakGym", "high"), ("EcruteakCity_Mart", "EcruteakMart", "high"), ("EcruteakCity_PokemonCenter", "EcruteakPokecenter1F", "high"),
        ("EcruteakCity_Theater", "DanceTheater", "high"), ("EcruteakCity_House1", ["EcruteakLugiaSpeechHouse", "EcruteakItemfinderHouse"], "low"),
        ("EcruteakCity_House2", ["EcruteakLugiaSpeechHouse", "EcruteakItemfinderHouse"], "low"),
        ("OlivineCity_Cafe", "OlivineCafe", "high"), ("OlivineCity_Gym", "OlivineGym", "high"), ("OlivineCity_Mart", "OlivineMart", "high"),
        ("OlivineCity_PokemonCenter", "OlivinePokecenter1F", "high"),
        ("OlivineCity_House1", ["OlivineTimsHouse", "OlivineGoodRodHouse", "OlivinePunishmentSpeechHouse", "OlivineHouseBeta"], "low"),
        ("OlivineCity_House2", ["OlivineTimsHouse", "OlivineGoodRodHouse", "OlivinePunishmentSpeechHouse", "OlivineHouseBeta"], "low"),
        ("OlivineCity_House3", ["OlivineTimsHouse", "OlivineGoodRodHouse", "OlivinePunishmentSpeechHouse", "OlivineHouseBeta"], "low"),
        ("CianwoodGym", "CianwoodGym", "exact"), ("CianwoodPokecenter", "CianwoodPokecenter1F", "high"), ("CianwoodShop", "CianwoodPharmacy", "med"),
        ("CianwoodHouse1", ["CianwoodLugiaSpeechHouse", "ManiasHouse", "PokeSeersHouse", "CianwoodPhotoStudio"], "low"),
        ("CianwoodHouse2", ["CianwoodLugiaSpeechHouse", "ManiasHouse", "PokeSeersHouse", "CianwoodPhotoStudio"], "low"),
        ("CianwoodHouse3", ["CianwoodLugiaSpeechHouse", "ManiasHouse", "PokeSeersHouse", "CianwoodPhotoStudio"], "low"),
        ("MahoganyTown_Gym", "MahoganyGym", "high"), ("MahoganyTown_PokemonCenter", "MahoganyPokecenter1F", "high"), ("MahoganyTown_Shop", "MahoganyMart1F", "high"),
        ("MahoganyTown_House1", "MahoganyRedGyaradosSpeechHouse", "med"),
        ("BlackthornCity_Gym", ["BlackthornGym1F", "BlackthornGym2F"], "high"), ("BlackthornCity_Mart", "BlackthornMart", "high"),
        ("BlackthornCity_PokemonCenter", "BlackthornPokecenter1F", "high"),
        ("BlackthornCity_House1", ["BlackthornDragonSpeechHouse", "BlackthornEmysHouse", "MoveDeletersHouse"], "low"),
        ("BlackthornCity_House2", ["BlackthornDragonSpeechHouse", "BlackthornEmysHouse", "MoveDeletersHouse"], "low"),
        ("BlackthornCity_House3", ["BlackthornDragonSpeechHouse", "BlackthornEmysHouse", "MoveDeletersHouse"], "low"),
        ("LakeOfRage_House1", ["LakeOfRageMagikarpHouse", "LakeOfRageHiddenPowerHouse"], "low"), ("LakeOfRage_House2", ["LakeOfRageMagikarpHouse", "LakeOfRageHiddenPowerHouse"], "low"),
        ("MtSilver_PokemonCenter", "SilverCavePokecenter1F", "high"),
        ("Route26_House1", "Route26HealHouse", "low"), ("Route26_House2", "Route26HealHouse", "low"),
        ("Route27_House", "Route27SandstormHouse", "high"), ("Route28_House", "Route28SteelWingHouse", "high"),
        ("Route30_House", "Route30BerryHouse", "high"), ("Route30_MrPokemonsHouse", "MrPokemonsHouse", "high"),
        ("Route32_PokemonCenter", "Route32Pokecenter1F", "high"), ("Route34_DayCare", "DayCare", "high"),
        ("Route39_Barn", "Route39Barn", "high"), ("Route39_FarmHouse", "Route39Farmhouse", "high"),
        ("Gate_AzaleaTown_IlexForest", "IlexForestAzaleaGate", "high"), ("Gate_EcruteakCity_Route38", "Route38EcruteakGate", "high"),
        ("Gate_EcruteakCity_Route42", "Route42EcruteakGate", "high"), ("Gate_GoldenrodCity_Route35", "Route35GoldenrodGate", "high"),
        ("Gate_IlexForest_Route34", "Route34IlexForestGate", "high"), ("Gate_MahoganyTown_Route43", "Route43MahoganyGate", "high"),
        ("Gate_NationalPark", ["Route35NationalParkGate", "Route36NationalParkGate"], "med"), ("Gate_Route29_Route46", "Route29Route46Gate", "high"),
        ("Gate_Route31_VioletCity", "Route31VioletGate", "high"), ("Gate_Route43", "Route43Gate", "high"),
        ("Gate_RuinsOfAlph_Route32", "Route32RuinsOfAlphGate", "high"), ("Gate_RuinsOfAlph_Route36", "Route36RuinsOfAlphGate", "high")]:
    a(o, c, cf)
for i in range(1, 7): a("GoldenrodCity_DepartmentStore_%dF" % i, "GoldenrodDeptStore%dF" % i, "high")
for i in range(1, 6): a("GoldenrodCity_RadioTower_%dF" % i, "RadioTower%dF" % i, "high")
for i in range(1, 10): a("TinTower_%dF" % i, "TinTower%dF" % i, "exact")


def norm(s): return re.sub(r"[^a-z0-9]", "", s.lower())


def johto_maps():
    g = json.loads((C.FR / "data/maps/map_groups.json").read_text())
    out = []
    for k in GROUPS: out += g[k]
    return out


def kind_of(ours, cry_names, idx, mtype):
    envs = [idx[c]["env"] for c in cry_names if c in idx]
    if envs:
        e = envs[0]
        return "outdoor" if e in ("ROUTE", "TOWN") else "cave/dungeon" if e in ("CAVE", "DUNGEON") else "interior"
    if mtype in ("MAP_TYPE_CITY", "MAP_TYPE_TOWN", "MAP_TYPE_ROUTE"): return "outdoor"
    if re.search(r"Cave|Mortar|Silver|Whirl|Ice|Tohjo|Dragon|Tower|Hideout|Underground|Forest|Ruins|Slowpoke|Well|Grotto|Chamber|Safari|Hill", ours) and mtype != "MAP_TYPE_INDOOR": return "cave/dungeon"
    return "interior" if mtype == "MAP_TYPE_INDOOR" else "cave/dungeon" if mtype == "MAP_TYPE_UNDERGROUND" else "outdoor"


def build():
    idx = C.cry_map_index()
    old = json.loads(TABLE.read_text()) if TABLE.exists() else {}
    byn = {norm(c): c for c in idx}
    table = {}
    for o in johto_maps():
        mp = C.FR / "data/maps" / o / "map.json"
        if not mp.exists(): continue
        j = json.loads(mp.read_text())
        if o in A: cry, conf = A[o]
        elif norm(o) in byn: cry, conf = [byn[norm(o)]], "exact"
        else: cry, conf = [], "none"
        cry = [c for c in cry if c in idx]
        e = old.get(o, {})
        e.update(kind=kind_of(o, cry, idx, j.get("map_type")), crystal=cry, conf=conf if cry else "none", map_type=j.get("map_type"))
        table[o] = e
    TABLE.write_text(json.dumps(table, indent=1, sort_keys=True))
    return table


if __name__ == "__main__":
    t = build()
    from collections import Counter
    print(len(t), "maps;", Counter(v["kind"] for v in t.values()), "with Crystal counterpart:", sum(1 for v in t.values() if v["crystal"]))
