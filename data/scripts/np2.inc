@ v3 nostalgia pack B (np2): the Route 119 found Secret Base, the Lilycove Contest Hall Spectacular, Mr. Briney's ferry.
@ Every line is also listed in nostalgia/np2_review.md for the owner. (Generated once from a scratch script; edit this file directly now.)

@ ================================================================ Route 119 found Secret Base
@ The cave-indent tile (26,81) is clicked from (26,82) facing north. Opening it uses Emerald's BlueCaveOpen metatile (0x1B1).
@ The base's exit warp is MAP_DYNAMIC, so the dynamic warp points back at Route 119 (26,82).
Np2_Route119_EventScript_SecretBaseEntrance::
	lockall
	msgbox Np2_Route119_Text_HollowInRock, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Np2_Route119_EventScript_SecretBaseLeave
	setmetatile 26, 81, 0x1B1, FALSE
	special DrawWholeMapView
	playse SE_EXIT
	waitse
	setdynamicwarp MAP_ROUTE119, 255, 26, 82
	warpsilent MAP_ROUTE119_SECRET_BASE, 255, 6, 8
	waitstate
	releaseall
	end

Np2_Route119_EventScript_SecretBaseLeave::
	releaseall
	end

Np2_Route119_Text_HollowInRock:
	.string "There's a hollow dug into the rock\n"
	.string "face.\p"
	.string "It looks like someone made a\n"
	.string "SECRET BASE here. Go in?$"


@ The owner walks you into a battle (sight 4, straight down the line from the exit mat).
Np2_SecretBase_EventScript_Eli::
	trainerbattle_single TRAINER_NP2_BASE_OWNER, Np2_SecretBase_Text_EliIntro, Np2_SecretBase_Text_EliDefeat
	msgbox Np2_SecretBase_Text_EliAfter, MSGBOX_AUTOCLOSE
	end

Np2_SecretBase_EventScript_PC::
	msgbox Np2_SecretBase_Text_PC, MSGBOX_SIGN
	end

Np2_SecretBase_EventScript_PikachuDoll::
	msgbox Np2_SecretBase_Text_PikachuDoll, MSGBOX_SIGN
	end

Np2_SecretBase_EventScript_SkittyDoll::
	msgbox Np2_SecretBase_Text_SkittyDoll, MSGBOX_SIGN
	end

Np2_SecretBase_EventScript_SwabluDoll::
	msgbox Np2_SecretBase_Text_SwabluDoll, MSGBOX_SIGN
	end

Np2_SecretBase_EventScript_MudkipDoll::
	msgbox Np2_SecretBase_Text_MudkipDoll, MSGBOX_SIGN
	end

Np2_SecretBase_Text_EliIntro:
	.string "Huh? You found this place?\p"
	.string "This was my SECRET BASE. Back\n"
	.string "when everyone in HOENN had one, I\l"
	.string "dug it out myself.\p"
	.string "Before I leave it for good, battle\n"
	.string "me!$"

Np2_SecretBase_Text_EliDefeat:
	.string "Whoa! You're strong! My BASE\n"
	.string "never stood a chance!$"

Np2_SecretBase_Text_EliAfter:
	.string "Back when everyone in HOENN had a\n"
	.string "SECRET BASE, I was so proud of\l"
	.string "this one.\p"
	.string "But the craze is over, and I'm\n"
	.string "moving on.\p"
	.string "You can keep the place in mind.\n"
	.string "Just don't tell anyone where it is!$"

Np2_SecretBase_Text_PC:
	.string "A PC sits here. A note is stuck on\n"
	.string "the screen.\p"
	.string "“Moved out. Thanks for everything,\n"
	.string "BASE!”$"

Np2_SecretBase_Text_PikachuDoll:
	.string "A PIKACHU DOLL. It looks well\n"
	.string "loved.$"

Np2_SecretBase_Text_SkittyDoll:
	.string "A SKITTY DOLL. It looks well\n"
	.string "loved.$"

