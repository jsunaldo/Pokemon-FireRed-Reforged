@ v3 Johto cast (branch v3-johto-cast): optional post-arrival battles with Gold (Azalea Town), Silver (Dragon's Den
@ Cavern, at the west end of the shrine bridge) and Prof. Elm (New Bark Town lab). Rematch-style: the ace sits at the level cap (JohtoCastScaleLevel).
@ A win sets a cooldown flag; each map's OnTransition clears it, so leaving and coming back re-opens the battle.
@ Elm gives no starter.

@ ---------------------------------------------------------------- Gold, Azalea Town (by the Slowpoke Well)
AzaleaTown_OnTransition::
	clearflag FLAG_CAST_GOLD_COOLDOWN
	end

AzaleaTown_EventScript_Gold::
	lock
	faceplayer
	goto_if_set FLAG_CAST_GOLD_COOLDOWN, AzaleaTown_EventScript_GoldCooldown
	goto_if_set FLAG_CAST_GOLD_MET, AzaleaTown_EventScript_GoldAgain
	goto_if_defeated TRAINER_ROCKET2_WELL_LEADER, AzaleaTown_EventScript_GoldIntroCleared
	goto_if_set FLAG_DEFEATED_ROCKETS_IN_WAREHOUSE, AzaleaTown_EventScript_GoldIntroLate
	msgbox AzaleaTown_Text_GoldIntro, MSGBOX_YESNO
AzaleaTown_EventScript_GoldIntroAsk::
	goto_if_eq VAR_RESULT, NO, AzaleaTown_EventScript_GoldDecline
	goto AzaleaTown_EventScript_GoldBattle

AzaleaTown_EventScript_GoldIntroCleared::
	msgbox AzaleaTown_Text_GoldIntroCleared, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, AzaleaTown_EventScript_GoldDecline
	goto AzaleaTown_EventScript_GoldBattle

AzaleaTown_EventScript_GoldIntroLate::
	msgbox AzaleaTown_Text_GoldIntroLate, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, AzaleaTown_EventScript_GoldDecline
	goto AzaleaTown_EventScript_GoldBattle

AzaleaTown_EventScript_GoldAgain::
	msgbox AzaleaTown_Text_GoldAgain, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, AzaleaTown_EventScript_GoldDecline
AzaleaTown_EventScript_GoldBattle::
	trainerbattle_no_intro TRAINER_CAST_GOLD, AzaleaTown_Text_GoldDefeat
	setflag FLAG_CAST_GOLD_MET
	setflag FLAG_CAST_GOLD_COOLDOWN
	msgbox AzaleaTown_Text_GoldAfter, MSGBOX_DEFAULT
	goto AzaleaTown_EventScript_GoldEnd

AzaleaTown_EventScript_GoldDecline::
	msgbox AzaleaTown_Text_GoldDecline, MSGBOX_DEFAULT
	goto AzaleaTown_EventScript_GoldEnd

AzaleaTown_EventScript_GoldCooldown::
	msgbox AzaleaTown_Text_GoldCooldown, MSGBOX_DEFAULT
AzaleaTown_EventScript_GoldEnd::
	turnobject LOCALID_CAST_GOLD, DIR_WEST
	release
	end

AzaleaTown_Text_GoldIntro:
	.string "I'm GOLD, from NEW BARK TOWN.\p"
	.string "I chased TEAM ROCKET out of the\n"
	.string "SLOWPOKE WELL. They were chopping\l"
	.string "off SLOWPOKE TAILs. Can you\l"
	.string "believe it?\p"
	.string "And you're the CHAMPION of KANTO!\n"
	.string "I've been dying to battle you.\p"
	.string "All three starters PROF. ELM gives\n"
	.string "out are with me. Ready?$"

AzaleaTown_Text_GoldIntroCleared:
	.string "I'm GOLD, from NEW BARK TOWN.\p"
	.string "I chased TEAM ROCKET out of the\n"
	.string "SLOWPOKE WELL once. I hear the last\l"
	.string "of them are gone from there now!\p"
	.string "And you're the CHAMPION of KANTO!\n"
	.string "I've been dying to battle you.\p"
	.string "All three starters PROF. ELM gives\n"
	.string "out are with me. Ready?$"

AzaleaTown_Text_GoldIntroLate:
	.string "I'm GOLD, from NEW BARK TOWN.\p"
	.string "I chased TEAM ROCKET out of the\n"
	.string "SLOWPOKE WELL once, but some of\l"
	.string "them have crept back down there!\p"
	.string "And you're the CHAMPION of KANTO!\n"
	.string "I've been dying to battle you.\p"
	.string "All three starters PROF. ELM gives\n"
	.string "out are with me. Ready?$"

AzaleaTown_Text_GoldAgain:
	.string "GOLD: Hey, CHAMPION!\n"
	.string "My team's rested up. Ready for\l"
	.string "another round?$"

