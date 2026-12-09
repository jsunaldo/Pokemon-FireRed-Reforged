@ v3 Tanoby Chambers upgrade (branch v3-tanoby): the UNOWN researcher outside the Monean Chamber, the readable chamber walls,
@ and the phantom ENTEI in the Viapois Chamber. Everything is gated on FLAG_SYS_UNLOCKED_TANOBY_RUINS (the Tanoby Key puzzle).
@ Letters obtained live in VAR_TANOBY_LETTERS_LO/HI (see include/constants/flags_tanoby.h); Tanoby_UpdateLetters merges the party and PC.

@ ---- REWARD TABLE: every Tanoby item reward lives here. Swap an item or quantity by editing this block only. ----------------
@ Researcher milestones (7 / 14 / 21 letters), chamber wall prizes (once each), and the post-phantom prizes.
@ New items (include/constants/items.h 378..381) have Tanoby as their ONLY source: never add them to a shop, item ball or randomizer pool.
@ The "after" lines (Tanoby_Text_Reward7After, Reward14After, Reward21After, WallPrizeAfter, CharmAfter) name and explain each prize.
	.set TANOBY_REWARD_7_ITEM, ITEM_MASTER_BALL
	.set TANOBY_REWARD_7_QTY, 1
	.set TANOBY_REWARD_14_ITEM, ITEM_ABILITY_CAPSULE
	.set TANOBY_REWARD_14_QTY, 1
	.set TANOBY_REWARD_21_ITEM, ITEM_GOLD_BOTTLE_CAP
	.set TANOBY_REWARD_21_QTY, 1
	.set TANOBY_PRIZE_MONEAN_ITEM, ITEM_BOTTLE_CAP
	.set TANOBY_PRIZE_LIPTOO_ITEM, ITEM_BOTTLE_CAP
	.set TANOBY_PRIZE_WEEPTH_ITEM, ITEM_BOTTLE_CAP
	.set TANOBY_PRIZE_DILFORD_ITEM, ITEM_BOTTLE_CAP
	.set TANOBY_PRIZE_SCUFIB_ITEM, ITEM_BOTTLE_CAP
	.set TANOBY_PRIZE_RIXY_ITEM, ITEM_BOTTLE_CAP
	.set TANOBY_PRIZE_VIAPOIS_ITEM, ITEM_BOTTLE_CAP
	.set TANOBY_PHANTOM_PRIZE_ITEM, ITEM_SACRED_ASH
	.set TANOBY_PHANTOM_CHARM_ITEM, ITEM_SHINY_CHARM
@ ------------------------------------------------------------------------------------------------------------------------------

@ ---- Researcher -------------------------------------------------------------------------------------------------------------

SevenIsland_TanobyRuins_EventScript_Researcher::
	lock
	faceplayer
	special Tanoby_UpdateLetters
	msgbox Tanoby_Text_ResearcherIntro
	specialvar VAR_RESULT, Tanoby_CountLetters
	buffernumberstring STR_VAR_1, VAR_RESULT
	msgbox Tanoby_Text_ResearcherCount
	goto Tanoby_EventScript_Stage7
	end

Tanoby_EventScript_Stage7::
	specialvar VAR_RESULT, Tanoby_CountLetters
	goto_if_lt VAR_RESULT, 7, Tanoby_EventScript_ResearcherKeepLooking
	goto_if_set FLAG_TANOBY_REWARD_7, Tanoby_EventScript_Stage14
	checkitemspace TANOBY_REWARD_7_ITEM, TANOBY_REWARD_7_QTY
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_ResearcherNoRoom
	msgbox Tanoby_Text_Reward7
	giveitem TANOBY_REWARD_7_ITEM, TANOBY_REWARD_7_QTY
	setflag FLAG_TANOBY_REWARD_7
	msgbox Tanoby_Text_Reward7After
	goto Tanoby_EventScript_Stage14
	end

Tanoby_EventScript_Stage14::
	specialvar VAR_RESULT, Tanoby_CountLetters
	goto_if_lt VAR_RESULT, 14, Tanoby_EventScript_ResearcherKeepLooking
	goto_if_set FLAG_TANOBY_REWARD_14, Tanoby_EventScript_Stage21
	checkitemspace TANOBY_REWARD_14_ITEM, TANOBY_REWARD_14_QTY
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_ResearcherNoRoom
	msgbox Tanoby_Text_Reward14
	giveitem TANOBY_REWARD_14_ITEM, TANOBY_REWARD_14_QTY
	setflag FLAG_TANOBY_REWARD_14
	msgbox Tanoby_Text_Reward14After
	goto Tanoby_EventScript_Stage21
	end

