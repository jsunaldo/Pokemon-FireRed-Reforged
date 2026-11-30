EverGrandeCity_PokemonLeague_1F_MapScripts::
	.byte 0

EverGrandeCity_PokemonLeague_1F_EventScript_Nurse::
	lock
	faceplayer
	call EventScript_PkmnCenterNurse
	release
	end

EverGrandeCity_PokemonLeague_1F_EventScript_Clerk1::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart EverGrandeCity_PokemonLeague_1F_Mart_Items1
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
EverGrandeCity_PokemonLeague_1F_Mart_Items1::
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_TM30_SHADOW_BALL
	.2byte ITEM_TM23_IRON_TAIL
	.2byte ITEM_TM36_SLUDGE_BOMB
	.2byte ITEM_TM37_SANDSTORM
	.2byte ITEM_TM18_RAIN_DANCE
	.2byte ITEM_TM11_SUNNY_DAY
	.2byte ITEM_TM07_HAIL
	.2byte ITEM_TM21_FRUSTRATION
	.2byte ITEM_TM27_RETURN
	.2byte ITEM_BLACK_GLASSES
	.2byte ITEM_SPELL_TAG
	.2byte ITEM_NONE
	.2byte ITEM_NONE
	release
	end

EverGrandeCity_PokemonLeague_1F_EventScript_DoorGuard::
	msgbox Hoenn_Text_NpcStub, MSGBOX_NPC
	end

