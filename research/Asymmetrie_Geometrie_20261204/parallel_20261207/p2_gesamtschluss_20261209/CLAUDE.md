# Conway99 · Wechselpflicht P2 bei Q = 35: BC6 + K3 und BC7 · 9. Dezember 2026

Anschlussauftrag Runde 2 (`Conway99_Anschluss_Claude_20261209_Runde2.zip`, alle 54 Prüfsummen stimmen).
Kennzeichnung: **[bewiesen]** Beweis hier im Text · **[Zertifikat]** Rechnung mit Zeugnis, von einem eigenen, vom
Erzeuger unabhängigen Prüfer (nur Python-Standardbibliothek) bestätigt · **[Kontrolle]** eigene Rechnung ohne unabhängig
geprüftes Zeugnis · **[Team]** Angabe aus dem Paket · **[extern]** · **[Vermutung]**. Kein Lean.

## 0. Ergebnis

1. **BC6 + K3: P2 gilt [Zertifikat].** Für jede zulässige Ausgangsbeschriftung mit N1, N2 ⪰ 0 gibt es eine Achse, deren
   Wechsel keine lokal zulässige Ergänzung mit α ≤ 7 und allen vier Zielbedingungen zulässt.
   - Genau eine Zeile jeder Beschriftung ist zum Dreieck T disjunkt [bewiesen]. Es gibt 751 solche Zeilen in 74 Bahnen
     unter Aut(F) mit |Aut(F)| = 72; die Massen ergeben zusammen 751.
   - Exakter Nenner: 153 506 700 Beschriftungen bis auf Umbenennung der Labels (der Schätzwert von ≈ 90 Mio. war zu
     niedrig). Davon haben 23 131 164 die Eigenschaft N1, N2 ⪰ 0 (15,1 %).
   - Alle 74 Bahnen sind von den Prüfern bestätigt geschlossen; es gibt keinen Gegenbeleg.
2. **BC7: P2 ist in der formulierten Form falsch [Zertifikat].** Eine Beschriftung aus Zeilenbahn 2 hat N1, N2 ⪰ 0, und
   jede der sieben Achsen hat eine Ergänzung mit allen lokalen Bedingungen, α(H_j + Y_j) = 7 und allen vier Zielformen
   positiv definit (kleinster Eigenwert 0,019).
   - Die sieben Ergänzungen liegen im Format von `bc7_lokale_zeugen.json` bei (`aus/bc7_gegenbeleg_p2.json`).
   - In ihrer Bahn ist sie die einzige: Alle übrigen 2 777 startzulässigen Beschriftungen der Bahn erfüllen P2
     [Zertifikat].
   - Ob sich die sieben Ergänzungen gemeinsam in einen 99er einbetten lassen, ist nicht untersucht.
3. **Kalibrierung (Auftrag 1) [Zertifikat].** Für die bekannte BC7-Beschriftung sind die vollständigen
   Ergänzungsräume der Achsen 0, 1, 2 und 3 leer. Das ist LRAT-geprüft, und jedes durch Schur blockierte Modell hat ein
   ganzzahliges Zeugnis. Auf den Achsen 4, 5 und 6 bleibt je eine geprüfte Ergänzung. Diese Beschriftung erfüllt P2.
4. **Folge für die Bilanz.** Der Wechselschluss bei Q = 35 ist für BC6 + K3 geschlossen. Für BC7 ist er mit einem
   einzelnen Achsenwechsel und diesen Bedingungen nicht zu haben. Für die 7+8-Überdeckung bei P ≥ 14 braucht BC7 ein
   anderes Argument, etwa mehrere Wechsel zugleich oder Bedingungen jenseits eines einzelnen Wechsels [Vermutung über
   den Weg, nicht über das Ergebnis].

**Offen:** BC7 in den Bahnen 3 bis 393. Gerechnet wurden dort nur die Stichprobenbahnen 50, 120, 200 und 300, und nur
Teil A. Nach dem Gegenbeleg entscheidet die Rechnung des Rests P2 nicht mehr. **Nur gelesen:** siehe 6.

## 1. Lesart

P2 für einen Kataloggraphen F (21 Ecken, Q = 35) heißt: Für jede zulässige Beschriftung von F mit N1, N2 ⪰ 0 gibt es
eine Achse j, so dass jede lokal zulässige Ergänzung des Wechsels von j eine unabhängige 8-Menge in H_j + Y_j enthält
oder eine der Zielformen 84I−28A+J, 28I+7A−2J, N1, N2 auf H_j + Y_j verletzt. Die Achse darf von der Beschriftung
abhängen.

„Lokal zulässig“ ist dieselbe Bedingungsmenge wie im Wechselmodell meines Berichts zu Kapitel 08 vom Vormittag und in
der Kalibrierung [Team: Formulierung im Auftrag]:

- **(B)** Beschriftung: Jede Ecke trägt genau zwei Labels, und die Paare sind verschieden. Jede Zeile ist zulässig:
  Zwei Ecken einer Zeile haben gemeinsame Nachbarn in F plus Kante ≤ 1; jede Ecke hat höchstens zwei Nachbarn in einer
  Zeile, höchstens einen, wenn sie selbst darin liegt.
- **(Z)** Für jedes Paar p, q aus F + Y_j gilt: gemeinsame Nachbarn in F + Y_j plus gemeinsame Labels ≤ 1 bei Kante,
  ≤ 2 sonst. y(j,k) trägt das neue Label c_j und k.
