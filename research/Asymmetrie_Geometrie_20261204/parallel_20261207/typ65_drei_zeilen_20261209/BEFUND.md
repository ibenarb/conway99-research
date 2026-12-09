# Typ 65 · Drei unverträgliche Außennachbarschaften

**Zwischenrunde vom 9. Dezember 2026.** Die vorgegebene Achtzeilenwahl W hat keine gemeinsame symmetrische Ergänzung. Zwei zertifizierte Verbote mit Zentren 19, 37 und 55 schließen im zuvor offenen Typ-65-Zweig Z mindestens **126.030.341 weitere lokal zulässige Achtzeilenwahlen** aus. Unter Umbenennung gibt es für **91 der 97 Außentypen** eine explizite lokal zulässige Achtzeilenwahl, die eines dieser Verbote verletzt. Weiterhin ist **kein ganzer Außentyp** ausgeschlossen.

## Ein konkreter Symmetriewiderspruch

Die 84 Außenecken entsprechen lexikographisch nummerierten Paaren von Labels aus verschiedenen Partnerpaaren (Labels 0 bis 13, Außenecken 0 bis 83). Die 76 offenen Ecken sind die übrigen Außenecken nach Festlegung der acht Markenzeilen. Für die Kopplung erhält jedes ihrer 2.850 ungeordneten Paare genau eine Binärvariable. Jede offene Zeile erfüllt die 14 Labelgleichungen und alle acht Paargleichungen mit den Marken. Der Grad folgt aus der Summe der Labelgleichungen. Es gibt 1.672 solche Gleichungen.

Für W reichen diese linearen Bedingungen zum Ausschluss. Eine vollständige Enumeration der einzelnen Zeilendomänen liefert genau drei Paare mit entgegengesetzt erzwungenem Bit. Die Anzahlen gelten bei den genannten linearen Bedingungen vor der Kopplung.

| Paar (u,v) | mögliche Zeilen u | jedes u verlangt A(u,v) | mögliche Zeilen v | jedes v verlangt A(v,u) |
|---|---:|---:|---:|---:|
| 7, 12 | 60 | 0 | 2 | 1 |
| 15, 45 | 1 | 0 | 1 | 1 |
| 47, 83 | 1 | 1 | 2 | 0 |

Insbesondere gibt es für 15 und 45 jeweils nur eine Zeile. Deren Aussagen über die gemeinsame Kante sind unvereinbar. Dies gilt für sämtliche möglichen Ergänzungen von W. Die ältere Zahl 616 zählte lediglich Asymmetrien in einer einzelnen willkürlichen Auswahl von 76 Zeugen. Als unabhängige Kontrolle wurde die gekoppelte CNF mit 2.850 Variablen und 237.154 Klauseln als UNSAT nachgewiesen und ihr Beweis gegen die rekonstruierte CNF geprüft.

## Die beiden Verbote

Schon die drei nachstehenden Außennachbarschaften können in keinem vollständigen Graphen mit dem gegebenen Wurzelrahmen gemeinsam auftreten. Das gilt bei beiden angegebenen Varianten für Zeile 37. Sie unterscheiden sich durch den Austausch zweier Außennachbarn.

| Zeile | Zwölf äußere Nachbarn |
|---|---|
| 19 | 2, 15, 26, 33, 34, 40, 54, 64, 69, 70, 77, 81 |
| 55 | 1, 9, 15, 22, 27, 31, 36, 47, 62, 71, 75, 80 |
| 37, Variante A | 7, 9, 18, 22, 26, 35, 45, 46, 58, 76, 81, 83 |
| 37, Variante B | 7, 9, 18, 22, 26, 35, 46, 48, 58, 67, 81, 83 |

Die fünf weiteren Markenzeilen sind in diesen Beweisen frei. Die Formeln setzen auch deren gegenseitige Unabhängigkeit und die drei Nullen von Z nicht voraus. Schreibe L(u) für das Labelpaar einer Außenecke. Für ein Paar verschiedener Außenecken gilt

    A(u,v) + |L(u) ∩ L(v)| + Σ_w A(u,w) A(v,w) = 2.