Np2_SecretBase_Text_SwabluDoll:
	.string "A SWABLU DOLL. It looks well\n"
	.string "loved.$"

Np2_SecretBase_Text_MudkipDoll:
	.string "A MUDKIP DOLL. It looks well\n"
	.string "loved.$"


@ ================================================================ Lilycove Contest Hall Spectacular
@ The five stars appear once Birch's lab scene is done (FLAG_HCAST_LAB_DONE, same as May). The lobby's OnTransition wraps the
@ original one so hoenn_cast.inc (generated) stays untouched. May's object points at the wrapper, which adds a one-time hosting line.
Np2_ContestLobby_OnTransition::
	call_if_unset FLAG_HCAST_LAB_DONE, Np2_ContestLobby_EventScript_HideStars
	call_if_set FLAG_HCAST_LAB_DONE, Np2_ContestLobby_EventScript_ShowStars
	goto LilycoveCity_ContestLobby_OnTransition

Np2_ContestLobby_EventScript_HideStars::
	setflag FLAG_HIDE_NP2_STARS
	return

Np2_ContestLobby_EventScript_ShowStars::
	clearflag FLAG_HIDE_NP2_STARS
	return

Np2_ContestLobby_EventScript_May::
	lock
	faceplayer
	goto_if_set FLAG_NP2_MAY_HOSTED, LilycoveCity_ContestLobby_EventScript_May
	msgbox Np2_ContestLobby_Text_MayHost, MSGBOX_DEFAULT
	setflag FLAG_NP2_MAY_HOSTED
	goto LilycoveCity_ContestLobby_EventScript_May

Np2_ContestLobby_Text_MayHost:
	.string "MAY: Oh, {PLAYER}! Perfect\n"
	.string "timing!\p"
	.string "The HALL asked me to host a little\n"
	.string "SPECTACULAR while the CONTESTS\l"
	.string "are on hold.\p"
	.string "Five CONTEST stars, one for each\n"
	.string "kind: COOL, BEAUTY, CUTE, SMART\l"
	.string "and TOUGH.\p"
	.string "Beat one, and they'll give you\n"
	.string "their SCARF! It's only battles, no\l"
	.string "CONTEST.\p"
	.string "Talk to them, then come back. I\n"
	.string "want that rematch!$"


Np2_ContestLobby_EventScript_Ryan::
	lock
	faceplayer
	goto_if_defeated TRAINER_NP2_STAR_COOL, Np2_ContestLobby_EventScript_RyanBeaten
	msgbox Np2_ContestLobby_Text_RyanIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_NP2_STAR_COOL, Np2_ContestLobby_Text_RyanDefeat
	goto Np2_ContestLobby_EventScript_RyanScarf
	end

Np2_ContestLobby_EventScript_RyanBeaten::
	goto_if_set FLAG_NP2_SCARF_RED, Np2_ContestLobby_EventScript_RyanAfter
Np2_ContestLobby_EventScript_RyanScarf::
	msgbox Np2_ContestLobby_Text_RyanScarf, MSGBOX_DEFAULT
	giveitem ITEM_RED_SCARF
	goto_if_eq VAR_0x8007, FALSE, Np2_ContestLobby_EventScript_RyanNoRoom
	setflag FLAG_NP2_SCARF_RED
Np2_ContestLobby_EventScript_RyanAfter::
	msgbox Np2_ContestLobby_Text_RyanAfter, MSGBOX_DEFAULT
	release
	end

Np2_ContestLobby_EventScript_RyanNoRoom::
	msgbox Np2_ContestLobby_Text_NoRoom, MSGBOX_DEFAULT
	release
	end

Np2_ContestLobby_Text_RyanIntro:
	.string "RYAN: COOL isn't about flash. It's\n"
	.string "about never flinching.\p"
	.string "I'm the COOL star of this HALL.\n"
	.string "Let's see if you keep your cool!$"

