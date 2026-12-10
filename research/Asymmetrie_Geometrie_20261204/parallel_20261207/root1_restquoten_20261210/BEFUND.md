# ROOT1: Sonderquoten schließen ganze Sternpaare

Für das feste beschriftete ROOT1-Rahmenmodell schließen die beiden Sondermatchings bereits vor Wahl von Stern 9 genau 151.589.689 der 3.373.532.734 disjunkten Paare (S6,S7) durch die unten beschriebene Spaltenüberlast aus (4,4935 %). 3.221.943.045 bestehen diesen Test. Ob die übrigen Paare stärkere Bedingungen erfüllen, bleibt offen. Zwei unabhängig implementierte exakte Zählungen stimmen überein.

## Beweis

Für jede der beiden Sonderfarben bildet eine Bijektion die zehn linken auf die zehn rechten Sonderadressen ab. Jedes zugängliche rechte Privatlabel b nimmt deshalb über alle linken Privatlabels genau zwei Sonderbeiträge auf, einen je Farbe. Der gewöhnliche Anteil der Margenzeile eines bereits gewählten Sterns a ist für jedes b der Grad von b in seiner rechten Bildmenge. Somit ist Bedarf d(a,b) = Soll(a,b) minus diesem Grad unabhängig von der inneren Zuordnung der acht Bilder. Schon eine Teilsumme größer als zwei schließt die Bildmengen für jede Vervollständigung aus. Bei den zwei sonderfarbenfreien rechten Labels beträgt die Kapazität null.

Beispiel mit nullbasierten Katalogindizes (0,1935): Stern 6 braucht die rechten Labels 26 und 27 je einmal; Stern 7 braucht 27 zweimal. Drei Beiträge passen nicht auf die beiden verfügbaren Sonderadressen von 27. Im vorherigen Dreistern-Zensus hatte jedes disjunkte Paar mindestens 4.096 lokale Anschlüsse. Damit entfallen mindestens 620.911.366.144 verschiedene damals lokal zulässige Mengentripel. Das ist eine Untergrenze für verworfene Tripel, keine Zählung ganzer Anschlussmatrizen. Die Paarzählung verwendet zum einen Bild-Bitvektoren und Bedarfsprofile, zum anderen eine direkte Schleife über Paare überlasteter Profilgruppen mit separatem Disjunktheitstest.

## Beide vollständigen Pilotfasern

| Paar | Ausgang | Nach gewöhnlichen Restquoten | Durch beide Sondermatchings zusätzlich geschlossen | Mit geprüftem Zeugen offen |
|---|---:|---:|---:|---:|
| (0,1900) | 26.336 | 26.336 | 8.755 | 17.581 |
| (1,1909) | 25.846 | 25.846 | 8.728 | 17.118 |

Das Vergleichspaar wurde als erstes disjunktes Paar mit A-Index 1 vor der Auswertung definiert. Sämtliche Tripel beider Fasern sind auf der jeweiligen Projektionsstufe entschieden. In der Hauptfaser scheitern 8.128 an Label 27 und 627 an Label 26, in der Vergleichsfaser 615 bzw. 8.113. Der einfache Überlasttest erfasst hier jeden Ausschluss der untersuchten Stufe. Der Kontrollfall Z=138 in der Hauptfaser ist eines der 8.128 Tripel: Die beiden Sterne 6 und 7 verbrauchen schon beide Plätze an 27; Stern 9 braucht dort einen weiteren. Sowohl die gute als auch die schlechte gewöhnliche Kontrollbelegung wurden aus dem vorherigen Zensus geprüft. Ihre Verschiedenheit ändert den Sonderbedarf nicht.

## Modell, Belege und Kosten

Die drei Bildmengen betreffen 22 verschiedene gewöhnliche linke Adressen. Jeder Positivzeuge enthält eine gemeinsame injektive Zuordnung für alle 22 und wahrt alle 144 privaten Oberquoten. Im gekoppelten Zeugen kommen beide vollständigen Sondermatchings hinzu. Dazu wird ein ganzzahliger Fluss mit Grad zwei auf beiden Seiten konstruiert. Sein bipartiter Multigraph zerfällt entlang alternierender Zyklen in zwei perfekte Matchings, auch bei doppelten Kanten. Das gilt hier, weil beide Farben dieselben Links- und Rechtslabelmengen besitzen. Der separate Prüfer färbt die Kanten und zählt die Margen aus den Originaldaten erneut. Bei allen drei festgelegten Sternen müssen die Restmargen vollständig null sein. Auf der gewöhnlichen Stufe werden beide Sondermatchings weggelassen; sie liefert für jedes anschließend ausgeschlossene Tripel einen positiven Kontrollzeugen.

Die Projektion lässt 29 der 51 gewöhnlichen Adressen ungesetzt. Die 17.581 bzw. 17.118 positiven Zeugen erfüllen die angegebenen notwendigen Bedingungen. Eine vollständige Anschlussmatrix C müsste die Restmargen dieser 29 Adressen exakt realisieren. Die Abschätzung eines vollständigen Suchlaufs erfordert außerdem die anderen Rahmen und die Erweiterung zum Außenblock D.

Gemessener Wiederholungslauf auf der Hauptfaser mit fertiger Eingabe und einem Prozess unter WSL: 0,23 s gewöhnlich und 0,33 s gekoppelt, einschließlich Ausgabe (rund 9 bzw. 13 Mikrosekunden je Tripel). Unabhängige Prüfung und Eingabeaufbereitung kommen hinzu. Der Suchzähler kennt einen Rückgabewert für erschöpfte Suchbudgets; kein Fall in den zwei Tabellenzeilen blieb so offen.

## Reproduktion

Ergebnis-ZIP auspacken und im Ordner root1_restquoten_20261210 unter Linux/WSL mit Python 3 und g++ den Befehl `python3 reproduzieren.py` ausführen. Die positiven Belegungen und die Indexlisten der Überlastfälle stehen in den vier komprimierten out-Dateien. Die zwei JSON-Bilanzen weisen die Zähleinheiten aus.
