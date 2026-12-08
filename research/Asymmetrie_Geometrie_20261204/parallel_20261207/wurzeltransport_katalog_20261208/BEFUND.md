# Wurzeltransport im Conway-99-Problem

8. Dezember 2026. Untersucht wird das geordnete Paar verschiedener, nichtbenachbarter Ecken x,y eines hypothetischen srg(99,14,1,2). Der lokale Rahmen ist der **induzierte Graph auf N[x] ∪ N[y]**, mit 28 Ecken. Die Prismenzahl und die Automorphismengruppe des Gesamtgraphen sind frei.

## Ergebnis

Die 8.105 bekannten ROOT8105-Typen zerfallen für den Wurzelwechsel in 116 Familien. Aus der Familie von (x,y) folgt genau eine Gegenfamilie für (y,x). Es gibt 72 selbstduale Familien und 22 Paare verschiedener Familien. Insgesamt sind 1.764.635 geordnete Typenpaare auf diesem lokalen Niveau möglich. Bei jedem der übrigen 63.926.390 geordneten Typenpaare scheitert bereits die gemeinsame Realisierung im 28-Ecken-Rahmen. Diese Zahlen sind keine Vorkommenshäufigkeiten in einem vollen 99er.

| Gegenstand | Anzahl |
| --- | ---: |
| Kontaktmuster bei fester Beschriftung | 56.011.010 |
| ROOT8105-Typen unter partnererhaltender Umbenennung | 8.105 |
| Erlaubte Matchings der fünf freien Paare je Typrepräsentant | 292 bis 372 |
| Summe dieser Matchingzahlen über die Typrepräsentanten | 2.944.568 |
| Lokale Isomorphieklassen mit geordnetem Wurzelpaar | 2.677.638 |
| Lokale Isomorphieklassen mit ungeordnetem Wurzelpaar | 1.345.721 |
| Geordnete Klassen mit einem lokalen Wurzeltausch | 13.804 |
| Davon mit einem lokalen Wurzeltausch der Ordnung zwei | 13.786 |
| Davon mit kleinstmöglicher Tauschordnung vier | 18 |

Die 18 Ausnahmen verteilen sich auf 16 historische Root-IDs. Ein zweiter Prüfer enumeriert direkt an jedem dieser 28-Ecken-Graphen **sämtliche** wurzeltauschenden Isomorphismen. In jeder der 18 Ausnahmen haben alle Tauscher Ordnung vier. Bei den IDs 10 und 6140 gibt es für den betreffenden Rahmen je vier Tauscher, bei den übrigen 16 Rahmen je zwei. Die 18 expliziten Graphen sind paarweise verschieden, auch nach Vertauschen der Wurzelmarkierung.

**Folgerung für einen vollständigen Graphen.** Tauscht ein globaler Automorphismus gerade x und y miteinander aus, so beschränkt er sich auf einen Tauscher des lokalen Rahmens. Für die 18 Ausnahmen muss seine Ordnung daher durch vier teilbar sein. Bei einem Rahmen ohne lokalen Wurzeltausch kann kein globaler Automorphismus diese beiden Ecken miteinander vertauschen. Ein Automorphismus mit g(x)=y und g(y)=z für einen dritten Punkt bleibt möglich. Die Vollständigkeit des lokalen Katalogs entscheidet weder das Vorkommen eines seiner Rahmen im 99er noch die Asymmetrie des Gesamtgraphen.

## Konstruktion und Deckung

Wähle die beiden gemeinsamen Labels von x und y als a=0, b=2, mit Partnern a′=1 und b′=3. Das Außenlabelpaar {a,b} bezeichnet y. Seine zwölf Außennachbarn an der Wurzel x sind zwölf Zweieradressen und bilden als solche einen einfachen Graphen H auf den 14 Labels. Aus den gemeinsamen Nachbarzahlen mit y folgt Grad eins an a,a′,b,b′ und Grad zwei an den übrigen zehn Labels. Native Partnerkanten und die Adresse {a,b} sind ausgeschlossen. Jeder solche H ist die disjunkte Vereinigung zweier Pfade und einiger einfacher Zyklen. Die beiden Pfade haben zusammen vier ausgezeichnete Enden. Ihre Längen werden in den Tabellen als Eckenzahlen angegeben.

