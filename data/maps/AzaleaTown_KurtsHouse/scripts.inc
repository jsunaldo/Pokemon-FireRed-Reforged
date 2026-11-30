AzaleaTown_KurtsHouse_MapScripts::
	.byte 0

@ Kurt. The GS BALL event (data/scripts/johto_legends.inc) takes over his talk while it is active.
AzaleaTown_KurtsHouse_EventScript_Kurt::
	lock
	faceplayer
	call Legends_Kurt_GSBall
	goto_if_eq VAR_RESULT, TRUE, AzaleaTown_KurtsHouse_EventScript_KurtDone
	msgbox AzaleaTown_KurtsHouse_Text_KurtBusy, MSGBOX_DEFAULT
AzaleaTown_KurtsHouse_EventScript_KurtDone::
	release
	end

AzaleaTown_KurtsHouse_Text_KurtBusy:
	.string "KURT: I make BALLS here.\p"
	.string "I'm too busy to take orders right\n"
	.string "now. Come back another time.$"

