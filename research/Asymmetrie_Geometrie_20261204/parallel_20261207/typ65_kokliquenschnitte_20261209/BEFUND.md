# Typ 65 · Was die 15er-Koklique für den gemeinsamen Nachbarn der Marken 19 und 21 erzwingt

**9. Dezember 2026.** Für jeden der 55 nach dem Labeltest offenen Adresszweige gibt es ein Vier-Kanten-Muster, das in der ursprünglichen Zweigformel unter Einheitsfortpflanzung offen bleibt und in einem vollständigen Graphen unmöglich ist. Der beigefügte Satz von 41.523 Klauseln macht solche Konflikte unmittelbar sichtbar. Keine der 55 Adressen fällt allein durch Einheitsfortpflanzung mit den zusätzlichen Klauseln. Die übrigen 21 Rohadressen scheitern bereits in F0. Ein vollständiger Graphzeuge liegt nicht vor.

## Ein konkreter Konflikt bei freien Markenzeilen

Im Zweig w=24 sind die Kanten zu den Marken 19 und 21 gegeben. Die unmarkierten Außenadressen 1=(0,3) und 3=(0,5) haben das gerade innere Label 0 gemeinsam. Angenommen, sowohl w=24 als auch die Marke 37=(3,7) grenzen an beide Adressen. Dann haben 1 und 3 drei verschiedene gemeinsame Nachbarn, nämlich das innere Label 0, die Außenadresse 24 und die Außenadresse 37. Das verletzt die Obergrenze zwei. Mindestens eine der vier angenommenen Kanten fehlt. Für den Beweis genügt ihre gemeinsame Anwesenheit. Die übrigen Einträge sämtlicher Markenzeilen sind frei. Die vier Kanten stehen sogar unabhängig von der Wahl des zweiten gemeinsamen Nachbarn im Widerspruch zur SRG-Geometrie.

In der ursprünglichen Formel des Zweigs 24 bleibt die Fortpflanzung selbst dann konfliktfrei, wenn man zwei vollständige Außenzeilen für 24 und 37 sowie die 14 historischen Nullkanten ergänzt. Die dokumentierten Zeilen enthalten alle vier Kanten. Für jede Zweigadresse gibt es einen solchen Test mit zwei vollständigen Zeilen. Eine konfliktfreie Fortpflanzung belegt einen Fixpunkt, keine erfüllende Belegung.

## Rückübersetzung und Beweis

Wir benutzen die Gesamtindizes 0 für die Wurzel, 1+l für inneres Label l und 15+w für Außenadresse w. C umfasst in dieser Reihenfolge die sieben geraden inneren Labels und die acht Außenmarken 19,21,23,37,41,43,53,55. In der neuen 84er-Menge R steht zuerst die Wurzel, anschließend die sieben ungeraden inneren Labels in aufsteigender Folge und danach die 76 unmarkierten Außenadressen in aufsteigender Folge. Umgekehrt bedeutet R-Index 8+i die Gesamtecke 15+uᵢ, wobei u₀,…,u₇₅ die 76 unmarkierten Außenadressen sind. So lassen sich die beiden 84er-Mengen eindeutig auseinanderhalten.

Für die C–R-Inzidenzmatrix B und die Adjazenzmatrix D auf R folgen aus der SRG-Identität die Gleichungen BBᵀ=12I+2J, BD=2J−B und D²+BᵀB=12I−D+2J. Die ersten beiden erfassen Paare mit mindestens einem Punkt in C. F0 erzwingt diese bereits über die Labelgleichungen, die exakten Paargleichungen der Marken und den festen Rahmen.

**Folgerung für R.** Zwei verschiedene Punkte c,d von C haben genau zwei gemeinsame Nachbarn u,v. Beide liegen in R. Für u,v sind c,d damit sämtliche gemeinsamen Nachbarn. Also sind u,v nicht benachbart und haben keinen gemeinsamen Nachbarn in R. In Matrixform gilt (BᵀB)ᵤᵥ=2 und folglich Dᵤᵥ=(D²)ᵤᵥ=0. Die 105 ungeordneten Punktpaare von C ergeben 105 verschiedene solche Paare in R. Denn dieselben u,v können zusammen höchstens zwei C-Punkte sehen. Die bisherige F0-Obergrenze für zwei unmarkierte Außenpunkte zählt Labels und Marken. Ein gemeinsamer unmarkierter Außenpunkt wird darin nicht mitgezählt.

