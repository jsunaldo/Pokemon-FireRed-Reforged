LavaridgeTown_Gym_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, LavaridgeTown_Gym_1F_OnTransition
	.byte 0

@ Gym trainers count as beaten once the leader is (Crystal/Emerald). Run on the leader's win and on map entry for old saves.
LavaridgeTown_Gym_1F_ClearTrainers::
	settrainerflag TRAINER_HG_COLE
	settrainerflag TRAINER_HG_GERALD
	settrainerflag TRAINER_HG_AXLE
	settrainerflag TRAINER_HG_DANIELLE
	settrainerflag TRAINER_HG_JACE
	settrainerflag TRAINER_HG_KEEGAN
	settrainerflag TRAINER_HG_JEFF
	settrainerflag TRAINER_HG_ELI
	return

LavaridgeTown_Gym_1F_OnTransition::
	call_if_set FLAG_BADGE_HOENN_HEAT, LavaridgeTown_Gym_1F_ClearTrainers
	end

LavaridgeTown_Gym_1F_EventScript_Flannery::
	trainerbattle_single TRAINER_HLEADER_FLANNERY, LavaridgeTown_Gym_1F_Text_FlanneryIntro, LavaridgeTown_Gym_1F_Text_FlanneryDefeat, LavaridgeTown_Gym_1F_EventScript_FlanneryDefeated, NO_MUSIC
	goto_if_unset FLAG_HOENN_GOT_TM_HEAT, LavaridgeTown_Gym_1F_EventScript_GiveTM
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, HoennRematch_EventScript_Flannery
	msgbox LavaridgeTown_Gym_1F_Text_FlanneryPostBattle, MSGBOX_DEFAULT
	release
	end

LavaridgeTown_Gym_1F_EventScript_FlanneryDefeated::
	message LavaridgeTown_Gym_1F_Text_ReceivedHeatBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	waitbuttonpress
	msgbox LavaridgeTown_Gym_1F_Text_ExplainHeatBadgeTakeThis, MSGBOX_DEFAULT
	call LavaridgeTown_Gym_1F_ClearTrainers
	setflag FLAG_BADGE_HOENN_HEAT
	goto LavaridgeTown_Gym_1F_EventScript_GiveTM
	end

LavaridgeTown_Gym_1F_EventScript_GiveTM::
	giveitem ITEM_TM50_OVERHEAT
	goto_if_eq VAR_RESULT, FALSE, LavaridgeTown_Gym_1F_EventScript_TMBagFull
	msgbox LavaridgeTown_Gym_1F_Text_ExplainOverheat, MSGBOX_DEFAULT
	setflag FLAG_HOENN_GOT_TM_HEAT
	release
	end

LavaridgeTown_Gym_1F_EventScript_TMBagFull::
	release
	end

LavaridgeTown_Gym_1F_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_HOENN_HEAT, LavaridgeTown_Gym_1F_EventScript_GymGuidePostVictory
	msgbox LavaridgeTown_Gym_1F_Text_GymGuideAdvice, MSGBOX_DEFAULT
	release
	end

LavaridgeTown_Gym_1F_EventScript_GymGuidePostVictory::
	msgbox LavaridgeTown_Gym_1F_Text_GymGuidePostVictory, MSGBOX_DEFAULT
	release
	end

LavaridgeTown_Gym_1F_EventScript_GymStatue::
	lockall
	goto_if_set FLAG_BADGE_HOENN_HEAT, LavaridgeTown_Gym_1F_EventScript_GymStatueCertified
	msgbox LavaridgeTown_Gym_1F_Text_GymStatue, MSGBOX_DEFAULT
	releaseall
	end

LavaridgeTown_Gym_1F_EventScript_GymStatueCertified::
	msgbox LavaridgeTown_Gym_1F_Text_GymStatueCertified, MSGBOX_DEFAULT
	releaseall
	end


LavaridgeTown_Gym_1F_EventScript_Cole::
	trainerbattle_single TRAINER_HG_COLE, LavaridgeTown_Gym_1F_Text_ColeIntro, LavaridgeTown_Gym_1F_Text_ColeDefeat
	msgbox LavaridgeTown_Gym_1F_Text_ColePostBattle, MSGBOX_AUTOCLOSE
	end
LavaridgeTown_Gym_1F_EventScript_Gerald::
	trainerbattle_single TRAINER_HG_GERALD, LavaridgeTown_Gym_1F_Text_GeraldIntro, LavaridgeTown_Gym_1F_Text_GeraldDefeat
	msgbox LavaridgeTown_Gym_1F_Text_GeraldPostBattle, MSGBOX_AUTOCLOSE
	end
LavaridgeTown_Gym_1F_EventScript_Axle::
	trainerbattle_single TRAINER_HG_AXLE, LavaridgeTown_Gym_1F_Text_AxleIntro, LavaridgeTown_Gym_1F_Text_AxleDefeat
	msgbox LavaridgeTown_Gym_1F_Text_AxlePostBattle, MSGBOX_AUTOCLOSE
	end
LavaridgeTown_Gym_1F_EventScript_Danielle::
	trainerbattle_single TRAINER_HG_DANIELLE, LavaridgeTown_Gym_1F_Text_DanielleIntro, LavaridgeTown_Gym_1F_Text_DanielleDefeat
	msgbox LavaridgeTown_Gym_1F_Text_DaniellePostBattle, MSGBOX_AUTOCLOSE
	end
LavaridgeTown_Gym_1F_Text_ColeIntro:
	.string "Owowowowow!\n"
	.string "Yikes, it's hot!$"
