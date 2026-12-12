# Typ 81, Liste 0 · Zwischenstand am 12. Dezember 2026 um 09:33 MEZ

**Entscheidung offen.** Gesucht ist ein vollständiger srg(99,14,1,2) mit der markierten Acht und den zwölf vorgegebenen Außenkontakten von x. Ein geprüfter Fund entscheidet die Existenzfrage. Ein vollständiger Ausschluss entscheidet zunächst diese markierte Liste. Die genaue Fragestellung und Gültigkeitsbedingungen stehen in [ENTSCHEIDUNG.md](ENTSCHEIDUNG.md).

## Was ist entschieden?

| Bereich | Messstand |
|---|---|
| Vollständiger Matchingkatalog des Piloten | 372 disjunkte Fälle, davon 196 im Chatty-Komplementzweig und 176 im Ada-Zweig |
| Chatty, Stand 08:00 und Kontrolle 09:33 MEZ | 196 von 196 Kurzläufen mit Status offen, 0 überprüfte Ausschlüsse, kein Graph im Register |
| Chatty, Einzelrechnung | Matchingfall 0 im Lauf ohne Konfliktlimit, um 09:33 seit rund 9 Stunden 37 Minuten in dieser Stufe |
| Chatty, Gesamtzweig | Direktsolver für das Komplement seit dem Vorabend parallel zur Einzelrechnung, weiterhin ohne Entscheidung |
| Ada | Für die 176 zugehörigen Fälle lag beim Abgleich kein neuer Entscheidungsbeleg vor. |

Die Kurzläufe hatten je 3.000 Konflikte Budget. Der Abstand vom ersten bis zum letzten gespeicherten Kurzlaufergebnis betrug rund 61,7 Minuten, der Median zwischen zwei aufeinanderfolgenden Ergebnissen 19,33 Sekunden. Der Kurzlauf hat keinen Fall aus dem offenen Rest entfernt. Nach dem Pilot wird seriell ein offenes Matching nach dem anderen ohne Konfliktgrenze bearbeitet. Ein einzelner schwerer Fall kann die nachfolgenden verzögern.

## Laufzeitschätzung und Reichweite

Für 196 seriell zu entscheidende Matchings ergeben sich bei durchschnittlich einem Tag je geprüfter Entscheidung 196 Tage, bei drei Tagen 1,61 Jahre, bei sieben Tagen 3,76 Jahre und bei 30 Tagen 16,10 Jahre. Der Planungswert von rund vier Jahren setzt eine Woche je Fall einschließlich Beweisprüfung voraus. Kein entschiedener Langlauf stützt bisher dieses Mittel. Es ist weder eine garantierte Obergrenze noch eine Prognose für die 97 Formen. Ein geprüfter Graph oder der Beweis des parallel laufenden Gesamtzweigs kann die Einzelrechnung abkürzen.

## Belege und Nachprüfung

- [Fallregister](deckung.json) mit allen 196 Komplement-Matchings und SHA-256 der Grund- und Zweigformel. [Variablenkarte](formel.json) und [Piloteingabe](typ81_id0.json) legen die Beschriftung fest.
- [Status aus dem Morgenexport](STATUS_0800.json). SHA-256 des ursprünglichen ZIP-Archivs: `1612ee4a67b6e7a23d9822baf36add243d3f15ccdd51c55c7b32e882f7653779`.
- [Generator](entscheide.py), [Zweigsolver](lauf.py) und [Matchinglauf](matchinglauf.py). Die Grundformel besitzt 817.278 Variablen und 1.622.613 Klauseln. SHA-256 der unkomprimierten DIMACS-Datei: `2374d156982245cb31be7b8ba5dd8c55083ea44f0c95a52510256c2d338c695f`.
- Abschlusskriterium für ein Ja ist ein konkret geprüfter Graph. Für ein Nein des Piloten braucht es eine lückenlose, unabhängig geprüfte Ausschlusskette über beide Zweige. Solveraufwand zählt nicht als Ausschluss.