Für den bereitgestellten Klauselsatz wählen wir c als gerades Label l und d als eine der sechs Marken m außerhalb des Auftragspaars. Zwei unmarkierte Adressen u,v mit Label l können nicht zugleich beide an m und beide an w grenzen. Das liefert die Klausel gegen das Vier-Kanten-Muster. Für eine sparsame Auswahl verwenden wir nur w aus den 55 offenen Zweigen, labeldisjunkte w,m, eine Labelachse von l außerhalb beider Adressen und positive Vorgaben, die den geprüften lokalen Labelvorrat der w-Zeile nicht bereits überschreiten. Die Auswahl beschränkt die Ausgabemenge. Jede ausgegebene Klausel hat den direkten Drei-Nachbarn-Beweis. Sie ist auch außerhalb des Zweigs w für die gewählte Adressierung gültig. Andere Arten von C-Paaren liefern weitere Bedingungen.

Dieselbe Geometrie wurde früher nach Festlegung mehrerer vollständiger Zeilen in restprojektion.py benutzt. Der Beitrag dieser Runde ist ihre Umsetzung als direkt verwendbare Verbote für **freie** Markenzeilen mit einem Vergleich gegen die tatsächliche Referenzformel.

## Prüfung gegen die ursprünglichen Formeln

| Prüfung | F2 des jeweiligen Zweigs | F2 mit den 41.523 Klauseln |
|---|---:|---:|
| 76 Zweige, lediglich die beiden Zweigkanten gegeben | 21 Konflikte, 55 offen | 21 Konflikte, 55 offen |
| Je Muster die vier Kanten im zugehörigen Zweig gesetzt | 0 von 41.523 Konflikten | 41.523 von 41.523 Konflikten |
| Je offenem Zweig zwei konkrete vollständige Außenzeilen vorgegeben | 0 von 55 Konflikten | 55 von 55 Konflikten |

Die Tabelle betrifft ausschließlich Einheitsfortpflanzung. Die zweite Zeile zählt verschiedene Annahmen, die sich auf der Ebene vervollständigter Belegungen überschneiden können. Pro offenem w wurden zwischen 165 und 1.320 Klauseln ausgewählt. Die 55 Beispiele bestehen auch die exakten Labelgleichungen ihrer beiden vollständigen Zeilen und die exakte Paargleichung zwischen ihnen. Bei 53 Beispielen sind zusätzlich die 14 Nullkanten gesetzt, die jede der 2.048 früher transportierten Bedingungen aus den beiden Drei-Zeilen-Verboten treffen. In den Zweigen 45 und 77 widerspricht bereits die Zweigkante zu 19 einer dieser Nullen. Dort gilt der Zwei-Zeilen-Versuch ohne diese Zusatzvorgaben. Der Kontrolllauf prüft bei jedem der 55 offenen ursprünglichen Fixpunkte zusätzlich alle Klauseln der vollständigen Eingabe direkt.

Die 41.523 Klauseln ergänzen die Referenz ohne neue Variablen. F1 mit Zusatz hat SHA-256 2da4f06f8b943d6ba2d53efe8bcf2f36b841385273835c6ea90ad30922155df2. Die alten F0-, F1- und F2-Identitäten für Claudes Vergleich bleiben die Referenzwerte. Die Zusatzvariante ist ein eigener Messarm.

## Was ein einzelner vollständiger Stern entscheiden kann

21 Adressen enthalten Label 0 oder 1. Ihre Zeile darf nur einen Außennachbarn mit Label 1 besitzen. Mit den beiden Marken wären es bereits zwei. Für die übrigen 55 Adressen erlauben die Labelkapazitäten insgesamt 766 Kombinationen der acht Markenkontakte einschließlich der beiden vorgeschriebenen Kanten. Beide exakten Spektraltests auf Wurzel, 14 Labels, acht Marken und w lassen alle 766 bestehen. Diese Zählung stimmt adressweise mit Adas Ergebnis überein.

Jede Nachbarschaft in einem SRG(99,14,1,2) besteht aus sieben disjunkten Kanten, denn jede Kante besitzt genau einen gemeinsamen Nachbarn. Damit können höchstens sieben der 15 unabhängigen C-Punkte zu den Nachbarn von w gehören. Die zwei folgenden Kontaktbilder erreichen jeweils acht:

| w | Innere Nachbarn in C | Äußere Nachbarn in C |
|---:|---|---|
| 64=(6,12) | 6 und 12 | 19,21,41,43,53,55 |
| 80=(10,12) | 10 und 12 | 19,21,37,43,53,55 |

Diese beiden Ausschlüsse lassen sich auch aus F0 ableiten. Die acht C-Nachbarn brauchen jeder einen Dreieckspartner in N(w) außerhalb von C. Hier liegen beide inneren Nachbarn in C. Die höchstens sechs verfügbaren Partner sind daher unmarkierte Außenecken. Ein solcher Partner kann nicht zu zwei dieser C-Nachbarn benachbart sein, denn die F0-Paarobergrenze mit w zählt ihre gemeinsame Kante und beide C-Punkte. Für jeden der beiden Sechserkontakte bestehen 155 Außenzeilen die Labelgleichungen allein. Der Ausschluss betrifft Teilfälle von 64 und 80.

Für **jedes der übrigen 764 Kontaktbilder** liegt in sternzeugen.json eine konkrete 12-elementige Außennachbarschaft mit passenden Labelzahlen und einer Paarung vor. Zwei der äußeren Nachbarn erhalten ihren Dreieckspartner im inneren Labelpaar von w; die übrigen zehn sind in fünf Paare mit disjunkten Labelmengen aufgeteilt. Zur Kontrolle wurde für jeden Zeugen der 99-Ecken-Teilgraph aus festem Rahmen, vollständiger w-Zeile und diesen fünf Kanten gebaut. Alle 4.851 Paarobergrenzen werden eingehalten, C bleibt unabhängig und der induzierte Stern an w ist vollständig. Jeder der 55 offenen Zweige hat wenigstens einen solchen Zeugen. Es folgen daraus weder die vollen Grade der übrigen Außenecken noch die exakten Paargleichungen des ganzen Graphen.

## Kontrolle an zuvor untersuchten Achtzeilenwahlen

Je Vorlage wurden alle Außenzeilen für genau ihr w aufgezählt. Dabei gelten die exakten 14 Labelgleichungen, die acht Paargleichungen mit den Marken und die F0-Obergrenzen zwischen w und den übrigen offenen Adressen. Die Spalten zählen vollständige Möglichkeiten dieser einzelnen Zeile.

| Vorlage | w | Anfangsdomäne | Nach den ausgewählten Viererklauseln mit Zentrum w | Nach allen in der Zeile sichtbaren Doppelüberdeckungen aus C |
|---|---:|---:|---:|---:|
| rest_neu, im Teilzweig mit 14 Nullkanten | 25 | 13 | 11 | 11 |
| restzeuge76 | 64 | 26 | 22 | 20 |
| alternative_masken | 59 | 5 | 5 | 5 |

Berücksichtigt man auch ungerade innere Labels als zusätzliche bekannte gemeinsame Nachbarn, bleiben bei w=64 noch 17 Zeilen. Die drei Vorlagen waren früher bereits als Gesamtvorlagen ausgeschlossen. Die Tabelle misst, wie früh die neue Bedingung greift. Sie addiert keine abgeschlossenen Typen oder Rohzweige.

## Stand des Abgleichs

Adas Lieferung Conway99_Ada_Typ65_Adresspartition_20261209.zip (SHA-256 95108b77de07f0e9c432377cfb5164290eeba60c976fa32f3e59c1fd540a091a) wurde gelesen. Alle 76 Adressen, F2-Hashes, Vertreter und Anzahlen der spektral zulässigen Markenkontakte stimmen überein. Laut Adas Nachweis ist der Stabilisator des gewählten ungeordneten Markenpaars trivial. ADRESSBILANZ.csv enthält die gemeinsame Zuordnung. Für eine Aussage über Beweiszeit und Restaufwand braucht es Claudes getrennten Solververgleich. Die vorliegende Runde liefert dafür eine überprüfte Zusatzvariante.

[Strategiebeschluss und bisheriger Beweisstand](https://github.com/ibenarb/conway99-research/commit/85f6475a68f497f47d5029dceea255ca2daf03b2) · [Frühere Typ-65-Sperren](https://github.com/ibenarb/conway99-research/commit/e2feeeae44aab430290c90a68260f988b6b330fb)
