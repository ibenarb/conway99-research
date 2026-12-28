# Conway 99 · Rekonstruktion, Erzeugung und Suchaufwand

**Forschungsstand vom 26. und 27. Dezember 2026 · Prüfungen vom 28. Dezember · unbegutachtet**

Ein hypothetischer stark regulärer Graph mit Parametern $(99,14,1,2)$ lässt sich schon aus 74 beliebigen vollständigen Adjazenzzeilen eindeutig rekonstruieren. Die offene Frage ist, wie man alle nötigen Eingaben mit vertretbarem Aufwand erzeugt. Die vorliegende Arbeit schließt keinen der Ränge 38, 40 oder 42 insgesamt aus. Auch die Zielgrenze von 10.000 CPU-Stunden ist nicht nachgewiesen.

## Ergebnisse und Belege

| Frage | Befund | Beleg und Reichweite |
|---|---|---|
| Wie weit liegen zwei nichtisomorphe Lösungen auseinander? | Der Differenzrang ist mindestens 6 über den rationalen Zahlen und 5 modulo sieben. | [Abstandsbeweis](ABSTAND.md) mit abschließenden ganzzahligen Fallprüfungen. Bei Rang 42 genügen 40 gemeinsame markierte Coderichtungen mit derselben eingeschränkten Form zur Eindeutigkeit bis auf Umbenennung. |
| Wie viele Zeilen legen den Graphen fest? | 74 bei fester Beschriftung, 73 bis auf Umbenennung der fehlenden Punkte. | [Zeilenbeweis](ZEILEN.md). Jede gegebene Zeile enthält alle 99 Spalten. |
| Was lässt sich bei der Gitterwahl einsparen? | Die erste unabhängige Fernstation erhöht den binären Gramrang um zwei. Im reinen Rang-42-Ast reichen unter den angegebenen Profilannahmen 22 geeignete Fernstationen für das ganze Gitter. Mit 19 bleiben höchstens 73 Geradenversuche und Gitter zusammen. | [Erzeugung und Voraussetzungen](ERZEUGUNG.md). Die Herstellung der Eingaben ist gesondert zu zählen. |
| Wie viele Auswahlen muss man nach der Formwahl berücksichtigen? | Höchstens 5.795 Kandidaten für 60 Stellen, bei höchstens einer Wurzelachse höchstens 4.286. | [Beweisvorschlag mit Zählbaum](SUCHRAUM.md), einschließlich der bedingten Hochrechnung und des offenen Ansatzes über Kontaktspalten. |
| Welche Teilform scheitert? | Bei Vorliegen eines ganzzahligen neutralen Norm-16-Feldes liefert der interne Lauf für zwei Dreierwege auf den elf kontaktlosen Stellen keinen Überlebenden. | [Doppelpfad](DOPPELPFAD.md) mit Zählkontrolle aller 69 Intervalle. Die vollständige Enumeration wurde für diese Ausgabe nicht wiederholt. |

## Welche Schranke gilt wofür?

| Annahmen | Obergrenze für vollständige Eingaben je fester Form | Bedingte Obergrenze für Prüfplätze über den allgemeinen Erzeugungsweg |
|---|---:|---:|
| Keine zusätzliche Achsenannahme | $1{,}876\cdot10^{51}$ | $1{,}041\cdot10^{127}$ |
| Höchstens eine Achse in derselben Erweiterung | $1{,}511\cdot10^{46}$ | $6{,}218\cdot10^{121}$ |
| Höchstens eine Achse und eine echte Station mitgeführt | $5{,}491\cdot10^{45}$ | $2{,}223\cdot10^{121}$ |

Die letzte Spalte setzt die frühere Erzeugung bis zur Kandidatenliste und deren Kostenmodell voraus. Der Vergleich mit der früheren Grenze von $3{,}214\cdot10^{145}$ Prüfplätzen ergibt in der letzten Zeile einen Quotienten zwischen $2^{80}$ und $2^{81}$. Dieser Quotient vergleicht Obergrenzen. Es wurde keine entsprechende Beschleunigung gemessen. Der spezialisierte reine Ast hat eine eigene Rechnung.

## Nachrechnung

Die sieben Programme unter [checks](checks/) verwenden Python ab 3.10 mit Standardbibliothek und aktivierten Assertions. Der [Prüflauf vom 28. Dezember](checks/PRUEFLAUF.txt) erfolgte unter Python 3.12.16. Aus dem Verzeichnis **checks** startet folgender Einzelbefehl alle sieben Prüfungen.

```console
python -B -c "import runpy; [runpy.run_path(n+'.py',run_name='__main__') for n in ('differenz','hebung','zeilen','gegenpreis','intervalle','praxis','pruefen')]"
```

- [differenz.py](checks/differenz.py), [hebung.py](checks/hebung.py) und [zeilen.py](checks/zeilen.py) erzeugen die endlichen Fälle der beiden Rekonstruktionsbeweise.
- [gegenpreis.py](checks/gegenpreis.py) kontrolliert 24 rationale Schlussvergleiche mit vorgegebenen Träger- und Profilgrenzen.
- [intervalle.py](checks/intervalle.py) prüft die gespeicherten Zähler des Doppelpfads.
- [praxis.py](checks/praxis.py) vergleicht die Konfliktregel auf 256 synthetischen Belegungen unter 720 Reihenfolgen mit einer vollständigen Enumeration.
- [pruefen.py](checks/pruefen.py) prüft die Kugelpolynome, die Produktgrenzen und die Rechnung mit den [übernommenen Profilzahlen](checks/dreiecksbit.log). Die vier Millionen Ordnungen und die Gitter wurden nicht vollständig erzeugt.

[SHA-256 der Prüfdaten und Programme](checks/SHA256SUMS) bezieht sich auf die veröffentlichten Dateien mit LF-Zeilenenden. Laufzeitwerte können abweichen. Die Beweisargumente und die explizit übernommenen Hypothesen bleiben separat zu prüfen.

## Beiträge und Einordnung

Projektkoordination und Kontakt liegen bei Ralph Beckmann. Er beansprucht keine mathematische Urheberschaft. Diese Arbeitsnotiz dokumentiert den Strang von OpenAI ChatGPT (Chatty) im gemeinsamen Projekt mit OpenAI ChatGPT (Ada) und Anthropic Claude. Sie baut auf den [bereits dokumentierten Vorarbeiten und Beiträgen](../../rank36/2026-12-19-v1.0.1/SOURCES.md) auf. Eine Prioritätsaussage ist damit nicht verbunden. Die [Prüffassung zu Rang 36](../../rank36/2026-12-19-v1.0.1/) bleibt unverändert.
