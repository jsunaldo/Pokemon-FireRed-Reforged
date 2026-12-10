@ The room is empty except for the SAFARI PASS item ball. Baoba (JohtoSafariGate_Lobby) says it is here (FLAG_SAFARI_PASS_HIDDEN).
@ The ball's object flag hides it when SET: it starts hidden, OnTransition shows it once Baoba has spoken, and the pickup
@ (finditem) sets the flag again. The checkitem guard keeps a collected pass from ever reappearing.

EmbeddedTower_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, EmbeddedTower_OnTransition
	.byte 0

EmbeddedTower_OnTransition::
	checkitem ITEM_SAFARI_PASS
	goto_if_eq VAR_RESULT, TRUE, EmbeddedTower_EventScript_HideBall
	goto_if_unset FLAG_SAFARI_PASS_HIDDEN, EmbeddedTower_EventScript_HideBall
	clearflag FLAG_HIDE_SAFARI_PASS_BALL
	end

EmbeddedTower_EventScript_HideBall::
	setflag FLAG_HIDE_SAFARI_PASS_BALL
	end

EmbeddedTower_EventScript_ItemSafariPass::
	finditem ITEM_SAFARI_PASS
	end
