# ROOT1 mit zwei freien Zehnerklassen · Zwischenrunde vom 10. Dezember 2026

**Für den beschrifteten ROOT1-Rahmen schließen zwei vollständige Teilraumsuchen 28 rahmenverträgliche Anschlussmatrizen aus.** Zwei waren aus der Nachtrunde bekannt. Die übrigen 26 unterscheiden sich als beschriftete Matrizen von diesen und voneinander. Isomorphe Matrizen wurden nicht identifiziert. Der ganze Rahmen und die Existenzfrage bleiben offen.

## Eingaben und Zählung

H ist der feste 28er-Rahmen, C die 28×71-Matrix seiner Anschlüsse und D der gesuchte Außenblock. Jede C-Spalte ist die Vereinigung ihrer beiden Adressen mit je zwei Labels. Eine Partnerzuordnung der linken und rechten Adressen permutiert drei Klassen (51,10,10) getrennt. Die 51 gewöhnlichen Adressen enthalten ausschließlich private Labels. Jede der beiden übrigen Klassen enthält ein festes gemeinsames Label und genau ein privates Label. Wir arbeiten mit festen linken Spaltenpositionen. Die rechten Adressen sind aus C eindeutig zurückzugewinnen.

Die 1.366 Kandidaten jeder ursprünglichen Aufgabe (Mitte oder eine klasseninterne Transposition) haben mit der anderen Saat keine Überschneidung. Die Saaten unterscheiden sich an 67 Positionen. Jede einzelne Transposition ändert die Matrix der privaten Paarzahlen um das äußere Produkt zweier von null verschiedener Adressdifferenzen. Innerhalb einer Klasse sind die privaten Inzidenzvektoren auf jeder Seite verschieden. Also verletzen je 1.365 Zuordnungen die Margen und nur die Mitte besteht. Beide Mitten haben eine leere D-Zeilendomäne. Dieser erste Versuch hätte gegenüber der Nacht keinen zusätzlichen C-Ausschluss gebracht.

Im größeren Versuch variieren bis zu vier der 51 gewöhnlichen Bilder und alle 20 übrigen Bilder beliebig innerhalb ihrer Klasse. Die gewöhnlichen Teile der Saaten unterscheiden sich an 50 Stellen. Die beiden Umgebungen sind daher disjunkt. Alle 144 privaten Margen stammen aus den Rahmengleichungen. Für jedes überlebende C wurden beide Adressrichtungen sowie alle 378 Rahmenpaare am konkreten Teilgraphen geprüft.

| Zahl veränderter gewöhnlicher Bilder | Gewöhnliche Permutationen je Saat | Davon mit Ergänzung, 3101 / 3102 | Ganze rahmenverträgliche C, 3101 / 3102 |
|---:|---:|---:|---:|
| 0 | 1 | 1 / 1 | 4 / 8 |
| 2 | 1.275 | 1 / 1 | 8 / 4 |
| 3 | 41.650 | 0 / 0 | 0 / 0 |
| 4 | 2.249.100 | 0 / 1 | 0 / 4 |
| Summe | 2.292.026 | 2 / 3 | 12 / 16 |

Die Anzahlen folgen aus binom(51,k) mal der Anzahl fixpunktfreier Permutationen auf k Elementen. Rohmasse beider Teilräume: 60.363.665.138.810.880.000 beschriftete Zuordnungen. Nach den Rahmenbedingungen 28. Nach der notwendigen Außenzeilenprüfung null. Der Beitrag der Zeilenprüfung beträgt genau 28, darunter beide Mitten. In keinem Fall war eine D-Verzweigung nötig.

## Eliminieren beider Zehnerklassen

Fixiere die gewöhnliche Permutation. Ziehe für jedes private Labelpaar (a,b) dessen bereits festgelegte Beiträge vom Soll ab. Ein negativer Rest schließt diese Wahl aus. Die nichtnegativen Restzahlen bilden Kantenmultiplikitäten eines bipartiten Multigraphen auf privaten linken und rechten Labels. Eine Ergänzung zerlegt ihn in zwei Matchings, je eines pro gemeinsamem Label. Die erforderliche Farbmenge an jeder Ecke ist durch die Adresslisten vorgegeben. Umgekehrt bestimmt jede solche Zerlegung eine eindeutige Paarung sämtlicher Sonderadressen und erfüllt die privaten Margen.

Jede Ecke hat Grad höchstens zwei. Bei falschem Grad oder unvereinbaren Endfarben gibt es keine Ergänzung. Auf einem Pfad werden die Farben vom Ende her erzwungen. Eine Doppelkante erhält beide Farben in genau einer Weise als farbige Multimenge. Auf einem einfachen geraden Zyklus gibt es zwei Alternativen. Damit ist die Zahl der Ergänzungen im verträglichen Fall genau 2 hoch der Zahl der einfachen Zykluskomponenten. Jede solche Komponente verbraucht mindestens zwei linke Adressen jeder Farbe. Mit je zehn sind es höchstens fünf Komponenten. Die Schranke **32** gilt für jede gewöhnliche Permutation bei dieser Adressaufteilung und setzt keine Wurzelsymmetrie voraus.

