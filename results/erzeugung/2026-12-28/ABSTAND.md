# Abstandssatz für zwei SRG(99,14,1,2)

Beweisvorschlag vom 26. Dezember 2026 · [Prüfprotokoll](checks/PRUEFLAUF.txt)

## Satz

Sind A und A' Adjazenzmatrizen zweier **nichtisomorpher** Graphen mit den angegebenen Parametern, so gilt bei jeder Beschriftung

$$
 \operatorname{rk}_{\mathbf Q}(A-A')\ge6,\qquad
 \operatorname{rk}_{7}(A-A')\ge5.
$$

Mindestens 20 Zeilen unterscheiden sich. Dieser Satz setzt weder einen bestimmten Seidel-Rang noch eine zusätzliche Schalenannahme voraus. Die Folgerung für eine gemeinsame Markierung ist stärker als die bloße Isomorphie, siehe unten.

## 1. Reelle Struktur

Sei $B=7P=3I-A+J/9$, P der Orthogonalprojektor auf den −4-Raum. Die SRG-Gleichung ist $A^2=12I-A+2J$. P und P' haben Rang 44. Setze $D=A-A'=7(P'-P)$, $L=\mathrm{im}D$, $F=A+A'+I$. Es gilt $FD+DF=0$. Daher ist L invariant unter F, D, A und A'. Der Kern von D ist die orthogonale Summe der gemeinsamen Bild- und Kernräume. Denn wenn $Px=P'x$, liegt der gemeinsame Wert in beiden Bildern, der Rest in beiden Kernen.

Ist der Schnitt der beiden Bilder von Dimension $44-h$, so hat L Dimension $2h$. Beide Projektoren haben darauf Rang h. D hat Signatur (h,h) auf L, denn auf jedem der beiden h-dimensionalen Kerne eines Projektors in L ist die Differenz definit. Insbesondere besitzt A auf L je h Eigenwerte −4 und 3. Es gilt $L\perp\mathbf1$.

Sei M hier die Menge der m geänderten Zeilen, $A_M=A[M,M]$, $d=2e(M)/m$. Der Raum L ist auf M getragen. Wegen $7P\succeq0$ ist $d\le g_m=3+m/9$. Auf dem orthogonalen Komplement von L in M bleibt der konstante Einheitsvektor mit Rayleighquotient d. Damit

$$
 md=\operatorname{tr} A_M^2\ \ge 25h+d^2 .
$$

Für $m\le7$ genügt $md-d^2\le m^2/4$, ab 8 gilt $g_m\le m/2$. Somit erfordert $h=2$ mindestens 16 und $h\ge3$ mindestens 20 Punkte. Bei $h=1$ reichen acht Punkte nicht.

## 2. Rang zwei und eine einzige ausgetauschte Nachbarstelle

Bei Rang zwei liegen die von den Koordinatenvektoren dargestellten nichtverschwindenden isotropen Vektoren für D modulo seinem Kern auf den beiden Nullgeraden einer hyperbolischen Ebene. Es gibt also zwei Gruppen U,V. Innerhalb jeder Gruppe verschwindet D. Der rechteckige Block zwischen ihnen ist ein äußeres Produkt zweier Vorzeichenvektoren. Beide sind ausbalanciert, weil $D\mathbf1=0$. Schreibe die Größen $2u,2v$. In A sind die beiden passenden Vorzeichenhälften vollständig miteinander verbunden. Sind u,v beide mindestens zwei, so müssen beide höchstens zwei sein, da kein Punktepaar drei gemeinsame Nachbarn hat. Dann wäre $m\le8$. Folglich hat eine Gruppe, etwa U, genau zwei Punkte.

Der Differenzvektor der beiden Punkte aus U liegt in L. Außerhalb M haben beide dieselbe Nachbarschaft, denn A bildet L nach L ab. Ihre Vertauschung überführt A in A'. Diese Vertauschung fixiert jeden gemeinsamen reellen Eigenvektor des −4-Raums punktweise als Vektor. Sie fixiert auch jeden Vektor modulo sieben, der zu sämtlichen Spalten von D orthogonal ist. Hierfür genügt, dass der Differenzvektor bis auf Vorzeichen selbst eine Spalte von D ist.

Bei Rang vier und nur einem Austausch in Zeile i ist $D e_i=\pm(e_j-e_k)$. Die Vertauschung j,k in A' lässt den gemeinsamen reellen −4-Raum unverändert und macht die i-te Zeile identisch. Nun ist $Pe_i$ für die beiden Graphen gleich und war zuvor nicht im gemeinsamen Raum, denn die Spalten beider Projektoren haben dieselbe Norm und dieselbe Projektion auf den gemeinsamen Raum. Bei vollständiger Lage der ersten Spalte darin hätte $P'e_i=Pe_i$ gegolten. Der Schnitt steigt also auf mindestens 43. Es gilt der Rang-zwei-Fall oder Gleichheit. Für die spätere Anwendung auf einen gemeinsamen Unterraum beider Stationscodes fixiert die erste Vertauschung diesen ebenso wie die mögliche zweite, da nach der ersten der Unterraum weiter in beiden Codes liegt.

Es bleibt exakt der Fall Rang vier mit mindestens zwei Austauschen an jeder geänderten Zeile. Der folgende endliche Beweis behandelt alle Größen m gleichzeitig.

## 3. Vollständige Reduktion der Differenzformen

Wähle einen regulären Hauptblock B₀ der Größe vier von maximalem absolutem Determinantenwert d. Er existiert, da die Koordinatenvektoren modulo dem Radikal die nichtentartete Form erzeugen. Wegen der Signatur ist $\det B_0=d>0$. Eine Hilfsumzeichnung mit diagonalen Vorzeichen und Permutationen der vier Koordinaten ist erlaubt. Die tatsächlichen Vorzeichen aller Zeilen werden später vollständig zurückgenommen. Insbesondere wird keine solche Umzeichnung als Operation an einem Graphen vorausgesetzt.

Die auf den vier Basisstellen gelesene Zeile v ist ternär, für eine geänderte Zeile ungleich null und erfüllt $v B_0^{-1}v^t=0$. Der Eintrag zwischen zwei Zeilen lautet $v B_0^{-1}w^t$ und ist ternär. Pro Richtung gibt es höchstens zwei solche v, nämlich ein Paar entgegengesetzter Zeilen. Wähle den Vertreter mit erster Nichtnullstelle positiv. Die vier Basisrichtungen sind Pflicht. Für jede Auswahl von vier Vertretern mit Zeilenmatrix V gilt

$$
 |\det V|\le d,
 \qquad \det(V B_0^{-1}V^t)=(\det V)^2/d .
$$

Damit kann die Richtungsmenge durch Ergänzung in fester Reihenfolge vollständig aufgebaut werden. Auch der Fall abhängiger Vierer ist erlaubt.

**Vielfachheiten.** Eine orientierte Zeile kann höchstens zweimal vorkommen. Sonst hätten zwei ihrer mindestens zwei positiven Zielpunkte drei gemeinsame Nachbarn. Kommt sie zweimal vor, so haben die beiden Zeilenpunkte mindestens alle positiven Zielpunkte gemeinsam. Deshalb beträgt die Zahl positiver Zielpunkte dann genau zwei und die Zahl negativer ebenfalls zwei. Pro Richtung ist die Gesamtzahl also höchstens vier, bei Gesamtzahl mindestens drei ist die Zahl geänderter Stellen genau vier. Jede Zeile hat eine gerade Zahl geänderter Stellen, mindestens vier. Verlangt werden außerdem $m\ge16$ und die Nullsumme der mit den tatsächlichen Vorzeichen wiederholten v. Diese Nullsumme ist äquivalent zu $D\mathbf1=0$, da die vier Spalten eine Basis bilden. Umordnungen identischer Richtungen und ein globaler Wechsel D zu −D in der Bedeutung des Austauschs der Graphen sind unschädlich. Im Prüfer wird nur die gleichzeitige Umkehr aller v ausgenutzt, die D unverändert lässt.

## 4. Zwei zwingende Zeilentests

Seien $C_+,C_-$ die Indikatoren der positiven bzw. negativen Einträge von D auf M. Sie sind erzwungene Teilgraphen von A und A'. Für beide gilt außerhalb der Diagonale $C_\pm^2+C_\pm\le2$. Zu einer Zeile i werden auf den Nullstellen außer der Diagonale dieselben zusätzlichen Nullen oder Einsen in beiden Graphen gewählt. Für die beiden erweiterten Zeilen c muss jeweils gelten

$$
 |c|\le14,\qquad (c C_\pm)_j+c_j\le2\quad(j\ne i).
$$

Außenpunkte können diese unteren Kosten nur erhöhen. Sei nun $\Pi$ der Orthogonalprojektor auf L in den m aktiven Koordinaten. Weil L invariant und zur Eins orthogonal ist, gilt auf L die Gleichung $(2A+I)^2=49I$, ebenso für A'. Daher muss jede der beiden Zeilen zusätzlich erfüllen

$$
 (2c+e_i^t)\Pi(2c+e_i^t)^t=49\Pi_{ii}.
$$

Der Prüfer wählt vier unabhängige Zeilen U von D und benutzt $U^t\operatorname{adj}(UU^t)U$ anstelle von $\Pi$. Der positive Nenner kürzt sich heraus. Eine einzige Zeile ohne gemeinsame Ergänzung verwirft die Differenz. Es werden keine Graphen erzeugt.

## 5. Prüfprotokoll und Unabhängigkeit

Die erste Rechnung benutzte zusätzlich die Paarsymmetrie der vier Eigenwerte, eine Schranke für ihre Beträge und eine numerisch ermittelte Basisliste. Der beigefügte Prüfer [differenz.py](checks/differenz.py) benötigt keine dieser Abkürzungen oder Eingabedateien. Er erzeugt alle $3^6$ Basisbeschriftungen über ihre expliziten Permutations- und Vorzeichenorbits. Determinanten, Nebenbedingungen, Projektoren und alle Tests rechnet er ganzzahlig.

| Stufe | Anzahl im Prüfer |
|---|---:|
| Basisvertreter mit positiver Determinante | 7 |
| Richtungsbestände mit gewählter Basis | 343 |
| Grobe Summe der Vielfachheitsräume vor Filtern | 7.823.104 |
| Zulässige Vielfachheiten vor der Vorzeichenwahl | 1.979 |
| Nach Orientierung und Nullsumme | 5.812 |
| Nach den beiden erzwungenen Teilgraphen | 104 |
| Nach den gemeinsamen Zeilentests | 0 |

Mehrfachvertretungen sind möglich. Die Vollständigkeit folgt aus dem maximalen Basisblock und der Wiederherstellung sämtlicher Orientierungen, nicht aus einer Behauptung, die Tabelleneinträge seien Isomorphieklassen.

## 6. Kleine modulare Ränge heben sich exakt

Für jede symmetrische ganzzahlige ternäre Matrix mit Nulldiagonale und Rang $k\le4$ modulo sieben ist der rationale Rang ebenfalls k. Rang null ist klar, Rang eins bei Nulldiagonale unmöglich. Wähle einen modulo sieben regulären k-Hauptblock B₀, $d=\det B_0,\ J_0=\operatorname{adj}(B_0)$. Die Existenz folgt wie oben über dem endlichen Körper. Für alle auf die Basis eingeschränkten Zeilen v,w und den zugehörigen Eintrag a gilt im Restkörper

$$
 vJ_0v^t=wJ_0w^t=0,\qquad vJ_0w^t=da .
$$

[hebung.py](checks/hebung.py) prüft für ausnahmslos alle solchen Blöcke und ternären Zeilen, dass die letzte Kongruenz bei den beiden Diagonalbedingungen die ganzzahlige Gleichheit erzwingt. Für k gleich 2, 3, 4 sind dies 2, 8, 484 beschriftete Blöcke und 50, 392, 311.652 geordnete Zeilenpaare, jeweils mit drei Werten a. Damit verschwindet das ganze Schurkomplement über den rationalen Zahlen. Dies beweist die zweite Rangschranke.

## 7. Konsequenz für die gemeinsame Markierung

Ein vorgegebener 42-dimensionaler reeller Teilraum des −4-Raums bestimmt einen realisierenden Graphen bis auf eine Permutation, die alle Vektoren der Markierung fixiert. Denn zwei Graphen hätten $h\le2$. Die oben benutzten Permutationen fixieren die Markierung.

Setze $C=\operatorname{im}_{\mathbb F_7}B$ und $\beta(Bx,By)=x^tBy$. Diese Form ist wegen der Symmetrie von B wohldefiniert und auf C nichtentartet. Der Code selbst ist für das gewöhnliche Skalarprodukt selbstorthogonal, denn $B^2=7B$. Die i-te Spalte $b_i$ von B erfüllt $\beta(b_i,u)=u_i$. Schreibe $g=\dim C$.

Im Fall $g=42$ seien $C,C'$ zwei mögliche Stationscodes mit den Formen $\beta,\beta'$. Ein gemeinsamer Unterraum U von Dimension a trage in beiden dieselbe eingeschränkte Form, auch wenn sie entartet ist. Im orthogonalen Raum $C\oplus(-C')$ ist die Diagonalkopie von U total isotrop. Alle 99 Paare der Stationsspalten $(b_i,b'_i)$ sind dazu orthogonal, weil beide mit einem markierten u den Wert $u_i$ paaren. Ihr Gram ist bis auf Vorzeichen D modulo sieben. Nach Division durch die Diagonalkopie bleibt Dimension $84-2a$. Bei $a\ge40$ ist der Differenzrang also höchstens vier. Die Hebung und der reelle Satz greifen. Die zum Schluss erforderlichen Vertauschungen fixieren U wegen der Selbstorthogonalität beider Codes.

**Abgrenzung.** Weder ein bloßer Rang noch eine abstrakte Isometrieklasse ist eine Markierung. Die 99 Koordinaten von U und die eingeschränkte Form müssen bekannt sein. Das Ergebnis ist eine Injektivitätsaussage über erfolgreiche Rekonstruktionen. Es ist kein Existenzbeweis, keine Schranke für die Zahl erfolgloser Versuche und kein Ausschluss des ersten hypothetischen Graphen.