- **(L)** y(j,k) hat höchstens einen Nachbarn in Y_j. Unter F hat es höchstens einen Nachbarn mit Label j, höchstens
  einen mit Label k und höchstens zwei mit jedem anderen Label. Jede Ecke von F hat höchstens zwei Nachbarn in Y_j,
  höchstens einen, wenn sie Label j trägt.
- **(A)** α(H_j + Y_j) ≤ 7 und **(S)** die vier Zielformen positiv semidefinit. Verletzt eine Ergänzung (A) oder (S),
  schließt sie die Achse.

**Umformulierung [bewiesen].** P2 gilt für eine Menge von Beschriftungen genau dann, wenn keine Beschriftung der Menge
mit N1, N2 ⪰ 0 für alle sieben Achsen zugleich eine Ergänzung mit (Z), (L), (A) und (S) hat. Das ist eine
Existenzfrage. Ihre Unerfüllbarkeit beweist P2, nennt aber die schließende Achse je Beschriftung nicht.

## 2. Verfahren

**Variablen und Pflichtklauseln** (`p2_formel.py`, Erzeugerseite).
- z(v,k): Ecke v trägt Label k (147 Variablen). Je Achse kommen die Kanten der sechs neuen Ecken y(j,k) zu F hinzu
  (a-Variablen, 126) und die Kanten untereinander (b-Variablen, 15).
- (B), (Z), (L) stehen direkt als Klauseln da, ohne Hilfsvariablen. „Höchstens c dieser Terme“ wird durch alle
  (c+1)-Auswahlen ausgedrückt.
- Mit allen sieben Achsen sind das 689 934 Pflichtklauseln für BC6 + K3 und 679 105 für BC7 über 1 134 Variablen.
- Der Prüfer erzeugt diese Menge mit eigenem Code noch einmal und vergleicht klauselweise.

**Schnitte.** (A) und (S) werden an Modellen geprüft. Jede Verletzung liefert eine Klausel mit Zeugnis:
- *α-Schnitt* zu Achse j: eine unabhängige 8-Menge I ∪ J mit I ⊆ F, J ⊆ Y_j. Die Klausel lautet: Eine Ecke von I trägt
  Label j, oder es gibt eine Kante zwischen J und I oder innerhalb J. Jede Belegung, die die Klausel verletzt, enthält
  dieselbe unabhängige 8-Menge in H_j + Y_j [bewiesen].
- *Schur-Schnitt* zu Achse j und Form M: eine Eckenmenge W ⊆ H_j + Y_j (gierig verkleinert) und ein ganzzahliger Vektor
  v mit vᵀM_W v < 0, exakt gerechnet. Die Klausel lautet: Eine Ecke von W ∩ F trägt Label j, oder eine Kante mit einer
  neuen Ecke in W ist anders als im Modell; bei N1 und N2 zusätzlich: oder ein Label einer Ecke von W ∩ F ist anders.
  Jede Belegung, die die Klausel verletzt, hat dieselbe Hauptuntermatrix auf W [bewiesen].
- Damit ist jedes beim Schur-Test blockierte Modell begründet. Der Prüfer liest Labels und Kanten auf W aus der Klausel
  ab, baut M_W selbst und rechnet vᵀM_W v ganzzahlig nach.

**Teil A – Startbedingung** (`p2_start.py`).
- Alle Beschriftungen einer Instanz werden aufgezählt.
- Ist N1 oder N2 nicht semidefinit, liegt die Beschriftung außerhalb der Voraussetzung von P2. Zeugnis ist ein
  ganzzahliges v mit vᵀN v < 0.
- Die übrigen, startzulässigen Beschriftungen gehen an Teil B, je Bahn unter dem Stabilisator nur ein Vertreter
  (siehe 4.1).
- Der Prüfer `pruefe_start.py` zählt mit eigenem Code (Suche über die Zeilen) selbst auf, ordnet die Beschriftungen
  kanonisch und prüft jedes Zeugnis. Für jede startzulässige Beschriftung prüft er, dass ihr Vertreter in der Liste
  steht.

**Teil B – sieben Achsen zugleich** (`p2_lauf.py`).
- Formel: Pflichtklauseln mit allen sieben Achsen. Dazu die Auswahl „die Beschriftung ist ein Listeneintrag“ mit
  x_0 ∨ … ∨ x_{n−1} und ¬x_i ∨ z(v,k), dazu die Schnitte.
- Die Schleife löst die Formel und prüft im Modell für jede Achse α und die vier Formen. Sie fügt Schnitte hinzu, bis
  die Formel unerfüllbar ist oder ein Modell alles besteht (das wäre ein Gegenbeleg).
- Bei Unerfüllbarkeit: DRUP-Beweis mit cadical195, dann drat-trim, dann LRAT.
- Große Listen werden in Stücke zu höchstens 3 000 Einträgen geteilt.
- `pruefe_p2.py` erzeugt Pflicht- und Auswahlklauseln selbst, prüft jeden Schnitt, prüft, dass jede Klausel der Formel
  gerechtfertigt ist, und prüft den LRAT-Beweis Schritt für Schritt.

