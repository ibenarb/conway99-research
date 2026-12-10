# ROOT1 ab der leeren Zuordnung · 10. Dezember 2026

**Bis Tiefe sechs bleiben 97.390.118 Präfixe offen.** Eine ungegliederte Verteilung dieses Baums auf Ryzen ist derzeit nicht begründet. Für den gewählten ersten privaten Labelstern können wir seine 1.849.970.706 lokal verträglichen Reihenfolgen durch 146.153 Mengen rechter Bilder darstellen. Die Eingaben wurden aus dem 28er-Rahmen und seinen beiden Adresslisten gewonnen. Keine Nähe zu einer vorgegebenen Saat ist vorausgesetzt.

## Vollständiger Baum

Linke und rechte Adressen sind lexikographisch nummeriert. Wir beginnen beim kürzesten gewöhnlichen linken Labelstern, bei Gleichstand nach Summe der anfänglichen Domänengrößen und Label. Das ergibt privates Label 6 (interner Index 2). Die acht zugehörigen linken Adressen kommen zuerst, untereinander nach Domänengröße und Adresse geordnet. Jede C-Ergänzung bestimmt eindeutig ein Präfix auf jeder Tiefe. Die Spalte „versucht“ enthält alle noch unbenutzten rechten Bilder an allen offenen Elternknoten. Ein offener Knoten hat allein die aufgeführten notwendigen Tests bestanden.

| Tiefe | Versucht | Private Paarzahl ausgeschöpft | Zusätzlich durch gewöhnliches Matching | Zusätzlich durch exakte Prüfung des ersten Sterns | Offen | Gesamtzeit bis Tiefe in s |
|---:|---:|---:|---:|---:|---:|---:|
|1|51|16|0|0|35|0,00011|
|2|1.750|658|0|0|1.092|0,00150|
|3|53.508|25.121|0|0|28.387|0,0543|
|4|1.362.576|786.838|0|0|575.738|0,971|
|5|27.059.686|18.373.033|0|0|8.686.653|14,43|
|6|399.586.038|301.884.006|83.632|228.282|97.390.118|156,85|

Nach jeder Setzung vermindern sich vier private Margen um eins. In der regulären Regelreihenfolge folgen ein perfektes Matching zwischen übrigen gewöhnlichen Adressen mit einzeln positiver Restkapazität, die verfügbare Zahl von Bildern/Zugängen je Fokuslabelpaar, getrennte Matchings für die beiden Sonderfarben und schließlich eine exakte lokale Ergänzung des Fokussterns bei höchstens fünf verbleibenden gewöhnlichen Positionen. Beim letzten Test müssen die Beiträge seiner Sonderadressen innerhalb ihrer zulässigen Farbklassen Platz finden. Die beiden mittleren Regeln schließen bis Tiefe sechs erstmals jeweils null Äste. Der vollständige 51er-Blattprüfer enumeriert das erste Sondermatching und prüft das erzwungene zweite direkt. Jeder zulässigen Färbung der alternierenden Pfade und Zyklen entspricht genau eine Ausgabe. Die 28 bekannten C werden auf fünf gewöhnlichen Blättern mit 4, 8, 8, 4 und 4 Ergänzungen zurückgewonnen.

Auf Tiefe sechs verbrauchten Aufbau der Domänen samt gewöhnlichem Matching 60,17 s, einfache Fokuskapazitäten 5,26 s, Sondermatchings 49,45 s und exakte Fokusprüfung 20,74 s. Das sind gemessene Zeiten der letzten Stufe im instrumentierten Durchgang; Traversierung, frühere Stufen und übrige Arbeit sind in der Gesamtzeit enthalten. Der Größenordnung nach wurden 2,55 Millionen Versuche der sechsten Stufe je Sekunde Gesamtzeit bearbeitet. Alle wissenschaftlichen Ausgaben eines zweiten vollständigen Durchgangs stimmen überein.

### Zwei kurze Zeugen und eine schnellere Zählung

Beim Präfix (0,1,13,45,32,44) haben die gewöhnlichen Positionen 6 und 7 zusammen nur noch das rechte Bild 47. Ihr Hall-Defizit ist eins. Beim Präfix (22,27,46,43,44,47) benötigen zwei rechte Labels, die für beide Sonderfarben unerreichbar sind, je zwei weitere Beiträge. Es bleiben zwei gewöhnliche Plätze. Beide müssten dasselbe Labelpaar als Bild bekommen. Das verletzt die Injektivität. Alle diese Positions- und Bildnummern sind nullbasiert.

