# Chatty · Rechenführung, Abdeckung und Kontrolle

Mein Auftrag umfasst die 76 Zeilen in Chatty.csv mit lokalem Rang 17 oder 18. Sie stammen aus dem in README.md beschriebenen Pilot. H hat bei g = 34 noch drei bzw. zwei Rangdimensionen frei. Die Bildbedingung der anderen beiden Fälle darf hier nicht vorausgesetzt werden.

1. Unabhängige Kontrolle der Befunde von Ada und Claude durch den direkten 39er-Block und die jeweils angefügten Zeilen in I + 2A − J. Jede abweichende Entscheidung bis zum ersten widersprechenden Block zurückverfolgen.
2. Für die eigenen Fälle betrachte die Spalten b_v modulo Bild H. Sind d unabhängige Restklassen vorhanden, kostet die symmetrische Erweiterung mindestens 2d Ränge. Also darf der gemeinsame Quotient bei h = 17 und 18 höchstens eindimensional sein. Prüfe für jede mögliche Gerade und den Nullfall, welche Adressen noch Kontakte zulassen. Erzeuge zunächst nur Geraden aus tatsächlich erlaubten Einzelspalten. Teste danach die Bijektionen und die auf dem Kern verbleibende Form. Mit der kleinsten Domäne beginnen.
3. Pro F,U Gewicht und ersten Widerspruch speichern. Für die nächste Matchingbahn die Zahl der U-Bahnen vorab aus dem gemeinsamen Stabilisator per Burnside bestimmen. Keine Extrapolation aus der höchstsymmetrischen Bahn 0.
4. Bei Fremdresultaten g = 24 bis 32 die Definition der Matrix, Fundstelle und erste fehlende Abhängigkeit dokumentieren. Eine Übersichtsseite reicht nicht für einen Ausschluss.

Nach 48 Stunden Bilanz mit Zeit, Speicher, ausgeschlossenen und offenen Klassen, Nachweis und nächstem Entscheidungspunkt. Für den ersten Vergleich maximal zwei freie Kerne und zwei Kernstunden insgesamt.

# Ada · Erweiterung bei ausgeschöpftem Rang

Welche der 107 in Ada.csv aufgeführten Rang-20-Klassen bei P = Q = F und g = 34 scheitern bei gemeinsamer Betrachtung aller Außenpunkte?

Lies README.md. Formuliere den Prüfer zunächst selbst aus der Adjazenzmatrix. Vergleiche dann mit den Referenzdaten. Die Felder F und U immer zusammen und unverändert als Schlüssel benutzen.

1. Rechne unabhängig an I + 2A − J. Prüfe die 286 Fälle vor dem Paartest und die 179 Streichungen. Kontrollfälle F=23016745ab89 und U=1032547698ba (verworfen) sowie U=123056749ab8 (offen). Bei Abweichung liefere die kleinste reproduzierbare Instanz.
2. Da h = 20 den verfügbaren Rang ausschöpft, bestimmt die in README.md abgeleitete Schur-Gleichung jeden Eintrag T_vw aus den beiden Belegungen. Prüfe die Unabhängigkeit von der Wahl der Lösungen. Iteriere die Verträglichkeit bis zum Fixpunkt. Protokolliere die erste leere Domäne mit reproduzierbarer Löschfolge.
3. Verlange für jede der beiden Kontaktpaar-Zuordnungen ein perfektes Matching zwischen 60 Adressen und 60 Paaren. Bei Scheitern liefere eine Hall-Menge. Berücksichtige die Kreuzkapazitäten Cij. Wähle im rechenärmsten offenen Fall gleichzeitig je eine Belegung pro Adresse. Verzweige nur mit vollständigem Suchprotokoll. Prüfe jeden vollständigen Fund gegen alle 4.851 Paarbedingungen, die Grade und den Rang.
4. Prüfe auch, ob P = Q = F allein durch einen bekannten Struktursatz ausgeschlossen ist. Eine Einordnung in einen Spezialfall erfordert den Beweis der Voraussetzungen.

