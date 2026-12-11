# Trainer sprite / class audit (branch v3-trclass, 2026-12-10)

Trigger: in Sprout Tower the old men on the floors fought as PSYCHICs (psychic kid pic) because the HnS port mapped SAGE -> PSYCHIC. Crystal and HnS both
call them SAGEs. This pass checks every battling NPC for the same kind of mismatch.

Tool: `tools_hns/check_trainer_sprites.py` (release check, exit 1 on any REAL not in `tools_hns/trainer_sprites_ignore.json`, every ignore needs a reason).
For each battling object (trainer_type NORMAL / SEE_ALL, or a script that reaches `trainerbattle_*`) it compares overworld sprite, trainer class, battle pic,
encounter-music gender and the class the original game gave that trainer name (Crystal + Crystal Legacy `parties.asm` groups, Heart & Soul `trainers.h`,
Emerald + Emerald Legacy `trainers.h`). Kinds: origclass, gfxclass, gender, classpic, music, nobattle. Kanto vanilla trainer ids are never compared.
Scanned: 1201 battling objects. First run: 73 raw hits (about 45 after fixing my own table gaps: Hex Maniac / Channeler / Medium are women, MUSIC_GIRL is shared
with male Tubers, Janine and E4 round-2 pics); final: 0 REAL, 14 ignored (reasons in the json).

## Fixes (all `REAL`)

| Map | Trainer | Old class / pic / sprite | New |
|---|---|---|---|
| SproutTower_1F | CHOW | PSYCHIC / PSYCHIC_M / OLD_MAN_2 | **SAGE** / SAGE / SAGE sprite |
| SproutTower_2F | EDMOND, NICO | same | SAGE / SAGE / SAGE sprite |
| SproutTower_3F | NEAL, JIN, TROY | same | SAGE / SAGE / SAGE sprite |
| SproutTower_3F | SAGE LI | PSYCHIC / PSYCHIC_M / MR_FUJI | SAGE / SAGE / SAGE sprite |
| EcruteakCity_Gym | JEFFREY, PING | PSYCHIC / PSYCHIC_M / OLD_MAN_2 | SAGE / SAGE / SAGE sprite |
| MahoganyTown_Gym | RONALD, DOUGLAS, BRAD | GENTLEMAN / GENTLEMAN | EXPERT / EXPERT_M (HnS class; Crystal had BOARDER, no equivalent). Ronald sprite GENTLEMAN -> OLD_MAN_1 (HnS) |
| MahoganyTown_Gym | CLARISSA, ROXANNE | LADY / LADY | EXPERT / EXPERT_F |
| FuchsiaCity_WardensHouse | WARDEN (Kanto, ours) | PKMN_RANGER class + EXPERT_M pic | EXPERT / EXPERT_M (class now matches pic and old-man sprite) |
| LavaridgeTown | BUTLER (Jirachi arc, ours) | JUGGLER class + GENTLEMAN pic/sprite | GENTLEMAN (RS) / RS_GENTLEMAN |
| VictoryRoad_1F | BUG CATCHER VICTOR (ours) | BUG_CATCHER class + YOUNGSTER pic | pic BUG_CATCHER |
| Route121_SafariZoneEntrance | WARDEN REED (ours) | PKMN_RANGER + ranger pic, HIKER sprite | CAMPER sprite (what the other rangers wear) |
| BurnedTower_1F | RICHARDO | BURGLAR on BIKER sprite | POKE_MANIAC sprite (FRLG burglar look; HnS drew a burglar) |

Non-battling sages whose HnS twin is a SAGE sprite also switched OLD_MAN_2 -> SAGE so the floor is consistent: Sprout Tower 1F Sage1/Sage2, Ecruteak City
SageRight, Dragon's Den Shrine Elder2/Elder3, Tin Tower 1F SageC.

## New content: SAGE

* `TRAINER_CLASS_SAGE` = 109, prints "SAGE", money 8 (Crystal base reward, same as Psychic).
* `TRAINER_PIC_SAGE` = 172, official HnS sage front pic, copied unchanged (64x64, 16 colours, 4bpp). `sage.pal`.
* `OBJ_EVENT_GFX_SAGE` = 240, official HnS sage overworld sheet, copied unchanged (144x32, 9 frames). Palette tag 0x11A1 (ACE_LAST moved).
* Overworld text colour for the sprite is male-blue (`dynamic_placeholder_text_util.c`).
* Source files: `pokemonHnS/graphics/trainers/front_pics/sage.png`, `pokemonHnS/graphics/object_events/pics/people/sage.png`; credited in CREDITS_HNS.md.
* Port script `tools_hns/art/port_sage.py`; data fixes `tools_hns/art/apply_trainer_class_fixes.py` (both idempotent).
* WARNING for other branches: OBJ_EVENT_GFX ids 0-239 were full. VARS moved 240 -> 241 and the unused `OBJ_EVENT_GFX_VAR_F` constant was deleted
  (`VAR_OBJ_GFX_ID_F` still exists, nothing referenced it). Every further gfx id costs one more VAR slot; a merge that also adds gfx 240 will conflict.

## Ignored on purpose (see json for reasons)

Gabby & Ty (shared INTERVIEWER pic), Eusine (Crystal class MYSTICALMAN has no equivalent here: DECISION for Jason, add a MYSTICALMAN class or keep PSYCHIC),
Hiker Dale / secret-base owner Eli / Trainer Hill roster / Warden Reed (our own characters whose names coincide with unrelated original trainers),
Radio Tower fake director (a Rocket in a gentleman disguise).

## Left as is (faithful to the original, listed for the record)

Pokemaniacs on the SCIENTIST sprite (HnS draws them with the super-nerd sprite), Cooltrainer Kelly on the CRUSH_GIRL sprite (HnS: battle girl), bird keepers on the
ROCKER sprite, generic MAN / WOMAN stand-ins for Hoenn classes without a Gen-3 sprite (psychic, guitarist, breeder, expert...).

## Verification

mGBA (port 2611, test clone `scratchpad/trclass/h`): battle intro reads "SAGE EDMOND" / "SAGE JEFFREY" with the sage pic; "EXPERT BRAD", "EXPERT CLARISSA" with
expert pics; "BURGLAR RICHARDO". Shots in `scratchpad/trclass/shots/`. Release checks: check_ext_ids, check_key_pocket, check_map_edges, check_world (0 REAL),
check_scene_framing, check_anims, check_obj_positions, check_obj_standing, check_empty_interiors, check_trainer_sprites all exit 0; no FrlTest in src.
