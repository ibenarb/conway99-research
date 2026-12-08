# Conway 99 – Doppeldiagonale, Strukturfall II: gekoppelte Zählung, siebte Ecke, Falltabelle mit Zertifikaten

Stand: 8. Dezember 2026. Auftrag: `00_AUFTRAG.md` aus `Conway99_Claude_Dreifachspitze_20261208.zip` (SHA-256 `b4ac9be3…269d`, alle neun Prüfsummen des Pakets stimmen; die drei beigelegten Vorgängerdateien sind bytegleich mit meinen Originalen).

Kennzeichnung: **[bewiesen]** Handbeweis aus den Graphaxiomen · **[Zertifikat]** ganzzahliges Zertifikat, von einem unabhängigen Prüfer exakt nachgerechnet · **[Kontrolle]** eigene endliche Rechnung, Programm liegt bei · **[Vermutung]**.

## 0. Ergebnis

**Strukturfall II ist nicht ausgeschlossen, aber er ist auf elf Unterfälle zusammengeschrumpft.** Von den zwölf ganzzahligen Mustern der gekoppelten Zählung bleiben drei, in den Bahnen 1 und 2 nur eines.

1. **[bewiesen] Die Spitzen.** w und w′ sind nicht benachbart. Neben u haben sie genau einen weiteren gemeinsamen Nachbarn c\*, und c\* sieht keinen Zellpunkt.
2. **[bewiesen] Kopplungsungleichung:** a₂ + b₂ + γ ≤ 3. Dabei ist a₂ die Zahl der F-Partner von v, die w sehen, b₂ die Zahl der F-Partner von y und z, die w′ sehen, und γ = 1 genau dann, wenn c\* ein Label oder eine Adresse mit einem Label der Zelle ist. Ω(S) = 4 und Ω(S′) = 8 sind für sich Identitäten; erst Ω(S ∪ S′) = 3 schneidet (Abschnitt 2). Für diese drei Kennzahlen steckt in den Zeilen der elf Ecken von U genau das und eine Verschärfung für die Bahnen 1 und 2: Alles andere ist mit Zertifikat ausgeschlossen, und was bleibt, hat Zeilenmuster (Abschnitt 4a).
3. **[bewiesen] Eine siebte Ecke schneidet viel schärfer** (Abschnitt 3). Mit dem Grad einer einzigen weiteren Ecke folgt:
   - **a₂ = 0.** Der zweite gemeinsame Nachbar von v und w ist nie ein F-Partner von v.
   - **b₂ ≤ 1**, und **b₂ = 1 nur mit γ = 0.**
   - **In den Bahnen 1 und 2 (gemeinsames Label von w und w′) ist b₂ = 0.**
4. **Falltabelle.** Es bleiben (a₂, b₂, γ) = (0,0,0), (0,0,1), (0,1,0) in den Bahnen 3, 4, 5 und (0,0,1) in den Bahnen 1, 2: **elf Unterfälle**. **[Kontrolle]** Für jeden liegen Muster mit 15 und mit 16 exakten Zeilen bei (x, Labels 0 bis 7 bzw. 0 bis 8, y, z, u, v, w, w′), vom eigenen Prüfer bestätigt.
5. **[Kontrolle: vollständige Aufzählung]** Die Zusatzmarkierung u teilt keine der fünf Bahnen. Der Stabilisator sinkt von 384 auf 192, die Bahnen bleiben 2, 12, 1, 12, 12.
6. **Gegenproben.** An den fünf Typ-II-Zeugen des Vorberichts gelten alle Gleichungen der Zählung, außer denen, die den Grad derjenigen Spitze benutzen, deren Zeile dort nicht exakt ist (Abschnitt 5).
7. **Erste offene Bedingung.** In der Zeilenleiter die Zeile des Labels 9 zu den 16 exakten Zeilen: In allen fünf Bahnen blieb sie in 1,5 Millionen Konflikten offen. Bei den markierten Mengen ist die Zeile einer siebten Adresse die erste Bedingung, die überhaupt schneidet; mit acht markierten Adressen (m_u und t zugleich) bleiben je Bahn 43 bis 57 Prozent der Namenpaare lösbar, keine Bahn fällt (Abschnitte 4 und 6).

**Reichweite.** Kein Muster ist ein srg(99,14,1,2). „Besteht“ heißt: nicht widerlegt durch die genannten Zeilen. Für zwei Diagonalen mit verschiedenen Spitzen folgt kein Verbot, in keinem der beiden Strukturfälle (Abschnitt 7).