**Warum das P2 beweist [bewiesen].** Angenommen, eine startzulässige Beschriftung L verletzt P2. Ihr Vertreter L′ in der
Liste verletzt P2 dann ebenfalls (4.1). Mit den sieben bestehenden Ergänzungen von L′ ergibt sich eine Belegung, die
alle Klauseln erfüllt:
- die Pflichtklauseln, weil sie nur (B), (Z) und (L) kodieren;
- die Auswahl, weil L′ gelistet ist;
- jeden Schnitt, weil ein Schnitt nur Belegungen mit α ≥ 8 oder mit einer nicht semidefiniten Hauptuntermatrix
  wegnimmt.

Das widerspricht der Unerfüllbarkeit.

## 3. Kalibrierung an der BC7-Beschriftung (Auftrag 1)

Die Beschriftung stammt aus `claude/aus/bc7_lokale_zeugen.json` (Feld labels), Graph q35t0 Nr. 1. Je Achse gab es einen
eigenen Lauf mit fester Beschriftung (147 Einheiten, 105 541 Pflichtklauseln).

| Achse | Ergebnis | Runden | α-Schnitte | Schur-Schnitte | LRAT-Schritte |
|---|---|---:|---:|---:|---:|
| 0 | schließt [Zertifikat] | 537 | 318 | 218 | 1 066 |
| 1 | schließt [Zertifikat] | 643 | 483 | 159 | 3 894 |
| 2 | schließt [Zertifikat] | 269 | 243 | 25 (alle 84I−28A+J) | 600 |
| 3 | schließt [Zertifikat] | 248 | 236 | 11 (9 × 84I−28A+J, 2 × N1) | 477 |
| 4 | Ergänzung bleibt [Zertifikat] | 655 | 175 | 479 | – |
| 5 | Ergänzung bleibt [Zertifikat] | 105 | 99 | 5 | – |
| 6 | Ergänzung bleibt [Zertifikat] | 217 | 186 | 30 | – |

- **„Schließt“:** Pflichtklauseln, Einheiten und Schnitte sind zusammen unerfüllbar. Das LRAT ist vom Prüfer
  bestätigt, jeder Schnitt einzeln nachgerechnet. Die Formeln und Beweise der Achsen 0–3 liegen bei (`aus/kalibrierung`).
  Für einen Einachsenlauf mit fester Beschriftung druckt `pruefe_p2.py` „INSTANZ WIDERLEGT“; das heißt hier: diese
  Achse schließt für diese Beschriftung.
- **„Ergänzung bleibt“:** Das Modell besteht alle Prüfungen. `pruefe_gegenbeleg.py --achsen j` bestätigt es direkt
  nach Definition.
- Die Angabe „Achsen 2 und 3 schließen“ ist damit unabhängig wiederholbar gesichert. Zusätzlich schließen die Achsen
  0 und 1.

**Gegenprobe des Gegenbelegprüfers an Eurer Datei [Kontrolle gegen Team].** Auf die sieben Erweiterungen in
`bc7_lokale_zeugen.json` angewandt, meldet er genau die Tabelle aus PRUEFUNG.md:
- Achsen 0–5 verletzen 84I−28A+J und N1, Achse 6 verletzt nur N1.
- Alle lokalen Bedingungen und α ≤ 7 sind erfüllt.

## 4. BC6 + K3 (Auftrag 2)

### 4.1 Dreieck, Normierung, Symmetrie [bewiesen]

F = q35t1 Nr. 1 hat genau ein Dreieck, T = {0, 1, 2} [Kontrolle].

*Lemma.* In jeder zulässigen Beschriftung enthält jede Zeile höchstens eine Ecke von T, und genau eine der sieben
Zeilen ist zu T disjunkt.

*Beweis.* Zwei Ecken von T sind benachbart und haben die dritte als gemeinsamen Nachbarn. Dann ist gemeinsame Nachbarn
plus Kante ≥ 2, also liegen sie in keiner gemeinsamen Zeile. Jede der drei Ecken liegt in genau zwei Zeilen. Das sind
sechs Inzidenzen in paarweise verschiedenen Zeilen. Also treffen genau sechs Zeilen T, und die siebte, R_g, trifft T
nicht. ∎

*Normierung.*
- Label 0 ist R_g.
- Jede andere Zeile trifft R_g in genau einer Ecke, und verschiedene Zeilen treffen R_g in verschiedenen Ecken.
- Ist r_1 < … < r_6 die Liste von R_g, so heißt die zweite Zeile durch r_k Label k.
- Jede Beschriftung geht durch genau eine Umbenennung der Labels in eine normierte über.

*Invarianz und Bahnen.*
- Alle Bedingungen von P2 sind invariant unter Umbenennung der Labels (samt Achsen) und unter Automorphismen von F.
- Ein Automorphismus erhält T, weil T das einzige Dreieck ist, also auch „zu T disjunkt“.
- Daher genügt je Bahn der T-disjunkten Zeilen unter Aut(F) ein Vertreter als R_g (Bahnordnung nach kleinster Bitmaske,
  wie in `instanzen_dreieck.py`).

*Stabilisator.*
- Ein g ∈ Aut(F) mit g(R_g) = R_g bildet normierte Beschriftungen mit Zeile R_g wieder auf solche ab. Label k heißt
  danach 1 + Platz von g(r_k) in R_g.
