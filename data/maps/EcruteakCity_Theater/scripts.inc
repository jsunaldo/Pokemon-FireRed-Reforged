EcruteakCity_Theater_MapScripts::
	.byte 0

@ ---- v3-beast-story: Kimono Girls ----
@ Before FLAG_BEASTS_RELEASED (Burned Tower B1F scene) they decline. After it each one battles (one Eeveelution, Johto route
@ scale); once all five are beaten they tell the player where RAIKOU went.

EcruteakCity_Theater_EventScript_AllBeaten::
	setvar VAR_RESULT, FALSE
	goto_if_not_defeated TRAINER_KIMONO_NAOKO, EventScript_Return
	goto_if_not_defeated TRAINER_KIMONO_SAYO, EventScript_Return
	goto_if_not_defeated TRAINER_KIMONO_ZUKI, EventScript_Return
	goto_if_not_defeated TRAINER_KIMONO_KUNI, EventScript_Return
	goto_if_not_defeated TRAINER_KIMONO_MIKI, EventScript_Return
	setvar VAR_RESULT, TRUE
	return

EcruteakCity_Theater_EventScript_RaikouHint::
	msgbox EcruteakCity_Theater_Text_RaikouHint, MSGBOX_NPC
	end

EcruteakCity_Theater_Text_RaikouHint:
	.string "You have danced with all five\n"
	.string "of us. Then let me tell you.\p"
	.string "When the beasts woke, RAIKOU\n"
	.string "ran north. We heard thunder.\p"
	.string "It went to a storm-lashed peak\n"
	.string "above the LAKE OF RAGE. Look\l"
	.string "for a cave on its north shore.\p"
	.string "The lightning never leaves that\n"
	.string "place. Go and find it.$"

EcruteakCity_Theater_EventScript_Naoko::
	goto_if_unset FLAG_BEASTS_RELEASED, EcruteakCity_Theater_EventScript_NaokoDecline
	trainerbattle_single TRAINER_KIMONO_NAOKO, EcruteakCity_Theater_Text_NaokoSeen, EcruteakCity_Theater_Text_NaokoBeaten
	call EcruteakCity_Theater_EventScript_AllBeaten
	goto_if_eq VAR_RESULT, TRUE, EcruteakCity_Theater_EventScript_RaikouHint
	msgbox EcruteakCity_Theater_Text_NaokoAfter, MSGBOX_NPC
	end

EcruteakCity_Theater_EventScript_NaokoDecline::
	msgbox EcruteakCity_Theater_Text_NaokoDecline, MSGBOX_NPC
	end

EcruteakCity_Theater_Text_NaokoSeen:
	.string "You have lovely POKéMON.\n"
	.string "May I see them in battle?$"

EcruteakCity_Theater_Text_NaokoBeaten:
	.string "Oh, you are very strong.$"

EcruteakCity_Theater_Text_NaokoAfter:
	.string "I enjoyed that bout. I would like\n"
	.string "to see you again.$"

EcruteakCity_Theater_Text_NaokoDecline:
	.string "We cannot dance or battle now.\n"
	.string "The beasts of the BURNED TOWER\l"
	.string "are still bound beneath it.$"

EcruteakCity_Theater_EventScript_Sayo::
	goto_if_unset FLAG_BEASTS_RELEASED, EcruteakCity_Theater_EventScript_SayoDecline
	trainerbattle_single TRAINER_KIMONO_SAYO, EcruteakCity_Theater_Text_SayoSeen, EcruteakCity_Theater_Text_SayoBeaten
	call EcruteakCity_Theater_EventScript_AllBeaten
	goto_if_eq VAR_RESULT, TRUE, EcruteakCity_Theater_EventScript_RaikouHint
	msgbox EcruteakCity_Theater_Text_SayoAfter, MSGBOX_NPC
	end

EcruteakCity_Theater_EventScript_SayoDecline::
	msgbox EcruteakCity_Theater_Text_SayoDecline, MSGBOX_NPC
	end

EcruteakCity_Theater_Text_SayoSeen:
	.string "I always dance with my POKéMON.\p"
	.string "Of course, I also train them.$"

EcruteakCity_Theater_Text_SayoBeaten:
	.string "Oh, so close! I almost had you.$"

EcruteakCity_Theater_Text_SayoAfter:
	.string "Rhythm is important for both\n"
	.string "dancing and POKéMON.$"

EcruteakCity_Theater_Text_SayoDecline:
	.string "Our dance is not ready yet.\p"
	.string "Not while the tower's beasts\n"
	.string "remain trapped in the dark.$"

EcruteakCity_Theater_EventScript_Zuki::
	goto_if_unset FLAG_BEASTS_RELEASED, EcruteakCity_Theater_EventScript_ZukiDecline
	trainerbattle_single TRAINER_KIMONO_ZUKI, EcruteakCity_Theater_Text_ZukiSeen, EcruteakCity_Theater_Text_ZukiBeaten
	call EcruteakCity_Theater_EventScript_AllBeaten
	goto_if_eq VAR_RESULT, TRUE, EcruteakCity_Theater_EventScript_RaikouHint
	msgbox EcruteakCity_Theater_Text_ZukiAfter, MSGBOX_NPC
	end

