# Hoenn legendaries: homes, workarounds and decisions (branch v3-hoenn-legends)

Generators: `tools_hns/legends/hoenn_legend_port.py` (maps, layouts, tilesets), `wire_legends.py` (events, flags, scripts),
`port_hoenn_legend_sprites.py` (HnS overworld sprites), `remove_sevii_legends.py` (Sevii vanilla revert).
All legendaries: available after `FLAG_HOENN_LEAGUE_CLEARED`; static battle via `setwildbattle` + `StartLegendaryBattle`;
flee = it stays, win or catch = `FLAG_HLEG_DONE_<NAME>` set, gone for good. Flags FLAG_EXT_GENERAL 1950-1999, VAR_EXT 210-212.

## Levels (post-League ladder; v2 had 60 / 50)
Kyogre 85, Groudon 85, Rayquaza 90, Regirock/Regice/Registeel 75, Latias/Latios 75 (`LEGENDS_<NAME>_LEVEL` in flags_hoenn_legends.h).

## Cave of Origin (Kyogre, Groudon)
Ported `CaveOfOrigin_1F` and `CaveOfOrigin_B1F` only. The entrance room's closed-door trigger at (9,5) became the real stairs warp;
Brendan (9,16) is untouched and the corridor is 5 tiles wide. The two legendaries stand on the walkable ring of B1F (7,13) and (11,13):
the central arena is a different elevation and unreachable, as in Emerald. Emerald's fog weather is dropped (FR's fog sprites hide the screen).
Emerald's cutscene NPCs (Wallace, Craig, Smith, Weebra) are not placed.

## Sky Pillar (Rayquaza)
Ported Outside, Entrance, 1F-5F, Top. Route 131 uses Emerald's always-applied `LAYOUT_ROUTE131_SKY_PILLAR` (the sandy island with the cave
door at (36,6)); the old closed-door trigger is now a warp. Workarounds, all in `hoenn_legend_port.py`:
- Cracked floor (0x236) and holes (0x237) become plain floor (0x234) with no collision: FR has no Mach Bike and no fall warps.
- 3F: the rock at (4,2) is removed (Emerald reaches the middle stairs only by falling through holes), so 3F -> 4F (7,1) -> 5F -> Top is walkable.
- The pillar door at Outside (14,4)/(14,5) is permanently open (Emerald opens it after Wallace's scene). Wallace and Zinnia are not placed.
Rayquaza stands at Top (14,6).

## Overworld sprites (HnS art, `sAnimTable_LegendPokemon`, own palettes 0x1141-0x1148, already inside the ace hook range)
Kyogre/Groudon/Rayquaza 64x64, Regirock/Regice/Registeel/Latias/Latios 32x32; spritesheet rules added. JASC `.pal` written.
