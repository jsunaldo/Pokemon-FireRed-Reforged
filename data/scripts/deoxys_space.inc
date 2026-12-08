@ v3 Deoxys space trip (branch v3-deoxys), after ORAS's Delta Episode.
@ After the Hoenn League (FLAG_DEOXYS_GATE in constants/legends.h, the ONLY gate used here) the launch-counter
@ scientist at the Mossdeep Space Center sends the player up in a spare capsule to SpaceAsteroid, a rock
@ adrift above the atmosphere where Deoxys waits (Lv LEGENDS_DEOXYS_LEVEL). Talking to the capsule flies back.
@ The battle goes through setwildbattle + StartLegendaryBattle, so the randomizer's RCAT_STATIC hook applies.
@ Fleeing leaves Deoxys where it is; defeating or catching it removes it for good.

SpaceCenter_EventScript_LaunchScientist::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	goto_if_unset FLAG_DEOXYS_GATE, SpaceCenter_EventScript_LaunchNotYet
	goto_if_set FLAG_SPACE_SEEN_LAUNCH_INTRO, SpaceCenter_EventScript_LaunchOffer
	msgbox SpaceCenter_Text_LaunchIntro
	setflag FLAG_SPACE_SEEN_LAUNCH_INTRO
SpaceCenter_EventScript_LaunchOffer::
	msgbox SpaceCenter_Text_LaunchAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SpaceCenter_EventScript_LaunchDeclined
	msgbox SpaceCenter_Text_LaunchCountdown
	closemessage
	playse SE_M_HYPER_BEAM
	setvar VAR_0x8004, 2
	setvar VAR_0x8005, 2
	setvar VAR_0x8006, 16
	setvar VAR_0x8007, 3
	special ShakeScreen
	delay 50
	fadescreenspeed FADE_TO_WHITE, 6
	playse SE_M_TELEPORT
	waitse
	warpsilent MAP_SPACE_ASTEROID, 28, 37
	waitstate
	release
	end

SpaceCenter_EventScript_LaunchNotYet::
	msgbox SpaceCenter_Text_LaunchNotYet
	release
	end

SpaceCenter_EventScript_LaunchDeclined::
	msgbox SpaceCenter_Text_LaunchDeclined
	release
	end

SpaceCenter_Text_LaunchNotYet:
	.string "This is the launch counter.\p"
	.string "Our next flight carries a capsule up\n"
	.string "to study a meteoroid in orbit.\p"
	.string "The seat is reserved for HOENN's\n"
	.string "CHAMPION. Come back once you've\l"
	.string "conquered the POKéMON LEAGUE!$"

SpaceCenter_Text_LaunchIntro:
	.string "Oh! The new CHAMPION! Perfect\n"
	.string "timing.\p"
	.string "Our satellite caught a meteoroid\n"
	.string "drifting just above the atmosphere.\p"
	.string "It gives off the same strange waves\n"
	.string "as the meteorite that fell on\l"
	.string "BIRTH ISLAND long ago.\p"
	.string "And something on it is moving.\n"
	.string "Something alive.\p"
	.string "We have a spare capsule fueled and\n"
	.string "ready. It lands, waits, and flies\l"
	.string "home the moment you climb back in.$"

SpaceCenter_Text_LaunchAsk:
	.string "Will you ride the capsule up to the\n"
	.string "meteoroid?$"

SpaceCenter_Text_LaunchCountdown:
	.string "Strap in tight!\p"
	.string "Three... two... one...\n"
	.string "LIFTOFF!$"

SpaceCenter_Text_LaunchDeclined:
	.string "No rush. The meteoroid isn't going\n"
	.string "anywhere. Well, not quickly.$"
