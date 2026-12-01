Route110_MapScripts::
	.byte 0

Route110_EventScript_Boy2::
	msgbox Route110_Text_WhichShouldIChoose, MSGBOX_NPC
	end

Route110_EventScript_CyclingGuy2::
	msgbox Route110_Text_BikeTechniques, MSGBOX_NPC
	end

Route110_EventScript_OldWoman::
	msgbox Route110_Text_WalkOnTheLowRoad, MSGBOX_NPC
	end

Route110_EventScript_CyclingGuy1::
	msgbox Route110_Text_YouGotBikeFromRydel, MSGBOX_NPC
	end

Route110_EventScript_OldMan::
	msgbox Route110_Text_TwoRoads, MSGBOX_NPC
	end

Route110_EventScript_CyclingGirl1::
	msgbox Route110_Text_HairStreamsBehindMe, MSGBOX_NPC
	end

Route110_EventScript_Boy1::
	msgbox Route110_Text_RideBikeAtFullSpeed, MSGBOX_NPC
	end

Route110_EventScript_Item18::
	finditem ITEM_DIRE_HIT
	end

Route110_EventScript_Item19::
	finditem ITEM_RARE_CANDY
	end

Route110_EventScript_ChallengeGuy::
	msgbox Route110_Text_ChallengeGuy, MSGBOX_NPC
	end

Route110_EventScript_Item34::
	finditem ITEM_ELIXIR
	end

Route110_EventScript_VandalizedSign::
	msgbox Route110_Text_AquaWasHere, MSGBOX_SIGN
	end

Route110_EventScript_SeasideParkingSign::
	msgbox Route110_Text_SeasideParkingSign, MSGBOX_SIGN
	end

Route110_EventScript_CyclingRoadSign::
	msgbox Route110_Text_CyclingRoadSign, MSGBOX_SIGN
	end

Route110_EventScript_SlateportCitySign::
	msgbox Route110_Text_SlateportCitySign, MSGBOX_SIGN
	end

Route110_EventScript_Route103Sign::
	msgbox Route110_Text_Route103Sign, MSGBOX_SIGN
	end

Route110_EventScript_MauvilleCitySign::
	msgbox Route110_Text_MauvilleCitySign, MSGBOX_SIGN
	end

Route110_EventScript_TrainerTipsPrlzSleep::
	msgbox Route110_Text_TrainerTipsPrlzSleep, MSGBOX_SIGN
	end

Route110_EventScript_TrainerTipsRegisterItems::
	msgbox Route110_Text_TrainerTipsRegisterItems, MSGBOX_SIGN
	end

Route110_EventScript_TrickHouseSign::
	msgbox Route110_Text_TrickHouseSign, MSGBOX_SIGN
	end

Route110_EventScript_SignStub11::
	msgbox Route110_Text_SignStub11, MSGBOX_SIGN
	end

Route110_Text_WhichShouldIChoose:
	.string "Which should I choose?\p"
	.string "Make a beeline for MAUVILLE on\n"
	.string "CYCLING ROAD, or take the low road\l"
	.string "and look for POKéMON?$"

Route110_Text_BikeTechniques:
	.string "Learning techniques will make BIKE\n"
	.string "riding even more fun.\p"
	.string "There are some places that you can\n"
	.string "reach only by using a BIKE\l"
	.string "technique.$"

Route110_Text_WalkOnTheLowRoad:
	.string "I don't have a BIKE, so I'll take\n"
	.string "a leisurely walk on the low road.$"

