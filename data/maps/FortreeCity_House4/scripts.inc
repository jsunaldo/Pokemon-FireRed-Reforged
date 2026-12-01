FortreeCity_House4_MapScripts::
	.byte 0

FortreeCity_House4_EventScript_Woman::
	msgbox FortreeCity_House4_Text_BringsWorldCloserTogether, MSGBOX_NPC
	end

FortreeCity_House4_EventScript_Boy::
	msgbox FortreeCity_House4_Text_Boy, MSGBOX_NPC
	end

FortreeCity_House4_Text_BringsWorldCloserTogether:
	.string "By being together with POKéMON,\n"
	.string "people make more and more friends.\p"
	.string "And that brings the world closer\n"
	.string "together. I think it's wonderful!$"

FortreeCity_House4_Text_Boy:
	.string "My favorite POKéMON are the birds.\p"
	.string "WINONA's flyers glide over the\n"
	.string "treehouses every morning.\p"
	.string "I time my breakfast to them.$"