LavaridgeTown_Gym_1F_Text_ColeDefeat:
	.string "I'm blinded by sweat in my eyes...$"
LavaridgeTown_Gym_1F_Text_ColePostBattle:
	.string "Being buried in hot sand promotes\n"
	.string "circulation.\p"
	.string "It's effective for healing pain in\n"
	.string "your joints.$"
LavaridgeTown_Gym_1F_Text_GeraldIntro:
	.string "Can your POKéMON withstand\n"
	.string "392-degree heat?$"
LavaridgeTown_Gym_1F_Text_GeraldDefeat:
	.string "It didn't burn hotly enough...$"
LavaridgeTown_Gym_1F_Text_GeraldPostBattle:
	.string "The temperature of magma is\n"
	.string "392 degrees.\p"
	.string "Your POKéMON beat me, so they\n"
	.string "should easily survive in magma.$"
LavaridgeTown_Gym_1F_Text_AxleIntro:
	.string "I'm trying to relieve my stress.\n"
	.string "Don't come along and stress me out!$"
LavaridgeTown_Gym_1F_Text_AxleDefeat:
	.string "I hope FLANNERY flames you good!$"
LavaridgeTown_Gym_1F_Text_AxlePostBattle:
	.string "Haaah... Whew...\p"
	.string "If you spend too much time buried in\n"
	.string "hot sand, it tuckers you out...$"
LavaridgeTown_Gym_1F_Text_DanielleIntro:
	.string "Um...\n"
	.string "Okay, I'll battle with you.$"
LavaridgeTown_Gym_1F_Text_DanielleDefeat:
	.string "Oh, but you're too strong.$"
LavaridgeTown_Gym_1F_Text_DaniellePostBattle:
	.string "I'm going to be a pretty and strong\n"
	.string "TRAINER just like FLANNERY.$"

LavaridgeTown_Gym_1F_Text_FlanneryIntro:
	.string "Welcome... No, wait.\p"
	.string "Puny TRAINER, how good to see\n"
	.string "you've made it here!\p"
	.string "I have been entrusted with the...\n"
	.string "No, wait.\p"
	.string "I am FLANNERY, and I'm the GYM\n"
	.string "LEADER here!\p"
	.string "Uh... Dare not underestimate me,\n"
	.string "though I have been LEADER only a\l"
	.string "short time!\p"
	.string "With skills inherited from my grand-\n"
	.string "father, I shall, uh...demonstrate\l"
	.string "the hot moves we have honed on\l"
	.string "this land!$"

LavaridgeTown_Gym_1F_Text_FlanneryDefeat:
	.string "Oh...\n"
	.string "I guess I was trying too hard...\p"
	.string "I... I've only recently become\n"
	.string "a GYM LEADER.\p"
	.string "I tried too hard to be someone\n"
	.string "I'm not.\p"
	.string "I have to do things my natural way.\n"
	.string "If I don't, my POKéMON will be\l"
	.string "confused.\p"
	.string "Thanks for teaching me that.\n"
	.string "For that, you deserve this.$"

LavaridgeTown_Gym_1F_Text_FlanneryPostBattle:
	.string "Your power reminds me of someone...\p"
	.string "Oh! I know! You battle like NORMAN,\n"
	.string "the GYM LEADER of PETALBURG.$"

LavaridgeTown_Gym_1F_Text_ReceivedHeatBadge:
	.string "{PLAYER} received the HEAT BADGE\n"
	.string "from FLANNERY.$"

LavaridgeTown_Gym_1F_Text_ExplainHeatBadgeTakeThis:
	.string "The HEAT BADGE is yours. You\n"
	.string "earned it with that fiery spirit!\p"
	.string "This is a token of my appreciation.\n"
	.string "Don't be shy about taking it!$"

LavaridgeTown_Gym_1F_Text_ExplainOverheat:
	.string "That TM50 contains OVERHEAT.\p"
	.string "That move inflicts serious damage on\n"
	.string "the opponent.\p"
	.string "But it also sharply cuts the SP. ATK\n"
	.string "of the POKéMON using it. It might not\l"
	.string "be suitable for longer battles.$"

LavaridgeTown_Gym_1F_Text_GymGuideAdvice:
	.string "Hey, how's it going, KANTO\n"
	.string "CHAMPION {PLAYER}?\p"
	.string "LAVARIDGE's GYM LEADER FLANNERY\n"
	.string "uses FIRE-type POKéMON.\p"
	.string "Weak to rocks, water and ground,\n"
	.string "the real threat of this fight\l"
	.string "is her ability to utilize the sun.\p"
	.string "If ARCANINE sets up sunlight, even\n"
	.string "WATER-types will burn to a crisp.\p"
	.string "Speaking of which, that slug...\p"
	.string "Its shell is so tough, it barely\n"
	.string "notices physical hits!\p"
	.string "But hey, you're showing promise!\n"
	.string "I know you got this!$"

LavaridgeTown_Gym_1F_Text_GymGuidePostVictory:
	.string "Yow! My eyebrows!\n"
	.string "That was a scorching-hot battle!$"

LavaridgeTown_Gym_1F_Text_GymStatue:
	.string "LAVARIDGE TOWN POKéMON GYM$"

LavaridgeTown_Gym_1F_Text_GymStatueCertified:
	.string "LAVARIDGE TOWN POKéMON GYM\p"
	.string "FLANNERY'S CERTIFIED TRAINERS:\n"
	.string "{PLAYER}$"

