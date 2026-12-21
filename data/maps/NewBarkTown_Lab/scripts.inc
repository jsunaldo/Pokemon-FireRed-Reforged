NewBarkTown_Lab_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, NewBarkTown_Lab_OnTransition
	.byte 0

NewBarkTown_Lab_EventScript_HealingMachine::
	lockall
	msgbox NewBarkTown_Lab_Text_HealingMachineAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, NewBarkTown_Lab_EventScript_HealingMachineEnd
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox NewBarkTown_Lab_Text_HealingMachineDone, MSGBOX_DEFAULT

NewBarkTown_Lab_EventScript_HealingMachineEnd::
	releaseall
	end

NewBarkTown_Lab_Text_HealingMachineAsk:
	.string "It's ELM's healing machine.\p"
	.string "Rest your POKéMON?$"

NewBarkTown_Lab_Text_HealingMachineDone:
	.string "Your POKéMON are fighting fit!$"

NewBarkTown_Lab_EventScript_SidePC::
	msgbox NewBarkTown_Lab_Text_SidePC, MSGBOX_SIGN
	end

NewBarkTown_Lab_Text_SidePC:
	.string "Research notes on POKéMON eggs\n"
	.string "fill the screen.$"

NewBarkTown_Lab_EventScript_Machine::
	msgbox NewBarkTown_Lab_Text_Machine, MSGBOX_SIGN
	end

NewBarkTown_Lab_Text_Machine:
	.string "One of ELM's research machines.\n"
	.string "It's humming quietly.$"
