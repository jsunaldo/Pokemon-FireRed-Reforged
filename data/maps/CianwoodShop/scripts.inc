CianwoodShop_MapScripts::
	.byte 0

CianwoodShop_EventScript_Clerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart CianwoodShop_Items
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
CianwoodShop_Items::
	.2byte ITEM_BERRY_JUICE
	.2byte ITEM_ETHER
	.2byte ITEM_ENERGY_POWDER
	.2byte ITEM_ENERGY_ROOT
	.2byte ITEM_HEAL_POWDER
	.2byte ITEM_REVIVAL_HERB
	.2byte ITEM_WATER_STONE
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_SUN_STONE
	.2byte ITEM_MOON_STONE
	.2byte ITEM_LEFTOVERS
	.2byte ITEM_NONE
	release
	end
