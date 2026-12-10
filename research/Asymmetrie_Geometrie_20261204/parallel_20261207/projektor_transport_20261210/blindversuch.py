"""Jede Kontrolldatei wird in H,C und ein explizit nur auf Anfrage nutzbares D getrennt."""
import csv
import json
from itertools import combinations
from pathlib import Path
from eingaben import HERE, cases99, control, rational_rank
from fortpflanzung import State
from gram import from_frame, predict, Infeasible


def put(state,grams):
    proposed=predict(state.a,grams)
    for i,j,x in proposed:
        state.fix(i,j,x)
    return len(proposed)


def control_trial(matrix,h,k,order,reveal,with_counts):
    st=State(matrix,k)
    grams=from_frame(matrix,h,k)
    initial=st.missing
    stats={}
    stats['rank_S_minus_plus']=[g.rank for g in grams]
    stats['rest_rang_minus_plus']=[g.rank_limit-g.rank for g in grams]
    stats['U']=rational_rank([[1]*(len(matrix)-h)]+[row[h:] for row in matrix[:h]])
    assert stats['U']+sum(stats['rest_rang_minus_plus'])==len(matrix)-h
    anchor=order.index(8),order.index(17)
    stats['gram_anfangsbits']=put(st,grams)
    stats['gram_8_17']=st.a[anchor[0]][anchor[1]]
    if with_counts:
        st.propagate()
    stats['anfangsbits']=initial-st.missing
    stats['anfangs_8_17']=st.a[anchor[0]][anchor[1]]
    track=[]
    asked_bits=0
    eig=grams[0]
    while st.missing:
        # Positive Restnorm ist vor der Antwort aus bekannten Inzidenzen berechenbar.
        available=[(i,u) for i,u in enumerate(eig.ids) if eig.base[i][i]>0]
        if not available:
            raise AssertionError('Rang ausgeschöpft bei freien Bits')
        i,u=min(available,key=lambda e:(st.a[e[1]].count(-1),-eig.base[e[0]][e[0]],order[e[1]]))
        need=st.a[u].count(-1)
        if need:
            answer=reveal(u)
            for v,value in enumerate(answer):
                st.fix(u,v,value)
            asked_bits+=need
        for g in grams:
            g.drop(u,st.a[u])
        added=put(st,grams)
        if with_counts:
            st.propagate()
        track.append(dict(id=order[u],angefragte_bits=need,gram_neu=added,rest=st.missing))
    # Alle zurückgehaltenen Daten erst jetzt zur unabhängigen Endkontrolle auslesen.
    assert all(st.a[i]==reveal(i) for i in range(len(matrix)))
    stats.update(unbekannt_initial=initial,abgefragte_zeilen=sum(t['angefragte_bits']>0 for t in track),
                 abgefragte_bits=asked_bits,alle_bits_verifiziert=True,schritte=track)
    return stats


def partial_trial(matrix):
    h=28
    grams=from_frame(matrix,h,14)
    out=dict(anker_rang=[g.rank for g in grams],rest_rang=[g.rank_limit-g.rank for g in grams])
    st=State(matrix,14)
    try:
        p=predict(st.a,grams)
        out['gram_bits']=len(p)
        out['gram_einsen']=sum(x for _,_,x in p)
        for i,j,x in p: st.fix(i,j,x)
        out['gram_status']='offen'
    except Infeasible as e:
        out['gram_status']=str(e)
    for method in ('grade_paare','kombiniert'):
        sta=State(matrix,14)
        try:
            if method=='kombiniert':
                put(sta,grams)
            sta.propagate()
            out[method]='offen'
        except Infeasible as e:
            out[method]=str(e)
        out[method+'_fixiert']=2485-sta.missing
    return out


def main():
    import sys
    if len(sys.argv)>1 and sys.argv[1]=='99':
        result={key:partial_trial(m) for key,m in cases99()}
        print(result['01'],flush=True)
        (HERE/'kontrollen99.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
        return
    name=sys.argv[1]
    matrix,h,order,reveal=control(name)
    result={}
    for coupled in (True,False):
        stats=control_trial(matrix,h,22,order,reveal,coupled)
        result['mit_zaehlen' if coupled else 'nur_gram']=stats
        print(name,coupled,{k:v for k,v in stats.items() if k!='schritte'},flush=True)
    (HERE/(name+'_blind.json')).write_text(json.dumps(result,indent=2)+'\n')


if __name__ == '__main__':
    main()
