VioletCity_MapScripts::
	.byte 0

VioletCity_EventScript_GymSign::
	msgbox VioletCity_Text_GymSign, MSGBOX_SIGN
	end

VioletCity_Text_GymSign:
	.string "VIOLET CITY\n"
	.string "POKéMON GYM\l"
	.string "LEADER: FALKNER\p"
	.string "The Elegant Master of Flying\n"
	.string "POKéMON$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
VioletCity_EventScript_Lass::
	msgbox VioletCity_Text_Lass, MSGBOX_NPC
	end

VioletCity_Text_Lass:
	.string "Ghosts are rumored to appear\n"
	.string "in SPROUT TOWER.\p"
	.string "Normal-type moves can't touch\n"
	.string "them, so bring something else.$"

VioletCity_EventScript_Boy::
	msgbox VioletCity_Text_Boy, MSGBOX_NPC
	end

VioletCity_Text_Boy:
	.string "Hey, you're a POKéMON trainer?\p"
	.string "If you head to the ACADEMY,\n"
	.string "you might learn something new!$"

VioletCity_EventScript_Gramps::
	msgbox VioletCity_Text_Gramps, MSGBOX_NPC
	end

VioletCity_Text_Gramps:
	.string "FALKNER, from the VIOLET\n"
	.string "POKéMON GYM, is a fine trainer!\p"
	.string "He inherited his father's gym\n"
	.string "and has done a great job with\l"
	.string "it.$"

VioletCity_EventScript_Youngster::
	lock
	faceplayer
	goto_if_unset FLAG_JOHTO_SUDOWOODO_GONE, VioletCity_EventScript_Youngster_Post
	msgbox VioletCity_Text_Youngster_Pre, MSGBOX_DEFAULT
	release
	end

VioletCity_EventScript_Youngster_Post::
	msgbox VioletCity_Text_Youngster, MSGBOX_DEFAULT
	release
	end

VioletCity_Text_Youngster:
	.string "I saw a wiggly tree up ahead!\p"
	.string "If you touch it, it squirms\n"
	.string "and dances! Cool!$"

VioletCity_Text_Youngster_Pre:
	.string "The wiggly tree up ahead is gone!\p"
	.string "I guess it was a POKéMON all along.$"

VioletCity_EventScript_FollowerYoungster::
	msgbox VioletCity_Text_FollowerYoungster, MSGBOX_NPC
	end

VioletCity_Text_FollowerYoungster:
	.string "Your POKéMON walks with you\n"
	.string "everywhere, even inside buildings\p"
	.string "and caves!\n"
	.string "Mine never leaves my side.$"
@ ---- v3-npc END ----
