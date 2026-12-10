Mahoganytown_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Mahoganytown_OnTransition
	.byte 0

@ sceneA: the RAGECANDYBAR merchant is gone once the Rocket hideout is cleared
Mahoganytown_OnTransition:
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_MAHOGANY_DONE, Mahoganytown_EventScript_MerchantGone
	end

Mahoganytown_EventScript_MerchantGone::
	setflag FLAG_HIDE_MAHOGANY_MERCHANT
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
MahoganyTown_EventScript_Gramps::
	lock
	faceplayer
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_MAHOGANY_DONE, MahoganyTown_EventScript_Gramps_Post
	msgbox MahoganyTown_Text_GrampsClearedRocketHideout_Pre, MSGBOX_DEFAULT
	release
	end

MahoganyTown_EventScript_Gramps_Post::
	msgbox MahoganyTown_Text_GrampsClearedRocketHideout, MSGBOX_DEFAULT
	release
	end

MahoganyTown_Text_GrampsClearedRocketHideout:
	.string "MAGIKARP have returned to LAKE\n"
	.string "OF RAGE.\p"
	.string "That should be good news for the\n"
	.string "anglers there.$"

MahoganyTown_Text_GrampsClearedRocketHideout_Pre:
	.string "LAKE OF RAGE is up north of here.\n"
	.string "It's famous for its MAGIKARP.$"

MahoganyTown_EventScript_Lass::
	msgbox MahoganyTown_Text_Lass, MSGBOX_NPC
	end

MahoganyTown_Text_Lass:
	.string "Visit Grandma's shop. She sells\n"
	.string "stuff that nobody else has.$"
@ ---- v3-npc END ----

MahoganyTown_EventScript_Sign::
	lock
	msgbox MahoganyTown_Text_Sign, MSGBOX_SIGN
	closemessage
	release
	end

MahoganyTown_Text_Sign:
    .string "MAHOGANY TOWN\p"
    .string "Welcome to the Home of the Ninja$"

MahoganyTown_EventScript_CandybarSign::
	lock
	msgbox MahoganyTown_Text_RagecandybarSign, MSGBOX_SIGN
	closemessage
	release
	end

MahoganyTown_Text_RagecandybarSign:
    .string "While visiting MAHOGANY TOWN, try\n"
    .string "a RAGECANDYBAR!$"

MahoganyTown_EventScript_GymSign::
	lock
	msgbox MahoganyTown_Text_GymSign, MSGBOX_SIGN
	closemessage
	release
	end

MahoganyTown_Text_GymSign:
    .string "MAHOGANY TOWN\n"
    .string "POKéMON GYM\l"
    .string "LEADER: PRYCE\p"
    .string "The Teacher of Winter's Harshness$"

@ ---- sceneA: RAGECANDYBAR merchant (Crystal RageCandyBarMerchantScript) ----
MahoganyTown_EventScript_MerchantTrigger::
	lockall
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_MAHOGANY_DONE, MahoganyTown_EventScript_MerchantTriggerDone
	goto_if_set FLAG_MAHOGANY_MERCHANT_MET, MahoganyTown_EventScript_MerchantTriggerDone
	setflag FLAG_MAHOGANY_MERCHANT_MET
	applymovement 3, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement OBJ_EVENT_ID_PLAYER, MahoganyTown_Movement_FaceUp
	waitmovement 0
	getplayerxy VAR_TEMP_1, VAR_TEMP_2
	call_if_eq VAR_TEMP_2, 14, MahoganyTown_EventScript_WalkUp2
	call_if_eq VAR_TEMP_2, 13, MahoganyTown_EventScript_WalkUp1
	goto MahoganyTown_EventScript_MerchantSell
	end

MahoganyTown_EventScript_MerchantTriggerDone::
	releaseall
	end

MahoganyTown_EventScript_WalkUp1::
	applymovement OBJ_EVENT_ID_PLAYER, MahoganyTown_Movement_WalkUp1
	waitmovement 0
	return

MahoganyTown_EventScript_WalkUp2::
	applymovement OBJ_EVENT_ID_PLAYER, MahoganyTown_Movement_WalkUp2
	waitmovement 0
	return

MahoganyTown_Movement_FaceUp:
	face_up
	step_end

MahoganyTown_Movement_WalkUp1:
	walk_up
	step_end

MahoganyTown_Movement_WalkUp2:
	walk_up
	walk_up
	step_end

MahoganyTown_Movement_WalkLeft1:
	walk_left
	step_end

MahoganyTown_EventScript_Merchant::
	lockall
	faceplayer
	goto MahoganyTown_EventScript_MerchantSell
	end

@ Before the hideout is cleared he sells (the object is hidden by OnTransition afterwards)
MahoganyTown_EventScript_MerchantSell::
	setflag FLAG_MAHOGANY_MERCHANT_MET
	msgbox MahoganyTown_Text_RageCandyBarMerchantTryOne, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MahoganyTown_EventScript_MerchantRefused
	checkmoney 300
	goto_if_eq VAR_RESULT, FALSE, MahoganyTown_EventScript_MerchantBroke
	checkitemspace ITEM_RAGE_CANDY_BAR
	goto_if_eq VAR_RESULT, FALSE, MahoganyTown_EventScript_MerchantNoRoom
	removemoney 300
	playse SE_SHOP
	additem ITEM_RAGE_CANDY_BAR
	msgbox MahoganyTown_Text_RageCandyBarMerchantSavorIt
	goto MahoganyTown_EventScript_MerchantEnd
	end

MahoganyTown_EventScript_MerchantRefused::
	msgbox MahoganyTown_Text_RageCandyBarMerchantRefused
	goto MahoganyTown_EventScript_MerchantEnd
	end

MahoganyTown_EventScript_MerchantBroke::
	msgbox MahoganyTown_Text_RageCandyBarMerchantNotEnoughMoney
	goto MahoganyTown_EventScript_MerchantEnd
	end

MahoganyTown_EventScript_MerchantNoRoom::
	msgbox MahoganyTown_Text_RageCandyBarMerchantNoRoom
	goto MahoganyTown_EventScript_MerchantEnd
	end

@ He blocks the road (30,11): a player standing in his column steps aside so the way stays open
MahoganyTown_EventScript_MerchantEnd::
	getplayerxy VAR_TEMP_1, VAR_TEMP_2
	goto_if_ne VAR_TEMP_1, 30, MahoganyTown_EventScript_MerchantEndRelease
	applymovement OBJ_EVENT_ID_PLAYER, MahoganyTown_Movement_WalkLeft1
	waitmovement 0
MahoganyTown_EventScript_MerchantEndRelease::
	releaseall
	end

MahoganyTown_Text_RageCandyBarMerchantTryOne:
	.string "Hiya, kid!\p"
	.string "I see you're new in MAHOGANY\n"
	.string "TOWN.\p"
	.string "Since you're new, you should try\n"
	.string "a yummy RAGECANDYBAR!\p"
	.string "Right now, it can be yours for\n"
	.string "just ¥300! Want one?$"

MahoganyTown_Text_RageCandyBarMerchantSavorIt:
	.string "Good! Savor it!$"

MahoganyTown_Text_RageCandyBarMerchantNotEnoughMoney:
	.string "You don't have enough money.$"

MahoganyTown_Text_RageCandyBarMerchantRefused:
	.string "Oh, fine then...$"

MahoganyTown_Text_RageCandyBarMerchantNoRoom:
	.string "You don't have room for this.$"
