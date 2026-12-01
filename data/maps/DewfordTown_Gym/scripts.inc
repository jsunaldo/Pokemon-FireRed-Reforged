DewfordTown_Gym_MapScripts::
	.byte 0

DewfordTown_Gym_EventScript_Brawly::
	trainerbattle_single TRAINER_HLEADER_BRAWLY, DewfordTown_Gym_Text_BrawlyIntro, DewfordTown_Gym_Text_BrawlyDefeat, DewfordTown_Gym_EventScript_BrawlyDefeated, NO_MUSIC
	goto_if_unset FLAG_HOENN_GOT_TM_KNUCKLE, DewfordTown_Gym_EventScript_GiveTM
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, HoennRematch_EventScript_Brawly
	msgbox DewfordTown_Gym_Text_BrawlyPostBattle, MSGBOX_DEFAULT
	release
	end

DewfordTown_Gym_EventScript_BrawlyDefeated::
	message DewfordTown_Gym_Text_ReceivedKnuckleBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	msgbox DewfordTown_Gym_Text_KnuckleBadgeInfoTakeThis, MSGBOX_DEFAULT
	setflag FLAG_BADGE_HOENN_KNUCKLE
	goto DewfordTown_Gym_EventScript_GiveTM
	end

DewfordTown_Gym_EventScript_GiveTM::
	giveitem ITEM_TM08_BULK_UP
	goto_if_eq VAR_RESULT, FALSE, DewfordTown_Gym_EventScript_TMBagFull
	msgbox DewfordTown_Gym_Text_ExplainBulkUp, MSGBOX_DEFAULT
	setflag FLAG_HOENN_GOT_TM_KNUCKLE
	release
	end

DewfordTown_Gym_EventScript_TMBagFull::
	release
	end

DewfordTown_Gym_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_HOENN_KNUCKLE, DewfordTown_Gym_EventScript_GymGuidePostVictory
	msgbox DewfordTown_Gym_Text_GymGuideAdvice, MSGBOX_DEFAULT
	release
	end

DewfordTown_Gym_EventScript_GymGuidePostVictory::
	msgbox DewfordTown_Gym_Text_GymGuidePostVictory, MSGBOX_DEFAULT
	release
	end

DewfordTown_Gym_EventScript_GymStatue::
	lockall
	goto_if_set FLAG_BADGE_HOENN_KNUCKLE, DewfordTown_Gym_EventScript_GymStatueCertified
	msgbox DewfordTown_Gym_Text_GymStatue, MSGBOX_DEFAULT
	releaseall
	end

DewfordTown_Gym_EventScript_GymStatueCertified::
	msgbox DewfordTown_Gym_Text_GymStatueCertified, MSGBOX_DEFAULT
	releaseall
	end


DewfordTown_Gym_EventScript_Takao::
	trainerbattle_single TRAINER_HG_TAKAO, DewfordTown_Gym_Text_TakaoIntro, DewfordTown_Gym_Text_TakaoDefeat
	msgbox DewfordTown_Gym_Text_TakaoPostBattle, MSGBOX_AUTOCLOSE
	end
DewfordTown_Gym_EventScript_Jocelyn::
	trainerbattle_single TRAINER_HG_JOCELYN, DewfordTown_Gym_Text_JocelynIntro, DewfordTown_Gym_Text_JocelynDefeat
	msgbox DewfordTown_Gym_Text_JocelynPostBattle, MSGBOX_AUTOCLOSE
	end
DewfordTown_Gym_EventScript_Laura::
	trainerbattle_single TRAINER_HG_LAURA, DewfordTown_Gym_Text_LauraIntro, DewfordTown_Gym_Text_LauraDefeat
	msgbox DewfordTown_Gym_Text_LauraPostBattle, MSGBOX_AUTOCLOSE
	end