Np2_ContestLobby_Text_RyanDefeat:
	.string "RYAN: Smooth. You didn't flinch\n"
	.string "once!$"

Np2_ContestLobby_Text_RyanScarf:
	.string "RYAN: Take this RED SCARF. It's\n"
	.string "the mark of a COOL star.\p"
	.string "Let a POKéMON hold it.$"

Np2_ContestLobby_Text_RyanAfter:
	.string "RYAN: That RED SCARF looks good\n"
	.string "on you. Stay cool out there!$"


Np2_ContestLobby_EventScript_Bella::
	lock
	faceplayer
	goto_if_defeated TRAINER_NP2_STAR_BEAUTY, Np2_ContestLobby_EventScript_BellaBeaten
	msgbox Np2_ContestLobby_Text_BellaIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_NP2_STAR_BEAUTY, Np2_ContestLobby_Text_BellaDefeat
	goto Np2_ContestLobby_EventScript_BellaScarf
	end

Np2_ContestLobby_EventScript_BellaBeaten::
	goto_if_set FLAG_NP2_SCARF_BLUE, Np2_ContestLobby_EventScript_BellaAfter
Np2_ContestLobby_EventScript_BellaScarf::
	msgbox Np2_ContestLobby_Text_BellaScarf, MSGBOX_DEFAULT
	giveitem ITEM_BLUE_SCARF
	goto_if_eq VAR_0x8007, FALSE, Np2_ContestLobby_EventScript_BellaNoRoom
	setflag FLAG_NP2_SCARF_BLUE
Np2_ContestLobby_EventScript_BellaAfter::
	msgbox Np2_ContestLobby_Text_BellaAfter, MSGBOX_DEFAULT
	release
	end

Np2_ContestLobby_EventScript_BellaNoRoom::
	msgbox Np2_ContestLobby_Text_NoRoom, MSGBOX_DEFAULT
	release
	end

Np2_ContestLobby_Text_BellaIntro:
	.string "BELLA: BEAUTY is grace under\n"
	.string "pressure. I'm the BEAUTY star of\l"
	.string "this HALL.\p"
	.string "Let's see if your POKéMON can\n"
	.string "match mine!$"

Np2_ContestLobby_Text_BellaDefeat:
	.string "BELLA: Lovely. Truly lovely.$"

Np2_ContestLobby_Text_BellaScarf:
	.string "BELLA: Please accept this BLUE\n"
	.string "SCARF. It's the mark of a BEAUTY\l"
	.string "star.\p"
	.string "Let a POKéMON hold it.$"

Np2_ContestLobby_Text_BellaAfter:
	.string "BELLA: That BLUE SCARF suits you.\n"
	.string "Beauty is in the eye of the\l"
	.string "beholder!$"


Np2_ContestLobby_EventScript_Pippa::
	lock
	faceplayer
	goto_if_defeated TRAINER_NP2_STAR_CUTE, Np2_ContestLobby_EventScript_PippaBeaten
	msgbox Np2_ContestLobby_Text_PippaIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_NP2_STAR_CUTE, Np2_ContestLobby_Text_PippaDefeat
	goto Np2_ContestLobby_EventScript_PippaScarf
	end

Np2_ContestLobby_EventScript_PippaBeaten::
	goto_if_set FLAG_NP2_SCARF_PINK, Np2_ContestLobby_EventScript_PippaAfter
Np2_ContestLobby_EventScript_PippaScarf::
	msgbox Np2_ContestLobby_Text_PippaScarf, MSGBOX_DEFAULT
	giveitem ITEM_PINK_SCARF
	goto_if_eq VAR_0x8007, FALSE, Np2_ContestLobby_EventScript_PippaNoRoom
	setflag FLAG_NP2_SCARF_PINK
Np2_ContestLobby_EventScript_PippaAfter::
	msgbox Np2_ContestLobby_Text_PippaAfter, MSGBOX_DEFAULT
	release
	end

