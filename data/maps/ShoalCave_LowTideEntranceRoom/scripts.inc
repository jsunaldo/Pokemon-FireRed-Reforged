ShoalCave_LowTideEntranceRoom_MapScripts::
	.byte 0

ShoalCave_LowTideEntranceRoom_EventScript_Item0::
	finditem ITEM_BIG_PEARL
	end

ShoalCave_LowTideEntranceRoom_EventScript_ShellBellExpert::
	msgbox ShoalCave_LowTideEntranceRoom_Text_ShellBellExpert, MSGBOX_NPC
	end

ShoalCave_LowTideEntranceRoom_Text_ShellBellExpert:
	.string "The tide is out, so the cave is\n"
	.string "open.\p"
	.string "Deep inside, SHOAL SALT and SHOAL\n"
	.string "SHELLS can be found.\p"
	.string "Mind your footing on the wet rock.$"

@ v3-hoenn-reach: the exit tile (20,30) had Emerald's MB_SHOAL_CAVE_ENTRANCE behaviour, which FR has no equivalent for (plain tile), so its
@ warp event never fired and the cave had no way out. A coord trigger on the tile does the warp (Route 125 warp 0).
ShoalCave_LowTideEntranceRoom_EventScript_Exit::
	lockall
	warp MAP_ROUTE125, 0
	waitstate
	releaseall
	end