AzaleaTown_Text_GoldDefeat:
	.string "Whoa! You really are the CHAMP!$"

AzaleaTown_Text_GoldAfter:
	.string "GOLD: That was awesome!\p"
	.string "My team still has plenty to learn.\n"
	.string "Come find me after you've been\l"
	.string "around JOHTO a while. I'll be\l"
	.string "ready.$"

AzaleaTown_Text_GoldDecline:
	.string "GOLD: No problem. I'll be here\n"
	.string "by the WELL whenever you want to\l"
	.string "battle.$"

AzaleaTown_Text_GoldCooldown:
	.string "GOLD: My POKéMON need a breather\n"
	.string "after that one!\p"
	.string "Take a lap around town and come\n"
	.string "back for another battle.$"

@ ---------------------------------------------------------------- Silver, Dragon's Den Cavern (west end of the shrine bridge)
DragonsDen_Cavern_OnTransition::
	clearflag FLAG_CAST_SILVER_COOLDOWN
	end

DragonsDen_Cavern_EventScript_Silver::
	lock
	faceplayer
	goto_if_set FLAG_CAST_SILVER_COOLDOWN, DragonsDen_Cavern_EventScript_SilverCooldown
	goto_if_set FLAG_CAST_SILVER_MET, DragonsDen_Cavern_EventScript_SilverAgain
	msgbox DragonsDen_Cavern_Text_SilverIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, DragonsDen_Cavern_EventScript_SilverDecline
	goto DragonsDen_Cavern_EventScript_SilverBattle

DragonsDen_Cavern_EventScript_SilverAgain::
	msgbox DragonsDen_Cavern_Text_SilverAgain, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, DragonsDen_Cavern_EventScript_SilverDecline
DragonsDen_Cavern_EventScript_SilverBattle::
	trainerbattle_no_intro TRAINER_CAST_SILVER, DragonsDen_Cavern_Text_SilverDefeat
	setflag FLAG_CAST_SILVER_MET
	setflag FLAG_CAST_SILVER_COOLDOWN
	msgbox DragonsDen_Cavern_Text_SilverAfter, MSGBOX_DEFAULT
	goto DragonsDen_Cavern_EventScript_SilverEnd

DragonsDen_Cavern_EventScript_SilverDecline::
	msgbox DragonsDen_Cavern_Text_SilverDecline, MSGBOX_DEFAULT
	goto DragonsDen_Cavern_EventScript_SilverEnd

DragonsDen_Cavern_EventScript_SilverCooldown::
	msgbox DragonsDen_Cavern_Text_SilverCooldown, MSGBOX_DEFAULT
DragonsDen_Cavern_EventScript_SilverEnd::
	turnobject LOCALID_CAST_SILVER, DIR_EAST
	release
	end

DragonsDen_Cavern_Text_SilverIntro:
	.string "Hmph. {PLAYER}. The CHAMPION of\n"
	.string "KANTO.\p"
	.string "Your name's all over this region.\n"
	.string "Everyone's thrilled to have you.\p"
	.string "I don't ask for what I want. I\n"
	.string "take it, and I make it stronger\l"
	.string "than its old owner ever could.\p"
	.string "So show me what a CHAMPION's\n"
	.string "worth. Battle me. Now.$"

DragonsDen_Cavern_Text_SilverAgain:
	.string "SILVER: You again, CHAMPION?\p"
	.string "Fine. My team's been training.\n"
	.string "Let's go.$"

DragonsDen_Cavern_Text_SilverDefeat:
	.string "Tch. Strong.$"

DragonsDen_Cavern_Text_SilverAfter:
	.string "SILVER: Fine. You've earned that\n"
	.string "title. Don't expect me to say it\l"
	.string "twice.\p"
	.string "I'll be the one at the top next\n"
	.string "time. Remember the name.\l"
	.string "SILVER.$"

DragonsDen_Cavern_Text_SilverDecline:
	.string "SILVER: Scared? Figures.\n"
	.string "I'm not going anywhere.$"

DragonsDen_Cavern_Text_SilverCooldown:
	.string "SILVER: Get lost. My team needs\n"
	.string "rest, and I don't feel like\l"
	.string "looking at you.\p"
	.string "Come back when you leave this cave\n"
	.string "and return.$"

@ ---------------------------------------------------------------- Prof. Elm, New Bark Town lab
NewBarkTown_Lab_OnTransition::
	clearflag FLAG_CAST_ELM_COOLDOWN
	end

