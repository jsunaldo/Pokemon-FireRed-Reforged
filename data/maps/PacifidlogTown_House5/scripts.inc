PacifidlogTown_House5_MapScripts::
	.byte 0

PacifidlogTown_House5_EventScript_MirageIslandWatcher::
	msgbox PacifidlogTown_House5_Text_MirageIslandWatcher, MSGBOX_NPC
	end

PacifidlogTown_House5_EventScript_Gentleman::
	msgbox PacifidlogTown_House5_Text_MirageIslandAppearDependingOnWeather, MSGBOX_NPC
	end

PacifidlogTown_House5_EventScript_OldWoman::
	msgbox PacifidlogTown_House5_Text_OldWoman, MSGBOX_NPC
	end

PacifidlogTown_House5_EventScript_OldMan::
	msgbox PacifidlogTown_House5_Text_OldMan, MSGBOX_NPC
	end

PacifidlogTown_House5_Text_MirageIslandAppearDependingOnWeather:
	.string "MIRAGE ISLAND…\p"
	.string "It must become visible and invisible\n"
	.string "depending on the weather conditions\l"
	.string "that make mirages appear.\p"
	.string "Or is it really appearing and\n"
	.string "disappearing?$"

PacifidlogTown_House5_Text_OldWoman:
	.string "I heard some people talking about how\n"
	.string "time doesn't flow the same everywhere.\p"
	.string "They say clocks can do funny things. I\n"
	.string "tried staring at my clock once, but\l"
	.string "nothing happened.$"

PacifidlogTown_House5_Text_OldMan:
	.string "The waves are quietest at sunrise…\n"
	.string "calm at the turn of day… and still again\l"
	.string "at night fall.\p"
	.string "It all feels like a peaceful dance,\n"
	.string "doesn't it?\p"
	.string "I've always thought MIRAGE ISLAND\n"
	.string "appears when the day feels at\l"
	.string "peace.$"

PacifidlogTown_House5_Text_MirageIslandWatcher:
	.string "I scan the horizon every day for a\n"
	.string "glimpse of MIRAGE ISLAND.\p"
	.string "Some days the sea gives nothing\n"
	.string "back.$"