Die Summe läuft über die 84 Außenecken. Für jede freie Zeile setzen wir ihre 14 Labelgleichungen und diese Identität gegen jede der drei festgelegten Zeilen ein. Bei anderen Paaren verwenden wir die Obergrenze für die Zahl bereits bekannter gemeinsamer Nachbarn. Für die Paare, die eine der Zeilen 7, 12, 15, 45, 47, 83, 21, 41 oder 43 treffen, ergänzen wir die exakte Identität. Die Wahl dieser neun Zeilen fixiert keinen Eintrag. Beide notwendigen Systeme liefern unabhängig geprüfte DRAT-Widersprüche.

Für Variante A genügen **22 positive Kantenangaben** aus `positiv.json`. Neun Angaben bestimmen die vollständige Zeile 19. Danach bestimmen sieben die Zeile 37 und sechs die Zeile 55. Eine zweite Bedingung umfasst **25 positive Kantenangaben** aus `zwei_varianten.json`. Je neun bestimmen nacheinander die Zeilen 19 und 55. Für Zeile 37 lassen sieben weitere Angaben genau die zwei oben tabellierten Varianten. Beide sind ausgeschlossen. Die beiden Achtzeilenbeispiele `restzeuge76.json` und `zentrum_B.json` belegen, dass beide Fälle die lokalen Achtzeilentests bestehen. Eine Minimalitätsaussage über 22 oder 25 wird nicht benötigt.

Der unabhängige Rekonstruktionstest betrachtet eine Außennachbarschaft als einfachen Graphen auf den 14 Labels. Jede gewählte Außenecke entspricht einer Kante dieses Graphen. Von jedem Label ist der vorgeschriebene Grad bekannt. Der Prüfer zieht die positiven Vorgaben ab, schließt am jeweils kleinsten offenen Label alle verbleibenden Kanten in jeder möglichen Weise und prüft die gemeinsamen Nachbarn mit den schon rekonstruierten Zeilen. Zwei Zielecken, die schon zwei gemeinsame Nachbarn haben, können nicht zusätzlich diese Zeile als Nachbarn erhalten. Die vollständigen Ergebnislisten dieser Rekonstruktion sind die eine bzw. die beiden zertifizierten Konfigurationen.

## Exakte Teilzählung in Typ 65

Für Z gelten A(19,45) = A(18,53) = A(37,47) = 0. Jede der 112 Sperren der vorherigen Runde verlangt wenigstens eine dieser Kanten. Für jede neue Variante halten wir die Zeilen 19, 37 und 55 fest, wählen ein lokal zulässiges Zentrum und zählen alle lokal zulässigen Wahlen in Z, bei denen höchstens zwei der fünf übrigen Zeilen vom jeweiligen Zentrum abweichen. Lokal geprüft werden die zwölf Außennachbarn und 14 Labelinzidenzen jeder Marke, die Unabhängigkeit und exakten gemeinsamen Nachbarn der Marken, die Labelkapazitäten der offenen Zeilen und die Obergrenze von zwei bekannten gemeinsamen Nachbarn für jedes offene Paar.

| Disjunkte Teilmenge | Anzahl beschrifteter Achtzeilenwahlen |
|---|---:|
| In Z um das Zentrum mit Variante A | 61.561.476 |
| In Z um das Zentrum mit Variante B | 64.468.865 |
| Summe neu in Z | **126.030.341** |
| Bereits separat belegte Familien außerhalb Z | 54.499.232 |
| Summe dieser Familien im Typ 65 | **180.529.573** |

Die beiden neuen Familien sind an Zeile 37 unterscheidbar. Für das Zentrum mit seinen fünf variablen Zeilen zählt man zunächst die unveränderte Wahl und alle Wahlen mit genau einer geänderten Zeile. Für jedes der zehn Paare (i,j) addiert man p(i,j) − n(i) − n(j) + 1, wobei p alle zulässigen Paare und n jeweils alle zulässigen Einzelvarianten einschließlich der Ausgangszeile zählt. Bitmengenrechnung in Python und direkte Paarung in C++ liefern für sämtliche zwanzig Paarfelder identische Ergebnisse. Die Zahlen in der Tabelle sind Untergrenzen für den gesamten zertifizierten Ausschluss. Eine Gesamtgröße des Typ-65-Raums ist unbekannt.