Tanoby_EventScript_Stage21::
	specialvar VAR_RESULT, Tanoby_CountLetters
	goto_if_lt VAR_RESULT, 21, Tanoby_EventScript_ResearcherKeepLooking
	goto_if_set FLAG_TANOBY_REWARD_21, Tanoby_EventScript_Stage28
	checkitemspace TANOBY_REWARD_21_ITEM, TANOBY_REWARD_21_QTY
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_ResearcherNoRoom
	msgbox Tanoby_Text_Reward21
	giveitem TANOBY_REWARD_21_ITEM, TANOBY_REWARD_21_QTY
	setflag FLAG_TANOBY_REWARD_21
	msgbox Tanoby_Text_Reward21After
	goto Tanoby_EventScript_Stage28
	end

Tanoby_EventScript_Stage28::
	specialvar VAR_RESULT, Tanoby_CountLetters
	goto_if_lt VAR_RESULT, 28, Tanoby_EventScript_ResearcherKeepLooking
	goto_if_set FLAG_TANOBY_ALL_LETTERS, Tanoby_EventScript_ResearcherFinished
	msgbox Tanoby_Text_Reward28
	setflag FLAG_TANOBY_ALL_LETTERS
	release
	end

Tanoby_EventScript_ResearcherKeepLooking::
	msgbox Tanoby_Text_ResearcherKeepLooking
	release
	end

Tanoby_EventScript_ResearcherNoRoom::
	msgbox Tanoby_Text_ResearcherNoRoom
	release
	end

Tanoby_EventScript_ResearcherFinished::
	goto_if_set FLAG_TANOBY_PHANTOM_DEFEATED, Tanoby_EventScript_ResearcherAfterPhantom
	msgbox Tanoby_Text_ResearcherPhantomWaits
	release
	end

Tanoby_EventScript_ResearcherAfterPhantom::
	msgbox Tanoby_Text_ResearcherAfterPhantom
	release
	end

@ ---- Chamber walls ------------------------------------------------------------------------------------------------------------
@ Each chamber's wall script sets VAR_0x8004 = chamber index (0 Monean .. 6 Viapois) and calls the matching Tanoby_EventScript_Wall<Name>.
@ The prize is given once, on the first read after every letter of that chamber has been obtained.

@ Before the Tanoby Key puzzle opens the ruins the walls give nothing.
Tanoby_EventScript_WallDark::
	msgbox Tanoby_Text_WallDark, MSGBOX_SIGN
	end

Tanoby_EventScript_WallIntro::
	special Tanoby_UpdateLetters
	msgbox Tanoby_Text_WallIntro
	return

Tanoby_EventScript_WallMonean::
	lockall
	call Tanoby_EventScript_WallIntro
	msgbox Tanoby_Text_WallMonean
	specialvar VAR_RESULT, Tanoby_ChamberComplete
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_WallIncomplete
	goto_if_set FLAG_TANOBY_PRIZE_MONEAN, Tanoby_EventScript_WallDone
	checkitemspace TANOBY_PRIZE_MONEAN_ITEM
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_WallNoRoom
	msgbox Tanoby_Text_WallGlow
	giveitem TANOBY_PRIZE_MONEAN_ITEM
	setflag FLAG_TANOBY_PRIZE_MONEAN
	msgbox Tanoby_Text_WallPrizeAfter
	releaseall
	end

Tanoby_EventScript_WallLiptoo::
	lockall
	call Tanoby_EventScript_WallIntro
	msgbox Tanoby_Text_WallLiptoo
	specialvar VAR_RESULT, Tanoby_ChamberComplete
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_WallIncomplete
	goto_if_set FLAG_TANOBY_PRIZE_LIPTOO, Tanoby_EventScript_WallDone
	checkitemspace TANOBY_PRIZE_LIPTOO_ITEM
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_WallNoRoom
	msgbox Tanoby_Text_WallGlow
	giveitem TANOBY_PRIZE_LIPTOO_ITEM
	setflag FLAG_TANOBY_PRIZE_LIPTOO
	msgbox Tanoby_Text_WallPrizeAfter
	releaseall
	end

