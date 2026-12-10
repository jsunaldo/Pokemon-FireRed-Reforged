GoldenrodCity_RadioTower_5F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, GoldenrodCity_RadioTower_5F_OnTransition
	.byte 0

GoldenrodCity_RadioTower_5F_OnTransition::
	call EventScript_RadioTowerTakeoverFlags
	end

@ ---- fake DIRECTOR (west office): beat him for the RADIO CARD
GoldenrodCity_RadioTower_5F_EventScript_FakeDirector::
	lock
	faceplayer
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_CARD_KEY, GoldenrodCity_RadioTower_5F_EventScript_FakeDirectorAgain
	msgbox GoldenrodCity_RadioTower_5F_Text_FakeDirectorBefore1, MSGBOX_DEFAULT
	closemessage
	playbgm MUS_ENCOUNTER_ROCKET, FALSE
	msgbox GoldenrodCity_RadioTower_5F_Text_FakeDirectorBefore2, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_ROCKET_RT_FAKE_DIRECTOR, GoldenrodCity_RadioTower_5F_Text_FakeDirectorWin
	msgbox GoldenrodCity_RadioTower_5F_Text_FakeDirectorAfter, MSGBOX_DEFAULT
	giveitem ITEM_RADIO_CARD_KEY
	setflag FLAG_GOT_RADIO_TOWER_CARD_KEY
	setvar VAR_ROCKET_ARC, ROCKET_ARC_CARD_KEY
	release
	end

GoldenrodCity_RadioTower_5F_EventScript_FakeDirectorAgain::
	msgbox GoldenrodCity_RadioTower_5F_Text_FakeDirectorAgain, MSGBOX_DEFAULT
	release
	end

@ ---- Ariana (east studio, blocks the way to Archer)
GoldenrodCity_RadioTower_5F_EventScript_Ariana::
	trainerbattle_single TRAINER_ROCKET_RT_ARIANA, GoldenrodCity_RadioTower_5F_Text_ArianaSeen, GoldenrodCity_RadioTower_5F_Text_ArianaBeaten
	msgbox GoldenrodCity_RadioTower_5F_Text_ArianaAfter, MSGBOX_AUTOCLOSE
	end

@ ---- Archer, then Giovanni, then the disbanding
GoldenrodCity_RadioTower_5F_EventScript_Archer::
	lock
	faceplayer
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_ARCHER_DOWN, GoldenrodCity_RadioTower_5F_EventScript_ArcherAfterBeaten
	msgbox GoldenrodCity_RadioTower_5F_Text_ArcherBefore, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_ROCKET_RT_ARCHER, GoldenrodCity_RadioTower_5F_Text_ArcherWin
	setvar VAR_ROCKET_ARC, ROCKET_ARC_ARCHER_DOWN
	msgbox GoldenrodCity_RadioTower_5F_Text_ArcherAfter, MSGBOX_DEFAULT
	closemessage
	clearflag FLAG_HIDE_RADIO_TOWER_GIOVANNI
	addobject LOCALID_RA_RT5_GIOVANNI
	playse SE_PIN
	applymovement LOCALID_RA_RT5_GIOVANNI, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_RA_RT5_ARCHER, GoldenrodCity_RadioTower_5F_Movement_ArcherFaceGiovanni
	waitmovement 0
	msgbox GoldenrodCity_RadioTower_5F_Text_GiovanniText1, MSGBOX_DEFAULT
	msgbox GoldenrodCity_RadioTower_5F_Text_GiovanniText2, MSGBOX_DEFAULT
	closemessage
	goto GoldenrodCity_RadioTower_5F_EventScript_GiovanniFight

GoldenrodCity_RadioTower_5F_EventScript_ArcherAfterBeaten::
	msgbox GoldenrodCity_RadioTower_5F_Text_ArcherAfter, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_RadioTower_5F_EventScript_GiovanniIdle::
	lock
	faceplayer
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_ARCHER_DOWN, GoldenrodCity_RadioTower_5F_EventScript_GiovanniFight
	msgbox GoldenrodCity_RadioTower_5F_Text_GiovanniIdle, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_RadioTower_5F_EventScript_GiovanniFight::
	applymovement LOCALID_RA_RT5_GIOVANNI, Common_Movement_FacePlayer
	waitmovement 0
	msgbox GoldenrodCity_RadioTower_5F_Text_GiovanniText3, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_ROCKET_RT_GIOVANNI, GoldenrodCity_RadioTower_5F_Text_GiovanniWin
	msgbox GoldenrodCity_RadioTower_5F_Text_GiovanniAfter, MSGBOX_DEFAULT
	closemessage
	@ Giovanni walks off, Archer's speech, the grunts leave: Team Rocket is finished
	playse SE_EXIT
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_RA_RT5_GIOVANNI
	setflag FLAG_HIDE_RADIO_TOWER_GIOVANNI
	delay 30
	fadescreen FADE_FROM_BLACK
	applymovement LOCALID_RA_RT5_ARCHER, Common_Movement_FacePlayer
	waitmovement 0
	msgbox GoldenrodCity_RadioTower_5F_Text_Disband1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_RA_RT5_ARCHER, GoldenrodCity_RadioTower_5F_Movement_ArcherLooksAway
	waitmovement 0
	msgbox GoldenrodCity_RadioTower_5F_Text_Disband2, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_HIDE_RADIO_TOWER_ROCKETS
	removeobject LOCALID_RA_RT5_ARCHER
	removeobject LOCALID_RA_RT5_ARIANA
	removeobject LOCALID_RA_RT5_FAKE_DIRECTOR
	clearflag FLAG_HIDE_RADIO_TOWER_DIRECTOR
	setvar VAR_ROCKET_ARC, ROCKET_ARC_DISBANDED
	delay 60
	fadescreen FADE_FROM_BLACK
	release
	end

