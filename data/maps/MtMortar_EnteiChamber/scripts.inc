MtMortar_EnteiChamber_MapScripts::
	.byte 0

@ TODO(beasts job): Entei battle + release flag. flag "0" in map.json = always visible until then.
MtMortar_EnteiChamber_EventScript_Entei::
	end

MtMortar_EnteiChamber_EventScript_ItemCharcoal::
	finditem ITEM_CHARCOAL
	end
