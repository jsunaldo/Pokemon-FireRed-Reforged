@ v3 beast story (branch v3-beast-story). The Burned Tower B1F release scene (data/maps/BurnedTower_B1F/scripts.inc) sets
@ FLAG_BEASTS_RELEASED; after that Suicune, Raikou and Entei each wait at their own map as a one-time static Lv 40 battle
@ (Crystal Legacy / Heart & Soul level), the same pattern as Ho-Oh and Lugia in johto_legends.inc: setwildbattle +
@ StartLegendaryBattle (randomizer-aware), fleeing leaves it there, winning or catching it removes it for good.
@ Hint givers: Eusine (Ecruteak, outside the tower) for Suicune, the Kimono Girls (Dance Theater) for Raikou, Morty for Entei.

@ ---------------------------------------------------------------------------------------------------------------------
@ Suicune: MtSilver_SuicuneGrotto
@ ---------------------------------------------------------------------------------------------------------------------

BeastStory_Suicune_OnTransition::
	setflag FLAG_BEASTS_HIDE_SUICUNE
	call_if_set FLAG_BEASTS_RELEASED, BeastStory_Suicune_TryShow
	end

BeastStory_Suicune_TryShow::
	goto_if_set FLAG_BEASTS_FOUGHT_SUICUNE, EventScript_Return
	clearflag FLAG_BEASTS_HIDE_SUICUNE
	return

BeastStory_Suicune_OnResume::
	call_if_set FLAG_SYS_SPECIAL_WILD_BATTLE, BeastStory_Suicune_TryRemove
	end

BeastStory_Suicune_TryRemove::
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, EventScript_Return
	removeobject VAR_LAST_TALKED
	return

BeastStory_Suicune::
	goto_if_questlog EventScript_ReleaseEnd
	special QuestLog_CutRecording
	lock
	faceplayer
	setwildbattle SPECIES_SUICUNE, BEAST_STORY_LEVEL
	waitse
	playmoncry SPECIES_SUICUNE, CRY_MODE_ENCOUNTER
	message BeastStory_Text_SuicuneCry
	waitmessage
	waitmoncry
	delay 20
	playbgm MUS_ENCOUNTER_GYM_LEADER, 0
	waitbuttonpress
	setflag FLAG_SYS_SPECIAL_WILD_BATTLE
	special StartLegendaryBattle
	waitstate
	clearflag FLAG_SYS_SPECIAL_WILD_BATTLE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, BeastStory_Suicune_Defeated
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, BeastStory_Suicune_Ran
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, BeastStory_Suicune_Ran
	setflag FLAG_BEASTS_FOUGHT_SUICUNE
	release
	end

BeastStory_Suicune_Defeated::
	setflag FLAG_BEASTS_FOUGHT_SUICUNE
	goto EventScript_RemoveStaticMon
	end

BeastStory_Suicune_Ran::
	setvar VAR_0x8004, SPECIES_SUICUNE
	goto EventScript_MonFlewAway
	end

BeastStory_Text_SuicuneCry:
	.string "Wyaaah!$"

@ ---------------------------------------------------------------------------------------------------------------------
@ Raikou: Route43_StormPlateau
@ ---------------------------------------------------------------------------------------------------------------------

BeastStory_Raikou_OnTransition::
	setflag FLAG_BEASTS_HIDE_RAIKOU
	call_if_set FLAG_BEASTS_RELEASED, BeastStory_Raikou_TryShow
	end

BeastStory_Raikou_TryShow::
	goto_if_set FLAG_BEASTS_FOUGHT_RAIKOU, EventScript_Return
	clearflag FLAG_BEASTS_HIDE_RAIKOU
	return

BeastStory_Raikou_OnResume::
	call_if_set FLAG_SYS_SPECIAL_WILD_BATTLE, BeastStory_Raikou_TryRemove
	end

BeastStory_Raikou_TryRemove::
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, EventScript_Return
	removeobject VAR_LAST_TALKED
	return

BeastStory_Raikou::
	goto_if_questlog EventScript_ReleaseEnd
	special QuestLog_CutRecording
	lock
	faceplayer
	call LegendScene_Raikou
	faceplayer
	setwildbattle SPECIES_RAIKOU, BEAST_STORY_LEVEL
	waitse
	playmoncry SPECIES_RAIKOU, CRY_MODE_ENCOUNTER
	message BeastStory_Text_RaikouCry
	waitmessage
	waitmoncry
	delay 20
	playbgm MUS_ENCOUNTER_GYM_LEADER, 0
	waitbuttonpress
	setflag FLAG_SYS_SPECIAL_WILD_BATTLE
	special StartLegendaryBattle
	waitstate
	clearflag FLAG_SYS_SPECIAL_WILD_BATTLE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, BeastStory_Raikou_Defeated
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, BeastStory_Raikou_Ran
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, BeastStory_Raikou_Ran
	setflag FLAG_BEASTS_FOUGHT_RAIKOU
	release
	end

BeastStory_Raikou_Defeated::
	setflag FLAG_BEASTS_FOUGHT_RAIKOU
	goto EventScript_RemoveStaticMon
	end

BeastStory_Raikou_Ran::
	setvar VAR_0x8004, SPECIES_RAIKOU
	goto EventScript_MonFlewAway
	end