GoldenrodCity_RadioTower_5F_Movement_ArcherFaceGiovanni:
	face_right
	step_end

GoldenrodCity_RadioTower_5F_Movement_ArcherLooksAway:
	face_left
	delay_16
	delay_16
	face_down
	step_end

@ ---- the real DIRECTOR (west office), once Team Rocket is gone
GoldenrodCity_RadioTower_5F_EventScript_Director::
	lock
	faceplayer
	goto_if_lt VAR_ROCKET_ARC, ROCKET_ARC_MAHOGANY_DONE, GoldenrodCity_RadioTower_5F_EventScript_DirectorNormal
	goto_if_set FLAG_GOT_RADIO_TOWER_CARD_KEY, GoldenrodCity_RadioTower_5F_EventScript_DirectorThanks
	msgbox GoldenrodCity_RadioTower_5F_Text_DirectorAgain, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_RadioTower_5F_EventScript_DirectorNormal::
	msgbox GoldenrodCity_RadioTower_5F_Text_DirectorNormal, MSGBOX_DEFAULT
	release
	end

GoldenrodCity_RadioTower_5F_Text_DirectorNormal:
	.string "DIRECTOR: Hello, {PLAYER}!\p"
	.string "You know, I love POKéMON. I built\n"
	.string "this RADIO TOWER so I could express\l"
	.string "my love of POKéMON.\p"
	.string "It would be nice if people enjoyed\n"
	.string "our programs.$"

GoldenrodCity_RadioTower_5F_EventScript_DirectorThanks::
	msgbox GoldenrodCity_RadioTower_5F_Text_DirectorThanks, MSGBOX_DEFAULT
	goto_if_set FLAG_JITEM_GOT_CLEAR_BELL, GoldenrodCity_RadioTower_5F_EventScript_DirectorThanksDone
	giveitem ITEM_CLEAR_BELL
	goto_if_eq VAR_RESULT, FALSE, EventScript_BagIsFull
	setflag FLAG_JITEM_GOT_CLEAR_BELL
	msgbox GoldenrodCity_RadioTower_5F_Text_DirectorBell, MSGBOX_DEFAULT
GoldenrodCity_RadioTower_5F_EventScript_DirectorThanksDone::
	clearflag FLAG_GOT_RADIO_TOWER_CARD_KEY
	release
	end

GoldenrodCity_RadioTower_5F_Text_FakeDirectorBefore1:
	.string "Y-you! You came to rescue me?$"

GoldenrodCity_RadioTower_5F_Text_FakeDirectorBefore2:
	.string "Is that what you were expecting?\n"
	.string "Wrong! I am an imposter!\p"
	.string "I pretended to be the real DIRECTOR\n"
	.string "to prepare for our takeover.\p"
	.string "Do you want the key to the studio\n"
	.string "stairs? Then you will have to beat\l"
	.string "me for it!$"

GoldenrodCity_RadioTower_5F_Text_FakeDirectorWin:
	.string "OK, OK! You win!$"

GoldenrodCity_RadioTower_5F_Text_FakeDirectorAfter:
	.string "Take it. The RADIO CARD opens the\n"
	.string "studio stairs on the third floor.\p"
	.string "ARCHER is waiting in the studio. He\n"
	.string "is a lot tougher than I am.$"

GoldenrodCity_RadioTower_5F_Text_FakeDirectorAgain:
	.string "I already gave you the RADIO CARD.\n"
	.string "The studio is on the east side. Go\l"
	.string "ahead, ARCHER is waiting.$"

GoldenrodCity_RadioTower_5F_Text_ArianaSeen:
	.string "Remember me from the HIDEOUT in\n"
	.string "MAHOGANY TOWN?\p"
	.string "I ran from that DRAGONITE. I will\n"
	.string "not run from you!$"

GoldenrodCity_RadioTower_5F_Text_ArianaBeaten:
	.string "This cannot be happening! I fought\n"
	.string "hard, but I still lost...\p"
	.string "I am so sorry, GIOVANNI...$"

