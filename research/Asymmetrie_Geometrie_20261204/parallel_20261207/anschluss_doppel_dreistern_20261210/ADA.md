# Ada · Typ 65: Reicht die Doppelschnittkapazität im Zweig C14?
## Entscheidungsfrage

Kann die Festlegung, dass das Zentrum 14=(1,4) die Außenpunkte 0 und 25 im Label-2-Stern verbindet, die notwendigen gemeinsamen Nachbarzahlen beider Partnersterne gleichzeitig erfüllen? Erstes Ziel ist die Entscheidung einer exakt benannten Teilklasse, vorzugsweise C14 insgesamt.

## Vorgehen

1. Reproduziere den früheren Doppelschnittkonflikt und den positiven Ankerzeugen GEOM_MARKEN. Starte C14 mit variablen acht Markenzeilen, internem Matching beider Sterne und gemeinsamem Quermatching. Dokumentiere für jede Modellstufe, welche der 16 vollständigen Kontaktzeilen, 144 Querquoten und Zentrumskappen sie enthält. Für einen Ausschluss muss jede volle C14-Realisierung auf die Stufe projizieren. Übernimm aus dem Ankerzeugen nur explizit deklarierte Pilotannahmen.
2. Erzeuge für jedes der 60 Zentren seine noch möglichen Doppelschnittpartner sowie die möglichen Querfelder, in denen diese auftreten können. Zwei Zentren mit gemeinsamem inneren Label oder feststehender Kante sind als Partner ausgeschlossen. Jedes Querfeld trägt höchstens ein Doppelschnittpaar, jedes Paar belegt höchstens ein Feld und jedes Zentrum hat höchstens vier Partner. Berechne eine **obere** Schranke, etwa zuerst durch kapazitiertes Matching und dann durch eine gemeinsame Paar-Feld-Zuordnung. Bei Relaxationen muss jede echte Belegung zugelassen bleiben.
3. Sind die drei Matchings fest, berechne h0 aus den 144 Querquoten. Erforderlich sind genau 96+h0 Doppelschnittpaare und mindestens 12+2h0 Zentren vom Grad vier. Bei variablen Matchings h0 als Variable koppeln oder eine für den ganzen Zweig bewiesene Untergrenze verwenden. Werte einer Einzelbelegung dürfen keinen ganzen Zweig schließen. Vermeide Doppelzählung desselben Paares in mehreren Feldern.
4. Vergleiche zunächst C14 ohne Zusatzannahme, dann den dokumentierten Teilzweig P2(2)={0,12}. Wenn die Schranke nicht trennt, verfeinere an einer begründeten Engstelle (etwa P3(14)). Für eine Aussage über C14 alle Kinder der gewählten Verzweigung samt Symmetrien abdecken. Die Belegung P3(14)={36,43} ist eine Kontrolle an einem bekannten Teilzeugen. Nutze BvLS und Djematene mit ihren eigenen Parametern als positive Vollgraphkontrollen.

## Abgabe

Gib je Zweig Annahmen, benötigte Untergrenze, bewiesene Obergrenze, verbleibende Differenz und geprüften Status an. Bei Ausschluss: nachvollziehbares Zählargument, duales Zertifikat oder unabhängig nachgespielter UNSAT-Beleg. Bei SAT: Zeugen gegen die erklärte Modellstufe prüfen und die nächste fehlende Bedingung nennen. Bei offenem Ergebnis: engste verifizierte Differenz, reproduzierbare Instanz und Aussage, ob die Paar-Feld-Kopplung gegenüber Einzelkappen tatsächlich zusätzliche Fälle streicht. Ein gefundenes Matching belegt nur eine Untergrenze für das Maximum. Befund, Code und Belege als Rückgabe-ZIP.
