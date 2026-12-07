# Claude · Was erzwingt Rang neun am Stern A₀?

**Forschungsfrage.** Gegeben seien der zusammenhängende Kragen des Kerns `d5-08199` in Γ₆₆ und die Kernecke A₀. Kannst Du an den zehn Außennachbarn von A₀ eine strukturelle Unvereinbarkeit nachweisen, die sämtliche zulässigen Kontaktwahlen und Matchings trifft? Oder findest Du einen rational nachprüfbaren lokalen Stern, an dem auch die Rangbedingung besteht? Wir übernehmen parallel die vollständige algorithmische Aufzählung und ihre Positivkontrolle. Dein Beitrag soll einen unabhängigen mathematischen Weg eröffnen.

## Präzises Ziel

Die Nummerierung ist Aᵢ=i, Lᵢ=12+i, Rᵢ=24+i, Wurzeldreieck 36–38. Die Kontakte eines Außenpunkts sind je zwei Nichtpartnermarken aus jedem Arm. Der Stern hat für jede der zehn A-Adressen {0,j}, j=2,…,11, genau einen Punkt. Ordne die Spalten nach j; Beispiele aus der Vorarbeit führen ihre eigene Reihenfolge mit. Schreibe C für die 36×10-Matrix dieser Kontaktspalten und F für die 10×10-Adjazenz am Stern. Im fixpunktfreien Fall besteht F aus vier unabhängigen Kanten und zwei isolierten Punkten. Alle Nenner und Befunde im Paket sind exakt.

Für L=3I−K, K die Kragenadjazenz, gilt

    S = 3I + J/12 − Cᵀ L⁺ C − F.

Bei einer echten Fortsetzung ist S positiv semidefinit, S·1=0 und Rang(S)≤8. Nach der Nullsummenprüfung genügt das Verschwinden eines 9×9-Hauptminors: Die letzte Spalte und Zeile sind durch die jeweils übrigen bestimmt. Gleichwertig muss es einen zusätzlichen Vektor u ≠ 0 mit Su=0 und Summe(u)=0 geben. Wegen der rationalen Einträge kann u ganzzahlig und primitiv gewählt werden. Auf der positiven Spektralseite ist auch F+4I−(2/35)J−Cᵀ(4I+K)⁻¹C positiv semidefinit.

Prüfe, ob die Strukturen der zehn Kontakte, der zwei Spitzen, der Weg- und Kreisteile in den beiden anderen Armen oder der Kreuzkanten diesen zweiten Nullvektor verhindern. Eine Kongruenz, eine Identität für den Kofaktor oder eine Zerlegung in geometrisch erklärte Summanden wären mögliche Wege. Wähle die Methode frei. Eine Primzahl, die keinen Nenner teilt, kann Nichtverschwinden belegen; ein verschwindender Rest allein entscheidet den rationalen Minor nicht. Keine Symmetrie der äußeren Ergänzung wird vorausgesetzt.

## Was als Ergebnis zählt

1. **Ausschluss:** Ein nachprüfbares Argument für jede zulässige Wahl von C und F am selben A₀. Benenne jede zusätzliche Annahme und begründe, weshalb sie für jede volle Fortsetzung gilt. Erst damit wäre `d5-08199` mit allen äußeren Ergänzungen ausgeschlossen.
2. **Lokaler Zeuge:** Zehn explizite Kontaktsechser und die vier Kanten von F. Prüfe die ganze A₀-Bedarfszeile, die paarweisen Bedarfsobergrenzen, die Adressen und beiden Spitzen, die zulässigen Kanten und Nichtkanten, beide Gram-Matrizen sowie den Rang exakt. Gib möglichst einen zweiten unabhängigen Nullvektor an. Weise aus, welche Bedingungen erstmals an einer weiteren Kernecke oder bei der globalen Ergänzung offen bleiben.
3. **Teilfortschritt:** Ein bewiesenes Kriterium, das eine benannte Teilfamilie oder Suchpräfixe überspringen lässt. Gib an, welche Fälle es umfasst, welcher Rest offen bleibt und wie ein unabhängiger Prüfer den jeweiligen Ausschluss nachrechnet. Auch ein Gegenbeispiel zu einem naheliegenden Argument ist verwertbar, wenn es die Grenze klar belegt.

Der Kern hat Gewicht 46.080 beschriftete σ. Ein Erfolg betrifft genau diese Klasse. Für eine Verallgemeinerung auf weitere Kerne bitte die notwendigen Voraussetzungen angeben.

## Dateien

- `startdaten.json` enthält σ, den 39-Punkte-Kern, die Bedarfszahlen D sowie ganzzahlige Zählermatrizen für L⁺ und (4I+K)⁻¹ mit jeweils einem gemeinsamen Nenner.
- `A0_typen.tsv` enthält alle am A₀ verwendbaren Kontaktsechser nach den exakten Einzelpunkttests. Die sechs Spalten sind lokale Marken 0–11, jeweils zwei je Arm. Zwei überlebende Typen dürfen gemeinsam weitere Bedingungen verletzen.
- `sternzeugen.json` enthält drei vollständige Rang-neun-Kontrollen. Die Eingaben sind ganzzahlig; die mitgelieferten numerischen Eigenwertlisten werden für den Rangtest nicht gebraucht. Die exakten Vergleichsminoren stehen in `audit.json`.
- `FERNPUNKT.md` und `GEGENPRUEFUNG.md` enthalten Herleitung und unabhängige Kontrollen. `kern.py`, `gramtest.py` und `pruefe_stern.py` sind die Originalprüfer aus der Vorarbeit. `kernzeile.tsv` enthält den betrachteten Kern im Originalformat.

Nach dem Entpacken im selben Verzeichnis mit Python ab 3.10: `python3 pruefe_paket.py`. Der Prüfer braucht nur die Standardbibliothek. Er regeneriert die Typenliste sowie die drei rationalen Minoren. Die Vergangenheitskontrollen belegen jeweils Rang neun. Die Suche nach einem Rang-acht-Stern oder einem vollständigen Ausschluss ist offen.
