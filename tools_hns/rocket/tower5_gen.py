"""Generates GoldenrodCity_RadioTower_5F/scripts.inc (fake DIRECTOR + RADIO CARD, Ariana, Archer, Giovanni, disband). Python 3.9."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fr_text import wrap
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
N = 'GoldenrodCity_RadioTower_5F'
T = {}
T['FakeDirectorBefore1'] = 'Y-you! You came to rescue me?'
T['FakeDirectorBefore2'] = '''Is that what you were expecting? Wrong! I am an imposter!

I pretended to be the real DIRECTOR to prepare for our takeover.

Do you want the key to the studio stairs? Then you will have to beat me for it!'''
T['FakeDirectorWin'] = 'OK, OK! You win!'
T['FakeDirectorAfter'] = '''Take it. The RADIO CARD opens the studio stairs on the third floor.

ARCHER is waiting in the studio. He is a lot tougher than I am.'''
T['FakeDirectorAgain'] = '''I already gave you the RADIO CARD. The studio is on the east side. Go ahead, ARCHER is waiting.'''
T['AirianaSeen'] = ''
T['ArianaSeen'] = '''Remember me from the HIDEOUT in MAHOGANY TOWN?

I ran from that DRAGONITE. I will not run from you!'''
T['ArianaBeaten'] = '''This cannot be happening! I fought hard, but I still lost...

I am so sorry, GIOVANNI...'''
T['ArianaAfter'] = '''{PLAYER}, isn't it? A brat like you will never understand the magnificence of TEAM ROCKET.

That is too bad. I really admire your power.'''
T['ArcherBefore'] = '''Oh? You managed to get this far? You must be quite the trainer.

We intend to take over this RADIO STATION and announce our comeback. That should bring our boss GIOVANNI back.

TEAM ROCKET was disbanded only recently. We will get our glory back. I will not allow you to interfere!'''
T['ArcherWin'] = 'No! Forgive me, GIOVANNI!'
T['ArcherAfter'] = '''How could this be? TEAM ROCKET was destined to rise again...

For GIOVANNI, for our legacy... We cannot fall now!'''
T['GiovanniText1'] = '''???: Such conviction. It reminds me of a time when I, too, was so sure.'''
T['GiovanniText2'] = '''You speak of legacy, ARCHER. But recall why I disbanded TEAM ROCKET.

It was not defeat or whim. It was an awakening. See what this group has become. Desperate acts. Hiding.

Is this the legacy you imagined?'''
T['GiovanniText3'] = '''GIOVANNI: And you, {PLAYER}. I should not be surprised to find you here.

You are the trainer who broke my TEAM ROCKET. Twice, if I count tonight.

Before I leave, I want to see the strength that brought me down once more. Show me.'''
T['GiovanniWin'] = 'Hmm... Still unmatched.'
T['GiovanniAfter'] = '''GIOVANNI: Power is not only domination. It is understanding, and respect.

TEAM ROCKET ends here, for good. I will see to what is left of it myself.

Go, {PLAYER}. The RADIO TOWER is yours to give back.'''
T['GiovanniIdle'] = 'GIOVANNI: ...'
T['Disband1'] = '''ARCHER: I... I did this for you. For the glory of TEAM ROCKET.

All my efforts, all these sacrifices. Was it all in vain?

You left. You vanished without a word, and we were lost. I tried to carry your legacy.'''
T['Disband2'] = '''I... I need time. I need to get out of here.

But know this, GIOVANNI. Even if the path was wrong, my intentions were true!'''
T['DirectorThanks'] = '''DIRECTOR: {PLAYER}, thank you! You saved the RADIO TOWER, and the broadcasts too.

They tied me up in the UNDERGROUND for a day, but I was never frightened. Not with a trainer like you out there!'''
T['DirectorAgain'] = '''DIRECTOR: Programs are back on the air. Thank you again, {PLAYER}!'''
T['AirianaDummy'] = ''
del T['AirianaSeen']; del T['AirianaDummy']

S = '''%(N)s_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, %(N)s_OnTransition
	.byte 0

%(N)s_OnTransition::
	call EventScript_RadioTowerTakeoverFlags
	end

@ ---- fake DIRECTOR (west office): beat him for the RADIO CARD
%(N)s_EventScript_FakeDirector::
	lock
	faceplayer
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_CARD_KEY, %(N)s_EventScript_FakeDirectorAgain
	msgbox %(N)s_Text_FakeDirectorBefore1, MSGBOX_DEFAULT
	closemessage
	playbgm MUS_ENCOUNTER_ROCKET, FALSE
	msgbox %(N)s_Text_FakeDirectorBefore2, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_ROCKET_RT_FAKE_DIRECTOR, %(N)s_Text_FakeDirectorWin
	msgbox %(N)s_Text_FakeDirectorAfter, MSGBOX_DEFAULT
	giveitem ITEM_RADIO_CARD_KEY
	setflag FLAG_GOT_RADIO_TOWER_CARD_KEY
	setvar VAR_ROCKET_ARC, ROCKET_ARC_CARD_KEY
	release
	end

%(N)s_EventScript_FakeDirectorAgain::
	msgbox %(N)s_Text_FakeDirectorAgain, MSGBOX_DEFAULT
	release
	end

@ ---- Ariana (east studio, blocks the way to Archer)
%(N)s_EventScript_Ariana::
	trainerbattle_single TRAINER_ROCKET_RT_ARIANA, %(N)s_Text_ArianaSeen, %(N)s_Text_ArianaBeaten
	msgbox %(N)s_Text_ArianaAfter, MSGBOX_AUTOCLOSE
	end

@ ---- Archer, then Giovanni, then the disbanding
%(N)s_EventScript_Archer::
	lock
	faceplayer
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_ARCHER_DOWN, %(N)s_EventScript_ArcherAfterBeaten
	msgbox %(N)s_Text_ArcherBefore, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_ROCKET_RT_ARCHER, %(N)s_Text_ArcherWin
	setvar VAR_ROCKET_ARC, ROCKET_ARC_ARCHER_DOWN
	msgbox %(N)s_Text_ArcherAfter, MSGBOX_DEFAULT
	closemessage
	clearflag FLAG_HIDE_RADIO_TOWER_GIOVANNI
	addobject LOCALID_RA_RT5_GIOVANNI
	playse SE_PIN
	applymovement LOCALID_RA_RT5_GIOVANNI, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_RA_RT5_ARCHER, %(N)s_Movement_ArcherFaceGiovanni
	waitmovement 0
	msgbox %(N)s_Text_GiovanniText1, MSGBOX_DEFAULT
	msgbox %(N)s_Text_GiovanniText2, MSGBOX_DEFAULT
	closemessage
	goto %(N)s_EventScript_GiovanniFight

%(N)s_EventScript_ArcherAfterBeaten::
	msgbox %(N)s_Text_ArcherAfter, MSGBOX_DEFAULT
	release
	end

%(N)s_EventScript_GiovanniIdle::
	lock
	faceplayer
	goto_if_ge VAR_ROCKET_ARC, ROCKET_ARC_ARCHER_DOWN, %(N)s_EventScript_GiovanniFight
	msgbox %(N)s_Text_GiovanniIdle, MSGBOX_DEFAULT
	release
	end

%(N)s_EventScript_GiovanniFight::
	applymovement LOCALID_RA_RT5_GIOVANNI, Common_Movement_FacePlayer
	waitmovement 0
	msgbox %(N)s_Text_GiovanniText3, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_ROCKET_RT_GIOVANNI, %(N)s_Text_GiovanniWin
	msgbox %(N)s_Text_GiovanniAfter, MSGBOX_DEFAULT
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
	msgbox %(N)s_Text_Disband1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_RA_RT5_ARCHER, %(N)s_Movement_ArcherLooksAway
	waitmovement 0
	msgbox %(N)s_Text_Disband2, MSGBOX_DEFAULT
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

%(N)s_Movement_ArcherFaceGiovanni:
	face_right
	step_end

%(N)s_Movement_ArcherLooksAway:
	face_left
	delay_16
	delay_16
	face_down
	step_end

@ ---- the real DIRECTOR (west office), once Team Rocket is gone
%(N)s_EventScript_Director::
	lock
	faceplayer
	goto_if_set FLAG_GOT_RADIO_TOWER_CARD_KEY, %(N)s_EventScript_DirectorThanks
	msgbox %(N)s_Text_DirectorAgain, MSGBOX_DEFAULT
	release
	end

%(N)s_EventScript_DirectorThanks::
	msgbox %(N)s_Text_DirectorThanks, MSGBOX_DEFAULT
	clearflag FLAG_GOT_RADIO_TOWER_CARD_KEY
	release
	end

''' % {'N': N}
for k, v in T.items():
    S += '%s_Text_%s:\n%s\n\n' % (N, k, wrap(v))
open(ROOT + '/data/maps/%s/scripts.inc' % N, 'w').write(S.rstrip('\n') + '\n')
