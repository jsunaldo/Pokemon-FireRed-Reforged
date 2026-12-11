# Stand-in objects (v3-alphout)

Story / static Pokemon objects in Johto + Hoenn whose overworld graphic is NOT the Pokemon.  Swept with a script over every object_event whose script
(followed through goto/call) runs setwildbattle / playmoncry / givemon / createmon and whose graphic is not a species sprite.

| Map / object | Was | Now |
|---|---|---|
| Route36 (39,19) odd tree, `Route36_EventScript_OddTree` | `OBJ_EVENT_GFX_CUT_TREE` (a Cut tree) | placeholder `OBJ_EVENT_GFX_EEVEE` redrawn as SUDOWOODO by the existing MapAce mechanism (`sMapAces`, `ACE_SPECIES`, same as MOOMOO in the Route 39 barn): the HGSS-style follower sprite, standing still, facing down (the player comes up from the south). No new graphics id. |

Checked and left alone (already the species sprite or faithful to the original):

* Kecleon (Fortree, Route 119/120, Lilycove / Sootopolis houses): `HRP_KECLEON`.
* Suicune / Raikou / Entei / Ho-Oh / Lugia / Celebi / Regis / Kyogre / Groudon / Rayquaza / Latis: designed special sprites.
* Slateport Fan Club Zigzagoon / Skitty / Azumarill, Jigglypuff, Meowth, Machop, Fearow, Pidgey, Slowpoke, Kangaskhan, Dratini house objects: species sprites.
* New Mauville Voltorb x3 and Mossdeep Beldum ball: Poke Ball item-ball graphics, identical to Emerald (they are balls in the original too).
* Mauville Game Corner Porygon prize, Weather Institute Castform, Devon fossil: NPC / counter objects in Emerald as well.
* No Union Cave Lapras, Electrode or Snorlax-style blocker exists in the Johto / Hoenn maps (Kanto Snorlax objects already use the Snorlax sprite).

The reach tooling treats the Sudowoodo object as passable (`PASSABLE_SCRIPTS` in `tools_hns/reach/region_reach.py`) the way it treats Cut trees.
