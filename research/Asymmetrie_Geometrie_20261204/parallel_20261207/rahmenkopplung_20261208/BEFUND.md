# Die 18 Wurzelrahmen mit kleinster lokaler Tauschordnung vier

**Ergebnis vom 8. Dezember 2026.** Für alle 18 Rahmen gibt es eine ganzzahlige Bijektion der 71 freien Adressen, welche die 144 gemeinsamen Nachbarzahlen für die privaten Labelpaare erfüllt. Jede der 18 hier ausgestellten Bijektionen scheitert an mindestens einer weiteren Außenzeile. Unabhängig von der Wahl der Bijektion kann sich **kein einziger der 40 lokalen Wurzeltauscher** dieser Rahmen zu einem Automorphismus eines vollständigen srg(99,14,1,2) fortsetzen.

## Die 144 Gleichungen

Seien x und y nichtbenachbart, S die Vereinigung ihrer abgeschlossenen Nachbarschaften und O die Menge der übrigen 71 Ecken. Jeder Außenpunkt hat in jeder Wurzelsicht genau zwei Nachbarn unter deren 14 Labels. In jeder Sicht gibt es 84 mögliche Nichtpartnerpaare, von denen 13 bereits durch Ecken des Rahmens belegt sind. Die beiden Adressen eines Außenpunkts müssen auf den zwei gemeinsamen Labels übereinstimmen. Daraus entstehen Zuordnungsgruppen der Größen 51, 10 und 10.

Für jedes der 12 × 12 Paare privater Labels i, j ist die Zahl der Außenpunkte, deren Adressen i bzw. j enthalten, vorgegeben. Sie ist gleich 2 − Aᵢⱼ − |N(i) ∩ N(j) ∩ S|. Die Suche vertauscht Adressen innerhalb der drei Gruppen und minimiert die Summe der Überschreitungen der Sollwerte. Wegen der festen Gesamtsumme von 224 ist beim Wert null jede Gleichung exakt. Die Suche machte keine Symmetrieannahme.

Der unabhängige Prüfer liest die ausgeschriebenen Adresspaare und rekonstruiert alle Kanten mit mindestens einem Endpunkt in S. Er zählt beide Wurzelsichten separat nach. Bei jedem Zeugen haben alle 28 Rahmenecken Grad 14. Alle 378 Paare in S haben im 99-Ecken-Teilgraphen die vorgeschriebene Zahl gemeinsamer Nachbarn. Diese Zahlen sind endgültig, sobald die Inzidenzen zwischen S und O feststehen.

| Rahmen | Root-ID | erfüllte private Gleichungen | unergänzbare Außenecke dieses Zeugen | lokale Tauscher | Zweizyklen ihres Quadrats auf O |
|---:|---:|---:|---:|---:|---:|
| 1 | 10 | 144/144 | 28 | 4 | 33 |
| 2 | 657 | 144/144 | 29 | 2 | 19 |
| 3 | 619 | 144/144 | 29 | 2 | 19 |
| 4 | 477 | 144/144 | 29 | 2 | 19 |
| 5 | 68 | 144/144 | 28 | 2 | 19 |
| 6 | 6140 | 144/144 | 29 | 4 | 19 |
| 7 | 8091 | 144/144 | 29 | 2 | 19 |
| 8 | 5309 | 144/144 | 28 | 2 | 19 |
| 9 | 8032 | 144/144 | 28 | 2 | 19 |
| 10 | 7628 | 144/144 | 28 | 2 | 19 |
| 11 | 5122 | 144/144 | 28 | 2 | 19 |
| 12 | 5001 | 144/144 | 31 | 2 | 19 |
| 13 | 2420 | 144/144 | 29 | 2 | 19 |
| 14 | 5923 | 144/144 | 30 | 2 | 19 |
| 15 | 1001 | 144/144 | 28 | 2 | 19 |
| 16 | 1001 | 144/144 | 29 | 2 | 19 |
| 17 | 7302 | 144/144 | 28 | 2 | 19 |
| 18 | 7302 | 144/144 | 28 | 2 | 19 |

Die Außenecken 28 bis 98 sind für jede Zeugenliste gesondert nummeriert. Ihre beiden Adressen stehen in `zeugen.json` und für die ausgeschlossenen Außenzeilen zusätzlich im Index der Beweise. Die doppelten Root-IDs 1001 und 7302 gehören jeweils zu verschiedenen Rahmen.

## Warum keiner der 40 lokalen Tauscher global fortsetzbar ist

Sei g ein lokaler Tauscher, der x und y vertauscht. Ein fortsetzender Automorphismus G ließe S und damit O als Mengen invariant. Auf den 71 Punkten von O müsste die Permutation G² das Quadrat der Permutation G auf O sein. Ein Permutationsquadrat ist gerade.

Andererseits fixiert g² die erste Wurzel. Seine Wirkung auf O ist bereits aus den Labels bekannt. Jede der 71 Außenadressen kommt genau einmal vor. Also wird die Ecke mit Adresse {a,b} unter G² auf die einzige Ecke mit Adresse {g²(a),g²(b)} abgebildet. Die unbekannten Außenkanten und die gewählte Adressbijektion gehen in das Vorzeichen dieser Permutation nicht ein.

