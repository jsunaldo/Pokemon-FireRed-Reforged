Route123_BerryMastersHouse_MapScripts::
	.byte 0

Route123_BerryMastersHouse_EventScript_BerryMaster::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_ROUTE123_BERRYMASTERSHOUSE_BERRYMASTER, Route123_BerryMastersHouse_EventScript_BerryMaster_Done
	msgbox Route123_BerryMastersHouse_Text_BerryMasterIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_LUM_BERRY, 1
	goto_if_eq VAR_RESULT, FALSE, Route123_BerryMastersHouse_EventScript_BerryMaster_NoRoom
	giveitem ITEM_LUM_BERRY, 1
	setflag FLAG_HNPC_ROUTE123_BERRYMASTERSHOUSE_BERRYMASTER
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
	checkitemspace ITEM_SITRUS_BERRY, 1
	goto_if_eq VAR_RESULT, FALSE, Route123_BerryMastersHouse_EventScript_BerryMastersWife_NoRoom
	giveitem ITEM_SITRUS_BERRY, 1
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

Route123_BerryMastersHouse_Text_BerryMasterIntro:
	.string "You deserve a BERRY, as a TRAINER.\n"
	.string "Take this LUM BERRY with my thanks.$"

Route123_BerryMastersHouse_Text_BerryMasterDone:
	.string "Raise BERRIES with care and they\n"
	.string "will repay you well.$"

Route123_BerryMastersHouse_Text_BerryMasterNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

Route123_BerryMastersHouse_Text_BerryMastersWifeIntro:
	.string "I heard a good saying lately: “Joy\n"
	.string "never goes out of my life.” Take\l"
	.string "this SITRUS BERRY.$"

Route123_BerryMastersHouse_Text_BerryMastersWifeDone:
	.string "Joy never goes out of my life. I\n"
	.string "hope it never leaves yours either.$"

Route123_BerryMastersHouse_Text_BerryMastersWifeNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"
