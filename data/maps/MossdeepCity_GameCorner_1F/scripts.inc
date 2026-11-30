MossdeepCity_GameCorner_1F_MapScripts::
	.byte 0

MossdeepCity_GameCorner_1F_EventScript_OldMan::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

MossdeepCity_GameCorner_1F_EventScript_InfoMan::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

RS_MysteryEventsHouse_EventScript_Door::
	msgbox RS_MysteryEventsHouse_Text_DoorIsLocked, MSGBOX_SIGN
	end

MossdeepCity_GameCorner_1F_EventScript_SignStub1::
	msgbox Hoenn_Text_SignStub, MSGBOX_SIGN
	end

MossdeepCity_GameCorner_1F_EventScript_SignStub2::
	msgbox Hoenn_Text_SignStub, MSGBOX_SIGN
	end

RS_MysteryEventsHouse_Text_DoorIsLocked:
	.string "The door appears to be locked.$"
