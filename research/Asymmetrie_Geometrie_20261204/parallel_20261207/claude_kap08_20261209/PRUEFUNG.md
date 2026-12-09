# Prüfprotokoll vom 9. Dezember 2026

## Claudes Rückgabe

| Datei | SHA-256 |
|---|---|
| Rückgabearchiv (Beilagen) | 2c836d1583c753d9d04c04fdc16788bd73ee8acefdd9fbf533f91ed4ae28649f |
| Notebook (Belege) | 05d8d43ae401308ae61c08ff1d962fd8b4443d59103f15035cdb72c75be46096 |
| Separater Bericht, identisch mit BERICHT.md im Archiv | a6991283c2ce036cab1a6039c1ac5116fc08ca26d67a61b3673f4ab88fb3eb89 |
| Eigene Eingabe alternative_masken.json, alle 97 neu gewählten Vorlagen | 6258e69b2a23c534361b6b36f4af402dce67ed1f6472a3454675e01b878681bb |

Alle 28 Einträge im Beilagenmanifest stimmen. Die 16 graph6-Dateien wurden byteweise gegen das am 9. Dezember ausgelieferte Auftragspaket geprüft. Sie enthalten fünf Graphen bei Q = 35 und 41 bei Q = 36.

Der vollständige erneute Lauf von pruefe_kapitel08.py endete mit 13 bestandenen Kontrollen und Exitcode 0. Darunter sind 21 negative Schur-Zertifikate, die beiden verbleibenden ganzzahligen Kombinationen (20, 35) und (20, 36) für (j, b) unter der Annahme durchweg Q ≥ 36, sowie 75.282 und 9.368 zulässige Streichungen mit 15.074 und 746 verschiedenen, disjunkten Invariantenwerten. Die abschließenden C1-Tests deckten 5.103 Zeilen von 7K3 und 2.511 Zeilen durch einen Endpunkt der Zusatzkante in 7K3 + e ab. Der getrennte lokale Zeugenprüfer bestätigte die sieben Erweiterungen.

| Achsen im BC7-JSON | Erste unbeschriftete Bedingung | Zweite unbeschriftete Bedingung | N1 | N2 |
|---|---|---|---|---|
| 0, 1, 2, 3, 4, 5 | verletzt | erfüllt | verletzt | erfüllt |
| 6 | erfüllt | erfüllt | verletzt | erfüllt |

Jede Zeile dieser Tabelle betrifft die jeweils im JSON gespeicherte Erweiterung. Die übrigen Erweiterungen einer Achse erfordern einen eigenen Nachweis. Die fünf Isomorphismen zum 35er-Katalog wurden jeweils an allen 210 möglichen Eckenpaaren überprüft.

## Nachrechnen

Ausgangspunkt ist dieses Verzeichnis. Nach dem Entpacken der Beilagen bezeichnet K dessen Unterordner Conway99_Kokliquen_Kapitel08_Beilagen_2026-12-09. In den folgenden Aufrufen ist K als Pfad einzusetzen. Für diese Prüfungen genügt die Python-Standardbibliothek. Die CSV-Ausgaben der vier Achtzeilenprüfungen stehen auf der Standardausgabe.

```text
python -I K/pruefe_kapitel08.py selector_catalogs K/aus/schur_sieb.json
python -I K/pruefe_lokale_zeugen.py selector_catalogs K/aus/bc7_lokale_zeugen.json
python -I pruefe_gleichheit.py selector_catalogs
python -B pruefe_zielselektoren.py selector_catalogs K/aus/bc7_lokale_zeugen.json
python -B pruefe_achtzeilen_schur.py alternative_masken.json
python -B kontrolliere_nullpaare.py alternative_masken.json schur_achtzeilen.csv
python -B pruefe_einzelzeilen.py alternative_masken.json schur_achtzeilen.csv
python -B propagiere_paare.py alternative_masken.json
python -B kopple_zeilendomaenen.py alternative_masken.json
```

In schur_achtzeilen.csv und einzelzeilen.csv tragen Außenadressen die Nummern 0 bis 83 in lexikographischer Reihenfolge der Labelpaare auf verschiedenen Achsen. In paarpropagation.csv und zeilenkopplung.csv steht 0 für die Wurzel, 1 bis 14 für die Labels und 15 bis 98 für die Außenadressen in derselben Reihenfolge.

Die optionale zweite Prüfung der exakten Zeilendomänen benötigt eine mit PicoSAT gebundene dynamische Bibliothek aus picosat_schnittstelle.c. Das Programm kontrolliere_zeilen_sat.py erhält alternative_masken.json, zeilenkopplung.csv und den Pfad dieser Bibliothek als Argumente. Sie ersetzt ausschließlich die Zeilensuche. Die Gleichungen werden dort unmittelbar mit 99 Nachbarschaftsvariablen kodiert. Der Grad einer Außenzeile folgt schon aus den 14 Labelgleichungen, da jede Außenadresse genau zwei Labels trägt. Der Lauf reproduzierte alle 97 Enddatensätze.

## Freie Formeln

Der Grundgenerator und formen97.csv liegen bei. Die acht markierten Ecken bestimmen die Typnummer. Beim Ergänzen der Klauseln verwendet das Programm nur die acht Schlüssel der jeweiligen Vorlage. Kein Nachbarschaftsbit einer festen Wahl geht ein. Beispiel für Typ 14, bei Typ 65 ist die Zahl in allen drei Positionen zu ersetzen.

```text
python -B freie_form.py formen97.csv 14 frei basis14.cnf
python -B ergaenze_freie_form.py 14 alternative_masken.json basis14.cnf erweitert14.cnf
```

| Typ | Variablen | Klauseln vorher | Klauseln danach | SHA-256 der erweiterten CNF |
|---|---:|---:|---:|---|
| 14 | 182.594 | 831.698 | 1.034.330 | eae37f4d4624e6b7ee4ce6063b296e3776697d73df8faec4ecb8834994329241 |
| 65 | 182.076 | 828.817 | 1.031.785 | d40799801798910904419a0e1c3cf816c300e9a1721a8c4f5ad9019c645f6a84 |

Die Basishashes stehen im Ergänzungsprogramm. Bereits vorhandene Zieldateien werden geschützt. Beide unveränderten Basen und die erweiterten Varianten haben jeweils dieselbe Variablennummerierung.
