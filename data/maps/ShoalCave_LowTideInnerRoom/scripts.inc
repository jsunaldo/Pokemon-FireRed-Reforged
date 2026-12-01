ShoalCave_LowTideInnerRoom_MapScripts::
	.byte 0

ShoalCave_LowTideInnerRoom_EventScript_Item0::
	finditem ITEM_RARE_CANDY
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub0::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB0, ShoalCave_LowTideInnerRoom_EventScript_SignStub0_Done
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub0Intro, MSGBOX_DEFAULT
	checkitemspace ITEM_SHOAL_SALT, 1
	goto_if_eq VAR_RESULT, FALSE, ShoalCave_LowTideInnerRoom_EventScript_SignStub0_NoRoom
	giveitem ITEM_SHOAL_SALT, 1
	setflag FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB0
	release
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub0_Done::
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub0Done, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub0_NoRoom::
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub0NoRoom, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub1::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB1, ShoalCave_LowTideInnerRoom_EventScript_SignStub1_Done
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub1Intro, MSGBOX_DEFAULT
	checkitemspace ITEM_SHOAL_SALT, 1
	goto_if_eq VAR_RESULT, FALSE, ShoalCave_LowTideInnerRoom_EventScript_SignStub1_NoRoom
	giveitem ITEM_SHOAL_SALT, 1
	setflag FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB1
	release
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub1_Done::
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub1Done, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub1_NoRoom::
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub1NoRoom, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub2::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB2, ShoalCave_LowTideInnerRoom_EventScript_SignStub2_Done
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub2Intro, MSGBOX_DEFAULT
	checkitemspace ITEM_SHOAL_SHELL, 1
	goto_if_eq VAR_RESULT, FALSE, ShoalCave_LowTideInnerRoom_EventScript_SignStub2_NoRoom
	giveitem ITEM_SHOAL_SHELL, 1
	setflag FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB2
	release
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub2_Done::
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub2Done, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub2_NoRoom::
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub2NoRoom, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub3::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB3, ShoalCave_LowTideInnerRoom_EventScript_SignStub3_Done
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub3Intro, MSGBOX_DEFAULT
	checkitemspace ITEM_SHOAL_SHELL, 1
	goto_if_eq VAR_RESULT, FALSE, ShoalCave_LowTideInnerRoom_EventScript_SignStub3_NoRoom
	giveitem ITEM_SHOAL_SHELL, 1
	setflag FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB3
	release
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub3_Done::
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub3Done, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub3_NoRoom::
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub3NoRoom, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub4::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB4, ShoalCave_LowTideInnerRoom_EventScript_SignStub4_Done
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub4Intro, MSGBOX_DEFAULT
	checkitemspace ITEM_SHOAL_SHELL, 1
	goto_if_eq VAR_RESULT, FALSE, ShoalCave_LowTideInnerRoom_EventScript_SignStub4_NoRoom
	giveitem ITEM_SHOAL_SHELL, 1
	setflag FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB4
	release
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub4_Done::
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub4Done, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub4_NoRoom::
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub4NoRoom, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub5::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB5, ShoalCave_LowTideInnerRoom_EventScript_SignStub5_Done
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub5Intro, MSGBOX_DEFAULT
	checkitemspace ITEM_SHOAL_SHELL, 1
	goto_if_eq VAR_RESULT, FALSE, ShoalCave_LowTideInnerRoom_EventScript_SignStub5_NoRoom
	giveitem ITEM_SHOAL_SHELL, 1
	setflag FLAG_HNPC_SHOALCAVE_LOWTIDEINNERROOM_SIGNSTUB5
	release
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub5_Done::
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub5Done, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideInnerRoom_EventScript_SignStub5_NoRoom::
	msgbox ShoalCave_LowTideInnerRoom_Text_SignStub5NoRoom, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideInnerRoom_Text_SignStub0Intro:
	.string "A pile of white salt crystals is\n"
	.string "here.\l"
	.string "You scoop some up.$"

ShoalCave_LowTideInnerRoom_Text_SignStub0Done:
	.string "Only a faint salt stain is left\n"
	.string "here.$"

ShoalCave_LowTideInnerRoom_Text_SignStub0NoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

ShoalCave_LowTideInnerRoom_Text_SignStub1Intro:
	.string "Salt crystals glitter in the dirt.\n"
	.string "You scoop some up.$"

ShoalCave_LowTideInnerRoom_Text_SignStub1Done:
	.string "Nothing but bare dirt remains here.$"

ShoalCave_LowTideInnerRoom_Text_SignStub1NoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

ShoalCave_LowTideInnerRoom_Text_SignStub2Intro:
	.string "A pale shell is wedged in the rock.\n"
	.string "You pry it loose.$"

ShoalCave_LowTideInnerRoom_Text_SignStub2Done:
	.string "Only an empty hollow is left here.$"

ShoalCave_LowTideInnerRoom_Text_SignStub2NoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

ShoalCave_LowTideInnerRoom_Text_SignStub3Intro:
	.string "A pale shell glints among the\n"
	.string "stones.\l"
	.string "You pry it loose.$"

ShoalCave_LowTideInnerRoom_Text_SignStub3Done:
	.string "There is only a bare patch of stone.$"

ShoalCave_LowTideInnerRoom_Text_SignStub3NoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

ShoalCave_LowTideInnerRoom_Text_SignStub4Intro:
	.string "A shell lies half buried in the\n"
	.string "rock.\l"
	.string "You pry it loose.$"

ShoalCave_LowTideInnerRoom_Text_SignStub4Done:
	.string "An empty hollow is all that is left.$"

ShoalCave_LowTideInnerRoom_Text_SignStub4NoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

ShoalCave_LowTideInnerRoom_Text_SignStub5Intro:
	.string "A small shell shines in a crack.\n"
	.string "You pry it loose.$"

ShoalCave_LowTideInnerRoom_Text_SignStub5Done:
	.string "The crack is empty now.$"

ShoalCave_LowTideInnerRoom_Text_SignStub5NoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"
