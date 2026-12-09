# Kein dreieckserhaltender BC6-Wechsel nach Q = 40 mit acht Dreiecken

**Satz.** Sei ein Selektor isomorph zu BC6 ⊔ K₃. Durch Wechsel der Achse, die das ausgezeichnete Dreieck erhält, entstehe ein Ziel mit t Dreiecken und Q = e + 2t. Für jeden solchen Wechsel in einem SRG(99,14,1,2) gilt **Q ≥ 4t + 13**. Insbesondere kann ein Ziel mit Q = 40 und t = 8 keine einzige der im Auftrag betrachteten Quellen aufnehmen. Die lokale Aussage gilt an jeder Wurzel.

**Folgerung für die 7+8-Abdeckung.** An jeder Wurzel mit j = Dᵣ − q(r) ≤ 20, an der kein Selektor acht unabhängige Außenecken enthält, müssen mindestens **21 der 128 Selektoren** vom Typ BC6 ⊔ K₃ sein. Die bisherige Untergrenze war 18. Ein Zahlenprofil für c = 21 übersteht das verstärkte Sieb. Seine Belegung auf einem gemeinsamen Würfel ist offen.

## Ein Widerspruch auf den 15 gemeinsamen Adressen

Ein Selektor enthält die 21 Zweiermengen von sieben gewählten inneren Labels. Beim Wechsel eines Labels bleiben 15 Außenecken U erhalten und sechs werden ersetzt. In einem Außendreieck sind die drei Labelpaare disjunkt. Andernfalls hätten zwei benachbarte Dreiecksecken neben der dritten Ecke ein gemeinsames inneres Label, entgegen λ = 1. Somit trifft der zu einer Achse gehörende Sechserstern ein Dreieck in höchstens einer Ecke. Da die Quelle genau ein Dreieck hat und dieses in U bleibt, liegt von den t Zieldreiecken genau eines ganz in U. Jedes andere liefert genau eine Kante in U. Dreieckskanten verschiedener Dreiecke sind disjunkt.

Im Fall (Q,t) = (40,8) hat das Ziel 24 Kanten, und die acht Dreiecke verbrauchen alle 24. Folglich hat U vom Ziel aus genau 3 + 7 = **10 Kanten**.

Die Quelle hat 33 Kanten. Außerhalb ihres isolierten Dreiecks haben zwölf Ecken Grad drei und sechs Ecken Grad vier. Letztere bilden einen Sechszyklus, in der mitgelieferten Nummerierung 15–16–17–19–20–18–15. Werden sechs Ecken außerhalb des Dreiecks entfernt, davon x Ecken vom Grad vier, ist ihre Gradsumme 18 + x. Unter ihnen bleiben mindestens max(0, 2x − 6) Zykluskanten, da das Entfernen der 6 − x übrigen Zyklusecken jeweils höchstens zwei der sechs Zykluskanten trifft. Jede interne Kante wurde in der Gradsumme zweimal gezählt. Daher verbleiben in U mindestens

$$33-(18+x)+\max(0,2x-6)\ \ge\ 12$$

Kanten. Die Quell- und Zielseite beschreiben denselben induzierten Graphen. Damit ist bereits der erste Wechsel unmöglich. Die Abschätzung braucht weder einen Katalog von Q40-Zielen noch eine Fallaufteilung der Beschriftungen dreier Nachbarn.

## Stärkere Fassung für das Zahlensieb

Für den tatsächlich entfernten Sechserstern X gelten zusätzlich zwei notwendige Bedingungen. Zwei Ecken in X haben ihr inneres Label bereits als gemeinsamen Nachbarn. Deshalb ist die Anzahl ihrer gemeinsamen Nachbarn in der Quelle plus dem Indikator ihrer Adjazenz höchstens eins. Weiter hat jede Außenecke v höchstens zwei Nachbarn in X, für v in X höchstens einen. Das folgt, indem man die gemeinsamen Nachbarn von v und dem inneren Label zählt.

Die direkte Aufzählung aller 18 über 6 = 18.564 Streichungen außerhalb des ausgezeichneten Dreiecks liefert das Minimum zwölf. Die beiden Sternbedingungen lassen 751 Streichungen übrig:

| Kanten in U | Anzahl |
|---:|---:|
| 15 | 129 |
| 16 | 330 |
| 17 | 252 |
| 18 | 40 |

Die Rechnung verwendet die einzige Zeile der Originaldatei `q35t1.g6` und schließt alle Beschriftungen ein. Eine der 129 Streichungen ist {3,4,5,9,10,19}. Ob diese als Teil eines vollständigen Wurzelrahmens vorkommt, bleibt offen.

Auf der Zielseite stammen genau t + 2 Kanten von Zieldreiecken in U oder deren erhaltenen Einzelkanten. Darüber hinaus gibt es im gesamten Ziel e − 3t = Q − 5t Kanten, die in keinem Dreieck liegen. Also gilt

$$15\ \le e(U)\ \le (t+2)+(Q-5t)=Q-4t+2.$$

Ein Ziel mit Q < 4t + 13 darf auf der Empfängerseite eines dreieckserhaltenden BC6-Wechsels mit Kapazität null angesetzt werden. Der Zieltyp selbst kann im Würfel weiterhin vorkommen. Für alle übrigen Zieltypen bleibt die Obergrenze t aus den unterscheidbaren Dreiecken bestehen. Bei t = 7 sind höchstens sieben Eingänge möglich, bei t > 7 höchstens sechs: Bei sieben erhaltenden Eingangsachsen müsste genau ein Dreieck je Achse diese Achse auslassen, während jedes der t Dreiecke genau eine auslässt.

## Was im bisherigen Grenzprofil scheitert

Adas konkreter Beleg bei c = 18, (k,j,b) = (57,20,35) weist 18 Quellen der Parität 0 und genau sechs mögliche Ziele der Parität 1 auf, alle mit (Q,t) = (40,8). Ihre gemeinsame Aufnahmekapazität ist null.

Bei den festgehaltenen Paritätssummen aus `ARITHC_GRENZPROFIL.txt` ist auch jede alternative Kostenverteilung unzureichend. Dies lässt sich für die empfangende Parität direkt zeigen. Von der Dreieckssumme 105 können höchstens vier aus L stammen, G trägt null bei. Also müssen die positiven Selektoren mindestens 101 Dreiecke tragen. Neun festgelegte S-Punkte bei (37,2) liefern 18. Es verbleiben sieben positive H-Punkte und sechs weitere S-Punkte. Für d = Q − 36 > 0 beträgt ihr gemeinsames Budget 31, also 18 über dem Sockel von eins pro Punkt.

Für jeden verbleibenden H-Punkt gilt 3t ≤ 15 + 7(d−1), mit Gleichheit nur bei (d,t) = (1,5), da (1,6) durch A = 0 entfällt. Für jeden verbleibenden S-Punkt gilt 3t ≤ 3 + 7(d−1), mit Gleichheit nur bei (1,1) oder (4,8). Das folgt für d = 1,2,3 aus den Klassenobergrenzen und für d ≥ 4 aus t ≤ ⌊(36+d)/5⌋. Die neun S-Punkte bei (1,2) sind bereits abgezogen. Somit können die positiven Punkte zusammen höchstens 18 + 7·5 + 6·1 + 18·7/3 = 101 Dreiecke tragen. Gleichheit ist erzwungen. Das gesamte Zusatzbudget geht an die sechs S-Punkte bei (4,8). Alle sechs haben Kapazität null.

## Vollständiger Anschluss an Adas Paritätssieb

Sei k die Zahl der Q35-Selektoren und c die Zahl der BC6-Quellen darunter. Die Vorstufe liefert k−c ≤ 63 und 3k+c ≥ 142. Wir untersuchen für jedes c alle dadurch verbleibenden k, alle −84 ≤ j ≤ 20, alle 0 ≤ b ≤ 140 und die von Adas Vorstufe zugelassenen Kosten-, Klassen- und Paritätsverteilungen. Mehrere Parameterzeilen können zum selben (k,j,b) gehören. Die dritte Spalte zählt Parameterzeilen mit mindestens einer früher zulässigen Paritätsverteilung. Die vierte zählt die einzelnen früher zulässigen Verteilungen.

