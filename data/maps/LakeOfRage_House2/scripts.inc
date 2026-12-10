LakeOfRage_House2_MapScripts::
	.byte 0


@ Crystal's Magikarp length rater. The lake is "normal" once the Mahogany hideout is cleared (same gate as the fisherman outside).
@ Uses the game's shared MAGIKARP size record (the same special as the Route 12 Fishing Guru); a new record pays an ELIXIR.
LakeOfRage_House2_EventScript_FishingGuru::
	lock
	faceplayer
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_MAHOGANY_DONE, LakeOfRage_House2_EventScript_LakeIsNormal
	goto_if_set FLAG_LAKE_GURU_TOLD_HISTORY, LakeOfRage_House2_EventScript_MenInBlack
	msgbox LakeOfRage_House2_Text_LakeHistory, MSGBOX_DEFAULT
	setflag FLAG_LAKE_GURU_TOLD_HISTORY
	release
	end

LakeOfRage_House2_EventScript_MenInBlack::
	msgbox LakeOfRage_House2_Text_MenInBlack, MSGBOX_DEFAULT
	release
	end

LakeOfRage_House2_EventScript_LakeIsNormal::
	setvar VAR_0x8004, SPECIES_MAGIKARP
	specialvar VAR_RESULT, DoesPlayerPartyContainSpecies
	goto_if_eq VAR_RESULT, FALSE, LakeOfRage_House2_EventScript_AskForMagikarp
	checkitemspace ITEM_ELIXIR
	goto_if_eq VAR_RESULT, FALSE, LakeOfRage_House2_EventScript_NoRoom
	msgbox LakeOfRage_House2_Text_YouHaveAMagikarp, MSGBOX_DEFAULT
	special GetMagikarpSizeRecordInfo
	special ChoosePartyMon
	waitstate
	copyvar VAR_RESULT, VAR_0x8004
	goto_if_ge VAR_RESULT, PARTY_SIZE, LakeOfRage_House2_EventScript_Refused
	special CompareMagikarpSize
	goto_if_eq VAR_RESULT, 1, LakeOfRage_House2_EventScript_NotMagikarp
	goto_if_eq VAR_RESULT, 3, LakeOfRage_House2_EventScript_NewRecord
	msgbox LakeOfRage_House2_Text_TooShort, MSGBOX_DEFAULT
	release
	end

LakeOfRage_House2_EventScript_AskForMagikarp::
	msgbox LakeOfRage_House2_Text_WorldsLargestMagikarp, MSGBOX_DEFAULT
	release
	end

LakeOfRage_House2_EventScript_NewRecord::
	msgbox LakeOfRage_House2_Text_Memento, MSGBOX_DEFAULT
	giveitem ITEM_ELIXIR
	msgbox LakeOfRage_House2_Text_Bonus, MSGBOX_DEFAULT
	release
	end

LakeOfRage_House2_EventScript_NotMagikarp::
	msgbox LakeOfRage_House2_Text_NotMagikarp, MSGBOX_DEFAULT
	release
	end

LakeOfRage_House2_EventScript_Refused::
	msgbox LakeOfRage_House2_Text_Refused, MSGBOX_DEFAULT
	release
	end

LakeOfRage_House2_EventScript_NoRoom::
	msgbox LakeOfRage_House2_Text_NoRoom, MSGBOX_DEFAULT
	release
	end

LakeOfRage_House2_Text_LakeHistory:
	.string "LAKE OF RAGE is actually a crater\n"
	.string "made by rampaging GYARADOS.\p"
	.string "The crater filled up with rainwater\n"
	.string "and the LAKE was formed.\p"
	.string "That's the story passed on from my\n"
	.string "Grandpa's great-great-grandpa.\p"
	.string "It used to be that you could catch\n"
	.string "lively MAGIKARP there, but…\p"
	.string "I don't understand what's happening.$"

LakeOfRage_House2_Text_MenInBlack:
	.string "The LAKE hasn't been normal since\n"
	.string "those men wearing black arrived.$"

LakeOfRage_House2_Text_WorldsLargestMagikarp:
	.string "LAKE OF RAGE is back to normal.\p"
	.string "The MAGIKARP have returned.\p"
	.string "I may yet realize my dream of\n"
	.string "seeing the world's largest MAGIKARP.\p"
	.string "Do you have a ROD?\n"
	.string "Please help me if you do.$"

LakeOfRage_House2_Text_YouHaveAMagikarp:
	.string "Ah, you have a MAGIKARP!\n"
	.string "Let's see how big that baby is.$"

LakeOfRage_House2_Text_Memento:
	.string "Wow! This one is outstanding!\p"
	.string "I tip my hat to you!\p"
	.string "Take this as a memento!$"

LakeOfRage_House2_Text_Bonus:
	.string "The record is the important thing.\p"
	.string "Think of that as a bonus!$"

LakeOfRage_House2_Text_TooShort:
	.string "Wow! This one is outstanding!\p"
	.string "…I wish I could say that, but I've\n"
	.string "seen a bigger one before.$"

LakeOfRage_House2_Text_NotMagikarp:
	.string "What? That's not a MAGIKARP!$"

LakeOfRage_House2_Text_Refused:
	.string "Oh… So you didn't get one good\n"
	.string "enough to show me?\p"
	.string "Maybe next time.$"

LakeOfRage_House2_Text_NoRoom:
	.string "Your BAG is full.\p"
	.string "Make some room first. I'd like to\n"
	.string "give you something if you set a\l"
	.string "new record.$"
