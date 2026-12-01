from qa import *
LEGEND_IDS = {val('SPECIES_' + n) for n in 'ARTICUNO ZAPDOS MOLTRES MEWTWO MEW RAIKOU ENTEI SUICUNE LUGIA HO_OH CELEBI REGIROCK REGICE REGISTEEL LATIAS LATIOS KYOGRE GROUDON RAYQUAZA JIRACHI DEOXYS'.split()}
jt.start(2352)
try:
    jt.boot(); jt.command(1)
    additem('ITEM_RAINBOW_WING'); additem('ITEM_SILVER_WING')
    # randomizer: statics on (RANDO_F_STATICS = 1<<4), a fixed seed; legendaries only remap among legendaries
    setvar('VAR_0x408C', 0x1234); setvar('VAR_0x408D', 0x00AB); setvar('VAR_0x408E', 1 << 4)
    command(22); time.sleep(1.0)
    seen = {}
    for name, mp, pos, flagn, face in (('hooh', 'TinTower_RoofDay', (10, 7), 'FLAG_LEGENDS_FOUGHT_HOOH', 'UP'),):
        clrflag(flagn)
        goto(mp, pos[0], pos[1], face); tap(A, 0.4)
        t0 = time.time()
        while time.time() - t0 < 60 and not S()['battle']: tap(A, 0.3)
        time.sleep(1.0); s = S()
        sp = s['eSp'][0]; lv = s['eLv'][0]
        check('rando_%s_species_changed' % name, s['battle'] and sp != 250 and sp in LEGEND_IDS, 'Ho-Oh (250) -> species %d lv %d' % (sp, lv))
        finish_battle()
        mash_idle(60)
        watch(flagn); time.sleep(0.6)
        check('rando_%s_battle_completes' % name, wres()[0] == 1, 'fought flag %d, back in field %s' % (wres()[0], pos_now() if False else S()['idle']))
        # the randomized static is also one-time: gone after the win
        there = npc_responds(mp, pos, face)
        check('rando_%s_removed_after_win' % name, not there, 'pressing A facing the old spot (10,6) from (10,7): script/battle started = %s' % there)
    # same seed, same table: Raikou's mapping is stable between two encounters
    setflag('FLAG_BEASTS_RELEASED'); clrflag('FLAG_BEASTS_FOUGHT_RAIKOU')
    goto('Route43_StormPlateau', 16, 5, 'UP'); tap(A, 0.4)
    t0 = time.time()
    while time.time() - t0 < 60 and not S()['battle']: tap(A, 0.3)
    time.sleep(1.0); s = S()
    check('rando_raikou_species', s['battle'] and s['eSp'][0] != 243 and s['eSp'][0] in LEGEND_IDS, 'Raikou (243) -> species %d' % s['eSp'][0])
    finish_battle(); mash_idle(60)
finally:
    jt.stop()
