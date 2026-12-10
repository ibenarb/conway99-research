# Wurzeltransport · Ergebnisse des Nachtauftrags vom 10. Dezember 2026

**Eine feste Partnerzuordnung lässt sich in einem vollständigen 99er mit höchstens 266 gezielten positiven Kantenprüfungen als Automorphismus bestätigen**, wenn sie die erste Wurzel auf eine andere nichtbenachbarte Wurzel schickt und die Proben bestanden werden. Ein Übergang zu einer dritten Ecke ist eingeschlossen. Sind der 28er-Rahmen und sämtliche Außenanschlüsse bereits identifiziert, genügen **144** dieser Proben. Der vollständige Beweis steht in [BEWEIS.md](BEWEIS.md).

| Bereits gesicherte Daten | Weitere positive Proben genügen |
|---|---:|
| Partnerbijektion der ersten Wurzelsterne, Adressabbildung daraus induziert | 14 für H, 108 für C, 144 für D, insgesamt 266 |
| Identifizierter 28er-Rahmen H | 108 für C und 144 für D, insgesamt 252 |
| Identische H,C unter derselben Abbildung | 144 für D, durch höchstens 18 geeignete Blockzeilen |

Früher genügten bei identischen H,C beliebige 330 bestätigte der 365 Blockkanten oder 50 beliebige gleiche vollständige Blockzeilen. Die neue Schranke verwendet gezielt gewählte Zeilen und Kanten. Die Wahl der Zeilen erfolgt über positive Restnormen des negativen Eigenraums. Die Auswahl der acht positiven Kanten einer gewählten Zeile setzt die Kenntnis der Quellzeile voraus. Bei einer Suche ohne vollständigen Quellgraphen kann man stattdessen über alle zulässigen ganzen Zeilen verzweigen.

## Ein Ausschluss unabhängig von sämtlichen Außenanschlüssen

Im 26er-Rahmen ohne die zwei Wurzeln kann keine kubische Zusammenhangskomponente auf 8 oder 12 Ecken vorkommen. Für ihre t Ecken wären auf den 71 Außenecken ganzzahlige Anschlusszahlen h mit Σh=10t und Σh²=3t²/2 nötig. Für beide Größen ergäbe sich Σ(h−1)(h−2)=−2. Das schließt jede Wahl von C gleichzeitig aus.

| Nenner im bestehenden Rahmenkatalog | Durch dieses Kriterium ausgeschlossen |
|---|---:|
| 2.677.638 geordnete Rahmenklassen | **563** |
| 1.345.721 ungeordnete Rahmenklassen | 342 |
| 13.804 geordnete Rahmenklassen mit lokalem Wurzeltausch | 121 |
| 8.105 ROOT-Typen als Ausgangsrolle | 121 betroffen, kein ganzer ROOT-Typ ausgeschlossen |
| 116 gerichtete Familien | 46 betroffen, keine ganze Familie ausgeschlossen |

Die erste Zählung verwendet Fixpunktzahlen beider Matchings unter der Gerüstgruppe sowie die tauschende Nebenklasse. Die zweite beginnt einzeln bei allen 8.105 historischen Quelltypen, baut die konkreten 26er-Graphen auf und bildet die Bahnen der rechten Paarungen unter dem Stabilisator der linken. Beide Wege ergeben für **jede** der 116 Familien dieselben geordneten Zahlen. Den 563 Klassen entsprechen 750 ausgeschlossene rechte Matchings bei festen Quelltyp-Repräsentanten. Unter diesem Filter verbleiben 2.677.075 geordnete Rahmenklassen. Die Zahl der möglichen Vorkommen pro vollständigem Graphen ist damit nicht gemessen. Die 97 Kokliquentypen benutzen eine andere Fallaufteilung.

## Was aus H und zwei Anschluss-Spalten folgt

Für zwei Außenpunkte u,v genügt der auf S,u,v beschränkte positive Spektralprojektor schon für bedingte Kantenentscheidungen. Die beiden vollständigen Anschluss-Spalten von u und v sind gegeben. Die übrigen 69 Spalten bleiben frei. Die Wurzelrollen, die 71er-Adressbijektion, die im Rahmen bereits verbrauchten gemeinsamen Nachbarplätze sowie die lokal sichtbaren Paarobergrenzen werden als Grundtest berücksichtigt. Tabelle und Code zählen **ungeordnete Paare von Spaltentypen**, für die dieser Grundtest mindestens einen Kantenwert zulässt. Gezählt wird pro benanntem, beschriftetem Rahmen.

