# Dreifachspitze im Strukturfall II der Conway-99-Doppeldiagonale

Gegenprüfung vom 8. Dezember 2026. **Elf Kombinationen aus Spitzenlage und Kontaktprofil bleiben offen.** Für jede liegen ganzzahlige Zeugen mit 16 exakten Zeilen vor. Ein konkreter Zeuge in Bahn 3 kann seine sechs markierten Außenzeilen in keiner Vervollständigung behalten. Für diesen zusätzlichen Ausschluss liegen eine CNF und ein unabhängig geprüftes Zertifikat vor.

## Was aus den Graphaxiomen folgt

Im Wurzelrahmen sei die Zelle durch $y=X_{0,2}, z=X_{1,3}, u=X_{0,3}, v=X_{1,2}$ gegeben. Die Diagonalen $yz,uv$ sind Kanten. Ihre Spitzen sind $w=X_{4,6}$ und $w'$. Strukturfall II bezeichnet hier die Normalform, in der $w$ auch an $u$ grenzt. Die vier Zellseiten fehlen. Aus den gemeinsamen Nachbarzahlen eines srg(99,14,1,2) folgt $w\nsim w'$, da sonst die Kante $uw'$ zwei gemeinsame Nachbarn hätte. Neben $u$ haben die Spitzen genau einen gemeinsamen Nachbarn $c_*$, der an keinen der vier Zellpunkte grenzt.

Claudes $a_2$ zählt die über ein Zelllabel gebildeten Dreieckspartner von $v$, die an $w$ grenzen. $b_2$ zählt die entsprechenden Partner von $y,z$, die an $w'$ grenzen. Der Indikator $\gamma$ ist 1, wenn $c_*$ ein gemeinsames Spitzenlabel ist oder als Außenadresse ein Zelllabel trägt. Die gekoppelte Zählung liefert zunächst $a_2+b_2+\gamma\le 3$. Für die Verschärfung fügt Claude der markierten Menge eine weitere Ecke hinzu. Ein Partner vom Typ $a_2$ ergäbe den Wert −1 für die nichtnegative Zählgröße Ω. Ein Partner vom Typ $b_2$ ergibt den Wert 0. Dann hat jede verbleibende Ecke genau einen oder zwei Nachbarn in der erweiterten Menge, was sowohl einen zweiten solchen Partner als auch $\gamma=1$ ausschließt. Insbesondere liegt der zweite gemeinsame Nachbar von $v,w$ neben $u$ auf einer Außenadresse ohne Zelllabel.

| Bahn | Vertreter der zweiten Spitze | zulässige Profile $$a_2,b_2,\gamma$$ nach diesen Bedingungen |
|---|---|---|
| 1 | $X_{4,7}$ | (0,0,1) |
| 2 | $X_{4,8}$ | (0,0,1) |
| 3 | $X_{5,7}$ | (0,0,0), (0,0,1), (0,1,0) |
| 4 | $X_{5,8}$ | (0,0,0), (0,0,1), (0,1,0) |
| 5 | $X_{8,10}$ | (0,0,0), (0,0,1), (0,1,0) |

Die Handrechnung benutzt die exakten Zeilen der markierten Ecken, einschließlich ihrer Paargleichungen mit der zusätzlich betrachteten Ecke. Bei einer schwächeren Projektion allein auf markierte Paare und Labelrandsummen müssen die erforderlichen Paargleichungen mit der zusätzlichen Ecke mitgeführt werden. Claudes Tabellen mit acht markierten Adressen enthalten Solverstatus und Zählungen. Für deren negative Einzelentscheidungen sind keine Gewichtszertifikate wie auf den Stufen sechs und sieben beigelegt.

## Eingang und Prüfung

Die drei eingegangenen Originaldateien liegen hier mit ihren ursprünglichen Namen. Alle 117 SHA-256-Einträge des internen Manifests stimmten. Der separate Bericht war bytegleich mit BERICHT.md aus dem ZIP.

| Original | SHA-256 |
|---|---|
| Falltabelle (.md) | ab3c4c10200bd7e38a4774f7dc9022eaec7d0102b7c7283c77c0123eae944e66 |
| Belege (.ipynb) | 44484bc3c18d45c126d8fa46282df6a74584a406650f18619e364db96d8292ee |
| Beilagen (.zip) | ca492f1938b8bce9b2e4f2313a4f07ba562e767ac83077f62cf29699c56f0b96 |

Die beiden mitgelieferten Prüfer bestätigten 113 und 108 Unlösbarkeitszertifikate mit ganzzahliger Arithmetik. Die erneute Bahnenrechnung ergab vor und nach Fixierung von $u$ die gleichen Größen 2, 12, 1, 12, 12. Der Stabilisator schrumpft von 384 auf 192 Elemente.

Die separate Gegenrechnung in `gegenprobe.py` rekonstruiert alle 58 gelieferten Kantenlisten und kontrolliert Grade und sämtliche 4.851 ungeordneten Paare. Für alle elf Kombinationen sind sowohl 15 als auch 16 exakte Zeilen belegt. Bei 16 sind dies die Wurzel, die neun Labels 0 bis 8 und die sechs markierten Außenpunkte. Je nach Kantenliste sind 2.276 bis 2.452 Paargleichungen verletzt. Die fünf protokollierten Suchläufe mit einer weiteren exakten Labelzeile und frei gelassenem Profil endeten mit offenem Status.