| c | Parameterzeilen nach Vorfilter | Zeilen nach bisherigem Sieb | Bisherige Paritätsverteilungen | Verteilungen nach Kapazitätstest |
|---:|---:|---:|---:|---:|
| 18 | 93.065 | 5 | 6 | 0 |
| 19 | 105.654 | 84 | 608 | 0 |
| 20 | 119.661 | 286 | 8.276 | 0 |

Für c = 21 findet die Rechnung erstmals eine zulässige Verteilung bei (k,j,b) = (61,20,35). Die Quellenzahlen beider Paritäten sind 19 und 2. Die verfügbare rechnerische Gesamtkapazität auf den Gegenseiten ist 21 und 3. Die konkreten Multiplizitäten in `grenzzeuge21.json` zeigen, wo die nächste geometrische Frage liegt. Die 19 Quellen haben sieben Ziele bei (Q,t) = (38,3) mit Kapazität höchstens drei. Mindestens fünf dieser sieben müssten je drei Quellen aufnehmen. Die zwei Quellen in Gegenrichtung haben nur ein solches Ziel. Die fünf zusätzlich aufgeführten (40,8)-Selektoren können vorkommen und tragen keine Eingangskapazität bei. Diese Angaben bezeichnen einen einzelnen Zahlenbeleg. Eine Obergrenze von zwei für (38,3) würde diesen Beleg schließen, die übrigen c = 21-Verteilungen wären gesondert zu prüfen.

Als geometrische Vorbedingung für diesen Anschluss muss jedes tatsächlich erhaltene Dreieck T₀ von allen anderen Dreiecken des Ziels knotendisjunkt sein. Denn ein weiteres Dreieck mit einer gemeinsamen Ecke v träfe den Wechselstern in höchstens einer Ecke. Mindestens eine seiner zwei anderen Ecken wäre in U, läge außerhalb T₀ und wäre mit v benachbart. Im Quellgraphen ist T₀ eine isolierte Komponente. Damit widerspricht eine solche Kante der Übereinstimmung auf U. Für drei Eingänge bei t = 3 müssen folglich alle drei Zieldreiecke paarweise knotendisjunkt sein.

## Reproduktion

`schnittpruefung.py` liest den graph6-Katalog und die beiden Originalprotokolle, zählt alle Streichungen und prüft den konkreten Zahlenbeleg. `profilkontrolle.py` kontrolliert die Kapazität beim festen Paritätsprofil mit dynamischer Programmierung. Beide Programme laufen mit der Python-Standardbibliothek.

`anschluss_sieb.py c` behandelt alle Parameter und Orientierungen eines angegebenen c unter den bisherigen notwendigen Bedingungen. Für jede Parität und erreichbare Dreieckssumme maximiert es die Summe der zulässigen Zielkapazitäten. Diese Summe muss wenigstens die Zahl der Quellen der Gegenparität erreichen. `gegenprobe.py c` verwendet Adas bisherigen Paritätstest mit Ausgabe aller erfolgreichen Blätter. Für die neue Bedingung bestimmt die Gegenprobe separat per Bitmengen, welche Dreieckssummen die geforderte Aufnahmekapazität erreichen. Beide Kontrollen setzen dieselben veröffentlichten Vorstufen voraus. Die fünf unveränderten zugehörigen Programme stehen in `vorstufe/`.

Die Eingabedateien stammen aus Adas Paketen `Conway99_Ada_BC6_erzwungen_20261209.zip` und `Conway99_Ada_Q37_Wechsel_Ausschluss_20261209.zip`. Die neue lokale Schranke verwendet nur den bekannten Quellgraphen und die SRG-Parameter.

Die vollständigen Replays für c = 18,19,20 stehen in `sieb18.json` bis `sieb20.json` und `replay18.json` bis `replay20.json`. Bei c = 21 beenden beide Verfahren ihre Suche mit dem ersten erfolgreichen Profil. Der eigene Aufruf für (57,20,35) ist `python -B anschluss_sieb.py 18 --triple 57 20 35`. Für die positiven Einzelbeiträge des neuen Grenzprofils lautet der Aufruf `python -B profilkontrolle.py sieb21.json`. Ein vorgezogener Test für c = 22 ist ebenfalls als reiner Zahlenbeleg beigefügt.
