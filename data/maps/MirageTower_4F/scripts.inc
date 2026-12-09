.set LOCALID_ROOT_FOSSIL, 1
.set LOCALID_CLAW_FOSSIL, 2

MirageTower_4F_MapScripts::
	.byte 0

@ Pick ONE (as in Emerald): taking either hides both, the tower sinks for good, the other fossil turns up in the DESERT UNDERPASS.
MirageTower_4F_EventScript_RootFossil::
	lock
	faceplayer
	msgbox MirageTower_4F_Text_TakeRootFossil, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MirageTower_4F_EventScript_LeaveRootFossil
	giveitem ITEM_ROOT_FOSSIL
	goto_if_eq VAR_RESULT, FALSE, EventScript_BagIsFull
	closemessage
	setflag FLAG_HIDE_JFOSSIL_4F_ROOT
	setflag FLAG_HIDE_JFOSSIL_4F_CLAW
	removeobject LOCALID_ROOT_FOSSIL
	delay 30
	setflag FLAG_JFOSSIL_CHOSE_ROOT
	goto MirageTower_4F_EventScript_CollapseMirageTower
	end

MirageTower_4F_EventScript_LeaveRootFossil::
	msgbox MirageTower_4F_Text_LeftRootFossilAlone, MSGBOX_DEFAULT
	release
	end

MirageTower_4F_EventScript_ClawFossil::
	lock
	faceplayer
	msgbox MirageTower_4F_Text_TakeClawFossil, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MirageTower_4F_EventScript_LeaveClawFossil
	giveitem ITEM_CLAW_FOSSIL
	goto_if_eq VAR_RESULT, FALSE, EventScript_BagIsFull
	closemessage
	setflag FLAG_HIDE_JFOSSIL_4F_ROOT
	setflag FLAG_HIDE_JFOSSIL_4F_CLAW
	removeobject LOCALID_CLAW_FOSSIL
	delay 30
	setflag FLAG_JFOSSIL_CHOSE_CLAW
	goto MirageTower_4F_EventScript_CollapseMirageTower
	end

MirageTower_4F_EventScript_LeaveClawFossil::
	msgbox MirageTower_4F_Text_LeaveClawFossilAlone, MSGBOX_DEFAULT
	release
	end

MirageTower_4F_EventScript_CollapseMirageTower::
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 1
	setvar VAR_0x8006, 24
	setvar VAR_0x8007, 3
	special ShakeScreen
	waitstate
	msgbox MirageTower_4F_Text_TowerSinks, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_JFOSSIL_MIRAGE_GONE
	warp MAP_ROUTE111, 19, 59
	waitstate
	release
	end

MirageTower_4F_Text_TakeRootFossil:
	.string "You found the ROOT FOSSIL.\p"
	.string "If this FOSSIL is taken, the ground\n"
	.string "around it will likely crumble away…\p"
	.string "Take the ROOT FOSSIL anyway?$"

MirageTower_4F_Text_LeftRootFossilAlone:
	.string "{PLAYER} left the ROOT FOSSIL alone.$"

MirageTower_4F_Text_TakeClawFossil:
	.string "You found the CLAW FOSSIL.\p"
	.string "If this FOSSIL is taken, the ground\n"
	.string "around it will likely crumble away…\p"
	.string "Take the CLAW FOSSIL anyway?$"

MirageTower_4F_Text_LeaveClawFossilAlone:
	.string "{PLAYER} left the CLAW FOSSIL alone.$"

MirageTower_4F_Text_TowerSinks:
	.string "The whole tower is shaking!\p"
	.string "The MIRAGE TOWER is sinking into\n"
	.string "the sand!$"
