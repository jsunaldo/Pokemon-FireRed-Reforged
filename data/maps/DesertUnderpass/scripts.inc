.set LOCALID_FOSSIL, 1

DesertUnderpass_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, DesertUnderpass_OnTransition
	.byte 0

@ The fossil the MIRAGE TOWER did not give you waits here (hidden until one was taken there).
DesertUnderpass_OnTransition:
	goto_if_set FLAG_JFOSSIL_UNDERPASS_TAKEN, DesertUnderpass_EventScript_HideFossil
	goto_if_set FLAG_JFOSSIL_CHOSE_ROOT, DesertUnderpass_EventScript_ShowFossil
	goto_if_set FLAG_JFOSSIL_CHOSE_CLAW, DesertUnderpass_EventScript_ShowFossil
DesertUnderpass_EventScript_HideFossil::
	setflag FLAG_HIDE_JFOSSIL_UNDERPASS
	end

DesertUnderpass_EventScript_ShowFossil::
	clearflag FLAG_HIDE_JFOSSIL_UNDERPASS
	end

DesertUnderpass_EventScript_Fossil::
	lock
	faceplayer
	goto_if_set FLAG_JFOSSIL_CHOSE_ROOT, DesertUnderpass_EventScript_GiveClawFossil
	goto_if_set FLAG_JFOSSIL_CHOSE_CLAW, DesertUnderpass_EventScript_GiveRootFossil
	release
	end

DesertUnderpass_EventScript_GiveClawFossil::
	giveitem ITEM_CLAW_FOSSIL
	goto_if_eq VAR_RESULT, FALSE, EventScript_BagIsFull
	goto DesertUnderpass_EventScript_FossilTaken
	end

DesertUnderpass_EventScript_GiveRootFossil::
	giveitem ITEM_ROOT_FOSSIL
	goto_if_eq VAR_RESULT, FALSE, EventScript_BagIsFull
	goto DesertUnderpass_EventScript_FossilTaken
	end

DesertUnderpass_EventScript_FossilTaken::
	setflag FLAG_JFOSSIL_UNDERPASS_TAKEN
	setflag FLAG_HIDE_JFOSSIL_UNDERPASS
	removeobject LOCALID_FOSSIL
	release
	end
