MtMortar_EnteiChamber_MapScripts::
	.byte 0

@ TODO(beasts job): Entei battle + release flag. flag "0" in map.json = always visible until then.
MtMortar_EnteiChamber_EventScript_Entei::
	end

MtMortar_EnteiChamber_EventScript_ItemCharcoal::
	finditem ITEM_CHARCOAL
	end

MtMortar_EnteiChamber_EventScript_ItemFireStone::
	finditem ITEM_FIRE_STONE
	end

MtMortar_EnteiChamber_EventScript_BlackBeltTakeshi::
	trainerbattle_single TRAINER_BLACK_BELT_TAKESHI, MtMortar_EnteiChamber_Text_TakeshiSeen, MtMortar_EnteiChamber_Text_TakeshiBeaten
	msgbox MtMortar_EnteiChamber_Text_TakeshiAfter, MSGBOX_AUTOCLOSE
	end

MtMortar_EnteiChamber_EventScript_HikerDale::
	trainerbattle_single TRAINER_HIKER_DALE, MtMortar_EnteiChamber_Text_DaleSeen, MtMortar_EnteiChamber_Text_DaleBeaten
	msgbox MtMortar_EnteiChamber_Text_DaleAfter, MSGBOX_AUTOCLOSE
	end