**Methodisch neu** ist das Musterprogramm aus Abschnitt 4: Für jede markierte Eckenmenge wird die Frage „lassen ihre Zeilen das zu?“ ein lineares Programm mit ganzzahligem, ohne Löser nachrechenbarem Zertifikat. Es hat die Sätze aus Abschnitt 3 gefunden; die Handbeweise sind danach geschrieben.

---

## 1. Normalform und Bahnen

y = X_{0,2}, z = X_{1,3}, u = X_{0,3}, v = X_{1,2}; yz und uv sind Kanten, die vier Seiten fehlen. w = X_{4,6} ist die Spitze von yz mit w ~ u und w ≁ v; w′ ist die Spitze von uv mit w′ ≁ y, z. Z₅ sind die 40 Adressen ohne Label der Zelle, „gemischt“ heißen die 40 Adressen X_{a,b} mit a ≤ 3 < b. F_a(e) ist der Partner von e im Dreieck über dem Label a.

K = {x; 0, 1, 2, 3; y, z, u, v}, S = K ∪ {w}, S′ = K ∪ {w′}, U = S ∪ S′. Für eine Ecke r außerhalb von U sei k(r) die Zahl ihrer Nachbarn in K, α(r) = [r ~ w], α′(r) = [r ~ w′].

**Bahnen [Kontrolle: `bahnen_u.py`, alle 645.120 Umbenennungen aufgezählt].** Die Umbenennungen, die w, die Menge {y, z} und die Menge {u, v} erhalten, bilden eine Gruppe der Ordnung 384. Verlangt man zusätzlich, dass u fest bleibt, sind es 192. Beide Gruppen wirken auf den 39 möglichen w′ mit denselben 96 Permutationen: Die verlorene Hälfte unterscheidet sich nur auf den Achsen der Zelle. Die Bahnen bleiben

| Bahn | Vertreter w′ | Größe | Lage zu w = X_{4,6} |
|---:|---|---:|---|
| 1 | X_{4,7} | 2 | gleiche Achsen, ein gemeinsames Label |
| 2 | X_{4,8} | 12 | ein gemeinsames Label |
| 3 | X_{5,7} | 1 | beide Partnerlabels |
| 4 | X_{5,8} | 12 | ein Partnerlabel |
| 5 | X_{8,10} | 12 | zwei neue Achsen |

**Verhältnis zur alten Blatttabelle [Kontrolle: `wuerfel.py`].** Im alten Blatt b (w Spitze von yz, w′ Spitze von uv) gibt es fünf Lagen von (wu, wv, w′y, w′z): 0000 ist Fall I; 1000, 0100, 0010, 0001 sind Fall II. Andere gibt es nach Lemma 2 und 3 des Vorberichts nicht. Für jedes Blatt gibt es eine Umbenennung, die das Blatt festhält und 1000 mit 0100 sowie 0010 mit 0001 vertauscht, und eine, die die Diagonalen tauscht, das Blatt festhält und 0010 in 1000 überführt. Je Blatt genügen also zwei Würfel: Fall I und Fall II in der Normalform dieses Berichts. Die Einheiten stehen in `aus/wuerfel.json`.

## 2. Die gekoppelte Zählung

### 2a. Die 88 Ecken außerhalb von U nach ihrer Nachbarzahl in K

**Lemma A [bewiesen].** Außerhalb von U haben genau 9 Ecken k = 0, 69 Ecken k = 1 und 10 Ecken k = 2; k ≥ 3 kommt nicht vor. Im Einzelnen:

- Die zehn Labels 4, …, 13 haben k = 1 (über x).
- Eine gemischte Adresse sieht ihr Label aus 0, …, 3. Einen Zellpunkt e sieht sie nur als F-Partner F_a(e) mit a ∈ e, denn in der Scheibe eines Labels a mit a′ ∈ e hat e genau einen Nachbarn, und das ist sein Diagonalpartner. Die acht F-Partner F₀(y), F₂(y), F₁(z), F₃(z), F₀(u), F₃(u), F₁(v), F₂(v) sind verschieden und haben k = 2; die übrigen 32 gemischten Adressen haben k = 1.
- In Z₅ ohne w, w′ sehen genau zwei Adressen zwei Zellpunkte: die Seitenverbinder m₁ von (y, v) und m₂ von (z, v). Die Seiten (y, u) und (z, u) verbindet w selbst. 27 Adressen sehen einen Zellpunkt, 9 keinen („blinde“ Adressen).

Die zehn Ecken mit k = 2 sind also die acht F-Partner und m₁, m₂. Das sind zugleich alle gemeinsamen Nachbarn von Paaren aus K außerhalb von U: Σ C(k, 2) = 10.

