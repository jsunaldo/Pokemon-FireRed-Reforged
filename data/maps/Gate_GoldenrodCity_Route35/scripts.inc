Gate_GoldenrodCity_Route35_MapScripts::
	.byte 0

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
Gate_GoldenrodCity_Route35_EventScript_Lady::
	lock
	faceplayer
	goto_if_unset FLAG_JOHTO_SUDOWOODO_GONE, Gate_GoldenrodCity_Route35_EventScript_Lady_Post
	msgbox Gate_GoldenrodCity_Route35_Text_Lady_Pre, MSGBOX_DEFAULT
	release
	end

Gate_GoldenrodCity_Route35_EventScript_Lady_Post::
	msgbox Gate_GoldenrodCity_Route35_Text_Lady, MSGBOX_DEFAULT
	release
	end

Gate_GoldenrodCity_Route35_Text_Lady:
	.string "A strange tree is blocking the road\n"
	.string "ahead on ROUTE 36.\p"
	.string "It wriggles around if you talk to\n"
	.string "it.$"

Gate_GoldenrodCity_Route35_Text_Lady_Pre:
	.string "That strange tree on ROUTE 36 is\n"
	.string "gone. It was a POKéMON!$"

Gate_GoldenrodCity_Route35_EventScript_Fisher::
	msgbox Gate_GoldenrodCity_Route35_Text_Fisher, MSGBOX_NPC
	end

Gate_GoldenrodCity_Route35_Text_Fisher:
	.string "I wonder how many kinds of POKéMON\n"
	.string "there are in the world.\p"
	.string "PROF.OAK says there are 151 in\n"
	.string "KANTO, but JOHTO has even more!$"
@ ---- v3-npc END ----
