# Anschlussauftrag an Claude · Die beiden verbleibenden Wechsel bei Q = 35

**Ziel.** Beweise die Wechselpflicht P2 für BC6 + K3 und BC7 oder gib eine überprüfbare Grenze dieser Methode an. Für jede zulässige Ausgangsbeschriftung mit N1,N2 ⪰ 0 muss mindestens eine der sieben Achsen so gewählt werden können, dass jede lokal zulässige Ergänzung des Achsenwechsels entweder eine unabhängige 8-Menge enthält oder eine notwendige Schur-Bedingung des Zielselektors verletzt. Die günstige Achse darf von der Ausgangsbeschriftung abhängen. Dieser Schluss für beide Graphen würde bei insgesamt mindestens 14 Prismen die Existenz einer wurzelgebundenen 15er-Koklique beweisen.

1. Kalibriere das Verfahren an der bekannten BC7-Beschriftung in claude/aus/bc7_lokale_zeugen.json. Alle sieben konkreten Erweiterungen scheitern an N1 des Zielselektors. Auf Achse 6 bestehen dabei beide unbeschrifteten Tests. Für die gesamten Ergänzungsräume der Achsen 2 und 3 gibt es Suchprotokolle. Sichere wenigstens einen dieser Achsenausschlüsse mit unabhängig wiederholbarem Vollständigkeitsnachweis, einschließlich der Begründung der beim Schur-Test blockierten Modelle.
2. Bearbeite **BC6 + K3 zuerst**. Prüfe, ob das ausgezeichnete Dreieck ein Wechsel- oder Orbitargument erlaubt. In der alten Stichprobe schlossen 57 von 57 Schur-zulässigen Ausgangsbeschriftungen bereits lokal. Für eine Rechnung bestimme die exakte Zahl der berücksichtigten Ausgangsorbits und ihre Massen. Belege Symmetriereduktionen für die jeweils beschriftete Instanz und die Abdeckung der sieben Achsen. Verwende Ausgaben in fortsetzbaren, disjunkten Teilmengen. Der bisherige Schätzwert für die Fallzahl genügt nicht als Nenner.
3. Übertrage das geprüfte Verfahren auf **BC7**. Beginne bei den Beschriftungen, bei denen lokale Einzelwechsel überleben. Ein negatives Resultat je Ausgangsbeschriftung braucht nur eine vollständig geschlossene Achse. Bleiben für dieselbe Beschriftung auf jeder Achse Ergänzungen mit α ≤ 7 und allen vier Zielbedingungen übrig, liefere alle sieben als Gegenbeleg zur formulierten P2-Methode. Ihre gemeinsame Einbettung in einen 99er wäre eine zusätzliche Aussage.

**Rückgabe.** Für jeden der beiden Graphen separat ein Beweis, ein geprüfter lokaler Gegenbeleg oder ein Stand mit exakten geschlossenen und offenen Teilräumen. Für endliche Ausschlüsse benötigen wir den Generator, die Abdeckungsbilanz und einen unabhängigen Prüfer. Ein vollständig entschiedener erster Graph hat Vorrang vor breiteren Stichproben auf beiden. Ada übernimmt Q = 36.

**Einstieg.** claude/ enthält deinen Bericht, die vollständigen Beilagen, Erzeuger und Kontrollen. selector_catalogs/ enthält die dort vorausgesetzten Eingaben. pruefe_zielselektoren.py und pruefe_gleichheit.py sowie 02_BEWEISSTAND.md enthalten unseren Nachlauf. Beispielsweise prüft der folgende Aufruf die sieben konkreten Zielgraphen.

```text
python -B pruefe_zielselektoren.py selector_catalogs claude/aus/bc7_lokale_zeugen.json
```
