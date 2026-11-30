@ v3: Ho-Oh (formerly on the Crown Isles) returns to its Johto home (Bell Tower) in a later job.
@ Postgame: MAXIE & ARCHIE wait at the summit for a Lv 100 double battle,
@ rematchable every visit (trainerbattle_no_intro ignores the trainer flag).
NavelRock_Summit_MapScripts::
	.byte 0

NavelRock_Summit_EventScript_MaxieArchie::
	lock
	faceplayer
	msgbox NavelRock_Summit_Text_Intro
	special HasEnoughMonsForDoubleBattle
	goto_if_ne VAR_RESULT, PLAYER_HAS_TWO_USABLE_MONS, NavelRock_Summit_EventScript_NotEnoughMons
	msgbox NavelRock_Summit_Text_Ready, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, NavelRock_Summit_EventScript_Declined
	msgbox NavelRock_Summit_Text_Go
	trainerbattle_no_intro TRAINER_NAVEL_MAXIE_ARCHIE, NavelRock_Summit_Text_Defeat
	msgbox NavelRock_Summit_Text_PostBattle
	release
	end

NavelRock_Summit_EventScript_NotEnoughMons::
	msgbox NavelRock_Summit_Text_NotEnoughMons
	release
	end

NavelRock_Summit_EventScript_Declined::
	msgbox NavelRock_Summit_Text_Declined
	release
	end