Tanoby_EventScript_WallWeepth::
	lockall
	call Tanoby_EventScript_WallIntro
	msgbox Tanoby_Text_WallWeepth
	specialvar VAR_RESULT, Tanoby_ChamberComplete
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_WallIncomplete
	goto_if_set FLAG_TANOBY_PRIZE_WEEPTH, Tanoby_EventScript_WallDone
	checkitemspace TANOBY_PRIZE_WEEPTH_ITEM
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_WallNoRoom
	msgbox Tanoby_Text_WallGlow
	giveitem TANOBY_PRIZE_WEEPTH_ITEM
	setflag FLAG_TANOBY_PRIZE_WEEPTH
	msgbox Tanoby_Text_WallPrizeAfter
	releaseall
	end

Tanoby_EventScript_WallDilford::
	lockall
	call Tanoby_EventScript_WallIntro
	msgbox Tanoby_Text_WallDilford
	specialvar VAR_RESULT, Tanoby_ChamberComplete
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_WallIncomplete
	goto_if_set FLAG_TANOBY_PRIZE_DILFORD, Tanoby_EventScript_WallDone
	checkitemspace TANOBY_PRIZE_DILFORD_ITEM
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_WallNoRoom
	msgbox Tanoby_Text_WallGlow
	giveitem TANOBY_PRIZE_DILFORD_ITEM
	setflag FLAG_TANOBY_PRIZE_DILFORD
	msgbox Tanoby_Text_WallPrizeAfter
	releaseall
	end

Tanoby_EventScript_WallScufib::
	lockall
	call Tanoby_EventScript_WallIntro
	msgbox Tanoby_Text_WallScufib
	specialvar VAR_RESULT, Tanoby_ChamberComplete
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_WallIncomplete
	goto_if_set FLAG_TANOBY_PRIZE_SCUFIB, Tanoby_EventScript_WallDone
	checkitemspace TANOBY_PRIZE_SCUFIB_ITEM
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_WallNoRoom
	msgbox Tanoby_Text_WallGlow
	giveitem TANOBY_PRIZE_SCUFIB_ITEM
	setflag FLAG_TANOBY_PRIZE_SCUFIB
	msgbox Tanoby_Text_WallPrizeAfter
	releaseall
	end

Tanoby_EventScript_WallRixy::
	lockall
	call Tanoby_EventScript_WallIntro
	msgbox Tanoby_Text_WallRixy
	specialvar VAR_RESULT, Tanoby_ChamberComplete
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_WallIncomplete
	goto_if_set FLAG_TANOBY_PRIZE_RIXY, Tanoby_EventScript_WallDone
	checkitemspace TANOBY_PRIZE_RIXY_ITEM
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_WallNoRoom
	msgbox Tanoby_Text_WallGlow
	giveitem TANOBY_PRIZE_RIXY_ITEM
	setflag FLAG_TANOBY_PRIZE_RIXY
	msgbox Tanoby_Text_WallPrizeAfter
	releaseall
	end

Tanoby_EventScript_WallViapois::
	lockall
	call Tanoby_EventScript_WallIntro
	msgbox Tanoby_Text_WallViapois
	specialvar VAR_RESULT, Tanoby_ChamberComplete
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_WallIncomplete
	goto_if_set FLAG_TANOBY_PRIZE_VIAPOIS, Tanoby_EventScript_WallDone
	checkitemspace TANOBY_PRIZE_VIAPOIS_ITEM
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_WallNoRoom
	msgbox Tanoby_Text_WallGlow
	giveitem TANOBY_PRIZE_VIAPOIS_ITEM
	setflag FLAG_TANOBY_PRIZE_VIAPOIS
	msgbox Tanoby_Text_WallPrizeAfter
	releaseall
	end

Tanoby_EventScript_WallIncomplete::
	msgbox Tanoby_Text_WallMissing
	releaseall
	end

Tanoby_EventScript_WallDone::
	msgbox Tanoby_Text_WallQuiet
	releaseall
	end

Tanoby_EventScript_WallNoRoom::
	msgbox Tanoby_Text_WallNoRoom
	releaseall
	end

@ ---- Phantom ENTEI ------------------------------------------------------------------------------------------------------------
@ Own flags only. Visible from the first Viapois visit after the researcher reported all 28 letters, until it is beaten.