### 2b. Die Nachbarn der beiden Spitzen

**Lemma B [bewiesen].** (i) w ≁ w′: Sonst hätte die Kante u w′ die zwei gemeinsamen Nachbarn v und w.
(ii) w hat elf Nachbarn außerhalb von U: die Labels 4 und 6; je eine gemischte Adresse s₁ in S₁ und s₂ in S₂ (in S₀ und S₃ sind die zwei Nachbarn von w schon y, u bzw. z, u); sieben Adressen in Z₅.
(iii) Von diesen sieht keine y oder z (zweites Dreieck über yw oder zw). u sieht genau eine: die dritte Ecke m_u des Dreiecks über uw; sie liegt in Z₅ und hat k = 1. v sieht genau eine: den zweiten gemeinsamen Nachbarn t von v und w. Entweder liegt t in Z₅ (k = 1), oder t ist s₁ = F₁(v) oder s₂ = F₂(v) (k = 2). Also **a₂ := Zahl der Nachbarn von w mit k = 2 ∈ {0, 1}**, und w hat 6 − 2a₂ Nachbarn mit k = 1 und 5 + a₂ blinde Nachbarn.
(iv) w′ = X_{c,d} hat zwölf Nachbarn außerhalb von U: die Labels c, d; je eine gemischte Adresse s′₀, s′₁, s′₂, s′₃ in den vier Scheiben der Zelle; sechs Adressen in Z₅. Keine sieht u oder v. y und w′ haben zwei gemeinsame Nachbarn, alle außerhalb von U; ebenso z und w′. Ein solcher ist gemischt genau dann, wenn er einer der F-Partner F₀(y), F₂(y), F₁(z), F₃(z) ist. **b₂ := Zahl der Nachbarn von w′ mit k = 2** ist die Zahl dieser Treffer; w′ hat 10 − 2b₂ Nachbarn mit k = 1 und 2 + b₂ blinde Nachbarn.
(v) w und w′ haben neben u genau einen gemeinsamen Nachbarn c\*. c\* sieht keinen Zellpunkt (jeder Zellpunkt ergäbe ein zweites Dreieck über einer Kante zu w oder w′). Also k(c\*) ≤ 1; setze **γ := k(c\*)**. Es ist γ = 1 genau dann, wenn c\* ein gemeinsames Label von w und w′ ist oder c\* = s₁ = s′₁ oder c\* = s₂ = s′₂. Haben w und w′ ein gemeinsames Label, so ist c\* dieses Label.
(vi) F₀(u), F₃(u), m₁, m₂ sehen weder w noch w′.

### 2c. Was getrennt und was gekoppelt herauskommt

Die Sonderbeiträge: w′ liegt außerhalb von S und hat dort zwei Nachbarn (u, v), trägt zu Ω(S) also nichts bei. w liegt außerhalb von S′ und hat dort drei Nachbarn (y, z, u), trägt zu Ω(S′) also 1 bei.

- Ω(S) = (blinde Ecken, die w nicht sieht) + (Ecken mit k = 2, die w sieht) = (9 − 5 − a₂) + a₂ = **4**, für jedes a₂.
- Ω(S′) = 1 + (9 − 2 − b₂) + b₂ = **8**, für jedes b₂.
- Ω(U) = (blinde Ecken, die weder w noch w′ sieht) + a₂ + b₂ + γ = **3**.

**Satz K [bewiesen].** Die Zahl der blinden Adressen, die weder w noch w′ sieht, ist n₀₀₀ = 9 − (5 + a₂) − (2 + b₂) + (1 − γ) = 3 − a₂ − b₂ − γ. Also a₂ + b₂ + γ ≤ 3.

Getrennt wäre b₂ bis 4 möglich. Die Kopplung entsteht allein dadurch, dass w und w′ sich in die neun blinden Adressen teilen müssen und dort höchstens c\* gemeinsam haben.

**Alle ganzzahligen Muster [Kontrolle: `ganzzahlige_muster.py`].** Mit n_{kαα′} als Zahl der Ecken des Typs (k, α, α′) hat das Gleichungssystem (Klassengrößen 9, 69, 10; Σα = 11; Σα′ = 12; Σkα = 6; Σkα′ = 10; Σαα′ = 1) zusammen mit a₂ ≤ 1 und n₂₁₁ = 0 genau zwölf Lösungen, je eine für jedes (a₂, b₂, γ) mit a₂, γ ∈ {0, 1} und a₂ + b₂ + γ ≤ 3. In jeder haben 85 der 88 äußeren Ecken genau einen oder zwei Nachbarn in U; die übrigen drei haben keinen (n₀₀₀ Stück) oder drei (a₂ + b₂ + γ Stück). Die drei Muster, die Abschnitt 3 übrig lässt:

| a₂ | b₂ | γ | n₀₀₀ n₀₁₀ n₀₀₁ n₀₁₁ | n₁₀₀ n₁₁₀ n₁₀₁ n₁₁₁ | n₂₀₀ n₂₁₀ n₂₀₁ | Nachbarn in U: N₀ N₁ N₂ N₃ | Bahnen |
|---:|---:|---:|---|---|---|---|---|
| 0 | 0 | 0 | 3 4 1 1 | 53 6 10 0 | 10 0 0 | 3 58 27 0 | 3, 4, 5 |
| 0 | 0 | 1 | 2 5 2 0 | 54 5 9 1 | 10 0 0 | 2 61 24 1 | 1, 2, 3, 4, 5 |
| 0 | 1 | 0 | 2 4 2 1 | 55 6 8 0 | 9 0 1 | 2 61 24 1 | 3, 4, 5 |

Alle zwölf stehen in der Ausgabe von `ganzzahlige_muster.py`.

## 3. Eine siebte Ecke

Die Sätze dieses Abschnitts benutzen außer den Zeilen von U den **Grad einer weiteren Ecke r**. Das ist der Schritt, den Zeilenmuster mit exakten Zeilen nur für U nicht sehen.

**Formel [bewiesen].** Hat r ∉ U in U die Nachbarmenge D mit d Elementen, so ist

  Ω(U ∪ {r}) = 10 + d − C(d, 2) − Σ_{c ∈ D} Grad_U(c),

mit Grad_U = 4 für x, die Labels 0, 1, 2, 3 und y, z, v; 5 für u; 3 für w; 2 für w′. (Aus Ω = s² − 16s + 99 + e − p mit s = 12, e = 21 + d, p = 62 + C(d, 2) + Σ_D Grad_U.)

**Satz M1 [bewiesen]: a₂ = 0.** Wäre t = F₁(v), so wäre D = {1, v, w}: t sieht sein Label 1, seinen F-Partner v und w, sonst nichts in U (y und u haben in S₁ nur z bzw. v als Nachbarn; z hat dort seinen eigenen F-Partner; w′ ergäbe ein zweites Dreieck über v w′). Dann ist Ω(U ∪ {t}) = 10 + 3 − 3 − (4 + 4 + 3) = **−1**, gegen Lemma 1 des Vorberichts. Ebenso für t = F₂(v). Der zweite gemeinsame Nachbar von v und w liegt also in Z₅ und sieht in U nur v und w. ∎

**Satz M2 [bewiesen]: b₂ ≤ 1, und b₂ = 1 erzwingt γ = 0.** Sei f einer der F-Partner F₀(y), F₂(y), F₁(z), F₃(z) mit f ~ w′. Dann ist D = {Label, Zellpunkt, w′} (nach Lemma A sieht f in K nur diese beiden, und w sähe mit f ein zweites Dreieck über yw oder zw) und Ω(U ∪ {f}) = 10 + 3 − 3 − (4 + 4 + 2) = **0**. Nach Lemma 1 hat dann jede Ecke außerhalb von U ∪ {f} dort genau einen oder zwei Nachbarn. Ein zweites solches f′ hätte mindestens drei, ebenso ein c\* mit γ = 1. ∎

*Zusatz [bewiesen].* Bei b₂ = 1 sind beide blinden Adressen ohne Nachbarn in U zu f benachbart, und f hat außerhalb von U keinen Nachbarn mit zwei Nachbarn in U. Von den elf Nachbarn von f außerhalb von U haben also zwei keinen und neun genau einen Nachbarn in U. Insbesondere ist das zweite Label von f kein Label von w oder w′, denn ein solches Label hätte zwei Nachbarn in U. **[Kontrolle]** Das Musterprogramm mit f als siebter markierter Adresse bestätigt Satz und Zusatz: Für sieben Namen aus den Bahnen 3, 4, 5 ist es lösbar, mit einem zweiten Nachbarn von w′ mit k = 2 oder mit γ = 1 dagegen unlösbar. Welche Namen f haben kann, steht in 4b.

**Satz M3 [bewiesen]: Bei gemeinsamem Label ist b₂ = 0.** Haben w und w′ ein gemeinsames Label ℓ (Bahnen 1, 2), so ist c\* = ℓ und γ = 1, also nach M2 b₂ = 0. Es bleibt allein (0, 0, 1).

