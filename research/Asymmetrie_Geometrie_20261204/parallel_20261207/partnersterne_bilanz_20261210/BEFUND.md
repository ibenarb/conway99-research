# Partnersterne: erzwungene Doppelschnitte

Grundlagen: Adas Rückgaben Sternbijektion und Partnersterne vom 10. Dezember 2026. A und alle 43 Zentrumorbits von C sind offen. Im Einzelstern liegt jede verbleibende Hall-Position der Oberdomäne in einem perfekten Matching. Im Doppelstern verletzt eine gemeinsame, sonst geometrisch geprüfte Belegung die gemeinsame SRG-Obergrenze. Unter C14 und der zusätzlichen Wahl P2(2)=(0,12) streicht diese Kappe 584 von 1916 nach Einheitspropagation verbliebenen Kombinationen. Ein anderer Teilzeuge erfüllt sämtliche 59 Ankerkappen zu 14 und verletzt 99 der 144 Querquoten. Die Zentrumskappen und die Querquoten betreffen verschiedene Paare. Durch die neue Betrachtung wurde kein Orbit geschlossen.

## Zähllemma

Seien S,T die beiden disjunkten Zwölfersterne einer Partnerachse und W die 60 Zentren außerhalb dieser Achse an einer Wurzel eines hypothetischen vollständigen Graphen. Zu jedem w gehören die zwei Nachbarpaare P_S(w), P_T(w). Verschiedene Zentren haben in jedem Stern verschiedene Paare. Für (p,q) in S mal T bezeichne n(p,q) die Zahl der Zentren, die beide sehen. Jedes Zentrum belegt das Rechteck P_S(w) mal P_T(w) mit vier Feldern. Es gibt 240 Belegungen auf 144 Feldern. In einem Vollgraphen gilt n<=2 für jedes Feld. Schreibe h_i für die Zahl der Felder mit n=i. Aus h_0+h_1+h_2=144 und h_1+2h_2=240 folgt h_2=96+h_0.

Jedes doppelt belegte Feld entspricht umkehrbar einem ungeordneten Paar von Zentren, deren Paare in beiden Sternen schneiden. Dasselbe Zentrenpaar kann nicht zweimal auftreten: In jedem Stern können sich zwei verschiedene zugeordnete Zweiermengen höchstens einmal schneiden. Die beiden gemeinsamen Sternpunkte verbrauchen die zwei verfügbaren gemeinsamen Nachbarn. Folglich sind die Zentren nicht benachbart, ihre Adressen disjunkt als Labelmengen, und sie haben keinen weiteren gemeinsamen Nachbarn.

Der Graph der Doppelschnitte auf W hat also 96+h_0 Kanten. Jeder Zentrumsknoten hat höchstens Grad vier, da er vier Felder belegt. Sind k Knoten vom Grad vier, so ist 192+2h_0 <= 3(60-k)+4k. Mindestens 12+2h_0 Zentren müssen somit vier verschiedene Doppelschnittpartner haben. Das ist eine notwendige Bedingung für die ganze Partnerachse. Ein bestimmtes Zentrum wie 14 muss nicht unter diesen Zentren sein. Sind alle drei Matchings schon gesetzt, sind die 144 Quoten und damit auch h_0 bekannt. Die Bilanz folgt dann aus den Feldquoten und dient als billiger Vorabtest, wenn erst ein Teil der Zuordnungen steht.

Direkte Kontrolle an Wurzel 0 der beiden vollständigen 243er aus Adas Paket: Bei je elf Achsen, 20 Punkten pro Stern und 180 Zentren ergaben sich stets 360 verschiedene Doppelschnittpaare und 180 Zentren vom Grad vier. Für jedes gezählte Paar wurden Nichtadjazenz und disjunkte innere Labels direkt geprüft. Die 99er-Untergrenze folgt aus der Abzählung.

## Folgerung für die Forschung

Im C14-Zweig die noch möglichen Partner aller 60 Zentren gemeinsam mit den Querkapazitäten modellieren. Nur geometrisch erlaubte Doppelschnitte dürfen die erforderlichen Felder füllen. Eine Obergrenze unter 96+h_0 oder eine Unterschreitung der nötigen Anzahl von Grad-vier-Zentren würde die jeweilige Teilbelegung schließen. Die ROOT1-Sternlisten zählen andere Objekte. Ein zusätzlicher ROOT1-Ausschluss erfordert die explizite Identifikation der gemeinsamen Nachbarbeiträge im selben beschrifteten Rahmen.