Allgemein können m gewöhnliche Plätze zu diesen zwei Sonderfarben-unerreichbaren Labels höchstens m+1 beitragen, oder höchstens m, wenn das einzige beide Labels tragende rechte Bild fehlt oder schon belegt ist. Diese einfache Schranke erfasst auf Stufe sechs exakt alle 228.282 bisherigen Fokus-Ausschlüsse. Der Test, ob die zwei verbleibenden gewöhnlichen Fokusplätze verschiedene Bilder bekommen können, erfasst die anderen 83.632. Der vollständige spezialisierte Durchgang in zweilabel.cpp ergibt dieselben 97.390.118 offenen Knoten in 3,44 s einschließlich Gegenprüfung der Zweilabel-Verwerfungen. Der Zeitfaktor um 46 bezieht sich auf diesen Baum bis Tiefe sechs. Wichtig für die Bewertung ist, dass sämtliche Zusatzregeln zusammen auf dieser Tiefe nur 0,3193 Prozent der 97.702.032 nach den Margen übrig gebliebenen Versuche entfernen.

## Vier Teilbäume bis Tiefe zehn

Ausgewählt sind das lexikographisch erste offene Sechserpräfix und alle verschiedenen Sechserpräfixe der fünf bekannten rahmenverträglichen Kontrollblätter. Sie sind disjunkt. Drei sind absichtlich anhand der bekannten C gewählt. Eine Hochrechnung auf andere Äste wäre unbegründet.

| Rechte Bilder des Präfixes | Offen bei Tiefe 7 | Tiefe 8 | Tiefe 9 | Tiefe 10 |
|---|---:|---:|---:|---:|
|0,1,12,33,43,42|4|8|240|6.036|
|50,21,48,16,2,15|10|30|726|17.964|
|49,21,48,16,2,15|8|18|448|11.134|
|48,42,19,1,3,16|7|26|772|19.384|

Der Übergang zur neunten Position beginnt einen anderen Teil des Rahmens. Die zusätzliche Einzelkapazität schließt auf Stufe acht in zweien dieser Teilbäume acht bzw. zwei Äste. Alle Zahlen einschließlich Prüfsummen und repräsentativer Verwerfungen sind in den teil-Dateien enthalten.

## Mengen der rechten Bilder

Für ein privates linkes Label a projizieren wir die gewöhnliche Permutation auf alle linken Adressen, die a tragen. Die rechte Bildmenge bildet einen einfachen Graphen auf den zwölf rechten Privatlabels. Die Grade dieses Graphen sind die privaten Sollzahlen der Zeile a abzüglich der hier null oder zwei erforderlichen Sonderbeiträge. Rechte Adressen müssen existieren, rechte Bilder verschieden und alle vier privaten Margen jeder zugeordneten Spalte positiv sein. Die verbleibenden Margen der anderen Labels werden in dieser Projektion nicht gemeinsam geprüft.

Die zugelassenen Gradvektoren werden dedupliziert. Jeder Bildgraph gehört zu genau einem Vektor. Das Programm enumeriert einfache Teilgraphen des rechten Adressgraphen mit diesen Graden. Je Bildmenge ist die Zahl der lokalen Zuordnungen die Permanente der Matrix zulässiger Slot-Bild-Paare. Beim beschrifteten ROOT1-Rahmen hat die Matrix der verbotenen Einträge Zeilen- und Spaltengrad höchstens zwei. Ihre Zusammenhangskomponenten sind Pfade und Zyklen. Die Rook-Polynome (Anzahlen der Matchings nach Größe) dieser Komponenten ergeben die Permanente per Inklusion-Exklusion; jede neu auftretende Komponentensignatur wird zusätzlich mit einer Teilmengen-DP geprüft. Für den ganzen Fokusstern bestätigt ein zweites Programm mit anderer Graphaufzählung und gewöhnlicher Teilmengen-DP beide exakten Zahlen.

| Rahmenlabels a | Gewöhnliche Positionen | Bildmengen pro Stern | Geordnete Zuordnungen pro Stern |
|---|---:|---:|---:|
|3, 5|11|173.365|1.017.009.008.918|
|6, 9, 10, 12, 14|8|146.153|1.849.970.706|
|7, 8, 11, 13, 15|8|142.191|1.786.263.196|

### Schranke für den ganzen beschrifteten Rahmen