*Zusatz [bewiesen].* Für ℓ ist D = {x, w, w′} und Ω(U ∪ {ℓ}) = 10 + 3 − 3 − 9 = 1. Von den zwei blinden Adressen ohne Nachbarn in U liegen n ∈ {1, 2} in der Scheibe von ℓ, und genau n − 1 Adressen dieser Scheibe haben zwei Nachbarn in U. **[Kontrolle]** Beide Möglichkeiten kommen in den Mustern vor.

**Warum die Zeilenmuster dem nicht widersprechen.** Es liegen 15-Zeilen-Muster mit a₂ = 1 und mit b₂ = 2, 3 bei (Abschnitt 6). In ihnen ist die Zeile von t bzw. von f nicht exakt; die Sätze M1 und M2 benutzen genau deren Grad.

## 4. Das Musterprogramm, mit Zertifikaten

Die Zählungen oben fassen Ecken zu Klassen zusammen. Schärfer und vollständig ist die folgende Form.

**Musterprogramm.** Gegeben eine markierte Menge von m Adressen mit festen Adjazenzen untereinander. Jede übrige Adresse r bekommt genau ein Muster π ∈ {0,1}^m, ihre Adjazenzen zu den markierten. Mit Unbekannten x[r, π] ≥ 0 sind alle Bedingungen **linear**:

- jede Adresse hat genau ein Muster;
- jede markierte Adresse hat in jeder Scheibe die richtige Zahl von Nachbarn (das enthält ihren Grad 14);
- je zwei markierte Adressen haben die richtige Zahl gemeinsamer Nachbarn.

Ganzzahlig gelesen ist das genau das System „Zeilen der markierten Ecken, eingeschränkt auf Paare unter ihnen und auf Labels“. Jede Anwendung von Ω auf markierte Ecken und Labels ist eine Linearkombination dieser Gleichungen. Ist schon das reelle Programm unlösbar, gibt es ganzzahlige Zeilengewichte g mit gᵀA ≥ 0 und gᵀb < 0. Ein solches g ist ein Zertifikat, das man ohne Löser nachrechnet.

### 4a. Sechs markierte Adressen: was in den Zeilen von U steckt

Markiert sind y, z, u, v, w, w′ (78 Adressen × 64 Muster); drei weitere Gleichungen legen a₂, b₂, γ fest. `spalten_lp.py` hat alle 150 Unterfälle gerechnet (5 Bahnen × a₂ ∈ {0,1,2} × b₂ ∈ {0,…,4} × γ ∈ {0,1}).

**[Zertifikat]** 108 Unterfälle sind unlösbar, jeder mit ganzzahligem Zertifikat. 42 sind lösbar: in den Bahnen 3, 4, 5 genau die zwölf Muster aus Satz K, in den Bahnen 1, 2 nur (0,0,1), (0,1,1), (1,0,1). Die Verschärfung in den Bahnen 1, 2 ist a₂ + b₂ ≤ 1; von Hand folgt sie aus Ω(U ∪ {ℓ}) = 1, weil jede Ecke mit drei Nachbarn in U dazu mindestens 1 beiträgt. Dazu kommen fünf Zertifikate für w ~ w′ (Gewicht 1 auf dem Paar (u, w′)). `pruefe_zertifikat.py` baut das System unabhängig neu auf (nur Standardbibliothek) und bestätigt alle 113 Zertifikate; auf einen lösbaren Unterfall angewandt werden dieselben Gewichte zurückgewiesen.

**[Kontrolle]** Alle 42 sind auch ganzzahlig lösbar: Für jeden liegt ein Zeilenmuster bei (Abschnitt 6). In den Zeilen von U steckt also genau Satz K und die Verschärfung für die Bahnen 1, 2.

Zum Vergleich **[Kontrolle]**: gluecard4 hat elf der ausgeschlossenen Unterfälle in je 400.000 Konflikten nicht entschieden (sieben auf den elf exakten Zeilen von U, vier auf 15 Zeilen). CP-SAT hat das Spaltensystem selbst (`u_spalten.py`) für drei von ihnen in je 60 s nicht entschieden. Das Musterprogramm braucht je Fall etwa 0,2 s.

### 4b. Sieben markierte Adressen

`siebte.py` markiert zusätzlich eine Adresse in einer Sonderrolle, mit festem Muster zu den sechs, und durchläuft ihre Namen bis auf die Umbenennungen der Bahn (77 Adressen × 128 Muster, ohne Vorgabe von a₂, b₂, γ). In der Tabelle: lösbare Namen / alle Namen.