Route110_Text_YouGotBikeFromRydel:
	.string "Oh, hey, you got that BIKE from\n"
	.string "RYDEL!\p"
	.string "Oh, it's glaringly obvious.\n"
	.string "It says right on your bike…\p"
	.string "RYDEL, RYDEL, RYDEL, RYDEL, RYDEL,\n"
	.string "RYDEL, RYDEL, RYDEL, RYDEL, RYDEL,\p"
	.string "RYDEL, RYDEL, RYDEL, RYDEL, RYDEL,\n"
	.string "RYDEL, RYDEL, RYDEL, RYDEL, RYDEL,\p"
	.string "RYDEL, RYDEL, RYDEL, RYDEL, RYDEL,\n"
	.string "RYDEL, RYDEL, RYDEL, RYDEL, RYDEL,\p"
	.string "RYDEL, RYDEL, RYDEL, RYDEL, RYDEL,\n"
	.string "RYDEL, RYDEL, RYDEL, RYDEL, RYDEL,\p"
	.string "RYDEL, RYDEL, RYDEL, RYDEL, RYDEL…\n"
	.string "That name's everywhere.\p"
	.string "You should ride it around all over\n"
	.string "the place--it's good advertising!$"

Route110_Text_TwoRoads:
	.string "The two roads, one above, one\n"
	.string "below…\p"
	.string "A road each for people and POKéMON.\n"
	.string "Perhaps that is right and fair.$"

Route110_Text_HairStreamsBehindMe:
	.string "How do you like the way my raven-\n"
	.string "colored hair streams behind me?\p"
	.string "I grew my hair out just for that.$"

Route110_Text_RideBikeAtFullSpeed:
	.string "Wouldn't it be great to ride a BIKE\n"
	.string "at full speed on CYCLING ROAD?$"

Route110_Text_AquaWasHere:
	.string "Someone scrubbed old graffiti off\n"
	.string "this sign. Faint letters still read\l"
	.string "“TEAM AQUA” and “TEAM MAGMA”.\p"
	.string "Both are long gone now.$"

Route110_Text_SeasideParkingSign:
	.string "SEASIDE PARKING$"

Route110_Text_CyclingRoadSign:
	.string "SEASIDE CYCLING ROAD$"

Route110_Text_SlateportCitySign:
	.string "ROUTE 110\n"
	.string "{DOWN_ARROW} SLATEPORT CITY$"

Route110_Text_Route103Sign:
	.string "ROUTE 110\n"
	.string "{LEFT_ARROW} ROUTE 103$"

Route110_Text_MauvilleCitySign:
	.string "ROUTE 110\n"
	.string "{UP_ARROW} MAUVILLE CITY$"

Route110_Text_TrainerTipsPrlzSleep:
	.string "TRAINER TIPS\p"
	.string "Too many POKéMON in the tall grass?\p"
	.string "REPEL is cheaper than ever at your\n"
	.string "local POKéMON MART!$"

Route110_Text_TrainerTipsRegisterItems:
	.string "TRAINER TIPS\p"
	.string "The items in the BAG can be\n"
	.string "reorganized by pressing SELECT, or\l"
	.string "sorted by pressing START.$"

Route110_Text_TrickHouseSign:
	.string "“Three steps {RIGHT_ARROW} and two steps {UP_ARROW}\n"
	.string "to reach the wondrous TRICK HOUSE.”$"

Route110_EventScript_Jasmine::
	trainerbattle_single TRAINER_HR_JASMINE, Route110_Text_JasmineIntro, Route110_Text_JasmineDefeated
	msgbox Route110_Text_JasminePostBattle, MSGBOX_AUTOCLOSE
	end

Route110_EventScript_Anthony::
	trainerbattle_single TRAINER_HR_ANTHONY, Route110_Text_AnthonyIntro, Route110_Text_AnthonyDefeated
	msgbox Route110_Text_AnthonyPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_EventScript_Abigail::
	trainerbattle_single TRAINER_HR_ABIGAIL_1, Route110_Text_AbigailIntro, Route110_Text_AbigailDefeated
	msgbox Route110_Text_AbigailPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_EventScript_Benjamin::
	trainerbattle_single TRAINER_HR_BENJAMIN_1, Route110_Text_BenjaminIntro, Route110_Text_BenjaminDefeated
	msgbox Route110_Text_BenjaminPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_EventScript_Edward::
	trainerbattle_single TRAINER_HR_EDWARD, Route110_Text_EdwardIntro, Route110_Text_EdwardDefeated
	msgbox Route110_Text_EdwardPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_EventScript_Jaclyn::
	trainerbattle_single TRAINER_HR_JACLYN, Route110_Text_JaclynIntro, Route110_Text_JaclynDefeated
	msgbox Route110_Text_JaclynPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_EventScript_Edwin::
	trainerbattle_single TRAINER_HR_EDWIN_1, Route110_Text_EdwinIntro, Route110_Text_EdwinDefeated
	msgbox Route110_Text_EdwinPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_EventScript_Dale::
	trainerbattle_single TRAINER_HR_DALE, Route110_Text_DaleIntro, Route110_Text_DaleDefeated
	msgbox Route110_Text_DalePostBattle, MSGBOX_AUTOCLOSE
	end

