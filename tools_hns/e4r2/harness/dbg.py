exec(open('/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-e4r2/tools_hns/e4r2/harness/run_e4r2.py').read())
def main():
    jt.start(); log('booting...'); boot(); command(1)
    try:
        stage(johto=8); setf('FLAG_DEFEATED_LORELEI', False)
        command(10, val('VAR_MAP_SCENE_POKEMON_LEAGUE'), 1)
        goto('PokemonLeague_LoreleisRoom', 6, 6, 'UP')
        s = S(); log('at', s['x'], s['y'], 'facing', s['facing'], 'idle', s['idle'])
        for i in range(70):
            tap(A, 0.3); s = S(); log('tap', i, 'idle', s['idle'], 'script', s['script'], 'battle', s['battle'], repr(sv4()[:30]), s['x'], s['y'], s['facing'])
            if s['battle']: break
    finally:
        jt.stop()
main()
log("DONE")