Np2_ContestLobby_EventScript_PippaNoRoom::
	msgbox Np2_ContestLobby_Text_NoRoom, MSGBOX_DEFAULT
	release
	end

Np2_ContestLobby_Text_PippaIntro:
	.string "PIPPA: Eek! Don't think CUTE\n"
	.string "POKéMON can't battle!\p"
	.string "I'm the CUTE star of this HALL!$"

Np2_ContestLobby_Text_PippaDefeat:
	.string "PIPPA: Aww! You were too good!$"

Np2_ContestLobby_Text_PippaScarf:
	.string "PIPPA: Here, take this PINK SCARF!\n"
	.string "It's the mark of a CUTE star!\p"
	.string "Let a POKéMON hold it!$"

Np2_ContestLobby_Text_PippaAfter:
	.string "PIPPA: Isn't that PINK SCARF the\n"
	.string "cutest? Your POKéMON will look\l"
	.string "adorable!$"


Np2_ContestLobby_EventScript_Sam::
	lock
	faceplayer
	goto_if_defeated TRAINER_NP2_STAR_SMART, Np2_ContestLobby_EventScript_SamBeaten
	msgbox Np2_ContestLobby_Text_SamIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_NP2_STAR_SMART, Np2_ContestLobby_Text_SamDefeat
	goto Np2_ContestLobby_EventScript_SamScarf
	end

Np2_ContestLobby_EventScript_SamBeaten::
	goto_if_set FLAG_NP2_SCARF_GREEN, Np2_ContestLobby_EventScript_SamAfter
Np2_ContestLobby_EventScript_SamScarf::
	msgbox Np2_ContestLobby_Text_SamScarf, MSGBOX_DEFAULT
	giveitem ITEM_GREEN_SCARF
	goto_if_eq VAR_0x8007, FALSE, Np2_ContestLobby_EventScript_SamNoRoom
	setflag FLAG_NP2_SCARF_GREEN
Np2_ContestLobby_EventScript_SamAfter::
	msgbox Np2_ContestLobby_Text_SamAfter, MSGBOX_DEFAULT
	release
	end

Np2_ContestLobby_EventScript_SamNoRoom::
	msgbox Np2_ContestLobby_Text_NoRoom, MSGBOX_DEFAULT
	release
	end

Np2_ContestLobby_Text_SamIntro:
	.string "SAM: SMART trainers win with their\n"
	.string "heads. I'm the SMART star of this\l"
	.string "HALL.\p"
	.string "I've studied every move. Can you\n"
	.string "out-think me?$"

Np2_ContestLobby_Text_SamDefeat:
	.string "SAM: Hmm. I didn't calculate that.$"

Np2_ContestLobby_Text_SamScarf:
	.string "SAM: This GREEN SCARF is the mark\n"
	.string "of a SMART star. Take it.\p"
	.string "Let a POKéMON hold it.$"

Np2_ContestLobby_Text_SamAfter:
	.string "SAM: Wear that GREEN SCARF and\n"
	.string "always think one move ahead.$"


Np2_ContestLobby_EventScript_Tom::
	lock
	faceplayer
	goto_if_defeated TRAINER_NP2_STAR_TOUGH, Np2_ContestLobby_EventScript_TomBeaten
	msgbox Np2_ContestLobby_Text_TomIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_NP2_STAR_TOUGH, Np2_ContestLobby_Text_TomDefeat
	goto Np2_ContestLobby_EventScript_TomScarf
	end

Np2_ContestLobby_EventScript_TomBeaten::
	goto_if_set FLAG_NP2_SCARF_YELLOW, Np2_ContestLobby_EventScript_TomAfter
Np2_ContestLobby_EventScript_TomScarf::
	msgbox Np2_ContestLobby_Text_TomScarf, MSGBOX_DEFAULT
	giveitem ITEM_YELLOW_SCARF
	goto_if_eq VAR_0x8007, FALSE, Np2_ContestLobby_EventScript_TomNoRoom
	setflag FLAG_NP2_SCARF_YELLOW
