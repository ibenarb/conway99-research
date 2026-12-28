# Welche Eingaben genügen, um das Gitter zu bestimmen?

Die nachstehende Übersicht trennt den lokalen Rangschritt, die von früheren Projektresultaten abhängige Auswahl und den Gesamtaufwand. Es gelten die [Stationskoordinaten](SUCHRAUM.md) mit $B=3I-A+J/9$ und $g=\operatorname{rk}_{\mathbb F_7}B$. Ein Dreieck liefert drei Zentren und 36 Flügelstellen. L wird von den Differenzen dieser 39 Stationen zu einer Zentralstation und deren Dreifachem erzeugt. M bezieht alle 99 Stationen ein.

## 1. Die erste unabhängige Fernstation erhöht den binären Rang um zwei

Sei $D(L)=L^*/L$ die Diskriminanzgruppe. Sei T die Summe der drei Zentralstationen, L das Kerngitter zu einem Dreieck, w die Differenz einer Fernstation zu einer Zentralstation. Wegen der Koeffizientensumme drei liegt T in L. Seine Produkte mit Zentrum, Flügel und Fernstation betragen der Reihe nach $4/3,-2/3,1/3$. Somit

$$
           (T,L)\subset 2\mathbb Z,\qquad (T,w)=-1.
$$

Insbesondere ist T modulo 2L nicht null. Das gilt bei jeder rational konsistenten Kandidatenliste mit positivem Restquadrat, da schon die Kontakte am Kern diese Produkte bestimmen.

Ist w rational unabhängig über L, setze $W=L+\mathbb Z w$. Dem Gram von L wird eine Zeile und eine Spalte hinzugefügt. Die neue Spalte trifft das Radikal an T nichttrivial. Nach Abspalten eines regulären Teils nimmt der Rang daher um genau zwei zu. Mit $t=\dim D(L)[2]$ folgt

$$
                 \dim D(W)[2]=t-1 .
$$

Dafür ist keine Primitivität von w erforderlich. Dieser Schritt gilt vor der Sättigung von L. In einer größeren Ausgangsgruppe muss T nicht mehr im Radikal liegen.

## 2. Kurze Eingaben im reinen Ast

Der hier betrachtete Spezialfall heißt im Projekt $g=42,\ Q=f=0$. Das Stationsgitter hat dann Determinante 49. Die verwendeten Schalenannahmen umfassen das Fehlen neutraler Felder mit Quadratsumme 14 und die Beschränkung der physischen Klasse mit Ladung eins und Quadratsumme 23 auf die Stationen, bis auf Vorzeichen. **Für die folgende Rechnung setzen wir explizit die früheren Profil-, Träger- und Höhenschranken voraus.** Ihre Ableitung und die Existenz einer geeigneten Dreieckslinie sind kein Bestandteil der sieben kurzen Prüfungen.

Das Profil bezeichnet die Komponentengrößen des Flügelgraphen geteilt durch sechs, etwa 114 für 6, 6 und 24. Bei c Komponenten bleiben $h=7+c$ Dimensionen zu ergänzen. Für jeden der sechs Fälle verwendet die Rechnung eine Obergrenze t für die binäre Erzeugerzahl der Sättigungsgruppe und eine Obergrenze U für $\sqrt{(19/12)^h\det L/\det M}$.

| Profil | h | t | U |
|---|---:|---:|---:|
| 6 | 8 | 9 | 1.063.645 |
| 15 | 9 | 6 | 1.007.567 |
| 24 | 9 | 6 | 980.363 |
| 33 | 9 | 5 | 959.956 |
| 114 | 10 | 4 | 929.248 |
| 123 | 10 | 3 | 922.547 |

Einfügen einer unabhängigen Stationsdifferenz multipliziert die Determinante des aktuellen Gitters J mit dem Normquadrat ihrer orthogonalen Restprojektion. Im Projektionsgitter hat diese Projektion die Form $\ell r_0$ mit primitivem $r_0$. Die Sättigungsgruppe erhält einen zyklischen Quotienten der Ordnung $\ell$, wie man durch Projektion auf die neue Richtung sieht. Die binäre Erzeugerzahl wächst also bei ungeradem $\ell$ gar nicht und sonst höchstens um eins.

