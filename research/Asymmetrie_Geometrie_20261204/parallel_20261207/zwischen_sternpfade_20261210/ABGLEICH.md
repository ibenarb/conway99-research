# Sternbijektion und Anschluss an ROOT1 · 10. Dezember 2026

Adas Typ-65-Dreifall bezieht sich auf die Außenadressen u=0=(0,2) und v=25=(2,5). Bei Kante uv gibt es keinen gemeinsamen Außennachbarn (A). Andernfalls liegt ihr einziger gemeinsamer Außennachbar außerhalb der Partnerachse {2,3} (C). Beide Fälle sind offen. Die ursprüngliche dritte Möglichkeit B ist für die ganze Achse widerlegt; die zwei archivierten Prüfprotokolle melden VERIFIED. Der Test umfasst 16 volle Zeilen ohne Forderung der Familienvermeidung. Alle 43 Zentrenorbits von C sind offen. Die 60 zulässigen Orte gehören zu einer Wahl bei fest vorgegebenem Paar. Sie zählen keine vollständigen Graphen oder Anschlussmatrizen. Die Zahl 60 folgt aus einer Bijektion im vollständigen hypothetischen Graphen; die Existenz eines Graphen mit einem dieser Zentren bleibt offen.

## Gleichzeitige Sicht aller anderen Labels

Fixiere an der Wurzel y ein Label a mit Partner a'. Sei S_a der aus zwölf Außenadressen mit Label a bestehende Stern. Die Kanten im Stern bilden ein perfektes Matching M. Die 60 Außenadressen w außerhalb der ganzen Achse von a entsprechen nach Ada bijektiv den Kanten des Hilfsgraphen K(S_a) ohne M: die w zugeordnete Kante ist das Paar seiner beiden Nachbarn in S_a. Diese Hilfskanten verbinden im gesuchten Graphen gerade nicht benachbarte Punkte.

Für jedes der zwölf Labels b außerhalb der Achse von a nimm alle Hilfskanten, deren Zentrum das Label b trägt. Ihr Graph P_b auf denselben zwölf Punkten besitzt zehn Kanten: Das zweite Label des Zentrums liegt auf einer der fünf anderen Achsen. Der Grad an jedem Punkt p ist höchstens zwei, denn p und der innere Punkt b haben im Vollgraphen höchstens zwei gemeinsame Nachbarn. Also besteht P_b aus Zyklen und genau zwei Pfadkomponenten, isolierte Punkte als Pfade der Länge null gezählt (Anzahl der Ecken minus Kanten). Die zwölf Graphen genügen zugleich
- P_b und P_c sind bei Partnerlabels kantendisjunkt.
- Bei Labels verschiedener Achsen teilen sie genau eine Hilfskante, die des Zentrums (b,c).
- Jede der 60 Hilfskanten kommt genau zweimal vor, einmal unter jedem ihrer beiden Zentrumlabels.

Die Bedingungen sind notwendig. In einem Modell mit vollständig vorhandenen Zentren folgen sie aus den SRG-Gleichungen. Für partielle Daten können sie schon vor einem Zeilenausbau eine Projektion liefern. Der Nutzen der gemeinsamen Darstellung liegt in den Schnittbedingungen im selben Stern; die Projektgruppe kennt Zwei-Pfad-Formen bereits aus dem Rahmenkatalog. Ein weiterer Ausschluss durch diese Darstellung ist noch nicht nachgewiesen.

## Kontrolle und Reichweite

pfadkontrolle.py rekonstruiert bei Wurzel 0 beider vollständigen 243er die Zuordnung unmittelbar aus den Kanten. Für je 22 Labels a und 20 weitere Labels b ergeben sich 440 Projektionen. Der Stern hat dort 20 Ecken und jede Projektion 18 Kanten; dieselbe Zwei-Pfad-Identität und alle paarweisen Schnitte stimmen. Bei BvLS haben alle 440 Projektionen sechs Zyklen; bei Djematene haben 80 sechs und 360 vier. Die 99er-Aussage folgt aus der Abzählung.

Chattys ROOT1-Zensus betrifft zwei beschriftete Umgebungen eines 28er-Rahmens. Seine 28 geschlossenen C haben einen anderen Nenner als Adas 43 Zentrenorbits. Für einen Transfer ist eine gemeinsame Beschriftung mit nachgewiesenen Voraussetzungen erforderlich. Priorität haben die exakte Neubewertung der 43 Fasern bei variablen Markenzeilen und eine gemessene disjunkte Aufteilung der 51 gewöhnlichen Bilder am ROOT1-Rahmen. Claudes laufender Auftrag bleibt davon unabhängig.
