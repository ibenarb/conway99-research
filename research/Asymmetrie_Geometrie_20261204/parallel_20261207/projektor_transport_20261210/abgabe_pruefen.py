"""Liest die Ergebnisartefakte zurück und vergleicht voneinander unabhängige Befunde."""
import json
from pathlib import Path
from zipfile import ZipFile
from eingaben import HERE

def data(name):
    return json.loads((HERE/name).read_text(encoding='utf-8'))

def main():
    grouped=data('rahmenzahlen.json')
    roots=data('rootzahlen.json')
    assert grouped['summen']['geordnet']==roots['summen']['geordnet']==563
    assert (563+grouped['summen']['tauschbar'])==2*342
    for group in grouped['familien']:
        assert group['ausgeschlossen']==sum(r['bahnen'] for r in roots['roottypen'] if r['familie']==group['familie'])
    with ZipFile(HERE/'root1_rup.zip') as archive:
        proofs=json.loads(archive.read('index.json'))
        assert len(proofs)==90 and sum(i['schritte'] for i in proofs)==13384
        for seed in ('3101','3102'):
            rows=data('root1_zeilen_'+seed+'.json')
            assert {r['v'] for r in rows if not r['anzahl']}=={r['v'] for r in proofs if r['seed']==seed}
    for key in ('root1','13'):
        cols=data('spaltentypen_'+key+'.json')
        assert cols['spalten']['roh_spalten']==2801
        assert sum(cols['paare'].values())=={'root1':2189920,'13':3290002}[key]
    assert data('root1_3101.json')['paare']!=data('root1_3102.json')['paare']
    for name in ('bvls','djematene'):
        stats=data(name+'_blind.json')
        assert all(r['alle_bits_verifiziert'] for r in stats.values())
        assert stats['mit_zaehlen']['abgefragte_zeilen']==21
        assert data('matrixpruefung.json')[name]['rest_raenge']==[68,90]
        assert len(data(name+'_suchkontrolle.json')['loesungen'])==1
    assert data('dreiwurzel_kontrolle.json')['gesamt']==750
    assert all(v['positive']==(340 if k in ('bvls','djematene') else 108) for k,v in data('anschlussproben.json').items())
    assert len(data('zweispalten_belege.json'))==7
    print('Rahmen, Projektoren, Adressen, Zeilenbeweise und Kontrollgraphen abgeglichen.')

if __name__=='__main__':
    main()
