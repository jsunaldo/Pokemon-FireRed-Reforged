FallarborTown_Mart_MapScripts::
	.byte 0

FallarborTown_Mart_EventScript_Clerk0::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart FallarborTown_Mart_Mart_Items0
	msgbox Text_PleaseComeAgain
	release
	end

	.align 2
FallarborTown_Mart_Mart_Items0::
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ETHER
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_REVIVE
	.2byte ITEM_DRAGON_FANG
	.2byte ITEM_NONE
	release
	end

FallarborTown_Mart_EventScript_Woman::
	msgbox FallarborTown_Mart_Text_DecidingSkittyEvolve, MSGBOX_NPC
	end

FallarborTown_Mart_EventScript_PokefanM::
	msgbox FallarborTown_Mart_Text_SellNuggetIFound, MSGBOX_NPC
	end

FallarborTown_Mart_EventScript_NpcStub4::
	msgbox FallarborTown_Mart_Text_NpcStub4, MSGBOX_NPC
	end

FallarborTown_Mart_Text_DecidingSkittyEvolve:
	.string "I'm having a hard time deciding if\n"
	.string "I should make my SKITTY evolve or\l"
	.string "not.\p"
	.string "I only have to use this MOON STONE,\n"
	.string "but it's so hard to decide…\p"
	.string "If I make it evolve, it will become\n"
	.string "much stronger.\p"
	.string "But it will look so different, too.$"

FallarborTown_Mart_Text_SellNuggetIFound:
	.string "This NUGGET I found here… I\n"
	.string "suppose I'll have to sell it,\l"
	.string "seeing as how it has no other use.$"

FallarborTown_Mart_Text_NpcStub4:
	.string "I came to FALLARBOR to learn from\n"
	.string "the old trainers.\p"
	.string "A move only sticks after a hundred\n"
	.string "tries.$"
