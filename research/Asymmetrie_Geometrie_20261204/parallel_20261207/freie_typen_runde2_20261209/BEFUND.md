# Typ 65 der wurzelgebundenen 15er-Kokliquen

**9. Dezember 2026 · Anschlussauftrag Chatty · Runde 2**

Für den frei beschrifteten Außentyp 65 sind mindestens **54.499.232 verschiedene, lokal zulässige Achtzeilenwahlen** als Teil eines Conway-99-Graphen ausgeschlossen. Die Zahl ist die genaue Vereinigungsgröße der geprüften Sechs- und Siebenzeilenfamilien in der unten definierten lokalen Grundmenge. Sie zählt Belegungen bei festen Koordinaten. Die Gesamtgröße der Grundmenge ist unbekannt. Von den 97 Außentypen sind weiterhin **0 vollständig ausgeschlossen**. Die Existenzfrage bleibt offen.

## Rahmen und lokale Grundmenge

Fixiere eine Wurzel eines hypothetischen stark regulären Graphen mit Parametern (99,14,1,2). Die 14 Nachbarn bilden sieben Partnerpaare, hier Achsen genannt. Die 84 Außenecken entsprechen genau den Paaren von Labels auf verschiedenen Achsen. Labels sind von 0 bis 13, Außenadressen von 0 bis 83 nummeriert. Die Außenadressen folgen der lexikographischen Ordnung der Labelpaare. Für Typ 65 sind die acht paarweise unverbundenen Marken 19, 21, 23, 37, 41, 43, 53 und 55. Die Rechnung setzt keine Symmetrie des unbekannten Graphen voraus.

Eine gezählte Wahl legt die zwölf Außennachbarn jeder Marke fest. Jede dieser acht Zeilen hat die vorgeschriebenen 14 Labelinzidenzen. Jedes Markenpaar hat, einschließlich seiner gemeinsamen Labels, genau zwei gemeinsame Nachbarn. In jeder der übrigen 76 Zeilen sind die Labelkapazitäten durch die bekannten Marken eingehalten. Jedes Paar dieser 76 Ecken hat zusammen höchstens zwei bereits bekannte gemeinsame Nachbarn aus Labels und Marken. Diese Bedingungen lassen sich aus den acht Zeilen allein prüfen. Die Existenz eines gemeinsamen symmetrischen Restblocks ist die zusätzliche Bedingung, an der die zertifizierten Familien scheitern.

## Von einzelnen Vorlagen zu freien Zeilen

Ausgangspunkt ist die zweite Vorlage in `alternative_masken.json`. Im Kontrollfall 14 tragen die Außenecken 57 = (5,11) und 83 = (11,13) das Label 11. Die vier Kanten von 13 und 53 nach jeweils 57 und 83 würden zwei weitere gemeinsame Nachbarn liefern. Mindestens eine dieser Kanten muss fehlen. Die erweiterte freie CNF enthält diese Viererklausel. Im Kontrollfall sind 13 und 53 Außenadressen, 11 bezeichnet ein Label.

Bei Typ 65 genügt bereits die gleichzeitige Anwesenheit von 49 angegebenen Kanten für einen Widerspruch. Eine zweite geprüfte Bedingung verwendet 66 Kanten und lässt die gesamte Markenzeile 43 frei. Die frühere ausgefallene *Restzeile* 43 in der 99er-Nummerierung ist eine andere Ecke, nämlich Außenadresse 28. Die beiden neuen Bedingungen stehen als DIMACS-Variablennummern mit zugehörigen Adresspaaren in `positive_basis.json` und `frei_43.json`. Die gemeinsame Basis hat 182.076 Variablen und 1.031.785 Klauseln. Ihre SHA-256 lautet `d40799801798910904419a0e1c3cf816c300e9a1721a8c4f5ad9019c645f6a84`.

