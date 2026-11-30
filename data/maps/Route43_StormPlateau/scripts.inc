Route43_StormPlateau_MapScripts::
	.byte 0

@ TODO (later job): Raikou battle + FLAG_HIDE_* release flag. The object's flag is 0 for now.
Route43_StormPlateau_EventScript_Raikou::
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
