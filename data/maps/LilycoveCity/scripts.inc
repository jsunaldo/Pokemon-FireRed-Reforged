LilycoveCity_MapScripts::
	.byte 0

LilycoveCity_EventScript_Sailor2::
	msgbox LilycoveCity_Text_Sailor2, MSGBOX_NPC
	end

LilycoveCity_EventScript_Girl::
	msgbox LilycoveCity_Text_Girl, MSGBOX_NPC
	end

LilycoveCity_EventScript_Man3::
	msgbox LilycoveCity_Text_ContestHallInTown, MSGBOX_NPC
	end

LilycoveCity_EventScript_RichBoy::
	msgbox LilycoveCity_Text_ImFromKanto, MSGBOX_NPC
	end

LilycoveCity_EventScript_Man2::
	msgbox LilycoveCity_Text_ImArtDealer, MSGBOX_NPC
	end

LilycoveCity_EventScript_Woman2::
	msgbox LilycoveCity_Text_Woman2, MSGBOX_NPC
	end

LilycoveCity_EventScript_ExpertM1::
	msgbox LilycoveCity_Text_SeaRemainsForeverYoung, MSGBOX_SIGN
	end

LilycoveCity_EventScript_ExpertF::
	msgbox LilycoveCity_Text_SixtyYearsAgoHusbandProposed, MSGBOX_SIGN
	end

LilycoveCity_EventScript_ExpertM2::
	msgbox LilycoveCity_Text_ExpertM2, MSGBOX_NPC
	end

LilycoveCity_EventScript_Item10::
	finditem ITEM_MAX_REPEL
	end

LilycoveCity_EventScript_BerryGentleman::
	lock
	faceplayer
	goto_if_set FLAG_HNPC_LILYCOVECITY_BERRYGENTLEMAN, LilycoveCity_EventScript_BerryGentleman_Done
	msgbox LilycoveCity_Text_BerryGentlemanIntro, MSGBOX_DEFAULT
	checkitemspace ITEM_SITRUS_BERRY, 1
	goto_if_eq VAR_RESULT, FALSE, LilycoveCity_EventScript_BerryGentleman_NoRoom
	giveitem ITEM_SITRUS_BERRY, 1
	setflag FLAG_HNPC_LILYCOVECITY_BERRYGENTLEMAN
	release
	end

LilycoveCity_EventScript_BerryGentleman_Done::
	msgbox LilycoveCity_Text_BerryGentlemanDone, MSGBOX_DEFAULT
	release
	end

LilycoveCity_EventScript_BerryGentleman_NoRoom::
	msgbox LilycoveCity_Text_BerryGentlemanNoRoom, MSGBOX_DEFAULT
	release
	end

LilycoveCity_EventScript_SchoolKidM::
	msgbox LilycoveCity_Text_SchoolKidM, MSGBOX_NPC
	end

LilycoveCity_EventScript_Woman1::
	msgbox LilycoveCity_Text_Woman1, MSGBOX_NPC
	end

LilycoveCity_EventScript_Man1::
	msgbox LilycoveCity_Text_Man1, MSGBOX_NPC
	end

LilycoveCity_EventScript_Sailor1::
	msgbox LilycoveCity_Text_HeardTowerCalledSkyPillar, MSGBOX_NPC
	end

LilycoveCity_EventScript_FatMan::
	msgbox LilycoveCity_Text_SawTallTowerOnRoute131, MSGBOX_NPC
	end

LilycoveCity_EventScript_SignStub0::
	msgbox LilycoveCity_Text_SignStub0, MSGBOX_SIGN
	end

LilycoveCity_EventScript_DepartmentStoreSign::
	msgbox LilycoveCity_Text_DepartmentStoreSign, MSGBOX_SIGN
	end

LilycoveCity_EventScript_CitySign::
	msgbox LilycoveCity_Text_CitySign, MSGBOX_SIGN
	end

LilycoveCity_EventScript_ContestHallSign::
	msgbox LilycoveCity_Text_ContestHallSign, MSGBOX_SIGN
	end

LilycoveCity_EventScript_MotelSign::
	msgbox LilycoveCity_Text_MotelSign, MSGBOX_SIGN
	end

LilycoveCity_EventScript_SignStub7::
	msgbox LilycoveCity_Text_SignStub7, MSGBOX_SIGN
	end

LilycoveCity_EventScript_TrainerFanClubSign::
	msgbox LilycoveCity_Text_TrainerFanClubSign, MSGBOX_SIGN
	end

LilycoveCity_EventScript_MoveDeletersHouseSign::
	msgbox LilycoveCity_Text_MoveDeletersHouseSign, MSGBOX_SIGN
	end

LilycoveCity_Text_ContestHallInTown:
	.string "There's a POKéMON CONTEST HALL\n"
	.string "right in this here town.\p"
	.string "CONTESTS are on hiatus for now, but\n"
	.string "well-raised POKéMON will come back\l"
	.string "from all over when they restart.\p"
	.string "My heart swells with excitement!$"

