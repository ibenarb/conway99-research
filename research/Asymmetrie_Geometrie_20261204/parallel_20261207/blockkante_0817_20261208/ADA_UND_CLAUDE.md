# Ada, Claude und die Reichweite für den 99er

## Adas Familienfortsetzung

Adas Prüfer reproduziert die 116 Familien, die 72 selbstdualen Familien und die 15 einfach sowie fünf doppelt beflaggten Familien. Alle 20 beflaggten Familien sind selbstdual. Bei einer festen Wurzel y sei q(y) die Anzahl induzierter Dreiecksprismen durch y. Jedes Prisma durch y entspricht genau einer belegten Zellseite, ihre beiden Endpunkte liefern die beiden Flaggen. Deshalb ist die Summe der Flaggen am Mittelpunkt gleich 2q(y).

Für jede Wurzel gibt es mindestens 2 max(0,q(y)−12) geordnete Fortsetzungen (x,y,z) zu einer dritten Ecke mit gleicher gerichteter Familie. Insbesondere genügen 13 Prismen durch y. Für den ganzen Graphen genügen 198 induzierte Prismen. Das explizite Gegenmodell der schwächeren Stufe erfüllt 8.316 Labelzeilen und 12.474 zellinterne Paarbedingungen, hat 1.862 Rückkehrkandidaten und null Fortsetzungen zu einer dritten Ecke. Es belegt keine 99er-Existenz. Bei Familienwiederholung bleiben das zweite Rahmenmatching und eine gemeinsame Abbildung aller 71 Doppeladressen zu prüfen. Für die beschriebene ROOT-Sicht 1 scheitern alle 20 getesteten Rahmenabbildungen. Im Beispiel für die Rückkehr bei ROOT-Sicht 3 scheitern alle vier am zweiten Matching.

## Globale Zählverschärfung aus Adas Katalog

**Satz.** Seien P die Zahl induzierter Dreiecksprismen eines hypothetischen vollständigen 99ers und C₃ die Zahl seiner geordneten Tripel (x,y,z) mit x≠z, x und z Nichtnachbarn von y und gleicher Familie an (x,y) und (y,z). Dann

    C₃ ≥ max(0, 6(P−197), 12(P−198)).

Insbesondere erzwingen genau 198 Prismen bereits **mindestens sechs geordnete Fortsetzungen**. Die beiden Richtungen derselben Fortsetzung mit selbstdualer Familie zählen zweimal.

**Beweis.** Schreibe nᵧ(t) für die Häufigkeit einer ausgehenden Familie. An y bezeichne sᵧ die mit Vielfachheiten gezählte Zahl einfach beflaggter Zeilen, dᵧ diejenige doppelt beflaggter Zeilen. Dann ist 2q(y)=sᵧ+2dᵧ, also sᵧ gerade. Für eine Familie heißt max(nᵧ(t)−1,0) ihre Zahl zusätzlicher Vorkommen an y. E₁ und E₂ seien diese Summen über alle y und alle einfach bzw. doppelt beflaggten Familien.

Für die 15 einfach beflaggten Familien ist sᵧ ohne zusätzliche Vorkommen höchstens 14. Mit e zusätzlichen Vorkommen gilt sᵧ≤15+e und damit sᵧ/2≤7+e. Summieren liefert Σsᵧ/2≤693+E₁. Für jede der fünf doppelt beflaggten Familien ist die weltweite Häufigkeit gerade, weil die Umkehrung einer gerichteten Nichtkante die selbstduale Familie erhält und keine gerichtete Nichtkante sich selbst umkehrt. Ohne zusätzliche Vorkommen kann die Familie an höchstens 98 der 99 Wurzeln vorkommen. Bei e≥1 zusätzlichen Vorkommen ist ihre Häufigkeit höchstens 99+e≤98+2e. Also Σdᵧ≤490+2E₂.

Jedes zusätzliche Vorkommen liefert mindestens ein ungeordnetes Paar gleicher Familie an seiner Wurzel, denn n(n−1)/2≥max(n−1,0). Beide Orientierungen dieses Paares sind Fortsetzungen zu einer dritten Ecke. Daher C₃/2≥E₁+E₂. Mit Σq(y)=6P folgt

    6P ≤ 1183+E₁+2E₂ ≤ 1183+C₃.

C₃ ist gerade: Bei selbstdualen Familien paaren sich die beiden Reihenfolgen, bei den anderen treten t und t* paarweise auf. Die Aufrundung von 6P−1183 auf die nächste gerade Zahl gibt 6(P−197). Die zweite Schranke folgt durch Summieren von Adas lokaler Schranke. Damit ist der Satz bewiesen.