Np2_ContestLobby_EventScript_TomAfter::
	msgbox Np2_ContestLobby_Text_TomAfter, MSGBOX_DEFAULT
	release
	end

Np2_ContestLobby_EventScript_TomNoRoom::
	msgbox Np2_ContestLobby_Text_NoRoom, MSGBOX_DEFAULT
	release
	end

Np2_ContestLobby_Text_TomIntro:
	.string "TOM: TOUGH is not for the faint of\n"
	.string "heart! I'm the TOUGH star of this\l"
	.string "HALL.\p"
	.string "Show me what your POKéMON can\n"
	.string "take!$"

Np2_ContestLobby_Text_TomDefeat:
	.string "TOM: Ha! Now that's some\n"
	.string "toughness!$"

Np2_ContestLobby_Text_TomScarf:
	.string "TOM: Take this YELLOW SCARF. It's\n"
	.string "the mark of a TOUGH star.\p"
	.string "Let a POKéMON hold it.$"

Np2_ContestLobby_Text_TomAfter:
	.string "TOM: That YELLOW SCARF says\n"
	.string "you've got grit. Keep it up!$"

Np2_ContestLobby_Text_NoRoom:
	.string "Your BAG is full. Make some room,\n"
	.string "then talk to me again for the\l"
	.string "SCARF.$"


@ ================================================================ Mr. Briney's ferry
@ Fare 100. Three docks: Route 104 (his house), Dewford Town, Route 109. VAR_0x8004 = destination (0 R104, 1 Dewford, 2 R109).
Np2_Briney_EventScript_AtR104::
	lock
	faceplayer
	showmoneybox 0, 0, 0
	message Np2_Briney_Text_WhereAreWeBound
	waitmessage
	multichoice 17, 6, MULTICHOICE_NP2_BRINEY_R104, FALSE
	switch VAR_RESULT
	case 0, Np2_Briney_EventScript_R104ToDewford
	case 1, Np2_Briney_EventScript_R104ToR109
	goto Np2_Briney_EventScript_Decline
	end

Np2_Briney_EventScript_R104ToDewford::
	setvar VAR_0x8004, 1
	goto Np2_Briney_EventScript_Sail

Np2_Briney_EventScript_R104ToR109::
	setvar VAR_0x8004, 2
	goto Np2_Briney_EventScript_Sail

Np2_Briney_EventScript_AtDewford::
	lock
	faceplayer
	showmoneybox 0, 0, 0
	message Np2_Briney_Text_WhereAreWeBound
	waitmessage
	multichoice 17, 6, MULTICHOICE_NP2_BRINEY_DEWFORD, FALSE
	switch VAR_RESULT
	case 0, Np2_Briney_EventScript_DewfordToR104
	case 1, Np2_Briney_EventScript_DewfordToR109
	goto Np2_Briney_EventScript_Decline
	end

Np2_Briney_EventScript_DewfordToR104::
	setvar VAR_0x8004, 0
	goto Np2_Briney_EventScript_Sail

Np2_Briney_EventScript_DewfordToR109::
	setvar VAR_0x8004, 2
	goto Np2_Briney_EventScript_Sail

Np2_Briney_EventScript_AtR109::
	lock
	faceplayer
	showmoneybox 0, 0, 0
	message Np2_Briney_Text_WhereAreWeBound
	waitmessage
	multichoice 17, 6, MULTICHOICE_NP2_BRINEY_R109, FALSE
	switch VAR_RESULT
	case 0, Np2_Briney_EventScript_R109ToR104
	case 1, Np2_Briney_EventScript_R109ToDewford
	goto Np2_Briney_EventScript_Decline
	end

Np2_Briney_EventScript_R109ToR104::
	setvar VAR_0x8004, 0
	goto Np2_Briney_EventScript_Sail