Der stärkere strukturelle Befund benutzt als Annahme ausschließlich die genannten vollständigen Zeilen der Vorlage. Ihre zwölf positiven Außennachbarn legen durch den Grad alle übrigen Einträge fest.

| Festgelegte Zeilen | Frei gelassene Marken der Vorlage | Lokal zulässige Ergänzungen am ursprünglichen Zentrum |
|---|---|---:|
| Beliebige sieben der acht | Je eine der acht Marken | 10.444 in der Vereinigung |
| 19, 21, 37, 41, 53, 55 | 23 und 43 | 7.081.842 |
| 19, 23, 37, 41, 43, 53 | 21 und 55 | 6.538.099 |

Die zehn Widersprüche gelten in jedem vollständigen Graphen mit diesen sechs oder sieben Zeilen. Bei ihrer Herleitung wurde für die übrigen Zeilen weder ein Eintrag noch deren gegenseitige Unabhängigkeit vorgeschrieben. Jede Realisierung des Typs müsste deshalb in mindestens zwei Markenzeilen von jedem der vier symmetrisch gleichwertigen Vorlagenzentren abweichen. Für die beiden genannten Paare ist sogar die gesamte Ebene ausgeschlossen, in der nur die beiden betreffenden Zeilen variieren.

## Gleichungen und Zertifikate

Sei L(u) das Labelpaar einer Außenecke u. Für verschiedene Außenecken gilt die Identität

    A(u,v) + |L(u) ∩ L(v)| + Σ_w A(u,w) A(v,w) = 2.

Die Summe läuft über die Außenecken. Ein Label l verlangt in der Außennachbarschaft von u genau eine Inzidenz, wenn seine Achse in L(u) liegt, sonst genau zwei. Die Formel `restprojektion.py` setzt für jede freie Zeile alle diese Labelgleichungen und alle Paargleichungen mit festgelegten Zeilen ein. Für zwei freie Ecken u,v sei d die Anzahl der gemeinsamen Labels und feststehenden gemeinsamen Außennachbarn. Bei d > 2 ist der Fall sofort unmöglich. Bei d = 2 folgen A(u,v) = 0 und das Verbot jedes weiteren gemeinsamen Nachbarn. Bei d = 1 verbietet die Gleichung ein Dreieck u,v,w mit einer weiteren freien Ecke w. Diese notwendigen Bedingungen reichen für alle acht Siebenzeilenfälle.

Für die Sechszeilenfälle ergänzt `mischprojektion.py` die exakten Paargleichungen für jedes freie Paar, das wenigstens eine der vier Fokuszeilen trifft. Deren Wahl legt keine Kantenwerte fest. UND-Hilfsvariablen stehen für Produkte zweier benachbarter Matrixeinträge. Die Fokuszeilen sind 23,43,28,42 für den ersten und 21,55,28,42 für den zweiten Fall. Die Formeln haben 84.354 Variablen / 596.012 Klauseln bzw. 84.508 Variablen / 596.140 Klauseln. Die genauen CNF- und Beweishashes aller zwölf Fälle stehen in `zertifikate.json` und `belege7/*.json`. Für jede CNF liegt ein komprimierter DRAT-Beweis bei.

## Zählung und Überlappungen

Die Einzeilenzahlen bei Freigabe von 19,21,23,37,41,43,53,55 sind der Reihe nach 1.052, 1.234, 1.483, 1.226, 1.244, 1.424, 1.350 und 1.438. Am Zentrum schneiden sich zwei dieser Familien nur in der ursprünglichen Wahl. Für die beiden Zweizeilenfälle wurde sowohl in Python über Bitmengen als auch unabhängig in C++ über direkt gepaarte Zeilen gezählt. Vor dem Test ihrer gegenseitigen Verträglichkeit sind die Kandidatenzahlen 5.280 × 5.194 und 4.620 × 5.147. Die zertifizierten Ebenen schneiden sich nur im Zentrum. Vier zusätzliche Einzeilenfamilien (19,37,41,53) liegen bis auf das Zentrum außerhalb beider Ebenen. Damit ergeben sich

    7.081.842 + 6.538.099 + 1.052 + 1.226 + 1.244 + 1.350 − 5 = 13.624.808.

