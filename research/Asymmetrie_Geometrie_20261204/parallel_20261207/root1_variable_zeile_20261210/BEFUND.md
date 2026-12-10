# ROOT1 mit variabler Zeile und erster gemeinsamer C14-Kontrolle

**Antwort auf den dreistufigen Auftrag:** Für das feste beschriftete ROOT1-Tripel (0,1900,141) lässt sich Außenzeile 29 ergänzen; sogar die gemeinsam geforderten Zeilen 29 und 31 sind realisierbar. Der frühere Widerspruch hängt von C ab. Es folgt kein Ausschluss des ganzen Tripels. Die beiden gefundenen vollständigen Anschlussmatrizen lassen sich ihrerseits nicht zu einem vollen Außenblock D ergänzen.

## Die drei Ebenen

1. Alle vier früheren Belege für eine unmögliche Zeile 29 wurden auf ihren eigenen C reproduziert. Der neue Anschluss C1 (erste.json) hat eine vollständige zulässige Zeile 29 an der linken Adresse {6,13}. Die Suche wechselte die gewöhnliche Permutation und berücksichtigte beide Sonderfarben. Sie nutzte teilweise fixierte Nachbarsuchen zur Zeugenfindung. Für einen Existenzsatz genügt ein einziger vollständig nachprüfbarer Zeuge.
2. Am festen C1 wurden alle 71 Einzelzeilendomänen vollständig abgezählt. 33 sind leer. Die erste leere Domäne in Adressreihenfolge ist 31, linke Adresse {6,10}. Für diese Nullstelle gibt es zusätzlich einen RUP-Widerspruch. Bei C1 hat 29 genau eine mögliche Außenzeile.
3. Erneut variierendes C: Der Zeuge C2 in zweite.json erfüllt beide vollständigen Zeilen gleichzeitig. Die Punkte 29 und 31 sind nicht benachbart und haben genau die gemeinsamen Nachbarn 6 und 92. Der Prüfer rekonstruiert 51 gewöhnliche Zuordnungen und beide Sondermatchings, alle 144 privaten Margen, beide Adressrichtungen sowie alle 378 Paarzahlen im Rahmen. Im gemeinsamen Teilgraphen prüft er sämtliche 4.851 Paarobergrenzen, die Grade und die exakten gemeinsamen Nachbarzahlen für Paare vollständiger Zeilen. Alle Anzahlen bestehen. Die feste Matrix C2 hat jedoch 41 leere Einzelzeilendomänen. Für die erste (28) liegt ein gesondert nachgespielter RUP-Widerspruch vor. Alle Angaben gelten mit der festen linken Adressreihenfolge, auch nach Wechsel des C.

| Zeuge | rechte Adresse 29 | rechte Adresse 31 | Unmögliche Zeile bei festem C |
|---|---|---|---|
| C1 mit Zeile 29 | {16,26} | {18,24} | 31 |
| C2 mit Zeilen 29 und 31 | {16,26} | {17,25} | 28 |

## Abgleich mit Ada auf der festen Kantenstufe

An der ersten ROOT1-Wurzel durchlaufen wir alle 7! mal 2⁷ beschrifteten Partnerzuordnungen. Jede induziert die 84 Adressen eindeutig. Wir ergänzen C14 und P₂(2)={0,12} als vier positive Kontakte sowie die jeweils zehn anderen S₂-Kontakte der beiden Zentren als Nichtkanten. Die acht Typ-65-Marken sind paarweise nicht benachbart. Wir prüfen Konsistenz mit bekannten Nullen und Einsen, alle betroffenen Grad- und Paarobergrenzen. Es werden nur die durch diese Vorgaben festgelegten Kanten eingesetzt. Bei jeder Stufe wird auch eine konkrete Zuordnung nochmals direkt an allen 4.851 Paaren geprüft.

| Festgehaltene ROOT1-Daten | zulässige Zuordnungen aus 645.120 |
|---|---:|
| Rahmen und linke Adressen, freie rechte Ergänzung | 327.020 |
| vollständiges C1 | 5.348 |
| C1 samt Zeile 29 | 3.346 |
| vollständiges C2 | 4.570 |
| C2 samt beiden Zeilen | 1.548 |

Adas Ausgangszahl wird aus den festen Voraussetzungen reproduziert. Eine gemeinsame Bitreihenfolge erlaubt exakte Schnitt- und Vereinigungszahlen unserer Ergebnisse: Die 3.346 Zuordnungen von C1 mit Zeile 29 und die 1.548 von C2 mit zwei Zeilen sind disjunkt. Somit haben mindestens 4.894 verschiedene beschriftete Zuordnungen aus dem Ausgangsraum einen ROOT1-Zeugen mit mindestens Zeile 29 und den genannten festen C14-Kantenbedingungen. Für die Zweizeilenstufe sind mindestens 1.548 belegt. Bei beiden Aussagen ist C außerhalb dieser zwei Beispiele variabel; die anderen Zuordnungen sind dadurch nicht ausgeschlossen. Weder die vollständigen S₂/S₃-Listen noch ihre 144 Querquoten werden auf C14-Seite verlangt. Die 144 ROOT1-Margen sind ein anderes Gleichungssystem.

## Reichweite und Kosten

Zähleinheit der Existenzfrage ist ein festes Tripel. Es ist auf Einzel- und Zweizeilenstufe positiv entschieden, auf voller Graphstufe offen. Von den untersuchten neuen vollständigen C sind zwei durch leere Außenzeilen sicher geschlossen. Eine obere Schranke für die Zahl aller C dieses Tripels wurde nicht gewonnen. Die Orientierungstabelle kann nicht als Anzahl verbleibender Graphen oder als Schätzung einer Brute-Force-Laufzeit verwendet werden. Die C wurden durch beschränkte Nachbarsuchen und lokale SAT-Zeilenenumeration gefunden; offene und erfolglose Suchversuche werden nicht als Ausschluss verwendet. Die Wahrheitsprüfung der Positiv- und Negativzeugen benötigt keine Wiederholung dieser Suche.

## Reproduktion

ZIP auspacken. Im Ordner root1_variable_zeile_20261210 unter Linux/WSL mit Python 3, OR-Tools, python-sat und g++ der Reihe nach `python3 audit.py` und `python3 zertifikate.py` aufrufen. Der erste Lauf prüft die vier alten Belege, die neuen Positivzeugen und alle Orientierungssummen. Der zweite zählt die festen Zeilendomänen und rekonstruiert die beiden neuen RUP-Widersprüche. erste.json und zweite.json enthalten die vollständigen Anschlüsse und Zeilenlisten, bilanz.json enthält Adresszeugen für den gemeinsamen Test, d_belege.json die Leerdomänen und Kurzbelege. Der Zähler für die gemeinsamen 645.120 Orientierungen sowie die zugrunde liegenden Rahmen- und Katalogdaten liegen bei.
