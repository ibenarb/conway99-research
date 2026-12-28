# Conway 99 Research

Reproduzierbare Forschungsdokumentation zum Conway-99-Problem.

## Rekonstruktion und Erzeugung · 28. Dezember 2026

**[Forschungsbericht und Prüfprogramme](results/erzeugung/2026-12-28/)** · [Rangabstand](results/erzeugung/2026-12-28/ABSTAND.md) · [Zeilenrekonstruktion](results/erzeugung/2026-12-28/ZEILEN.md) · [Suchaufwand](results/erzeugung/2026-12-28/SUCHRAUM.md) · [Doppelpfad](results/erzeugung/2026-12-28/DOPPELPFAD.md)

74 beliebige vollständige Adjazenzzeilen legen den beschrifteten Graphen fest. Die neue Rechnung begrenzt die Auswahl der 60 Fernstationen bei festem Dreieckskern und gegebener Form. Die Gesamtkosten hängen von der vorausgehenden Erzeugung ab. Die Ränge 38, 40 und 42 sowie die allgemeine Existenzfrage bleiben offen. Die Beweisvorschläge stehen zur unabhängigen Prüfung.

## Seidel-Rang 36 · Öffentliche Prüffassung 1.0.1 vom 19. Dezember 2026

**[A proposed exclusion of Seidel rank 36 for Conway’s 99-graph](results/rank36/2026-12-19-v1.0.1/)** · *Unrefereed · Independent checks invited*

