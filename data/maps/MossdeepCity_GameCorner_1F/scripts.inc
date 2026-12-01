MossdeepCity_GameCorner_1F_MapScripts::
	.byte 0

MossdeepCity_GameCorner_1F_EventScript_OldMan::
	msgbox MossdeepCity_GameCorner_1F_Text_OldMan, MSGBOX_NPC
	end

MossdeepCity_GameCorner_1F_EventScript_InfoMan::
	msgbox MossdeepCity_GameCorner_1F_Text_InfoMan, MSGBOX_NPC
	end

RS_MysteryEventsHouse_EventScript_Door::
	msgbox RS_MysteryEventsHouse_Text_DoorIsLocked, MSGBOX_SIGN
	end

MossdeepCity_GameCorner_1F_EventScript_SignStub1::
	msgbox MossdeepCity_GameCorner_1F_Text_SignStub1, MSGBOX_SIGN
	end

MossdeepCity_GameCorner_1F_EventScript_SignStub2::
	msgbox MossdeepCity_GameCorner_1F_Text_SignStub2, MSGBOX_SIGN
	end

RS_MysteryEventsHouse_Text_DoorIsLocked:
	.string "The door appears to be locked.$"

MossdeepCity_GameCorner_1F_Text_OldMan:
	.string "The GAME CORNER here is closed for\n"
	.string "now.\p"
	.string "Such a shame. I never won anything,\n"
	.string "but I loved the lights.$"

MossdeepCity_GameCorner_1F_Text_InfoMan:
	.string "Welcome to the GAME CORNER!\p"
	.string "We're not open right now, but do\n"
	.string "come back another time.$"

MossdeepCity_GameCorner_1F_Text_SignStub1:
	.string "A board of records hangs here.\p"
	.string "It's blank for now.$"

MossdeepCity_GameCorner_1F_Text_SignStub2:
	.string "A board of records hangs here.\p"
	.string "The chalk has all been wiped away.$"
