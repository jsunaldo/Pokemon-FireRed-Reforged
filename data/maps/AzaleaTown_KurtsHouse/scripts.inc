AzaleaTown_KurtsHouse_MapScripts::
	.byte 0

@ The GS BALL event (data/scripts/johto_legends.inc) takes over his talk while it is active.
AzaleaTown_KurtsHouse_EventScript_Kurt::
	lock
	faceplayer
	call Legends_Kurt_GSBall
	goto_if_eq VAR_RESULT, TRUE, AzaleaTown_KurtsHouse_EventScript_KurtDone
	msgbox AzaleaTown_KurtsHouse_Text_Kurt, MSGBOX_DEFAULT
AzaleaTown_KurtsHouse_EventScript_KurtDone::
	release
	end

AzaleaTown_KurtsHouse_EventScript_Girl::
	lock
	faceplayer
	msgbox AzaleaTown_KurtsHouse_Text_Girl, MSGBOX_DEFAULT
	release
	end

AzaleaTown_KurtsHouse_Text_Kurt:
	.string "KURT: Hm? You want BALLs made?\n"
	.string "You will have to wait your turn.\p"
	.string "I lost days of work. TEAM ROCKET\n"
	.string "stormed into the SLOWPOKE WELL and\l"
	.string "started cutting off SLOWPOKE tails.\p"
	.string "It was not that long ago. They had\n"
	.string "only just broken up, and there they\l"
	.string "were again!\p"
	.string "A young trainer named GOLD went down\n"
	.string "there and drove every one of them\l"
	.string "out. The WELL is quiet again.\p"
	.string "Good lad. I still owe him a BALL.$"

AzaleaTown_KurtsHouse_Text_Girl:
	.string "Grandpa has been grumpy since the\n"
	.string "ROCKETs came to town.\p"
	.string "But GOLD chased them away and the\n"
	.string "SLOWPOKE are safe again!$"