NewBarkTown_Lab_EventScript_Elm::
	lock
	faceplayer
	call NewBarkTown_Lab_EventScript_ElmPaddle
	goto_if_set FLAG_CAST_ELM_COOLDOWN, NewBarkTown_Lab_EventScript_ElmCooldown
	goto_if_set FLAG_CAST_ELM_MET, NewBarkTown_Lab_EventScript_ElmAgain
	msgbox NewBarkTown_Lab_Text_ElmIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, NewBarkTown_Lab_EventScript_ElmDecline
	goto NewBarkTown_Lab_EventScript_ElmBattle

@ First visit: ELM hands over the WHIRL PADDLE (once; old saves that got it from Lance already have the flag or the item).
NewBarkTown_Lab_EventScript_ElmPaddle::
	goto_if_set FLAG_GOT_WHIRL_PADDLE, NewBarkTown_Lab_EventScript_ElmPaddleDone
	checkitem ITEM_WHIRL_PADDLE
	goto_if_eq VAR_RESULT, TRUE, NewBarkTown_Lab_EventScript_ElmPaddleHave
	msgbox NewBarkTown_Lab_Text_ElmPaddle, MSGBOX_DEFAULT
	giveitem ITEM_WHIRL_PADDLE
	goto_if_eq VAR_RESULT, FALSE, NewBarkTown_Lab_EventScript_ElmPaddleDone
	setflag FLAG_GOT_WHIRL_PADDLE
	msgbox NewBarkTown_Lab_Text_ElmPaddleAfter, MSGBOX_DEFAULT
	return

NewBarkTown_Lab_EventScript_ElmPaddleHave::
	setflag FLAG_GOT_WHIRL_PADDLE
NewBarkTown_Lab_EventScript_ElmPaddleDone::
	return

NewBarkTown_Lab_EventScript_ElmAgain::
	msgbox NewBarkTown_Lab_Text_ElmAgain, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, NewBarkTown_Lab_EventScript_ElmDecline
NewBarkTown_Lab_EventScript_ElmBattle::
	trainerbattle_no_intro TRAINER_CAST_ELM, NewBarkTown_Lab_Text_ElmDefeat
	setflag FLAG_CAST_ELM_MET
	setflag FLAG_CAST_ELM_COOLDOWN
	msgbox NewBarkTown_Lab_Text_ElmAfter, MSGBOX_DEFAULT
	goto NewBarkTown_Lab_EventScript_ElmEnd

NewBarkTown_Lab_EventScript_ElmDecline::
	msgbox NewBarkTown_Lab_Text_ElmDecline, MSGBOX_DEFAULT
	goto NewBarkTown_Lab_EventScript_ElmEnd

NewBarkTown_Lab_EventScript_ElmCooldown::
	msgbox NewBarkTown_Lab_Text_ElmCooldown, MSGBOX_DEFAULT
NewBarkTown_Lab_EventScript_ElmEnd::
	turnobject LOCALID_CAST_ELM, DIR_SOUTH
	release
	end

NewBarkTown_Lab_Text_ElmPaddle:
	.string "ELM: {PLAYER}, one moment first!\p"
	.string "I study how POKéMON live in rough\n"
	.string "water, so I had a WHIRL PADDLE\l"
	.string "made for the whirlpools near the\l"
	.string "WHIRL ISLANDS.\p"
	.string "I'm far too busy to use it. Please,\n"
	.string "take it.$"

NewBarkTown_Lab_Text_ElmPaddleAfter:
	.string "ELM: With it you can ride across\n"
	.string "any whirlpool. Now, about\l"
	.string "something else...$"

NewBarkTown_Lab_Text_ElmIntro:
	.string "ELM: Ah, {PLAYER}! I heard you're\n"
	.string "the CHAMPION of KANTO. What an\l"
	.string "honor to have you in my lab!\p"
	.string "I'm sorry, I have no POKéMON to\n"
	.string "give you. A CHAMPION has a team\l"
	.string "far stronger than any starter.\p"
	.string "But my research on evolution could\n"
	.string "use a real test. Would you\l"
	.string "battle me?$"

NewBarkTown_Lab_Text_ElmAgain:
	.string "ELM: Welcome back, {PLAYER}!\p"
	.string "I've made new notes on my team.\n"
	.string "Care for another battle?$"

NewBarkTown_Lab_Text_ElmDefeat:
	.string "Incredible! My research can't keep\n"
	.string "up with a CHAMPION!$"

NewBarkTown_Lab_Text_ElmAfter:
	.string "ELM: Remarkable. Every move you\n"
	.string "made taught me something.\p"
	.string "Thank you, {PLAYER}. I'll note it\n"
	.string "all down. Come back any time.$"

NewBarkTown_Lab_Text_ElmDecline:
	.string "ELM: Of course. My door is always\n"
	.string "open to the KANTO CHAMPION.$"

NewBarkTown_Lab_Text_ElmCooldown:
	.string "ELM: Let me update my notes and\n"
	.string "heal my team first.\p"
	.string "Step outside and come back in, and\n"
	.string "we'll battle again.$"