Alle sieben Achsen kommen unter den ungeraden Endlabels des Typs vor. Daher kann eine Umbenennung, die den ganzen Typ erhält, keine Achse umklappen. Genau vier der 7! Achsenpermutationen erhalten die acht Marken. Ihre Vorlagenzentren haben paarweise Zeilenabstand acht. Die vier Gebiete mit Zeilenabstand höchstens zwei sind folglich disjunkt. Das ergibt 4 × 13.624.808 = **54.499.232**.

Als Gegenprüfung platziert `deckung.py` auch jedes Sechs- oder Siebenzeilenmuster einzeln auf die Zielmarken, einschließlich beider Orientierungen jeder unbenutzten Achse. Dabei entstehen 104 verschiedene Bedingungen. 40 bestehen die Teilprüfungen. Einschluss–Ausschluss über alle verträglichen Überschneidungen ergibt ebenfalls 54.499.232. Die beiden zusätzlichen 49- und 66-Kantensperren sind in dieser Zahl nicht mitgezählt. Ersetzt man bei sieben festen Zeilen die achte Marke durch eine andere zulässige ungerade Adresse, ergeben sich in der ursprünglichen Beschriftung 20 Platzierungen in den neun Typen 33,34,51,56,59,60,65,94,97 mit zusammen 23.563 verschiedenen lokal zulässigen Wahlen. Darin ist Typ 65 bereits enthalten. Einzelwerte stehen in `uebertrag.csv`.

## Geprüfter Restzweig

Es bleibt der ausdrücklich beschriebene Teilfall A(19,45) = A(18,53) = A(37,47) = 0. Jede der 104 transportierten Zeilenbedingungen und jede der acht unter dem Typstabilisator transportierten Kantensperren verlangt mindestens eine dieser drei Kanten. Dieser Teilfall liegt daher vollständig außerhalb der 112 hier geprüften Bedingungen. In `restzeuge76.json` steht eine konkrete Achtzeilenwahl in diesem Zweig. Für jede der 76 offenen Zeilen gibt es eine beigefügte individuelle Ergänzung, die den Grad, alle Labelinzidenzen und alle Paargleichungen mit den acht Marken erfüllt. Die 76 Lösungen sind einzeln gewählt. Ob es eine gemeinsame symmetrische Ergänzung gibt, bleibt offen.

Ein Suchversuch auf der erweiterten freien CNF mit genau diesen drei negativen Einheiten blieb nach 25.000 Entscheidungen offen (`drei_null.json`). Die unbeschränkten älteren Basistests auf Typ 14 und 65 laufen separat. Beide hatten am 9. Dezember um 15:08 Uhr MEZ noch kein Endergebnis. Die Identitäten ihrer Eingaben stehen in `ergaenze_freie_form.py`.

## Prüfen

Das entpackte Paket benötigt Python ab 3.11. Für Windows x64 liegt der benutzte DRAT-Prüfer bei. Aus dem entpackten Verzeichnis führt `python -B nachpruefen.py` die vollständige Rückprüfung aus. Unter Linux kann derselbe Aufruf mit einem installierten `drat-trim` oder mit der Option `--checker /pfad/zum/drat-trim` ausgeführt werden. Der Prüfer kontrolliert das Dateimanifest, rekonstruiert alle zwölf Formeln, prüft die Beweise gegen deren genaue CNF und rechnet die Restbelegung und die Vereinigungsgröße nach. Der unabhängige C++17-Zähler steht in `nachzaehlen.cpp`. Er nimmt `sieben_eingabe.txt` und für die Zweizeilenfälle zusätzlich die beiden freigelassenen Marken als Argumente.
