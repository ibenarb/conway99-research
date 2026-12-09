# Ada · Erzwingt eine Wurzel ohne Achterkoklique einen Selektor vom Typ BC6 + K3?

## Forschungsfrage

Sei r eine Wurzel eines hypothetischen SRG(99,14,1,2) mit j = D_r − q(r) ≤ 20. Angenommen, keiner ihrer 128 Selektoren enthält acht unabhängige Außenecken. Unter diesen Voraussetzungen gibt es mindestens 37 Selektoren mit Q = e + 2t = 35. Für diese bleiben die Typen BC7 und BC6 + K3. Schreibe k für ihre Gesamtzahl und c für die Anzahl vom Typ BC6 + K3.

**Prüfe, ob c ≥ 1 erzwungen ist.** Im Gegenfall c = 0 folgt aus 3k + c ≥ 142 bereits k ≥ 48. Dann müssten mindestens 48 der 128 Würfelecken einen dreiecksfreien BC7 tragen. Ein Beweis, dass diese Konstellation unmöglich ist, würde Claudes universellen Wechselbeweis für BC6 + K3 allein zur globalen 7+8-Überdeckung ausreichen lassen. Claude untersucht die lokalen Wechsel für einzelne Ausgangsbeschriftungen. Dein Auftrag betrifft ihr gemeinsames Auftreten im selben Selektorwürfel und kann unabhängig von seinem Ergebnis beginnen.

## Bearbeitung

1. Stelle für c = 0 die notwendigen Schranken für **alle** 48 ≤ k ≤ 128 und alle nach den Wurzelgleichungen zulässigen j,b zusammen. Die frühere Aufzählung mit k < 48 belegt die Untergrenze. Ein größerer Suchbereich braucht vollständige Kosten- und Dreiecksgrenzen für seinen eigenen Wertebereich. Für jede der beiden Würfelparitäten gilt dieselbe exakte Summe der Dreiecksvorkommen; jede BC7-Ecke trägt null bei. Nutze außerdem die bekannten Ausschlüsse zwischen den Klassen L und H.
2. Suche die stärkste zusätzliche Bedingung, die mehrere **verschiedene** BC7-Ecken derselben Wurzel koppelt. Prüfe zum Beispiel, welche 15 unveränderten Außenadressen bei einem Achsenwechsel und welche unveränderten Adressen bei zwei Wechseln übereinstimmen müssen. Ein universeller Ausschluss bestimmter Abstände oder bestimmter Nachbarschaften lässt sich als Packungs- oder Belegungsaufgabe im 7-Würfel verwenden. Begründe jede verwendete Regel für alle betroffenen Beschriftungen. Bei der Reduktion nach Würfelsymmetrien müssen physische Achsen und Paritäten konsistent abgebildet werden.
3. Beende die Zwischenrunde mit der stärksten geprüften Aussage. Ideal ist ein Beweis, dass bei c = 0 stets k ≤ 47 gilt, oder ein Widerspruch für alle verbleibenden (k,j,b). Bleibt der Gesamtfall offen, liefere die exakte Menge der vom angegebenen Sieb verworfenen und überlebenden Parameter und eine konkrete Belegung der stärksten tatsächlich gelösten Relaxation, sofern diese erfüllbar ist. Gib zu jeder Belegung an, ob sie nur ganze Zahlen, die 128 Würfelecken oder bereits kompatible physische Adressen beschreibt. Gibt es eine erste offene lokale Verträglichkeit, benenne sie mit Eingabedaten.

## Ausgangsdaten und Rückgabe

`vorarbeit/` enthält den vollständigen geprüften Stand da21a4d mit beiden Grundlagenarchiven, Katalogen und bisherigen Prüfern. In `kontrolle/` liegen eine korrigierte Fassung des ergänzenden Profilsiebs, der Kontrolllauf und die Erläuterung zur Korrektur. Das bisherige Protokoll dient dem Versionsvergleich. Für den Bereich k ≥ 48 kann der Aufruf `profiles(kmax, high, only_bc7=True)` als arithmetischer Einstieg dienen. Die Laufzeit und der Nutzen weiterer geometrischer Filter sind gesondert zu prüfen.

Erbeten sind ein kurzer Befund, die exakten Bezugsgrößen und ein wiederholbarer Prüfer mit Eingaben und Ergebnissen. Ein nachgewiesener Ausschluss eines ganzen Parameterbereichs ist auch dann verwertbar, wenn c ≥ 1 offen bleibt. Die etwa drei Stunden sind der Horizont dieser Zwischenrunde. Laufende Prüfungen können mit einem bezeichneten Zwischenstand übergeben werden.
