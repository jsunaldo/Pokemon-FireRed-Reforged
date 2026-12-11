#!/usr/bin/env python3
"""v3 "fled Rockets" pack (rocket2). Generates the trainer constants/data/scripts and patches the six Johto maps' map.json.
Run from the worktree root:  python3 tools_hns/rocket2/rocket2_gen.py     (idempotent: rewrites the generated files, skips object events already present)

Trainer ids 2539..2549 (2523..2538 are reserved for rematches). Johto-route scaled (src/johto_core.c): top mon of the area = (70 + Johto badges + 1) - 8,
the whole location group shifts together (route_peak_table.h, groups J:RocketFledWell / J:RocketFledUnderground).
Flags: one FLAG_HIDE_FLED_<K> per object (FLAG_EXT_GENERAL 1646..1656, set = hidden) + FLAG_WELL_ROCKETS_CLEARED / FLAG_UG_ROCKETS_CLEARED (1657/1658)
+ FLAG_KURT_THANKED_WELL (1691). Rocket2_OnTransition decides every object's visibility from the warehouse flag, the trainer-defeated flags and the group-cleared flag,
so a save where the Rockets were already beaten is cleaned up on the next map entry. (Old FLAG_HIDE_FLED_ROCKETS = 2030 is retired, never reused.)
"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
FIRST = 2539

# (const suffix, map, x, y, face, sight, sex, leader, name, party, seen, beaten, after)
# party entries: (species, level, moves-or-None); levels are DATA levels (rescaled at battle start).
M, F = 'M', 'F'
T = [
 # ---- Slowpoke Well ----
 dict(k='WELL_GRUNT_A', group='WELL', map='SlowpokeWell_B1F', x=28, y=19, face='LEFT', sight=3, sex=M, name='GRUNT',
      party=[('RATICATE', 33), ('KOFFING', 32), ('ZUBAT', 32)],
      seen="You're that kid from the FIVE\\nISLAND WAREHOUSE!\\pWe ran all the way to JOHTO, and\\nyou followed us?!",
      beaten="Not again!",
      after="Everyone says GIOVANNI is gone.\\nThey're wrong. He's only hiding."),
 dict(k='WELL_GRUNT_B', group='WELL', map='SlowpokeWell_B1F', x=18, y=5, face='RIGHT', sight=3, sex=F, name='GRUNT',
      party=[('EKANS', 32), ('ARBOK', 34), ('GOLBAT', 33)],
      seen="The FIVE ISLAND WAREHOUSE is\\ngone, so SLOWPOKE tails pay our\\pbills now.\\nDon't spoil our business!",
      beaten="Hey, take it easy!\\nThe tails aren't even yours!",
      after="GIOVANNI isn't gone. A BOSS like\\nhim doesn't just quit."),
 dict(k='WELL_GRUNT_C', group='WELL', map='SlowpokeWell_B1F', x=16, y=14, face='DOWN', sight=3, sex=M, name='GRUNT',
      party=[('GRIMER', 32), ('MUK', 34), ('KOFFING', 33)],
      seen="The WAREHOUSE was only the\\nstart. We never believed TEAM\\pROCKET was finished.\\nNot for a second!",
      beaten="The ADMIN will hear about this!",
      after="Brag all you like. The ADMIN\\ndown the WELL is far tougher."),
 dict(k='WELL_LEADER', group='WELL', map='SlowpokeWell_B2F', x=18, y=17, face='LEFT', sight=3, sex=F, leader=True, name='ADMIN',
      party=[('WEEZING', 36, ['SLUDGE_BOMB', 'SMOKESCREEN', 'EXPLOSION', 'HAZE']),
             ('GOLBAT', 36, ['WING_ATTACK', 'CONFUSE_RAY', 'BITE', 'LEECH_LIFE']),
             ('ARBOK', 37, ['SLUDGE_BOMB', 'GLARE', 'BITE', 'SCREECH']),
             ('HOUNDOOM', 38, ['FLAMETHROWER', 'CRUNCH', 'FAINT_ATTACK', 'SMOG'])],
      seen="So you're the one who wrecked\\nour WAREHOUSE.\\pWe will find GIOVANNI, wherever\\nhe is. TEAM ROCKET never ends!",
      beaten="Impossible...\\nEven now, you stop us?",
      after="The rest of us are digging in\\nunder GOLDENROD.\\pThey will keep searching for the\\nBOSS, even if I cannot.\\pEveryone, fall back! We're\\nabandoning the WELL!",
      retreat="The SLOWPOKE WELL falls quiet.\\nTEAM ROCKET has cleared out."),
 # ---- Goldenrod Underground ----
 dict(k='UG_STORAGE_A', group='UG', map='GoldenrodCity_UndergroundStorage', x=21, y=8, face='LEFT', sight=3, sex=F, name='GRUNT',
      party=[('RATICATE', 33), ('MURKROW', 33), ('WEEZING', 34)],
      seen="The WAREHOUSE crates were sent\\nhere for safekeeping.\\pSo were we! Prepare to lose!",
      beaten="Crushed like a crate...",
      after="GIOVANNI won't just vanish.\\nTEAM ROCKET will be back on top."),
 dict(k='UG_STORAGE_B', group='UG', map='GoldenrodCity_UndergroundStorage', x=11, y=15, face='UP', sight=3, sex=M, name='GRUNT',
      party=[('HOUNDOUR', 33), ('HOUNDOUR', 33), ('MUK', 34)],
      seen="Quiet! We're waiting for word\\nfrom the BOSS.\\pYou think he's gone? Guess again!",
      beaten="Whoa. That's real power.",
      after="Waiting is the job.\\nWe'll wait right here."),
 dict(k='UG_SWITCH_A', group='UG', map='GoldenrodCity_UndergroundSwitches', x=21, y=6, face='RIGHT', sight=3, sex=M, name='GRUNT',
      party=[('DROWZEE', 32), ('ZUBAT', 32), ('HYPNO', 35), ('GOLBAT', 34)],
      seen="Did GIOVANNI send you?\\pNo? Then you're just that meddler\\nfrom FIVE ISLAND!",
      beaten="No word from the BOSS, and now\\nthis...",
      after="If GIOVANNI is truly gone, who\\nis going to tell us so?"),
 dict(k='UG_SWITCH_B', group='UG', map='GoldenrodCity_UndergroundSwitches', x=21, y=13, face='RIGHT', sight=3, sex=F, name='GRUNT',
      party=[('ARBOK', 34), ('RATICATE', 34), ('MURKROW', 34)],
      seen="We scattered after the\\nWAREHOUSE, but we regroup here.\\pYou won't tell a soul!",
      beaten="We were so close to regrouping...",
      after="We'll keep to the shadows until\\nthe BOSS calls."),
 dict(k='UG_TUNNEL_A', group='UG', map='GoldenrodCity_UndergroundTunnel', x=5, y=23, face='LEFT', sight=3, sex=M, name='GRUNT',
      party=[('GOLBAT', 35), ('KOFFING', 33), ('WEEZING', 35)],
      seen="The UNDERGROUND is a perfect\\nplace to hide.\\pWho would look beneath GOLDENROD?\\nYou did, apparently!",
      beaten="I should have guarded the exit.",
      after="Our ADMIN holds the end of the\\ntunnel. Good luck with that."),
 dict(k='UG_TUNNEL_B', group='UG', map='GoldenrodCity_UndergroundTunnel', x=5, y=17, face='LEFT', sight=3, sex=F, name='GRUNT',
      party=[('MUK', 35), ('HYPNO', 34), ('RATICATE', 33)],
      seen="Shh! Keep it down.\\pThere's a rumor that GIOVANNI\\nbroke up TEAM ROCKET. Lies!",
      beaten="Hey! I said keep it down!",
      after="Rumors fade fast. The BOSS will\\nreturn and prove them wrong."),
 dict(k='UG_LEADER', group='UG', map='GoldenrodCity_UndergroundTunnel', x=12, y=13, face='UP', sight=3, sex=M, leader=True, name='ADMIN',
      party=[('HOUNDOOM', 38, ['FLAMETHROWER', 'CRUNCH', 'FAINT_ATTACK', 'SMOG']),
             ('CROBAT', 37, ['WING_ATTACK', 'TOXIC', 'CONFUSE_RAY', 'BITE']),
             ('WEEZING', 37, ['SLUDGE_BOMB', 'SMOKESCREEN', 'EXPLOSION', 'HAZE']),
             ('MUK', 37, ['SLUDGE_BOMB', 'MINIMIZE', 'ACID_ARMOR', 'BODY_SLAM'])],
      seen="You wrecked our WAREHOUSE on\\nFIVE ISLAND. Now my tunnel?\\pGIOVANNI isn't gone. I'd stake\\nmy rank on it!",
      beaten="My rank... my team...",
      after="Believe what you like.\\nTEAM ROCKET isn't done yet.\\pBut this tunnel is lost.\\nEveryone, pull out! Fall back!",
      retreat="The UNDERGROUND falls quiet.\\nTEAM ROCKET has cleared out."),
]
GROUP = {'SlowpokeWell_B1F': 'J:RocketFledWell', 'SlowpokeWell_B2F': 'J:RocketFledWell'}
PIC = {M: ('TRAINER_PIC_ROCKET_GRUNT_M', 'TRAINER_ENCOUNTER_MUSIC_MALE', 'OBJ_EVENT_GFX_ROCKET_M'),
       F: ('TRAINER_PIC_ROCKET_GRUNT_F', 'TRAINER_ENCOUNTER_MUSIC_FEMALE | F_TRAINER_FEMALE', 'OBJ_EVENT_GFX_ROCKET_F')}
SHORT = {'SlowpokeWell_B1F': 'SlowpokeWell_B1F', 'SlowpokeWell_B2F': 'SlowpokeWell_B2F'}

def camel(k):
    return ''.join(p.capitalize() for p in k.split('_'))

for i, t in enumerate(T):
    t['id'] = FIRST + i
    t['const'] = 'TRAINER_ROCKET2_' + t['k']
    t['sym'] = 'Rocket2' + camel(t['k'])
    t['script'] = 'Rocket2_EventScript_' + camel(t['k'])
LAST = FIRST + len(T) - 1
HIDE_BASE = 1646
for i, t in enumerate(T):
    t['hide'] = 'FLAG_HIDE_FLED_' + t['k']
    t['hide_n'] = HIDE_BASE + i
    t['localid'] = 'LOCALID_ROCKET2_' + t['k']
CLEARED = {'WELL': ('FLAG_WELL_ROCKETS_CLEARED', HIDE_BASE + len(T)), 'UG': ('FLAG_UG_ROCKETS_CLEARED', HIDE_BASE + len(T) + 1)}
KURT_FLAG = ('FLAG_KURT_THANKED_WELL', 1691)
LEADER = {t['group']: t for t in T if t.get('leader')}

def w(path, s):
    open(path, 'w').write(s)

# ---------------------------------------------------------------- constants
c = ["// v3 \"fled Rockets\" pack (generated by tools_hns/rocket2/rocket2_gen.py). Ids %d..%d (2523..2538 stay reserved for rematches)." % (FIRST, LAST),
     "// Johto-route scaled (IsJohtoRouteScaledTrainer): Slowpoke Well + the Goldenrod Underground, hidden until the Five Island warehouse is cleared."]
for t in T:
    c.append("#define %-40s %d" % (t['const'], t['id']))
c += ["#define TRAINER_ROCKET2_FIRST                    %d" % FIRST,
      "#define TRAINER_ROCKET2_LAST                     %d" % LAST,
      "#define TRAINER_ROCKET2_COUNT_END                %d // first id after the rocket2 block" % (LAST + 1), ""]
w('include/constants/opponents_rocket2.h', '\n'.join(c))

# ---------------------------------------------------------------- trainers + parties
tr = ["// Generated by tools_hns/rocket2/rocket2_gen.py; included inside gTrainers[]."]
pt = ["// v3 fled Rockets (rocket2). Levels are DATA levels; JohtoRouteScaleLevel() rescales the whole location group at party creation."]
for t in T:
    pic, mus, _ = PIC[t['sex']]
    leader = t.get('leader')
    custom = any(len(p) > 2 for p in t['party'])
    if leader:
        ai = "AI_SCRIPT_CHECK_BAD_MOVE | AI_SCRIPT_TRY_TO_FAINT | AI_SCRIPT_CHECK_VIABILITY"; items = "{ITEM_HYPER_POTION}"
    else:
        ai = "AI_SCRIPT_CHECK_BAD_MOVE"; items = "{}"
    tr.append("""    [%s] = {
        .trainerClass = TRAINER_CLASS_TEAM_ROCKET,
        .encounterMusic_gender = %s,
        .trainerPic = %s,
        .trainerName = _("%s"),
        .items = %s,
        .doubleBattle = FALSE,
        .aiFlags = %s,
        .party = %s(sParty_%s),
    },""" % (t['const'], mus, pic, t['name'], items, ai, 'ITEM_CUSTOM_MOVES' if custom else 'ITEM_DEFAULT_MOVES', t['sym']))
    if custom:
        pt.append("static const struct TrainerMonItemCustomMoves sParty_%s[] = {" % t['sym'])
        for p in t['party']:
            mv = ', '.join('MOVE_' + m for m in p[2])
            pt.append("    { .iv = 120, .lvl = %d, .species = SPECIES_%s, .heldItem = ITEM_NONE, .moves = {%s} }," % (p[1], p[0], mv))
    else:
        pt.append("static const struct TrainerMonItemDefaultMoves sParty_%s[] = {" % t['sym'])
        for p in t['party']:
            pt.append("    { .iv = 100, .lvl = %d, .species = SPECIES_%s, .heldItem = ITEM_NONE }," % (p[1], p[0]))
    pt.append("};\n")
w('src/data/trainers_rocket2.h', '\n'.join(tr) + '\n')
w('src/data/trainer_parties_rocket2.h', '\n'.join(pt))

# ---------------------------------------------------------------- flags
fl = ["// v3 fled Rockets (rocket2), generated by tools_hns/rocket2/rocket2_gen.py. FLAG_EXT_GENERAL range is 0..2047; ids here: 1646..1658 + 1691.",
      "// FLAG_EXT_GENERAL(2030) was the old shared FLAG_HIDE_FLED_ROCKETS and is retired (never reuse: saves in the wild may have it set)."]
for t in T:
    fl.append("#define %-34s FLAG_EXT_GENERAL(%d) // %s hidden / gone (set = hidden; Rocket2_OnTransition recomputes it from the trainer-defeated flag)" % (t['hide'], t['hide_n'], t['k']))
for g, (fn, n) in CLEARED.items():
    fl.append("#define %-34s FLAG_EXT_GENERAL(%d) // the leader was beaten and the whole %s group pulled out (also self-healed on map load from the leader's trainer flag)" % (fn, n, g))
fl.append("#define %-34s FLAG_EXT_GENERAL(%d) // KURT thanked the player once for clearing SLOWPOKE WELL" % KURT_FLAG)
w('include/constants/flags_rocket2.h', '\n'.join(fl) + '\n')

# ---------------------------------------------------------------- scripts + text
s = ["@ v3 \"fled Rockets\" pack (rocket2): the Rockets who ran from the Five Island warehouse now hide in Slowpoke Well and the Goldenrod Underground,",
     "@ and the warehouse's shipping log points at Goldenrod and Mahogany. Generated by tools_hns/rocket2/rocket2_gen.py (trainers); the log is hand-written below.",
     "@ Each Rocket leaves for good after the battle; the leader's win also clears the rest of the group.",
     "",
     "@ Map OnTransition: every object's visibility is recomputed from state, so saves that already beat them are cleaned up on the next entry.",
     "@ visible = warehouse cleared AND this trainer not defeated AND the group not cleared. A beaten leader marks the group cleared (self-heal).",
     "Rocket2_OnTransition::",
     "\tcall Rocket2_EventScript_FledRocketsTransition",
     "\tend",
     "",
     "@ shared by Rocket2_OnTransition and by maps with their own OnTransition (GoldenrodCity_UndergroundTunnel calls it directly)",
     "Rocket2_EventScript_FledRocketsTransition::"]
for g, (fn, n) in CLEARED.items():
    s.append("\tcall Rocket2_EventScript_Heal%s" % g)
for t in T:
    s.append("\tcall Rocket2_EventScript_Vis_%s" % t['k'])
s += ["\treturn", ""]
for g, (fn, n) in CLEARED.items():
    s += ["Rocket2_EventScript_Heal%s::" % g,
          "\tgoto_if_defeated %s, Rocket2_EventScript_Heal%s_Set" % (LEADER[g]['const'], g),
          "\treturn", "",
          "Rocket2_EventScript_Heal%s_Set::" % g,
          "\tsetflag %s" % fn,
          "\treturn", ""]
for t in T:
    s += ["Rocket2_EventScript_Vis_%s::" % t['k'],
          "\tgoto_if_unset FLAG_DEFEATED_ROCKETS_IN_WAREHOUSE, Rocket2_EventScript_Hide_%s" % t['k'],
          "\tgoto_if_defeated %s, Rocket2_EventScript_Hide_%s" % (t['const'], t['k']),
          "\tgoto_if_set %s, Rocket2_EventScript_Hide_%s" % (CLEARED[t['group']][0], t['k']),
          "\tclearflag %s" % t['hide'],
          "\treturn", "",
          "Rocket2_EventScript_Hide_%s::" % t['k'],
          "\tsetflag %s" % t['hide'],
          "\treturn", ""]
for t in T:
    s.append("%s::" % t['script'])
    s.append("\ttrainerbattle_single %s, %s_Text_Seen, %s_Text_Beaten, %s_Leave" % (t['const'], t['script'], t['script'], t['script']))
    s.append("\tmsgbox %s_Text_After, MSGBOX_AUTOCLOSE" % t['script'])
    s.append("\tend\n")
    # after the win: the last line, then he leaves for good (fade, remove, stay hidden)
    s.append("%s_Leave::" % t['script'])
    s.append("\tmsgbox %s_Text_After, MSGBOX_DEFAULT" % t['script'])
    s.append("\tclosemessage")
    s.append("\tfadescreen FADE_TO_BLACK")
    if t.get('leader'):
        # the whole group pulls out: hide flags for every member, remove the ones standing on this map, mark the group cleared
        for m in T:
            if m['group'] != t['group']:
                continue
            s.append("\tsetflag %s" % m['hide'])
            if m['map'] == t['map']:
                s.append("\tremoveobject %s" % m['localid'])
        s.append("\tsetflag %s" % CLEARED[t['group']][0])
        s.append("\tfadescreen FADE_FROM_BLACK")
        s.append("\tmsgbox %s_Text_Retreat, MSGBOX_DEFAULT" % t['script'])
    else:
        s.append("\tremoveobject %s" % t['localid'])
        s.append("\tsetflag %s" % t['hide'])
        s.append("\tfadescreen FADE_FROM_BLACK")
    s.append("\trelease")
    s.append("\tend\n")

def string_block(label, txt):
    lines = txt.split('\\n')
    out = ["%s:" % label]
    # split into .string lines at \n / \p keeping the escapes at the end of the previous line (repo style)
    parts = re.split(r'(\\n|\\p|\\l)', txt)
    cur = ''
    segs = []
    for p in parts:
        if p in ('\\n', '\\p', '\\l'):
            cur += p
            segs.append(cur); cur = ''
        else:
            cur += p
    if cur:
        segs.append(cur)
    for j, sg in enumerate(segs):
        out.append('\t.string "%s%s"' % (sg, '$' if j == len(segs) - 1 else ''))
    return '\n'.join(out)
for t in T:
    # paragraphs: first break in a box is \n, a third row would need \l (none used); rewrite plain \n after a \n inside a box as-is
    s.append(string_block('%s_Text_Seen' % t['script'], t['seen']) + '\n')
    s.append(string_block('%s_Text_Beaten' % t['script'], t['beaten']) + '\n')
    s.append(string_block('%s_Text_After' % t['script'], t['after']) + '\n')
    if t.get('retreat'):
        s.append(string_block('%s_Text_Retreat' % t['script'], t['retreat']) + '\n')
w('data/scripts/rocket2.inc', '\n'.join(s))

# ---------------------------------------------------------------- map.json + map scripts
by_map = {}
for t in T:
    by_map.setdefault(t['map'], []).append(t)
for m, ts in by_map.items():
    p = 'data/maps/%s/map.json' % m
    d = json.load(open(p))
    mine = {t['script'] for t in ts}
    for t in ts:
        mt = 'MOVEMENT_TYPE_FACE_' + t['face']
        obj = {
            'graphics_id': PIC[t['sex']][2], 'x': t['x'], 'y': t['y'], 'elevation': 0, 'movement_type': mt,
            'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NORMAL',
            'trainer_sight_or_berry_tree_id': str(t['sight']), 'script': t['script'], 'flag': t['hide'], 'local_id': t['localid']}
        for i, o in enumerate(d['object_events']):
            if o.get('script') == t['script']:
                d['object_events'][i] = obj      # replace in place: keep the object's index (other objects' numeric local ids depend on order)
                break
        else:
            d['object_events'].append(obj)
    open(p, 'w').write(json.dumps(d, indent=2) + '\n')
    sp = 'data/maps/%s/scripts.inc' % m
    txt = open(sp).read()
    if 'Rocket2_OnTransition' not in txt and 'Rocket2_EventScript_FledRocketsTransition' not in txt:
        mm = re.search(r'^(\w+_MapScripts)::\n((?:\tmap_script [^\n]*\n)*)\t\.byte 0\n', txt, re.M)
        assert mm, m
        new = '%s::\n%s\tmap_script MAP_SCRIPT_ON_TRANSITION, Rocket2_OnTransition\n\t.byte 0\n' % (mm.group(1), mm.group(2))
        assert 'MAP_SCRIPT_ON_TRANSITION' not in mm.group(2), m + ' already has an OnTransition: merge by hand'
        txt = txt[:mm.start()] + new + txt[mm.end():]
        open(sp, 'w').write(txt)
print('rocket2: %d trainers %d..%d' % (len(T), FIRST, LAST))
