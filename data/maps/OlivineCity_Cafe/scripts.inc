OlivineCity_Cafe_MapScripts::
	.byte 0

OlivineCity_Cafe_EventScript_Clerk::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart OlivineCity_Cafe_Items
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
OlivineCity_Cafe_Items::
	.2byte ITEM_LEFTOVERS
	.2byte ITEM_NONE
	release
	end
