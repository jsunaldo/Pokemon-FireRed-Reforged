GraniteCave_1F_MapScripts::
	.byte 0

GraniteCave_1F_EventScript_Hiker::
	msgbox GraniteCave_1F_Text_Hiker, MSGBOX_NPC
	end

GraniteCave_1F_EventScript_Item1::
	finditem ITEM_ESCAPE_ROPE
	end

GraniteCave_1F_Text_Hiker:
	.string "Hey, you.\p"
	.string "It gets awfully dark ahead.\p"
	.string "STEVEN went through here once.\p"
	.string "Use the LANTERN to light the way.\p"
	.string "It'll show you even the inkiest\n"
	.string "dark.$"
