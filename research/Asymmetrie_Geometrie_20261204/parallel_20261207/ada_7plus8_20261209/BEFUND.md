# 7+8: Die Schranke steigt von 36 auf 37

**Satz.** Sei r eine Wurzel eines hypothetischen SRG(99,14,1,2) mit
j=D_r−q(r)≤20. Wenn keiner der 128 Selektoren an r eine Achterkoklique
enthält, haben mindestens **37** Selektoren Q=e+2t=35. Außerdem muss
der dreieckserhaltende Nachbar jedes BC6+K3-Selektors in diesem Fall
Q≥37 haben. Die globale 7+8-Abdeckung ist nicht bewiesen.

## 1. Der BC6+K3-Selbstübergang ist unmöglich

Bei einem Wechsel auf der einzigen Achse, die das Dreieck erhält, werden
sechs alte Punkte X gegen sechs neue Y ausgetauscht; U enthält die
15 unveränderten Punkte. Die X–Y-Kanten sind ein partielles Matching.
Die vier möglichen Paare von Streichungsmengen des vorherigen
27er-Siebs sind in BC6_K3.txt belegt. Dessen Abdeckung ist wichtig:
Vier Belege allein würden nicht ausschließen, dass es andere Paare
oder Kreuzmatchings gibt.

verbund/stern.py rekonstruiert die vier gelieferten Belege aus dem
Graph6-Katalog, prüft auch andere Kernisomorphismen und enumeriert
alle noch möglichen partiellen Kreuzmatchings auf diesen vier Paaren.
Die eindeutige Dreiecksmenge darf wegen ihres isolierten K3 auf beiden
Seiten punktweise identifiziert werden. Es bleiben je sechs
Kernisomorphismen mit ausschließlich leerer Kreuzmenge. Die so
erhaltenen 24 unbeschrifteten Verbünde sind alle rollenbewahrend
isomorph (U, X und Y bleiben unterscheidbar) zu der im Skript
hinterlegten 27-Zeilen-Kontrolle.

Jedes der sechs ungewechselten physischen Labels muss in U genau
fünf Punkte, in X genau einen und in Y genau einen enthalten. Für
jede dieser siebenstelligen Kandidatenmengen prüfen wir notwendige
Bedingungen:

1. Für ein Paar von Sternmitgliedern ist Adjazenz plus Zahl gemeinsamer
   Nachbarn im 27er-Verbund höchstens eins, da das Label bereits
   gemeinsamer Nachbar ist.
2. Jedes Mitglied hat höchstens einen Nachbarn im Stern; jeder andere
   Punkt höchstens zwei. Das folgt aus λ=1 und μ=2 mit dem inneren
   Label.
3. Zwei verschiedene sekundäre Sterne müssen verschiedene X- und
   Y-Punkte haben und sich in U in genau einem Punkt schneiden,
   der Adresse dieses Labelpaars.

Es gibt 858 einzelne Sterne, 40.824 verträgliche Paare, 111.312
Dreier- und 13.572 Vierermengen, aber keine verträgliche Fünfermenge.
Sechs wären nötig. Damit entfällt der letzte mögliche Zieltyp mit
Q=35 auf dieser Achse. Q=36 ist bereits im vorigen Paket erledigt.
Beides gilt unter der Kein-Achterkoklique-Annahme an der Wurzel.

Jedes selektorkompatible Außendreieck braucht sechs verschiedene
Achsen und erscheint daher in genau zwei benachbarten Selektoren.
Es trägt einmal pro Würfelparität zur Dreieckssumme bei. Setzt man
c=#BC6+K3, so gilt insbesondere c≤Σ_(Q≥37) t, auch paritätsweise mit
entgegengesetzter Seite. Stärker für den folgenden Grenzfall: Jeder
BC6+K3 liegt in L und muss einen Nachbarn in S haben, weil keine
L–H-Kante existiert und alle Q≤36-Ziele ausscheiden.

## 2. Die letzten beiden Profile bei k=36

Notation wie im Paket „7plus8_36_Selektoren“: L besteht aus Q=35
und aus Q=36 mit t≤1; H aus Q36/t2 und den Klassen Q37/t≥3,
Q38/t≥4, Q39/t≥5 (jeweils nach den bisherigen Ausschlüssen).
S ist der Rest. Keine Würfelkante geht von L nach H. Bei k=36 sind
nur die zwei unten behandelten Profile übrig. Es gelten j=20,
b=35, positives Budget B=40 und T=210 Dreiecksvorkommen,
also **genau 105 auf jeder Parität**.