Np2_Briney_EventScript_R109ToDewford::
	setvar VAR_0x8004, 1
	goto Np2_Briney_EventScript_Sail

Np2_Briney_EventScript_Decline::
	hidemoneybox
	msgbox Np2_Briney_Text_TellMeWhenever, MSGBOX_DEFAULT
	release
	end

Np2_Briney_EventScript_Sail::
	checkmoney 100
	goto_if_eq VAR_RESULT, FALSE, Np2_Briney_EventScript_NoMoney
	removemoney 100
	updatemoneybox
	playse SE_SHOP
	waitse
	switch VAR_0x8004
	case 0, Np2_Briney_EventScript_SayR104
	case 1, Np2_Briney_EventScript_SayDewford
	case 2, Np2_Briney_EventScript_SayR109
	end

Np2_Briney_EventScript_SayR104::
	msgbox Np2_Briney_Text_ToR104, MSGBOX_DEFAULT
	goto Np2_Briney_EventScript_Depart

Np2_Briney_EventScript_SayDewford::
	msgbox Np2_Briney_Text_ToDewford, MSGBOX_DEFAULT
	goto Np2_Briney_EventScript_Depart

Np2_Briney_EventScript_SayR109::
	msgbox Np2_Briney_Text_ToR109, MSGBOX_DEFAULT
	goto Np2_Briney_EventScript_Depart

Np2_Briney_EventScript_Depart::
	closemessage
	hidemoneybox
	fadeoutbgm 4
	playse SE_SHIP
	fadescreen FADE_TO_BLACK
	delay 50
	playse SE_SHIP
	delay 60
	playse SE_SHIP
	delay 60
	switch VAR_0x8004
	case 0, Np2_Briney_EventScript_WarpR104
	case 1, Np2_Briney_EventScript_WarpDewford
	case 2, Np2_Briney_EventScript_WarpR109
	end

@ Arrival tiles: Route 104 pier end (13,51); Dewford pier (12,10) below Briney (12,9); Route 109 sand spit (21,25) below Briney (21,24).
Np2_Briney_EventScript_WarpR104::
	warpsilent MAP_ROUTE104, 255, 13, 51
	waitstate
	end

Np2_Briney_EventScript_WarpDewford::
	warpsilent MAP_DEWFORD_TOWN, 255, 12, 10
	waitstate
	end

Np2_Briney_EventScript_WarpR109::
	warpsilent MAP_ROUTE109, 255, 21, 25
	waitstate
	end

Np2_Briney_EventScript_NoMoney::
	hidemoneybox
	msgbox Np2_Briney_Text_NoMoney, MSGBOX_DEFAULT
	release
	end

Np2_Briney_Text_WhereAreWeBound:
	.string "MR. BRINEY: Ahoy! For ¥100, I'll\n"
	.string "go out to sea anytime!\p"
	.string "Now, my friend, where are we\n"
	.string "bound?$"

Np2_Briney_Text_TellMeWhenever:
	.string "MR. BRINEY: Is that so?\p"
	.string "You just go on and tell me\n"
	.string "whenever you want to set sail!$"

Np2_Briney_Text_NoMoney:
	.string "MR. BRINEY: Ahoy! Ah, you don't\n"
	.string "have enough money.\p"
	.string "The fare is ¥100. Come back and\n"
	.string "see me when you do!$"

Np2_Briney_Text_ToR104:
	.string "MR. BRINEY: ROUTE 104 it is, then!\p"
	.string "Anchors aweigh! PEEKO, we're\n"
	.string "setting sail, my darling!$"

Np2_Briney_Text_ToDewford:
	.string "MR. BRINEY: DEWFORD it is, then!\p"
	.string "Anchors aweigh! PEEKO, we're\n"
	.string "setting sail, my darling!$"

Np2_Briney_Text_ToR109:
	.string "MR. BRINEY: ROUTE 109 it is, then!\p"
	.string "Anchors aweigh! PEEKO, we're\n"
	.string "setting sail, my darling!$"

