GoldenrodCity_TrainStation_MapScripts::
	.byte 0


@ The MAGNET TRAIN is not part of this game: the station is staffed but the line is out of service (no travel).
GoldenrodCity_TrainStation_EventScript_Attendant::
	msgbox GoldenrodCity_TrainStation_Text_Attendant, MSGBOX_NPC
	end

GoldenrodCity_TrainStation_EventScript_President::
	msgbox GoldenrodCity_TrainStation_Text_President, MSGBOX_NPC
	end

GoldenrodCity_TrainStation_EventScript_Boy::
	msgbox GoldenrodCity_TrainStation_Text_Boy, MSGBOX_NPC
	end

GoldenrodCity_TrainStation_EventScript_Traveler::
	msgbox GoldenrodCity_TrainStation_Text_Traveler, MSGBOX_NPC
	end

GoldenrodCity_TrainStation_Text_Attendant:
	.string "Sorry, the MAGNET TRAIN is out of\n"
	.string "service.\p"
	.string "The train hasn't come in…\p"
	.string "I know! I'll carry the passengers\n"
	.string "on my back!\p"
	.string "That won't work.$"

GoldenrodCity_TrainStation_Text_President:
	.string "I'm the PRESIDENT.\p"
	.string "My dream was to build a train that\n"
	.string "is faster than any POKéMON.\p"
	.string "For now, the MAGNET TRAIN is not\n"
	.string "running.$"

GoldenrodCity_TrainStation_Text_Boy:
	.string "I wanted to ride the MAGNET TRAIN,\n"
	.string "but it isn't running.$"

GoldenrodCity_TrainStation_Text_Traveler:
	.string "I heard the MAGNET TRAIN is out of\n"
	.string "service.\p"
	.string "I'll just wait here a while.$"