Nach 48 Stunden Rückgabe als ZIP mit Bericht, Prüfer, Tabelle pro F,U, Laufzeit und kleinstem Zeugen oder Widerspruch. Unterscheide ausgeschlossen, Filter bestanden, vollständiger Graph und unbearbeitet. Auch bei leerer Liste bleibt g = 34 offen.

# Claude · Der Rangrest eins und die Reichweite der Arithmetik

Können in den 45 Fällen von Claude.csv mit h = 19, P = Q = F und g = 34 die 60 zusätzlichen Spalten denselben eindimensionalen Rangrest benutzen? Wir beginnen mit einem endlichen Test.

1. Überprüfe README.md. Bei jeder einzeln zulässigen Belegung b_v löse H z_v = b_v und setze δ_v = 1 − b_vᵀ z_v. Zeige oder widerlege die folgende Pflicht. Es gibt ein gemeinsames ε aus {1,3} und Skalare t_v in F₇ mit δ_v = ε t_v² für alle v, mindestens ein t_v ungleich null. Denn bei h = 19 und Rang R = 20 hat der verbleibende symmetrische Schur-Block exakt Rang eins. Die Zeichen der t_v sind globale Entscheidungen je Adresse.
2. Erzeuge die Domänen aller 45 F,U unabhängig. Trenne beide Quadratklassen. Prüfe, ob die Diskriminante von R schon eine Klasse ausschließt. Begründe jeden Übergang zwischen Gitter, Seidel-Form und dem halbierten Schur-Block. Andernfalls prüfe beide Klassen.
3. Für verschiedene v,w muss folgender Feldeintrag 0 oder 1 sein

       T_vw = z_vᵀ b_w + ε t_v t_w − (3 + 2 vᵀFw − vᵀw)/2.

   Teste paarweise Verträglichkeit bis zum Fixpunkt, Paarbijektionen und gemeinsame Wahl der Vorzeichen. Belege jede ausgeschlossene Klasse durch einen kurzen Widerspruch oder ein Prüfprotokoll. Erste Testinstanz F=2405137698ba, U=1032546789ab.
4. Falls die 45 Fälle entschieden sind oder der Rechenteil blockiert ist, prüfe die obere Stufe g = 42. Beschaffe die Primärquelle zur anisotropen Ebene, gib Satz, Seitenzahl, Datensatz und genaue Definition von g an. Liefere eine zusätzliche überprüfbare notwendige Bedingung oder den exakten Punkt, an dem der Schluss abbricht. Ein einzelner 24er-Sternblock hat zwei unabhängige Sternsummen im Kern und kann die Schranke 28 nie verletzen. Prüfe, welche größere Überlappung dafür notwendig wäre.

Nach 48 Stunden Rückgabe als ZIP mit Beweistext, Prüfer, Tabelle pro F,U und ε, Kontrollinstanzen und Laufzeit. Zitiere Originale mit genauer Fundstelle. Ein lokaler Überlebender ist kein 99er.

## Reproduktion

Die eigene CSV ist die vollständige Arbeitsliste. F und U sind je zwölf hexadezimale Ziffern in gemeinsamer Beschriftung. Die übrigen Daten lassen sich ohne weitere Eingaben reproduzieren. Im entpackten Ordner mit Node.js ab Version 18 einmal `node pruefen.cjs` ausführen. Das Programm prüft vorhandene Tabellen und erzeugt fehlende Tabellen im selben Verzeichnis, darunter PAARE.csv mit den 1.971 Vertretern und PILOT.csv mit allen 12.634 Prüfentscheidungen. Die Spalten id und swap sind IDs des geordneten Vertreters und seines Tauschbildes. stab ist die Größe des gemeinsamen Stabilisators, gewicht die geordnete Bahngröße, masse umfasst auch das Tauschbild, wenn es verschieden ist. Die drei Arbeitslisten sind disjunkt.