Der Prüfer enumeriert für jeden der 18 Eingaberahmen sämtliche lokalen Tauscher. Jeder hat Ordnung vier. Bei Rahmen 1 wirkt das Quadrat jedes der vier Tauscher auf O mit 33 Zweizyklen und fünf Fixpunkten. Bei den übrigen 17 Rahmen hat das Quadrat jedes der 36 Tauscher 19 Zweizyklen und 33 Fixpunkte. Beide Zahlen von Zweizyklen sind ungerade. Das widerspricht der notwendigen Geradheit eines Quadrats.

Als zweite Rechnung zerlegt der Prüfer die 91 Zweiermengen von 14 Labels in sieben Partnerpaare, 13 schon belegte und 71 freie Adressen. Auf allen 91 Zweiermengen hat jede Labelpermutation positives Vorzeichen. Eine Transposition der Labels induziert dort zwölf Transpositionen. Das Produkt der Vorzeichen auf den sieben Partnerpaaren und den 13 belegten Adressen ergibt deshalb das Vorzeichen auf den 71 freien Adressen. Diese Rechnung und die expliziten Zweizyklen stimmen bei jedem Tauscher in beiden Wurzelsichten überein.

**Folgerung aus dem vollständigen lokalen Rahmenkatalog.** Vertauscht ein globaler Automorphismus zwei nichtbenachbarte Wurzeln eines hypothetischen 99ers miteinander, so besitzt ihr 28-Ecken-Rahmen mindestens einen lokalen Wurzeltausch der Ordnung zwei. Denn von den 13.804 lokal tauschbaren Rahmenklassen sind die hier behandelten 18 genau jene ohne einen lokalen involutiven Tauscher. Die Existenz eines lokalen involutiven Tauschers ist eine notwendige Bedingung. Ob er sich selbst fortsetzt, ist eine eigene Frage. Der Satz lässt alle 18 Rahmen als mögliche Rahmen in einem 99er zu und trifft keine Aussage für einen Übergang x → y → z mit z verschieden von x.

## Die erste unergänzbare Außenzeile

Für jede gefundene 71er-Bijektion wurden ihre Inzidenzen mit S eingefroren. Für eine einzelne Ecke r aus O wurde geprüft, welche Außenpunkte als Nachbarn von r möglich sind. Für jedes s aus S verlangt man genau 2 − Aₛᵣ − |N(s) ∩ N(r) ∩ S| weitere gemeinsame Nachbarn. Ein Kandidat v scheidet aus, wenn r und v schon zwei gemeinsame Nachbarn im Rahmen besitzen. Ferner darf r als gemeinsamer Nachbar von s und v die Obergrenze für dieses Paar nicht überschreiten. Zwei Außenkandidaten mit bereits zwei gemeinsamen Rahmen-Nachbarn dürfen nicht beide gewählt werden. Das sind notwendige Bedingungen für jede vollständige Erweiterung.

Bei jeder der 18 Belegungen ist bereits eine einzelne solche Zeile unmöglich. Im ersten Rahmen ist es die Außenecke 28 mit linker Adresse {3,5} und rechter Adresse {20,22} in der 28-Ecken-Nummerierung. Die CNF jeder berichteten Zeile wurde direkt aus den dokumentierten Adresspaaren erzeugt. PicoSAT lieferte 18 RUP-Beweise. Sowohl drat-trim als auch ein separater Python-Prüfer mit direkter Einheitspropagation bestätigten alle 18 Beweise. Eine andere Bijektion desselben Rahmens hat andere vorgegebene Kontakte und bleibt zu untersuchen.

## Reproduktion

Die drei geeigneten Einstiege im Ergebnisverzeichnis sind `python pruefe_zeugen.py`, `python tauschparitaet.py` und `python pruefe_rup.py` (Python ab 3.11, Standardbibliothek, ohne Optimierungsschalter). Der erste Befehl erzeugt die Zeilen von `ergebnisse.csv`, der zweite die von `paritaet.csv`. Der dritte rekonstruiert die CNFs und prüft jeden RUP-Schritt aus `aussenbeweise.zip`. Alternativ prüft `python aussenzeile.py PFAD_ZU_DRAT_TRIM` dieselben Zertifikate mit drat-trim.

`eingabe.py` und `export.py` verwenden den Ausgangskatalog und die Eingangsprüfung aus den beiden benachbarten Verzeichnissen. Beide bekommen als Argument denselben Arbeitsordner. Die Suche `suche.cpp` lässt sich mit einem C++17-Compiler bauen. Sie erwartet Eingabedatei, Ausgabedatei, Startwert und Rundenzahl. Verwendet wurden je Rahmen k die Dateien 01.in bis 18.in bzw. 01.sol bis 18.sol, der Startwert 1700+k und 600 als Rundenbudget für einen Suchanlauf. Jeder der 18 Anläufe lieferte einen Zeugen. Die Gültigkeit der gespeicherten Zeugen ist unabhängig von der Zufallssuche prüfbar.

Der nächste offene Ganzzahltest lässt die 71er-Bijektion variabel und fordert gleichzeitig die Verträglichkeit der Außenzeilen. Die 18 RUP-Beweise sind konkrete Gegenbeispiele für eine Suche, die nach Erfüllung der 144 Gleichungen endet.
