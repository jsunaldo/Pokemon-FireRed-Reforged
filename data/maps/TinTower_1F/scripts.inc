TinTower_1F_MapScripts::
	.byte 0

@ ---- v3-johto-items NPCs (tools_hns/items/specs) BEGIN ----
TinTower_1F_EventScript_SageC::
	msgbox TinTower_1F_Text_SageC, MSGBOX_NPC
	end

TinTower_1F_Text_SageC:
	.string "The two TOWERS are said to have\n"
	.string "been built to foster friendship\l"
	.string "and hope between POKéMON and\l"
	.string "people.\p"
	.string "That was 700 years ago, but the\n"
	.string "ideal still remains important\l"
	.string "today.$"
@ ---- v3-johto-items NPCs END ----

@ ---- v3-item-followups: CLEAR BELL gate at the stairs up (coord triggers on the three tiles that lead to the stairs) ----
TinTower_1F_EventScript_GateSage::
	lock
	faceplayer
	checkitem ITEM_CLEAR_BELL
	goto_if_eq VAR_RESULT, TRUE, TinTower_1F_EventScript_GateSageOpen
	msgbox TinTower_1F_Text_GateBlocked, MSGBOX_DEFAULT
	release
	end

TinTower_1F_EventScript_GateSageOpen::
	msgbox TinTower_1F_Text_GateOpen, MSGBOX_DEFAULT
	release
	end

TinTower_1F_EventScript_GateLeft::
	lockall
	checkitem ITEM_CLEAR_BELL
	goto_if_eq VAR_RESULT, TRUE, TinTower_1F_EventScript_GatePass
	call TinTower_1F_EventScript_GateSageNotice
	applymovement OBJ_EVENT_ID_PLAYER, TinTower_1F_Movement_FaceRight
	waitmovement 0
	msgbox TinTower_1F_Text_GateBlocked, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, TinTower_1F_Movement_PushLeft
	waitmovement 0
	releaseall
	end

TinTower_1F_EventScript_GateRight::
	lockall
	checkitem ITEM_CLEAR_BELL
	goto_if_eq VAR_RESULT, TRUE, TinTower_1F_EventScript_GatePass
	call TinTower_1F_EventScript_GateSageNotice
	applymovement OBJ_EVENT_ID_PLAYER, TinTower_1F_Movement_FaceUp
	waitmovement 0
	msgbox TinTower_1F_Text_GateBlocked, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, TinTower_1F_Movement_PushRight
	waitmovement 0
	releaseall
	end

TinTower_1F_EventScript_GateSouth::
	lockall
	checkitem ITEM_CLEAR_BELL
	goto_if_eq VAR_RESULT, TRUE, TinTower_1F_EventScript_GatePass
	call TinTower_1F_EventScript_GateSageNotice
	applymovement OBJ_EVENT_ID_PLAYER, TinTower_1F_Movement_FaceUp
	waitmovement 0
	msgbox TinTower_1F_Text_GateBlocked, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, TinTower_1F_Movement_PushLeft
	waitmovement 0
	releaseall
	end

TinTower_1F_EventScript_GatePass::
	setvar VAR_TEMP_1, 1
	call TinTower_1F_EventScript_GateSageNotice
	msgbox TinTower_1F_Text_GateOpen, MSGBOX_DEFAULT
	releaseall
	end

@ The gate sage (10,3) notices the player first so it's clear who is speaking (Jason 2026-12-10)
TinTower_1F_EventScript_GateSageNotice::
	playse SE_PIN
	applymovement LOCALID_TT1F_GATE_SAGE, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_TT1F_GATE_SAGE, Common_Movement_FacePlayer
	waitmovement 0
	return

TinTower_1F_Movement_FaceRight:
	face_right
	step_end

TinTower_1F_Movement_FaceUp:
	face_up
	step_end

TinTower_1F_Movement_PushLeft:
	walk_left
	step_end

TinTower_1F_Movement_PushRight:
	walk_right
	step_end

TinTower_1F_Text_GateBlocked:
	.string "SAGE: Halt. The way up is open\n"
	.string "only to those the tower trusts.\p"
	.string "A CLEAR BELL rings for the pure of\n"
	.string "heart. Without its chime, I cannot\l"
	.string "let you climb.$"

TinTower_1F_Text_GateOpen:
	.string "SAGE: Ah, the CLEAR BELL! Its\n"
	.string "chime rings true. The tower trusts\l"
	.string "you. Go on up.$"
@ ---- v3-item-followups END ----
