Route26_House1_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
Route26_House1_EventScript_HealWoman::
	lock
	faceplayer
	msgbox Route26_House1_Text_HealHouseRest, MSGBOX_DEFAULT
	call EventScript_OutOfCenterPartyHeal
	msgbox Route26_House1_Text_HealHouseKeepAtIt, MSGBOX_DEFAULT
	release
	end

Route26_House1_Text_HealHouseRest:
	.string "Your POKéMON look a little tired.\p"
	.string "You should rest them a while.$"

Route26_House1_Text_HealHouseKeepAtIt:
	.string "There!\p"
	.string "Your POKéMON are looking good!\p"
	.string "Keep at it!$"
@ ---- v3-npc END ----
