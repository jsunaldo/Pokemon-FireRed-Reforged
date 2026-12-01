LilycoveCity_DepartmentStore_4F_MapScripts::
	.byte 0

LilycoveCity_DepartmentStore_4F_EventScript_Gentleman::
	msgbox LilycoveCity_DepartmentStore_4F_Text_AttackOrDefenseTM, MSGBOX_NPC
	end

LilycoveCity_DepartmentStore_4F_EventScript_Woman::
	msgbox LilycoveCity_DepartmentStore_4F_Text_FiftyDifferentTMs, MSGBOX_NPC
	end

LilycoveCity_DepartmentStore_4F_EventScript_Youngster::
	msgbox LilycoveCity_DepartmentStore_4F_Text_PokemonOnlyHaveFourMoves, MSGBOX_NPC
	end

LilycoveCity_DepartmentStore_4F_EventScript_ClerkLeft::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart LilycoveCity_DepartmentStore_4F_EventScript_ClerkLeftItems
	msgbox Text_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end
	.align 2
LilycoveCity_DepartmentStore_4F_EventScript_ClerkLeftItems:
	.2byte ITEM_TM38
	.2byte ITEM_TM25
	.2byte ITEM_TM14
	.2byte ITEM_TM22
	.2byte ITEM_TM15
	.2byte ITEM_TM44
	.2byte ITEM_TM48
	.2byte ITEM_TM45
	.2byte ITEM_TM49
	.2byte ITEM_TM05
	.2byte ITEM_NONE

LilycoveCity_DepartmentStore_4F_EventScript_ClerkRight::
	goto_if_questlog EventScript_ReleaseEnd
	lock
	faceplayer
	message Text_MayIHelpYou
	waitmessage
	pokemart LilycoveCity_DepartmentStore_4F_EventScript_ClerkRightItems
	msgbox Text_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end
	.align 2
LilycoveCity_DepartmentStore_4F_EventScript_ClerkRightItems:
	.2byte ITEM_TM17
	.2byte ITEM_TM20
	.2byte ITEM_TM33
	.2byte ITEM_TM16
	.2byte ITEM_NONE

LilycoveCity_DepartmentStore_4F_Text_AttackOrDefenseTM:
	.string "Hmm…\p"
	.string "An attacking move…\n"
	.string "Or a defensive move…\p"
	.string "It's no easy matter to decide which\n"
	.string "TM moves should be taught to\l"
	.string "POKéMON…$"

LilycoveCity_DepartmentStore_4F_Text_FiftyDifferentTMs:
	.string "There are so many different kinds of\n"
	.string "TM moves.\p"
	.string "A catalog I read said there are\n"
	.string "fifty different kinds.$"

LilycoveCity_DepartmentStore_4F_Text_PokemonOnlyHaveFourMoves:
	.string "I'd like to get all the different\n"
	.string "TMs, but a POKéMON learns only four\l"
	.string "moves.$"

