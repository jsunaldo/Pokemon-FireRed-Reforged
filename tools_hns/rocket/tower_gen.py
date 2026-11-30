"""Generates the Radio Tower 1F-4F scripts.inc (Rocket takeover grunts). Python 3.9."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fr_text import wrap
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def build(name, spec):
    s = '%s_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, %s_OnTransition\n\t.byte 0\n\n%s_OnTransition::\n\tcall EventScript_RadioTowerTakeoverFlags\n\tend\n\n' % (name, name, name)
    for label, trainer, seen, beat, after in spec:
        s += '%s_EventScript_%s::\n\ttrainerbattle_single %s, %s_Text_%sSeen, %s_Text_%sBeaten\n\tmsgbox %s_Text_%sAfter, MSGBOX_AUTOCLOSE\n\tend\n\n' % (name, label, trainer, name, label, name, label, name, label)
    for label, trainer, seen, beat, after in spec:
        for suf, t in (('Seen', seen), ('Beaten', beat), ('After', after)):
            s += '%s_Text_%s%s:\n%s\n\n' % (name, label, suf, wrap(t))
    return s.rstrip('\n') + '\n'
M = ROOT + '/data/maps/GoldenrodCity_RadioTower_%s/scripts.inc'
S = {
 '1F': [('Grunt', 'TRAINER_ROCKET_RT_1F_GRUNT',
         'Stop right there! This RADIO TOWER belongs to TEAM ROCKET now!\n\nNobody gets upstairs!',
         'Ow! You busted my RATICATE!',
         'I thought TEAM ROCKET had disbanded. The boss says it was only a rest.\n\nGo on up if you can. You will not get far.')],
 '2F': [('GruntM', 'TRAINER_ROCKET_RT_2F_GRUNT_M',
         'You came all the way up here? You are not getting past me. The RADIO TOWER is ours!',
         'My WEEZING and MUK could not do it!',
         'The signal from MAHOGANY got cut off, but the boss is still going.'),
        ('GruntF', 'TRAINER_ROCKET_RT_2F_GRUNT_F',
         'We are the new TEAM ROCKET! Hm? Not so new? Details!',
         'I lost... My ARBOK is embarrassed.',
         'Ugh, whatever. The executives will take care of you upstairs.')],
 '3F': [('GruntA', 'TRAINER_ROCKET_RT_3F_GRUNT_A',
         'Hey, kid! You are in a restricted area!',
         'Hmm... I lost.',
         'There is a card key lock on the east stairs. Whoever sits in the office upstairs has the key.'),
        ('GruntB', 'TRAINER_ROCKET_RT_3F_GRUNT_B',
         'The east stairs go to the studio. No civilians allowed!',
         'I should not have messed with you...',
         'The office stairs are in the west. The man up there is acting as the DIRECTOR.')],
 '4F': [('GruntM', 'TRAINER_ROCKET_RT_4F_GRUNT_M',
         'This floor is off limits! Turn back!',
         'Wha...? I lost?',
         'I only do what the executives tell me.'),
        ('Executive', 'TRAINER_ROCKET_RT_EXECUTIVE',
         'I am an EXECUTIVE of TEAM ROCKET. Someone who beat the GYM LEADERS and LANCE should know better than to barge in here.',
         'My plans... crushed!',
         'ARCHER will not forgive this loss, but he will beat you himself.'),
        ('GruntF', 'TRAINER_ROCKET_RT_4F_GRUNT_F',
         'The road to the studio is closed! Nobody goes through!',
         'I have no strength left...',
         'You need a CARD KEY to open the stairs to the studio.')],
}
EXTRA = {'3F': """
@ Card-key lock on the east stairs (coord trigger below the stairs, VAR_ROCKET_ARC == 3): shut until the fake DIRECTOR gives up the CARD KEY.
RA_GoldenrodCity_RadioTower_3F_EventScript_CardReader::
	lockall
	playse SE_PC_ON
	msgbox GoldenrodCity_RadioTower_3F_Text_CardReaderLocked, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, GoldenrodCity_RadioTower_3F_Movement_StepBack
	waitmovement 0
	releaseall
	end

GoldenrodCity_RadioTower_3F_Movement_StepBack:
	walk_down
	step_end

GoldenrodCity_RadioTower_3F_Text_CardReaderLocked:
%s
""" % wrap("A card reader holds the stairs shut.\n\nIt needs a CARD KEY.")}
for f, spec in S.items():
    open(M % f, 'w').write(build('GoldenrodCity_RadioTower_' + f, spec) + EXTRA.get(f, ''))
