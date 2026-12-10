# Belege nachprüfen

Die Python-Skripte benötigen ab Python 3.11 nur die Standardbibliothek. Die Ergebnisdateien, Rohbelege und die benachbarten Projektdaten im Downloadpaket sind für die reine Rückprüfung ausreichend. Alle folgenden Aufrufe erfolgen im Verzeichnis `projektor_transport_20261210`. Es ist jeweils ein separater Einzeiler. Für eine erste Kontrolle genügen die ersten beiden Aufrufe.

| Zweck | Aufruf |
|---|---|
| Sieben direkte Quadratik- und Nachbarbelege auf 30 Ecken | `python -B pruefe_vektoren.py` |
| Unabhängige RUP-Prüfung aller 90 neuen leeren Domänen, CNF-Kontrolle aller nichtleeren Zeugen | `python -B zeilenzertifikate.py` |
| Vollständige Rahmenzählung mit Burnside | `python -B rahmenzaehlung.py` |
| Unabhängige Zählung über 8.105 ROOT-Typen und konkrete Komponenten, Vergleich je Familie | `python -B gegenzaehlung.py` |
| Feste 18 ältere H,C | `python -B blindversuch.py 99` |
| Zwei-Spalten-Zensus am neuen Startrahmen | `python -B spaltenpaare.py root1` |
| Zwei-Spalten-Zensus am zweiten Rahmen | `python -B spaltenpaare.py 13` |
| Regeneration der Quadratikbelege | `python -B belegvektoren.py` |
| Neue Anschlussbelegung aus gespeicherter Permutation prüfen (ebenso 3102) | `python -B root1.py check root1_3101.sol 3101` |
| Exakter Zensus der 71 Einzelzeilen (ebenso 3102) | `python -B zeilensuche.py 3101` |
| Vollständige Suche bei genau diesem C (ebenso 3102) | `python -B festes_c.py root1 3101` |
| Blindrekonstruktion an BvLS (ebenso djematene) | `python -B blindversuch.py bvls` |
| Positive Zeilenbelege erzeugen und getrennt zurücklesen (ebenso djematene) | `python -B positive_proben.py bvls` |
| 108er-Adresszertifikate, Kontrollen für 99 und 243 | `python -B anschlussproben.py` |
| Nichttrivialen BvLS-Transport und Gegenprobe verifizieren | `python -B transportkontrolle.py` |
| Alle Viererrelationen der vollständigen Kontrollen | `python -B spiegelungen.py` |
| Projektor-Identitäten und rationale hohle Alternative durch exakte Matrixprodukte | `python -B matrixpruefung.py` |
| Suchkontrolle mit bewusst eingeschränkten Domänen (ebenso djematene) | `python -B festes_c.py kontrolle bvls` |

Für eine andere 99er-Eingabe erwartet `python -B festes_c.py eingabe daten.json` eine symmetrische 99×99-Matrix unter `matrix`, mit `rahmengroesse` gleich 28. Die ersten beiden Ecken sind die nichtbenachbarten Wurzeln, die ersten 28 ihre vereinigten abgeschlossenen Nachbarschaften. Rahmen- und Anschlussbits müssen 0 oder 1 sein, die Diagonale muss null sein. Freie Außenbits haben den Wert −1. Die Zeilendomänen werden zunächst ausgeschrieben. Auf große Domänen kann erheblicher Speicher- und Zeitbedarf entfallen. Vollständige 99er werden als prüfbare Kantenliste neben der Eingabedatei gespeichert.

Die Lösungssuche für die zwei neuen 71er-Permutationen benutzte einmalig das bestehende C++-Programm `suche.cpp` aus `rahmenkopplung_20261208` mit der Eingabe `root1.in`, den Saaten 3101,3102 und jeweils 600 Runden als Suchbudget. Beide Läufe fanden eine Lösung vor diesem Budget. Für die Ergebnisprüfung stehen die Permutationen zur Verfügung. Beim Erzeugen des Belegarchivs lief PicoSAT im RUP-Modus je Außenzeile mit anschließendem drat-trim und Python-RUP-Prüfer. Die heutige reine Nachprüfung rekonstruiert alle CNFs aus H,C, vergleicht SHA-256 und prüft die RUP-Schritte erneut. Für einen neuen Beweislauf akzeptiert `zeilenzertifikate.py` optional die Pfade zum im Projekt verwendeten pico_dimacs-Treiber und zu drat-trim.

Basiseingaben kommen aus dem Forschungsstand 54295b9015645384c661a48517aa63e348fef558. Der Kurztext in BEFUND.md ordnet jede Zahl ihrer Ebene und ihrem Nenner zu.