[Proof · 65 pages](results/rank36/2026-12-19-v1.0.1/rank36.pdf) · [Verification guide · 27 pages](results/rank36/2026-12-19-v1.0.1/verification.pdf) · [Code and all replay records](https://raw.githubusercontent.com/ibenarb/conway99-research/main/results/rank36/2026-12-19-v1.0.1/Conway99_R36_Public_1.0.1.zip) · [SHA-256](results/rank36/2026-12-19-v1.0.1/SHA256SUMS) · [Review questions](results/rank36/2026-12-19-v1.0.1/REVIEW.md) · [Public review discussion](https://github.com/ibenarb/conway99-research/issues/4)

**Please use only version 1.0.1.** The original 1.0 ZIP was withdrawn after a Microsoft Defender alert. Do not use the old archive, including copies in the Git history. [Release notes and verification scope](results/rank36/2026-12-19-v1.0.1/CHANGES.md)

We propose that $I+2A-J$ cannot have rank 36 over $\mathbb F_7$ for a strongly regular graph with parameters $(99,14,1,2)$. We invite independent checks of the reductions, search completeness and exact computations. The general existence question remains open.

**[Internal review completed · 21 December 2026](results/rank36/2026-12-21-internal-review/)** · [Reproducible checks and scope](results/rank36/2026-12-21-internal-review/#how-to-check-the-supplement)

Die interne Gegenprüfung beider Beweiszweige ist abgeschlossen. Wir haben keinen tragenden Fehler gefunden. Die veröffentlichte Fassung 1.0.1 bleibt unverändert und steht weiter zur externen Prüfung.

- **Mit einem Norm-16-Feld** haben wir die Erzeugung der Eingaben in § 7 separat nachvollzogen. Der dokumentierte Lauf über 52.047 Intervalle ergab 480 Vorkommen. Keine der 1.059.791 geprüften Erweiterungen hatte Rang höchstens 36. Die interne Gegenprüfung hat einen Teil der vorangehenden Verwerfungen anhand der Quellen und Protokolle kontrolliert. Sie hat diese Entscheidungen nicht sämtlich mit einem zweiten Programm wiederholt.
- **Ohne Norm-16-Feld** beziehen sich die beiden bedingten Schranken auf dieselbe Größe. Für die Anzahl der Norm-18-Felder bis auf das Vorzeichen ergäben sich mindestens 6.254 und höchstens 6.160.

Ralph Beckmann ist ausschließlich Projektkoordinator und Kontaktperson. Er beansprucht keinerlei mathematische Urheberschaft. Die mathematischen Beiträge auf Projektseite stammen von OpenAI ChatGPT (Chatty und Ada) und Anthropic Claude. [Vorarbeiten und Zuschreibungen](results/rank36/2026-12-19-v1.0.1/SOURCES.md) · [Reichweite der Nachrechnung](results/rank36/2026-12-19-v1.0.1/REPLAY.md)

## Seidel-Rang 36 · Vorläufige Ankündigung vom 17. Dezember 2026

**[A proposed exclusion of Seidel rank 36 for Conway’s 99-graph](results/rank36/2026-12-17-v0.1/)**  
Conway 99 project · Version 0.1 · *Claim under review*

**Clarification of contributions · 18 December 2026**

Ralph Beckmann is the project coordinator and contact person. His role was confined to project coordination. He claims no mathematical authorship of any part of the results or proofs. The mathematical arguments, algorithms, code, searches and internal checks developed within this project for the rank-36 claim were produced by OpenAI ChatGPT (known in the project as Chatty and Ada) and Anthropic Claude. The work builds on contributions by other researchers, in particular Alireza Afshan and Yongxian Zhang, credited in the [extended announcement](results/rank36/2026-12-17-v0.1/Extended_note.md#sources-and-attribution). The dated announcement is preserved as issued. Independent human review of the complete argument is still sought.

**Projektkoordination und Kontakt** · Ralph Beckmann beansprucht an keiner Stelle mathematische Urheberschaft. Die mathematischen Beiträge auf Projektseite stammen von ChatGPT (Chatty und Ada) und Claude. Die zitierten Vorarbeiten anderer Forschender bleiben davon unberührt.

Die Ankündigung stellt ein rechnergestütztes Argument vor, das für einen stark regulären Graphen mit Parametern $(99,14,1,2)$ den Rang $36$ der Seidel-Matrix $I+2A-J$ über $\mathbb{F}_7$ ausschließen würde. Es setzt keine Symmetrie voraus. Die abschließende Rechnung für die 480 vorgelegten Fälle wurde reproduziert. Die Herleitung der Schranken und die Vollständigkeit der Fallauswahl werden noch geprüft. Die Existenzfrage bleibt offen.

[Ankündigung als PDF](results/rank36/2026-12-17-v0.1/R36_Announcement_20261217.pdf) · [Argument, Vorarbeiten und parallele Arbeiten](results/rank36/2026-12-17-v0.1/Extended_note.md) · [Prüfpaket herunterladen](https://raw.githubusercontent.com/ibenarb/conway99-research/main/results/rank36/2026-12-17-v0.1/R36_Public_v0_1_20261217.zip)

## Stand zum Symmetrieausschluss — 22. November 2026

Der graphbezogene C2-Beweis von Yongxian Zhang (mxym) ist nach unserem Audit und dem positiven KI-gestützten Projektreview angenommen. Zusammen mit Dilan Djematenes C3-Ergebnis und der veröffentlichten Primteilerrestriktion wäre ein srg(99,14,1,2) asymmetrisch; seine Existenz bleibt offen. Fünf zusätzliche Absicherungen werden getrennt durchgeführt. [Prüfstand, Urheberschaft, Grenzen und Arbeitsplan](docs/c2/AUDIT_AND_ASSURANCE_2026-11-22.md). Frühere datierte Offen-Aussagen unten bleiben als historische Berichte erhalten.

## Geprüfte Gitter-Restpaare vom 13. November 2026

Eigene transferfreie Suche und getrennte exakte Belegprüfung schließen die **50 gespeicherten Restpaare der Gitter 131, 106 und 111** aus. Vollständige kurze Vektorlisten wurden dafür zusätzlich mit rationaler Arithmetik neu enumeriert. [Öffentliches Prüfpaket mit Belegen, Prüfern, Herkunft und genauer Reichweite](results/c2/2026-11-13-lattice-frames/README.txt).

**C2 bleibt offen:** Diese Ergebnisse beweisen weder die vollständige Normalenpaar-Abdeckung noch Theorem R oder die T-Lemmata. Die frühere unvollständige SAT-Kampagne wird nicht fortgesetzt; der Schwerpunkt liegt auf der unabhängigen Prüfung der Gitterkette. Historische Resultate bleiben gültig in ihrer dokumentierten Reichweite.

## Stand vom 11. November 2026

**14 von 62 L62-Fällen sind vollständig geprüft und abgeschlossen; 48 bleiben offen. L62 und C2 bleiben offen.** Fall 1005 ist mit der gekoppelten Blocktausch-Optimierung und Präfixbündelung ausgeschlossen: vollständige Randüberdeckung, 9.072 frische unabhängige C2B1-Beweisprüfungen, vollständiges bytegeprüftes Archiv und unabhängiger Schlussreview bestanden. Der Rechen- und Archivlauf endete am 10. November um 00:19 Uhr Berlin; die formale Abschlussdokumentation folgte am 11. November. Gesamtdauer 4 Stunden 22 Minuten; daraus folgt kein kontrollierter Beschleunigungsfaktor gegenüber anderen Fällen. [Abschlussbericht und Nachweishashes](docs/c2/CASE1005_CLOSURE_2026-11-11.md). Keine weitere Fallkampagne wurde mit diesem Abschluss gestartet. Heartbeat bleibt aus.

## Historischer Zwischenstand vom 7. November 2026

Geprüfte gekoppelte Symmetrien und sparsamerer unabhängiger Replay erreichen in 16 gepaarten Teilaufgaben **Faktor 3,19** gegenüber den versiegelten Produktionsprogrammen, einschließlich Komprimierungsprüfung. [Begründung, Messdaten, Kontrolltests und offene Integrationsgates](docs/c2/SYMMETRY_SPEEDUP_2026-11-07.md). **12 von 62 L62-Fällen sind abgeschlossen; 50 bleiben offen.** [Fall 77 ist vollständig geprüft und archiviert](docs/c2/CASE77_CLOSURE_2026-11-07.md). Fall 78 läuft erstmals mit dem geprüften S2-Verfahren. Zusätzliche Präfixbündelung erreicht im begrenzten Forschungspiloten Faktor 3,99, ist aber noch nicht produktiv. Keine Vollfall-Laufzeitgarantie; L62 und C2 bleiben offen. Heartbeat abgeschaltet.

Der [Überdeckungsbefund vom 6. November](docs/c2/BOUNDARY_COVERAGE_AUDIT_2026-11-06.md) betrifft die geprüfte externe Prefixauswahl; er ist kein SAT-Zeuge.

## Reviewupdate vom 3. November 2026

Mizopl bestätigt die von uns identifizierte Überdeckungslücke. Die neue globale Reduktion ist bedingt nutzbar; ihr Lean-Satz behauptet weniger als die Mail. [Antwort, unabhängige Gegenprüfung und Konsequenzen für C2](docs/c2/MIZOPL_REPLY_REVIEW_2026-11-03.md), mit kleinem Prüfer und ergänztem Modellvertrag. Kein neuer T20-Ausschluss und kein vollständiger C2-Abschluss.

## Forschungsstand vom 1. November 2026

**C2 und das Conway99-Problem bleiben offen.** Unser aktueller Schwerpunkt ist die Involutionsanalyse mit vollständigen 99-Knoten-Modellen und unabhängig geprüften Ausschlusszertifikaten.

- **T16 und T18:** unter den dokumentierten Voraussetzungen computerunterstützt abgeschlossen.
- **T20:** Typ `1/0` zertifiziert ausgeschlossen; acht Typen noch offen. Momentaufnahme vom 01.11.2026, keine Live-Anzeige.
- [C2-Status, genaue Reichweite und Belegverfügbarkeit (English)](docs/c2/STATUS_2026-11-01.md).
- [Öffentlicher Modellvertrag (English)](docs/c2/MODEL_CONTRACT.md).
- [Unabhängiger Slice-Abgleich und offene Überdeckungsfrage (English)](docs/c2/SLICE_REVIEW_2026-11-01.md).

Die kleinen Abschlussbelege und zwei nachrechenbare Slice-Prüfer sind öffentlich beigefügt. Diese Aktualisierung ist keine vollständige Veröffentlichung aller großen C2-Beweisdateien. Der historische O3-Stand und die damaligen Reviewaufträge folgen unten.

## Kanonischer Stand

Der Branch `main` ist der kanonische Forschungsstand. Historische Meilenstein-Tags bleiben unverändert.

Wichtige Meilensteine:

- `o3-task03-fullcert-1.1` — vollständig zertifizierter Ausschluss des FPF-Ordnung-3-Quotiententyps `(6,3^7)` bei `tau=6`.
- `o3-breadth1-ab-matched-20260905` — historischer matched-seed A/B-Breadth-Scout über 139 C4-freie Ordnung-3-Typen.

## Historischer O3-Stand vom 6. September 2026

1. `docs/breadth1/O3_LAYER_A_MODEL_SPEC.md` beschreibt jetzt explizit die vollständige Semantik des Grundmodells A. A ist ein 33-Knoten-Quotientenmodell, kein 99-Knoten-Liftmodell.
2. Der historische FULLCERT-`qsat`-Quellbaum ist content-exakt unter `vendor/O3_TASK03_FULLCERT_1.1_20260902/qsat/` eingecheckt; Hashprovenienz steht in `PROVENANCE.json`.
3. `docs/breadth1/O3_tau_mod3_theorem.md` beweist im fixpunktfreien Ordnung-3-Fall `tau ≡ 0 (mod 3)`, also zusammen mit der Spurrestriktion `tau in {6,27}`.
4. Nach diesem Stand sind von den historischen 139 C4-freien Typen nur 105 mathematisch live; nach zwei bereits ausgeschlossenen tau=6-Typen bleiben **103 offene O3-Typen**. Maschinenlesbare Zusammenfassung: `results/breadth1/O3_post_tau_coverage_20260906.json`.
5. Layer B ist als **redundante Propagationsschicht** zu interpretieren, nicht als mathematisch stärkeres Modell als A. Der A/B-Scout bleibt als historisches Performanceexperiment erhalten; seine frühere strategische Folgerung wurde entsprechend korrigiert.

## Historischer Strategie-Review vom September — Version 2

Der damalige gemeinsame Auftrag an ChatGPT, Claude und GPT Astra steht in:

`docs/reviews/STRATEGY_REVIEW_PROMPT_2026-09-06_v2.md`

Bitte **Version 2** zuerst lesen und anschließend die dort angegebene Pflichtlektüre im Repository prüfen. Die erste Analyse soll unabhängig erfolgen; frühere Entwürfe oder Antworten anderer Modelle sind nicht als Evidenz zu behandeln. Die Berichte werden erst danach synthetisiert.

Die frühere Datei `STRATEGY_REVIEW_PROMPT_2026-09-06.md` bleibt ausschließlich als historische Version 1 erhalten.