GoldenrodCity_RadioTower_5F_Text_ArianaAfter:
	.string "{PLAYER}, isn't it? A brat like you\n"
	.string "will never understand the\l"
	.string "magnificence of TEAM ROCKET.\p"
	.string "That is too bad. I really admire\n"
	.string "your power.$"

GoldenrodCity_RadioTower_5F_Text_ArcherBefore:
	.string "Oh? You managed to get this far?\n"
	.string "You must be quite the trainer.\p"
	.string "We intend to take over this RADIO\n"
	.string "STATION and announce our comeback.\l"
	.string "That should bring our boss GIOVANNI\l"
	.string "back.\p"
	.string "TEAM ROCKET was disbanded only\n"
	.string "recently. We will get our glory\l"
	.string "back. I will not allow you to\l"
	.string "interfere!$"

GoldenrodCity_RadioTower_5F_Text_ArcherWin:
	.string "No! Forgive me, GIOVANNI!$"

GoldenrodCity_RadioTower_5F_Text_ArcherAfter:
	.string "How could this be? TEAM ROCKET was\n"
	.string "destined to rise again...\p"
	.string "For GIOVANNI, for our legacy... We\n"
	.string "cannot fall now!$"

GoldenrodCity_RadioTower_5F_Text_GiovanniText1:
	.string "???: Such conviction. It reminds me\n"
	.string "of a time when I, too, was so sure.$"

GoldenrodCity_RadioTower_5F_Text_GiovanniText2:
	.string "You speak of legacy, ARCHER. But\n"
	.string "recall why I disbanded TEAM ROCKET.\p"
	.string "It was not defeat or whim. It was\n"
	.string "an awakening. See what this group\l"
	.string "has become. Desperate acts. Hiding.\p"
	.string "Is this the legacy you imagined?$"

GoldenrodCity_RadioTower_5F_Text_GiovanniText3:
	.string "GIOVANNI: And you, {PLAYER}. I\n"
	.string "should not be surprised to find you\l"
	.string "here.\p"
	.string "You are the trainer who broke my\n"
	.string "TEAM ROCKET. Twice, if I count\l"
	.string "tonight.\p"
	.string "Before I leave, I want to see the\n"
	.string "strength that brought me down once\l"
	.string "more. Show me.$"

GoldenrodCity_RadioTower_5F_Text_GiovanniWin:
	.string "Hmm... Still unmatched.$"

GoldenrodCity_RadioTower_5F_Text_GiovanniAfter:
	.string "GIOVANNI: Power is not only\n"
	.string "domination. It is understanding,\l"
	.string "and respect.\p"
	.string "TEAM ROCKET ends here, for good. I\n"
	.string "will see to what is left of it\l"
	.string "myself.\p"
	.string "Go, {PLAYER}. The RADIO TOWER is\n"
	.string "yours to give back.$"

GoldenrodCity_RadioTower_5F_Text_GiovanniIdle:
	.string "GIOVANNI: ...$"

GoldenrodCity_RadioTower_5F_Text_Disband1:
	.string "ARCHER: I... I did this for you.\n"
	.string "For the glory of TEAM ROCKET.\p"
	.string "All my efforts, all these\n"
	.string "sacrifices. Was it all in vain?\p"
	.string "You left. You vanished without a\n"
	.string "word, and we were lost. I tried to\l"
	.string "carry your legacy.$"

GoldenrodCity_RadioTower_5F_Text_Disband2:
	.string "I... I need time. I need to get out\n"
	.string "of here.\p"
	.string "But know this, GIOVANNI. Even if\n"
	.string "the path was wrong, my intentions\l"
	.string "were true!$"

GoldenrodCity_RadioTower_5F_Text_DirectorThanks:
	.string "DIRECTOR: {PLAYER}, thank you! You\n"
	.string "saved the RADIO TOWER, and the\l"
	.string "broadcasts too.\p"
	.string "They shut me in a back office\n"
	.string "for a day, but I was never\l"
	.string "frightened. Not with a trainer like\l"
	.string "you out there!$"

GoldenrodCity_RadioTower_5F_Text_DirectorBell:
	.string "DIRECTOR: Please, take this CLEAR\n"
	.string "BELL. The monks of TIN TOWER gave\l"
	.string "it to our station long ago.\p"
	.string "Its chime tells the tower you are\n"
	.string "a trusted soul. It is yours now.$"

GoldenrodCity_RadioTower_5F_Text_DirectorAgain:
	.string "DIRECTOR: Programs are back on the\n"
	.string "air. Thank you again, {PLAYER}!$"

@ ---- v3-npc ambient NPCs (tools_hns/npc/specs) BEGIN ----
@ emptysweep BEGIN

GoldenrodCity_RadioTower_5F_EventScript_Ben::
	msgbox GoldenrodCity_RadioTower_5F_Text_Ben, MSGBOX_NPC
	end

GoldenrodCity_RadioTower_5F_Text_Ben:
	.string "BEN: Do you listen to our music?$"
@ emptysweep END
@ ---- v3-npc END ----