| siebte Adresse | sieht | Bahn 1 | Bahn 2 | Bahn 3 | Bahn 4 | Bahn 5 |
|---|---|---:|---:|---:|---:|---:|
| m_u in Z₅ | u, w | 24/38 | 25/38 | 24/38 | 24/38 | 24/38 |
| t in Z₅ | v, w | 31/38 | 31/38 | 38/38 | 38/38 | 38/38 |
| t gemischt, X_{1,b} (a₂ = 1) | v, w | 0/10 | 0/10 | 0/10 | 0/10 | 0/10 |
| c\* in Z₅ (γ = 0) | w, w′ | – | – | 38/38 | 38/38 | 38/38 |
| c\* gemischt, X_{1,b} (γ = 1) | w, w′ | – | – | 6/10 | 7/10 | 8/10 |
| m₁ in Z₅ | y, v | 32/38 | 32/38 | 38/38 | 38/38 | 38/38 |
| f = F₀(y), X_{0,b} (b₂ ≥ 1) | y, w′ | 0/10 | 0/10 | 6/10 | 6/10 | 6/10 |
| f = F₂(y), X_{2,b} (b₂ ≥ 1) | y, w′ | 0/10 | 0/10 | 6/10 | 6/10 | 6/10 |

Die übrigen gemischten Namen (X_{2,b} für t und c\*, die F-Partner von z) gehen durch die Umbenennung 0 ↔ 3, 1 ↔ 2 aus den gezeigten hervor. **[Zertifikat]** Von 300 Namensklassen sind 192 lösbar und 108 unlösbar; alle 108 Zertifikate bestätigt `pruefe_allgemein.py` (unabhängig, nur Standardbibliothek). Die Nullzeilen sind die Sätze M1 und M3. Die 6/10 bei f sind genau die Namen, deren zweites Label kein Label von w oder w′ ist (Zusatz zu M2).

### 4c. Acht markierte Adressen: m_u und t zugleich

`achte.py` markiert m_u und t zugleich, beide in Z₅ und nicht benachbart (sonst läge die Kante w m_u in zwei Dreiecken), und durchläuft alle 38 · 37 = 1.406 geordneten Namenpaare je Bahn bis auf Umbenennung (76 Adressen × 256 Muster). **[Kontrolle]** Lösbar sind

| Bahn | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| lösbare Namenpaare von 1.406 | 606 | 654 | 804 | 803 | 790 |

(512 von 1.129 Klassen). **Keine Bahn fällt.** Jedes „unlösbar“ dieser Stufe ist vom erzeugenden Programm mit ganzzahligen Gewichten exakt nachgerechnet; gespeichert sind diese Gewichte nicht.

**Strukturfall I** (w sieht nur y, z; w′ nur u, v), sechs markierte Adressen: lösbar in allen fünf Bahnen, mit w ≁ w′ und mit w ~ w′ **[Kontrolle]**.

## 5. Gegenproben an den fünf Typ-II-Zeugen des Vorberichts

`kopplung.py` bestimmt die Rollen aus dem Muster (die Spitze, die drei Zellpunkte sieht, heißt w) und prüft 14 Gleichungen der Zählung aus Abschnitt 2. Bei jeder steht, welche Zeilen des vollen Graphen sie benutzt.

| Zeuge | nicht exakte Ecke von U | ihr Grad | (a₂, b₂, γ) | Ω(S), Ω(S′), Ω(U) | verletzt |
|---|---|---:|---|---|---|
| `zeilen_II_0_1_2_3_4_6` (12 Zeilen) | w′ = X_{11,12} | 13 | (0,0,0) | 4, 9, 4 | Σα′ = 12; Ω(S′) = 8; Ω(U) = 3; n₀₀₀ |
| `zeilen_II_0_7` (14) | w′ = X_{5,12} | 14 | (1,0,0) | 4, 8, 3 | nichts |
| `zeilen_II_0_9` (16) | w′ = X_{7,10} | 14 | (0,0,0) | 4, 8, 3 | nichts |
| `zeilen_blatt3_0_9` (16) | w = X_{5,7} | 13 | (0,0,1) | 5, 8, 4 | Σα = 11; Ω(S) = 4; Ω(U) = 3; n₀₀₀ |
| `zeilen_blatt4_0_9` (16) | w = X_{5,8} | 11 | (0,0,0) | 7, 8, 6 | Σα = 11; Ω(S) = 4; Ω(U) = 3; n₀₀₀ |

