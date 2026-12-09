# Q = 36 · Vollständiger Teil mit einer α-unkritischen Kante

Vorausgesetzt sind 21 Ecken, α ≤ 7, höchstens ein gemeinsamer Nachbar je benachbartem und höchstens zwei je nichtbenachbartem Eckenpaar. Schreibe Q = e + 2t. Eine Kante uv heißt α-kritisch, wenn ihr Löschen die Unabhängigkeitszahl erhöht. Die Schranke Q ≥ 105 − 10α erzwingt bei Q = 36 bereits α = 7.

Ist uv unkritisch, so behält F − uv die Unabhängigkeitszahl sieben. Liegt uv in einem Dreieck, so wäre Q(F − uv) = 33, im Widerspruch zur bewiesenen Untergrenze 35. Andernfalls gilt Q(F − uv) = 35. Das Löschen erhält die Schranken an gemeinsame Nachbarn, auch für das nun nichtbenachbarte Paar uv. Der Gleichheitssatz liefert eine von fünf möglichen Ausgangsformen. Umgekehrt genügt es, dort ein nichtbenachbartes Paar ohne gemeinsamen Nachbarn zu verbinden und anschließend an allen 210 Paaren die Schranken zu prüfen. Die resultierenden Graphen haben Q = 36 und α = 7. Letzteres folgt aus α ≤ 7 nach Kantenaddition und der Untergrenze für Q. Die eingefügte Kante ist unkritisch.

**Erschöpfende Rechnung.** Auf den fünf nummerierten Ausgangsgraphen wurden sämtliche fehlenden Kanten versucht. Nach den Paarprüfungen bleiben folgende Anzahlen. Die Zahlen vor dem Isomorphietest zählen verschiedene Kantenpositionen.

| Dreiecke | Zulässige Hinzufügungen | Verschiedene Katalogformen mit unkritischer Kante | Bekannte kantenkritische Formen |
|---:|---:|---:|---:|
| 0 | 105 | 10 | 4 |
| 1 | 117 | 10 | 3 |
| 2 | 129 | 7 | 1 |
| 3 | 143 | 5 | 0 |
| 7 | 189 | 1 | 0 |
| **Gesamt** | **683** | **33** | **8** |

Für jede Hinzufügung prüft q36_start.py eine Isomorphie zu genau einem Katalogeintrag mit dieser Dreieckszahl durch bijektive Zuordnung und Adjazenzvergleich. Unabhängig von der Erzeugungsrichtung untersucht es jede Kante der 41 bekannten Graphen. Nach dem Löschen von uv entsteht genau dann eine unabhängige 8-Menge, wenn außerhalb der beiden abgeschlossenen Nachbarschaften noch sechs unabhängige Ecken liegen. Beide Verfahren liefern dieselben 33 Einträge. Damit ist der unkritische Teil auch gegenüber bisher unbekannten Graphen vollständig.

Im bekannten kritischen Teil liegen in q36t0.g6 die Zeilen 1, 2, 3, 4, in q36t1.g6 die Zeilen 9, 10, 11 und in q36t2.g6 die Zeile 5. Von diesen acht besteht nur q36t0.g6, Zeile 4, beide unbeschrifteten Schur-Tests. Damit sind unter den 21 bekannten Überlebenden 20 unkritische und ein kritischer. Die Möglichkeit weiterer bisher unbekannter kritischer Überlebender ist die verbleibende Frage.

**Ein Ansatz für den Rest.** Für eine Komponente C setze δ(C) = e(C) + 2t(C) − 5|V(C)| + 10α(C). Derselbe Unterteilungsbeweis wie bei Q = 35 ergibt δ(C) ≥ 0 für jede Komponente in dieser Klasse. Weil δ additiv ist und sich für F zu 1 summiert, hat genau eine Komponente Defekt eins, alle übrigen Defekt null. Bei einem vollständig α-kantenkritischen Graphen ist auch jede Komponente α-kantenkritisch. Der Gleichheitsbeweis für 21 Ecken darf bei kleineren Komponenten nur mit den jeweils passenden Ecken- und Unabhängigkeitszahlen verwendet werden.

Eine zweite Prüfung zählt die Achtmengen auf, die vor der Löschung höchstens eine Kante induzieren. Sie reproduziert die Zahl der unkritischen Kanten für jeden der 41 bekannten Graphen. Für die acht vollständig kritischen Graphen enthält kritische_achtmengen.json je Kante eine Achtmenge, insgesamt 278 direkt prüfbare Zeugen.

Im Ada-Paket vom entpackten Hauptverzeichnis aus reproduzierbar mit Python 3.10 oder höher. Die Ausgaben sind die beigefügte CSV und die JSON-Datei.

```text
python -I q36_start.py selector_catalogs
python -B pruefe_kritische_achten.py selector_catalogs q36_start.csv
```