Route110_EventScript_Jacob::
	trainerbattle_single TRAINER_HR_JACOB, Route110_Text_JacobIntro, Route110_Text_JacobDefeated
	msgbox Route110_Text_JacobPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_EventScript_Timmy::
	trainerbattle_single TRAINER_HR_TIMMY, Route110_Text_TimmyIntro, Route110_Text_TimmyDefeated
	msgbox Route110_Text_TimmyPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_EventScript_Isabel::
	trainerbattle_single TRAINER_HR_ISABEL_1, Route110_Text_IsabelIntro, Route110_Text_IsabelDefeated
	msgbox Route110_Text_IsabelPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_EventScript_Kaleb::
	trainerbattle_single TRAINER_HR_KALEB, Route110_Text_KalebIntro, Route110_Text_KalebDefeated
	msgbox Route110_Text_KalebPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_EventScript_Alyssa::
	trainerbattle_single TRAINER_HR_ALYSSA, Route110_Text_AlyssaIntro, Route110_Text_AlyssaDefeated
	msgbox Route110_Text_AlyssaPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_EventScript_Joseph::
	trainerbattle_single TRAINER_HR_JOSEPH, Route110_Text_JosephIntro, Route110_Text_JosephDefeated
	msgbox Route110_Text_JosephPostBattle, MSGBOX_AUTOCLOSE
	end

Route110_Text_JasmineIntro:
	.string "I've been riding without stopping.\n"
	.string "My thighs are like rocks!$"

Route110_Text_JasmineDefeated:
	.string "I'm worried about muscle cramps...$"

Route110_Text_JasminePostBattle:
	.string "Oh, you have some GYM BADGES?\n"
	.string "No wonder you're so strong!$"

Route110_Text_AnthonyIntro:
	.string "Yo, you!\n"
	.string "Can you keep up with my speed?$"

Route110_Text_AnthonyDefeated:
	.string "Crash and burn!$"

Route110_Text_AnthonyPostBattle:
	.string "Speed alone won't let me win at\n"
	.string "POKéMON. I need to reconsider\l"
	.string "this...$"

Route110_Text_AbigailIntro:
	.string "The triathlon is hard in the extreme.\p"
	.string "You have to complete the three\n"
	.string "events of swimming, cycling, and\l"
	.string "running.$"

Route110_Text_AbigailDefeated:
	.string "POKéMON battles are hard, too!$"

Route110_Text_AbigailPostBattle:
	.string "I'm exhausted, so I need a break.\n"
	.string "It's important to get proper rest.$"

Route110_Text_BenjaminIntro:
	.string "Don't panic if your BIKE's going\n"
	.string "fast!$"

Route110_Text_BenjaminDefeated:
	.string "I shouldn't panic during POKéMON\n"
	.string "battles...$"

Route110_Text_BenjaminPostBattle:
	.string "There's no need to panic or stress.\n"
	.string "Take it easy. There's plenty of\l"
	.string "time.$"

Route110_Text_EdwardIntro:
	.string "I have foreseen your intentions!\n"
	.string "I cannot possibly lose!$"

Route110_Text_EdwardDefeated:
	.string "I failed to prophesize my own\n"
	.string "demise!$"

Route110_Text_EdwardPostBattle:
	.string "I see your future...\p"
	.string "Hmm...\n"
	.string "I see a shining light...$"

