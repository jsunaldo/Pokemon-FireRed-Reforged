@ v3 Johto cast (branch v3-johto-cast): optional post-arrival battles with Gold (Tin Tower 8F), Silver (Dragon's Den
@ Cavern, at the west end of the shrine bridge) and Prof. Elm (New Bark Town lab). Rematch-style: the ace sits at the level cap (JohtoCastScaleLevel).
@ A win sets a cooldown flag; each map's OnTransition clears it, so leaving and coming back re-opens the battle.
@ Elm gives no starter.

@ ---------------------------------------------------------------- Gold, Tin Tower 8F (corridor to the roof warp)
@ Gold stands in the 1-tile corridor in front of the roof warp. A win hides him (FLAG_CAST_GOLD_COOLDOWN is also his
@ hide flag) so the corridor opens; entering 8F from below shows him again. Arriving from the roof (player in the
@ pocket west of the corridor, x < 7) keeps him hidden so nobody is walled in.
TinTower_8F_OnTransition::
	getplayerxy VAR_0x8004, VAR_0x8005
	goto_if_lt VAR_0x8004, 7, TinTower_8F_GoldStayHidden
	clearflag FLAG_CAST_GOLD_COOLDOWN
	end

TinTower_8F_GoldStayHidden::
	setflag FLAG_CAST_GOLD_COOLDOWN
	end

TinTower_8F_EventScript_Gold::
	lock
	faceplayer
	goto_if_set FLAG_CAST_GOLD_MET, TinTower_8F_EventScript_GoldAgain
	msgbox TinTower_8F_Text_GoldIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TinTower_8F_EventScript_GoldDecline
	goto TinTower_8F_EventScript_GoldBattle

TinTower_8F_EventScript_GoldAgain::
	msgbox TinTower_8F_Text_GoldAgain, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TinTower_8F_EventScript_GoldDecline
TinTower_8F_EventScript_GoldBattle::
	trainerbattle_no_intro TRAINER_CAST_GOLD, TinTower_8F_Text_GoldDefeat
	setflag FLAG_CAST_GOLD_MET
	msgbox TinTower_8F_Text_GoldAfter, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_CAST_GOLD_COOLDOWN
	removeobject LOCALID_CAST_GOLD
	release
	end

TinTower_8F_EventScript_GoldDecline::
	msgbox TinTower_8F_Text_GoldDecline, MSGBOX_DEFAULT
	release
	end

TinTower_8F_Text_GoldIntro:
	.string "I'm GOLD, from NEW BARK TOWN.\p"
	.string "HO-OH's roof is just up those\n"
	.string "stairs. I can feel it up there.\p"
	.string "And you're the CHAMPION of KANTO!\n"
	.string "I've heard all about you.\p"
	.string "Before you climb to the roof, show\n"
	.string "me what you've got. My team has all\l"
	.string "three of PROF. ELM's starters.\p"
	.string "Ready?$"

TinTower_8F_Text_GoldAgain:
	.string "GOLD: Hey, CHAMPION!\n"
	.string "Back for another round before\l"
	.string "the roof?$"

TinTower_8F_Text_GoldDefeat:
	.string "Whoa! You really are the CHAMP!$"

TinTower_8F_Text_GoldAfter:
	.string "GOLD: That was awesome!\p"
	.string "My team still has plenty to learn.\n"
	.string "Go on up. HO-OH is waiting.\p"
	.string "I'll be back on this floor next\n"
	.string "time you climb.$"

TinTower_8F_Text_GoldDecline:
	.string "GOLD: No problem. Whenever you're\n"
	.string "ready, CHAMPION.$"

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
	turnobject LOCALID_CAST_SILVER, DIR_SOUTH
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
	goto_if_set FLAG_CAST_ELM_COOLDOWN, NewBarkTown_Lab_EventScript_ElmCooldown
	goto_if_set FLAG_CAST_ELM_MET, NewBarkTown_Lab_EventScript_ElmAgain
	msgbox NewBarkTown_Lab_Text_ElmIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, NewBarkTown_Lab_EventScript_ElmDecline
	goto NewBarkTown_Lab_EventScript_ElmBattle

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
