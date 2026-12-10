RustboroCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, RustboroCity_Gym_OnTransition
	.byte 0

@ Gym trainers count as beaten once the leader is (Crystal/Emerald). Run on the leader's win and on map entry for old saves.
RustboroCity_Gym_ClearTrainers::
	settrainerflag TRAINER_HG_JOSH
	settrainerflag TRAINER_HG_TOMMY
	settrainerflag TRAINER_HG_MARC
	return

RustboroCity_Gym_OnTransition::
	call_if_set FLAG_BADGE_HOENN_STONE, RustboroCity_Gym_ClearTrainers
	end

RustboroCity_Gym_EventScript_Roxanne::
	trainerbattle_single TRAINER_HLEADER_ROXANNE, RustboroCity_Gym_Text_RoxanneIntro, RustboroCity_Gym_Text_RoxanneDefeat, RustboroCity_Gym_EventScript_RoxanneDefeated, NO_MUSIC
	goto_if_unset FLAG_HOENN_GOT_TM_STONE, RustboroCity_Gym_EventScript_GiveTM
	goto_if_set FLAG_HOENN_LEAGUE_CLEARED, HoennRematch_EventScript_Roxanne
	msgbox RustboroCity_Gym_Text_RoxannePostBattle, MSGBOX_DEFAULT
	release
	end

RustboroCity_Gym_EventScript_RoxanneDefeated::
	message RustboroCity_Gym_Text_ReceivedStoneBadge
	waitmessage
	playfanfare MUS_OBTAIN_BADGE
	waitfanfare
	waitbuttonpress
	msgbox RustboroCity_Gym_Text_StoneBadgeInfoTakeThis, MSGBOX_DEFAULT
	call RustboroCity_Gym_ClearTrainers
	setflag FLAG_BADGE_HOENN_STONE
	goto RustboroCity_Gym_EventScript_GiveTM
	end

RustboroCity_Gym_EventScript_GiveTM::
	giveitem ITEM_TM39_ROCK_TOMB
	goto_if_eq VAR_RESULT, FALSE, RustboroCity_Gym_EventScript_TMBagFull
	msgbox RustboroCity_Gym_Text_ExplainRockTomb, MSGBOX_DEFAULT
	setflag FLAG_HOENN_GOT_TM_STONE
	release
	end

RustboroCity_Gym_EventScript_TMBagFull::
	release
	end

RustboroCity_Gym_EventScript_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE_HOENN_STONE, RustboroCity_Gym_EventScript_GymGuidePostVictory
	msgbox RustboroCity_Gym_Text_GymGuideAdvice, MSGBOX_DEFAULT
	release
	end

RustboroCity_Gym_EventScript_GymGuidePostVictory::
	msgbox RustboroCity_Gym_Text_GymGuidePostVictory, MSGBOX_DEFAULT
	release
	end

RustboroCity_Gym_EventScript_GymStatue::
	lockall
	goto_if_set FLAG_BADGE_HOENN_STONE, RustboroCity_Gym_EventScript_GymStatueCertified
	msgbox RustboroCity_Gym_Text_GymStatue, MSGBOX_DEFAULT
	releaseall
	end

RustboroCity_Gym_EventScript_GymStatueCertified::
	msgbox RustboroCity_Gym_Text_GymStatueCertified, MSGBOX_DEFAULT
	releaseall
	end


RustboroCity_Gym_EventScript_Josh::
	trainerbattle_single TRAINER_HG_JOSH, RustboroCity_Gym_Text_JoshIntro, RustboroCity_Gym_Text_JoshDefeat
	msgbox RustboroCity_Gym_Text_JoshPostBattle, MSGBOX_AUTOCLOSE
	end
RustboroCity_Gym_EventScript_Tommy::
	trainerbattle_single TRAINER_HG_TOMMY, RustboroCity_Gym_Text_TommyIntro, RustboroCity_Gym_Text_TommyDefeat
	msgbox RustboroCity_Gym_Text_TommyPostBattle, MSGBOX_AUTOCLOSE
	end
RustboroCity_Gym_EventScript_Marc::
	trainerbattle_single TRAINER_HG_MARC, RustboroCity_Gym_Text_MarcIntro, RustboroCity_Gym_Text_MarcDefeat
	msgbox RustboroCity_Gym_Text_MarcPostBattle, MSGBOX_AUTOCLOSE
	end
RustboroCity_Gym_Text_JoshIntro:
	.string "Don't take us GYM TRAINERS lightly!\n"
	.string "I'll show you why we're better!$"
RustboroCity_Gym_Text_JoshDefeat:
	.string "You were too good for me...$"
RustboroCity_Gym_Text_JoshPostBattle:
	.string "You haven't seen anything of the\n"
	.string "ROCK type's terrifying power!$"
RustboroCity_Gym_Text_TommyIntro:
	.string "If you can't beat me, you won't\n"
	.string "stand a chance against ROXANNE!$"
