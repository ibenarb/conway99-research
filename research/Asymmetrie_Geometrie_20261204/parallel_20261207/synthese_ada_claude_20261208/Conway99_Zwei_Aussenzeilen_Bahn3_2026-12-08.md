# Conway 99 – Zwei Außenzeilen zugleich in Bahn 3, Profil (0,1,0): offen bei 18 Zeilen, entschieden bis 16

Stand: 8. Dezember 2026. Auftrag: `00_AUFTRAG.md` aus `Conway99_Claude_Zwei_Aussenzeilen_20261208.zip` (SHA-256 `e95f7aa8…3e7a`, alle elf Prüfsummen des Pakets stimmen).

Kennzeichnung: **[bewiesen]** Handbeweis · **[Zertifikat]** ganzzahliges Zertifikat, unabhängig exakt nachgerechnet · **[Kontrolle]** eigene endliche Rechnung, Programm liegt bei · **[Vermutung]**.

## 0. Ergebnis

**Die Entscheidungsfrage ist offen.** Für die 18 Zeilen (x, Labels 0 bis 8, die sechs markierten Adressen, X(1,9) und X(2,9), Profil (0,1,0), sechs Außenzeilen frei) habe ich weder einen Zeugen noch einen Beweis. gluecard4 blieb in 4.001.344 Konflikten ohne Entscheidung.

Was entschieden ist:

1. **Modellkontrolle bestanden [Kontrolle].** Mit den sechs Außenzeilen des alten Zeugen fest ist die Zeile X(2,9) in meinem Modell unerfüllbar (98 Konflikte), die Zeile X(1,9) erfüllbar. Das ist der Befund der Gegenprüfung.
2. **Beide Zeilen zugleich sind bis 16 exakte Zeilen verträglich [Kontrolle, Zeugen liegen bei].** Mit x, den Labels 0 bis 6, den sechs markierten Adressen, X(1,9) und X(2,9) gibt es Belegungen im Profil (0,1,0), vom separaten Prüfer nachgezählt. Das gilt auch dann, wenn **X(2,9) selbst der Partner ist, der w′ sieht**, also in genau der Lage, an der der alte Zeuge scheitert. Der Fehlschlag dort lag an seinen sechs festen Zeilen, nicht an der Lage von X(2,9).
3. **Ab 17 Zeilen ist jede Variante offen, die ich versucht habe [Kontrolle]:** Labels 0 bis 7 mit beiden neuen Zeilen; Labels 0 bis 8 mit nur einer der beiden; und, aus dem Vorbericht, Labels 0 bis 9 ohne neue Zeile. Die Grenze liegt bei der Zahl der exakten Zeilen, nicht bei diesen beiden Adressen.
4. **Lage der beiden neuen Adressen [Zertifikat].** Nach den Zeilen der acht markierten Adressen und dem Profil gibt es 70 Zweige dafür, was X(1,9) und X(2,9) von den sechs sehen und ob sie benachbart sind. 18 Zweige sind mit ganzzahligem Zertifikat ausgeschlossen (in allen sind die beiden benachbart), in den übrigen 52 gibt es ganzzahlige Spalten der acht markierten Adressen.
5. **Wo die Schwierigkeit sitzt [Kontrolle].** Sind die acht markierten Spalten gewählt, ist der Rest ein rein lineares 0/1-System. Reell ist es lösbar. Ganzzahlig haben es drei Löser und eine lokale Suche nicht gelöst (Abschnitt 5).

**Reichweite.** Kein Muster ist ein srg(99,14,1,2). Die Zeugen mit 16 Zeilen zeigen lokale Verträglichkeit dieser 16 Zeilen und nichts über 18. Die elf Kombinationen aus Bahn und Profil bleiben alle offen. Eine Symmetriebrechung habe ich für keine Aussage benutzt.

---

## 1. Modell und was variabel ist

`modell18.py` baut eine gemeinsame symmetrische 0/1-Adjazenzmatrix im festen Wurzelrahmen: eine Variable je Paar von Adressen (3.486, Nummern wie im Vollmodell), dazu Hilfsvariablen für die Paargleichungen. Fest und ohne Variable sind nur x zu den Labels, Label zu Partner und X_{a,b} zu seinen Labels.

