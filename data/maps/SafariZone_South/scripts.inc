SafariZone_South_MapScripts::
	.byte 0

@ The exit attendant stands beside the door tile (32, 33) at (31, 34) so the arrival path stays open.
SafariZone_South_EventScript_ExitAttendant::
	lock
	faceplayer
	goto_if_eq VAR_SAFARI_WHICH, 3, SafariZone_South_EventScript_AttendantSafariGame
	msgbox SafariZone_South_Text_AttendantFreeRoam, MSGBOX_DEFAULT
	release
	end

SafariZone_South_EventScript_AttendantSafariGame::
	msgbox SafariZone_South_Text_StillHaveTimeExit, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, SafariZone_South_EventScript_ExitEarly
	msgbox SafariZone_South_Text_EnjoyTheRestOfYourAdventure, MSGBOX_DEFAULT
	release
	end

SafariZone_South_EventScript_ExitEarly::
	msgbox SafariZone_South_Text_ExitEarlyThankYouForPlaying, MSGBOX_DEFAULT
	closemessage
	releaseall
	goto SafariZone_EventScript_Exit
	end

SafariZone_South_EventScript_Boy::
	msgbox SafariZone_South_Text_Boy, MSGBOX_NPC
	end

SafariZone_South_EventScript_Man::
	msgbox SafariZone_South_Text_Man, MSGBOX_NPC
	end

SafariZone_South_EventScript_Youngster::
	msgbox SafariZone_South_Text_Youngster, MSGBOX_NPC
	end


SafariZone_South_Text_Boy::
	.string "This place is huge. I keep\n"
	.string "losing track of where I've been.$"

SafariZone_South_Text_Man::
	.string "The rare POKéMON hide in the far\n"
	.string "areas. Keep walking!$"

SafariZone_South_Text_Youngster::
	.string "I threw BAIT and it ate every\n"
	.string "bit. Then it ran off!$"

SafariZone_South_Text_AttendantFreeRoam::
	.string "The way out is the door right\n"
	.string "behind me. Take your time!$"

SafariZone_South_Text_StillHaveTimeExit::
	.string "You still have time left.\n"
	.string "Leave the SAFARI ZONE anyway?$"

SafariZone_South_Text_EnjoyTheRestOfYourAdventure::
	.string "Enjoy the rest of your\n"
	.string "adventure!$"

SafariZone_South_Text_ExitEarlyThankYouForPlaying::
	.string "Thank you for playing!\n"
	.string "Come again!$"