RustboroCity_Gym_Text_TommyDefeat:
	.string "Wow! You've got some potential!$"
RustboroCity_Gym_Text_TommyPostBattle:
	.string "ROXANNE is stronger than me by\n"
	.string "several times.\p"
	.string "You'd better be on your guard!$"
RustboroCity_Gym_Text_MarcIntro:
	.string "We might be in the middle of town,\n"
	.string "but so what?\p"
	.string "My ROCK POKéMON need room to\n"
	.string "rampage!$"
RustboroCity_Gym_Text_MarcDefeat:
	.string "Oh, man oh man! Our challenger is\n"
	.string "one feisty customer!$"
RustboroCity_Gym_Text_MarcPostBattle:
	.string "I have to hand it to our LEADER.\p"
	.string "It took smarts and sense for her to\n"
	.string "pick the ROCK type at her young\l"
	.string "age.$"

RustboroCity_Gym_Text_RoxanneIntro:
	.string "Hello, I am ROXANNE, the RUSTBORO\n"
	.string "POKéMON GYM LEADER.\p"
	.string "I became a GYM LEADER so that I\n"
	.string "might apply what I learned at the\l"
	.string "POKéMON TRAINER'S SCHOOL in\l"
	.string "battle.\p"
	.string "Would you kindly demonstrate how you\n"
	.string "battle, and with which POKéMON?$"

RustboroCity_Gym_Text_RoxanneDefeat:
	.string "So...\n"
	.string "I lost...\p"
	.string "It seems that I still have much more\n"
	.string "to learn...\p"
	.string "I understand.\p"
	.string "The POKéMON LEAGUE's rules state\n"
	.string "that TRAINERS are to be given this\l"
	.string "if they defeat a GYM LEADER.\p"
	.string "Please accept the official POKéMON\n"
	.string "LEAGUE STONE BADGE.$"

RustboroCity_Gym_Text_RoxannePostBattle:
	.string "Since you are so strong, you should\n"
	.string "challenge other GYM LEADERS.\p"
	.string "By battling many TRAINERS, you\n"
	.string "should learn many things.$"

RustboroCity_Gym_Text_ReceivedStoneBadge:
	.string "{PLAYER} received the STONE BADGE\n"
	.string "from ROXANNE.$"

RustboroCity_Gym_Text_StoneBadgeInfoTakeThis:
	.string "This STONE BADGE is proof of your\n"
	.string "victory here in RUSTBORO.\p"
	.string "Please take this with you, too.$"

RustboroCity_Gym_Text_ExplainRockTomb:
	.string "That TECHNICAL MACHINE, TM39,\n"
	.string "contains ROCK TOMB.\p"
	.string "It not only inflicts damage by\n"
	.string "dropping rocks, it also lowers\l"
	.string "SPEED.\p"
	.string "If you use a TM, it instantly teaches\n"
	.string "the move to a POKéMON.$"

RustboroCity_Gym_Text_GymGuideAdvice:
	.string "Hey! What's up, KANTO CHAMPION?\p"
	.string "I'm no TRAINER, not me, but I can\n"
	.string "sure give you winning advice.\p"
	.string "Let's see how HOENN's GYMS measure\n"
	.string "up to the ones back home!\p"
	.string "It's your job as a TRAINER to\n"
	.string "collect GYM BADGES, am I right?\p"
	.string "But GYM LEADERS aren't pushovers!\p"
	.string "And that's where I come in!\n"
	.string "I'm here to provide expert advice!\p"
	.string "ROXANNE, the GYM LEADER, is a user\n"
	.string "of ROCK-type POKéMON.\p"
	.string "The ROCK type can't stand\n"
	.string "WATER-type, FIGHTING-type and\l"
	.string "GRASS-type moves.\p"
	.string "ROXANNE mixes in dual-type POKéMON\n"
	.string "that shrug off some of these types.\p"
	.string "You'll need multiple types if you\n"
	.string "want to take advantage of her\l"
	.string "weaknesses!\p"
	.string "Defensively, you just need to\n"
	.string "watch out for her ROCK SLIDE!\p"
	.string "Let's do it!$"

RustboroCity_Gym_Text_GymGuidePostVictory:
	.string "Whoa! What a breathtaking victory!\n"
	.string "My cheering must've worked!\p"
	.string "Great!\n"
	.string "Check your TRAINER CARD.\p"
	.string "The STONE BADGE you got should be\n"
	.string "properly recorded on it.\p"
	.string "In other words...\p"
	.string "You've climbed the first step on\n"
	.string "the stairs to the CHAMPIONSHIP!\p"
	.string "That's got to feel awesome!$"

RustboroCity_Gym_Text_GymStatue:
	.string "RUSTBORO CITY POKéMON GYM$"

RustboroCity_Gym_Text_GymStatueCertified:
	.string "RUSTBORO CITY POKéMON GYM\p"
	.string "ROXANNE'S CERTIFIED TRAINERS:\n"
	.string "{PLAYER}$"