- N1, N2, die Ergänzungen und die Zielformen gehen dabei mit über.
- In Teil B steht deshalb je Stab(R_g)-Bahn der startzulässigen Beschriftungen nur ein Vertreter, nämlich der mit dem
  kleinsten Schlüssel. Der Prüfer berechnet Aut(F) selbst und prüft die Vertretung jeder startzulässigen Beschriftung.
- Das ist die einzige Symmetriereduktion neben der Bahnwahl, und sie lässt von jeder Bahn einen Vertreter übrig.
- Bahnen 1–5 liefen noch mit voller Liste.

### 4.2 Bahnen, Massen, exakter Nenner

`pruefe_abdeckung.py` zählt selbst [Kontrolle]:
- 5 215 zulässige Zeilen, keine mit zwei Ecken aus T, 751 zu T disjunkt;
- |Aut(F)| = 72, eigene Rückverfolgung, alle Automorphismen erhalten T;
- 74 Bahnen mit Massen 12 (54 Bahnen), 6 (15), 4 (1), 3 (1) und 2 (3), zusammen 751.

Er prüft außerdem:
- Jede Bahn hat genau eine Instanzdatei, deren Masse die Bahnlänge ist.
- Jede Instanz ist geschlossen. Teil A ist bestätigt; und entweder ist die Liste leer, oder alle Teil-B-Läufe sind
  bestätigt und ergeben hintereinander genau die Liste.

Ergebnis: **ABDECKUNG VOLLSTÄNDIG GESCHLOSSEN** (`aus/abdeckung_bc6.txt`).

Summen über die 74 Bahnen [Zertifikat]:
- 15 676 170 normierte Beschriftungen je Vertreterzeile, zwischen 27 810 und 1 188 240 je Bahn;
- mit den Massen gewichtet 153 506 700 Beschriftungen bis auf Umbenennung;
- 2 275 716 startzulässige, gewichtet 23 131 164;
- 15 Bahnen (Masse 136) ohne startzulässige Beschriftung; sie sind durch Teil A allein geschlossen;
- 59 Bahnen mit Teil B: 329 383 Listeneinträge in 101 Läufen mit zusammen 207 091 Runden, 1 435 200 Schnitten und
  13 835 021 LRAT-Schritten.

Die Tabelle je Bahn steht im Anhang.

### 4.3 Gegenprobe mit dem ersten Verfahren [Zertifikat]

Vor der Aufteilung in Teil A und B liefen die Bahnen 1, 2 und 3 mit der Startbedingung als Schnitt in derselben Formel.
Alles war ein einziger SAT-Lauf, ohne Stabilisatorreduktion. Alle drei Formeln waren unerfüllbar, und der Prüfer
bestätigte sie:

| Bahn | Start-Schur-Schnitte | LRAT-Schritte |
|---|---:|---:|
| 1 | 7 814 | 944 866 |
| 2 | 36 819 | 438 145 |
| 3 | 18 533 | 1 230 783 |

Die Beweisdateien von über 100 MB liegen nicht bei. Das bestätigt die Teil-A/B-Ergebnisse dieser Bahnen auf einem
zweiten Weg.

## 5. BC7 (Auftrag 3)

### 5.1 Normierung ohne ausgezeichnetes Dreieck [bewiesen; Zahlen Kontrolle]

F = q35t0 Nr. 1 hat kein Dreieck, |Aut(F)| = 14 und 5 243 zulässige Zeilen in 394 Bahnen. Die Bahnen sind nach ihrer
lexikographisch kleinsten Zeile geordnet, und diese Zeile ist ihr Vertreter.

*Kleinste-Bahn-Normierung.*
- Instanz i: Label 0 trägt den Vertreter von Bahn i, die Labels 1..6 werden wie bei BC6 vergeben, und keine Zeile der
  Beschriftung liegt in einer Bahn mit kleinerer Nummer.
- Jede Beschriftung liegt nach einem Automorphismus in der Instanz ihrer kleinsten Zeilenbahn, und nur dort. Ein
  g ∈ Aut(F) bildet ihre Zeile aus dieser Bahn auf den Vertreter ab, und Bahnnummern bleiben erhalten.
- Das rechtfertigt die Ausschlussklauseln. Der Prüfer berechnet Bahnen und Ordnung selbst und verbietet dieselben
  Zeilen. `pruefe_abdeckung.py` bestätigt: Instanz i ist genau Bahn i mit ihrem Vertreter, für alle 394 Bahnen; die
  Massen ergeben zusammen 5 243.

### 5.2 Der Gegenbeleg [Zertifikat]

Bahn 2 hat den Vertreter R_0 = {0, 1, 2, 4, 7, 9}.
- **Teil A:** 37 164 Beschriftungen, davon 34 386 mit N1-Zeugnis und 2 778 startzulässig; der Stabilisator ist trivial.
- **Teil B** über die 2 778 endete mit einem Modell, das alle Prüfungen besteht.
- Nach Sperrung seiner Beschriftung war die Formel unerfüllbar. Mit den 45 260 Schnitten des ersten Laufs als Saat
  wurde neu gerechnet, und das LRAT mit 167 318 Schritten ist bestätigt: **Alle übrigen 2 777 startzulässigen
  Beschriftungen der Bahn erfüllen P2.**

