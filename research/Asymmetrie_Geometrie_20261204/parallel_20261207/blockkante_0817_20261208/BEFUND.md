# Blockkante (8,17) bei festem (0,4)

8. Dezember 2026. **Die unbeschränkte binäre Entscheidung bleibt bei beiden Kontrollgraphen offen.** Für Djematene reichen zwei weitere bekannte Kanten an Ecke 17, für BvLS vier, damit bereits eine einzige Spalte von CD die Kante (8,17) erzwingt. Die nachfolgenden Mindestzahlen beziehen sich auf die angegebene Spalte. Die übrigen 198 Spalten könnten die Zahl zusätzlich benötigter Werte bis auf null senken.

## Modell und Belege

S ist die Vereinigung der abgeschlossenen Nachbarschaften von 0 und 4. Beide vollständigen Referenzgraphen haben Parameter (243,22,1,2), 44 Ecken in S und 199 im Außenblock O. H und C sind punktweise vorgegeben. Jedes der 19.701 ungeordneten Außenpaare hat genau eine Binärvariable. Die Diagonale ist null. Für jedes s in S und u in O gilt

    Summe D[v,u] über v in N(s) ∩ O = 2 − C[s,u] − (HC)[s,u].

Der Prüfer zählt zunächst alle Grade und gemeinsamen Nachbarn der beiden Referenzgraphen nach. Der bekannte Block erfüllt alle 8.756 Gleichungen mit D[8,17]=1. Für die Suche mit D[8,17]=0 enthält die Grundformel ausschließlich die aus H und C gebildeten Gleichungen und die Gegenannahme. Die Kontrollgraphen stellen je 1.809 ursprüngliche Blockkanten bereit.

| Referenz | Zeile u | Weitere ursprüngliche Kanten von u zu diesen Ecken genügen | Mindestzahl zusätzlicher Festlegungen | Mindestens so viele ursprüngliche Nachbarn verliert u bei Löschung |
|---|---:|---|---:|---:|
| BvLS | 8 | 26, 119, 171, 217 | 4 | 2 |
| BvLS | 17 | 75, 128, 180, 195 | 4 | 5 |
| Djematene | 8 | 26, 151, 202 | 3 | 6 |
| Djematene | 17 | 11, 26 | 2 | 8 |

**Minimalität.** Für jede Zeile enthalten die JSON-Dateien konkrete Nachbarschaften, die den verlangten Wert null und jede Rahmensumme erfüllen. Für jede Auswahl von weniger als der angegebenen Zahl weiterer Positionen stimmt mindestens eine dieser Nachbarschaften dort vollständig mit der Referenz überein. Das umfasst auch vorgegebene Nichtkanten. Der Prüfer testet diese Aussage als Treffermengenproblem auf den Abweichungsmengen. Für die aufgeführten hinreichenden Festlegungen verzweigt er vollständig über die noch offenen Labelkontingente. Der Widerspruch benötigt keinen SAT-Solver. Für die letzte Tabellenspalte prüft er jede kleinere Zahl gelöschter Referenzkanten und die gespeicherten Zeugen für Gleichheit. Alle Nachbarn einer isolierten Zeile haben zwei Adresslabels an der ersten Wurzel. Die Rahmensummen legen deshalb auch ihren Gesamtgrad fest.

**Folge für einen ganzen symmetrischen Binärblock.** Ist (8,17) gelöscht, gehen bei BvLS mindestens **9**, bei Djematene mindestens **45** ursprüngliche Blockkanten verloren. Sei T die Menge der verlorenen ursprünglichen Nachbarn von 8, d ihre Größe. Die geprüften Permutationen fixieren 8 und wirken transitiv auf seinen 18 ursprünglichen Blocknachbarn. Damit verliert jede Ecke von T mindestens m ursprüngliche Nachbarn, mit m=5 bzw. 8. Unter den Nachbarn von 8 hat jede Ecke höchstens einen Nachbarn, weil λ=1. Beim Summieren der Verluste an T werden höchstens ⌊d/2⌋ Kanten doppelt gezählt. Es folgt b ≥ md−⌊d/2⌋. Die unteren Grenzen d≥2 bzw. d≥6 liefern die Behauptung. Diese Schranken verlangen vom gesuchten Block nur Symmetrie, Binärität und die gemischten Zeilengleichungen. Die Referenz liefert die Geometrie, in der Verluste gezählt werden.

## Drei getrennte Kontrollen

