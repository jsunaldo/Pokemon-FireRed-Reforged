@ v3 Johto cast (branch v3-johto-cast): optional post-arrival battles with Gold (New Bark Town, then Mt. Silver Pokemon Center), Silver (Dragon's Den
@ Cavern, at the west end of the shrine bridge) and Prof. Elm (New Bark Town lab). Rematch-style: the ace sits at the level cap (JohtoCastScaleLevel).
@ A win sets a cooldown flag; each map's OnTransition clears it, so leaving and coming back re-opens the battle.
@ Elm gives no starter.

@ ---------------------------------------------------------------- Gold: New Bark Town (first battle), then Mt. Silver Pokemon Center (any-time rematch)
@ First meeting: outside his house in New Bark. Win -> FLAG_CAST_GOLD_MET (also the object's hide flag in New Bark, so old saves that
@ already beat him in Azalea find him gone from New Bark) and he walks off to train. From then on he stands in the Mt. Silver
@ Pokemon Center (hidden until MET, see MtSilver_PokemonCenter_OnTransition) and can be fought as often as you like.

NewBarkTown_EventScript_Gold::
	lock
	faceplayer
	msgbox NewBarkTown_Text_GoldIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, NewBarkTown_EventScript_GoldDecline
	trainerbattle_no_intro TRAINER_CAST_GOLD, NewBarkTown_Text_GoldDefeat
	setflag FLAG_CAST_GOLD_MET
	msgbox NewBarkTown_Text_GoldAfter, MSGBOX_DEFAULT
	closemessage
	goto_if_eq VAR_FACING, DIR_WEST, NewBarkTown_EventScript_GoldLeaveAround
	applymovement LOCALID_CAST_GOLD_NEW_BARK, NewBarkTown_Movement_GoldLeave
	waitmovement 0
	goto NewBarkTown_EventScript_GoldGone

@ the player stands east of him (facing west): go round below instead of bumping into them
NewBarkTown_EventScript_GoldLeaveAround::
	applymovement LOCALID_CAST_GOLD_NEW_BARK, NewBarkTown_Movement_GoldLeaveAround
	waitmovement 0
NewBarkTown_EventScript_GoldGone::
	removeobject LOCALID_CAST_GOLD_NEW_BARK
	release
	end

NewBarkTown_EventScript_GoldDecline::
	msgbox NewBarkTown_Text_GoldDecline, MSGBOX_DEFAULT
	turnobject LOCALID_CAST_GOLD_NEW_BARK, DIR_WEST
	release
	end

NewBarkTown_Movement_GoldLeave:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	step_end

NewBarkTown_Movement_GoldLeaveAround:
	walk_down
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	step_end

MtSilver_PokemonCenter_OnTransition::
	setrespawn HEAL_LOCATION_JOHTO_MT_SILVER
	goto_if_set FLAG_CAST_GOLD_MET, MtSilver_PokemonCenter_EventScript_ShowGold
	setflag FLAG_CAST_GOLD_SILVER_HIDE
	end

MtSilver_PokemonCenter_EventScript_ShowGold::
	clearflag FLAG_CAST_GOLD_SILVER_HIDE
	end

MtSilver_PokemonCenter_EventScript_Gold::
	lock
	faceplayer
	goto_if_set FLAG_CAST_GOLD_SILVER_MET, MtSilver_PokemonCenter_EventScript_GoldAgain
	msgbox MtSilver_PokemonCenter_Text_GoldFirst, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MtSilver_PokemonCenter_EventScript_GoldDecline
	setflag FLAG_CAST_GOLD_SILVER_MET
	goto MtSilver_PokemonCenter_EventScript_GoldBattle

MtSilver_PokemonCenter_EventScript_GoldAgain::
	msgbox MtSilver_PokemonCenter_Text_GoldAgain, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MtSilver_PokemonCenter_EventScript_GoldDecline
MtSilver_PokemonCenter_EventScript_GoldBattle::
	cleartrainerflag TRAINER_CAST_GOLD
	trainerbattle_no_intro TRAINER_CAST_GOLD, MtSilver_PokemonCenter_Text_GoldDefeat
	msgbox MtSilver_PokemonCenter_Text_GoldAfter, MSGBOX_DEFAULT
	release
	end

MtSilver_PokemonCenter_EventScript_GoldDecline::
	msgbox MtSilver_PokemonCenter_Text_GoldDecline, MSGBOX_DEFAULT
	release
	end

NewBarkTown_Text_GoldIntro:
	.string "Hey! You're the trainer from\n"
	.string "KANTO, right? The CHAMPION?\p"
	.string "I'm GOLD. I grew up right here\n"
	.string "in NEW BARK.\p"
	.string "I've been hoping you'd come\n"
	.string "through. How about a battle?$"

NewBarkTown_Text_GoldDefeat:
	.string "Wow… so that's how a CHAMPION\n"
	.string "battles.$"

NewBarkTown_Text_GoldAfter:
	.string "GOLD: I thought I was ready.\n"
	.string "Not yet, I guess.\p"
	.string "I'm heading up to MT. SILVER\n"
	.string "to train.\p"
	.string "Come find me there. Next time,\n"
	.string "I'm winning!$"

NewBarkTown_Text_GoldDecline:
	.string "GOLD: No worries. I'll be around\n"
	.string "if you change your mind.$"

MtSilver_PokemonCenter_Text_GoldFirst:
	.string "GOLD: You came! The cold up here\n"
	.string "toughens you up fast.\p"
	.string "Ready for a rematch?$"

MtSilver_PokemonCenter_Text_GoldAgain:
	.string "GOLD: Back for more?\n"
	.string "My team's ready.$"

MtSilver_PokemonCenter_Text_GoldDefeat:
	.string "Still not enough… I'll keep\n"
	.string "climbing.$"

MtSilver_PokemonCenter_Text_GoldAfter:
	.string "GOLD: Thanks. Every loss gets me\n"
	.string "a little closer.$"

MtSilver_PokemonCenter_Text_GoldDecline:
	.string "GOLD: Sure. I'm not going\n"
	.string "anywhere.$"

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
