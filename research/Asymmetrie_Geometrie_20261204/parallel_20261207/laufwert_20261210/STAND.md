# Wurzeltransport und laufende Rechnungen am 10. Dezember 2026

## Entscheidung

Der nächste Schritt im Wurzeltransport ist ein Existenzargument. Für einen hypothetischen asymmetrischen 99er wären zwei verschiedene Wurzeln und ein einziger gleichzeitig verträglicher Transport ihrer Inzidenzen nachzuweisen. Das Projekt verfügt über Bedingungen, die eine vorgegebene Abbildung als Automorphismus bestätigen können. Den Nachweis, dass eine passende Abbildung auftreten muss, braucht es zusätzlich.

Eine endliche Familie möglicher Rahmenabbildungen kann Ryzen enumerieren, auf gemeinsame Erfüllbarkeit prüfen und mit den bekannten 243er-Kontrollen vergleichen. Die bereits bekannten Resultate zum Wurzelpaar (0,4) liefern dabei Sollwerte. Zusätzliche CPU-Zeit für die bisherigen Suchen ersetzt das Existenzargument nicht. Empfehlung für die nächste Etappe ist, zunächst die belegte Reichweite einer solchen Familie zu formulieren und keinen neuen Großlauf aufzusetzen.

## Direkt auf RB-CUBE gemessen

Die Zeiten sind MEZ. Abgefragt wurden Statusdateien, Prozessidentitäten und CPU-Zähler. Die Abfragen haben keine Einstellungen oder Suchzustände geändert.

| Lauf | Beobachtung | Reichweite |
|---|---|---|
| Ryzen-WSL, Γ₆₆ | Standdatei 00:36:02. 934 Teilungen, 943 wartende und 12 aktive Knoten. Sieben aktive Knoten auf B3_08_d5-00059 und fünf auf B3_07_d5-00058, jeweils Tiefe 5. Daneben zwölf CaDiCaL-Prozesse tatsächlich sichtbar. 21 Startfälle, 955 offene Blätter, keine ausgewiesene Abschlusskategorie. Am Vortag um 08:20:03 waren es 699 Teilungen. | Der freie Fall d=0 steht bei 63 Teilungen und 64 wartenden Blättern. Ein vollständig zertifizierter Abschluss dieses Falls würde 59.237.440 von 61.951.533 offenen beschrifteten σ des betrachteten Γ₆₆-Katalogs erfassen (95,62 %). Ein positiver 99er-Kandidat wird an allen Graden und gemeinsamen Nachbarzahlen geprüft. |
| Windows, L+N | Die getrennten PicoSAT-Prozesse für festes und freies F waren gegen 00:35 identifizierbar. Beide CPU-Zähler stiegen, beide Suchprotokolle schrieben weitere Entscheidungen. Eine Entscheidung liegt bislang für keinen der Prozesse vor. | Zertifiziertes UNSAT bei freiem F und nachgewiesener Modellbrücke würde jede prismenfreie Wurzel ausschließen. Bei festem F betrifft es nur die vorgegebene Matching-Anordnung. SAT liefert einen Kandidaten für die lokale Relaxation. |
| Windows, Sternzensus | 00:36:44, d5-08199. Noch bei Startwurzel 0, 107.937.000.000 neue Knoten, vier übernommene von insgesamt 706 Startwurzeln geschlossen. | Unabhängige Kontrolle genau eines beschrifteten Vergleichskerns, der auch im WSL-Lauf vorkommt. Die vier alten Abschlüsse sind kein neuer Ertrag der laufenden Sitzung. |
| Windows, 243er-Kontrollen | Zwei separate PicoSAT-Prozesse für die Blockkante (8,17) in BvLS und Djematene. Gegen 00:35 stiegen beide CPU-Zähler. | Ein geprüfter Ausgang entscheidet die jeweilige Blockfrage des Kontrollgraphen und kann ein Transportargument testen. Eine Übertragung auf 99 Ecken braucht einen eigenen Satz. |
| Windows, Viererbaum | d5-00007 meldet weiterhin PAUSED. | Separate, gespeicherte Rechnung. Keine laufende CPU-Konkurrenz durch diesen Baum. |

Die aktive Distribution auf RB-CUBE ist Ubuntu-24.04. Ihre Fachquelle liegt unter `~/conway99_workspace/Gamma66_B3_20261207/lauf-e4ae64a1ec407145/status.json`. Das ist der tatsächlich benutzte Pfad mit Pakethash. Die frühere Kurzangabe `lauf/status.json` trifft auf diese Installation nicht zu. Windows und Ryzen-WSL teilen denselben Prozessor mit zwölf physischen Kernen und 24 logischen Prozessoren. Eine einzelne Windows-Abfrage gegen 00:37 ergab 71 % Prozessorauslastung. Daraus folgt keine dauerhaft verfügbare Zahl weiterer Kerne.

## Office auf rb-PC

Letzter belegter Stand aus Ralphs Meldung ist der 9. Dezember, 08:21:05 MEZ. Würfel 00 war in SOLVE, null von 32 verifiziert, Zeitfeld 159.097 Sekunden. Der lesende SSH-Kontakt von RB-CUBE zu rb-PC erreichte am 10. Dezember den Dienst nicht. Ob sich Office inzwischen weiterbewegt hat, bleibt offen.

Office sucht im Vollgraphmodell mit einer prismenfreien Wurzel q(x)=0. Ein unabhängig geprüfter Graph entscheidet die Existenz positiv. 32 verifizierte Ausschlüsse mit lückenloser Würfelüberdeckung und korrekter Modellbrücke würden q(x)≥1 für jede Ecke eines hypothetischen Graphen erzwingen. Weil jedes induzierte Dreiecksprisma an sechs Ecken gezählt wird, folgt aus 6P=Σ q(x)≥99 die Schranke P≥17. Dieses Negativziel teilen Office und der freie L+N-Lauf. Nach einem geprüften Ausschluss im freien L+N-Modell samt Modellbrücke wäre der Office-Auftrag in dieser Frage inhaltlich erledigt. Ein lokales SAT lässt die Vollgraphfrage offen.

## Ressourcenentscheidung

Office als unabhängigen Vollgraphversuch beibehalten, den Γ₆₆-Wald und die freie L+N-Suche mit ihrer ausgewiesenen Reichweite weiterführen. Den Vergleichskern, die festen Matchings und die beiden 243er-Kontrollen bei einer tatsächlichen Konkurrenz um Rechenzeit nachrangig behandeln. Ein Eingriff in einen Prozess ohne gesicherte Wiederaufnahme verlangt eine gesonderte Abwägung. Für einen Ausbau des Typ-65-Piloten gibt es weiterhin keinen belastbaren Aufwandsnachweis.

[Stand des Typ-65-Adresspiloten](../typ65_adresspilot_abgleich_20261210/BEFUND.md) · [Frühere Laufbilanz](../bilanz_20261209/BILANZ.md) · [Ziele und Modellbeziehungen](../fortsetzungsplan_20261208_abend/PLAN.md)
