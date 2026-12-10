EcruteakCity_SageOffice1_MapScripts::
	.byte 0

EcruteakCity_SageOffice1_EventScript_Sign::
	msgbox EcruteakCity_SageOffice1_Text_Sign, MSGBOX_SIGN
	end

EcruteakCity_SageOffice1_Text_Sign:
	.string "The bell of tin rings clearly for\n"
	.string "those under the tower's wing.$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ emptysweep BEGIN

EcruteakCity_SageOffice1_EventScript_SageGuard::
	lock
	faceplayer
	checkitem ITEM_CLEAR_BELL
	goto_if_eq VAR_RESULT, TRUE, EcruteakCity_SageOffice1_EventScript_SageGuard_Bell
	msgbox EcruteakCity_SageOffice1_Text_SageGuard_NoBell, MSGBOX_DEFAULT
	release
	end

EcruteakCity_SageOffice1_EventScript_SageGuard_Bell:
	msgbox EcruteakCity_SageOffice1_Text_SageGuard_Bell, MSGBOX_DEFAULT
	release
	end

EcruteakCity_SageOffice1_Text_SageGuard_NoBell:
	.string "The TIN TOWER is open only to those\n"
	.string "who carry the CLEAR BELL.\p"
	.string "Its chime tells us who the tower can\n"
	.string "trust.$"

EcruteakCity_SageOffice1_Text_SageGuard_Bell:
	.string "That bell's chime is indicative of\n"
	.string "the bearer's soul.\p"
	.string "You... Truly are worthy.$"

EcruteakCity_SageOffice1_EventScript_SageWanderer::
	msgbox EcruteakCity_SageOffice1_Text_SageWanderer, MSGBOX_NPC
	end

EcruteakCity_SageOffice1_Text_SageWanderer:
	.string "The TIN TOWER ahead is a nine-tier\n"
	.string "tower of divine beauty.\p"
	.string "It soothes the soul of all who see\n"
	.string "it.$"

EcruteakCity_SageOffice1_EventScript_Gramps::
	msgbox EcruteakCity_SageOffice1_Text_Gramps, MSGBOX_NPC
	end

EcruteakCity_SageOffice1_Text_Gramps:
	.string "Two towers... Two POKéMON...\p"
	.string "But when one burned down, both\n"
	.string "POKéMON flew away, never to return.$"
@ emptysweep END
@ ---- v3-npc END ----