SevenIsland_TanobyRuins_ViapoisChamber_EventScript_Phantom::
	lock
	faceplayer
	msgbox Tanoby_Text_PhantomGathered
	setwildbattle SPECIES_ENTEI, 70
	waitse
	playmoncry SPECIES_ENTEI, CRY_MODE_ENCOUNTER
	waitmoncry
	delay 20
	setflag FLAG_TANOBY_PHANTOM_BATTLE
	setflag FLAG_SYS_SPECIAL_WILD_BATTLE
	special StartLegendaryBattle
	waitstate
	clearflag FLAG_SYS_SPECIAL_WILD_BATTLE
	clearflag FLAG_TANOBY_PHANTOM_BATTLE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, SevenIsland_TanobyRuins_ViapoisChamber_EventScript_PhantomStays
	setflag FLAG_TANOBY_PHANTOM_DEFEATED
	msgbox Tanoby_Text_PhantomGone
	call Tanoby_EventScript_TryGiveCharm
	removeobject LOCALID_TANOBY_PHANTOM
	clearflag FLAG_TANOBY_HIDE_ASH
	addobject LOCALID_TANOBY_ASH
	msgbox Tanoby_Text_PhantomLeftSomething
	release
	end

@ Ran away or teleported out: the phantom stays. (A loss never returns here: the party whites out.)
SevenIsland_TanobyRuins_ViapoisChamber_EventScript_PhantomStays::
	release
	end

@ The SACRED ASH ball. The SHINY CHARM normally arrives right after the win; if the Key Items pocket was full then, it is retried here
@ and the ball stays until there is room.
SevenIsland_TanobyRuins_ViapoisChamber_EventScript_ItemSacredAsh::
	lock
	faceplayer
	call Tanoby_EventScript_TryGiveCharm
	goto_if_unset FLAG_TANOBY_CHARM_GIVEN, Tanoby_EventScript_CharmNoRoom
	finditem TANOBY_PHANTOM_PRIZE_ITEM
	end

Tanoby_EventScript_TryGiveCharm::
	goto_if_set FLAG_TANOBY_CHARM_GIVEN, Tanoby_EventScript_ReturnQuietly
	checkitemspace TANOBY_PHANTOM_CHARM_ITEM
	goto_if_eq VAR_RESULT, FALSE, Tanoby_EventScript_ReturnQuietly
	msgbox Tanoby_Text_CharmGift
	giveitem TANOBY_PHANTOM_CHARM_ITEM
	setflag FLAG_TANOBY_CHARM_GIVEN
	msgbox Tanoby_Text_CharmAfter
	return

Tanoby_EventScript_ReturnQuietly::
	return

Tanoby_EventScript_CharmNoRoom::
	msgbox Tanoby_Text_CharmNoRoom
	release
	end

@ ---- Text ---------------------------------------------------------------------------------------------------------------------

Tanoby_Text_ResearcherIntro::
	.string "I'm studying the UNOWN that live\n"
	.string "in these chambers.\p"
	.string "Each one is shaped like a letter.\n"
	.string "There are 28 kinds in all.\p"
	.string "Let me see which ones you've\n"
	.string "found...$"

Tanoby_Text_ResearcherCount::
	.string "You've found {STR_VAR_1} of the 28\n"
	.string "kinds of UNOWN.$"

Tanoby_Text_ResearcherKeepLooking::
	.string "Keep looking. I'll have a gift at\n"
	.string "7, 14 and 21 kinds.\p"
	.string "And something special when you\n"
	.string "find all 28.$"

Tanoby_Text_ResearcherNoRoom::
	.string "Oh, your BAG is full.\p"
	.string "Make some room and come see me\n"
	.string "again. I'll keep it safe.$"

Tanoby_Text_Reward7::
	.string "Seven kinds! A fine start.\p"
	.string "Please, take this for your\n"
	.string "trouble.$"

Tanoby_Text_Reward7After::
	.string "It's a MASTER BALL. It catches\n"
	.string "any wild POKéMON without fail.$"

Tanoby_Text_Reward14::
	.string "Fourteen kinds! That's half of\n"
	.string "all the UNOWN.\p"
	.string "This should help your POKéMON.\n"
	.string "Please, take it.$"

Tanoby_Text_Reward14After::
	.string "It's an ABILITY CAPSULE. It swaps\n"
	.string "a POKéMON's ability. Use it as\l"
	.string "often as you like.$"