Beschriftung (Ecke: Labels): 0:{0,1} 1:{0,2} 2:{0,3} 3:{2,4} 4:{0,4} 5:{4,6} 6:{1,3} 7:{0,5} 8:{5,6} 9:{0,6}
10:{2,3} 11:{3,4} 12:{1,2} 13:{3,5} 14:{3,6} 15:{1,5} 16:{2,5} 17:{1,6} 18:{1,4} 19:{2,6} 20:{4,5}.
Kleinste Eigenwerte am Start: N1 0,665, N2 7,174.

| Achse | Zeile R_j (y_k ↔ R_j[k]) | Kanten Y–H, Y–R, Y–Y | α | min. EW 84I−28A+J | 28I+7A−2J | N1 | N2 | e, t, Q |
|---|---|---|---:|---:|---:|---:|---:|---|
| 0 | 0 1 2 4 7 9 | 18, 0, 2 | 7 | 0,550 | 8,699 | 0,074 | 7,413 | 38, 4, 46 |
| 1 | 0 12 6 18 15 17 | 19, 0, 1 | 7 | 6,270 | 8,402 | 0,639 | 10,189 | 36, 5, 46 |
| 2 | 1 12 10 3 16 19 | 19, 0, 1 | 7 | 1,234 | 7,617 | 0,019 | 9,255 | 37, 4, 45 |
| 3 | 2 6 10 11 13 14 | 18, 0, 1 | 7 | 1,414 | 7,653 | 0,057 | 4,435 | 37, 5, 47 |
| 4 | 4 18 3 11 20 5 | 19, 0, 1 | 7 | 2,773 | 8,146 | 0,072 | 7,487 | 36, 5, 46 |
| 5 | 7 15 16 13 20 8 | 19, 0, 1 | 7 | 6,014 | 8,647 | 0,101 | 7,049 | 36, 4, 44 |
| 6 | 9 17 19 14 5 8 | 21, 0, 0 | 7 | 3,108 | 8,750 | 0,099 | 4,101 | 37, 4, 45 |

**Was geprüft ist und wie.**
- Eigenwerte und e, t, Q (Kanten, Dreiecke und Q = e + 2t des Zielselektors H_j + Y_j) sind [Kontrolle] mit numpy und
  networkx.
- Die entscheidenden Aussagen – (Z), (L), α ≤ 7 und die Semidefinitheit von N1, N2 sowie aller vier Zielformen, exakt
  mit Brüchen – prüft `pruefe_gegenbeleg.py` direkt nach Definition [Zertifikat]. Er tut das im Modellformat und im
  Teamformat.
- Kein Zielselektor ist zu einem Graphen der Kataloge q35 oder q36 isomorph; Q liegt mit 44 bis 47 außerhalb.

**Zum Nachrechnen mit Eurem Programm.**
- R_j ist so geordnet, dass y_k zu R_j[k] gehört; y_k trägt das zweite Label von R_j[k]. Das ist die Konvention von
  `pruefe_zielselektoren.py`.
- Ich habe Euer Programm nicht ausgeführt.
- `python -B pruefe_zielselektoren.py selector_catalogs aus/bc7_gegenbeleg_p2.json` sollte je Achse viermal True
  ausgeben.

### 5.3 Stand BC7 im Einzelnen

| Bahn | Beschriftungen | startzulässig | Teil A | Teil B |
|---|---:|---:|---|---|
| 1 | 35 472 | 0 | [Zertifikat] | nicht nötig – geschlossen |
| 2 | 37 164 | 2 778 | [Zertifikat] | 1 Gegenbeleg, der Rest geschlossen [Zertifikat] |
| 50 | 29 287 | 5 196 | [Zertifikat] | nicht gerechnet |
| 120 | 16 595 | 898 | [Zertifikat] | nicht gerechnet |
| 200 | 15 817 | 1 242 | [Zertifikat] | nicht gerechnet |
| 300 | 146 | 77 | [Zertifikat] | nicht gerechnet |
| 394 | 0 | 0 | [Zertifikat] | leer – geschlossen |

Die übrigen 387 Bahnen sind nicht gerechnet. Ihre Rechnung würde nur noch zeigen, wie selten die Ausnahmen sind; in
Bahn 2 ist es eine von 2 778. Die Stapel sind fortsetzbar (`stapel_ab2.sh` mit `aus/bc7`), falls Ihr die Häufigkeit
braucht.

## 6. Prüfer, Unabhängigkeit, nur gelesene Dateien

**Unabhängigkeit.**
- Die Prüfer `pruefe_start.py`, `pruefe_p2.py`, `pruefe_abdeckung.py` und `pruefe_gegenbeleg.py` benutzen nur die
  Standardbibliothek (json, lzma, fractions, itertools) und importieren keinen Erzeugercode.
- Sie lesen den Graphen selbst aus der graph6-Datei und berechnen selbst: Pflichtklauseln, Aufzählung, Aut(F), Bahnen
  und Auswahlklauseln.
- Die Löser (cadical195 über python-sat, Kissat) und drat-trim gehören nicht zur Vertrauensbasis. Ihr Ergebnis zählt
  nur über den LRAT-Beweis, den `pruefe_p2.py` nachprüft.
- Der Prüfer nimmt nur RUP-Schritte an. CaDiCaL-Beweise sind RUP; drat-trim meldet je Lauf „0 RAT lemmas in core“.
- Ein Kissat-Beweis enthält RAT-Schritte und wird zur Probe abgelehnt. Das ist gewollt.