Die Aufzählung läuft über 42 unmarkierte Pfad-/Zyklusformen, die erlaubten Endrollen und die Paarungen der zehn inneren Labels. Division durch die vollständige Gerüstgruppe erfolgt durch Bahnenbildung mit Pfadumkehrungen, Zykeldrehungen, Spiegelungen und Permutationen gleichartiger Komponenten. Die unabhängige Rekursion über die Restgrade beschrifteter Labels ergibt dieselbe Gesamtmasse. Die alte Konvention i ↔ i+7 wird durch i ↦ 2(i mod 7)+⌊i/7⌋ in die Paarung aufeinanderfolgender Labels umgerechnet. Für **alle 8.105** historischen IDs stimmen Klasse, Stabilisatorordnung und Orbitgröße. Die Zuordnung ist bijektiv.

Zwei der zwölf Außennachbarn, die ein Label mit y teilen, sind innerhalb dieses Zwölferblocks isoliert. Die zehn übrigen bilden fünf Partnerkanten. Das Matching darf nur zwei Adressen ohne gemeinsames Label verbinden: Sie haben bereits y als gemeinsamen Nachbarn. Umgekehrt erzeugt jede solche Wahl einen wohldefinierten 28-Ecken-Rahmen. Die beiden Wurzelzeilen erfüllen dort ihre Anforderungen an jeden schon vorhandenen Punkt. Alle weiteren bereits sichtbaren gemeinsamen Nachbarzahlen erfüllen die jeweilige Obergrenze. Bei zwei privaten Labels derselben Seite folgt das aus der Eindeutigkeit der Paaradresse. Ein privates Label und eine private Außenecke können höchstens den Labelpartner und den Matchingpartner gemeinsam sehen. An den beiden gemeinsamen Labels liefert y einen Beitrag, aber ein H-Nachbar, der dieses Label trägt, ist im Zwölferblock isoliert. Eine Erweiterung in die 71 übrigen Ecken ist damit offen.

## Gegenfamilie und unabhängige Paarungen

Die Familie vergisst vorübergehend die fünf nativen Paare unter den zehn inneren Labels, erhält jedoch H und die vier Endrollen a,a′,b,b′ bis auf gleichzeitigen Tausch der beiden benannten Achsen. Der umgekehrte Kontaktgraph ist bereits festgelegt. Seine Labels sind die gemeinsamen Ecken a,b sowie die zwölf H-Kanten als neue Eckennamen. Jedes der zehn inneren Quelllabels verbindet seine beiden inzidenten H-Kanten. Am Quelllabel a′ wird seine H-Kante mit der neuen Ecke a verbunden, entsprechend bei b′ mit b. Die neuen Partner von a,b sind die H-Kante durch a bzw. b. Dieser Umbau ist einfach das Lesen derselben Inzidenzen von der anderen Wurzel aus. Zweimaliges Vertauschen stellt die ursprüngliche Familie wieder her.

Links und rechts können die jeweils fünf noch offenen Partnerkanten unabhängig gewählt werden. Daher kommt in diesem lokalen Katalog **jedes** Typenpaar zwischen einer Familie und ihrer Gegenfamilie vor. Das beweist die Vollständigkeit der Relation in `familien.csv`. In 44 Familien mit zusammen 2.712 Roottypen sind die beiden Rollen bereits am Gerüst unterscheidbar. Bei jedem der 5.393 übrigen Roottypen ist mindestens eine lokal involutiv tauschbare Ergänzung möglich. Die einzelne gewählte Ergänzung kann jedoch jeden lokalen Tausch verhindern.

Beispiel: Familie 25 hat die Pfade mit zwei Ecken und Enden a′,b′ sowie vier Ecken und Enden a,b, dazu Zyklen der Längen drei und fünf. Nach dem Wechsel entstehen zwei Pfade zu je drei Ecken. Sie gehören zur Gegenfamilie 47. In dieser Situation sind beide Rollen bereits an den Pfadlängen unterscheidbar.

Jeder tatsächliche vollständige Graph muss zudem globale Zählgleichungen erfüllen. Zählt man über alle 8.316 gerichteten Nichtkanten, kommt eine Familie ebenso oft vor wie ihre Gegenfamilie. Bei einer selbstdualen Familie ist die Gesamtzahl gerade, weil die beiden Richtungen derselben Nichtkante paarweise gezählt werden.

