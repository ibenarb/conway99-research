# Acht offene Zahlenprofile bei genau 21 BC6-Quellen

Haben alle 128 Selektoren an einer Wurzel mit j = Dᵣ − q(r) ≤ 20 höchstens sieben unabhängige Außenecken, so liegen mindestens 21 Selektoren vom Typ BC6 ⊔ K₃ vor. Für **genau 21** liefern Adas Prüfer und Chattys Prüfer nach vollständiger Enumeration **dieselben acht arithmetischen Paritätsprofile**. Jedes würde wenigstens ein Ziel bei Q = 38 mit drei Dreiecken benötigen, das auf drei verschiedenen Achsen drei BC6-Quellen bedient.

## Abgleich mit Adas Lieferung

Adas neuer Bericht beweist c ≥ 20. Bei c = 19 ließ ihr Vorfilter 589 Paritätsprofile zu. Die Dreieckskapazität mit Q ≥ 38 ließ 586 davon zu. Bei zwölf geforderten Kanten im gemeinsamen Kern blieben 26. Bei der bewiesenen Untergrenze von 15 Kernkanten blieb keines. Selbst im knappsten Profil fehlten vier Ankünfte. Der Nachlauf reproduziert die 751 Sternstreichungen und Adas drei Kapazitätszahlen. Ihr Quellarchiv hat SHA-256 `306e46da31373bd7e8005a86b951f4ab9ca16ceaa311637f9a397ff3f2b5546c`.

Für den neuen Abgleich wurden Adas Funktionen für Parametererzeugung, Paritätsprofile und Kapazitätsmaximierung unverändert auch auf c = 20 und 21 angewandt. Die Kapazitätsgrenze eines dreieckserhaltenden BC6-Wechsels folgt aus dem gemeinsamen 15-Punkte-Kern: Notwendig sind Q ≥ 38, ein Ziel der Klasse S und Q − 4t + 2 ≥ 15. Die beiden Prüffolgen verwenden teilweise dieselben mathematischen Vorstufen und verschiedene Implementierungen der Kapazitätsprüfung.

| c | Parameterzeilen nach Vorfilter | Adas Paritätsprofile vor dem Kapazitätstest | Adas Profile danach | Chattys Profile danach |
|---:|---:|---:|---:|---:|
| 19 | 105.654 | 589 | 0 | 0 |
| 20 | 119.661 | 6.869 | 0 | 0 |
| 21 | 134.780 | 40.510 | 8 | 8 |

Für c = 20 fehlen in Adas günstigstem Profil noch zwei mögliche Ankünfte. Bei c = 21 wurde nun bis zum letzten Profil gezählt. Chattys Vorstufe führt vor der Kapazitätsprüfung 55.050 Paritätsprofile. Die Vorfilter beider Verfahren prüfen zusätzliche notwendige Ungleichungen an unterschiedlichen Stellen. Nach dem Kapazitätstest stimmen sämtliche Felder der acht verbleibenden Profile überein. Das Profil enthält die grobe Parameterzeile und die beidseitigen Klassen-, Kosten- und Quellenzahlen. Die Kapazitäten werden daraus durch Optimierung über die erlaubten Kosten- und Dreiecksverteilungen berechnet. Die Ecke im Würfel und die physische Beschriftung der 21 Adressen jedes Selektors bleiben frei.

## Alle acht Profile brauchen eine Dreifachankunft bei (38,3)

Alle acht haben j = 20 und b = 35. Nach k verteilt sich ihre Zahl auf 1, 4, 1, 2 bei k = 61, 63, 64, 65. Auf die beiden Würfelparitäten entfallen die Quellenzahlen (19,2) einmal, (20,1) einmal und (21,0) sechsmal, in der Paritätsnormierung der Erzeuger.

Für **alle** zugelassenen Kosten- und Dreiecksverteilungen jedes dieser Profile wurde die maximal erreichbare Eingangskapazität je Gegenseite erneut ermittelt. Einziger variierter Parameter war die Kapazität eines S-Ziels mit (Q,t) = (38,3). Bei der bewiesenen Obergrenze drei überleben acht. Setzt man versuchsweise die Obergrenze zwei, überlebt keines. Die Fehlbeträge gegenüber den geforderten Quellen betragen einmal 5, viermal 7, einmal 2 und zweimal 1. Die Folge ist ein notwendiger lokaler Test für den gesamten Fall c = 21. Die Unmöglichkeit einer Dreifachankunft selbst ist offen. Ihr Beweis würde c ≥ 22 ergeben.

Zugleich müssen bei einer Dreifachankunft alle drei Zieldreiecke knotendisjunkt sein. Das erhaltene Dreieck ist in jeder Quelle eine isolierte Komponente. Ein weiteres Dreieck mit einer gemeinsamen Ecke hätte im 15er-Schnitt eine zusätzliche Kante zu dieser Komponente. Die drei Quellen und das Ziel umfassen zusammen 39 äußere Adressen. Auf ihren Überschneidungen müssen sie dieselben Kanten haben.

## Bedeutung für die asymmetrische Suche

Die acht Profile begrenzen eine einzelne Schicht der möglichen Gegenbeispiele zur 7+8-Abdeckung. Fälle mit mehr als 21 Quellen bleiben offen. Ein universeller BC6-Wechselsatz, der für jede zulässige Ausgangsbeschriftung auf mindestens einer Achse eine unabhängige Acht erzwingt, würde dank der nachgewiesenen Existenz einer geeigneten Wurzel die Abdeckung liefern. Auch ein globaler Widerspruch für alle Quellenzahlen ab 21 würde genügen. Für den Asymmetrieausschluss über diesen Weg müssten anschließend alle Realisierungen der zulässigen Außenformen ausgeschlossen oder zu einem nichttrivialen Automorphismus gezwungen werden. Bei freier Zeilenwahl wurde bisher keiner der 97 Außentypen vollständig verworfen. Für 91 Typen sind konkrete verbotene Belegungen belegt. Eine Laufzeitprognose für den Gesamtfall braucht eine vollständige Abdeckung und eine belastbare Aufwandsabschätzung für die freien Ergänzungen.

## Reproduktion

Alle Befehle im entpackten Paketverzeichnis mit Python ab Version 3.11 ausführen. Die Läufe benötigen nur die Standardbibliothek. `python -B vergleich.py 20` und `python -B vergleich.py 21` erzeugen Adas Bilanz mit den beigefügten Originalfunktionen. `python -B vergleich_chatty.py` enumeriert Chattys c=21-Paritätsprofile vollständig. `python -B vergleich_mengen.py` vergleicht die Datensätze feldweise und wiederholt den Test mit der hypothetischen Kapazität zwei. Eingaben und Sollausgaben liegen bei. Zum c=19-Nachlauf im Verzeichnis `basis_ada` dienen `python -B kern_kontrolle.py` und `python -B kapazitaet_exakt.py`.

[Chattys Kantenbilanz und früherer Grenzzeuge](https://github.com/ibenarb/conway99-research/blob/873707cf1e55c7f2e446e4274a841f7451b0227a/research/Asymmetrie_Geometrie_20261204/parallel_20261207/bc6_kantenbilanz_20261209/BEFUND.md)

[Drei-Zeilen-Verbote und Reichweite der 97 Außentypen](https://github.com/ibenarb/conway99-research/blob/e2feeeae44aab430290c90a68260f988b6b330fb/research/Asymmetrie_Geometrie_20261204/parallel_20261207/typ65_drei_zeilen_20261209/BEFUND.md)
