# Das Norm-16-Feld und die beiden Dreierwege

Rechenbefund vom 27. Dezember 2026 · Zählerkontrolle vom 28. Dezember

## Wann der Befund gilt

Sei $A$ die Adjazenzmatrix eines hypothetischen SRG(99,14,1,2). Vorausgesetzt ist ein ganzzahliges Feld $h$ mit $Ah=-4h$ und $h^\top h=16$. Die **kontaktlosen Stellen** C sind die Nullstellen von h, die keinen Nachbarn im Träger von h besitzen.

Nach den projektinternen Vorstufen liegen je acht Stellen mit Wert +1 und −1 vor. Die 83 Nullstellen gliedern sich nach ihrer Nachbarzahl auf jeder der beiden Seiten in acht Stellen Z mit je zwei Treffern, 64 Stellen U mit je einem und elf Stellen C ohne Treffer. Die Rechnung übernimmt dabei insbesondere die Unabhängigkeit von Z, fünf Kanten und Maximalgrad zwei in C sowie die früheren Komponentenausschlüsse.

**Der dokumentierte Lauf verwirft die Form $C=2P_3\cup K_2\cup3K_1$ unabhängig vom Seidel-Rang.** Hier steht $P_3$ für einen Weg auf drei Punkten. Die Aussage setzt die Korrektheit der Vorstufen und Filter voraus. Sie erzwingt die Existenz des Feldes nicht.

## Welche Fälle durchlaufen wurden

Die 16 Trägerstellen, Z und C bilden zusammen 35 Punkte. Unter den 64 weiteren Punkten haben sieben genau zwei Nachbarn in Z, 34 genau einen und 23 keinen. Für jeden der beiden Dreierwege in C unterscheidet der Lauf drei Fälle nach den Z-Nachbarn der Blätter und der Mitte.

- Bei Typ 0 sind die beiden Blattmengen disjunkt.
- Bei Typ 1 haben sie ein gemeinsames Element und beide treffen die Menge der Mitte.
- Bei Typ 2 haben sie ein gemeinsames Element und genau eine trifft die Menge der Mitte.

H steht für Typ 1 mit 1, K für 1 mit 2 oder 2 mit 2 und T für mindestens einen Typ 0. Die Datei enthält H in zwei unmittelbar aufeinanderfolgenden Teilen H und H2. Auf dem ursprünglichen Eingabestrom liegen T in $[0,39\,928\,703)$, H einschließlich H2 in $[39\,928\,703,66\,050\,447)$ und K in $[66\,050\,447,101\,337\,346)$.

Die sieben zusätzlichen Punkte erhalten ihre Z-Paare, je drei C-Kontakte, je einen Kontakt auf beiden Trägerseiten und gegenseitig verträgliche Kanten. Für die verbleibenden 57 Punkte prüfen die Filter, ob die verfügbaren Kontaktwörter die noch offenen Nachbarschaftsanforderungen abdecken können. Ein **Anker** ist hier die im Protokoll gezählte Belegung nach sieben Zusatzpunkten.

| Teil | Intervalle | Eingaben vor Filter | Nach Filter | Anker | Nach Spaltentest | Nach Sterntests | Am Ende |
|---|---:|---:|---:|---:|---:|---:|---:|
| H | 4 | 5.814.051 | 5.624.557 | 1.676.013 | 5.574 | 0 | 0 |
| H2 | 14 | 20.307.693 | 19.785.803 | 8.636.787 | 45.247 | 0 | 0 |
| K | 24 | 35.286.899 | 34.283.504 | 2.523.635 | 466.356 | 1 | 0 |
| T | 27 | 39.928.703 | 38.861.074 | 2.140.961 | 398.787 | 1 | 0 |
| **Gesamt** | **69** | **101.337.346** | **98.554.938** | **14.977.396** | **915.964** | **2** | **0** |

Die 13.919.197.283 zugeordneten C-Masken sind ein gesonderter Zähler. Zwischen der Ankerbildung und dem Spaltentest verbleiben nach dem notwendigen Kontaktpaar 1.245.553 Anker. Die zwei letzten Kandidaten in Ks20 und Ts23 scheiterten laut Laufbericht an der gemeinsamen Bedarfsprüfung. Die 69 Intervalle zählen ab null innerhalb jeder **gefilterten** Teilliste.

## Was unabhängig ablesbar ist

[intervalle.py](checks/intervalle.py) vergleicht die Grenzen aus [H und K](checks/DuoSlices.txt) sowie [T](checks/DuoTSlices.txt) mit den 69 Intervallzeilen in [DuoSummaryHKT.log](checks/DuoSummaryHKT.log). Es prüft Lückenfreiheit, Größen, die verfügbaren Teilsummen, die beiden gruppenweise ausgewiesenen Sterntreffer und die Übereinstimmung mit dem [leeren Endstrom laut Protokoll](checks/DuoProofHKT.log). Die ungefilterten Eingangsmengen, Maskenzahlen und Sterntreffer stammen aus den vier Teilbilanzen. Die Intervalldateien alleine belegen diese drei Größen nicht.

Der ursprüngliche Lauf meldete 5.660,51561 CPU-Sekunden für H, K und T zusammen und 5.933,20309 CPU-Sekunden einschließlich der Vorstufe. Ein historisches Teilstück von etwa 0,15 CPU-Sekunden war nur schätzbar. Prüfungen nach Laufende sind gesondert zu betrachten.

Die veröffentlichte Zählerkontrolle erzeugt weder die 35er-Grundbelegungen noch die Kontaktwörter neu. Sie prüft auch nicht jede Gramverwerfung. Dies ist ein Ergebnisbericht mit überprüfbaren Summen. Eine vollständige externe Reproduktion benötigt die vorgelagerten Erzeuger und Einzelprüfungen.

## Zwei Formen bleiben offen

Nach den genannten Vorstufen verbleiben $P_3\cup3K_2\cup2K_1$ und $5K_2\cup K_1$. Für sie zusammen meldet der gesonderte Projektlauf 3.486.178 kontrollierte C-Z-Vertreter. Die gemeinsame Fortsetzung zu den beiden Trägerseiten ist offen. Die Zahl der Vertreter ist keine Zahl realisierter Graphen.