Tanoby_Text_Reward21::
	.string "Twenty-one kinds! You've seen\n"
	.string "more than I ever have.\p"
	.string "This is yours. You've earned it.$"

Tanoby_Text_Reward21After::
	.string "It's a GOLD BOTTLE CAP. It maxes\n"
	.string "out all of a POKéMON's IVs.$"

Tanoby_Text_Reward28::
	.string "All 28 kinds! Every single letter!\p"
	.string "Something strange is happening in\n"
	.string "the VIAPOIS CHAMBER.\p"
	.string "The UNOWN are gathering there.\n"
	.string "Something is forming, as if\l"
	.string "they were dreaming.\p"
	.string "Please, go and see it for\n"
	.string "yourself.$"

Tanoby_Text_ResearcherPhantomWaits::
	.string "The UNOWN in the VIAPOIS CHAMBER\n"
	.string "are still gathering, as if dreaming.$"

Tanoby_Text_ResearcherAfterPhantom::
	.string "The UNOWN have scattered again.\n"
	.string "I'll never forget that shape.\p"
	.string "Thank you for showing me.$"

Tanoby_Text_WallDark::
	.string "The wall is covered in strange\n"
	.string "letters. It is too dark to read.$"

Tanoby_Text_WallIntro::
	.string "The wall is covered in UNOWN\n"
	.string "letters...$"

Tanoby_Text_WallMonean::
	.string "It seems to read...\p"
	.string "A wish is only a whisper at first.\n"
	.string "Hold it close, and it will grow.$"

Tanoby_Text_WallLiptoo::
	.string "It seems to read...\p"
	.string "Where one dreams alone, the UNOWN\n"
	.string "gather to listen.$"

Tanoby_Text_WallWeepth::
	.string "It seems to read...\p"
	.string "Those who weep for what is lost\n"
	.string "call out in letters.\p"
	.string "The UNOWN hear them, and try to\n"
	.string "answer.$"

Tanoby_Text_WallDilford::
	.string "It seems to read...\p"
	.string "Beware a wish that never ends.\n"
	.string "The dream will swallow the dreamer.$"

Tanoby_Text_WallScufib::
	.string "It seems to read...\p"
	.string "A beast of fire sleeps where the\n"
	.string "letters burn.\p"
	.string "It wakes only in a dream, and only\n"
	.string "for a while.$"

Tanoby_Text_WallRixy::
	.string "It seems to read...\p"
	.string "Each letter is a lock. Gather\n"
	.string "them all, and they become a key.$"

Tanoby_Text_WallViapois::
	.string "It seems to read...\p"
	.string "When every letter has gathered,\n"
	.string "the dream takes shape.\p"
	.string "A beast of fire walks again,\n"
	.string "though never for long.$"

Tanoby_Text_WallMissing::
	.string "Some of the letters seem to be\n"
	.string "missing...$"

Tanoby_Text_WallGlow::
	.string "The letters begin to glow!\p"
	.string "Something dropped from the wall!$"

Tanoby_Text_WallPrizeAfter::
	.string "It's a BOTTLE CAP. It maxes out\n"
	.string "one stat of a POKéMON's IVs.$"

Tanoby_Text_WallQuiet::
	.string "Every letter is whole, glowing\n"
	.string "faintly in the dark.$"

Tanoby_Text_WallNoRoom::
	.string "The letters glow, but your BAG is\n"
	.string "full.\p"
	.string "Make some room, then read the\n"
	.string "wall again.$"

Tanoby_Text_PhantomGathered::
	.string "The UNOWN gathered...\p"
	.string "and formed the shape of ENTEI!$"

Tanoby_Text_PhantomGone::
	.string "The phantom ENTEI dissolved into\n"
	.string "UNOWN letters...$"

Tanoby_Text_PhantomLeftSomething::
	.string "Something was left behind where\n"
	.string "it stood.$"

Tanoby_Text_CharmGift::
	.string "Something shimmers where the\n"
	.string "phantom stood...$"

Tanoby_Text_CharmAfter::
	.string "It's a SHINY CHARM. While you\n"
	.string "carry it, shiny POKéMON are three\l"
	.string "times as likely to appear.$"

Tanoby_Text_CharmNoRoom::
	.string "Something shimmers here, but your\n"
	.string "BAG is full of KEY ITEMS.\p"
	.string "Make some room, then come back.$"