Die 51er-Permutation bleibt der wesentliche Suchraum. Für ROOT1 haben zehn der 144 privaten Paare Soll null. Jede solche Null verbietet bereits einzelne gewöhnliche Spalten. Die bipartite Erlaubnismatrix hat 1.981 Einsen von 2.601. Nach der Brégman-Minc-Ungleichung ist ihre Permanente höchstens das Produkt über die Zeilen von (d!)^(1/d), mit d als Zeilensumme. Dasselbe gilt spaltenweise. rahmenschranke.py rundet jeden Faktor rational nach oben und nimmt die kleinere Schranke. Nach Multiplikation mit 32 ergibt das **75.918.206.996.944.841.735.799.691.888.440.379.874.040.861.117.870.653.095.863.552** als obere Schranke für beschriftete C dieses Rahmens (maßgeblich ist der Integer in schranke.json). Das sind rund 7,59 mal 10 hoch 61. Die Schranke kann weit über dem tatsächlichen Bestand liegen.

## Gemeinsame Sperre

Für eine Familie von C und einen Außenpunkt v mit fester Anschlussspalte bilde den Pool aller vorkommenden Spaltentypen. Jede D-Nachbarzeile von v in einer vollständigen Realisierung muss aus diesem Pool die exakten gemischten Labelbedarfe decken. Kein Nachbar darf mit v zwei Rahmenpunkte gemeinsam haben. Auch zwei gewählte Nachbarn dürfen höchstens einen Rahmenpunkt gemeinsam haben, da sie bereits v gemeinsam haben. Ein möglicher Nachbar scheidet ferner aus, wenn die Kante zu v eine bereits ausgeschöpfte gemischte Paarzahl überschritte. Alle Bedingungen sind notwendig. Verschiedene Alternativen für bewegliche Spalten dürfen im Pool unabhängig auftreten. Eine leere Domäne in dieser Erweiterung schließt alle dargestellten C mit einem einzigen Zeilentest aus. Doppelte Spaltentypen dürfen verschmolzen werden: Zwei Kopien haben mindestens zwei gemeinsame Rahmenpunkte und können nicht beide in der Zeile liegen.

**Außenpunkt 37** (Null-basierung der gesamten 99×99-Matrix mit den Rahmenpunkten 0 bis 27) sperrt beide Listen. Für Saat 3101 genügt ein Test auf dem Pool von 97 Spaltentypen, für 3102 einer auf 101. Die Zielspalte ist jeweils innerhalb ihrer Liste fest. 17 bzw. 21 Zeilen liefern eine solche gemeinsame Sperre. Separat wurden alle 71 exakten lokalen Zeilendomänen jeder der 28 Matrizen mit dem bisherigen Programm gezählt. Je C waren 35–44 bzw. 40–50 Domänen leer.

Die sechs zusätzlich untersuchten Teilräume fixieren nur die im JSON-Komplement der Liste free stehenden Positionen. free verwendet Außenindizes 0 bis 70, target die Gesamtnummerierung. Bis zu 44 Bilder bleiben beweglich. Ein einziges leeres Zeilenproblem auf der Vereinigung aller nach den festen Einträgen einzeln erlaubten Spalten schließt jeweils alle Permutationen aus. Der unabhängige Abgleich mit der größeren Suche zeigt nach Rahmenbedingungen je 2 bzw. 6 überlebende C. Diese mehrfach überlappenden Teilräume liefern keinen Zusatz zur Zahl 28. Ein solches Zertifikat braucht nur H, die fixierten Spalten und die Zielzeile. Es gilt für jedes C, das die fixierten Einträge teilt.

## Nachprüfung und Grenzen

schichten.py enumeriert mit in Fünferbitfelder gepackten ganzen Zahlen. Die Schutzbits testen alle Restwerte parallel. Bei höchstens vier geänderten Positionen liegt jedes mit 16 verschobene Feld zwischen 12 und 22, ohne Übertrag. pruefen.py verwendet separat dynamische Mengen von erlaubten Paaren, explizite ganzzahlige Restzähler und eine zweite Sonderadresssuche. Beide Methoden geben dieselben vollständigen Lösungslisten. Zusätzlich reproduzieren die beiden bekannten 243er alle ihre 199 wahren Außenzeilen mit dem Pooltest. Sie kontrollieren diesen Test, nicht die Vollständigkeit des ROOT1-Katalogs.

Zur Reproduktion das mitgelieferte Nachtarchiv in einen Ordner entpacken und den Ordner zwischen_root1_20261210 als Geschwister von projektor_transport_20261210 danebenlegen. Mit Python 3 nacheinander zylinder.py, schichten.py, pruefen.py und rahmenschranke.py ausführen. Die Skripte benötigen nur die Standardbibliothek und die mitgelieferten Projektmodule. Die Zeitmessungen einzelner Programme im Laufprotokoll sind Wiederholungsmessungen auf dem lokalen Windows-Rechner. Für die Zensuszeit pro gewöhnlicher Permutation ist die Zahl 4.584.052 der Nenner. Eine Laufzeitprognose für den ganzen Rahmen lässt sich daraus nicht ableiten.

Der nächste aussagekräftige Test wäre eine Suche über teilweise festgelegte gewöhnliche Bilder, die die nichtnegativen privaten Restzahlen schon während der Zuordnung fortschreibt und beide Zehnerklassen rekonstruiert, sobald die 51 Positionen feststehen. Eine globale Laufentscheidung benötigt gemessene Teilbaumgrößen und eine vollständige, disjunkte Abdeckung.

Literatur zur verwendeten Permanentenschranke: David Galvin, [Brégman’s theorem and extensions](https://academicweb.nd.edu/~dgalvin1/pdf/bregman.pdf).