**Erzeugerunabhängiger Prüfweg für Teil B** (`aus/probe_eigene_formel.txt`).
- `pruefe_p2.py --schreibe-cnf` schreibt die vom Prüfer selbst gebildete Formel.
- Dazu erzeugt ein beliebiger RUP-Löser einen Beweis, und `--cnf … --lrat …` prüft ihn.
- An Bahn 2 von BC6 durchgeführt: 699 419 Klauseln, CaDiCaL, 8 402 LRAT-Schritte, bestätigt [Zertifikat].

**Versionen.**
- Teil A wurde zum Schluss für alle 74 Bahnen mit der Endfassung der Prüflogik von `pruefe_start.py` auf den
  ausgelieferten .xz-Dateien wiederholt. Die letzte Änderung während dieser Wiederholung sparte nur Speicher.
- Teil B wurde im Stapel geprüft. Die Bahnen 1–18 wurden zusätzlich mit der Endfassung der Prüflogik wiederholt.
- Spätere Änderungen an `pruefe_p2.py` betrafen nur Ein- und Ausgabe (.xz, Meldungen) und Zusatzschalter (`--sperren`,
  `--schreibe-cnf`), nicht die Prüflogik.
- Die Erzeuger wurden während des Laufs zweimal beschleunigt: Aufzählung durch Suche statt SAT mit Sperrklauseln, und
  gebündelte Zeugnisse. Beide Male hat der Prüfer dieselben Mengen bestätigt, und die Listen waren bitgleich zu den
  früheren.

**Nur gelesen, nicht ausgeführt** (Paketinhalt ist Daten):
- 00_AUFTRAG.md, 01_BILANZ.md, 02_BEWEISSTAND.md, KANTENKRITISCH.md, PRUEFUNG.md, vorlage/;
- pruefe_zielselektoren.py, pruefe_gleichheit.py, SHA256SUMS.txt;
- der Ordner claude/ (meine Beilagen vom Vormittag).

Als Daten mit eigenem Code gelesen wurden q35t0.g6 und q35t1.g6 aus selector_catalogs/ sowie die Beschriftung und die
sieben Erweiterungen aus `claude/aus/bc7_lokale_zeugen.json`.

## 7. Reichweite

- **Was gezeigt ist.**
  - P2 für BC6 + K3, für alle Beschriftungen [Zertifikat].
  - Die Widerlegung von P2 für BC7 durch eine geprüfte Beschriftung mit sieben bestehenden Ergänzungen [Zertifikat].
  - P2 für die Kalibrierungsbeschriftung sowie Teil-A-Zahlen für sieben BC7-Bahnen [Zertifikat].
- **Worauf es ruht.**
  - (a) (B), (Z) und (L) als notwendige Bedingungen im Wurzelmodell, die vier Zielformen und N1, N2 als notwendige
    Schur-Bedingungen [Team; Wechselmodell wie im Bericht zu Kapitel 08].
  - (b) Der Katalog q35t0/q35t1 [Team].
  - (c) Die Korrektheit der vier kurzen Prüfer. Sie sind nicht formal verifiziert.
  - Für den Gegenbeleg gilt umgekehrt: Er widerlegt P2 genau relativ zu diesen Bedingungen. Eine stärkere notwendige
    Bedingung könnte ihn ausschließen.
- **Was nicht gezeigt ist.**
  - Welche Achse eine BC6-Beschriftung schließt, nennt der Beweis nicht.
  - Ob die sieben BC7-Ergänzungen in einen srg(99,14,1,2) passen, ist nicht untersucht.
  - Über Q = 36 (Ada) sagt der Bericht nichts.
  - Die drei geprüften Überlebenden der Kalibrierung (Achsen 4–6) sind lokale Ergänzungen, kein Gegenbeleg zu P2.
- **Beilagen.**
  - LRAT-Beweise (bis über 500 MB je Lauf) und die Formeln von Teil B liegen nicht bei.
  - Schnitte, Listen und Start-Zeugnisse liegen als .xz bei. Teil A ist damit vollständig nachprüfbar.
  - Teil B ist über den erzeugerunabhängigen Prüfweg mit einem eigenen Löserlauf nachprüfbar.
  - Die Kalibrierung liegt vollständig bei, mit Formeln und Beweisen.

## Anhang: BC6 + K3 je Bahn

„Stab“ ist die Ordnung von Stab(R_g); „–“ bedeutet volle Liste ohne Reduktion. „Liste B“ ist die Zahl der Einträge in
Teil B. Runden, Schnitte und LRAT-Schritte sind über alle Teil-B-Läufe der Bahn summiert.

