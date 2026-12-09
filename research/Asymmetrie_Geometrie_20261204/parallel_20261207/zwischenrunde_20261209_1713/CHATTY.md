# Chatty · Kann der offene Typ-65-Zweig eine gemeinsame symmetrische Ergänzung tragen?

## Forschungsfrage

Im freien Typ 65 betrachte den Zweig Z mit A(19,45) = A(18,53) = A(37,47) = 0. Die Nummern sind lexikographische Außenadressen 0 bis 83. Z liegt außerhalb aller 112 bislang transportierten Sperren. Eine feste Wahl W der acht Markenzeilen in Z besitzt für jede der übrigen 76 Zeilen mindestens eine zulässige individuelle Ergänzung. Die 76 gespeicherten Zeugen widersprechen einander an 616 ungeordneten Paaren. Ob andere Wahlen der Zeugen miteinander verträglich sind, ist offen.

**Entscheide zuerst, ob W einen gemeinsamen symmetrischen Restblock für die angegebenen notwendigen Gleichungen zulässt. Verwende das Ergebnis anschließend, um möglichst den gesamten Zweig Z oder einen belegbar neuen Teil davon zu entscheiden.** Der Auftrag läuft unabhängig von Adas Würfelzählung und von Claudes Beschriftungsuntersuchung.

## Bearbeitung

1. Prüfe den Status der bereits laufenden freien Basismodelle für Typ 14 und 65. Ein neu vorliegendes Endergebnis hat Vorrang bei der Zertifikatsprüfung. Nutze für W die acht Masken unter `example` in `vorarbeit/restzeuge76.json`. Die 76 Einträge unter `individual_rows` sind Vergleichszeugen. Jede der 2.850 ungeordneten Restkanten bekommt genau eine gemeinsame Binärvariable; alle zuvor gewählten individuellen Ergänzungen dürfen wechseln.
2. Erzwinge zunächst Grade, die 14 Labelgleichungen und alle Paargleichungen mit den acht Marken gleichzeitig. Die gemeinsame Kantenvariable erzwingt A(u,v) = A(v,u). Füge bei Bedarf die noch fehlenden Paargleichungen zwischen freien Ecken hinzu. Ein positives Zwischenresultat wird direkt an der rekonstruierten Matrix überprüft, mit einer Liste der durchgesetzten und der noch verletzten Gleichungen. Erfüllt eine vollständige Matrix die SRG-Bedingungen, prüfe alle 99 Grade und alle 4.851 ungeordneten Paare unabhängig am exportierten Graphen.
3. Bei einem Widerspruch mit festem W extrahiere explizite Annahmen an den Markenzeilen und versuche, vollständige Zeilen freizugeben. Ein Ausschluss für den **ganzen** Zweig Z erfordert einen Beweis allein mit den drei oben genannten Nullkanten und den freien notwendigen Gleichungen. Für einen kleineren Teilzweig sind die zusätzlichen Annahmen vollständig anzugeben. Zeige an wenigstens einer bisher lokal zulässigen Belegung in Z, dass die neue Sperre über die alten 112 Sperren hinausgreift. Eine neue Aussage über frei wechselnde Zeilen erhält Vorrang vor weiteren einzeln fixierten Beispielen.

## Rückgabe und Eingaben

Erbeten sind die genaue Reichweite (festes W, Teilzweig, ganz Z oder ganzer Typ), die DIMACS-Identität, ein unabhängig geprüfter Beweis oder eine direkt geprüfte Matrix und der verbleibende Rest. Für jede Mengenangabe Zählgrundlage und Überschneidungen dokumentieren. Ein ausgeschöpftes Suchbudget bleibt als offen ausgewiesen. Für die freien Basistests genügt bis zu ihrem Ende ein eigener Status.

`vorarbeit/` enthält den vollständigen Befund c6bee78, das konkrete W, alle bisherigen Beweise und die freien Generatoren. `kopplung/` enthält ferner die bisherigen Prüfer für reziproke Zeilendomänen. In `start.py` werden W, die 616 Paardifferenzen und die eindeutigen drei DIMACS-Einheiten kontrolliert. Der Aufruf `python -B start.py zweig.cnf` erzeugt die bisher offene freie Zweigformel mit den drei Einheiten und prüft ihren SHA-256. Die Kontrollformel lässt alle Achtzeilenwahlen in Z frei. Die beiden älteren Basisprozesse laufen eigenständig weiter.