Bei j offenen Dimensionen wird vorausgesetzt, dass die Restquadrate zusammen $7j$ ergeben, einzeln höchstens $19/12$ sind und die folgenden Trägergrenzen erfüllen.

| j | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Positive Restquadrate mindestens | 18 | 21 | 23 | 24 | 25 | 27 | 31 | 36 | 40 | 45 |
| Projektionen ungleich null modulo zwei mindestens | 8 | 12 | 15 | 17 | 18 | 19 | 20 | 21 | 22 | 23 |

Bei den drei kleinsten binären Trägern kommt als obere Schranke für die Summe der jeweiligen Restquadrate $11/3,7,49/4$ hinzu. Der [rationale Prüfer](checks/gegenpreis.py) fragt für jede erlaubte Restindexmenge, wie klein die Determinante bei einem Fehlschlag aller Fortsetzungen sein könnte. Im vollen Rang entfernt er aus jeder Primärgruppe durch weitere Stationen Faktoren maximaler Ordnung. Die Bilder der Stationen erzeugen diese Gruppe. Bei Zweierbewertung e und höchstens t Erzeugern hat der größte Faktor Bewertung mindestens $\lceil e/t\rceil$. Für die anderen Primzahlen genügt mindestens eine Einheit je Schritt.

Die Funktion **possible** arbeitet mit Kehrwerten. Sie kombiniert die Mindestgröße eines scheiternden Endindex mit den obigen Summen- und Einzelgrenzen in umgekehrter Reihenfolge. Die 24 ausgegebenen Werte sind rationale Obergrenzen nach Multiplikation mit $U^2$, dezimal angezeigt. Jeder liegt unter eins. Für die Schlussrechnung würde Scheitern mindestens eins verlangen.

| Zusätzliche echte Fernstationen höchstens | Zulässiger Restindex $[M:J]$ | Geradenversuche und mögliche Gitter je passender Eingabe höchstens |
|---:|---|---:|
| 22 | 1 | 1 |
| 21 | Teiler von 2 | 5 |
| 20 | Teiler von 6 | 11 |
| 19 | Teiler von 9 oder von 60 | 73 |

Die Auswahl kann von Zeile zu Zeile wechseln. Bei 19 Stationen bestimmt die Determinante den tatsächlichen Index. Es werden daher die beiden Indexalternativen durch ihr Maximum erfasst. Eine solche Eingabe muss die Namen der Stationen und ihre gegenseitigen Kontakte bereits enthalten. Die 73 begrenzen ausschließlich die anschließende Gitterergänzung.

### Wie die Zahl 73 entsteht

Sei J von vollem Rang, $n=[M:J]$ bei einer wahren Belegung. Am Primort p sei $b=v_p(n)$, D der p-Teil der Diskriminantengruppe von J mit Ordnung $p^{2b+2[p=7]}$. Die zugehörige Untergruppe H für M hat Ordnung $p^b$ und ist isotrop für die Quadratik halbes Normquadrat modulo eins. Das folgt direkt durch Reduktion der ganzzahligen Produkte und geraden Normen modulo J. Umgekehrt hebt man eine solche Untergruppe durch Aufnahme aller ihrer Vertreter in das duale Gitter.

Schreibe $[m]_p=(p^m-1)/(p-1)$ für die Zahl der Geraden in m Dimensionen. Sei d die Erzeugerzahl von D und r diejenige von H. Aus der Nichtentartung ist $D/H^\perp$ dual zu H. Da $H^\perp/H$ Ordnung $p^{2[p=7]}$ hat, gilt

$$
 d\le 2r+2[p=7].
$$

Für b>0 muss man nur Geraden eines **festen** Unterraums von D[p] der Dimension

$$
 m=d+1-\max(1,\lceil(d-2[p=7])/2\rceil)
 \le b+1+2[p=7]
$$

versuchen. Denn H[p] hat Dimension r und muss diesen Unterraum nichttrivial schneiden. Bei jeder isotropen Geraden l ergibt sich als nächster Diskriminantenmodul $l^\perp/l$. Die Suche wird mit b−1 fortgesetzt. Jeder echte Weg wird mindestens einmal erfasst, da nach dem Schnitt H/l wieder eine zulässige Untergruppe ist. Erzeugt man die Primteile getrennt, so erhält man die globalen Ergänzungen durch ihr kartesisches Produkt. Die Primteile sind orthogonal.

