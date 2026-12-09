# Typ 65 nach dem Adresspilot

10. Dezember 2026. Abgleich von Adas Adresspartition, Claudes Vergleich und Chattys Kokliquenschnitten. Die 97 freien Typen bleiben offen. Für Typ 65 bleiben alle 55 nach dem Labellemma zugelassenen Adressen offen. Es gibt weder einen Graphzeugen noch eine belastbare obere Schranke für die Kosten der freien Ergänzung.

## Was die Messung entscheidet

Ada zerlegt nach dem einzigen weiteren gemeinsamen Nachbarn der beiden nicht benachbarten Marken 19 und 21. Beide tragen das innere Label 1. Läge die gesuchte Adresse auf der Achse von Label 1, hätte ihre Zeile zwei Außennachbarn mit diesem Label, obwohl nur einer zulässig ist. Das schließt 21 von 76 Rohadressen aus. Die Zahl der Adressen misst keine Graphenmasse. Für das gewählte Markenpaar ist der Stabilisator innerhalb der geprüften Rahmenumbenennungen trivial.

| Arm | Beobachtung |
|---|---|
| F0, freie Relaxation | Offen nach 4.561 CPU-Sekunden. |
| F1, zusätzlich Wurzelfilter an derselben Wurzel | Offen nach 4.560 CPU-Sekunden. Ein Vor- oder Nachteil für die Laufzeit lässt sich aus dem Paar von Einzelläufen nicht ableiten. |
| F2, zusätzlich Adresse fest | Die 21 Labelwidersprüche sind nach insgesamt 5,644 CPU-Sekunden geschlossen. Für sie liegen die beiden von Claude berichteten Beweisprüfungen vor. Die übrigen 55 Zweige sind nach je rund 60 CPU-Sekunden offen. Der Arm hat insgesamt 3.312,497 CPU-Sekunden verbraucht. |

Die unabhängige Auswertung hat alle 78 Einträge gezählt und in F0 für jede der 76 Adressen ausdrücklich nach der binären Klausel gegen die beiden Zweigkanten gesucht. Genau für die 21 gemeldeten Adressen steht sie wörtlich in der Eingabe. Somit ist der Beweisstatus dieser 21 Zweige zusätzlich abgesichert. Gegenüber dem geometrischen Vorbefund ist die Zahl offener Adressen gleich geblieben. Die vorliegende Kontrolle verwendet die direkte Klausel. Claudes DRAT- und LRAT-Prüfungen sind im Originalbericht dokumentiert.

Der Wurzelfilter bleibt Teil der mathematischen Wahl einer geeigneten Wurzel. Die zugehörige Kardinalitätsbedingung kann für sich genommen frühestens nach 104 falschen der 126 Eingänge weitere Eingangswerte erzwingen. Dafür müssen mindestens 20 Diagonalen vorhanden sein. Das erklärt den Unterschied zwischen seiner Bedeutung für die Abdeckung und der fehlenden frühen Propagation. Die 41.523 Kokliquenklauseln aus dem vorigen Beitrag verwerfen geometrisch unmögliche Vier-Kanten-Muster. Claudes drei Laufarme enthalten diese zusätzlichen Klauseln nicht. Eine Aussage über deren Laufzeitwirkung verlangt einen eigenen Vergleich.

## Wie breit die lokale Suche bleibt

Die beiden publizierten Schätzer lassen sich aus den Produkten der exakten Kandidatenzahlen der 200 Pfade reproduzieren. Für die lokal zulässigen acht Markenzeilen ergibt sich ein Mittel von 9,7832 · 10⁴⁰ mit 0,98 % relativem Standardfehler. Verlangt man darüber hinaus für jede offene Ecke wenigstens eine einzeln passende Zeile, verbleiben geschätzt 3,3773 · 10³⁹ mit 37,39 % relativem Standardfehler. Den zweiten Schätzer tragen sieben Pfade. Er misst die Größe dieser lokalen Stufe in der gewählten Reihenfolge. Eine Familie gemeinsam verträglicher Fortsetzungen oder eine Schranke für den Gesamtaufwand ergibt sich daraus nicht.

193 Pfade endeten nach acht und sieben nach neun gewählten Zeilen. Die erste einzelne Ecke mit leerer Domäne trat in 1, 7, 73, 112 und 7 Fällen nach jeweils 5, 6, 7, 8 und 9 Zeilen auf. So kann ein Pfad bereits vor der achten Marke erkennbar aussichtslos sein und dennoch die vorgeschriebenen nächsten Markenzeilen einzeln wählen. Der Rangtest hat in der Stichprobe keinen Pfad beendet.

## Ein kurzer geometrischer Widerspruch aus fünf Markenzeilen

Im ersten Pfad der zweiten Saat ergibt sich die erste leere Domäne an der Außenadresse v = 79 mit Labels (9,13), nach den Marken 19, 21, 23, 37, 41. Die Adressnummern in diesem Beweis sind äußere Adressen, einzelne Labelnummern stehen ausdrücklich als solche im Text. Die folgenden Schlüsse gelten für jede vollständige Ergänzung des Präfixes.