- **Normalform (14 Einheiten):** yz, uv, yw, zw, uw, uw′, vw′ sind Kanten; yu, yv, zu, zv, vw, yw′, zw′ sind keine. Mit y = X(0,2), z = X(1,3), u = X(0,3), v = X(1,2), w = X(4,6), w′ = X(5,7).
- **Profil (0,1,0):** keine gemischte Adresse der Scheiben 1, 2 sieht zugleich v und w; genau eine gemischte Adresse sieht y und w′ (Scheiben 0, 2) oder z und w′ (Scheiben 1, 3); keine gemischte Adresse der Scheiben 1, 2 sieht zugleich w und w′. Bei exakten Zeilen der sechs ist das nach Lemma A und B der Falltabelle dasselbe wie a₂ = 0, b₂ = 1, γ = 0. Der Prüfer zählt das Profil unabhängig davon nach der Definition.
- **Exakte Zeilen:** für ein Label alle 84 Scheibenzahlen; für eine Adresse ihre 14 Scheibenzahlen und die Zahl gemeinsamer Nachbarn mit jeder der 83 anderen Adressen. Die Zeile von x gilt durch die Adressen von selbst.
- **Variabel** sind alle Außenkanten, auch alle Einträge der sechs markierten Zeilen außer den 14 Einheiten. Es gibt keine weiteren Festlegungen.

**Jeder vollständige Graph des Unterfalls erfüllt das Modell [bewiesen]:** Die Normalform ist eine Umbenennung im Wurzelrahmen (Falltabelle, Abschnitt 1), das Profil ist seine Definition, und jede verlangte Zeile ist eine Teilmenge der Gleichungen A² + A = 12I + 2J.

Für die 18 Zeilen des Auftrags schreibt `modell18.py --cnf` eine Formel mit 246.775 Variablen und 554.845 Klauseln, SHA-256 `1477b247…bb69` (Kardinalitäten als Zählerschaltung). Sie liegt wegen ihrer Größe nicht bei.

## 2. Kontrolle am festen Zeugen

**[Kontrolle]** Mit den sechs Außenzeilen von `fall2_b3_a0_b1_g0_0_8.json` als Einheiten:

| verlangte neue Zeile | exakte Labelzeilen | Ergebnis |
|---|---|---|
| X(2,9) | 0 bis 3 | UNSAT, 98 Konflikte |
| X(2,9) | 0 bis 8 | UNSAT, 98 Konflikte |
| X(1,9) | 0 bis 3 | SAT, 49 Konflikte |

Das stimmt mit `GEGENPRUEFUNG.md` überein. `beleg_x29.py`, `symmetrie_x29.py`, `gegenprobe.py`, `x29.cnf` und `x29.rup` habe ich gelesen, nicht ausgeführt.

## 3. Die 70 Zweige für X(1,9) und X(2,9)

Sei p = X(1,9), q = X(2,9).

**[bewiesen]** Aus den Zeilen von y, z, u, v, p, q und dem Profil folgt: p sieht von den sechs nichts, oder z, oder v, oder w, oder w′, oder z und w′; q sieht nichts, oder y, oder v, oder w, oder w′, oder y und w′. Begründung für p: y und u haben in S₁ je genau einen Nachbarn (z bzw. v), also p ≁ y, u. p hat in S₁ genau einen Nachbarn, sieht also höchstens einen von z, v. p ~ z, w gäbe ein zweites Dreieck über zw; p ~ v, w′ eines über vw′. p ~ v, w wäre a₂ = 1, p ~ w, w′ wäre γ = 1. Für q ebenso mit y statt z. Sieht p beide, z und w′, so ist p der Partner des Profils; ebenso q mit y und w′; beide zugleich wäre b₂ = 2. Mit p ~ q oder nicht sind das 6 · 6 · 2 − 2 = **70 Zweige**.

**[Zertifikat]** `acht_lp.py` löst je Zweig das Musterprogramm mit acht markierten Adressen (76 Adressen × 256 Muster, dazu die drei Profilzeilen). **18 Zweige sind unlösbar**, jeder mit ganzzahligem Zertifikat; `pruefe_acht.py` (unabhängig, nur Standardbibliothek) bestätigt alle 18 und weist dieselben Gewichte an einem lösbaren Zweig zurück. In allen 18 ist p ~ q:

