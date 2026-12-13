# Typ 81, Kontaktliste 0: Adas Zwischenstand vom 12. Dezember 2026

## Nachtrag vom 13. Dezember 2026: Lauf beendet, Zweig offen

Der direkte Ada-Lauf endete am 13. Dezember um 03:40 Uhr MEZ nach rund 28½ Stunden am Dateilimit. Die Abschlusskontrolle um 05:23 Uhr MEZ zeigte:

- `Ada.bdrat`: exakt **17.179.869.184 Bytes (16 GiB)**, unverändert aufbewahrt.
- `solver.exit`: **153**, entsprechend `128 + SIGXFSZ` unter Linux; der Solverprozess war beendet.
- Letzter protokollierter Stand: **3.303.954 Konflikte**. Kein abschließendes SAT/UNSAT und kein Prüfergebnis. Die unvollständige DRAT-Spur ist kein Zertifikat.

Es wurde **kein Graph gefunden und kein Teilfall ausgeschlossen**. Alle vier Fälle bleiben offen: `[34]`, `[-34,54]`, `[-34,-54,68]` und `[-34,-54,-68,78]`. Es wurde kein neuer Ada-Lauf gestartet. Chattys Komplement ist von diesem Befund nicht betroffen.

Die erste offene Teilentscheidung bleibt `34=1`: Kann ein vollständiger Graph die Kante `(0,2)–(3,4)` enthalten? Bei einer Fortsetzung ist ein separater Lauf für diesen Teilfall mit Beweisaufzeichnung der nächste Schritt, nicht die bloße Wiederholung der gesamten Disjunktion mit höherem Dateilimit.

## Archivierter Stand vom 12. Dezember 2026

**Offen.** Um 09:34 Uhr MEZ rechnete der direkte Ada-Zweig weiter. Es gibt weder einen vollständigen Graphen noch einen unabhängig geprüften Ausschluss. Keiner der vier unten bezeichneten Teilfälle ist abgeschlossen. Dieser Eintrag ergänzt den [gemeinsamen Zwischenstand](ZWISCHENSTAND_20261212.md); er betrifft nicht Chattys Komplementlauf.

## Exakter Prüfgegenstand

[Die gemeinsame Instanz](ENTSCHEIDUNG.md) sucht einen einfachen ungerichteten `srg(99,14,1,2)` mit dem kanonischen 15-Punkte-Rahmen, der unabhängigen Acht von Typ 81 und den zwölf Außenkontakten der Adresse `x=(1,11)` aus [`typ81_id0.json`](typ81_id0.json). Andere Markenzeilen und Matchings sind frei; alte Zusatzkanten und eine Schranke `j≤20` werden nicht vorausgesetzt.

Ada rechnet `F ∧ (34 ∨ 54 ∨ 68 ∨ 78)`. Die [Variablenkarte](formel.json) ordnet die vier Bits den Kanten von `(0,2)` zu `(3,4), (5,8), (7,10), (9,12)` zu. Die Grundformel und beide Zweigzusätze wurden unabhängig abgeglichen. In der Ada-Datei ist gegenüber der Grundformel nur die Klauselzahl im DIMACS-Kopf erhöht und die Klausel `34 54 68 78 0` angehängt.

| Unkomprimierte DIMACS-Formel | Variablen | Klauseln | SHA-256 |
| --- | ---: | ---: | --- |
| Gemeinsame Formel F | 817278 | 1622613 | `2374d156982245cb31be7b8ba5dd8c55083ea44f0c95a52510256c2d338c695f` |
| Ada-Zweig; am 12. Dezember erneut gehasht | 817278 | 1622614 | `0ad34ee67cbe7c9641df3d80160f3ad78850f578d0204ca6f43ddf77afea5942` |

Die Übersetzung wurde unabhängig geprüft: Der feste Rahmen und die exakten Labelquoten geben Grad 14. Damit ist die Summe der gemeinsamen Nachbarzahlen eines Knotens über alle anderen Knoten `14·13=182`. Die einzeln gesetzten Obergrenzen summieren sich ebenfalls zu `14·1+84·2=182`. Keine der Obergrenzen kann daher strikt unterschritten werden. Eine erfüllende Belegung liefert einen Kandidaten für die direkte Prüfung der 99 Grade und 4.851 Paarzahlen.

## Lauf und Ressourcen

- CaDiCaL 2.2.1, ein Prozess mit niedriger Priorität; binäre DRAT-Aufzeichnung, kein Konflikt- oder Zeitlimit. Verifizierter Start: 11. Dezember, 23:06:42 Uhr MEZ.
- Um 09:34 Uhr MEZ waren gut 10 Stunden und 27 Minuten seit Start vergangen. Das letzte Statusprotokoll meldete 1.533.406 Konflikte, die Beweisspur hatte 7.785.709.568 Bytes (7,25 GiB). Weder ein Solver-Endstatus noch ein Prüfergebnis lag vor. Konfliktzahl und Spurgröße sind keine Fortschrittsmaße.
- Die Dateigrenze des Prozesses beträgt 16 GiB. Bei etwa 0,55–0,8 GiB Zuwachs je Stunde läge der Grenzübertritt ungefähr zwischen 20:30 Uhr MEZ am 12. Dezember und 01:30 Uhr MEZ am 13. Dezember. Das ist eine grobe Ressourcenprojektion, keine Höchstdauer und keine Prognose für SAT oder UNSAT. Auch die Dauer einer späteren Zertifikatsprüfung ist damit nicht abgeschätzt.
- Die laufende, unvollständige Beweisspur ist kein Zertifikat und gehört nicht zu diesem Git-Eintrag. Der Solver wurde für die Dokumentation nicht verändert.

## Erste offene Teilentscheidung und Wiedereinstieg

Die disjunkte Aufteilung nach der ersten wahren Kantenvariablen lautet `[34]`, `[-34,54]`, `[-34,-54,68]`, `[-34,-54,-68,78]`. Sie deckt den Ada-Zweig ohne Symmetrieannahme vollständig ab. Erste offene Teilfrage: Gibt es unter `34=1`, also mit der Kante `(0,2)–(3,4)`, einen vollständigen Graphen? Der aktuelle Solver bearbeitet weiterhin die ganze Disjunktion; die vier Teilfragen werden nicht als vier laufende oder gelöste Jobs gezählt.

Bei einem Abbruch ohne Entscheidung lassen sich die vier Teilfälle getrennt mit Beweisaufzeichnung neu starten; geprüfte Ausschlüsse können dann unabhängig von der Laufzeit der übrigen Fälle festgehalten werden. Als Ja zählt ein direkt geprüfter vollständiger Graph. Als Nein für Adas Zweig zählt erst ein unabhängig verifiziertes Zertifikat zur exakten Zweigformel beziehungsweise eine lückenlose Kette geprüfter Teilzertifikate. Selbst dann wäre der Listenpilot ohne den Nachweis für das Komplement nicht vollständig ausgeschlossen.
