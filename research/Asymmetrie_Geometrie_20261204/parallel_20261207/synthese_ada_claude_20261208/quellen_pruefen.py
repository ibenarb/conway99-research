"""Liest alle drei Lieferarchive frisch und führt die archivierten Prüfer aus."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

BASIS = Path(__file__).resolve().parent


def textzeilen(b):
    return [s for s in b.decode('utf-8-sig').splitlines() if s.strip()]


def pruefsummen(manifest, daten):
    namen = set()
    for s in textzeilen(manifest):
        h,n = s.split(maxsplit=1)
        n = n.strip().lstrip('*').removeprefix('./')
        assert hashlib.sha256(daten[n]).hexdigest() == h.lower(),n
        assert n not in namen
        namen.add(n)
    return namen


def entpacken(muster, ziel, unterordner=False):
    with ZipFile(next(BASIS.glob(muster))) as archiv:
        assert archiv.testzip() is None
        daten = {(i.filename.partition('/')[2] if unterordner else i.filename):archiv.read(i)
                 for i in archiv.infolist() if not i.is_dir()}
        name = next(n for n in daten if n in ('SHA256SUMS','SHA256SUMS.txt'))
        assert pruefsummen(daten[name],daten) == set(daten)-{name}
        for n,b in daten.items():
            f = (ziel/n).resolve()
            assert f.is_relative_to(ziel.resolve())
            f.parent.mkdir(parents=True,exist_ok=True)
            f.write_bytes(b)
    print(muster,len(daten)-1,'Manifestdateien bestätigt')


def lauf(p, programm, *args):
    return subprocess.check_output([sys.executable,'-X','utf8','-B',programm,*args],cwd=p)


def main():
    original = {f.name:f.read_bytes() for f in BASIS.glob('Conway99_*') if f.is_file()}
    assert pruefsummen((BASIS/'ORIGINALE.sha256').read_bytes(),original) == set(original)
    with tempfile.TemporaryDirectory() as tr:
        t = Path(tr)
        ada,nachtrag,claude = [t/n for n in ('ada','nachtrag','claude')]
        entpacken('Conway99_Ada_Blockfehler18_Ergebnis*.zip',ada)
        entpacken('Conway99_Ada18_Gegen*.zip',nachtrag)
        entpacken('Conway99_Zwei_Aussenzeilen_Beilagen*.zip',claude,True)
        for n in ('BEWEIS_18.md','pruefe_18.py'):
            assert (ada/n).read_bytes() == (nachtrag/n).read_bytes()
        assert (claude/'BERICHT.md').read_bytes() == next(BASIS.glob('Conway99_Zwei_Aussenzeilen_Bahn3*.md')).read_bytes()
        for p,s,ref in [(ada,'pruefe_18.py','PRUEFAUSGABE.txt'),(nachtrag,'zahlen_19.py','ZAHLEN_19.txt'),
                        (nachtrag,'rahmenvergleich.py','KONTROLLZAHLEN.txt')]:
            assert textzeilen(lauf(p,s)) == textzeilen((p/ref).read_bytes())
            print(s,'Referenz reproduziert')
        for n,l in [('leiter_0-6_pq',6),('f29_0-6',6),('leiter_0-5_pq',5),('f29_0-5',5),('leiter_0-3_pq',3)]:
            s = lauf(claude,'pruefe18.py','aus/'+n+'.json',str(l))
            assert 'ZEUGE GUELTIG' in textzeilen(s)[-1]
        assert textzeilen(lauf(claude,'pruefe_acht.py','aus/acht_zertifikate.json'))[-1]=='18 von 18 Zertifikaten gueltig'
        print('5 Kantenlisten und 18 Spaltenzertifikate geprüft')
    alt = BASIS.parent/'rahmenkopplung_20261208'
    for s,ref in [('pruefe_zeugen.py','ergebnisse.csv'),('tauschparitaet.py','paritaet.csv')]:
        assert textzeilen(lauf(alt,s))==textzeilen((alt/ref).read_bytes())
    assert lauf(alt,'pruefe_rup.py').count(b'RUP_OK')==18
    for s,ref in [('zweigpruefung.py','zweigvertreter.csv'),('restgleichungen.py','restgleichungen.csv')]:
        assert textzeilen(lauf(BASIS,s))==textzeilen((BASIS/ref).read_bytes())
    for s in ('claude_einzelzeilen.py','claude_zeilenpaare.py'):
        print(lauf(BASIS,s).decode('utf8').strip())


if __name__ == '__main__':
    main()