BeastStory_Text_RaikouCry:
	.string "Gyaoooh!$"

@ ---------------------------------------------------------------------------------------------------------------------
@ Entei: MtMortar_EnteiChamber
@ ---------------------------------------------------------------------------------------------------------------------

BeastStory_Entei_OnTransition::
	setflag FLAG_BEASTS_HIDE_ENTEI
	call_if_set FLAG_BEASTS_RELEASED, BeastStory_Entei_TryShow
	end

BeastStory_Entei_TryShow::
	goto_if_set FLAG_BEASTS_FOUGHT_ENTEI, EventScript_Return
	clearflag FLAG_BEASTS_HIDE_ENTEI
	return

BeastStory_Entei_OnResume::
	call_if_set FLAG_SYS_SPECIAL_WILD_BATTLE, BeastStory_Entei_TryRemove
	end

BeastStory_Entei_TryRemove::
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, EventScript_Return
	removeobject VAR_LAST_TALKED
	return

BeastStory_Entei::
	goto_if_questlog EventScript_ReleaseEnd
	special QuestLog_CutRecording
	lock
	faceplayer
	call LegendScene_Entei
	faceplayer
	setwildbattle SPECIES_ENTEI, BEAST_STORY_LEVEL
	waitse
	playmoncry SPECIES_ENTEI, CRY_MODE_ENCOUNTER
	message BeastStory_Text_EnteiCry
	waitmessage
	waitmoncry
	delay 20
	playbgm MUS_ENCOUNTER_GYM_LEADER, 0
	waitbuttonpress
	setflag FLAG_SYS_SPECIAL_WILD_BATTLE
	special StartLegendaryBattle
	waitstate
	clearflag FLAG_SYS_SPECIAL_WILD_BATTLE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, BeastStory_Entei_Defeated
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, BeastStory_Entei_Ran
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, BeastStory_Entei_Ran
	setflag FLAG_BEASTS_FOUGHT_ENTEI
	release
	end

BeastStory_Entei_Defeated::
	setflag FLAG_BEASTS_FOUGHT_ENTEI
	goto EventScript_RemoveStaticMon
	end

BeastStory_Entei_Ran::
	setvar VAR_0x8004, SPECIES_ENTEI
	goto EventScript_MonFlewAway
	end

BeastStory_Text_EnteiCry:
	.string "Groooar!$"

@ ---------------------------------------------------------------------------------------------------------------------
@ Eusine, outside the Burned Tower in Ecruteak City (appears once the beasts are released): hints Suicune.
@ ---------------------------------------------------------------------------------------------------------------------

EcruteakCity_OnTransition::
	setflag FLAG_BEASTS_HIDE_EUSINE
	call_if_set FLAG_BEASTS_RELEASED, BeastStory_EusineShow
	end

BeastStory_EusineShow::
	clearflag FLAG_BEASTS_HIDE_EUSINE
	return

BeastStory_Eusine::
	lock
	faceplayer
	goto_if_set FLAG_BEASTS_FOUGHT_SUICUNE, BeastStory_Eusine_Done
	msgbox BeastStory_Text_EusineHint, MSGBOX_DEFAULT
	release
	end

BeastStory_Eusine_Done::
	msgbox BeastStory_Text_EusineDone, MSGBOX_DEFAULT
	release
	end

BeastStory_Text_EusineHint:
	.string "EUSINE: {PLAYER}! Did you see it?\n"
	.string "SUICUNE shot out of the tower\l"
	.string "and was gone like the wind.\p"
	.string "For ten years I chased that\n"
	.string "beast. Today I finally saw it!\p"
	.string "I followed its trail to the\n"
	.string "north as far as I could.\p"
	.string "It leads up MT. SILVER, where a\n"
	.string "hidden lake lies deep inside.\p"
	.string "Go out onto the snowy mountain\n"
	.string "side and find the cave that\l"
	.string "leads back in.\p"
	.string "SUICUNE waits there. It will\n"
	.string "face a Trainer worthy of it.\p"
	.string "That means you, KANTO's\n"
	.string "CHAMPION. Go meet it!$"

BeastStory_Text_EusineDone:
	.string "EUSINE: You stood before SUICUNE\n"
	.string "at last. I am so jealous!\p"
	.string "I am happy just to know that the\n"
	.string "wind still runs through MT.\l"
	.string "SILVER. Thank you, {PLAYER}.$"

@ ---------------------------------------------------------------------------------------------------------------------
@ Morty (Ecruteak Gym): hints Entei once the beasts are released.
@ ---------------------------------------------------------------------------------------------------------------------

BeastStory_MortyEntei::
	msgbox BeastStory_Text_MortyEntei, MSGBOX_DEFAULT
	release
	end

BeastStory_Text_MortyEntei:
	.string "MORTY: I felt a stirring from the\n"
	.string "BURNED TOWER earlier.\p"
	.string "The three beasts are free.\p"
	.string "ENTEI, the one that burns with\n"
	.string "the old fire, fled to the\l"
	.string "summit of MT. MORTAR.\p"
	.string "I can see what others cannot,\n"
	.string "and I see you meeting it.\p"
	.string "Go and meet it, {PLAYER}.$"