DewfordTown_Gym_EventScript_Cristian::
	trainerbattle_single TRAINER_HG_CRISTIAN, DewfordTown_Gym_Text_CristianIntro, DewfordTown_Gym_Text_CristianDefeat
	msgbox DewfordTown_Gym_Text_CristianPostBattle, MSGBOX_AUTOCLOSE
	end
DewfordTown_Gym_EventScript_Lilith::
	trainerbattle_single TRAINER_HG_LILITH, DewfordTown_Gym_Text_LilithIntro, DewfordTown_Gym_Text_LilithDefeat
	msgbox DewfordTown_Gym_Text_LilithPostBattle, MSGBOX_AUTOCLOSE
	end
DewfordTown_Gym_EventScript_Brendan::
	trainerbattle_single TRAINER_HG_BRENDAN, DewfordTown_Gym_Text_BrendanIntro, DewfordTown_Gym_Text_BrendanDefeat
	msgbox DewfordTown_Gym_Text_BrendanPostBattle, MSGBOX_AUTOCLOSE
	end
DewfordTown_Gym_EventScript_Kenji::
	trainerbattle_single TRAINER_HG_KENJI, DewfordTown_Gym_Text_KenjiIntro, DewfordTown_Gym_Text_KenjiDefeat
	msgbox DewfordTown_Gym_Text_KenjiPostBattle, MSGBOX_AUTOCLOSE
	end
DewfordTown_Gym_Text_TakaoIntro:
	.string "Might is right!\n"
	.string "Come on!$"
DewfordTown_Gym_Text_TakaoDefeat:
	.string "Not enough power...$"
DewfordTown_Gym_Text_TakaoPostBattle:
	.string "Your skill overcame my strength!\n"
	.string "Your technique is commendable!$"
DewfordTown_Gym_Text_JocelynIntro:
	.string "There's no need for BRAWLY to be\n"
	.string "involved!\p"
	.string "I'll crush you!$"
DewfordTown_Gym_Text_JocelynDefeat:
	.string "But... How?\n"
	.string "How could I lose so easily?$"
DewfordTown_Gym_Text_JocelynPostBattle:
	.string "I'm not going to waste this loss.\n"
	.string "I'll use it to motivate me to train!\p"
	.string "One day I'll become a GYM LEADER...\p"
	.string "No, I'll become the POKéMON LEAGUE\n"
	.string "CHAMPION!$"
DewfordTown_Gym_Text_LauraIntro:
	.string "Don't you dare brush me off!\n"
	.string "It's not my fault if you cry!$"
DewfordTown_Gym_Text_LauraDefeat:
	.string "Waaaaaaah!\n"
	.string "I lost!$"
DewfordTown_Gym_Text_LauraPostBattle:
	.string "I battle in the dark to make my\n"
	.string "heart stronger.\p"
	.string "But because it's so dark, I can\n"
	.string "never see BRAWLY's face...$"
DewfordTown_Gym_Text_CristianIntro:
	.string "If you mean to pass, it has to be\n"
	.string "through me!$"
DewfordTown_Gym_Text_CristianDefeat:
	.string "Grrrrr!\n"
	.string "Vastly overpowered!$"
DewfordTown_Gym_Text_CristianPostBattle:
	.string "You win!\n"
	.string "Go after that BADGE!$"
DewfordTown_Gym_Text_LilithIntro:
	.string "Ufufu... Are you stumbling around in\n"
	.string "the dark?$"
DewfordTown_Gym_Text_LilithDefeat:
	.string "Oh, you...\n"
	.string "I don't want to know you!$"
DewfordTown_Gym_Text_LilithPostBattle:
	.string "You deserve to stay lost and end up\n"
	.string "back at the entrance again!$"
DewfordTown_Gym_Text_BrendanIntro:
	.string "I'll show you the gumption of\n"
	.string "a sailing man!$"
DewfordTown_Gym_Text_BrendanDefeat:
	.string "How'd this happen?\n"
	.string "It's not like me to lose this way!$"