## Übertragung auf die 97 Typen

Die drei Zentren benutzen fünf der sieben Labelachsen. Wir erlauben jede Achsenpermutation sowie die Orientierung jeder bei den Zentren unbenutzten Achse. Fünf weitere ungerade Marken müssen von den drei feststehenden Zeilen unabhängig sein. Für jede hierbei erreichbare kanonische Achterform wurde auch eine vollständige Achtzeilenwahl konstruiert und direkt an allen lokalen Bedingungen geprüft. Eine zweite Enumeration geht in Gegenrichtung von den 97 Katalogmasken aus.

| Drei festgelegte Zeilen | Erreichte Außenformen mit lokalem Achtzeilenbeleg |
|---|---:|
| Variante A | 88 |
| Variante B | 83 |
| Beide Varianten möglich | 80 |
| Mindestens eine der beiden Varianten | **91** |

Die sechs übrigen Katalognummern sind **1, 9, 37, 67, 82 und 93**. Diese Angabe bezieht sich auf die Einbettung aller drei Zentren als Marken. In jedem der 91 erreichten Typen ist ein konkreter Teil seiner möglichen Belegungen ausgeschlossen. Die Anzahlen der Typen und der beschrifteten Typ-65-Belegungen haben verschiedene Bezugsgrößen.

## Rest und separate Basistests

Auch die erweiterte freie Formel auf ganz Z, mit den exakten zusätzlichen Paargleichungen an 15, 45, 47 und 83, blieb nach 100.000 PicoSAT-Entscheidungen offen. Ein expliziter komplementärer Zweig verlangt zusätzlich zu den drei Nullen von Z das Fehlen folgender elf Kanten:

    (55,67) (23,83) (41,83) (15,55) (35,53) (37,71)
    (19,77) (41,69) (23,79) (13,21) (13,23)

Mindestens eine der vierzehn Nullvorgaben trifft jede der 2.048 hier transportierten positiven Kantenbedingungen in Typ 65. In diesem Teilzweig sind bereits **7.029 lokal zulässige Wahlen** in einer expliziten Umgebung mit höchstens einer geänderten Zeile gezählt. Für das Zentrum `rest_neu.json` bestehen alle 76 Einzeldomänen, die symmetrische Kopplung scheitert mit einem vierten geprüften Beweis. Dieser einzelne Ausschluss ist in der obigen Summe von 180.529.573 nicht mitgezählt. Die freie Formel des Vierzehn-Nullen-Zweigs blieb bei 100.000 Entscheidungen offen. Ein neuer positiver Gesamtzeuge oder ein Ausschluss von ganz Z liegt nicht vor.

Die unbeschränkten älteren Basistests für Typ 14 und 65 liefen am 9. Dezember um 17:23 Uhr MEZ weiter. Ihre Eingabe-SHA-256 sind `b0e0f3e723e7349ef493c0045a2c3e649ef29f2c4690607a60de828a599f9b92` und `50dbf2b2d14178d30f58d15ea7519c480069ee3fa899699ba0a51f4d2bf1d616`.

## Reproduktion

Nach dem Entpacken führt `python -B nachpruefen.py` mit Python ab 3.11 die vollständige Rückprüfung durch. Windows x64 kann den mitgelieferten DRAT-Prüfer verwenden. Unter Linux wird ein verfügbares `drat-trim` verwendet. Mit `--checker` kann der Pfad angegeben werden. Für die zusätzliche unabhängige C++-Nachzählung unter Windows dient `python -B nachpruefen.py --direkt direkt.exe`. Der C++17-Quelltext liegt bei. Die Fall-JSONs W_linear, drei_sterne, alternative_37 und rest_linear geben für sämtliche Zertifikate die exakten CNF- und DRAT-Prüfsummen an. Z4.json und Zrest.json dokumentieren Eingaben und Budget der beiden offenen Rechnungen.