EcruteakCity_Theater_EventScript_ZukiDecline::
	msgbox EcruteakCity_Theater_Text_ZukiDecline, MSGBOX_NPC
	end

EcruteakCity_Theater_Text_ZukiSeen:
	.string "Isn't my barrette pretty?\p"
	.string "Oh. A POKéMON battle?$"

EcruteakCity_Theater_Text_ZukiBeaten:
	.string "I don't have any POKéMON left.$"

EcruteakCity_Theater_Text_ZukiAfter:
	.string "For KIMONO GIRLS like me, dancing\n"
	.string "is everything. POKéMON are the\l"
	.string "same. They grow bit by bit.$"

EcruteakCity_Theater_Text_ZukiDecline:
	.string "I am sorry. We do not battle\n"
	.string "while the BURNED TOWER's beasts\l"
	.string "are not free.$"

EcruteakCity_Theater_EventScript_Kuni::
	goto_if_unset FLAG_BEASTS_RELEASED, EcruteakCity_Theater_EventScript_KuniDecline
	trainerbattle_single TRAINER_KIMONO_KUNI, EcruteakCity_Theater_Text_KuniSeen, EcruteakCity_Theater_Text_KuniBeaten
	call EcruteakCity_Theater_EventScript_AllBeaten
	goto_if_eq VAR_RESULT, TRUE, EcruteakCity_Theater_EventScript_RaikouHint
	msgbox EcruteakCity_Theater_Text_KuniAfter, MSGBOX_NPC
	end

EcruteakCity_Theater_EventScript_KuniDecline::
	msgbox EcruteakCity_Theater_Text_KuniDecline, MSGBOX_NPC
	end

EcruteakCity_Theater_Text_KuniSeen:
	.string "Oh, you're a cute trainer.\n"
	.string "Would you like to battle?$"

EcruteakCity_Theater_Text_KuniBeaten:
	.string "You're stronger than you look.$"

EcruteakCity_Theater_Text_KuniAfter:
	.string "I trained a lot, so I thought I\n"
	.string "was a capable trainer.\p"
	.string "I guess I'm not.$"

EcruteakCity_Theater_Text_KuniDecline:
	.string "Not today. Our hearts are with\n"
	.string "the beasts beneath the BURNED\l"
	.string "TOWER.$"

EcruteakCity_Theater_EventScript_Miki::
	goto_if_unset FLAG_BEASTS_RELEASED, EcruteakCity_Theater_EventScript_MikiDecline
	trainerbattle_single TRAINER_KIMONO_MIKI, EcruteakCity_Theater_Text_MikiSeen, EcruteakCity_Theater_Text_MikiBeaten
	call EcruteakCity_Theater_EventScript_AllBeaten
	goto_if_eq VAR_RESULT, TRUE, EcruteakCity_Theater_EventScript_RaikouHint
	msgbox EcruteakCity_Theater_Text_MikiAfter, MSGBOX_NPC
	end

EcruteakCity_Theater_EventScript_MikiDecline::
	msgbox EcruteakCity_Theater_Text_MikiDecline, MSGBOX_NPC
	end

EcruteakCity_Theater_Text_MikiSeen:
	.string "Do you like my dancing?\n"
	.string "I'm good at POKéMON too.$"

EcruteakCity_Theater_Text_MikiBeaten:
	.string "Ooh, you're good at POKéMON too.$"

EcruteakCity_Theater_Text_MikiAfter:
	.string "I can keep dancing because there\n"
	.string "are people who enjoy what I do.\p"
	.string "My POKéMON keep my spirits up.$"

EcruteakCity_Theater_Text_MikiDecline:
	.string "Please come back later.\p"
	.string "We cannot battle while the tower\n"
	.string "still holds its secret.$"

@ ---- v3-beast-story END ----

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
EcruteakCity_Theater_EventScript_Granny::
	msgbox EcruteakCity_Theater_Text_Granny, MSGBOX_NPC
	end

EcruteakCity_Theater_Text_Granny:
	.string "I come here every day to watch\n"
	.string "the KIMONO GIRLS dance.\p"
	.string "Their POKéMON keep perfect time\n"
	.string "with every step.$"

EcruteakCity_Theater_EventScript_Gramps::
	msgbox EcruteakCity_Theater_Text_Gramps, MSGBOX_NPC
	end

EcruteakCity_Theater_Text_Gramps:
	.string "The KIMONO GIRLS are so\n"
	.string "beautiful...\p"
	.string "But they have to go through\n"
	.string "rigorous training.\l"
	.string "And they have to learn to follow\l"
	.string "customs before appearing in\l"
	.string "public.\p"
	.string "But if you love something,\n"
	.string "anything is possible.$"

EcruteakCity_Theater_EventScript_Girl::
	msgbox EcruteakCity_Theater_Text_Girl, MSGBOX_NPC
	end

EcruteakCity_Theater_Text_Girl:
	.string "The KIMONO GIRLS are my big\n"
	.string "sisters! I'll be like them one\l"
	.string "day!$"
@ ---- v3-npc END ----

EcruteakCity_Theater_EventScript_FancyPanel::
	msgbox EcruteakCity_Theater_Text_FancyPanel, MSGBOX_SIGN
	end

EcruteakCity_Theater_Text_FancyPanel:
	.string "It's a fancy panel that's\n"
	.string "decorated with flowers.$"