Nach Weglassen einer festen Koordinate lässt sich jede Parität
bijektiv mit Q_6 identifizieren. Die Nachbarn eines Punktes in der
Gegenparität entsprechen seinem Bild selbst (die weggelassene
Koordinate wechseln) und dessen sechs Nachbarn in Q_6. Sei h(m)
die minimale Größe der geschlossenen Q_6-Nachbarschaft einer
m-Menge, erhältlich aus Harpers simplizialer Ordnung. Für jede
Parität i ist damit h(|L_i|)≤64−|H_(1−i)| und umgekehrt
h(|H_i|)≤64−|L_(1−i)|. profile_paritaet.py prüft alle dazugehörigen
ganzzahligen Aufteilungen.

**Profil A: (|L|,|H|,|S|)=(44,44,40).** Alle 40 positiven Selektoren
haben Kosten 1, gehören zu S und tragen t≤2. Alle H haben Q=36
und t=2. Die Paritätsobergrenze |L_i|+2|H_i|+2|S_i|≥105 lässt
nur die Aufteilung (22,22,20) auf jeder Seite zu. Jetzt haben beide
L-Paritäten in Q_6 genau 22 Punkte und Nachbarschaft genau 42, also
Gleichheit für die Ballgröße 1+6+15. Nach dem Eindeutigkeitssatz
für exakte Hammingkugeln (Räty, Proposition 5) müssen beide
Radius-2-Kugeln sein. H ist auf jeder Seite genau das Komplement
der geschlossenen Nachbarschaft der entgegengesetzten L-Kugel.
Nach Translation der ersten Mitte auf 0 prüft das Skript die 64
möglichen zweiten Mittelpunkte. Sieben sind mit disjunktem L und H
vereinbar und in jedem Fall haben **nur 30** L-Punkte einen
S-Nachbarn. Der alte Zählbeweis verlangt aber mindestens 34
BC6+K3. Widerspruch.

**Profil B: (|L|,|H|,|S|)=(94,9,25).** Alle H- und S-Selektoren
haben positive Kosten, zusammen 40. Die Paritätsbedingungen
lassen vier Aufteilungen zu. Für jede teilen wir die 40 Kosten
ganzzahlig auf beide Seiten auf. Die Rekursion betrachtet alle
positiven Einzelkosten d und verwendet t≤⌊(36+d)/5⌋ (bei d=1,2
verschärft zu 6), passend zur jeweils vorgegebenen Klasse H/S.
Für die beiden Paritäten addieren wir jeweils die maximal mögliche
Dreieckszahl der positiven Selektoren und |L_i|. In **jeder** der
vier Aufteilungen und für **jede** Kostenteilung hat wenigstens
eine Parität Obergrenze höchstens 104 statt der benötigten 105.
Widerspruch, unabhängig vom neuen Selbstübergangsverbot.

## 3. Reichweite

Der nächste noch nicht entschiedene Zieltyp auf dieser Achse hat
Q=37 mit einem oder zwei Dreiecken; Q=37 mit mehr Dreiecken liegt
in H oder ist bereits ausgeschlossen. Das ist keine Aussage, dass
ein solcher beschrifteter Übergang existiert. Das Skript
profil_plus.py ist zusätzliches ganzzahliges Zählsieb zur Orientierung,
kein Existenzbeweis für die noch überlebenden Profile bei k≥37.

## Quellen und Reproduktion

[Vollständiges Prüfpaket mit Daten, Quellcode und Grundlagen](Conway99_Ada_7plus8_37_Selektoren_20261209.zip)

SHA-256: `32ef06eadab46aceb99e6256a3b6760e3bbd77520deec317e1f2079a026a514b`.
Beim Replay aus einem frisch entpackten Archiv stimmten alle vier Ausgaben mit den archivierten Protokollen überein.

- Harper, *Optimal Numberings and Isoperimetric Problems on Graphs*:
  https://doi.org/10.1016/S0021-9800(66)80059-5
- Räty, *Uniqueness in Harper’s vertex-isoperimetric theorem*,
  Proposition 5: https://arxiv.org/abs/1806.11061
- Q35-Katalog: Harrison Pedrero, Kapitel 08, Stand
  d867fb0bc52dbcdeaf23a57020d141ae83391b4f.
- Die beiden vorausgehenden ZIPs mit dem bisherigen Zählsieb und
  der Ausschöpfung des 27er-Übergangs liegen unter grundlagen/.

Mit Python-Standardbibliothek:

    python3 verbund/stern.py
    python3 profile_vorher.py
    python3 profile_paritaet.py
    python3 profil_plus.py

Die Textdateien enthalten die geprüften Ausgaben.
