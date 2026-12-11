MahoganyTown_Shop_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MahoganyTown_Shop_OnTransition
	.byte 0

@ Before the arc is over the shop is run by disguised Rockets (pharmacist + black belt, as in Crystal); the old owner is back
@ only afterwards. Lance and Ariana exist only during the scene (VAR_ROCKET_ARC == 2). The guard in front of the sealed stairs
@ appears once it is over.
MahoganyTown_Shop_OnTransition::
	setflag FLAG_HIDE_MAHOGANY_SHOP_ARIANA
	setflag FLAG_HIDE_MAHOGANY_SHOP_LANCE
	setflag FLAG_HIDE_MAHOGANY_SHOP_GUARD
	setflag FLAG_HIDE_MAHOGANY_SHOP_GRANNY
	setflag FLAG_HIDE_MAHOGANY_SHOP_ROCKETS
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_MAHOGANY_DONE, MahoganyTown_Shop_OnTransition_Sealed
	clearflag FLAG_HIDE_MAHOGANY_SHOP_ROCKETS
	goto_if_eq VAR_ROCKET_ARC, ROCKET_ARC_HELPING_LANCE, MahoganyTown_Shop_OnTransition_Scene
	end

MahoganyTown_Shop_OnTransition_Scene::
	clearflag FLAG_HIDE_MAHOGANY_SHOP_LANCE
	end

MahoganyTown_Shop_OnTransition_Sealed::
	clearflag FLAG_HIDE_MAHOGANY_SHOP_GUARD
	clearflag FLAG_HIDE_MAHOGANY_SHOP_GRANNY
	end

MahoganyTown_Shop_EventScript_Pharmacist::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_HELPING_LANCE, MahoganyTown_Shop_EventScript_PharmacistLanceEntered
	message Text_MayIHelpYou
	waitmessage
	pokemart MahoganyTown_Shop_Items
	msgbox Text_PleaseComeAgain
	release
	end

MahoganyTown_Shop_EventScript_PharmacistLanceEntered::
	msgbox MahoganyTown_Shop_Text_PharmacistLanceEntered, MSGBOX_DEFAULT
	release
	end

	.align 2
MahoganyTown_Shop_Items::
	.2byte ITEM_TINY_MUSHROOM
	.2byte ITEM_BIG_MUSHROOM
	.2byte ITEM_POKE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_NONE
	release
	end

MahoganyTown_Shop_EventScript_BlackBelt::
	lock
	faceplayer
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_HELPING_LANCE, MahoganyTown_Shop_EventScript_BlackBeltLanceEntered
	msgbox MahoganyTown_Shop_Text_BlackBelt, MSGBOX_DEFAULT
	release
	end

MahoganyTown_Shop_EventScript_BlackBeltLanceEntered::
	msgbox MahoganyTown_Shop_Text_BlackBeltLanceEntered, MSGBOX_DEFAULT
	release
	end

MahoganyTown_Shop_EventScript_Granny::
	lock
	faceplayer
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_MAHOGANY_DONE, MahoganyTown_Shop_EventScript_GrannyAfter
	release
	end

MahoganyTown_Shop_EventScript_GrannyAfter::
	msgbox MahoganyTown_Shop_Text_GrannyAfter, MSGBOX_DEFAULT
	release
	end

MahoganyTown_Shop_EventScript_LanceIdle::
	lock
	faceplayer
	msgbox MahoganyTown_Shop_Text_LanceIdle, MSGBOX_DEFAULT
	release
	end

MahoganyTown_Shop_EventScript_ArianaIdle::
	end

MahoganyTown_Shop_EventScript_Guard::
	lock
	faceplayer
	msgbox MahoganyTown_Shop_Text_Guard, MSGBOX_DEFAULT
	release
	end

@ Trigger on row 9 (VAR_ROCKET_ARC == 2). Walk the player to the middle tile first so the paths below line up.
RA_MahoganyTown_Shop_EventScript_LanceScene::
	lockall
