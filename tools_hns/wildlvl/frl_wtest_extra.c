// WILD LEVELS TEST BUILD ONLY (appended to frl_jtest.c in the clone, never in the shipped ROM).
// cmd 70: scan wild header #args[0] (as-is vs scaled levels through the REAL ChooseWildMonLevel).
// cmd 71: roll ChooseWildMonLevel(min=args[0],max=args[1]) args[2] times on the CURRENT map; res[0..1] = observed min/max, res[2] = mapsec.
// cmd 72: read the current mapsec / mapGroup -> res[0], res[1].
// cmd 73: see FrlWT_Encounter.
extern u8 ChooseWildMonLevel(const struct WildPokemon *info);
extern const struct MapHeader *const *gMapGroups[];

// header args[0] -> res: group, num, mapsec, asMin, asMax, scMin, scMax, 1 (0 = past the end)
static void FrlWT_Scan(void)
{
    u8 sg = gSaveBlock1Ptr->location.mapGroup, sn = gSaveBlock1Ptr->location.mapNum, ssec = gMapHeader.regionMapSectionId;
    u16 k, s, i = gJT.args[0];
    const struct WildPokemonHeader *h = &gWildMonHeaders[i];
    const struct WildPokemonInfo *infos[4] = { h->landMonsInfo, h->waterMonsInfo, h->rockSmashMonsInfo, h->fishingMonsInfo };
    static const u8 cnt[4] = { LAND_WILD_COUNT, WATER_WILD_COUNT, ROCK_WILD_COUNT, FISH_WILD_COUNT };
    u8 asMin = 255, asMax = 0, scMin = 255, scMax = 0;

    if (h->mapGroup == MAP_GROUP(MAP_UNDEFINED)) { gJT.res[7] = 0; return; }
    gSaveBlock1Ptr->location.mapGroup = h->mapGroup; gSaveBlock1Ptr->location.mapNum = h->mapNum;
    gMapHeader.regionMapSectionId = gMapGroups[h->mapGroup][h->mapNum]->regionMapSectionId;
    for (k = 0; k < 4; k++)
    {
        if (!infos[k]) continue;
        for (s = 0; s < cnt[k]; s++)
        {
            u8 lo = infos[k]->wildPokemon[s].minLevel, hi = infos[k]->wildPokemon[s].maxLevel, t;
            struct WildPokemon f;
            if (lo > hi) { t = lo; lo = hi; hi = t; }
            if (lo < asMin) asMin = lo;
            if (hi > asMax) asMax = hi;
            f.species = 1; f.minLevel = lo; f.maxLevel = lo;
            t = ChooseWildMonLevel(&f); if (t < scMin) scMin = t; if (t > scMax) scMax = t;
            f.minLevel = hi; f.maxLevel = hi;
            t = ChooseWildMonLevel(&f); if (t < scMin) scMin = t; if (t > scMax) scMax = t;
        }
    }
    gJT.res[0] = h->mapGroup; gJT.res[1] = h->mapNum; gJT.res[2] = gMapHeader.regionMapSectionId;
    gJT.res[3] = asMin; gJT.res[4] = asMax; gJT.res[5] = scMin; gJT.res[6] = scMax; gJT.res[7] = 1;
    gSaveBlock1Ptr->location.mapGroup = sg; gSaveBlock1Ptr->location.mapNum = sn; gMapHeader.regionMapSectionId = ssec;
}

static void FrlWT_Roll(void)
{
    u16 i, n = gJT.args[2];
    struct WildPokemon f;
    u8 mn = 255, mx = 0;
    f.species = 1; f.minLevel = gJT.args[0]; f.maxLevel = gJT.args[1];
    for (i = 0; i < n; i++) { u8 l = ChooseWildMonLevel(&f); if (l < mn) mn = l; if (l > mx) mx = l; }
    gJT.res[0] = mn; gJT.res[1] = mx; gJT.res[2] = gMapHeader.regionMapSectionId;
}

// cmd 73: drive the REAL StandardWildEncounter (args[0]: 1 = land, 2 = water) until it starts a battle; res[0] = tries, res[1] = started.
static void FrlWT_Encounter(void)
{
    u16 i;
    gJT.res[1] = 0;
    for (i = 1; i <= 3000; i++)
    {
        if (StandardWildEncounter((u32)gJT.args[0] << 24, 0))
        {
            gJT.res[0] = i; gJT.res[1] = 1;
            return;
        }
    }
    gJT.res[0] = i;
}
