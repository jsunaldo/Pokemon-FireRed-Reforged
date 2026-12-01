ShoalCave_LowTideLowerRoom_MapScripts::
	.byte 0

ShoalCave_LowTideLowerRoom_EventScript_BlackBelt::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_SHOALCAVE_LOWTIDELOWERROOM_BLACKBELT, ShoalCave_LowTideLowerRoom_EventScript_BlackBelt_Done
	msgbox ShoalCave_LowTideLowerRoom_Text_BlackBeltIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_FOCUS_BAND, 1
	goto_if_eq VAR_RESULT, FALSE, ShoalCave_LowTideLowerRoom_EventScript_BlackBelt_NoRoom
	giveitem ITEM_FOCUS_BAND, 1
	setflag FLAG_HNPC_SHOALCAVE_LOWTIDELOWERROOM_BLACKBELT
	release
	end

ShoalCave_LowTideLowerRoom_EventScript_BlackBelt_Done::
	msgbox ShoalCave_LowTideLowerRoom_Text_BlackBeltDone, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideLowerRoom_EventScript_BlackBelt_NoRoom::
	msgbox ShoalCave_LowTideLowerRoom_Text_BlackBeltNoRoom, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideLowerRoom_EventScript_SignStub0::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_SHOALCAVE_LOWTIDELOWERROOM_SIGNSTUB0, ShoalCave_LowTideLowerRoom_EventScript_SignStub0_Done
	msgbox ShoalCave_LowTideLowerRoom_Text_SignStub0Intro, MSGBOX_DEFAULT
	checkitemspace ITEM_SHOAL_SALT, 1
	goto_if_eq VAR_RESULT, FALSE, ShoalCave_LowTideLowerRoom_EventScript_SignStub0_NoRoom
	giveitem ITEM_SHOAL_SALT, 1
	setflag FLAG_HNPC_SHOALCAVE_LOWTIDELOWERROOM_SIGNSTUB0
	release
	end

ShoalCave_LowTideLowerRoom_EventScript_SignStub0_Done::
	msgbox ShoalCave_LowTideLowerRoom_Text_SignStub0Done, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideLowerRoom_EventScript_SignStub0_NoRoom::
	msgbox ShoalCave_LowTideLowerRoom_Text_SignStub0NoRoom, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideLowerRoom_Text_BlackBeltIntro:
	.string "The penetrating cold around these\n"
	.string "parts is an impediment to training.\p"
	.string "But with focus, one can overcome!\p"
	.string "With this FOCUS BAND, buckle down\n"
	.string "and withstand the cold!$"

ShoalCave_LowTideLowerRoom_Text_BlackBeltDone:
	.string "The cold is still harsh here.\n"
	.string "But with focus, one can overcome!$"

ShoalCave_LowTideLowerRoom_Text_BlackBeltNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

ShoalCave_LowTideLowerRoom_Text_SignStub0Intro:
	.string "Salt crystals shimmer on the floor.\n"
	.string "You scoop some up.$"

ShoalCave_LowTideLowerRoom_Text_SignStub0Done:
	.string "Only a faint salt stain remains.$"

ShoalCave_LowTideLowerRoom_Text_SignStub0NoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"