| p sieht | q sieht, mit p ~ q ausgeschlossen |
|---|---|
| z | y; v; w; y und w′ |
| v | y; v; w′; y und w′ |
| w | y; w; y und w′ |
| w′ | v; w′; y und w′ |
| z und w′ | y; v; w; w′ |

**[Kontrolle]** In den übrigen **52 Zweigen** findet CP-SAT ganzzahlige Spalten der acht markierten Adressen, die außerdem für jede andere Adresse zulässig sind (`phase1_tabelle.py`). Auf dieser Stufe ist also nichts weiter auszuschließen; insbesondere ist der Zweig „q ist der Partner, p sieht nichts, p ≁ q“ lösbar. Die 13 Einheiten je Zweig in Office-Zählung stehen in `aus/zweige.json`.

## 4. Zeilenleiter mit beiden neuen Zeilen

Immer exakt: x, y, z, u, v, w, w′, X(1,9), X(2,9); dazu die genannten Labels. gluecard4, ohne Suchsymmetrie, sechs markierte Zeilen frei. „SAT“ heißt: Kantenliste liegt bei und besteht `pruefe18.py`.

| exakte Zeilen | Labels | ohne weitere Vorgabe | mit X(2,9) als Partner, der w′ sieht |
|---:|---|---|---|
| 13 | 0 bis 3 | SAT (3.724 Konflikte) | – |
| 15 | 0 bis 5 | SAT (6.891) | SAT (9.457) |
| **16** | 0 bis 6 | **SAT (483.416)** | **SAT (329.003)** |
| 17 | 0 bis 7 | offen (592.052; mit Startwerten aus dem 16er-Muster 1.712.126) | – |
| 18 | 0 bis 8 | **offen (4.001.344)** | – |

Zum Vergleich, eine einzige neue Zeile zu den 16 alten (Labels 0 bis 8, 17 Zeilen): mit X(1,9) allein offen nach 1.000.048 Konflikten, mit X(2,9) allein offen nach 1.000.049.

**Was der Prüfer nachzählt.** `pruefe18.py <zeuge.json> [letztes Label]` baut den Graphen aus der Kantenliste, prüft die Normalform, zählt a₂, b₂, c\* und γ nach der Definition und prüft für jede verlangte Zeile den Grad 14 und die gemeinsamen Nachbarn mit **jeder** der 98 anderen Ecken. Für die 16 Zeilen sind das 1.448 ungeordnete Paare, für die 18 des Auftrags 1.611. Ohne zweites Argument prüft er die 18 Zeilen; die 16er-Zeugen weist er dann erwartungsgemäß zurück. Im Zeugen ohne Vorgabe ist X(2,13) der Partner, der w′ sieht; im anderen X(2,9).

**Suchhilfen, die nichts brachten [Kontrolle].** Verlangt man Invarianz unter dem Tausch der Achsen 2 und 3 oder der Achsen 5 und 6, ist schon das alte 16-Zeilen-System unerfüllbar (11.553 bzw. 147 Konflikte). Das sagt nur, dass es keine so symmetrischen Zeugen gibt. Die Umbenennung (0 3)(1 2) kommt als Suchhilfe nicht in Frage: Sie vertauscht die möglichen Partner, und b₂ = 1 verlangt genau einen.

## 5. Zerlegung in zwei Phasen

Die Paargleichungen einer markierten Zeile e mit einer anderen Adresse r lauten: Die Zahl der Nachbarn von r in N(e) ist vorgeschrieben. Sind die Spalten der acht markierten Adressen fest, ist N(e) bekannt. Dann ist **der ganze Rest linear**: Für jede der 76 übrigen Adressen ist die Zahl ihrer Nachbarn in 17 Klassen vorgeschrieben, den neun Scheiben der Labels 0 bis 8 und den acht Nachbarschaften. Das sind 1.292 Gleichungen über 2.850 Kantenvariablen, ohne Hilfsvariablen (`zweiphasen.py`).

**[Kontrolle]** Für eine Phase-1-Lösung im Zweig „p, q sehen nichts, p ≁ q“:

| Verfahren für den Rest | Ergebnis |
|---|---|
| lineares Programm (ohne Ganzzahligkeit, Innere-Punkte-Verfahren) | lösbar, 0,3 s (das duale Simplexverfahren kam in 120 s nicht ans Ende) |
| CP-SAT | offen nach 150 s (zwei Phase-1-Lösungen) |
| gluecard4 mit nativen Kardinalitäten | offen nach 1.500.743 Konflikten |
| HiGHS, ganzzahlig | offen nach 200 s |
| lokale Suche (Tabu, 1,5 Millionen Schritte) | kleinste Abweichung 81 bei Sollsumme 1.884 |
| lokale Suche aus dem 16er-Zeugen heraus, Label 7 dazu | Start 70, kleinste Abweichung 40 |

Das Restsystem ist reell lösbar und ganzzahlig schwer. Die acht markierten Zeilen selbst sind es nicht: Phase 1 braucht 0,3 s. Das passt zu Abschnitt 4: Die Schwierigkeit kommt aus dem Zusammenspiel der Labelzeilen mit den Nachbarschaften, nicht aus X(1,9) und X(2,9).

## 6. Einordnung und Vorschläge

- **[Vermutung]** Ich sehe kein Anzeichen dafür, dass gerade diese beiden Zeilen ein Hindernis sind: Bei 16 Zeilen sind sie in beiden Lagen verträglich, die acht Spalten sind in 52 Zweigen ganzzahlig lösbar, und die 17er-Stufe ist auch ohne sie offen. Ein Ausschluss von Bahn 3, Profil (0,1,0), ist auf diesem Weg nicht zu erwarten. Bewiesen ist das nicht.
- **Für einen stärkeren Rechner:** Die Formel der 18 Zeilen lässt sich mit `modell18.py --cnf` erzeugen (Prüfsumme oben). Als Würfel eignen sich die 52 Zweige aus `aus/zweige.json`; die 18 ausgeschlossenen brauchen nicht gerechnet zu werden. Ein SAT-Ergebnis prüft `pruefe18.py` ohne zweites Argument.
- **Der alte Einzelzeugenbefund** bleibt, was er war: ein Ausschluss von sechs konkreten Zeilen. Er überträgt sich nicht auf die Lage „X(2,9) ist der Partner“, denn diese Lage hat einen 16-Zeilen-Zeugen mit beiden neuen Zeilen.
- **Die Zwei-Phasen-Form** ist für weitere Versuche die handlichere Instanz: 2.850 Variablen, 1.292 Kardinalitätsgleichungen, keine Gatter. Wer dafür ein gutes Verfahren hat (etwa für Graphen mit vorgeschriebenen Graden in überlappenden Klassen), bekommt mit allen 14 Labels gleich 23 exakte Zeilen.

## 7. Beilagen

`Conway99_Zwei_Aussenzeilen_Beilagen_2026-12-08.zip`:

- `modell18.py`, `l3_teilsystem.py` – Modellgenerator (pysat; DIMACS-Ausgabe mit `--cnf`).
- `pruefe18.py` – separater Prüfer für Zeugen (nur Standardbibliothek). `pruefe_acht.py` – unabhängiger Prüfer der 18 Zertifikate.
- `acht_lp.py`, `siebte.py` – Musterprogramm mit acht markierten Adressen. `phase1_tabelle.py`, `zweige.py` – ganzzahlige Spalten und Einheiten der Zweige.
- `zweiphasen.py`, `lp2.py`, `milp2.py`, `lokal2.py`, `lokal_start.py` – Zerlegung in zwei Phasen und die Verfahren für den Rest.
- `aus/` – Zeugen der Zwischenstufen (`leiter_0-6_pq.json`, `f29_0-6.json` und die kleineren), Statusdateien der offenen Läufe, `acht_tabelle.json`, `acht_zertifikate.json`, `phase1_tabelle.json`, `zweige.json`.
- `BERICHT.md`, `LIESMICH.md`, `SHA256SUMS`.

Das Notizbuch `Conway99_Zwei_Aussenzeilen_Belege_2026-12-08.ipynb` enthält die auswertenden Läufe. Die Läufe für das lineare Programm, HiGHS und gluecard4 in Phase 2 haben nur auf die Konsole geschrieben; ihre Aufrufe stehen in `LIESMICH.md`.

Reproduzierbarer Prüfaufruf für die schärfste entschiedene Stufe:

    python3 -I pruefe18.py aus/leiter_0-6_pq.json 6
    python3 -I pruefe18.py aus/f29_0-6.json 6
    python3 -I pruefe_acht.py aus/acht_zertifikate.json