Sei X eine gleichverteilte rahmenverträgliche gewöhnliche Zuordnung (bei leerer Menge ist die Schranke trivial). Schreibe die Entropie der Projektion auf jeden Stern in derselben Koordinatenreihenfolge per Kettenregel. Konditionieren auf alle früheren Koordinaten kann die bedingte Entropie nur verringern. Da jede der 51 Koordinaten in genau zwei Sternen liegt, ist die Summe der zwölf Projektionsentropien mindestens 2 H(X). Jede Projektionsentropie ist höchstens der Logarithmus der in der Tabelle gezählten lokalen Zuordnungen P_a. Damit gilt für die Anzahl gewöhnlicher Zuordnungen die obere Schranke floor(sqrt(product P_a)). Einschließlich höchstens 32 Zweifarben-Ergänzungen sind es höchstens gerundet 6,461 × 10^59 beschriftete C. Die genaue Ganzzahl steht in bilanz.json. Gegenüber der vorausgehenden Schranke 7,592 × 10^61 ist das ein Faktor 117,5. Beide Schranken sind obere Abschätzungen und messen keinen Prozentsatz ausgeschlossener Graphen.

### Zwei Sterne gleichzeitig

Wähle zu jedem privaten Label a eine Bildmenge S_a. Zwei Mengen müssen sich in genau einem rechten Bild schneiden, wenn es die gewöhnliche linke Adresse mit diesen beiden Labels gibt, sonst müssen sie disjunkt sein. Zusätzlich muss jedes rechte Bild in genau zwei Mengen liegen. Unter diesen Voraussetzungen legt der Schnitt die vollständige gewöhnliche Zuordnung eindeutig fest. Die rekonstruierten Spalten und die privaten Margen einschließlich der gemeinsamen exakten Zweifarben-Ergänzung sind anschließend zu prüfen; D bleibt eine weitere Aufgabe. Umgekehrt erfüllt jede rahmenverträgliche Zuordnung alle diese Bedingungen. Das Verfahren setzt keine Symmetrie des gesuchten Graphen voraus.

| Linke Rahmenlabels | Erforderliche Schnittgröße | Alle Mengenpaare | Bestehen diesen Schnitt |
|---|---:|---:|---:|
|6, 7|0|20.781.641.223|3.373.532.734|
|6, 9|1|21.360.699.409|8.708.641.593|

Die Paarzählung verwendet Inklusion-Exklusion über die Teilmengen einer Bildmenge und wird an jedem 997. Eintrag durch direktes Durchlaufen der Gegenliste geprüft. Bei Schnittgröße eins zählt die Tabelle nur die Schnittbedingung. Die Zuordenbarkeit gerade dieses Bilds zur gemeinsamen linken Adresse kann zusätzliche Paare entfernen. Die Mengenformulierung beruht auf den privaten Paarmargen des 28er-Rahmens. Adas Bijektion für einen Zwölferstern mit 60 Zentren wird dafür nicht als Prämisse benötigt.

## Empfehlung und Reproduktion

Der flache 51er-Präfixbaum liefert bislang zu wenig frühe Reduktion für eine Vollverteilung. Der nächste Pilot sollte drei konkrete Sterne über ihre gespeicherten Bildmengen koppeln, die bereits bestimmten gemeinsamen Bilder festhalten und die restlichen Bilder mit ihren Vorkommenszahlen prüfen. Zuerst Größe, Kosten und neue Ausschlüsse dieser Schnittmengen messen; keine bloße Auflistung von Milliarden Paaren. Prüfen, ob ein Übergang zu weiteren Sternen nachweisbar billiger wird. Es wurde kein 99er konstruiert und kein vollständiger ROOT1-Rahmen ausgeschlossen.

Das Ergebnis-ZIP in ein leeres Verzeichnis entpacken. In Linux oder WSL im Unterordner root1_suchtiefe_20261210 mit Python 3 und g++ reproduzieren: `python3 reproduzieren.py`. Der Prüfer kompiliert in einem temporären Verzeichnis. An den beiden 243er-Positivkontrollen werden jeweils alle 164 Präfixe der wahren Zuordnung mit den eigenen Parametern geprüft und die vollständige wahre Ergänzung wiedergewonnen. Die Kontrollen belegen Verträglichkeit der geprüften Regeln mit diesen Graphen. Der vollständige Tiefenzensus gilt für ROOT1. Die Dateien in der Abgabe umfassen alle 1.788.450 lokal zulässigen Sternbildmengen in der Reihenfolge von instanz.json. katalog.dat.gz enthält für jeden Stern die Anzahl und die aufsteigend sortierten 51-Bit-Masken als Differenzen (unsigned base-128 varints). katalogpruefung.py liest das Format, prüft die Anzahlen und verifiziert alle fünf bekannten gewöhnlichen Pfade gegen alle zwölf Kataloge.