| Bahn | Vertreter R_g | Masse | Beschriftungen | startzulässig | Stab | Liste B | B-Läufe | Runden | Schnitte | LRAT-Schritte | geschlossen |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 3 4 5 8 9 10 | 12 | 80922 | 4710 | – | 4710 | 1 | 2112 | 14728 | 199191 | ja |
| 2 | 4 5 6 8 9 10 | 12 | 68502 | 120 | – | 120 | 1 | 632 | 4417 | 9128 | ja |
| 3 | 3 4 7 8 9 10 | 12 | 116322 | 4560 | – | 4560 | 1 | 1993 | 13911 | 142265 | ja |
| 4 | 4 5 6 8 9 11 | 6 | 108696 | 0 | – | 0 | 0 | 0 | 0 | 0 | ja |
| 5 | 3 5 6 7 10 11 | 6 | 130170 | 0 | – | 0 | 0 | 0 | 0 | 0 | ja |
| 6 | 3 4 5 8 10 11 | 12 | 77178 | 32892 | 6 | 5482 | 1 | 2430 | 16922 | 210018 | ja |
| 7 | 3 5 6 8 10 11 | 12 | 102066 | 28350 | 6 | 4725 | 1 | 2152 | 15016 | 215143 | ja |
| 8 | 4 5 6 8 10 11 | 12 | 67758 | 27846 | 6 | 4641 | 1 | 2227 | 15528 | 179623 | ja |
| 9 | 3 4 7 8 10 11 | 12 | 95664 | 32544 | 6 | 5424 | 1 | 2495 | 17444 | 218096 | ja |
| 10 | 3 6 7 8 10 11 | 12 | 103092 | 29934 | 6 | 4989 | 1 | 2338 | 16305 | 198563 | ja |
| 11 | 3 5 6 7 10 12 | 12 | 130656 | 11292 | 6 | 1882 | 1 | 1576 | 10873 | 70932 | ja |
| 12 | 3 4 7 8 10 12 | 12 | 115032 | 44250 | 6 | 7375 | 1 | 2454 | 17116 | 266442 | ja |
| 13 | 3 6 7 8 10 12 | 12 | 90000 | 40494 | 6 | 6749 | 1 | 2368 | 16536 | 232383 | ja |
| 14 | 3 4 5 9 10 12 | 12 | 80154 | 20994 | 6 | 3499 | 1 | 2092 | 14520 | 167601 | ja |
| 15 | 4 5 6 9 10 12 | 6 | 57858 | 7380 | 12 | 625 | 1 | 1706 | 11878 | 42792 | ja |
| 16 | 3 5 7 9 10 12 | 6 | 104682 | 58998 | 12 | 4945 | 1 | 2272 | 15755 | 204542 | ja |
| 17 | 3 4 8 9 10 12 | 6 | 103500 | 63912 | 12 | 5345 | 1 | 2211 | 15436 | 192393 | ja |
| 18 | 4 6 8 9 10 12 | 12 | 49908 | 31944 | 6 | 5324 | 1 | 2619 | 18182 | 231258 | ja |
| 19 | 3 7 8 9 10 12 | 6 | 151692 | 97764 | 12 | 8154 | 1 | 2378 | 16613 | 275238 | ja |
| 20 | 4 7 8 9 10 12 | 12 | 118266 | 55068 | 6 | 9178 | 1 | 2630 | 18248 | 370954 | ja |
| 21 | 6 7 8 9 10 12 | 12 | 72054 | 41826 | 6 | 6971 | 1 | 2779 | 19165 | 275655 | ja |
| 22 | 4 6 8 10 11 12 | 2 | 27810 | 19248 | 36 | 562 | 1 | 2055 | 14191 | 47432 | ja |
| 23 | 3 4 5 8 10 13 | 12 | 91146 | 51492 | 6 | 8582 | 1 | 2394 | 16663 | 261532 | ja |
| 24 | 3 5 6 8 10 13 | 2 | 88614 | 51828 | 36 | 1480 | 1 | 1866 | 13045 | 87951 | ja |
| 25 | 3 4 7 8 10 13 | 6 | 104472 | 57414 | 12 | 4804 | 1 | 2353 | 16340 | 175470 | ja |
| 26 | 4 5 8 9 10 13 | 6 | 134160 | 74256 | 12 | 6249 | 1 | 2402 | 16793 | 252710 | ja |
| 27 | 4 7 8 9 10 13 | 6 | 129444 | 71844 | 12 | 6001 | 1 | 2471 | 17242 | 226656 | ja |
| 28 | 6 7 8 9 10 13 | 12 | 86538 | 51492 | 6 | 8582 | 1 | 2632 | 17908 | 302518 | ja |
| 29 | 3 4 7 8 11 13 | 12 | 101106 | 59406 | 6 | 9901 | 1 | 2792 | 19287 | 356994 | ja |
| 30 | 3 6 7 8 11 13 | 6 | 96372 | 57228 | 12 | 4799 | 1 | 2681 | 18493 | 178123 | ja |
| 31 | 3 4 5 11 12 13 | 2 | 70602 | 44706 | 36 | 1262 | 1 | 2055 | 14074 | 75862 | ja |
| 32 | 4 5 8 10 11 15 | 12 | 164808 | 4242 | 6 | 707 | 1 | 1696 | 11718 | 47929 | ja |
| 33 | 5 7 9 10 12 15 | 12 | 208848 | 19944 | 6 | 3324 | 1 | 2398 | 16560 | 155986 | ja |
| 34 | 7 8 9 10 12 15 | 12 | 191256 | 94110 | 6 | 15685 | 1 | 3041 | 21006 | 500281 | ja |
| 35 | 4 5 10 11 12 15 | 12 | 179538 | 52674 | 6 | 8779 | 1 | 2465 | 17066 | 329856 | ja |
| 36 | 5 7 10 11 12 15 | 12 | 113262 | 53292 | 6 | 8882 | 3 | 6466 | 44862 | 430108 | ja |
| 37 | 4 8 10 11 12 15 | 12 | 150414 | 57678 | 6 | 9613 | 4 | 8124 | 56702 | 457963 | ja |
| 38 | 7 8 10 11 12 15 | 12 | 123618 | 50286 | 6 | 8381 | 3 | 7049 | 48840 | 434327 | ja |
| 39 | 4 5 8 10 13 15 | 12 | 193350 | 28314 | 6 | 4719 | 2 | 3687 | 25737 | 241876 | ja |
| 40 | 7 8 9 10 13 15 | 12 | 183648 | 57018 | 6 | 9503 | 4 | 7939 | 54684 | 426654 | ja |
| 41 | 5 7 9 12 13 15 | 12 | 192942 | 19506 | 6 | 3251 | 2 | 3631 | 25169 | 169705 | ja |
| 42 | 7 8 9 12 13 15 | 12 | 219468 | 46422 | 6 | 7737 | 3 | 6531 | 45291 | 369849 | ja |
| 43 | 4 5 10 12 13 15 | 12 | 186384 | 60078 | 6 | 10013 | 4 | 7485 | 52031 | 445991 | ja |
| 44 | 5 7 10 12 13 15 | 12 | 135996 | 16068 | 6 | 2678 | 1 | 2099 | 14511 | 112720 | ja |
| 45 | 4 8 10 12 13 15 | 12 | 215502 | 47010 | 6 | 7835 | 3 | 5233 | 36523 | 331338 | ja |
| 46 | 7 8 10 12 13 15 | 12 | 132522 | 2034 | 6 | 339 | 1 | 1040 | 7162 | 22766 | ja |
| 47 | 5 9 10 12 13 15 | 12 | 219042 | 57150 | 6 | 9525 | 4 | 8131 | 56395 | 424162 | ja |
| 48 | 7 9 10 12 13 15 | 12 | 235680 | 63288 | 6 | 10548 | 4 | 8707 | 60359 | 495899 | ja |
| 49 | 8 9 10 12 13 15 | 12 | 270024 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | ja |
| 50 | 4 5 11 12 13 15 | 12 | 175812 | 84150 | 6 | 14025 | 5 | 10985 | 75588 | 681317 | ja |
| 51 | 5 7 11 12 13 15 | 12 | 124890 | 39858 | 6 | 6643 | 3 | 6203 | 42454 | 323813 | ja |
| 52 | 4 8 11 12 13 15 | 12 | 190560 | 72954 | 6 | 12159 | 5 | 9292 | 64686 | 496763 | ja |
| 53 | 7 8 11 12 13 15 | 12 | 127638 | 19506 | 6 | 3251 | 2 | 3096 | 21140 | 100543 | ja |
| 54 | 5 7 9 12 14 15 | 12 | 178722 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | ja |
| 55 | 4 5 10 12 14 15 | 12 | 193650 | 54618 | 6 | 9103 | 4 | 7491 | 52208 | 400385 | ja |
| 56 | 5 7 10 12 14 15 | 12 | 137112 | 10416 | 6 | 1736 | 1 | 1828 | 12641 | 80244 | ja |
| 57 | 7 9 10 12 14 15 | 12 | 176610 | 58242 | 6 | 9707 | 4 | 8561 | 59315 | 413855 | ja |
| 58 | 5 7 11 12 14 15 | 12 | 97920 | 9546 | 6 | 1591 | 1 | 1833 | 12457 | 79421 | ja |
| 59 | 8 10 11 12 15 16 | 6 | 514872 | 0 | 12 | 0 | 0 | 0 | 0 | 0 | ja |
| 60 | 8 10 12 13 15 16 | 12 | 417270 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | ja |
| 61 | 8 11 12 13 15 16 | 12 | 408192 | 150 | 6 | 25 | 1 | 521 | 3552 | 4198 | ja |
| 62 | 8 11 13 14 15 16 | 6 | 299094 | 0 | 12 | 0 | 0 | 0 | 0 | 0 | ja |
| 63 | 4 10 11 12 15 17 | 12 | 485868 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | ja |
| 64 | 7 9 10 13 15 17 | 12 | 493380 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | ja |
| 65 | 9 10 12 13 15 17 | 6 | 635754 | 0 | 12 | 0 | 0 | 0 | 0 | 0 | ja |
| 66 | 4 11 12 13 15 17 | 12 | 419052 | 8562 | 6 | 1427 | 1 | 1977 | 13724 | 87803 | ja |
| 67 | 4 10 11 14 15 17 | 12 | 255456 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | ja |
| 68 | 7 10 11 14 15 17 | 12 | 247962 | 750 | 6 | 125 | 1 | 1216 | 8361 | 14075 | ja |
| 69 | 4 6 10 12 17 18 | 6 | 503538 | 0 | 12 | 0 | 0 | 0 | 0 | 0 | ja |
| 70 | 3 4 12 13 17 18 | 6 | 393744 | 13230 | 12 | 1113 | 1 | 2178 | 14916 | 80162 | ja |
| 71 | 4 6 12 13 17 18 | 12 | 315468 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | ja |
| 72 | 4 6 13 14 17 18 | 3 | 269208 | 828 | 24 | 39 | 1 | 1023 | 6913 | 7567 | ja |
| 73 | 7 13 14 15 17 18 | 12 | 1155420 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | ja |
| 74 | 6 8 10 16 18 19 | 4 | 1188240 | 0 | 18 | 0 | 0 | 0 | 0 | 0 | ja |
| Σ | | 751 | 15676170 | 2275716 | | 329383 | 101 | 207091 | 1435200 | 13835021 | 74 von 74 |
