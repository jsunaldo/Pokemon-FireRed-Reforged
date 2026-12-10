CianwoodHouse3_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ pcnpc BEGIN

CianwoodHouse3_EventScript_Mania::
	lock
	faceplayer
	goto_if_set FLAG_JOHTO_GOT_SHUCKLE, CianwoodHouse3_EventScript_Mania_Got
	msgbox CianwoodHouse3_Text_Mania_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, CianwoodHouse3_EventScript_Mania_Refused
	setvar VAR_TEMP_1, SPECIES_SHUCKLE
	setvar VAR_TEMP_2, 15
	call JohtoGift_GiveMon
	goto_if_eq VAR_RESULT, FALSE, CianwoodHouse3_EventScript_Mania_End
	setflag FLAG_JOHTO_GOT_SHUCKLE
	msgbox CianwoodHouse3_Text_Mania_Thanks, MSGBOX_DEFAULT
	release
	end

CianwoodHouse3_EventScript_Mania_Got:
	goto_if_set FLAG_JOHTO_MANIA_DONE, CianwoodHouse3_EventScript_Mania_Done
	msgbox CianwoodHouse3_Text_Mania_Back, MSGBOX_DEFAULT
	setflag FLAG_JOHTO_MANIA_DONE
	release
	end

CianwoodHouse3_EventScript_Mania_Done:
	msgbox CianwoodHouse3_Text_Mania_After, MSGBOX_DEFAULT
CianwoodHouse3_EventScript_Mania_End:
	release
	end

CianwoodHouse3_EventScript_Mania_Refused:
	msgbox CianwoodHouse3_Text_Mania_Refuse, MSGBOX_DEFAULT
	release
	end

CianwoodHouse3_Text_Mania_Ask:
	.string "I, I'm in shock!\p"
	.string "A guy about your age with piercing\n"
	.string "eyes and long hair came in.\p"
	.string "He scared me into giving him my\n"
	.string "prized POKéMON!\p"
	.string "I still have one left, but what if\n"
	.string "he comes back?\p"
	.string "You look strong. Could you look\n"
	.string "after my POKéMON for a while?$"

CianwoodHouse3_Text_Mania_Thanks:
	.string "Oh, thank you!\p"
	.string "Take good care of it, please!$"

CianwoodHouse3_Text_Mania_Refuse:
	.string "Oh, no... What'll I do if he comes\n"
	.string "back?$"

CianwoodHouse3_Text_Mania_Back:
	.string "Hi! How's my POKéMON?\p"
	.string "Hmm, it has come to like you.\p"
	.string "All right, you should keep it.\p"
	.string "But promise to be good to it!$"

CianwoodHouse3_Text_Mania_After:
	.string "For POKéMON, happiness is being with\n"
	.string "a person who treats them well.$"
@ pcnpc END
@ ---- v3-npc END ----


