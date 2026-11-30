RuinsOfAlph_PuzzleAndRewardChambers_MapScripts::
	.byte 0

RuinsOfAlph_PuzzleAndRewardChambers_MapScript_HoohDescription::
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_Hooh, MSGBOX_DEFAULT
	end

RuinsOfAlph_PuzzleAndRewardChambers_MapScript_KabutoDescripton::
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_Kabuto, MSGBOX_DEFAULT
	end

RuinsOfAlph_PuzzleAndRewardChambers_MapScript_OmanyteDescription::
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_Omanyte, MSGBOX_DEFAULT
	end

RuinsOfAlph_PuzzleAndRewardChambers_MapScript_AerodactylDescription::
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_Aerodactyl, MSGBOX_DEFAULT
	end

RuinsOfAlph_PuzzleAndRewardChambers_MapScript_StatueDescription::
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_Statue, MSGBOX_DEFAULT
	end

RuinsOfAlph_PuzzleAndRewardChambers_Text_Hooh:
	.string "A POKéMON that flew gracefully on\n"
	.string "rainbow-colored wings.$"

@==========================================================================================================================================================
@ Hooh

RuinsOfAlph_PuzzleAndRewardChambers_Text_Kabuto:
	.string "A POKéMON that hid on the sea floor.\n"
	.string "Eyes on its back scanned the area.$"

RuinsOfAlph_PuzzleAndRewardChambers_Text_Omanyte:
	.string "This POKéMON drifted in the sea\n"
	.string "by twisting its ten tentacles.$"

RuinsOfAlph_PuzzleAndRewardChambers_Text_Aerodactyl:
	.string "This flying POKéMON attacked its\n"
	.string "prey with saw-like fangs.$"

RuinsOfAlph_PuzzleAndRewardChambers_Text_Statue:
	.string "It's a replica of an ancient\n"
	.string "POKéMON.$"

@ ---- v3-johto-items NPCs (tools_hns/items/specs) BEGIN ----
RuinsOfAlph_PuzzleAndRewardChambers_EventScript_Receptionist::
	msgbox RuinsOfAlph_PuzzleAndRewardChambers_Text_Receptionist, MSGBOX_NPC
	end

RuinsOfAlph_PuzzleAndRewardChambers_Text_Receptionist:
	.string "Welcome to the chambers.\p"
	.string "The ancients drew a POKéMON on\n"
	.string "each of these walls.\p"
	.string "Scientists in the lab are examining\n"
	.string "some newly found patterns.$"
@ ---- v3-johto-items NPCs END ----