Route110_Text_JaclynIntro:
	.string "Ahahahaha!\n"
	.string "I'll dazzle you with my wonders!$"

Route110_Text_JaclynDefeated:
	.string "I wondrously lost!$"

Route110_Text_JaclynPostBattle:
	.string "You managed to win only because it\n"
	.string "was a wonder! Yes, a wonder! Don't\l"
	.string "think you can win all the time!$"

Route110_Text_EdwinIntro:
	.string "Could I see your POKéMON?\n"
	.string "Just one look, please?$"

Route110_Text_EdwinDefeated:
	.string "I wanted to complete\n"
	.string "my collection...$"

Route110_Text_EdwinPostBattle:
	.string "When I see a POKéMON that I don't\n"
	.string "know, my passion as a collector is\l"
	.string "ignited!$"

Route110_Text_DaleIntro:
	.string "Hey!\n"
	.string "Don't sneak up behind me like that!$"

Route110_Text_DaleDefeated:
	.string "I lost!\n"
	.string "Drat!$"

Route110_Text_DalePostBattle:
	.string "Fishing is all about concentration.\n"
	.string "You have to focus on the floater.$"

Route110_Text_JacobIntro:
	.string "Whoa! Watch it! I guess you're not\n"
	.string "used to BIKE racing.$"

Route110_Text_JacobDefeated:
	.string "Whoa!\n"
	.string "My brakes failed!$"

Route110_Text_JacobPostBattle:
	.string "Flat tires and brake problems can\n"
	.string "cause serious injury!\l"
	.string "Inspect your BIKE for problems!$"

Route110_Text_TimmyIntro:
	.string "I found some cool POKéMON in the\n"
	.string "grass around here!$"

Route110_Text_TimmyDefeated:
	.string "Being cool isn't enough to win...$"

Route110_Text_TimmyPostBattle:
	.string "It's hard to battle with POKéMON\n"
	.string "you just caught.$"

Route110_Text_IsabelIntro:
	.string "Ahahaha! I would go anywhere to\n"
	.string "show off my delightful POKéMON.$"

Route110_Text_IsabelDefeated:
	.string "Oh, dear, this won't do.$"

Route110_Text_IsabelPostBattle:
	.string "Rather than battling, perhaps I\n"
	.string "should show off my POKéMON at the\l"
	.string "FAN CLUB.$"

Route110_Text_KalebIntro:
	.string "When cute POKéMON help each\n"
	.string "other... You won't see a more\l"
	.string "adorable sight!$"

Route110_Text_KalebDefeated:
	.string "Have you no compassion or pity?$"

Route110_Text_KalebPostBattle:
	.string "Okay, okay, you've done the best\n"
	.string "you could, my pretties.$"

Route110_Text_AlyssaIntro:
	.string "I fell off CYCLING ROAD...\p"
	.string "I'll get over my embarrassment by\n"
	.string "battling with you!$"

Route110_Text_AlyssaDefeated:
	.string "Oops!\n"
	.string "I ended up losing!$"

Route110_Text_AlyssaPostBattle:
	.string "Falling... Losing...\n"
	.string "This is so humiliating for me!$"

Route110_Text_JosephIntro:
	.string "Okay! Full-throttle time! If you\n"
	.string "can't groove, you get left behind!$"

Route110_Text_JosephDefeated:
	.string "You got into the groove all right...$"

Route110_Text_JosephPostBattle:
	.string "This isn't going to bring me down!\n"
	.string "Losing has made me a better man!$"

Route110_Text_ChallengeGuy:
	.string "This is CYCLING ROAD.\p"
	.string "Riders race from MAUVILLE toward\n"
	.string "SLATEPORT with the sea wind at their\l"
	.string "backs.\p"
	.string "Hold on tight and aim higher!$"

Route110_Text_SignStub11:
	.string "THE BEST RECORD TO DATE...\p"
	.string "Nobody has set a record on the board\n"
	.string "yet.$"
