import sys; sys.argv=['x','none']
exec(open('run_thill.py').read().split("if 'run' in WHICH")[0].replace("if 'walk' in WHICH:","if False:"))
command(18, FIRST); command(18, FIRST+1)
goto('TrainerHill_1F', 12, 3); settle()
for k in (UP, UP, UP, UP, DOWN, UP, UP):
    tap(k, 0.5); time.sleep(1.5); s=S(); print(k, s['x'], s['y'], mname(s), 'facing', s['facing'], 'idle', s['idle'], 'script', s['script'], 'var', var(V('VAR_TEMP_F')))
jt.stop()