**Grenzfall.** Bei P=197 und C₃=0 müsste Σdᵧ gerade sein und zwischen 489 und 490 liegen. Also ist Σdᵧ=490, jede der fünf doppelt beflaggten Familien kommt an genau 98 Wurzeln vor. Ferner gilt Σsᵧ/2=692. Genau eine Wurzel hätte zwölf einfach beflaggte Zeilen und alle anderen hätten vierzehn. Dies sind notwendige Zähldaten. Für P ist hier keine uneingeschränkte Untergrenze von 198 bewiesen.

## Adas 840 Paarbedingungen

Sieben Partnerachsen ergeben 105 Paare von Zellen mit gemeinsamer Achse und je acht neue Adresspaarbedingungen. Bei der starren gemeinsamen Umbeschriftung aller vier Zeilen einer Zelle genügen 38.400 normalisierte Platzierungen je Zellpaar. Die vollständige Neuberechnung über 99 Mittelpunkte ergab exakt die gelieferte CSV mit 10.395 Zeilen. 7.034 Zellpaare lassen keine Platzierung zu. An jedem der 99 Mittelpunkte ist mindestens eines davon enthalten. Am Mittelpunkt 0 hat das Zellpaar 01/04 unter 23.040 vollständig reziproken Platzierungen keine, welche auch alle acht gemeinsamen Nachbarzahlen erfüllt. Nach dem einzelnen Weglassen jeder der acht Zahlengleichungen bleiben der Reihe nach 5, 17, 9, 12, 8, 12, 3 und 12 Platzierungen.

Bei freier Wahl neuer Zeilen derselben Familien ist dieses Zellpaar reparierbar. Beide Vier-Zellen-Belege erfüllen je 24 zellinterne und 48 zellenübergreifende Paarbedingungen. Die gemeinsame Erfüllbarkeit aller 840 mit frei gewählten Zeilen bleibt offen. Adas 14 Sternbijektionen fassen die noch zu koppelnden Inzidenzen exakt zusammen, wenn eine symmetrische Außenmatrix vorausgesetzt wird.

**Abgleich mit dem Abendauftrag.** Ada hat eine zusätzliche lokale Kopplung, eine bedingte Fortsetzungsschranke und ein explizites Gegenmodell für die benannte schwächere Stufe geliefert. Sie grenzt eine starre Reparaturklasse vollständig aus. Eine für jeden vollständigen 99er erzwungene Fortsetzung samt identischem H und C ist weiter offen. Die Resultate liefern deshalb noch keine Transportklasse für Chattys Verlusttest. Die beiden gelieferten Archive sind mit ihren internen SHA-256-Manifesten geprüft. Beide Python-Prüfer liefen hier neu und reproduzierten nach Vereinheitlichung der Zeilenenden ihre Sollausgaben. Die Option `--neu` des zweiten Prüfers erzeugte zusätzlich die vollständige Zähltabelle erneut.

## Claude und die Rechner

Für Claudes neuen Abendauftrag liegt hier bis zur Prüfung am 8. Dezember keine Rückgabe mit einer 18-Zeilen-Belegung oder einem zertifizierten Konflikt vor. Seine Übergabe samt Werkzeugkasten von 18.57 Uhr betrifft den Arbeitsstand. Die vorigen 16 exakten Zeilen, die 2.850 einzeln verträglichen Zeilenpaare je Vorlage und die 29 Vertreter der 52 offenen Spaltenlagen sind im Übergabestand dokumentiert.

| Lauf | Letzter hier belegter Stand am 8. Dezember 2026, MEZ |
|---|---|
| Windows, L+N | 21.41.01 Uhr. Festes F 53.321.728, freies F 91.895.808 Entscheidungen. PID und Startzeit stimmen für beide Prozesse. |
| Windows, Sternzensus | 21.41.06 Uhr. Wurzel 0, 37.045.000.000 neue Knoten, vier von 706 aus der übernommenen Basis geschlossen. Vierer-Suchbaum d5-00007 im letzten Status PAUSED. |
| Ryzen-WSL | Letzte fachliche Messung 09.18.57 Uhr. 338 SPLIT, 347 wartend, zwölf aktiv. |
| Office-WSL | Letzte fachliche Messung 14.22.24 Uhr. Würfel 00 in SOLVE, null von 32 verifiziert. |
| Neue 243er-Kontrollen unter Windows | Start 21.38.59 Uhr. Um 21.41 Uhr beide im Solver mit jeweils über einer Million Entscheidungen. Die abgesonderten 243er-Aufträge betreffen ausschließlich die Kontrollfrage an (8,17). |
