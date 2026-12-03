Route123_BerryMastersHouse_MapScripts::
	.byte 0

Route123_BerryMastersHouse_EventScript_BerryMaster::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_ROUTE123_BERRYMASTERSHOUSE_BERRYMASTER, Route123_BerryMastersHouse_EventScript_BerryMaster_Done
	msgbox Route123_BerryMastersHouse_Text_YoureDeservingOfBerry_En, MSGBOX_DEFAULT
	@ Emerald: daily gift of two random berries from POMEG..NOMEL; no daily clock here, so one visit only.
	checkitemspace ITEM_POMEG_BERRY, 2
	goto_if_eq VAR_RESULT, FALSE, Route123_BerryMastersHouse_EventScript_BerryMaster_NoRoom
	random 10
	addvar VAR_RESULT, ITEM_POMEG_BERRY
	copyvar VAR_0x8008, VAR_RESULT
	giveitem VAR_0x8008
	msgbox Route123_BerryMastersHouse_Text_WhyBeStingyTakeAnother_En, MSGBOX_DEFAULT
	random 10
	addvar VAR_RESULT, ITEM_POMEG_BERRY
	copyvar VAR_0x8008, VAR_RESULT
	giveitem VAR_0x8008
	setflag FLAG_HNPC_ROUTE123_BERRYMASTERSHOUSE_BERRYMASTER
	msgbox Route123_BerryMastersHouse_Text_VisitPrettyPetalFlowerShop_En, MSGBOX_DEFAULT
	release
	end

Route123_BerryMastersHouse_EventScript_BerryMaster_Done::
	msgbox Route123_BerryMastersHouse_Text_BerryMasterDone, MSGBOX_DEFAULT
	release
	end

Route123_BerryMastersHouse_EventScript_BerryMaster_NoRoom::
	msgbox Route123_BerryMastersHouse_Text_BerryMasterNoRoom, MSGBOX_DEFAULT
	release
	end

Route123_BerryMastersHouse_EventScript_BerryMastersWife::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_ROUTE123_BERRYMASTERSHOUSE_BERRYMASTERSWIFE, Route123_BerryMastersHouse_EventScript_BerryMastersWife_Done
	msgbox Route123_BerryMastersHouse_Text_BerryMastersWifeIntro, MSGBOX_DEFAULT
	@ Emerald: daily random berry from CHERI..SITRUS; no daily clock here, so one visit only.
	checkitemspace ITEM_CHERI_BERRY, 1
	goto_if_eq VAR_RESULT, FALSE, Route123_BerryMastersHouse_EventScript_BerryMastersWife_NoRoom
	random 10
	addvar VAR_RESULT, ITEM_CHERI_BERRY
	copyvar VAR_0x8008, VAR_RESULT
	giveitem VAR_0x8008
	setflag FLAG_HNPC_ROUTE123_BERRYMASTERSHOUSE_BERRYMASTERSWIFE
	release
	end

Route123_BerryMastersHouse_EventScript_BerryMastersWife_Done::
	msgbox Route123_BerryMastersHouse_Text_BerryMastersWifeDone, MSGBOX_DEFAULT
	release
	end

Route123_BerryMastersHouse_EventScript_BerryMastersWife_NoRoom::
	msgbox Route123_BerryMastersHouse_Text_BerryMastersWifeNoRoom, MSGBOX_DEFAULT
	release
	end

Route123_BerryMastersHouse_Text_YoureDeservingOfBerry_En:
	.string "You may call me the BERRY MASTER.\p"
	.string "I dream of filling the world with\n"
	.string "beautiful flowers, so I raise\l"
	.string "BERRIES and hand them out to\l"
	.string "everyone.\p"
	.string "You're deserving of one!$"

Route123_BerryMastersHouse_Text_WhyBeStingyTakeAnother_En:
	.string "Why be stingy?\n"
	.string "Take another!$"

Route123_BerryMastersHouse_Text_VisitPrettyPetalFlowerShop_En:
	.string "Be sure to visit the PRETTY PETAL\n"
	.string "flower shop near RUSTBORO.\p"
	.string "Let flowers fill the world!$"

Route123_BerryMastersHouse_Text_BerryMasterDone:
	.string "I've no more BERRIES to hand out.\p"
	.string "Let flowers fill the world!$"

Route123_BerryMastersHouse_Text_BerryMasterNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

Route123_BerryMastersHouse_Text_BerryMastersWifeIntro:
	.string "The way my husband grows BERRIES,\n"
	.string "oh, he's the best in the world.\p"
	.string "He makes me proud, that he does.\p"
	.string "I heard a good saying lately: “Joy\n"
	.string "never goes out of my life.”\p"
	.string "I want you to have this.$"

Route123_BerryMastersHouse_Text_BerryMastersWifeDone:
	.string "Joy never goes out of my life. I\n"
	.string "hope it never leaves yours either.$"

Route123_BerryMastersHouse_Text_BerryMastersWifeNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"