Die Kosten $C_{p,b}$ aller Geradenversuche, auch der unmittelbar gescheiterten, erfüllen somit mit $C_{p,0}=0$

$$
 C_{p,b}=[b+1+2[p=7]]_p(1+C_{p,b-1})
$$

als obere Grenze. Für die Anzahlen $S_{p,b}$ verschiedener fertiger Gruppen beginnen wir mit eins bei b=0 und verwenden bei sieben jeweils die Multiplikation mit der Geradenzahl. Die übrigen Primstellen erlauben die bessere Schranke

$$
 S_{p,1}=2,\qquad S_{p,b}=[b]_p S_{p,b-1}\quad(b\ge2).
$$

Hier der Beweis. Bei p ungleich sieben ist H selbstorthogonal im Sinne $H=H^\perp$. Falls D nicht elementar ist, schneidet H den Raum $D[p]\cap pD$ nichttrivial. Für nichtelementares H folgt dies durch Multiplikation eines Elements höherer Ordnung mit der passenden p-Potenz. Bei elementarem H ist $pD\subset H^\perp=H$. Die Dimension dieses Raums ist höchstens b, denn jeder darin zählende zyklische Faktor von D hat Ordnung mindestens $p^2$. Das gibt die behauptete Multiplikation.

Bei elementarem D nehme man irgendeine existierende Gruppe H, andernfalls ist nichts zu zählen. Außerhalb H hat jede H-Nebenklasse höchstens $p^{b-1}$ Vektoren mit verschwindendem Quadratikwert. Denn bei Addition von H ändert er sich nach einer nichttrivialen Linearform mit Werten der Ordnung p. Das gilt auch bei p=2, selbst wenn andere Quadratikwerte Viertel enthalten. Es gibt also höchstens

$$
  \frac{p^b-1+(p^b-1)p^{b-1}}{p-1}
       =[b]_p(1+p^{b-1})
$$

isotrope Geraden.

Jede mögliche Gruppe enthält genau $[b]_p$ dieser Geraden. Das Zählen der Inzidenzen liefert den Faktor $1+p^{b-1}$, bei $b=1$ genau zwei und darüber höchstens $[b]_p$. Wiederholte Untergruppen werden vor dem Kombinieren vereinigt.

Für Index 9 sind das $13(1+4)=65$ Geradenversuche und höchstens $4\cdot2=8$ Gruppen. Für Index 60 ergeben sich $28+4+6=38$ Versuche und höchstens $6\cdot2\cdot2=24$ Gruppen. Bei den Teilern steigen diese Grenzen nicht. Für Index 6 erhält man $3+4+2\cdot2=11$, für Index 2 insgesamt $3+2=5$.

## 3. Weitere Reichweite und offene Kosten

Auf einem anderen Weg über 41 verbleibende Namen kommt das interne Ergebnis zu einem ungepaarten Nachbarpaar auf mindestens drei volle Erzeugungen unter fünf möglichen Dreiecken. Es setzt unter anderem die binären und ternären Fallprüfungen vom 27. Dezember voraus. Dieser Teil wurde hier nicht neu berechnet. Insbesondere folgt daraus keine gemeinsame Wahl mit der 19er-Zeile.

Die direkte Herstellung der 19er-Eingaben im Profil mit zehn fehlenden Dimensionen hat im Projektmodell eine Obergrenze von $1{,}255\cdot10^{138}$ Prüfplätzen je festem Flügelgraphen. Der getrennte spezialisierte Weg bleibt unter $7{,}990\cdot10^{72}$ Prüfplätzen im reinen Ast. Die [übernommenen Summen](checks/dreiecksbit.log) des früheren allgemeinen Weges enthalten weniger als $7{,}781\cdot10^{69}$ ganze Erweiterungswege und eine damalige Obergrenze von $3{,}214\cdot10^{145}$ Prüfplätzen. Diese Zahlen sind Eingangsannahmen für den [Vergleich der allgemeinen Verfahren](SUCHRAUM.md). Die neue Rechnung betrifft dort die Auswahl **nach** Erzeugung der Form. Sie übernimmt keine Ersparnis des reinen Astes.
