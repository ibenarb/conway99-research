# 63 übereinstimmende Außenzeilen genügen

**Satz.** Seien A und B zwei vollständige Adjazenzmatrizen eines srg(99,14,1,2), gegebenenfalls von zwei verschiedenen Graphen. Wurzel, Partnerpaare einschließlich ihrer Enden und die daraus folgenden Außenadressen seien fest identifiziert. Dann sind die Matrizen gleich oder sie unterscheiden sich an mindestens **22 Außenzeilen** und **72 ungeordneten Außenpaaren**. Die beiden Schranken müssen nicht gleichzeitig scharf sein. Insbesondere erzwingen 63 übereinstimmende vollständige Außenzeilen die Gleichheit. Die Voraussetzungen betreffen vollständige Graphen. Für L+N allein fehlen die Paargleichungen auf disjunkten Außenadressen.

## Warum der unveränderte Rand die Abweichungen ausgleichen muss

Setze H=A−B. Sein Träger liegt im Außenblock. Sei T die Menge seiner nichtverschwindenden Zeilen und t ihre Anzahl. Weil H symmetrisch ist, liegt der gesamte Träger in T×T. Die beiden SRG-Gleichungen liefern

    AH + HB = A² − B² = −H.

Für jede Ecke v außerhalb von T gilt deshalb die Vektorgleichung Σ_{u∈N_A(v)∩T} H_u = 0, wobei H_u die ganze Zeile u bezeichnet. Insbesondere trifft kein Außenstehender T in genau einer Ecke.

Die Änderungen in Zeile i∈T bestehen aus r_i Einsern, die verschwinden, und ebenso vielen, die hinzukommen. Das folgt aus Grad 14. Es gilt r_i≥2. Bei genau einer Kante je Vorzeichen müssten die beiden geänderten Außenadressen wegen der Randgleichung an allen 14 Labels dieselben zwei Labels tragen. Damit wären sie dieselbe Ecke. Sei r das Minimum der r_i. Die Zahl m der geänderten ungeordneten Außenpaare erfüllt m=Σ_{i∈T}r_i≥rt.

## Erste Zählung für eine minimal geänderte Zeile

Wähle i mit r_i=r und bezeichne die Stellen beider Vorzeichen mit P bzw. Q. Setze U=P∪Q, also |U|=2r. Für v außerhalb von T ist |N_A(v)∩P|=|N_A(v)∩Q|=:j_v. Über alle Paare p∈P und q∈Q gibt es höchstens 2r² gemeinsame Nachbarn mit Vielfachheiten. Davon verbrauchen die Ecken außerhalb von T bereits Σ j_v². Somit ist Σ j_v≤2r².

Für d_v=|N_A(v)∩U| gilt Σ_v d_v=28r. Außerhalb von T ist d_v=2j_v. Also liegt die Summe S=Σ_{v∈T}d_v bei mindestens 28r−4r². Andererseits ist die Gesamtzahl der Paare von U mit einem gemeinsamen Nachbarn höchstens 2·binom(2r,2). Für gerade d≥0 gilt binom(d,2)≥d/2, für jedes ganzzahlige d≥0 gilt binom(d,2)≥d−1. Auf den beiden Teilen angewendet ergibt das

    2·binom(2r,2) ≥ (28r−S)/2 + S−t.

Zusammen folgt **t≥6r(5−r)**. Für r=2,3,4 ergeben sich t≥36,36,24.

## Zweite Zählung für r≥3

Verschiedene Zeilen von H in T können jetzt nicht identisch sein. Gleiche positive Einträge würden zwei Ecken mindestens drei gemeinsame Nachbarn in A geben. Jede dieser Zeilen hat deshalb höchstens eine entgegengesetzte Zeile in T. Ein Außenstehender mit genau zwei Nachbarn in T muss nach der Randgleichung ein solches Gegenpaar treffen. Jedes Gegenpaar hat höchstens zwei gemeinsame Nachbarn. Insgesamt gibt es somit höchstens 2·floor(t/2)≤t Außenstehende mit genau zwei Nachbarn in T.

Setze diesmal d_v=|N_A(v)∩T| und e=|E(A[T])|. Weil ein benachbartes Paar genau einen und ein nichtbenachbartes Paar genau zwei gemeinsame Nachbarn besitzt, gilt die exakte Identität

    Σ_v binom(d_v,2) = t(t−1)−e.

Außerhalb von T ist d_v entweder null, zwei oder mindestens drei. Dort ist binom(d_v,2)≥d_v−1_{d_v=2}. Die Außensumme ist daher mindestens 14t−2e−t. Einsetzen und 2e=Σ_{v∈T}d_v ergeben

    t(t−14) ≥ Σ_{v∈T} d_v(d_v−2)/2 ≥ t·r(r−2)/2.

Im letzten Schritt ist d_v≥r_v≥r, denn alle in A vorhandenen, in B fehlenden Nachbarn von v liegen in T. Folglich ist t≥ceil(14+r(r−2)/2).

| Kleinste Zahl r von Änderungen je Vorzeichen | Untergrenze t | Untergrenze m |
|---|---:|---:|
| 2 | 36 | 72 |
| 3 | 36 | 108 |
| 4 | 24 | 96 |
| 5 | 22 | 110 |
| mindestens 6 | 26 | 156 |

Jede mögliche Zeile fällt unter eine der fünf Zeilen der Tabelle. Bei 63 übereinstimmenden Zeilen bleiben höchstens 21 veränderliche Zeilen. Das schließt jede Abweichung aus. Übereinstimmung ganzer Zeilen umfasst ihre Einträge zu **allen** 84 Außenadressen. Der gemeinsame induzierte Block zweier Wurzeln liefert davon zunächst nur die Einträge innerhalb dieses Blocks.

