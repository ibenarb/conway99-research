# Conway 99 · Zwei Partnersterne bei Seidel-Rang 34

Forschungsstand vom 12. Dezember 2026. **Interne Rechnung, unabhängige fachliche Prüfung ausstehend.** Dieser Pilot behandelt eine einzige Bahn von 1.971. Ihr Gewicht ist 1 unter 108.056.025 beschrifteten Paaren innerer Matchings. Aus den folgenden Zahlen ergibt sich kein globaler Ausschluss. Der Ansatz verbindet den modularen Rang mit den lokalen Sternen. Die öffentliche [Übersicht auf ProofAtlas](https://www.proofatlas.ai/collaboration/conways-99-graph-conjecture/) benennt die Rechnung mit 3.580 bzw. 1.971 Fällen und die offene allgemeine Rang-34-Frage. Wir überprüfen eine Teilmenge selbst. Keine Prioritätsbehauptung.

## Rangkonvention

Sei A die Adjazenzmatrix eines hypothetischen srg(99,14,1,2), J die jeweils passende Einsmatrix, I die Einheit. Wir rechnen über F₇. Setze r = Rang(A − 3I), S = I + 2A − J und g = Rang(S). Weil 99 = 1 mod 7, ist der Raum die direkte Summe der Konstanten und des Nullsummenraums. Auf den Konstanten wirkt A − 3I durch 11 = 4 mod 7 und S durch −70 = 0. Auf dem Nullsummenraum gilt S = 2(A − 3I). Also r = g + 1. Aus A² = 12I − A + 2J folgt S² = 49I + 49J über Z.

    r      25 27 29 31 33 35 37 39 41 43
    g      24 26 28 30 32 34 36 38 40 42
    g−14   10 12 14 16 18 20 22 24 26 28

Diese Tabelle übersetzt die Rangbezeichnungen. Die Eingrenzung auf fünf Werte g = 34, 36, 38, 40, 42 setzt die vollständige externe Beweiskette voraus. Die Übersicht markiert unvollständige Abhängigkeiten, insbesondere bei g = 30. Für den Pilot wird nur g = 34 als Untersuchungshypothese benötigt. Bei den 243ern ist 243 = 0 modulo 3, sodass die direkte Summe oben dort versagt.

## Schur-Reduktion

Die 14 Nachbarn einer Wurzel x bilden sieben Paare mit Tauschmatrix F14. Jede der 84 Außenecken trägt als Adresse ihre zwei Nachbarn unter den Labels, aus verschiedenen Paaren. B ist die 14 × 84-Inzidenzmatrix dieser Adressen, T die äußere Adjazenzmatrix. Der Labelblock D = I + 2F14 − J ist invertierbar.

    D^(-1) = (2F14 − I)/3 + J/[3(3−14)]
    V = 2B − J
    R = (I + 2T − J − Vᵀ D^(-1) V)/2
      = T + (I + 3J + 2Bᵀ F14 B − Bᵀ B)/2

Beim Eliminieren von D verschwindet auch die Zeile der Wurzel. Ihr Diagonalkorrekturterm ist 14/(3−14) = 0 modulo 7, der Außenkorrekturterm (4−14)/(3−14) = −1 modulo 7. Damit Rang R = g − 14 = 20.

## Gegenüberliegende Sterne

Wähle ein Partnerpaar a,a'. Die anderen zwölf Labels heißen 0,…,11, und F tauscht 0↔1, 2↔3, …, 10↔11. Die beiden Sterne bestehen aus X_ai und X_a'i. Innerhalb jedes Sterns ist die Nachbarschaft ein perfektes Matching P bzw. Q, weil jede Kante mit dem Label genau ein Dreieck bildet. Zwischen den Sternen gibt es ein Matching U, weil X_ai und a' bereits a als einen von zwei gemeinsamen Nachbarn haben. U_ij = 1 bedeutet U(i) = j. Der 24er-Hauptblock H von R hat die Form

    H11 = P + F + J,    H22 = Q + F + J
    H12 = U + F + 3I − J,    H21 = H12ᵀ

In Permutationsspalten gibt die hexadezimale Ziffer an Position i den Bildpunkt an, 0-basiert. Beim Tabellenimport als Text lesen. Die 10.395 Matchings liefern 108.056.025 geordnete Paare. Die Gruppe der Ordnung 2^6·6! = 46.080 liefert 3.580 Bahnen, davon 362 unter Tausch fest, zusammen 1.971 ungeordnete Bahnen. Die Burnside-Kontrolle summiert Fixpunktzahlen über die signierten Zyklentypen. Zyklen derselben Länge l können zu zweit auf l Arten gekoppelt werden oder bei geradem l einzeln antipodal gepaart werden. Beim Sterntausch zählt die Fixpunktzahl des Quadrats. Eine zweite Rechnung erzeugte Vertreter und prüfte Tausch-Involution und Massensumme.

## Pilot mit P = Q = F

Nur die erste Matchingbahn, ID 0, ist weiter untersucht. U wird bis auf gleichzeitige Umbenennung klassifiziert. Dazu wird U in Zyklenschreibweise fixiert und F variiert. Der Zentralisator von U wird von Zyklusrotationen und Vertauschungen gleich langer Zyklen erzeugt. Eine Bahn von F unter diesem Zentralisator mit Länge b liefert 46.080 b / |Z(U)| beschriftete U bei festem F. In den Arbeitslisten stehen deshalb F und U in derselben variablen Beschriftung. Die Summe der Gewichte beträgt 12! = 479.001.600. Es wurde kein zusätzlicher Quotient U ↔ U^(-1) genommen.

Falls U einen Zweizyklus i ↔ F(i) enthält, haben X_ai und X_a'i mindestens die drei gemeinsamen Nachbarn i, X_a,F(i) und X_a',F(i). Solche Fälle heißen overlap. In allen übrigen Fällen zählen wir den modularen Rang h von H. Bei h > 20 ist die Erweiterung für g = 34 ausgeschlossen (rank).

## Erweiterung um einen Punkt

Für die 60 Adressen v = {j,k} außerhalb der beiden Sterne ist k ungleich F(j). Bezeichne ihren 12-dimensionalen Indikator mit v. Jede Adresse braucht zwei Kontakte A im ersten und zwei Kontakte B im zweiten Stern, weil sie mit jedem der Labels a und a' genau zwei gemeinsame Nachbarn hat. In jedem Stern können die zwei Kontakte keine Partner sein, denn diese sind im Pilot benachbart und haben schon das Sternlabel gemeinsam. Außerdem kommt jedes Nichtpartnerpaar als Kontaktpaar genau einmal vor. Es hat das Sternlabel als ersten und noch genau einen Außenpunkt als zweiten gemeinsamen Nachbarn.

Die neue Spalte im Restblock ist b_v = (d + A, d + B), d = 5·1 + Fv + 3v. Der Diagonaleintrag ist 1. Für h = 19 oder 20 muss b_v im Bild von H liegen, da der Rang der symmetrischen Erweiterung sonst um zwei steigt. Bei h = 20 ist für eine Lösung Hz_v = b_v zusätzlich b_vᵀz_v = 1 notwendig. Dieser Wert hängt nicht von der Wahl der Lösung ab. In jedem Schritt dürfen die bereits sichtbaren gemeinsamen Nachbarn für ein Paar die Obergrenze 2 minus Adjazenz nicht überschreiten.

Die restliche Kapazität für ein sternübergreifendes Paar i,j beträgt

    Cij = 2 − [U(i)=j] − [i=j] − [U(F(i))=j] − [U(i)=F(j)].

Jede Belegung verbraucht eine Einheit für alle vier Paare A × B. Eine leere Domäne (empty), ein unerreichbares Kontaktpaar (pair) oder eine unerreichbare positive Kreuzkapazität (cross) schließen aus.

## Paartest für h = 20

Der gemeinsame Schur-Rest muss identisch null sein. Für v ungleich w ist daher

    T_vw = z_vᵀ b_w − (3 + 2 vᵀFw − vᵀw)/2   in F₇.

Für jede Belegung von v muss es für jedes andere w mindestens eine Belegung geben, die je Stern ein anderes Kontaktpaar benutzt, den Wert 0 oder 1 liefert und bei den sichtbaren gemeinsamen Nachbarn von v,w die Paarobergrenze einhält. Fehlt diese Unterstützung, darf die Belegung gestrichen werden. Ein Durchgang über geordnete Paare in aufsteigender anfänglicher Domänengröße mit lexikografischer Bindung garantiert keinen Fixpunkt. arc heißt im ersten Durchgang verworfen. open heißt in der jeweiligen Prüfstufe weiter offen.

## Ergebnis

| h | Nach Rangtest | empty | pair | cross | arc | offen | Bearbeiter |
|---|---:|---:|---:|---:|---:|---:|---|
|17|20|–|–|–|–|20|Chatty|
|18|56|–|–|–|–|56|Chatty|
|19|234|172|13|4|–|45|Claude|
|20|873|448|129|10|179|107|Ada|

Aus 12.634 U-Bahnen bleiben nach Zweizyklus- und Rangtest 1.183, dann 407 und zuletzt 228. Gewicht 1.290.549. Die Striche bezeichnen nicht angewandte Prüfstufen. Die Tabelle zählt den jeweils ersten Widerspruch. Die Kontrollrechnung auf je zwölf 39er-Hauptblöcken pro Rang 17 bis 22 ergab in allen 72 Fällen den Rang 14 + h. Die Einzelprüfung mit direkter Spaltenrechnung und mit gruppierten Restwerten lieferte identische Entscheidungen in allen 1.107 Fällen. Das sind interne Kontrollen. Keine vollständige Erweiterung und kein Ausschluss des Rangs folgen daraus.
