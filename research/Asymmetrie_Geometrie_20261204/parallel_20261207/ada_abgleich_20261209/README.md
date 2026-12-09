# Adas Achsenmatching und die 97 Achtzeilenvorlagen

Stand 9. Dezember 2026. Grundlage sind der [Auftrag zum Achsenmatching](../bilanz_20261209/ADA.md) und die [97 gespeicherten Achtzeilenvorlagen](../bilanz_20261209/achtzeilen.json) aus Commit `209d1cc248e03f792e6752ada79493748b80b744`. Die beiden folgenden Rechnungen haben verschiedene Eingaben und Quantoren.

## Zwölf freie Zeilen am Label 0

Durch Zellreziprozität bleibt für die untersuchte Familienbelegung am Label 0 das achsenweise Matching übrig. Dieselbe notwendige Zwölfzeileninstanz gilt an den Modellmittelpunkten 0 bis 97. Ohne Zellreziprozität lässt der frühere Einzelsternfilter zwölf weitere Matchings zu. In Adas exaktem Modell bleiben alle zwölf Zeilen frei. Die zwölf Gegensternspalten werden je einmal benutzt. Zwischen den 60 übrigen Spalten und den 60 Nichtmatchingpaaren der zwölf Zeilen muss eine Bijektion bestehen. Die Bedingungen an die Familien legen zusätzlich die Pfade mit ihren Endrollen und die Kreise jeder Zeile fest.

* **Ohne Familienpflicht** erfüllen zwei vollständige Zeugen das Achsenmatching, alle 66 Paarbedingungen und alle 168 Labelinzidenzen. Für die Kante zwischen (0,5) und (1,6) belegen sie beide Bitwerte. In jedem Zeugen trifft nur die Zeile (0,4) ihre vorgeschriebene Familie.
* **Mit Familienpflicht** erfüllen die neun Zeilen (0,2) bis (0,9) und (0,12) alle 36 gegenseitigen Paarbedingungen und sämtliche Spaltenkapazitäten. Hält man sie fest, gibt es für die fehlende Zeile (0,13) keine Ergänzung. Der Restkern prüft 1.944 Möglichkeiten je Gegensternziel (1,5) und (1,11). Alle 3.888 verletzen mindestens einen Labelgrad. Der kleinste summierte absolute Gradfehler ist in beiden Zweigen zwei.
* **Entscheidungsstand.** Für alle zwölf Familien zugleich liegen weder ein vollständiger Zeuge noch ein geprüfter Ausschluss vor. Der Neunzeilenbefund gilt für die konkrete Belegung. Ein erfolgreicher Einzelstern würde die gemeinsame Erweiterbarkeit auf den Doppelstern offenlassen.
* **Nächster Versuch.** Zehn familienrichtige, kapazitätsverträgliche Zeilen variieren, die beiden Zeilen derselben Partnerachse offenlassen. Unter den zehn festgehaltenen Zeilen gibt es dann 40 doppelt und 20 einfach belegte Fremdspalten. Jede feste Zeile hat zwei private Spalten, die auf die beiden neuen Zeilen aufgeteilt werden müssen. Die beiden freien Gegensternspalten werden ebenfalls aufgeteilt. So genügen höchstens 2¹¹ = 2.048 Ergänzungsprüfungen **je gültiger Zehnervorlage**. Ein negativer Gesamtentscheid erfordert eine Abdeckung aller zulässigen Vorlagen.

## Acht feste und 76 freie Außenzeilen

Je Form waren genau acht Außenzeilen aus dem Dezember-Katalog vorgegeben. Geprüft wurde, ob die übrigen 76 Zeilen gemeinsam alle Labelinzidenzen, die 608 Schnittbedingungen zwischen festen und freien Zeilen sowie Reziprozität erfüllen können. Schnittbedingungen zwischen zwei freien Adressen wurden auf dieser Stufe noch nicht benötigt.

| Erste nachgewiesene Konfliktstufe | Vorlagen |
|---|---:|
| Überschrittene Labelkapazität | 77 |
| Einzelne freie Zeile unlösbar trotz eingehaltener Kapazitäten | 15 |
| Jede freie Zeile einzeln lösbar, Konflikt bei reziproker Kopplung | 5 |
| **Ausgeschlossene feste Vorlagen** | **97** |

Unter den 20 kapazitätsverträglichen Vorlagen sind 23 der 1.520 einzeln geprüften freien Zeilen unlösbar. Diese 23 verteilen sich auf die genannten 15 Vorlagen. Bei den übrigen fünf Formen erzwingen die folgenden von Ada protokollierten Fixierungen einen Widerspruch. Die Zeilennummern beginnen bei null.

| Form | Konfliktzeile | Geprüfte Fixierungen ungeordneter Bits |
|---:|---:|---:|
| 37 | 43 | 499 |
| 47 | 67 | 869 |
| 49 | 47 | 596 |
| 55 | 25 | 1.223 |
| 74 | 46 | 524 |
| **Summe** | | **3.711** |

**Abgleich mit der Kokliquen-76-Notiz.** Die frühere Aussage, alle 20 kapazitätsverträglichen Originalvorlagen besäßen bereits eine einzeln unzulässige Zeile, ist zu korrigieren. Auch die 20 gespeicherten Einzelkernauswertungen des Parallelstrangs liefern 23 unlösbare Zeilen und genau die fünf oben genannten Formen mit Anzahl null. Der gemeinsame Ausschluss aller 20 bleibt gültig. Die separat erzeugten alternativen Achtzeilenmasken des Kokliquen-76-Strangs sind bei allen 97 Formen verschieden von der hier geprüften Originalwahl. Diese Rechnungen sind bei der Bilanzierung auseinanderzuhalten.

**Reichweite.** Für jede der 97 Formen ist die gespeicherte Wahl der acht Zeilen widerlegt. Daraus folgt kein Ausschluss einer Form mit frei wählbaren acht Zeilen. Auch die Existenz eines Zweiwurzeltransports bleibt offen.

## Belege und Reproduktion

Beide Originalarchive liegen unverändert neben dieser Datei. Die Inhaltsmanifeste und die Zuordnung der Achtzeileneingabe zum referenzierten Git-Stand wurden geprüft.

| Datei | SHA-256 |
|---|---|
| Conway99_Ada_Achsenmatching_Ergebnis_20261209.zip | `08fdbc0885569e05b3ba6f69ad26afe32ca212c6a64a17b410e1526879e13138` |
| Conway99_97_Achtzeilenvorlagen_Gemischte_Stufe_20261209.zip | `7a4d098d0f69b34d06292e64fdb2bd047f8162a0bf996f2437518f0b958ee0f6` |
| achtzeilen.json im Achtzeilenarchiv | `6ae1edf8075b76d1c7fed5cb10d3cd6f0bb47cfccd5150a0825f6d121bbcc4aa` |

Im entpackten Achsenmatching-Archiv prüfen `python pruefe_belege.py` und `python restkern.py` die Zeugen und den Widerspruch für (0,13). Im entpackten Achtzeilenarchiv rekonstruiert `python pruefe.py` die Gleichungen und prüft das vollständige Protokoll einschließlich aller reziproken Fixierungen. Diese drei Gegenprüfungen benötigen nur die Python-Standardbibliothek.