* **Binäre Alternative bei BvLS.** Die Datei bvls_alternativ.edges gibt den ganzen Außenblock an. Er verliert 108 ursprüngliche Kanten, gewinnt 108 und behält (8,17). Alle 8.756 gemischten Gleichungen stimmen. 5.436 ungeordnete Außenpaare verfehlen die gemeinsame Nachbarzahl eines vollständigen SRG.
* **Rationale Gegenbelegungen für beide Graphen.** Die JSON-Dateien kodieren vollständige symmetrische Matrizen zwischen null und eins mit D[8,17]=0. Im BvLS-Fall genügen die Werte 0, ½ und 1. Der Prüfer expandiert die Bahnwerte und prüft alle 8.756 Summen mit exakten ganzen Zählern. Jede ausschließlich aus den linearen Gleichungen und den Intervallschranken abgeleitete positive Untergrenze für D[8,17] scheitert an diesen Zeugen.
* **Invariante Nachbarschaft von 8.** Bleibt diese eine Nachbarschaft unter der angegebenen Gruppe der Ordnung 72 bzw. 36 invariant, erzwingen die Nullsummen und die Gleichung für (s,u)=(9,8) in beiden Fällen 2x₁₇+4x₃₆+4x₉₀=2. Die Indizes bezeichnen drei Bahnen möglicher Nachbarn. Binär folgt x₁₇=1. Für eine beliebige Blocklösung kann ihre 8er-Zeile die Symmetrie brechen. Die Gruppen werden nur zur Prüfung dieser Aussage und zum Transport gültiger Folgerungen verwendet.

## Reproduktion und laufende Entscheidung

Im Forschungszweig findet pruefen.py das Kontext-ZIP im benachbarten Übergabeordner. Aufruf mit Python ab 3.11: `python -B pruefen.py`. Alternativ nimmt es den Dateinamen des unveränderten Kontext-ZIP als Argument. Beide JSON-Dateien enthalten die SHA-256-Werte der Eingabegraphen. Die ursprünglichen Kantenlisten stehen darin unter chatty/daten. Die Prüfung benötigt ausschließlich die Standardbibliothek.

formel.py erzeugt die vollständige DIMACS-Grundformel aus einer Kantenliste mit der Gegenannahme. Ihr zweites Argument ist die Ausgabedatei. Alle Kantenvariablen stehen zuerst in lexikographischer Reihenfolge der Außenpaare. Ein erster PicoSAT-Versuch am jeweiligen Gesamtsystem lieferte nach einem Entscheidungsintervall von einer Million keinen Entscheid. Dabei diente eine aus H,C gefundene Belegung als Suchhinweis. Eine externe Blockkante wurde in der Grundformel nicht festgelegt.

| Graph | Variablen | Klauseln | SHA-256 der DIMACS-Grundformel |
|---|---:|---:|---|
| BvLS | 354.861 | 1.205.641 | 6545b703d552da10b4bb19dddaa9565e097c5e8aa2d9df7b9abd9314832ec8ac |
| Djematene | 355.437 | 1.208.107 | bbc305dd924779d2f75c73de012db485f485b0682b81fec60c7b2427637c7564 |

folgerungen.py ergänzt die von den vier Zeilentests zertifizierten Implikationen unter der jeweiligen Gruppe. Der vollständige Suchraum bleibt erhalten, da jede ergänzte Klausel für jede binäre Lösung gilt. Die Suche verlangt keine Invarianz der Belegung. Seit 21.38.59 Uhr MEZ läuft unter Windows je ein einkerniger, zeitlich unbeschränkter 243er-Test. Die beiden Formeln haben 108 bzw. 36 zusätzliche Klauseln. SHA-256 in der obigen Reihenfolge:

    0ac905f03cd167d98f514b987e744bbbb0a70ecbe4d4ff62bf1694b3ca606b5e
    baec3ca9240833a43278dc39ba85fad066fba77de8942b3c3b03f7be22929584

lauf.py prüft einen zurückgegebenen SAT-Block direkt an den gemischten Nachbarzahlen und speichert dessen Kantenliste. Eine UNSAT-Meldung verlangt einen gesonderten Beweislauf und unabhängige Zertifikatsprüfung. Die lokalen Statusdateien lauten work/Blockkante_0817_20261208/lauf_bvls/status.json und work/Blockkante_0817_20261208/lauf_djematene/status.json.

## Reichweite für Conway-99

Die vier minimalen Tests und die Zahlen 9 und 45 gelten an den bezeichneten 243er-Eingaben. Auf einen vollständigen 99er überträgt sich das **Zählargument**: Für verlorene Nachbarn T eines Punkts u und bewiesene lokale Verlustminima m(v) gilt b ≥ Σ_{v∈T} m(v)−⌊|T|/2⌋. Die Werte hängen von der jeweiligen zulässigen Inzidenz und den Referenzkanten ab. Es fehlt eine in jedem hypothetischen asymmetrischen 99er vorkommende Klasse mit derselben punktweisen Identifikation von H und C. Eine obere Verlustschranke von 18 für einen solchen Transport bleibt offen. Der neue 99er-Satz zu Adas Familien steht in ADA_UND_CLAUDE.md.
