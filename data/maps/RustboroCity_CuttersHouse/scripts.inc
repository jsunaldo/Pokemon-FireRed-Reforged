RustboroCity_CuttersHouse_MapScripts::
	.byte 0

RustboroCity_CuttersHouse_EventScript_Cutter::
	msgbox RustboroCity_CuttersHouse_Text_Cutter, MSGBOX_NPC
	end

RustboroCity_CuttersHouse_EventScript_Lass::
	msgbox RustboroCity_CuttersHouse_Text_DadHelpedClearLandOfTrees, MSGBOX_NPC
	end

RustboroCity_CuttersHouse_Text_DadHelpedClearLandOfTrees:
	.string "When they were expanding the city of\n"
	.string "RUSTBORO, my dad helped out.\p"
	.string "He cleared the land of trees with\n"
	.string "a MACHETE.$"

RustboroCity_CuttersHouse_Text_Cutter:
	.string "That determined expression...\p"
	.string "I can tell you're a skilled TRAINER.\p"
	.string "With a MACHETE, thin trees fall\n"
	.string "right\l"
	.string "away. It never wears out, either.$"