1. v grenzt an 19 = (1,9), 23 = (1,13) und 41 = (3,11). Das Paar v,19 hat bereits das innere Label 9 als einzigen gemeinsamen Nachbarn. Für v,23 gilt dasselbe mit Label 13. Folglich darf kein weiterer Nachbar von v in den Außenzeilen von 19 oder 23 stehen. Außerdem sind die Labelkontingente von v für 1, 9 und 13 erschöpft.
2. v ist zu 37 = (3,7) und 21 = (1,11) nicht benachbart und hat mit jeder Marke kein inneres Label gemeinsam. Also braucht jedes der beiden Paare genau zwei gemeinsame Außennachbarn. Streicht man aus ihren bekannten Zeilen die Nachbarn aus Schritt 1, so bleiben für 37 die Adressen {6,54,70}, für 21 die Adressen {2,25,28,34,58,60}.
3. 6 und 54 tragen beide das Label 8. Dafür hat v nur einen Platz. Also muss v an 70 und an genau eine der Adressen 6,54 grenzen. Damit sind zugleich die Plätze für Label 8 und für Label 12 (an 70) verbraucht. Aus der Liste für 21 scheiden 28 und 60 mit Label 8 sowie 58 mit Label 12 aus.
4. 70 ist bereits gemeinsamer Nachbar des benachbarten Paars v,41. Da 25 ebenfalls an 41 grenzt, scheidet 25 aus. Für die zwei gemeinsamen Nachbarn von v und 21 bleiben nur 2 und 34. Doch 2 und 34 haben bereits das innere Label 4 und die Marke 21 als gemeinsame Nachbarn. v wäre ein dritter. Das ist unmöglich.

Damit ist die Sackgasse ohne Suche durch vollständige Zeilen nachvollziehbar. Ausgeschlossen sind Ergänzungen dieser Teilbelegung. Der im Pfad gewählte Adresszweig w = 36 bleibt offen.

## Wie oft erklärt eine solche Teilprüfung einen Befund?

`pruefe_paarbedarf.py` liest aus Claudes Originalarchiv für jeden Pfad die erste als leer gemeldete Außenadresse v beim frühesten betreffenden Präfix. Dann werden nur notwendige Bedingungen geprüft. Bereits feststehende Nachbarn verbrauchen Labelplätze. Für jede bekannte Zeile k gibt die Paargleichung an, wie viele weitere gemeinsame Außennachbarn mit v noch gefordert sind. Die Prüfung verwirft Kandidatenteilmengen, die eine Labelobergrenze oder eine der bekannten Paarobergrenzen überschreiten oder die zwei Außenpunkte mit bereits zwei bekannten gemeinsamen Nachbarn zu Nachbarn von v machen würden. Sie verlangt dann für eine oder zwei bekannte Zeilen zugleich, dass ihr Bedarf gedeckt wird. Gibt es dafür keine Auswahl, ist die betreffende Zeile von v in jedem vollständigen Graphen unmöglich. Die oberen Schranken aller festgelegten Zeilen werden berücksichtigt, auch wenn nur zwei untere Bedarfe ausdrücklich verlangt werden.

| Früheste Tiefe mit leerer Domäne | Pfade | Davon durch diese Teilprüfung erklärt |
|---:|---:|---:|
| 5 | 1 | 1 |
| 6 | 7 | 0 |
| 7 | 73 | 4 |
| 8 | 112 | 0 |
| 9 | 7 | 0 |
| Gesamt | 200 | 5 |

Die fünf Befunde stammen aus beiden Saaten (2 und 3 Treffer). In allen fünf Fällen werden zwei untere Bedarfe gebraucht, wenn man dieses Prüfverfahren verwendet. Das Verfahren betrachtet nur die im Original zuerst gemeldete leere Adresse je Pfad. Für die übrigen 195 liefert es dort keine Entscheidung. Die fünf Treffer sind keine fünf neuen Adressabschlüsse und begründen keinen Prozentsatz ausgeschlossener Graphen.

## Entscheidung für den nächsten Schritt

Die vereinbarte Schwelle für eine Ausweitung auf die 97 Typen ist nicht erreicht. Vorrang hat wieder der Wurzeltransport. Die offene Frage lautet, ob in jedem hypothetischen asymmetrischen Kandidaten zwischen zwei verschiedenen Wurzeln eine einzige mit allen nötigen Inzidenzen gleichzeitig verträgliche Zuordnung erzwungen werden kann, die sich zum Automorphismus fortsetzt. Dass viele einzelne Paarzuordnungen lokal möglich sind, genügt dafür nicht.

Ein eng umrissener Nebenversuch am Typ 65 kann die bereits vorliegenden frühen leeren Domänen auf wiederkehrende, von konkreten Zeilen unabhängige Widerspruchsbedingungen untersuchen. Für eine Skalierungsentscheidung bleibt der Prüfstein ein erstmals vollständig und unabhängig zertifiziert geschlossener der 55 geometrisch zulässigen Zweige oder ein vollständig geprüfter Graph. Über die Rechenkosten aller 97 Formen liegt weiterhin keine Hochrechnung vor.

## Belege und Reproduktion

- `Conway99_Typ65_Adresspilot_Beilagen_2026-12-10.zip` ist Claudes Originalarchiv mit Bericht, Konfiguration, Läufen, Prüfergebnissen und allen 200 Rohpfaden. SHA-256 `1cdb58e83e8999fcc67ab76c01b6fbdb0bffea940d6ea4356cbb98d6171c60ee`. Alle 133 Einträge im internen Prüfsummenmanifest wurden erfolgreich nachgerechnet.
- Den zusätzlichen Vergleich führt `python3 pruefe_paarbedarf.py Conway99_Typ65_Adresspilot_Beilagen_2026-12-10.zip` aus. Python-Standardbibliothek, kein Solver erforderlich.
- [Geometrie und unabhängige Prüfung der 41.523 Klauseln](../typ65_kokliquenschnitte_20261209/BEFUND.md)
