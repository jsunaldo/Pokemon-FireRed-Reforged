Route43_StormPlateau_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, BeastStory_Raikou_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, BeastStory_Raikou_OnResume
	.byte 0

@ Hidden until the Burned Tower release (FLAG_BEASTS_RELEASED); static Lv 40 battle in data/scripts/johto_beast_story.inc.
Route43_StormPlateau_EventScript_Raikou::
	goto BeastStory_Raikou
	end

Route43_StormPlateau_EventScript_ThunderStone::
	finditem ITEM_THUNDER_STONE
	end

Route43_StormPlateau_EventScript_Dwight::
	trainerbattle_single TRAINER_SP_HIKER_DWIGHT, Route43_StormPlateau_Text_DwightSeen, Route43_StormPlateau_Text_DwightBeaten
	msgbox Route43_StormPlateau_Text_DwightAfter, MSGBOX_AUTOCLOSE
	end

Route43_StormPlateau_EventScript_Wren::
	trainerbattle_single TRAINER_SP_BIRD_KEEPER_WREN, Route43_StormPlateau_Text_WrenSeen, Route43_StormPlateau_Text_WrenBeaten
	msgbox Route43_StormPlateau_Text_WrenAfter, MSGBOX_AUTOCLOSE
	end