MahoganyTown_Shop_EventScript_LanceSceneAlign::
	getplayerxy VAR_0x8004, VAR_0x8005
	goto_if_lt VAR_0x8004, 5, MahoganyTown_Shop_EventScript_LanceSceneStepRight
	goto_if_gt VAR_0x8004, 5, MahoganyTown_Shop_EventScript_LanceSceneStepLeft
	applymovement OBJ_EVENT_ID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	applymovement LOCALID_RA_SHOP_LANCE, Common_Movement_FacePlayer
	waitmovement 0
	msgbox MahoganyTown_Shop_Text_LanceBefore, MSGBOX_DEFAULT
	closemessage
	@ The stairs (8,4) are off the view when the player stands on row 9: raise the camera BEFORE Lance walks, and keep it up until he is back.
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, MahoganyTown_Shop_Movement_CameraUp
	waitmovement 0
	applymovement LOCALID_RA_SHOP_LANCE, MahoganyTown_Shop_Movement_LanceToClerks
	waitmovement 0
	msgbox MahoganyTown_Shop_Text_LanceClerks, MSGBOX_DEFAULT
	closemessage
	playse SE_M_STRENGTH
	applymovement LOCALID_RA_SHOP_BLACKBELT, MahoganyTown_Shop_Movement_BlackBeltKnocked
	applymovement LOCALID_RA_SHOP_PHARMACIST, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_RA_SHOP_PHARMACIST, Common_Movement_FaceDown
	msgbox MahoganyTown_Shop_Text_PharmacistLanceEntered, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_RA_SHOP_BLACKBELT, Common_Movement_FaceDown
	waitmovement 0
	msgbox MahoganyTown_Shop_Text_BlackBeltLanceEntered, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_RA_SHOP_LANCE, MahoganyTown_Shop_Movement_LanceToStairs
	waitmovement 0
	playse SE_EXIT
	removeobject LOCALID_RA_SHOP_LANCE
	delay 60
	playse SE_M_EXPLOSION
	delay 30
	playse SE_M_STRENGTH
	delay 60
	clearflag FLAG_HIDE_MAHOGANY_SHOP_ARIANA
	addobject LOCALID_RA_SHOP_ARIANA
	playse SE_PIN
	applymovement LOCALID_RA_SHOP_ARIANA, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox MahoganyTown_Shop_Text_ArianaFlees, MSGBOX_DEFAULT
	closemessage
	playse SE_EXIT
	removeobject LOCALID_RA_SHOP_PHARMACIST
	removeobject LOCALID_RA_SHOP_BLACKBELT
	setflag FLAG_HIDE_MAHOGANY_SHOP_ROCKETS
	applymovement LOCALID_RA_SHOP_ARIANA, MahoganyTown_Shop_Movement_ArianaRuns
	waitmovement 0
	playse SE_EXIT
	removeobject LOCALID_RA_SHOP_ARIANA
	setflag FLAG_HIDE_MAHOGANY_SHOP_ARIANA
	delay 90
	setobjectxyperm LOCALID_RA_SHOP_LANCE, 8, 4
	clearflag FLAG_HIDE_MAHOGANY_SHOP_LANCE
	addobject LOCALID_RA_SHOP_LANCE
	delay 10
	applymovement LOCALID_RA_SHOP_LANCE, MahoganyTown_Shop_Movement_LanceReturns
	waitmovement 0
	applymovement LOCALID_CAMERA, MahoganyTown_Shop_Movement_CameraDown
	waitmovement 0
	special RemoveCameraObject
	msgbox MahoganyTown_Shop_Text_LanceAfter, MSGBOX_DEFAULT
	closemessage
	setvar VAR_ROCKET_ARC, ROCKET_ARC_MAHOGANY_DONE
	applymovement LOCALID_RA_SHOP_LANCE, MahoganyTown_Shop_Movement_LanceLeaves
	waitmovement 0
	playse SE_EXIT
	removeobject LOCALID_RA_SHOP_LANCE
	setflag FLAG_HIDE_MAHOGANY_SHOP_LANCE
	clearflag FLAG_HIDE_MAHOGANY_SHOP_GUARD
	addobject LOCALID_RA_SHOP_GUARD
	clearflag FLAG_HIDE_MAHOGANY_SHOP_GRANNY
	addobject LOCALID_RA_SHOP_GRANNY
	releaseall
	end

MahoganyTown_Shop_EventScript_LanceSceneStepRight::
	applymovement OBJ_EVENT_ID_PLAYER, MahoganyTown_Shop_Movement_StepRight
	waitmovement 0
	goto MahoganyTown_Shop_EventScript_LanceSceneAlign

MahoganyTown_Shop_EventScript_LanceSceneStepLeft::
	applymovement OBJ_EVENT_ID_PLAYER, MahoganyTown_Shop_Movement_StepLeft
	waitmovement 0
	goto MahoganyTown_Shop_EventScript_LanceSceneAlign

