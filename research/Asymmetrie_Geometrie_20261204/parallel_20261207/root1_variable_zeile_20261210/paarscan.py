from templates import *
def main():
    bank=json.loads((out/'bank.json').read_text())
    grouped={}
    for obj in bank:
        key=tuple(tuple(r) for _,r in obj['C'])
        C,vs=grouped.setdefault(key,(obj['C'],{}))
        vs.setdefault(obj['v'],[]).append(obj['row'])
    both=0;paired=0
    for C,vs in grouped.values():
        if len(vs)!=2:continue
        both+=1
        for a,b in product(vs[29],vs[31]):
            if (31 in a)!=(29 in b):continue
            if len(set(a)&set(b))+len(set(sum(C[1],[]))&set(sum(C[3],[])))+int(31 in a)!=2:continue
            paired+=1
            if not violations(C,[29,31],[a,b]):
                path=[s['right'].index(sorted(q)) for _,q in C[:51]]
                (out/'zweite.json').write_text(json.dumps(dict(path=path,C=C,rows=[a,b],second=31))+'\n')
                print('BOTH',both,paired);return
    print(len(grouped),both,paired)
if __name__=='__main__':main()
