# Conway 99 · Arbeitsstand und Fortsetzung am 8. Dezember 2026

Ausgangspunkt ist der geprüfte Forschungszweig `research/20261208-wurzeltransport-katalog` im Repository `ibenarb/conway99-research`, Stand `ba47091fc0812a33e187eac939b455e791bc9181`. Die Existenz eines srg(99,14,1,2) ist weiter offen.

| Strang | Gesicherter Stand | Entscheidung für diese Runde |
|---|---|---|
| Zweiwurzelvergleich | Unter Adas Sternvoraussetzung verfehlt eine feste Zuordnung bei nichtbenachbarten Wurzeln entweder keine oder mindestens 18 der 365 Blockkanten. 348 bestätigte Blockkanten genügen. Zehn geeignete Sternprüfungen reichen immer, neun bei 5.362 von 8.105 Roottypen. | Ada untersucht den Gleichheitsfall 18. |
| Doppeldiagonale, Strukturfall II | Elf Bahn-Profil-Kombinationen bleiben offen. Für jede gibt es einen Teilzeugen mit 16 exakten Zeilen. Alle 221 mitgelieferten Zertifikate der ersten beiden markierten Stufen sind geprüft. In Bahn 3, Profil (0,1,0), kann der konkrete Zeuge die Zeile X(2,9) bei festen sechs Außenzeilen nicht ergänzen. Seine Umbenennung scheitert an X(1,9). | Claude prüft beide Zeilen zugleich, mit frei belegbaren sechs Außenzeilen. |
| Katalog des Wurzelwechsels | Unter 13.804 lokal tauschbaren Rahmenklassen haben 18 nur Tauscher der Ordnung vier. Die Rahmen haben 28 Ecken. Die gemeinsame Realisierbarkeit beider Wurzelsichten außerhalb des Rahmens ist offen. | Der koordinierende Chat prüft die ganzzahlige Kopplung der 71 Restadressen an den 18 expliziten Rahmen. |

**Eingangsprüfung für den internen Auftrag.** Bei allen 18 Rahmen zerfallen die 71 freien Adressen jeder Sicht nach Inzidenz mit den zwei gemeinsamen Labels in Gruppen zu 51, 10 und 10. Das ergibt 2.801 mögliche Einträge einer Zuordnungsmatrix vor weiteren Ausschlüssen. Die 144 vorgeschriebenen Zahlen gemeinsamer Außennachbarn summieren sich jeweils zu 224. Alle linken und rechten Randsummen stimmen. Die Eingangsprüfung enthält keine ganzzahlige Vervollständigung. Programm und Ergebnistabelle liegen bei.

**Rechnerstand aus Ralphs Meldungen.** Office meldete am 8. Dezember um 14.22 MEZ für PID 12704 die Phase SOLVE in Cube 00, 0 von 32 verifiziert. Der zuletzt übermittelte Ryzen-Schnappschuss enthielt 338 SPLIT, 347 pending und 12 running. Diese Meldungen sind historische Beobachtungen. Die drei Fortsetzungsaufträge geben keinen Eingriff in die laufenden Rechnungen vor.

Jedes Paket enthält seinen Auftrag, die erforderlichen Quelldaten und ein SHA-256-Manifest. Die frühere Auswertung zu Claude steht im Nachbarordner `claude_dreifachspitze_20261208`, die 17er-Grenze in `ada_blockfehler_nachtrag_20261208` und der Rahmenkatalog in `wurzeltransport_katalog_20261208`.