MahoganyTown_Shop_Movement_StepRight:
	walk_right
	step_end

MahoganyTown_Shop_Movement_StepLeft:
	walk_left
	step_end

@ Lance (5,7) -> up the middle gap -> stairs at (8,4)
MahoganyTown_Shop_Movement_CameraUp:
	walk_up
	step_end

MahoganyTown_Shop_Movement_CameraDown:
	walk_down
	step_end

MahoganyTown_Shop_Movement_LanceToClerks:
	walk_up
	walk_up
	face_left
	step_end

MahoganyTown_Shop_Movement_BlackBeltKnocked:
	face_down
	face_left
	face_up
	face_right
	step_end

MahoganyTown_Shop_Movement_LanceToStairs:
	walk_right
	walk_right
	walk_right
	walk_up
	step_end

@ Ariana (8,4) -> down, along the top room, through the gap at x=6, down to the door at (5,10)
MahoganyTown_Shop_Movement_ArianaRuns:
	walk_fast_down
	walk_fast_left
	walk_fast_left
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_left
	step_end

@ Lance (8,4) -> back to (5,8), facing the player at (5,9)
MahoganyTown_Shop_Movement_LanceReturns:
	walk_down
	walk_left
	walk_left
	walk_down
	walk_down
	walk_down
	walk_left
	face_down
	step_end

MahoganyTown_Shop_Movement_LanceLeaves:
	walk_right
	walk_down
	walk_down
	walk_right
	walk_right
	walk_down
	step_end

MahoganyTown_Shop_Text_GrannyAfter:
	.string "Ohh, it is so quiet again.\p"
	.string "Those people in black told me to\n"
	.string "keep the stairs a secret. They\l"
	.string "scared me half to death.\p"
	.string "Thank you, dear. I heard the League\n"
	.string "has sealed the stairs for good.$"

MahoganyTown_Shop_Text_LanceIdle:
	.string "LANCE: Wait for me, {PLAYER}.$"

MahoganyTown_Shop_Text_Guard:
	.string "The stairs behind the counter are\n"
	.string "sealed on LANCE's orders.\p"
	.string "The hideout down there has been\n"
	.string "cleaned out and the transmitter is\l"
	.string "wrecked. There is nothing left to\l"
	.string "see.$"

MahoganyTown_Shop_Text_LanceBefore:
	.string "LANCE: {PLAYER}. Good, you came.\p"
	.string "The signal that is forcing the\n"
	.string "MAGIKARP to evolve comes from\l"
	.string "beneath this shop. There is a hidden\l"
	.string "stairway behind the counter.\p"
	.string "TEAM ROCKET broke up only recently,\n"
	.string "so I doubt there are many left.\p"
	.string "Wait here. I will go down myself.$"

MahoganyTown_Shop_Text_ArianaFlees:
	.string "ARIANA: That DRAGONITE! It is\n"
	.string "hopeless, he is too strong!\p"
	.string "Fall back! Everyone, back to\n"
	.string "GOLDENROD! Move!$"

MahoganyTown_Shop_Text_LanceAfter:
	.string "LANCE: It is handled.\p"
	.string "The transmitter below is smashed and\n"
	.string "the MAGIKARP will settle down.\p"
	.string "That woman was ARIANA, one of the\n"
	.string "old executives. She got away, and\l"
	.string "the others fled with her.\p"
	.string "The broadcast was only a relay,\n"
	.string "{PLAYER}. It was being fed from the\l"
	.string "RADIO TOWER in GOLDENROD CITY.\p"
	.string "I will have the stairs here sealed\n"
	.string "so nobody sets up again.\p"
	.string "Head to GOLDENROD. I will follow as\n"
	.string "soon as I have spoken to the\l"
	.string "authorities.$"

MahoganyTown_Shop_Text_PharmacistLanceEntered:
	.string "Arrgh... You found the secret\n"
	.string "stairway...$"

MahoganyTown_Shop_Text_BlackBelt:
	.string "Heheh! The experiment worked like\n"
	.string "a charm.\p"
	.string "MAGIKARP are just worthless, but\n"
	.string "GYARADOS are big moneymakers.$"

MahoganyTown_Shop_Text_BlackBeltLanceEntered:
	.string "Urrgh...\p"
	.string "That guy's POKéMON are tough...$"

MahoganyTown_Shop_Text_LanceClerks:
	.string "LANCE: Out of my way.\p"
	.string "DRAGONITE, HYPER BEAM!$"
