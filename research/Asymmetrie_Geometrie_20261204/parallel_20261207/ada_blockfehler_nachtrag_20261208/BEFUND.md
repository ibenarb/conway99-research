# Auch 17 verfehlte Blockkanten sind ausgeschlossen

Gegenprüfung vom 8. Dezember 2026 zum Nachtrag `Conway99_Blockfehler_17_Ausschluss_20261208.zip`. Das Original von Adas zweitem Bericht und der Nachtrag liegen unverändert bei. Die ergänzende Zählung zu neun Sternproben stammt aus dem koordinierenden Chat.

## Satz, Voraussetzungen und Geltung

Seien x,y verschiedene nichtbenachbarte Ecken eines vollständigen hypothetischen srg(99,14,1,2). Eine feste Bijektion der Wurzellabels erhält die Partnerpaare samt der gewählten Zuordnung ihrer Enden. Sie induziert den Adresstransport f. Die zwölf äußeren Sternkanten durch y seien erhalten. O bezeichnet die gemeinsame Außenmenge, b die Anzahl ungeordneter Kanten von O, die unter f zu Nichtkanten werden. Verglichen wird mit f(O), auch wenn das Bild von y eine dritte Ecke ist.

**Entweder b = 0 oder b ≥ 18.** Bei b = 0 setzt sich die Zuordnung zu einem Automorphismus fort. Ob b = 18 erreichbar ist, bleibt offen. Der Satz entscheidet über eine vorgegebene Zuordnung.

## Was der Nachtrag zu Ada hinzufügt

Für genau 17 Fehler ließ Adas Beweis einen Zahlenfall übrig. Es müssten 32 gestörte Blockzeilen und sieben gestörte Randpunkte auftreten. Mindestens 30 der Zeilen wären einfach. Jede davon verlöre und gewänne genau einen Nachbarn im Block und einen am Rand. Die gesamte Zahl der Verluste wäre doppelt gezählt 34. Für die nicht einfachen Zeilen verbleibt ein Überschuss von zwei.

Auf den sieben Randpunkten verbinde man zwei Adressen, wenn sie ein Label gemeinsam haben. Ein einfacher Randwechsel muss entlang einer solchen Verbindung erfolgen. Andernfalls müsste die gewonnene Blockadresse beide Labels der verlorenen Randadresse enthalten. Dies würde die beiden Adressen identifizieren. Bezeichne g die Anzahl verschiedener Startpunkte der einfachen Randwechsel und m die Anzahl der Verbindungen. Jede Randspalte besitzt höchstens elf Kontakte. Daher verlangen 30 einfache Wechsel mindestens drei Startpunkte. Zudem gilt g ≤ 2m. Adas untere Inzidenzgrenze und die um bereits besetzte gemeinsame Nachbarplätze verschärfte obere Grenze geben 48+g ≤ 53−m. Somit bleibt einzig g=3, m=2.

Treffen sich beide Verbindungen in einem Mittelpunkt, gehen höchstens elf Wechsel hinein und elf hinaus. Sind die Verbindungen disjunkt, tragen die zwei Startpunkte auf der einen Verbindung höchstens 22 Wechsel. Auf der anderen sind zur Kompensation am Endpunkt ohne einfachen Verlust höchstens zwei weitere Wechsel möglich. Die Maxima 22 und 24 widersprechen den erforderlichen 30. Damit entfällt der letzte Fall für b=17.

Von 365 Blockkanten genügen nun **beliebige 348 erfolgreich geprüfte**. Unter den restlichen 17 kann die Zuordnung die erforderlichen 18 Fehler nicht mehr machen. Um die Sternvoraussetzung zu bestätigen, genügen zehn geeignet gewählte Sternkanten. Die beiden ausgelassenen Adressen werden mit gemeinsamem Label gewählt. Ihre vier verbleibenden Labelvorkommen bestimmen beide Adressen eindeutig. Das ergibt **358 positive Prüfungen** für jeden Typ. Im Grenzfall b=18 liefert der Nachtrag zusätzliche notwendige Bedingungen für den Fall, dass eine im Block unveränderte Zeile am Rand wechselt. Er liefert keinen Zeugen und behandelt damit nicht alle möglichen Fälle für b=18.

## Ergänzende Anwendung des vollständigen ROOT8105-Katalogs

Kann man aus neun positiven Sternprüfungen und den bekannten Labelgraden die drei übrigen Kontakte folgern? Bei 5.362 von 8.105 Typen ist das mit passend gewählten Prüfungen möglich. Für jeden liegt ein explizites Tripel zum Auslassen vor. In diesen Typen genügen daher **357 positive Prüfungen** einschließlich der 348 Blockkanten. Beispielsweise bilden die ausgelassenen Adressen bei Typ 3 das Dreieck {4,6}, {4,8}, {6,8}. Jedes seiner drei Labels hat Restgrad zwei, womit die drei Kanten erzwungen sind.

Für die übrigen 2.743 Typen besitzt jede Wahl von neun positiven Sternkanten mindestens zwei zulässige Ergänzungen zu denselben Labelgraden. Das gilt bereits unter Ausschluss der Partneradressen, der Adresse von y und mehrfach gesetzter Kanten. Die Aussage über zehn erforderliche Prüfungen ist auf dieses Verfahren beschränkt. Weitere Gleichungen des vollen Graphen könnten eine mehrdeutige Ergänzung verwerfen.

`sternprobe.py` prüft mögliche Abweichungen auf zwei oder drei der ausgelassenen Kanten mittels Paarungen ihrer Endpunkte. Eine Abweichung auf genau einer Kante ist bei unveränderten Labelgraden unmöglich. `gegenprobe.py` erzeugt unabhängig sämtliche einfachen Dreikantengraphen auf den verbleibenden Labels mit den vorgeschriebenen Graden. Bestätigt wurden alle 5.362 positiven Belege sowie alle 603.460 mehrdeutigen Neunerproben der übrigen Typen. Die Kodierung der drei Spalten in `neun_sternproben.csv` zählt die Nichtpartnerpaare unter 0 bis 13 in lexikographischer Reihenfolge ab null. Die Masken gehören zur Beschriftung in der Spalte `mask` des zugehörigen Katalogs.

## Prüfung und Herkunft

SHA-256 von Adas Original-ZIP: `c6a5895f702074e442f4f774decf27982fb3a25bb7e7c48801b9d5ef0b087ff4`. SHA-256 des Ergänzungspakets: `bcb0405ab8e727a8028bfb1da4e24eff03460301ada63408f206b5b3726eb868`. Alle 15 Manifest-Einträge des Nachtrags wurden geprüft. Adas Beweis, Prüfprogramm und erwartete Ausgabe stimmen byteweise mit der Originalfassung überein. Beide mitgelieferten Prüfer wurden aus einer frischen Entpackung ausgeführt. Alle sechs Ausgabezeilen des Originals und vier des Nachtrags stimmen nach Vereinheitlichung der Zeilenenden mit ihren Referenzen überein. Die unabhängige Flusszählung bestätigt die 887 beziehungsweise 392 zulässigen Belegungen und deren Maxima 22 und 24. Die 243er-Kontrollen prüfen den Transport; die 99er-Schranke beruht auf dem Handbeweis.

Die Zusatzrechnung verwendet `../wurzeltransport_katalog_20261208/root_zuordnung.csv`. Die Befehle `python sternprobe.py` und `python gegenprobe.py` reproduzieren das Ergebnis mit der Standardbibliothek.