| Ergebnis des zusätzlichen Tests mit beiden Spektralmatrizen | Neuer involutiver Startrahmen ROOT1 | Rahmen Nr. 13, ROOT-ID 2420 |
|---|---:|---:|
| Spaltentypen vor dem geometrischen Einzeltest | 2.801 | 2.801 |
| Lokal zulässige einzelne Spaltentypen | 2.161 | 2.655 |
| Geprüfte lokal mögliche Spaltenpaare | 2.189.920 | 3.290.002 |
| Beide Kantenwerte ausgeschlossen | **155** | **2.483** |
| Null neu erzwungen, vorher beide Werte offen | 1.795 | 10.645 |
| Eins neu erzwungen, vorher beide Werte offen | **1.645** | **10.844** |

„Beide Kantenwerte ausgeschlossen“ umfasst auch Paare, bei denen die Geometrie schon einen Wert verboten hatte. Am zweiten Rahmen waren bei 46 der 2.483 Paare anfangs beide Werte möglich. Beispiel für ROOT1: Hat u als Rahmennachbarn {6,9,18,20} und v die vier Rahmennachbarn {3,5,16,17}, ist **u mit v benachbart**. Sonst liefert ein expliziter ganzzahliger Vektor für eine 30×30-Hauptuntermatrix eines positiven Vielfachen des Spektralprojektors den Wert −5.317.200. Sieben Beispiele einschließlich echter Null-, Eins- und Unverträglichkeitsaussagen sind unabhängig nur mit Ganzzahlarithmetik direkt an den Kanten geprüft. [Zertifikate](zweispalten_belege.json) · [Unabhängiger Prüfer](pruefe_vektoren.py)

## 99er-Blindkontrollen und zwei neu erzeugte Anschlüsse

An den 18 früheren festen H,C-Eingaben ergaben die Zweierminoren allein je 5 bis 14 erzwungene Bits. In Rahmen 13 erzwingen sie auch eine Eins. Keiner der 18 Fälle schließt bereits durch diese Minoren allein. In einem Fall schließt die separate Grad- und Paarfortpflanzung. Die früheren Außenzeilenbeweise aller 18 Fälle bleiben maßgeblich. Bei zwei der 17 unter Fortpflanzung offenen Fälle bestimmt die kombinierte Prüfung zusätzliche Bits gegenüber der Fortpflanzung allein (drei bzw. eins).

Am **selben** neuen ROOT1-Rahmen mit ausgeschriebenem lokalen Tausch wurden bei freier Wahl von C zwei verschiedene 71er-Zuordnungen gefunden. Beide bestehen in beiden Richtungen die Adressprüfung und alle 144 privaten Paarbedingungen. Die 28 Rahmengrade und alle 378 Paarzahlen im Rahmen stimmen. Nach Festlegung von C wurden sämtliche lokalen Außenzeilendomänen exakt gezählt:

| Saat | Leere Domänen von 71 | Größte Domäne | Summe aller Domänengrößen |
|---|---:|---:|---:|
| 3101 | 43 | 5 | 59 |
| 3102 | 47 | 4 | 48 |

Für **alle 90** leeren Domänen wurden eine separate 71-Variablen-CNF rekonstruiert und PicoSAT-Beweise erzeugt. drat-trim und ein separater Python-RUP-Prüfer bestätigen sie. Insgesamt enthalten sie 13.384 RUP-Schritte. Für jede nichtleere Domäne wurde ein Zeuge auch gegen die separat erzeugte CNF geprüft. Ein kurzer Beleg der ersten Saat betrifft die Ecke 74, einer der zweiten die Ecke 75. Beide brauchen je 22 RUP-Schritte. Damit sind diese beiden C ausgeschlossen. Die Existenz anderer zulässiger C desselben Rahmens bleibt offen.

## Blinde Rekonstruktion vollständiger Kontrollen

Aus beiden 243er-Graphen wurden für das nichtbenachbarte Paar (0,4) zunächst nur H,C und die Gradparameter bereitgestellt. Eine vollständige Zeile wurde ausschließlich bei ausdrücklicher Abfrage eingesehen. Erst nach der Rekonstruktion wurden sämtliche 19.701 unbekannten Blockpaare mit der Originalmatrix verglichen. An beiden Kontrollen hat U Dimension 41. Die Restprojektoren haben die Ränge 68 und 90. Idempotenz, Orthogonalität, Spur, Nullwirkung auf C und die jeweilige Eigenwertgleichung wurden exakt nachgerechnet.

