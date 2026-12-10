from gekoppelt import *
idx=190467
pairs=[q for q in combinations(range(35,44),2) if q!=(42,43)]
record=next(list(map(int,l.split())) for l in gzip.decompress((here/'zweige.txt.gz').read_bytes()).splitlines() if int(l.split()[0])==idx)
remaining=[p for k,p in enumerate(pairs) if record[2]>>k&1]
assert len(remaining)==6
build(idx)
answers=[]
with Solver(name='cadical195',bootstrap_with=m.cnf) as solver:
    for p in remaining:
        x=d.choice(3,p,2)
        start=time.monotonic();solver.conf_budget(10000);before=solver.accum_stats()['conflicts']
        val=solver.solve_limited(assumptions=[x])
        result=dict(pair=p,decision=val,conflicts=solver.accum_stats()['conflicts']-before,seconds=round(time.monotonic()-start,3))
        if val is not None:
            if val:
                (here/f'model_{idx}_{p[0]}_{p[1]}.txt').write_text(' '.join(map(str,solver.get_model())))
            else:
                (here/f'check_{idx}_{p[0]}_{p[1]}.cnf').write_text(m.core().replace(' '+str(len(m.cnf))+'\n',' '+str(len(m.cnf)+1)+'\n',1)+str(x)+' 0\n')
        answers.append(result)
        (here/'sechser.json').write_text(json.dumps(answers,indent=2)+'\n')
        print(result,flush=True)
