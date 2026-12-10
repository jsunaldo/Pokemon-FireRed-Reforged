@ v3 beast story (branch v3-beast-story). The Burned Tower B1F release scene (data/maps/BurnedTower_B1F/scripts.inc) sets
@ FLAG_BEASTS_RELEASED; after that Suicune, Raikou and Entei each wait at their own map as a one-time static Lv 40 battle
@ (Crystal Legacy / Heart & Soul level), the same pattern as Ho-Oh and Lugia in johto_legends.inc: setwildbattle +
@ StartLegendaryBattle (randomizer-aware), fleeing leaves it there, winning or catching it removes it for good.
@ Hint givers: Eusine (Burned Tower B1F scene, then the Mt. Silver grotto) for Suicune, the Kimono Girls (Dance Theater) for Raikou, Morty for Entei.

@ ---------------------------------------------------------------------------------------------------------------------
@ Suicune: MtSilver_SuicuneGrotto
@ ---------------------------------------------------------------------------------------------------------------------

BeastStory_Suicune_OnTransition::
	setflag FLAG_BEASTS_HIDE_SUICUNE
	setflag FLAG_BEASTS_HIDE_EUSINE_SILVER
	call_if_set FLAG_BEASTS_RELEASED, BeastStory_Suicune_TryShow
	end

BeastStory_Suicune_TryShow::
	goto_if_set FLAG_BEASTS_FOUGHT_SUICUNE, EventScript_Return
	clearflag FLAG_BEASTS_HIDE_SUICUNE
	goto_if_set FLAG_BEASTS_EUSINE_SILVER_DONE, EventScript_Return
	clearflag FLAG_BEASTS_HIDE_EUSINE_SILVER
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

@ Eusine at the Mt. Silver grotto (v3): hidden until the beasts are released, and for good once SUICUNE has been fought/caught or he has been
@ beaten (FLAG_BEASTS_EUSINE_SILVER_DONE). He stands on the shore strip just left of the entrance (lake rim, row 8), facing the arrival tile, and challenges whoever walks in.
@ The trainer flag is the battle gate; the DONE flag keeps him gone after he steps aside. Team: Crystal's, evolved (TRAINER_EUSINE).
BeastStory_EusineSilver::
	trainerbattle_single TRAINER_EUSINE, BeastStory_Text_EusineSilverSeen, BeastStory_Text_EusineSilverBeaten
	msgbox BeastStory_Text_EusineSilverAfter, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_MT_SILVER_SUICUNE_GROTTO_EUSINE, BeastStory_Movement_EusineSilverLeave
	waitmovement 0
	removeobject LOCALID_MT_SILVER_SUICUNE_GROTTO_EUSINE
	setflag FLAG_BEASTS_HIDE_EUSINE_SILVER
	setflag FLAG_BEASTS_EUSINE_SILVER_DONE
	releaseall
	end

BeastStory_Movement_EusineSilverLeave:
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	step_end

BeastStory_Text_EusineSilverSeen:
	.string "EUSINE: ...! You came to MT.\n"
	.string "SILVER, too!\p"
	.string "SUICUNE is somewhere in this\n"
	.string "cave. I can feel it.\p"
	.string "For ten years I have chased it.\n"
	.string "I want to be the one to catch it!\p"
	.string "{PLAYER}, battle me! If you win,\n"
	.string "you are worthy of SUICUNE.$"

BeastStory_Text_EusineSilverBeaten:
	.string "EUSINE: Incredible...\n"
	.string "I could not touch you!$"

BeastStory_Text_EusineSilverAfter:
	.string "EUSINE: SUICUNE chooses its own\n"
	.string "Trainer, and it chose you.\p"
	.string "I will step aside. Go on,\n"
	.string "{PLAYER}. Meet SUICUNE!\p"
	.string "I will be cheering for you.$"

BeastStory_Text_EnteiCry:
	.string "Groooar!$"

@ ---------------------------------------------------------------------------------------------------------------------
@ Eusine. v3: he no longer stands outside the Burned Tower; he turns up in the B1F release scene (BurnedTower_B1F/scripts.inc), then
@ waits at the Mt. Silver grotto (below) until the player has faced SUICUNE.
@ ---------------------------------------------------------------------------------------------------------------------

EcruteakCity_OnTransition::
	setflag FLAG_BEASTS_HIDE_EUSINE
	end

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