| Versuch | BvLS | Djematene |
|---|---:|---:|
| Allein durch die anfangs geprüften Gram-Zweierminoren erzwungene Außenbits | 0 | 0 |
| Durch Grad- und Paarfortpflanzung anfangs festgelegte Bits | 2.664 | 2.646 |
| Vollständige Zeilenabfragen bei reiner Gram-Rekonstruktion | 60 | 56 |
| Vollständige Zeilenabfragen mit zusätzlicher Fortpflanzung | **21** | **21** |
| Dabei tatsächlich noch unbekannte abgefragte Bitwerte | 1.744 | 1.613 |
| Positive Probenvariante, ausgewählte gewöhnliche Zeilen | 27 | 25 |
| Dabei verschiedene positive D-Kanten im Zertifikat | 384 | 346 |
| Davon zum Zeitpunkt der gewählten Probe noch unbekannt | 324 | 289 |

Die unterschiedlichen Zeilenzahlen folgen aus der zusätzlichen Einschränkung auf gewöhnliche Außenpunkte beim Positivtest. Die alte Einzelkante (8,17) blieb anfangs bei beiden Kontrollen offen. Die hohe Zahl durch einfache Fortpflanzung festgelegter Bits ist mit den veröffentlichten stärkeren Einzelzeilenbeweisen vereinbar.

**Eine echte Dreiwurzelbewegung wurde durchgespielt.** Im BvLS ist die ziffernweise Addition von 4 ohne Übertrag in der fünfstelligen Basis-3-Darstellung ein Automorphismus mit 0→4→8. Die aus seiner Zuordnung der ersten Partnersterne abgeleitete Abbildung stimmt punktweise damit überein. Das Kurzzeugnis besteht 26 H-Proben, 340 C-Proben und 384 verschiedene positive D-Proben. Anschließend stimmen alle 29.403 ungeordneten Paare. Eine andere partnererhaltende Zuordnung durch Vertauschen zweier Partnerenden verfehlt 190 dieser Proben. Diese 243er-Zahlen dienen als vollständiger Test des Verfahrens. Die Zahl 266 für den 99er folgt aus dem Beweis.

**Ohne die Eintragsgrenzen bleibt rationale Freiheit.** In beiden 243ern haben die vier Außenadressen mit Koeffizienten +1 auf 10,21 und −1 auf 12,19 zusammen Cw=0. Die orthogonale Spiegelung I−wwᵀ/2 auf O fixiert alle Rahmenanschlüsse und die Eins. Der konjugierte Block ist weiterhin symmetrisch, hohl und erfüllt sämtliche linearen und quadratischen Blockgleichungen. Er unterscheidet sich an 272 ungeordneten Paaren und hat als kleinsten Eintrag −1/2. Dies wurde direkt mit ganzzahligen Matrixprodukten geprüft. Ein zweiter binärer Block ist damit nicht nachgewiesen. Die Bedingung 0≤D≤1 erweist sich bei exakten quadratischen und Gradgleichungen bereits als ausreichend für Binärität.

## Was jetzt tatsächlich endlich klein wäre

Bei festem H,C und höchstens zwei verbleibenden ganzen Zeilen pro gewähltem Pivot gibt es höchstens 2¹⁸ = **262.144 Enden** im vollständigen Suchbaum. Das Verfahren `festes_c.py` verzweigt über geprüfte Zeilendomänen, berücksichtigt reziproke Kanten, rekonstruiert den Rest und kontrolliert vollständige Lösungen direkt. Bei einem 99er-Fund wird eine Kantenliste mit dem Hash der vollständigen Matrix gesichert. An den beiden neuen C scheitert die Suche bereits an leeren Domänen. An den 243er-Positivkontrollen wurden die Zeilendomänen bewusst auf die Referenz sowie benannte Alternativen an 8 und 17 eingeschränkt. In diesen abgegrenzten Kontrollräumen gewinnt die Suche jeweils genau das Original zurück. Das ist keine Enumeration aller Ergänzungen der 243er.

**Offene Beweispflicht.** Weder 18 noch 266 begrenzen die Zahl möglicher freier Rahmenanschlüsse C. Um Asymmetrie auszuschließen, braucht es eine in jedem hypothetischen asymmetrischen Kandidaten erzwungene Partnerzuordnung zwischen verschiedenen Wurzeln, die diese Prüfungen besteht, oder ein Argument, das alle verbleibenden Kandidaten anderweitig ausschließt. Ein 99er wurde nicht gefunden.

[Beweis](BEWEIS.md) · [Übergabe für Ada und Claude](UEBERGABE.md) · [Reproduktion](REPRODUKTION.md)