DewfordTown_Gym_Text_BrendanPostBattle:
	.string "Oh, aye! You're worthy of seeing\n"
	.string "our GYM LEADER.$"
DewfordTown_Gym_Text_KenjiIntro:
	.string "You dare challenge me in the dark?\n"
	.string "Let's see if your spirit shines\l"
	.string "bright!$"
DewfordTown_Gym_Text_KenjiDefeat:
	.string "Argh... My training\n"
	.string "wasn't enough...$"
DewfordTown_Gym_Text_KenjiPostBattle:
	.string "Even in the dark, I sense your\n"
	.string "power. You’ve earned the path\l"
	.string "forward.$"

DewfordTown_Gym_Text_BrawlyIntro:
	.string "I'm BRAWLY!\n"
	.string "DEWFORD's GYM LEADER!\p"
	.string "I've been churned in the rough\n"
	.string "waves of these parts, and I've\l"
	.string "grown tough in the pitch-black\l"
	.string "cave!\p"
	.string "So you wanted to challenge me?\n"
	.string "Let me see what you're made of!$"

DewfordTown_Gym_Text_BrawlyDefeat:
	.string "Whoah, wow! You made a much bigger\n"
	.string "splash than I expected!\p"
	.string "You swamped me!\p"
	.string "Okay, you've got me.\n"
	.string "Take this GYM BADGE!$"

DewfordTown_Gym_Text_BrawlyPostBattle:
	.string "I can see your talent becoming a\n"
	.string "giant wave to cause a storm of\l"
	.string "astonishment among TRAINERS one\l"
	.string "day!$"

DewfordTown_Gym_Text_ReceivedKnuckleBadge:
	.string "{PLAYER} received the KNUCKLE\n"
	.string "BADGE from BRAWLY.$"

DewfordTown_Gym_Text_KnuckleBadgeInfoTakeThis:
	.string "The KNUCKLE BADGE makes all\n"
	.string "POKéMON up to Level 33, even those\l"
	.string "you get in trades, obey without\l"
	.string "question.\p"
	.string "And, with the LANTERN in your pack,\n"
	.string "you can light up dark caves.\p"
	.string "If you'd like, use this TECHNICAL\n"
	.string "MACHINE, too.$"

DewfordTown_Gym_Text_ExplainBulkUp:
	.string "That TM08 contains BULK UP.\p"
	.string "It's a move that raises both ATTACK\n"
	.string "and DEFENSE stats.\p"
	.string "... ... ... ... ... ...$"

DewfordTown_Gym_Text_GymGuideAdvice:
	.string "Hey, how's it going, KANTO\n"
	.string "CHAMPION {PLAYER}?\p"
	.string "DEWFORD's GYM LEADER BRAWLY\n"
	.string "commands FIGHTING-type POKéMON.\p"
	.string "Going against him with NORMAL-type\n"
	.string "POKéMON is asking for trouble.\p"
	.string "FLYING-type and PSYCHIC-type will\n"
	.string "do well, but they should still\l"
	.string "watch out!\p"
	.string "His lead loves to go for the faint!\p"
	.string "And while his ace might have short\n"
	.string "arms, that doesn't mean it's weak!\p"
	.string "It's got to be one of the hardest\n"
	.string "hitting POKéMON in the league!\p"
	.string "Defeat trainers to light the gym up!\n"
	.string "You got this!$"

DewfordTown_Gym_Text_GymGuidePostVictory:
	.string "Whoah! It's turned so bright in\n"
	.string "here!\p"
	.string "Your future is bright, too!$"

DewfordTown_Gym_Text_GymStatue:
	.string "DEWFORD TOWN POKéMON GYM$"

DewfordTown_Gym_Text_GymStatueCertified:
	.string "DEWFORD TOWN POKéMON GYM\p"
	.string "BRAWLY'S CERTIFIED TRAINERS:\n"
	.string "{PLAYER}$"

