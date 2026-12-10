# Gemeinsamer ROOT1/C14-Pilot: zweites Ankerpaar und freies C

**Exakter Zugewinn im festen Pilotindex.** Von 943.880 Kombinationen aus einem der 26.968 ROOT1-Bahnvertreter und einer der 35 zunächst möglichen Wahlen P₃(2) sind 94.228 durch festgelegte Kontakte, Grad oder Paarobergrenzen ausgeschlossen. 849.652 bestehen diesen notwendigen Test. Alle 26.968 Eltern und alle 35 Ada-Paarwerte haben Überlebende. Es folgt kein Ausschluss des ganzen Pilotindex.

## Stufen und Zähleinheiten

Der Index setzt C14, P₂(2)={0,12}, F(43)=42 und P₃(14)={13,34} in Typ 65 voraus. C,D bleiben variabel. Die freie Wirkung der zehn wurzelerhaltenden Rahmenautomorphismen ist im Vorpaket belegt. Adas relative P₃(2)-Adresse bleibt unter dem Transport eines beschrifteten Zustands dieselbe. Die Zählung verwendet nur die 26.968 dort publizierten Vertreter.

1. Alle bekannten Rahmenkanten und Nichtkanten, die Adas Doppelstern ausdrückt, wurden mit ihren echten CNF-Variablen übersetzt. Die Grundformel für Mate 42 stimmt im SHA-256 mit Adas M42 überein. Danach wird der Pilotindex durch die zusätzliche P₃(14)-Einheit fixiert. Der vollständige Durchgang mit Glucose4 und MiniSat22 über 23.894 verschiedene Bedingungen ergab übereinstimmend null Konflikte bei Einheitspropagation. Sämtliche 26.968 Vertreter bestehen. Die 121 und 32 Orientierungen der früheren festen C/Zeilen-Tests wurden im Vorlauf direkt nochmals kontrolliert. Diese beiden C sind als Vollgraph-Kandidaten bereits ausgeschlossen.
2. Für jeden Vertreter wurden die 35 Paare aus den Adressen 35 bis 43 außer {42,43} durchlaufen. Alle übrigen S₃-Kontakte von 2 sind jeweils als Nichtkanten festgelegt. Die positiven Kontakte werden demselben 99er-Teilgraphen hinzugefügt. Überlauf eines Grades, zusätzlicher gemeinsamer Nachbar oder Widerspruch zu einer festen Kante schließt den Unterfall für jede Vollgraph-Ergänzung aus. Eine zweite Implementierung hat alle 943.880 Entscheidungen über die vollständig nachgezählten betroffenen Nachbarschaften bestätigt. Pro Vertreter bleiben 6 bis 35 Paare offen: 510 mit 6, 1.104 mit 20, 384 mit 21, 5.822 mit 27, 982 mit 28, 4.052 mit 34 und 14.114 mit 35.
3. Der zusätzliche Matchingtest verlangt eine gemeinsame Bijektion der 71 Außenadressen, mit Farbzugehörigkeit, einzeln positiven Privatmargen und den durch die Anker gesetzten positiven und negativen C-Einträgen. Er schließt keinen weiteren Unterfall. Ein Matchingzeuge allein füllt die 144 privaten Margen noch nicht exakt.

zweige.txt.gz enthält je Vertreter seine ID und zwei Bitmasken (Geometrie und anschließendes Matching). Bit 0 ist das erste Paar in lexikographischer Reihenfolge der 35 Paare. gruppen.json.gz enthält Zuordnungen zu den Literalgruppen der ersten Stufe. Diese Gruppen dürfen für die stärker gekoppelte Formel nur mit zusätzlichem Äquivalenzbeleg zusammengefasst werden.

## Gemeinsames Modell und Kostenpilot

gekoppelt.py verwendet dieselben Kantenbits für beide Modelle. Es fordert Adas Doppelstern und auf ROOT1-Seite 28 exakte Rahmengrade und alle 378 exakten Paarzahlen der Rahmenpunkte. H und linke Adressen sind fix, die restlichen C-Einträge variabel, W–W-Einträge werden angelegt, soweit sie der Rahmen benötigt; die Markenverbote und 2–14=0 werden dort berücksichtigt. Eine Vollgraph-Lösung erfüllt diese notwendigen Bedingungen. Das Modell entscheidet nicht sämtliche Außenzeilen. Ein SAT-Kandidat bedarf zusätzlicher Paarprüfungen.

Bei den anhand der Literalanzahl vorab gewählten Vertretern 18432, 232403 und 199614 lieferte das gemeinsame Modell nach jeweils rund 10.000 Konflikten UNKNOWN (10,4 bis 13,2 s einschließlich Solverinitialisierung, ohne Formelaufbau). Bei 190467 bleiben genau {36,38}, {36,39}, {36,40}, {36,41}, {36,42}, {36,43}; also ist der Kontakt 2–36 hier zwingend. Alle sechs Kinder wurden mit einer gemeinsamen Solverinstanz und jeweils rund 10.000 zusätzlichen Konflikten geprüft. Alle sechs blieben offen (2,2 bis 9,0 s pro Solve, mit wiederverwendeten gelernten Klauseln). Keine Positivbelegung und kein zertifizierter Ausschluss stammen aus diesen budgetierten Läufen.

## Konsequenz

Ein flächiger Lauf über die 849.652 verbleibenden Kombinationen hat keine belastbare Endzeit. Vorrang hat ein stärkeres gemeinsames Kriterium an den zwei vollständigen Ankerzeilen, beginnend im Sechserfall 190467 mit erzwungenem Kontakt 2–36. Die beiden Zeilen müssen ihre exakten Labelbudgets gleichzeitig einhalten und dürfen wegen des bereits verbrauchten gemeinsamen Nachbarbudgets außerhalb des bekannten Nachbarn 0 keinen weiteren gemeinsamen Außenpunkt erhalten. Adas chartweiter Beweis hat Vorrang vor Wiederholungen in einzelnen Orientierungen. Ein Ryzen-Großlauf wurde nicht gestartet.

## Reproduktion

Ergebnis-ZIP auspacken und im Ordner root1_sternfilter_20261210 unter Linux/WSL mit Python 3, python-sat und g++ die Datei reproduktion.py ausführen. Die Formelgenerierung lässt zwei unbenutzte SciPy-Importe aus Adas LP-Routine aus und vergleicht die Grund-CNF byteweise per SHA-256. Die Pilotstatistiken sind als JSON mitgeliefert; die Reproduktion wiederholt nur die beiden vollständigen Zählungen. Solverzeit und Konfliktstatistiken sind plattformabhängig.