LilycoveCity_Text_ImFromKanto:
	.string "I came from KANTO.\p"
	.string "The HOENN region is beautiful with\n"
	.string "all its water and verdant nature.\p"
	.string "Hunh? Wait a second…\p"
	.string "Could there be rare POKéMON that\n"
	.string "live only in this area?$"

LilycoveCity_Text_ImArtDealer:
	.string "I'm an ART DEALER.\p"
	.string "I am a buyer and seller of fine art,\n"
	.string "especially paintings.\p"
	.string "I've heard that the MUSEUM here has\n"
	.string "magnificent works on exhibit…$"

LilycoveCity_Text_SeaRemainsForeverYoung:
	.string "Even as we grow old and wrinkled,\n"
	.string "the sea remains forever young with\l"
	.string "the vivid brilliance of life…\p"
	.string "Fwohoho fwohohohoho…$"

LilycoveCity_Text_SixtyYearsAgoHusbandProposed:
	.string "It was sixty years ago that my\n"
	.string "husband proposed to me here. The\l"
	.string "sea remains as beautiful as ever.\p"
	.string "Mufufufu mufufufufufu…$"

LilycoveCity_Text_HeardTowerCalledSkyPillar:
	.string "I heard there's a tower somewhere\n"
	.string "out on the sea routes.\p"
	.string "It's called the SKY PILLAR, I hear.$"

LilycoveCity_Text_SawTallTowerOnRoute131:
	.string "I saw this tall tower somewhere\n"
	.string "around ROUTE 131.\p"
	.string "Could that possibly be…?$"

LilycoveCity_Text_DepartmentStoreSign:
	.string "LILYCOVE DEPARTMENT STORE\p"
	.string "“Overflowing with great merchandise\n"
	.string "and excitement!\p"
	.string "“A great place to find that\n"
	.string "something you need!”$"

LilycoveCity_Text_CitySign:
	.string "LILYCOVE CITY\p"
	.string "“Where the land ends and the\n"
	.string "sea begins.”$"

LilycoveCity_Text_ContestHallSign:
	.string "POKéMON CONTEST HALL\n"
	.string "“The gathering place for TRAINERS!”$"

LilycoveCity_Text_MotelSign:
	.string "COVE LILY MOTEL\p"
	.string "“Remember us as COVE LILY of\n"
	.string "LILYCOVE.”$"

LilycoveCity_Text_TrainerFanClubSign:
	.string "POKéMON TRAINER FAN CLUB\p"
	.string "The names of TRAINERS are scribbled\n"
	.string "all over the sign…$"

LilycoveCity_Text_MoveDeletersHouseSign:
	.string "MOVE DELETER'S HOUSE\p"
	.string "“Unwanted POKéMON moves deleted.”$"

LilycoveCity_Text_Sailor2:
	.string "Ahoy, did you know?\p"
	.string "The WAILMER that crowded the cove\n"
	.string "are gone now.\p"
	.string "We SAILORS can get our boats out to\n"
	.string "sea again!$"

LilycoveCity_Text_Girl:
	.string "The strange cave in the cove is\n"
	.string "quiet now.\p"
	.string "It used to be a hideout, they say.$"

LilycoveCity_Text_Woman2:
	.string "My missing POKéMON...\n"
	.string "It came back without me noticing!$"

LilycoveCity_Text_ExpertM2:
	.string "That cave in the cove...\p"
	.string "I didn't notice it right away, but\n"
	.string "it's completely empty now.\p"
	.string "Whoever lived there must have gone\n"
	.string "away for good.$"

LilycoveCity_Text_BerryGentlemanIntro:
	.string "A BERRY suits you, I think. Please,\n"
	.string "take this one!$"

LilycoveCity_Text_BerryGentlemanDone:
	.string "BERRIES are best grown with\n"
	.string "patience. I hope you enjoy it.$"

LilycoveCity_Text_BerryGentlemanNoRoom:
	.string "Oh, your BAG is full.\p"
	.string "Come back when you have room.$"

LilycoveCity_Text_SchoolKidM:
	.string "Lots of kids here mix BERRIES into\n"
	.string "treats for their POKéMON.\p"
	.string "The machines sit idle while the\n"
	.string "CONTESTS are away, so I just snack.$"

LilycoveCity_Text_Woman1:
	.string "On our honeymoon, we vowed to see\n"
	.string "as many rare POKéMON as we can.\p"
	.string "So we were delighted to see a rare\n"
	.string "POKéMON as soon as we arrived.\p"
	.string "I mean, we are totally happy!$"

LilycoveCity_Text_Man1:
	.string "We just arrived here on our\n"
	.string "honeymoon vacation.\p"
	.string "We happened to see a DRAGON-type\n"
	.string "POKéMON flying way up in the sky.\p"
	.string "Do cool POKéMON like that live in\n"
	.string "the HOENN region?$"

LilycoveCity_Text_SignStub0:
	.string "LILYCOVE MUSEUM\p"
	.string "“POKéMON Masterpiece Collection\n"
	.string "on exhibit!”$"

LilycoveCity_Text_SignStub7:
	.string "LILYCOVE CITY HARBOR\p"
	.string "“Enjoy a delightful cruise on\n"
	.string "the ferry S.S. TIDAL.”$"
