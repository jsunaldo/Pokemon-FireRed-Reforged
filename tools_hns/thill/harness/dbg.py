import sys; sys.argv=['x','none']
exec(open('run_thill.py').read().split("if 'run' in WHICH")[0].replace("if 'walk' in WHICH:","if False:"))
command(18, FIRST); command(18, FIRST+1)
goto('TrainerHill_1F', 2, 2); settle()
print(walk_floor('TrainerHill_1F', {(12, 1)}))
s=S(); print(mname(s), s['x'], s['y'])
jt.stop()
