CianwoodPokecenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, CianwoodPokecenter_OnTransition
	.byte 0

CianwoodPokecenter_OnTransition::
	setrespawn HEAL_LOCATION_JOHTO_CIANWOOD
	end

CianwoodPokecenter_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ pcnpc BEGIN

CianwoodPokecenter_EventScript_Lass::
	msgbox CianwoodPokecenter_Text_Lass, MSGBOX_NPC
	end

CianwoodPokecenter_Text_Lass:
	.string "Don't you get the urge to show off\n"
	.string "your POKéMON to friends?\p"
	.string "I wish I could show the POKéMON I\n"
	.string "raised to my pal in VIOLET.$"

CianwoodPokecenter_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_JOHTO_STORM, CianwoodPokecenter_EventScript_GymGuide_Alt
	msgbox CianwoodPokecenter_Text_GymGuide, MSGBOX_DEFAULT
	release
	end

CianwoodPokecenter_EventScript_GymGuide_Alt:
	msgbox CianwoodPokecenter_Text_GymGuide_Alt, MSGBOX_DEFAULT
	release
	end

CianwoodPokecenter_Text_GymGuide:
	.string "The POKéMON GYM trainers here are\n"
	.string "macho bullies.\p"
	.string "If I stick around, they might come\n"
	.string "after me.\p"
	.string "Here's some advice: the GYM LEADER\n"
	.string "uses the FIGHTING-type.\p"
	.string "So you should confound him with\n"
	.string "psychic POKéMON. Wipe out his\l"
	.string "POKéMON before they can use their\l"
	.string "physical strength.\p"
	.string "And those boulders in the middle of\n"
	.string "the GYM? If you don't move them\l"
	.string "correctly, you won't reach the GYM\l"
	.string "LEADER.\p"
	.string "If you get stuck, go outside and\n"
	.string "come back in.$"

CianwoodPokecenter_Text_GymGuide_Alt:
	.string "{PLAYER}! You won!\p"
	.string "I could tell by looking at you!$"

CianwoodPokecenter_EventScript_SuperNerd::
	msgbox CianwoodPokecenter_Text_SuperNerd, MSGBOX_NPC
	end

CianwoodPokecenter_Text_SuperNerd:
	.string "I love showing off the POKéMON that\n"
	.string "I've raised. Don't you?\p"
	.string "I'm going to get into a bunch of\n"
	.string "battles, and show off my POKéMON!$"
@ pcnpc END
@ ---- v3-npc END ----
