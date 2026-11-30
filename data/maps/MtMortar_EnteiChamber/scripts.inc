MtMortar_EnteiChamber_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, BeastStory_Entei_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, BeastStory_Entei_OnResume
	.byte 0

@ Hidden until the Burned Tower release (FLAG_BEASTS_RELEASED); static Lv 40 battle in data/scripts/johto_beast_story.inc.
MtMortar_EnteiChamber_EventScript_Entei::
	goto BeastStory_Entei
	end

MtMortar_EnteiChamber_EventScript_ItemCharcoal::
	finditem ITEM_CHARCOAL
	end
