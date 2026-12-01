ShoalCave_LowTideStairsRoom_MapScripts::
	.byte 0

ShoalCave_LowTideStairsRoom_EventScript_Item0::
	finditem ITEM_ICE_HEAL
	end

ShoalCave_LowTideStairsRoom_EventScript_SignStub0::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_SHOALCAVE_LOWTIDESTAIRSROOM_SIGNSTUB0, ShoalCave_LowTideStairsRoom_EventScript_SignStub0_Done
	msgbox ShoalCave_LowTideStairsRoom_Text_SignStub0Intro, MSGBOX_DEFAULT
	checkitemspace ITEM_SHOAL_SALT, 1
	goto_if_eq VAR_RESULT, FALSE, ShoalCave_LowTideStairsRoom_EventScript_SignStub0_NoRoom
	giveitem ITEM_SHOAL_SALT, 1
	setflag FLAG_HNPC_SHOALCAVE_LOWTIDESTAIRSROOM_SIGNSTUB0
	release
	end

ShoalCave_LowTideStairsRoom_EventScript_SignStub0_Done::
	msgbox ShoalCave_LowTideStairsRoom_Text_SignStub0Done, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideStairsRoom_EventScript_SignStub0_NoRoom::
	msgbox ShoalCave_LowTideStairsRoom_Text_SignStub0NoRoom, MSGBOX_DEFAULT
	release
	end

ShoalCave_LowTideStairsRoom_Text_SignStub0Intro:
	.string "A pile of salt crystals sits here.\n"
	.string "You scoop some up.$"

ShoalCave_LowTideStairsRoom_Text_SignStub0Done:
	.string "Only bare dirt is left here.$"

ShoalCave_LowTideStairsRoom_Text_SignStub0NoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"
