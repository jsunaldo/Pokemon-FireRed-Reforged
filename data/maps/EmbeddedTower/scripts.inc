@ The room is empty except for BAOBA's JOHTO STAMP (an item-ball object). Baoba (JohtoSafariGate_Lobby) says it is here (FLAG_JOHTO_STAMP_HIDDEN).
@ The ball's object flag hides it when SET: it starts hidden, OnTransition shows it once Baoba has spoken, and the pickup
@ sets it again. Taking the stamp gives the RANGER PASS if the player has none, then sets FLAG_RANGER_STAMP_JOHTO
@ (the Johto gate offers FREE ROAM). OnTransition keeps a stamped ball from ever reappearing.

EmbeddedTower_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, EmbeddedTower_OnTransition
	.byte 0

EmbeddedTower_OnTransition::
	goto_if_set FLAG_RANGER_STAMP_JOHTO, EmbeddedTower_EventScript_HideBall
	goto_if_unset FLAG_JOHTO_STAMP_HIDDEN, EmbeddedTower_EventScript_HideBall
	clearflag FLAG_HIDE_JOHTO_STAMP_BALL
	end

EmbeddedTower_EventScript_HideBall::
	setflag FLAG_HIDE_JOHTO_STAMP_BALL
	end

EmbeddedTower_EventScript_JohtoStamp::
	lockall
	msgbox EmbeddedTower_Text_FoundStamp, MSGBOX_DEFAULT
	checkitem ITEM_RANGER_PASS
	goto_if_eq VAR_RESULT, TRUE, EmbeddedTower_EventScript_StampPass
	msgbox EmbeddedTower_Text_NoPass, MSGBOX_DEFAULT
	giveitem ITEM_RANGER_PASS
EmbeddedTower_EventScript_StampPass::
	setflag FLAG_RANGER_STAMP_JOHTO
	textcolor NPC_TEXT_COLOR_NEUTRAL
	playfanfare MUS_OBTAIN_KEY_ITEM
	message EmbeddedTower_Text_Stamped
	waitfanfare
	waitbuttonpress
	call EventScript_RestorePrevTextColor
	setflag FLAG_HIDE_JOHTO_STAMP_BALL
	removeobject VAR_LAST_TALKED
	releaseall
	end

EmbeddedTower_Text_FoundStamp::
	.string "{PLAYER} found BAOBA's\n"
	.string "JOHTO STAMP!$"

EmbeddedTower_Text_NoPass::
	.string "{PLAYER} has no RANGER PASS yet,\n"
	.string "so a spare came with the stamp.$"

EmbeddedTower_Text_Stamped::
	.string "The RANGER PASS was stamped\n"
	.string "JOHTO!$"
