Route32_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Route32_PokemonCenter_OnTransition
	.byte 0

Route32_PokemonCenter_OnTransition::
	setrespawn HEAL_LOCATION_JOHTO_ROUTE32
	end

Route32_PokemonCenter_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ pcnpc BEGIN

Route32_PokemonCenter_EventScript_FishingGuru::
	lock
	faceplayer
	checkitem ITEM_OLD_ROD, 1
	goto_if_eq VAR_RESULT, TRUE, Route32_PokemonCenter_EventScript_FishingGuru_Have
	msgbox Route32_PokemonCenter_Text_FishingGuru_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Route32_PokemonCenter_EventScript_FishingGuru_No
	checkitemspace ITEM_OLD_ROD, 1
	goto_if_eq VAR_RESULT, FALSE, Route32_PokemonCenter_EventScript_FishingGuru_NoRoom
	msgbox Route32_PokemonCenter_Text_FishingGuru_Yes, MSGBOX_DEFAULT
	giveitem ITEM_OLD_ROD, 1
	msgbox Route32_PokemonCenter_Text_FishingGuru_Gave, MSGBOX_DEFAULT
	release
	end

Route32_PokemonCenter_EventScript_FishingGuru_Have:
	msgbox Route32_PokemonCenter_Text_FishingGuru, MSGBOX_DEFAULT
	release
	end

Route32_PokemonCenter_EventScript_FishingGuru_No:
	msgbox Route32_PokemonCenter_Text_FishingGuru_Refused, MSGBOX_DEFAULT
	release
	end

Route32_PokemonCenter_EventScript_FishingGuru_NoRoom:
	msgbox Route32_PokemonCenter_Text_FishingGuru_NoRoomText, MSGBOX_DEFAULT
	release
	end

Route32_PokemonCenter_Text_FishingGuru:
	.string "Yo, kid. How are they biting?$"

Route32_PokemonCenter_Text_FishingGuru_Ask:
	.string "This is a great fishing spot.\p"
	.string "You saw people fishing? How about\n"
	.string "you?\p"
	.string "Would you like one of my RODS?$"

Route32_PokemonCenter_Text_FishingGuru_Yes:
	.string "Heh, that's good to hear.\p"
	.string "Now you're an angler too!$"

Route32_PokemonCenter_Text_FishingGuru_Gave:
	.string "Fishing is great!\p"
	.string "If there's water, be it the sea or a\n"
	.string "stream, try out your ROD.$"

Route32_PokemonCenter_Text_FishingGuru_Refused:
	.string "Oh. That's rather disappointing.$"

Route32_PokemonCenter_Text_FishingGuru_NoRoomText:
	.string "Your BAG is full.\p"
	.string "Make some room and come see me\n"
	.string "again.$"

Route32_PokemonCenter_EventScript_CooltrainerF::
	msgbox Route32_PokemonCenter_Text_CooltrainerF, MSGBOX_NPC
	end

Route32_PokemonCenter_Text_CooltrainerF:
	.string "What should I make my POKéMON hold?\p"
	.string "Maybe an item that increases ATTACK\n"
	.string "power.$"
@ pcnpc END
@ ---- v3-npc END ----
