MahoganyHideout_B1F_MapScripts::
	.byte 0

RocketHideout_B1F_EventScript_DummyPanel::
	msgbox RocketHideout_B1F_Text_NothingThere, MSGBOX_SIGN
	end

RocketHideout_B1F_EventScript_Persian::
	msgbox RocketHideout_B1F_Text_SecurityCameraStatue, MSGBOX_NPC
	end

RocketHideout_B1F_Text_NothingThere:
	.string "A strange panel... Nothing here.$"

RocketHideout_B1F_Text_SecurityCameraStatue:
    .string "It's a PERSIAN statue…$"