## Neuer Ausschluss für einen konkreten Zeugen

Getestet wurden die elf explizit profilierten 16-Zeilen-Zeugen. Fixiert wurden die vollständigen Adjazenzen der Wurzel, der 14 Wurzellabels und der sechs markierten Außenpunkte. Dies ergibt eine Menge $F$ von 21 festen Zeilen. Die übrigen Außen-Außen-Kanten wurden freigegeben. Für jede der 78 übrigen Ecken $r$ wurde einzeln geprüft, ob ihre Zeile die folgenden notwendigen Bedingungen erfüllen kann.

1. Grad 14 und die exakte Anzahl gemeinsamer Nachbarn mit jeder Ecke aus $F$.
2. Für jedes Paar mit $r$ darf die Anzahl bereits bekannter gemeinsamer Nachbarn die durch seinen Kantenwert bestimmte Obergrenze nicht übersteigen.
3. Werden zwei Nachbarn von $r$ gewählt, kommt $r$ als gemeinsamer Nachbar hinzu. Für bereits festgelegte Kanten ist insgesamt höchstens einer, für festgelegte Nichtkanten höchstens zwei erlaubt. Bei einem noch freien Kantenwert ist zwei eine notwendige Obergrenze.

**857 der 858 Einzeltests besitzen eine explizite Belegung.** Alle 857 gespeicherten Zeilen wurden mit einer zweiten, mengenbasierten Implementierung nachgeprüft. Verschiedene einzeln gefundene Zeilen können untereinander unverträglich sein.

**Die Ausnahme ist $r=X_{2,9}$** im Zeugen `fall2_b3_a0_b1_g0_0_8.json` mit $w'=X_{5,7}$ und Profil (0,1,0). Die festen Nachbarn von $r$ sind die Labels 2 und 9 sowie $X_{0,2}$ und $X_{5,7}$. Auch bei freier Wahl aller übrigen Adjazenzen von $r$ gibt es keine zulässige Ergänzung. Zur unabhängigen Negativprüfung übersetzt `beleg_x29.py` notwendige Bedingungen direkt in 1.925 Klauseln über 77 Variablen. PicoSAT lieferte UNSAT und einen RUP-Beweis. drat-trim bestätigte die Formel mit **s VERIFIED**, 213 ursprünglichen Klauseln im Beweiskern und 2.005 Resolutionsschritten. Die Dateien `x29.cnf` und `x29.rup` sind die geprüfte Eingabe und der Beweis. Der PicoSAT-Metadatenkopf wurde für das Standard-Textformat entfernt.

Die sechs festen Außenzeilen dieses Zeugen scheiden damit gemeinsam aus. Für einen Ausschluss des Profils (0,1,0) in Bahn 3 müsste der Widerspruch bei jeder zulässigen Belegung dieser Zeilen auftreten. Alle elf Fallklassen bleiben offen. Die zehn anderen Zeugen bestehen sämtliche Einzelzeilentests. Eine simultane Ergänzung ihrer 78 freien Zeilen ist offen.

Die Umbenennung der Zelllabels (0 3)(1 2) vertauscht die Enden der ersten Diagonale, erhält die beiden Spitzen und sämtliche ausgeschriebenen Fallbedingungen. Sie vertauscht zugleich $X_{2,9}$ und $X_{1,9}$. Ein ausdrücklich geprüfter positiver Einzelzeilenbeleg für $X_{1,9}$ geht dadurch in eine zulässige Einzelzeile für $X_{2,9}$ des umbenannten Zeugen über. Dort scheitert stattdessen $X_{1,9}$. Damit ist auch konstruktiv belegt, warum ein Test nur der benannten Adresse bei freier Wahl der sechs Zeilen zu kurz greift.

## Reproduktion und Anschluss

Im Verzeichnis dieses Berichts laufen `python gegenprobe.py`, `python fortsetzbarkeit.py`, `python einzelzeilen.py` und danach `python beleg_x29.py` mit Python 3.11 oder neuer und Standardbibliothek. Die CSV-Dateien enthalten die einzelnen Ergebnisse. `einzelzeilen_zeugen.json` enthält die positiven Belegungen als Nachbarbitmasken mit Eckennummern 0 bis 98. Mit `drat-trim x29.cnf x29.rup` ist der negative Befund ohne erneute Suche prüfbar.

Der Symmetrietransport ist mit `python symmetrie_x29.py` reproduzierbar. Die offene Forschungsfrage in Bahn 3, Profil (0,1,0), lautet, ob es eine Belegung der sechs markierten Außenzeilen gibt, unter der beide Zeilen $X_{1,9}$ und $X_{2,9}$ zugleich erfüllbar sind. Dazu müssen die sechs Außenzeilen variabel sein und beide neuen Zeilen dieselben Kantenwerte benutzen. Ein Widerspruch für alle solchen Belegungen würde das Profil in Bahn 3 ausschließen. Für eine Änderung der laufenden Office- oder Ryzen-Aufträge ergibt sich aus dem vorliegenden Einzelzeugenbefund kein Anlass.