In den beiden letzten ist die dreifach sehende Spitze die der Diagonale uv; nach Umbenennung ist sie das w dieses Berichts, und gerade ihre Zeile ist dort nicht exakt. **Die einzige zusätzlich benutzte Gleichung eines vollen Graphen ist in allen drei Abweichungen von derselben Art: der Grad 14 derjenigen Spitze, deren Zeile im Zeugen nicht exakt ist.** Alle Paarzahlen innerhalb von U stimmen in allen fünf Zeugen, weil jedes Paar in U eine Ecke mit exakter Zeile enthält. Wo der Grad zufällig 14 ist, gelten alle 14 Gleichungen.

Der zweite Zeuge hat a₂ = 1, mit t = X_{2,13} = F₂(v). Er widerspricht Satz M1 nicht: Die zusätzlich benutzte Gleichung ist dort der Grad 14 von t, und die Zeile von t ist im Zeugen nicht exakt.

## 6. Zeilenmuster und erste offene Bedingung

**[Kontrolle: `zeilen_fall2.py`, `tabelle_fall2.py`]** Für jeden der 42 Unterfälle aus 4a liegt ein Muster bei, in dem die Zeilen von x, den Labels 0 bis 7 und y, z, u, v, w, w′ exakt sind (15 Zeilen), gefunden mit gluecard4 ohne Suchsymmetrie in 197 bis 33.293 Konflikten. Der Prüfer bestätigt für jedes: genau diese Zeilen sind exakt, die Rollen stimmen, (a₂, b₂, γ) ist der verlangte Unterfall, alle 14 Gleichungen gelten. Dateien `aus/fall2_b<Bahn>_a<a₂>_b<b₂>_g<γ>_0_7.json`. Elf davon gehören zu den Unterfällen, die Abschnitt 3 übrig lässt. Die anderen 31 zeigen, dass ihr Ausschluss wirklich die Zeile einer siebten Ecke braucht.

**Zeilenleiter für die elf verbleibenden Unterfälle.**

| exakte Zeilen | Labels | Ergebnis |
|---:|---|---|
| 15 | 0 bis 7 | SAT für alle elf (197 bis 14.486 Konflikte) |
| 16 | 0 bis 8 | SAT für alle elf (1.736 bis 110.606 Konflikte), Prüfer bestätigt |
| 17 | 0 bis 9 | je Bahn ohne Vorgabe des Unterfalls: offen bei 1.500.000 Konflikten |

Die erste offene Bedingung der Zeilenleiter ist also die Zeile des Labels 9. Das ist, wie im Vorbericht, keine Auskunft über die Diagonale; dort blieb bei 18 Zeilen auch das System ohne Diagonale offen.

Die erste Bedingung, die tatsächlich schneidet, ist eine andere: die Zeile einer siebten Adresse (Abschnitte 3 und 4b). Auf diesem Weg ist die erste offene Stufe die mit acht markierten Adressen; dort sind die Namenpaare (m_u, t) aus 4c lösbar, und ich habe nicht geprüft, welche davon mit einer neunten Adresse bestehen.

## 7. Was für zwei Diagonalen mit verschiedenen Spitzen folgt

- **Kein Verbot.** Beide Strukturfälle bestehen jede Stufe, die ich entscheiden konnte. Die 840 Klauseln des Vorberichts bleiben das einzige neue Klauselmaterial für das ungeteilte Modell; aus diesem Bericht kommt keine Einheit hinzu.
- **Fall II ist eng und genau beschrieben.** Die Spitzen sind nicht benachbart. Der zweite gemeinsame Nachbar von v und w ist eine Adresse ohne Label der Zelle. Höchstens ein F-Partner von y oder z sieht w′, und dann sieht c\* keine Ecke von K. 85 der 88 Ecken außerhalb von U haben dort einen oder zwei Nachbarn. Es bleiben drei ganzzahlige Muster, bei gemeinsamem Label der Spitzen eines.
- **Fall I ist auf der Stufe von U frei.** Das Musterprogramm ist in allen Bahnen lösbar, mit benachbarten und mit nicht benachbarten Spitzen; die fünf 15-Zeilen-Zeugen des Vorberichts mit exakter zweiter Spitze sind Fall I mit w ≁ w′. Die Stufe „siebte Ecke“ habe ich für Fall I nicht gerechnet.
- **Strukturtyp und Bahn sind unabhängige Aufteilungen.** Jede der fünf Bahnen enthält beide Typen; je Bahn genügen zwei Würfel (Abschnitt 1).
- **Nichts davon überträgt sich auf (243,22,1,2).** Alle Konstanten (9, 69, 10; 11, 12; die Grade in U; die Ω-Werte) gehören zu k = 14.