## Zählkontrolle für die Rahmen

Bei festem ungerichtetem Kontaktgerüst mit markierten Endrollen wirkt seine Stabilisatorgruppe K gleichzeitig auf die beiden Mengen U und V der erlaubten Paarungen. Die Bahnenzahl auf U × V ergibt sich aus dem Mittel der Produkte der beiden Fixpunktzahlen. Bei selbstdualen Familien tauscht eine zweite Nebenklasse die Seiten. Für einen rollentauschenden Gerüstisomorphismus g erzwingt die erste Paarung u die zweite als g(u). Der Fixpunkttest reduziert sich damit auf g²(u)=u. Das Mittel über die tauschende Nebenklasse gibt die Zahl der geordneten Bahnen, die unter Rollenwechsel fest bleiben. Daraus folgen die ungeordneten Zahlen.

Als zweite Rechnung erzeugt `tauschordnung.py` die tauschbaren Paare ausdrücklich, bildet ihre Bahnen und bestimmt die kleinste Ordnung eines Tauschers. Die beiden Rechnungen stimmen für jede einzelne Familie überein. Für die historischen 128 Roots reproduziert der neue Prüfer die früher mit nauty bestimmten 22.948 geordneten und 22.192 ungeordneten Klassen. Die damalige Stichprobe war unter Rollenwechsel nicht abgeschlossen. Dies wird im Abgleich berücksichtigt.

## Erste offene Gleichungen und Anschluss an Adas Kriterium

Für eine mögliche Abbildung x ↦ y ↦ z muss der gerichtete ROOT8105-Typ von (x,y) mit dem von (y,z) übereinstimmen. Das gilt auch bei z verschieden von x. Der Katalog lässt die möglichen Rollentransporte vor der Blockprüfung bestimmen. Der Nachweis eines Automorphismus des Gesamtgraphen braucht weiterhin Adas Blockkriterium oder einen gleichwertigen Vollgraphnachweis.

Für die beidseitige Erweiterung eines festen Rahmens S=N[x] ∪ N[y] ist die Zuordnung der 71 freien Quelladressen zu 71 freien Zieladressen nötig. Sie muss die Inzidenz mit den zwei gemeinsamen Labels bewahren. Für jedes der 12 × 12 Paare aus einem privaten Label von x und einem privaten Label von y muss die Zahl zugeordneter gemeinsamer Außenpunkte exakt 2−Aᵢⱼ−|N(i) ∩ N(j) ∩ S| betragen. Diese 144 Gleichungen koppeln die erste und zweite Sicht. Ihre gleichzeitige Erfüllbarkeit wird durch den lokalen Katalog nicht entschieden.

## Reproduktion und historische Herkunft

Mit Python ab 3.10 aus diesem Verzeichnis nacheinander `python katalog.py .`, `python rollentausch.py`, `python tauschordnung.py` und `python direktpruefung.py` aufrufen. Die Programme verwenden die Standardbibliothek. In `typen.csv.gz` kennzeichnen die 84 Bits der Hexmaske die Nichtpartnerpaare in lexikographischer Reihenfolge, die erste Adresse entspricht Bit null. Die Root-IDs sind separat in `root_zuordnung.csv` zugeordnet. Die 18 Rahmen mit Kantenbelegen und Beispielpermutationen stehen in `ordnung4_belege.json` und `ordnung4_direkt.json`.

Die unkomprimierte historische Rootliste enthält 550.100 Bytes und hat SHA-256 `c525d03be144a7493c3239340c6263dcb8a29b5521e5d3b152ce43afe90cac41`. Git-Blob `5d42b2f1e7add66f92f1b0e148703ed9a48227e6`. Ursprung ist der Commit `7c664ebdbf94254179b74eaa523c5bc2150054f5` in `ibenarb/conway99-research`, Pfad `experiments/memetik/root8105_pilot_1_0_1/roots.tsv`. Die damalige Stichprobe stammt aus `docs/memetik/root8105_pilot_20261003/evidence/level2_benchmark.json` desselben Commits. Die ROOT8105-Grundzahl und der Rollenvergleich in der 128er-Stichprobe sind Vorarbeiten.