## 8. Zu den Präzisierungen der Gegenprüfung

Alle vier treffen zu. (i) Mein Satz „Sie sind also in jedem Muster aus Abschnitt 5 erfüllt“ gilt nur für die Muster der Zeilenleiter, nicht für die beiden Zeugen der ersten Gleichung; dort sind die Dreieckszeilen nicht exakt. (ii) Im Strukturfall II gibt es drei verschiedene Seitenverbinder (w für zwei Seiten, m₁, m₂), mit w′ vier Adressen. (iii) Die Spalte „uv = 1, w zu keinem von u, v“ legte Fall I nicht fest; dass die drei Zeugen Fall I sind, ist ein Befund. (iv) Die Profile (10, 24, 6, 0) und (9, 27, 3, 1) gelten für die 16 Zeilenmuster. In diesem Bericht steht bei jeder Aussage über Zeugen, welche Zeilen sie braucht.

## 9. Vorschläge

1. **Das Musterprogramm weitertreiben.** Es ist das erste Werkzeug in dieser Reihe, das Zählargumente selbst findet und belegt. Der nächste Schritt ist eine Baumsuche: die markierte Menge schrittweise um Sonderecken erweitern (m_u, t, c\*, m₁, m₂, die F-Partner), Namen bis auf Umbenennung verzweigen, unlösbare Äste mit Zertifikat abschneiden. Die Zahlen aus 4b und 4c zeigen, dass jede Stufe schneidet, aber nicht, ob der Baum endet. Dasselbe Programm passt auf Fall I, auf die Zelle mit einer Diagonale und auf die prismenfreie Wurzel.
2. **Zehn statt fünf Würfel für uv = 1** am Office-Rechner: je Bahn Fall I und Fall II, Einheiten in `aus/wuerfel.json`. Im Würfel Fall II der Normalform sind dann zusätzlich gültig: w ≁ w′ (eine Einheit), und nach Satz M1 keine Adresse X_{1,b} oder X_{2,b} mit b ≥ 4 zugleich zu v und zu w benachbart (20 Zweierklauseln).
3. **Der Vorschlag „Ω als Schnitt“ des Vorberichts ist damit überholt:** Jede Ω-Anwendung auf markierte Ecken und Labels ist im Musterprogramm enthalten.

## 10. Beilagen

`Conway99_Dreifachspitze_Beilagen_2026-12-08.zip`:

- `pruefe_zertifikat.py` – unabhängiger Prüfer der 113 Zertifikate zu 4a; `pruefe_allgemein.py` – desgleichen für beliebige markierte Mengen (108 Zertifikate zu 4b). Beide nur Standardbibliothek. `aus/lp_zertifikate.json`, `aus/siebte_zertifikate.json`.
- `spalten_lp.py`, `siebte.py`, `achte.py` – Musterprogramm mit sechs, sieben, acht markierten Adressen (scipy/HiGHS). `ganzzahlige_muster.py` – die zwölf Muster.
- `kopplung.py` – Rollen, Typen (k, α, α′), 14 Gleichungen an einem Muster. `pruefe_muster.py` – exakte Zeilen. `tabelle_fall2.py` – Falltabelle mit Prüferurteil.
- `bahnen_u.py` – Stabilisatoren und Bahnen durch vollständige Aufzählung. `wuerfel.py` – zwei Würfel je Bahn.
- `zeilen_fall2.py`, `stufen2.py`, `l3_teilsystem.py`, `stapel_fall2.sh` – Zeilenmuster mit gluecard4. `u_spalten.py` – das Spaltensystem für CP-SAT (nur zum Vergleich).
- `aus/` – Zeilenmuster, Tabellen, Statusdateien, Protokolle, Auftragslisten.
- `BERICHT.md`, `LIESMICH.md`, `SHA256SUMS`.

Das Notizbuch `Conway99_Dreifachspitze_Belege_2026-12-08.ipynb` enthält die auswertenden Rechenläufe mit ihren Ausgaben. Die Zeilenmuster und das Musterprogramm liefen als eigene Prozesse; ihre Ergebnisse stehen in `aus/`.

Aus dem Auftragspaket habe ich nichts ausgeführt. Die fünf Zeugen des Vorberichts stammen aus meinen eigenen Beilagen. `ZEILENLEMMA.md`, `ZWEIWURZEL_BEWEIS.md` und `01_AUSGANGSPUNKT.md` habe ich gelesen, aber nicht geprüft; sie gehen in diesen Bericht nicht ein.
