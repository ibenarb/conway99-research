# Die Auswahl der 60 Fernstationen bei festem Dreieckskern

Beweisvorschlag vom 27. Dezember 2026 · zur externen Prüfung · [Übersicht](README.md)

## 1. Ergebnis und Voraussetzungen

Fixiert sind der beschriftete Kern eines Dreiecks, eine positiv definite gerade ganzzahlige Gittererweiterung vom Rang 44 mit diesem Kern und die dazugehörige vollständige Kandidatenliste aus §2. Ein **Name** ist ein zulässiges Stellenpaar im ersten Flügel. Sein **Fach** enthält alle zugehörigen Kandidaten. Eine vollständige Eingabe für die Endprüfung besteht aus einer Reihenfolgenummer und einer Wahl je Fach. Dieselbe Belegung kann mehrfach auftreten.

**Ohne zusätzliche Einschränkung der Wurzelachsen** genügen nach der Paarprüfung höchstens 5.795 Kandidaten und weniger als $1{,}876\cdot10^{51}$ vollständige Eingaben je fester Form. Bei höchstens einer Wurzelachse in derselben Erweiterung sinken diese Grenzen auf 4.286 und $1{,}511\cdot10^{46}$. Eine Wurzel ist ein Gittervektor vom Normquadrat zwei. Die Achse identifiziert die beiden Vorzeichen.

Die Argumente in §§2–6 benötigen keine Annahme über den Rang modulo sieben. Die stärkeren Varianten nennen ihre Zusatzannahmen jeweils eigens. §7 übernimmt frühere Schranken für die Erzeugung der Formen ausdrücklich als Hypothesen. Die Zeiten in den Tabellen setzen beispielhaft eine Millisekunde je gezählter Einheit an.

## 2. Gemeinsame, rangfreie Koordinaten

A sei eine symmetrische 0/1-Matrix mit Diagonale null. Für einen Graphen mit den geforderten Parametern gilt

$$
 A\mathbf 1=14\mathbf 1,\qquad A^2=12I-A+2J,\qquad
 B=3I-A+J/9,\quad B^2=7B,\quad B\mathbf 1=0.
$$

B hat Rang 44 nach der Spur. Schreibe $B_{ij}=(s_i,s_j)$ in einem euklidischen Raum der Dimension 44. Dann gelten $\sum s_i=0$ und $\sum s_i s_i^t=7I$. Die Stationen sind die Vektoren $s_i$. Für die Ränge modulo sieben ist in dieser Notiz immer $g=\mathrm{rk}_{\mathbb F_7}B$ gemeint. Wegen $B\equiv3(I+2A-J)\pmod7$ ist dies der Seidel-Rang des Projekts.

Jede Kante schließt genau ein Dreieck. Ein geordnetes Dreieck hat drei disjunkte Flügel zu je zwölf Punkten. Im Flügel und zwischen zwei Flügeln liegt je ein perfektes Matching, unmittelbar nach den gemeinsamen Nachbarzahlen mit den Zentren. Die übrigen 60 Punkte treffen jeden Flügel in zwei nicht gepaarten Stellen. Jedes der 60 zulässigen Paare eines Flügels kommt genau einmal vor. Denn außer dem zugehörigen Zentrum ist genau ein gemeinsamer Nachbar erforderlich und die Kreuzmatchings lassen keinen weiteren Flügelpunkt zu. Man fixiere die Namen des ersten Flügels. Ein Name bezeichnet ein Paar, keine weitere anonyme Nummerierung der 60 Punkte.

Ein universeller Eingabesatz besteht aus dem beschrifteten 39er-Kern, einer vollen Form mit eingebettetem Kern und der Auswahl eines Vektors je Name. Die letzten beiden Flügelnamen und sämtliche Kanten folgen aus den Produkten. Zum eindeutigen Vergleich bis auf Isomorphie kann man das lexikographische Minimum der Adjazenzwörter über alle geordneten Dreiecke und alle matchingtreuen Nummerierungen des ersten Flügels verwenden. Die anderen Flügel werden durch die Kreuzmatchings zu diesem benannt. Die kanonische Darstellung dient nur zur Definition des Vergleichs. Die Abschätzungen teilen nicht durch die Anzahl der möglichen Darstellungen. Verschiedene Wege zur selben Lösung bleiben bezahlt.

Ein einfacher, teurer Vollständigkeitsbeweis ohne ältere Rang- oder Auswahlsätze ist wie folgt möglich. Alle sechs Matchings einschließlich der drei Binnenmatchings des Flügelgraphen sind vor Festlegung von Koordinaten endlich aufzählbar. Ergänze einen unabhängigen Teil des Kerns bis zum Rang 44 durch echte Fernstationen. Für diese sind ihre drei Namen und alle gegenseitigen Kanten endliche Eingaben. Erzeuge die ganzzahlige volle Form aus den Differenzen aller so bekannten Stationen zu $s_0$ und $3s_0$, wobei 0 ein Zentrum ist. Diese Form ist gerade und ganz nach dem Gram. Im echten Graphen ist sie ein Untergitter von
$M=\langle s_i-s_0,3s_0\rangle_{\mathbb Z}$. Jedes ganze Übergitter liegt im Dual der vollen Form. Die Untergruppen der endlichen Diskriminanzgruppe liefern deshalb auch M. Damit ist die endliche Erzeugbarkeit gezeigt. Für den Aufwand des anderen, auf maximalen geraden Erweiterungen beruhenden Verfahrens gelten die Voraussetzungen aus §7.

Für jede feste Form $M'$ mit $M\subseteq M'\subseteq M^*$ gerade und ganz werden aus $s_0+M'$ alle Vektoren vom Quadrat $28/9$ mit genau den geforderten Produkten am 39er-Kern genommen. Die Liste ist endlich. Ausschließlich verschiedene Vektoren zählen. Die echte Wahl liegt darin. Unmögliche vorgeschlagene Formen ohne solche Realisierung dürfen mit den unten hergeleiteten notwendigen Schranken verworfen werden.

## 3. Die ganzzahlige Gleichung der Auswahl

Setze $h(u,v)=(u,v)-1/9$. Die Werte zwischen Fernkandidaten sind ganz, da $u-s_0,v-s_0$ im ganzen Gitter liegen und beide Produkt −3 mit $s_0$ haben. Verschiedene Kandidaten haben $h\le2$. Für jeden Kandidaten u und eine hypothetische echte Auswahl, einschließlich der 39 Kernpunkte, setze $h_i=h(u,s_i)$. Es gilt

$$
 \sum h_i=-11,\quad \sum h_i^2=23,\quad
 (A+4I)h=-2\mathbf1,\quad \sum_i h_i(h_i+1)/2=6 .
$$

Dies folgt aus den Rahmenidentitäten und $BA=-4B$. Falls $h_i\le-2$, sind mindestens sechs positive Nachbareinheiten nötig. Der eigene Verbrauch im letzten Budget lässt höchstens fünf positive Einheiten zu. Daher werden beide Enden jedes Paares mit $h\le-2$ aus der ursprünglichen Liste markiert und ausgeschlossen. Dieser Schluss setzt keine Gleichzeitigkeit der beiden Vektoren in der Auswahl voraus. Der eine wäre wahr, der andere immer noch ein Vektor mit den genannten Identitäten.

Auf der bereinigten Liste sei $R_{uv}=h(u,v)(h(u,v)+1)/2$ für verschiedene Vektoren, mit Diagonale null. Gewichte 1 bzw. 3 kommen bei $h=1$ bzw. 2 vor. Alle übrigen Gewichte sind null. Für den binären Auswahlvektor z gilt

$$
             (6I+R)z=6\mathbf1.
$$

Jeder Kernkontakt hat Gewicht null. Jeder gewählte Vektor verbraucht sein ganzes Budget selbst. Mit genau einem Vektor je Name ist die Gleichung auch hinreichend, sofern die vorgeschriebenen Kernkontakte stimmen. Denn alle verschiedenen gewählten Vektoren haben dann $h=0,-1$. Für die 99 so erhaltenen Vektoren hat der neunfache Gram G Diagonale 28 und sonst 1 oder −8. Bei e Kanten gilt $18e\le99^2+27\cdot99$ aus Positivität der Gesamtsumme. Zugleich

$$
 (28\cdot99)^2\le44\operatorname{tr}G^2
 =44(783\cdot99+99^2+126e)\le44(972\cdot99+8\cdot99^2).
$$

Hier ist $G=27I+J-9A$ mit der aus den Produkten abgelesenen symmetrischen Adjazenzmatrix A. Die beiden äußeren Werte sind gleich. Das erzwingt $G\mathbf1=0$ und $G^2=63G$. Die Gleichungen aus §2 folgen. Eine etwaige Teilastzuordnung muss danach separat stimmen. Für die Zählung genügt die schwächere Prüfung der Konfliktfreiheit. Der Prüfer am Ende braucht die vollständige Adjazenzmatrix nur einmal auszulesen.

## 4. Zwei Schranken ohne Annahme über Fano

### 4.1 Die schweren Konflikte

Jedes Paar mit $h(u,v)=2$ hat eine Differenz r vom Quadrat 2. Diese ist senkrecht zu den drei Zentren und hat ganze Produkte mit allen wahren Stationen. Die Kontakte a haben Summe null, Quadratsumme 14 und $Aa=-4a$. Kein Betrag kann mindestens zwei sein, denn dafür wären acht Einheiten der Gegenseite nötig, während die positive und die negative Masse je höchstens sieben sind. Damit gibt es je sieben Plus- und Minusstellen. Jede Stelle trifft genau vier der Gegenseite und keine der eigenen Seite. Zum Nachweis zähle die Paare von Plusstellen bei den sieben Minusstellen. Mindestens $7\binom42=42$ sind nötig und die Obergrenze ist $2\binom72=42$. Entsprechend auf der Gegenseite. Jede Stelle außerhalb des Trägers trifft höchstens eine Stelle je Seite.

Zwei verschiedene solche Achsen sind orthogonal. Sonst orientiere sie mit Produkt eins. Die Differenz ist wieder eine Wurzel mit ganzen Stationskontakten. Auf dem Schnitt stimmen die Zeichen überein. Nach dem Rahmen umfasst der Schnitt sieben Stellen. Bis auf gemeinsamen Vorzeichenwechsel seien a davon positiv, $a\le3$. Die mindestens vier nur beim ersten Vektor positiven Stellen benötigen je wenigstens drei Nachbarn unter dessen a nur dort negativen Stellen, weil sie außerhalb des zweiten Trägers liegen. Schon zwei würden bei $a=3$ drei Nachbarn teilen. Das ist unmöglich.

An jedem Kandidaten u hat jede solche Differenz $u-v$ das Produkt eins mit u. Jede Achse kann höchstens einmal auftreten. Bessel liefert $d/2\le28/9$, also höchstens sechs schwere Konflikte. Ein falscher Vektor hat höchstens einen schweren Konflikt mit einer echten Station. Zwei solche Stationen hätten wegen der Orthogonalität voneinander Abstand zum Quadrat 4, anstelle von 6 oder 8. Also gibt es höchstens 360 falsche Vektoren mit einem schweren Konflikt zu einer wahren Fernstation. Jeder von ihnen hat vier verschiedene wahre Konfliktpartner, alle anderen sechs. Unter der Zusatzannahme von höchstens einer Wurzelachse folgen Grad höchstens eins und höchstens 14 Sondervektoren, da die Achse nur 14 wahre Stationen trifft. Bei Wurzellosigkeit sind beide Werte null.

### 4.2 Eine kleinere Liste mittels Kugelpolynomen

Die Projektion aller Kandidaten auf den Raum der drei Zentren ist deren Summe geteilt durch zwölf, von Quadrat $1/36$. Normiere die Reste zum Quadrat eins. Sie liegen in Dimension 41, mit Skalarprodukten $t_h=(12h+1)/37$. Für die normierten Gegenbauer-Polynome der Sphäre in dieser Dimension gilt

$$
 P_0=1,\quad P_1=t,\quad
 (j+38)P_j=(2j+37)tP_{j-1}-(j-1)P_{j-2}.
$$

Die Matrizen der $P_j$ auf den Skalarprodukten sind positiv semidefinit nach dem Additionstheorem für Kugelfunktionen. Quelle für Normalisierung und Positivität ist O. R. Musin, The kissing number in four dimensions, Annals of Mathematics 168 (2008), https://annals.math.princeton.edu/wp-content/uploads/annals-v168-n1-p01.pdf .

Die Kombination $f=1+c_2P_2+c_3P_3+c_6P_6$ wird durch $f(t_{-1})=f(t_0)=f(t_1)=0$ bestimmt. Die positiven Koeffizienten sind

$$
 (c_2,c_3,c_6)=\left(\frac{232572489705}{79529380184},
 \frac{570229946475}{6768457888},
 \frac{1320299718533719}{318117520736}\right).
$$

Für n Punkte und höchstens d schwere Konflikte je Punkt folgt
$$
 n^2\le\sum_{u,v} f(t_{h(u,v)})\le n\frac{896508599400+54877100670d}{211514309}.
$$
Daher sind die ganzzahligen Obergrenzen für $d=6,1,0$ jeweils 5795, 4497 und 4238. Es handelt sich um eine Prüfung der gemeinsamen Liste, nicht um eine Unabhängigkeitsannahme über Namen.

### 4.3 Verbindung mit den tatsächlichen Flügelkontakten

Sei r eine Achse aus einem schweren Paar, R hier der Indikator ihres 14er-Trägers und C der Indikator der außenliegenden Punkte ohne Treffer im Träger. Aus §4.1 gilt $AR=2\mathbf1+2R-2C$. Anwenden von A liefert $AC=3(\mathbf1-R-C)$. Daher ist C unabhängig. Die drei Zentren liegen außerhalb des Trägers. Mindestens zwei der Zentren treffen daher je einen Plus- und einen Minuspunkt im zugehörigen Flügel. Die beiden getroffenen Stellenpaare sind disjunkt.

Ist eine echte Fernstation t Endpunkt eines schweren Paares mit $v=t-r$, so trifft t alle gerade bezeichneten Minusstellen und keine der Plusstellen. Dies folgt bereits aus den zwei zugelassenen Produkten zu den Kernpunkten. Zwei der Minusstellen können höchstens zwei gemeinsame Nachbarn haben. Die andere Orientierung liefert höchstens zwei weitere Stationen. Also gibt es **höchstens vier Sondervektoren pro Achse**. Die verwendeten Achsen sind paarweise orthogonal im 41-dimensionalen Komplement der Zentren. Das senkt die 360 aus §4.1 auf 164, bei einer Achse die 14 auf vier.

Nun sei höchstens eine Wurzelachse in der Erweiterung vorausgesetzt. Gibt es auf der bereinigten Liste ein schweres Paar, orientiere alle schweren Paare derselben Achse einheitlich als $(u,u-r)$ mit $(u,r)=1$. Die ersten Vertreter verschiedener Paare haben untereinander h gleich 0 oder 1. Bei −1 ergäbe der Vergleich mit dem zweiten Vertreter des anderen Paares −2. Bei 2 entstünde eine weitere Achse, denn die Differenz steht senkrecht zu r.

Die Projektion der Vertreter auf r hat Quadrat $1/2$. Wähle die beiden oben genannten Paare von Flügelstellen und sei w die Summe der vier Stationen, projiziert auf das Komplement der Zentren. Es gilt $w\perp r$ und $w^2\le12$. In der Tat hat die unprojizierte Summe Quadrat höchstens $12+16/9$, und schon die Projektion auf die Summe der Zentren hat Quadrat $16/9$. Jeder erste Vertreter hat Produkt $-4/3$ mit w. Vor Projektion sind es $-14/9$, davon gehören $-2/9$ zur gemeinsamen Zentralprojektion. Die zusätzliche gemeinsame Projektionslänge zum Quadrat beträgt somit mindestens $4/27$.

Projiziere die Vertreter von den Zentren, r und w weg und füge bei Bedarf eine einzige gemeinsame Koordinate hinzu, um genau den Überschuss über $4/27$ zurückzugeben. Die Dimension ist höchstens 40. Normiert ergeben sich die Produkte $x_h=(108h-61)/263$, denn $1/12-1/2-4/27=-61/108$. Benutze in Dimension 40 das Polynom

$$
 g_*(x)=1+\frac{549425795467528}{14376227003601}P_3(x)
          +\frac{5156415151077287}{14376227003601}P_4(x).
$$

Dabei lautet die Rekursion $(j+37)P_j=(2j+36)xP_{j-1}-(j-1)P_{j-2}$. Das Polynom verschwindet an $x_0,x_1$ und hat $397<g_*(1)<398$. Es gibt somit höchstens 397 schwere Paare. Im ersten Kugeltest darf man jetzt

$$
 n^2\le n f(t_3)+794 f(t_2)
$$

verwenden. Es folgt **n ≤ 4286**. Ohne schweres Paar gilt bereits 4238. Es wurden dieselben Vektoren in zwei Projektionen gezählt. Ein vermuteter Prozentsatz ausgeschlossener Fälle ist nicht eingeflossen.

## 5. Die unbekannte günstige Reihenfolge finden

Ein vollständiger Prüfpunkt nach der Formwahl besteht aus einer Reihenfolgenummer und einer durch sie decodierten Auswahl eines Vektors je Fernname. Gezählt wird jeder Aufruf der Endkontrolle, auch bei mehrfacher Darstellung. Ein schon gewählter echter Vektor bleibt vorgeschrieben. Nach k solchen Vorgaben bleiben m = 60 − k Namen. Nur k = 0, 1, 2 werden hier benutzt. Entferne ihre Namen und alle Konfliktpartner der Vorgaben. Kein noch möglicher falscher Vektor hat dabei einen seiner wahren Konfliktpartner aus einer richtigen Restlösung verloren. Ein solcher Konflikt hätte ihn selbst entfernt.

Bezeichne die Obergrenze vor den Vorgaben mit n, die Obergrenze der Sondervektoren mit E. Es bleiben höchstens $b=n-60$ falsche Vektoren. Auf der wahren Lösung betrachte einen falschen Vektor y im Fach a des ersten Flügels. Sobald ein wahrer Konfliktpartner gewählt ist, entfällt y. Zu jedem gewöhnlichen y markiere neben a fünf verschiedene andere Fächer wahrer Konfliktpartner, bei einem Sondervektor drei. Diese Wahl existiert, selbst wenn der wahre Partner aus a selbst ein Konfliktpartner ist. Die Markierungen sind nur Beweismittel. Der Generator muss sie nicht kennen.

Für $i=0,\ldots,m-1$ definiere

$$
 p_{i,j}=\binom{m-1-i}{j-1}/\binom{m-1}{j-1},\qquad
 A_i=1+\big((b-E)p_{i,6}+E p_{i,4}\big)/m,\qquad
 S=\sum_i(1-1/A_i).
$$

Sei $\pi$ eine Reihenfolge und $t_i$ die Zahl der noch angebotenen Vektoren im i-ten Fach auf dem richtigen Pfad. Für jede Markierung aus j Fächern mit ausgezeichnetem a definiere Z als $1/A_i$, wenn a an Position i zuerst unter den j Fächern steht, sonst null. Dann ist $\sum_i(t_i-1)/A_i\le\sum_y Z_y$. Bei einer gleichverteilten Reihenfolge hat Z Mittelwert $\mu_j=\sum_i p_{i,j}/(m A_i)$. Somit $(b-E)\mu_6+E\mu_4=S$. Es gilt $\mu_4\ge\mu_6$. Diese Rechnung benötigt keinerlei Unabhängigkeit der Konflikte.

### Eine feste Familie statt der unbekannten Lösung

Für jedes verwendete Tripel $(m,n,E)$ konstruiere einmal T = 4.000.000 Reihenfolgen. Es gibt höchstens $N=6\binom{60}6+4\binom{60}4=302333700$ markierte Mengen. Starte jede mit ganzzahligem Gewicht $w=10^{10}$. Setze $\lambda=1/25$. Pro Runde wähle eine Reihenfolge, für die

$$
 \sum w\,(1+\lambda Z)/(1+\lambda\mu_j)\ \le\ \sum w .
$$

Dies ist deterministisch möglich. Unter gleichverteilten Restpermutationen entspricht die linke Seite anfangs im Mittel der rechten. An jeder Position wähle man unter den übrigen Namen den lexikographisch ersten mit kleinstem bedingtem Mittel. Stand bereits eine Stelle der markierten Menge an erster Position innerhalb der Menge, ist Z bestimmt. Sonst verwende bei r übrigen Stellen ab Position l die Summe
$\sum_{i=l}^{m-1}\binom{m-1-i}{j-1}/(r\binom{r-1}{j-1}A_i)$.
Damit sind alle Mittel vorab tabellierbar. Aktualisiere jedes Gewicht auf die nächste ganze Zahl oberhalb oder gleich dem Summanden. Die Summe wächst je Runde höchstens um N. Alle Gewichte sind höchstens $N(10^{10}+T)$. Aus dem Produkt der einzelnen Faktoren, dem Aufrunden und $\log(N(1+T/10^{10}))<20$ folgt für **jede** Markierung

$$
 (\lambda-\lambda^2/2)\overline Z\le \lambda\mu_j+20/T .
$$

Denn für $0\le Z\le1$ gilt $\log(1+\lambda Z)\ge(\lambda-\lambda^2/2)Z$. Nach Summation über die falschen Vektoren und $\log t_i\le\log A_i+(t_i-A_i)/A_i$ gibt es für jede wirkliche Lösung eine Reihenfolge aus dieser einen Familie mit

$$
 \log\prod t_i\le\log\prod A_i+\delta,\qquad
 \delta=\frac{50}{49}\left(\frac b{8000}+\frac S{50}\right)<3/2 .
$$

Denn im Mittel gilt $\sum_y\overline Z_y\le(50/49)(S+b/8000)$. Von dieser Summe wird in der logarithmischen Abschätzung S abgezogen. Die letzte Ungleichung wird für jede verwendete Zeile rational geprüft. Wegen $\exp(3/2)<5$ genügt die ganzzahlige Grenze $L=\lceil5\prod A_i\rceil$.

## 6. Ausführbarer Zählbaum und Fehlversuche

Für jede der T Reihenfolgen startet das laufende Produkt bei eins. Bestimme das nächste Fach nach Entfernen aller mit der bisherigen Wahl unverträglichen Vektoren. Ist es leer oder würde die Multiplikation mit seiner jetzigen Größe t das Limit L überschreiten, stoppe **vor** der Verzweigung. Sonst erzeuge die t Kinder mit dem neuen Produkt. Die Reihenfolge der Vektoren in einem Fach kann lexikographisch nach ihren Koordinaten gewählt werden. Ein möglicher Graph hat nach §5 wenigstens einen vollständig verfolgten Pfad.

Eine Wurzel erhält Masse eins, jedes Kind den t-ten Teil der Elternmasse. Jeder erzeugte Knoten hat mindestens Masse $1/L$. Die Summe auf jeder Tiefe ist höchstens eins, auch bei früh sterbenden Zweigen. Daher fallen höchstens $TL$ vollständige Eingaben und $(m+1)TL$ Knoten einschließlich Fehlversuchen an. Weder eine Schätzung von Überlebensraten noch eine Aufzählung aller $60!$ Ordnungen wird gebraucht.

Für eine exakte Zählung auf konkreten Daten addiert man bei einem verzweigten Knoten die Kindzahlen, setzt einen vorherigen Abbruch auf null und einen Aufruf der Endkontrolle auf eins. Identische Teilprobleme lassen sich unter Speicherung der Restfächer, Konflikte, erforderlichen Kontakte, Position und Produkt zusammenfassen. Die Zahl der Aufrufe ist von der Zahl verschiedener akzeptierter Graphen zu unterscheiden.

| Dieselbe Endkontrolle je vorgegebener Form | Eingabedeckel | h bei 1 ms |
|---|---:|---:|
| Ungefiltertes Produkt bei n ≤ 5795 | 1,242 · 10^119 | 3,448 · 10^112 |
| Kugeltest und Reihenfolge, E = 360 | 1,594 · 10^52 | 4,428 · 10^45 |
| Zusätzlich reale Flügelkontakte, E = 164 | 1,876 · 10^51 | 5,211 · 10^44 |
| Dazu eine vorgegebene echte Station | 5,791 · 10^50 | 1,609 · 10^44 |
| Höchstens eine Achse, erste Fassung n ≤ 4497, E = 14, k = 0 | 8,130 · 10^46 | 2,259 · 10^40 |
| Dazu zweiter Kugeltest und Flügelkontakte, n ≤ 4286, E = 4, k = 0 | 1,511 · 10^46 | 4,197 · 10^39 |
| Dazu eine vorgegebene echte Station | 5,491 · 10^45 | 1,526 · 10^39 |
| Bei zwei vorgegebenen echten Stationen im Einachsenfall | 1,980 · 10^45 | 5,498 · 10^38 |

Die Vergleichszeile des ungefilterten Produkts folgt durch möglichst gleiche Fachgrößen bei fester Summe. Sie ist eine bewusst einfache Referenz, nicht der zuvor beste Erzeuger. Der faire Vergleich mit dem bisherigen Projekt folgt in §7. Zahlen und Zeiten werden separat aus den ganzen Werten nach oben gerundet.

Der Bau einer der großen universellen Familien benötigt nach Vortabellierung höchstens $100 T\cdot60^2 N<10^{22}$ elementare Tabellen- und Summenschritte im hier benutzten groben Kostenmodell. Die 100 dienen als Reserve je Summand mit tabellierten rationalen Faktoren. Die Summen können auf gemeinsamen Nennern gebildet werden. Das ist kein praktisches Vorhaben für den Rechner. Auch eine einzelne solche Vorarbeit ist nicht für 10.000 Stunden qualifiziert. Der Zählsatz ist ein Existenz- und Erzeugungsnachweis. Die Familie wurde nicht tatsächlich konstruiert.

## 7. Vergleich mit dem bisherigen allgemeinen Gitterweg

Grundlage des Vergleichs sind die [Rechnung zur ersten Fernstation](ERZEUGUNG.md) und die [protokollierten Profilzahlen](checks/dreiecksbit.log) vom 27. Dezember. Die beiden Kugelabschätzungen, die höchstens vier Ausnahmen je Achse und die Zählung über die Reihenfolgen sind Gegenstand dieser Prüfvorlage.

**Bedingungen für die Gesamtzahlen.** Der Vergleich setzt die vollständige Erzeugung bis zur Stationsliste und die dafür angesetzten Kosten voraus. Die früheren Gewichtssummen, Sättigungen, lokalen Ranguntergrenzen, die Linienwahl und die Gitterauslese wurden hier nicht unabhängig reproduziert. Das Protokoll hat zehn choice-Zeilen. Die allgemeine Auswahl im zweiten Index ist überall positiv. Die Zeilen mit k = 1 setzen voraus, dass jeder abgedeckte Weg die erste vorgeschriebene echte Fernstation und ihre Koordinaten mitführt. Bei einer Form ohne solche Markierung gilt sicherheitshalber die k=0-Zeile. Die genaue Summe der bezahlten ganzen Wege ist im Prüfer als TF hinterlegt, kleiner als $7{,}781\cdot10^{69}$. Die ausgewiesenen base-, front- und back-Anteile aller allgemeinen Namensvarianten zusammen bleiben mit Sicherheitsfaktor zwei unter $10^{82}$. Für Vorarbeit, Erzeugung bis zur Liste und die universellen Reihenfolgen reserviert die Rechnung zusammen $10^{90}$ Prüfplätze.

Für die erste Paarprüfung übernehmen wir als weitere Voraussetzung auch die frühere Obergrenze von $4\cdot60^3$ Rohkandidaten je Weg. Damit bleibt der Ansatz $(4\cdot60^3)^2$ je Weg stehen. Ein Knoten braucht mit vorbereiteter Konflikttabelle einen Durchgang zum Aktualisieren der noch zulässigen Einträge nach der letzten Wahl und einen zum Durchlaufen des nächsten Fachs. Ein gemeinsamer Abbruch vor allen Kindern kostet keine weiteren Kindknoten. Wie im älteren Verfahren zählt die ganze Endprüfung als ein Prüfplatz. Mit 100 Reserveplätzen je Knoten verwende ich
$$
 W=10^{90}+\mathrm{TF}\left((4\cdot60^3)^2+(2n+100)(m+1)TL\right).
$$
Der Prüfer gibt zusätzlich die konservative Variante mit $n^2+1$ anstelle von $2n+100$ aus. Die normale Suche muss pro Knoten keinen maximalen Grad neu ausrechnen. Die neue Regel braucht lediglich eine vorbereitete Reihenfolge und die aktuelle Fachgröße. Die Berechnung verwendet in jeder Zeile einen **einheitlich gültigen** Preis je Weg. Nur deshalb darf mit TF multipliziert werden.

| Annahmen im selben Erzeuger | Ganze Eingaben insgesamt | h bei 1 ms je ganzer Eingabe | Prüfplätze einschließlich Herstellung | h bei hypothetisch 1 ms je Prüfplatz |
|---|---:|---:|---:|---:|
| Alter allgemeiner Preis | separat nicht aus dem Log ablesbar | offen | 3,214 · 10^145 | 8,928 · 10^138 |
| Neuer Schluss ohne Einachsenannahme, k=0 | 1,460 · 10^121 | 4,055 · 10^114 | 1,041 · 10^127 | 2,892 · 10^120 |
| Derselbe, k=1 | 4,506 · 10^120 | 1,252 · 10^114 | 3,160 · 10^126 | 8,778 · 10^119 |
| Höchstens eine Achse, erster Kugeltest, E=14, k=0 | 6,325 · 10^116 | 1,757 · 10^110 | 3,509 · 10^122 | 9,747 · 10^115 |
| Dazu §4.3, E=4, k=0 | 1,176 · 10^116 | 3,265 · 10^109 | 6,218 · 10^121 | 1,728 · 10^115 |
| Dazu eine vorgeschriebene Station, k=1 | 4,273 · 10^115 | 1,187 · 10^109 | 2,223 · 10^121 | 6,175 · 10^114 |

Die neue obere Grenze für die Prüfplätze ist in der letzten Zeile um gut 80 Bit kleiner als die vorherige. Bei Beibehaltung der quadratischen Abrechnung je Knoten bleibt sie unter $4{,}709\cdot10^{124}$, entsprechend unter $1{,}308\cdot10^{118}$ hypothetischen CPU-Stunden. Das ist eine Veränderung von Obergrenzen. Weder wurde eine reale Beschleunigung gemessen, noch ist bewiesen, wie viele Graphen an den Filtern scheitern. Die alte allgemeine Rechnung selbst verwendet besondere Voraussetzungen im Schlussteil. Für den neuen Schluss ohne Einachsenannahme genügt die alte Kette bis einschließlich der Erzeugung aller Rohlisten.

Für den [reinen Ast](ERZEUGUNG.md) ist die vorhandene spezielle Kette unter $7{,}990\cdot10^{72}$ Prüfplätzen separat günstiger. Die Preise beider Wege werden weder additiv noch multiplikativ als gemeinsame Ersparnis beansprucht.

## 8. Praktische Alternative zur riesigen Reihenfolgenfamilie

Für eine konkrete Liste reichen eventuell eine oder wenige Reihenfolgen. Der folgende Test verlangt dafür ein Zertifikat. Scheitert er, bleibt der Zweig offen.

Bei festem Präfix entferne die Konfliktpartner bereits gewählter Vektoren aus den aktiven Fächern. Die Originalgleichungen aus §3 bleiben erhalten, auch für ausgeschiedene Vektoren. Fixiere deren Auswahlvariablen auf null und die Vorgaben auf eins. Die linearen Nebenbedingungen der folgenden Schranke sind rational prüfbar.

1. Wähle eine kleine nichtleere Familie von Ordnungen der restlichen Fächer. Nutze $0\le z\le1$, die Fachgleichungen aller drei Flügel, $(6I+R)z=6\mathbf1$, die vorgeschriebenen Kontaktzahlen und die gemeinsamen Rahmengleichungen.
2. Für einen aktiven Kandidaten u sei $s_{u,\pi}$ eine zusätzliche Variable zwischen null und $1-z_u$. Für jeden Konfliktpartner v aus einem früheren Fach fordere $s_{u,\pi}\le1-z_v$. Außerdem gilt $6s_{u,\pi}\le\sum_{v\text{ im gleichen oder späteren Fach}} R_{uv}z_v$. Für eine echte Lösung ist die Wahl eins genau für die im Augenblick ihres Fachaufrufs noch möglichen falschen Vektoren zulässig, wenn bis dahin nur die Konfliktregel verwendet wird. Hat die Summe der größten Gewichte je verbleibendem Fach schon den Wert unter sechs, setze s unmittelbar auf null.
3. Verwende positive rationale Vergleichszahlen $a_i$ an den Positionen i. Eine rationale duale obere Grenze D für das Maximum von
$$
 \frac1{|\Pi|}\sum_{\pi,u} s_{u,\pi}/a_{\mathrm{pos}_\pi(u)}
$$
garantiert einen Pfad mit Produkt höchstens
$$
 \prod_i a_i\ \exp\left(D-\sum_i(1-1/a_i)\right).
$$
Dies folgt durch dieselbe Logarithmusungleichung wie in §5. Eine obere rationale Rundung reicht. Negative Dualergebnisse zur Zulässigkeit genügen nur mit geprüftem Widerspruchszertifikat. Andernfalls bleibt die ursprüngliche vollständige Grenze gültig.

Insbesondere kann man auf kleinen Restlisten den teuren universellen Familienbau vermeiden. In einer praktischen Abrechnung muss der Zertifikatsbau selbst bezahlt werden. Für §7 wurde aus diesem Vorschlag keinerlei Rabatt abgezogen.

[praxis.py](checks/praxis.py) setzt eine einfache Folgerung aus Punkt 2 um. Kann ein aktiver Kandidat aus dem aktuellen Fach bei Ablehnung keine sechs Einheiten mehr erreichen, ist er erzwungen. Sind zwei verschiedene im gleichen Fach erzwungen, ist das Präfix leer. Jeder bereits gewählte Vektor hat zu einem aktiven Kandidaten Gewicht null. Deshalb ist die Prüfung auch nach früheren Entscheidungen zulässig. Der Code prüft diese Regel auf einem synthetischen Beispiel durch vollständige Enumeration und unter 720 Reihenfolgen. Der optionale Produktabbruch benötigt im allgemeinen Fall ein eigenes Deckungsargument. Der kleine Kontrollfall ist kein positiver Conway-Test.

## 9. Offener Ansatz über gemeinsame Kontaktspalten

Ein Ziel für teilweise belegte Kerne ist ein lineares oder semidefinites Widerspruchszertifikat. Ein solches Zertifikat für die gesamte Suche liegt bisher nicht vor.

Sei S ein bereits belegter Teil mit Gram C. Ein noch freier Punkt hat den Vektor b seiner Produkte zu S, also nur Werte $1/9,-8/9$. Für jeden noch freien Namen a sei $D_a$ die Liste aller b, die an den bisher festgelegten Stellen möglich sind. Alle drei Namen einer Station werden auf denselben Spaltenvariablen geführt. Für die Auswahl $z_{ab}$ mit genau einer Eins pro Name sind notwendig

$$
 \sum_{a,b} z_{ab} b=-C\mathbf1,\qquad
 \sum_{a,b} z_{ab}bb^t=7C-C^2,\qquad
 b\in\operatorname{im} C,\quad d_b=28/9-b^t C^+b\ge0 .
$$

Die ersten beiden Formeln sind die Blockgleichungen für den Rahmen. Für zwei ausgewählte Spalten b und c ist eine Kante $\epsilon$ nur möglich, falls
$$
 (1/9-\epsilon-b^t C^+c)^2\le d_b d_c.
$$
Alle Spalten nutzen dieselbe Form. Bei $C\succeq 0$ vom Rang 44, korrektem Kern, $b\in\operatorname{im} C$ und insgesamt 99 Stationen reichen $d_b=0$ für jede ausgewählte Spalte, die zwei Summen, die binäre Auswahl und die Ganzzahligkeit der gegenseitigen h-Werte. Die Vektoren sind dann eindeutig, und die Summen ergeben Gesamtsumme null und Rahmenkonstante sieben, weil S aufspannt. Das ganzzahlige Kontaktbudget aus §3 setzt für den Umkehrschluss ganzzahlige gegenseitige Kontakte voraus. Bei einer bloß rationalen Form muss man die binären Paarprodukte oder die Ganzzahligkeit zusätzlich prüfen. Tatsächlich verbraucht für jede Station der Diagonaleintrag $h_{ii}=3$ schon die vollen sechs Einheiten. Alle anderen ganzzahligen Einträge müssen daher 0 oder −1 sein.

Bei kleinerem Rang müssen die Restprodukte gleichzeitig einen positiven semidefiniten Gram vom Rang höchstens $44-\mathrm{rk}\ C$ bilden. Im modularen Modell prüft man stattdessen die volle Blockmatrix über dem jeweiligen Körper. Insbesondere wird eine rationale Pseudoinverse mit durch sieben teilbarem Nenner niemals blind modulo sieben reduziert.

**Die entscheidende Kopplung vor Rang 44.** Schreibe $(I+D)X=2J-XF$ für die Kontaktmatrix X der 60 Punkte zu den 36 Flügelstellen, den Flügelgraphen F und die 8-reguläre Fernadjazenz D. Dazu kommen
$$
 X^tX=12I+2J-F-F^2-\operatorname{diag}(J_{12},J_{12},J_{12}),\qquad
 D^2+D+XX^t=12I+2J.
$$
Diese Gleichungen sind die entsprechenden Blöcke von $A^2+A=12I+2J$. Je zwei Wörter müssen für dieselbe Kante und dieselben gemeinsamen Nachbarn stimmen. Für jeden versuchsweise gesetzten Spaltentyp werden die Summengleichungen deshalb mit seiner Auswahlvariablen multipliziert. Verwende gemeinsame Variablen für die gleichzeitige Auswahl zweier Typen und die Kante zwischen ihnen. Erzwinge die richtigen Randsummen, setze unverträgliche Paare auf null und verwende die Nachbarbilanz für jede bedingte Zeile. Für gemeinsame Nachbarn braucht man konsistente Dreierbelegungen. Das ist eine notwendige Relaxation, solange höhere Verträglichkeiten fehlen. Die ganze binäre Variante mit allen Adjazenzgleichungen ist exakt.

**Vor einer vollständigen F-Wahl.** Zwei Kreuzmatchings werden durch Nummerierung fixiert, ein Binnenmatching ebenfalls. Die übrigen Matchings bleiben gemeinsame Binärvariablen. In den Blockgleichungen auftretende Produkte benötigen dieselben Paarvariablen und Randsummen. Für den Schurtest benutzt man nur bereits numerisch festgelegte Hauptblöcke. Der Test darf bei einem unvollständigen F keine beliebige Ergänzung voraussetzen. Ein einziges rationales Farkas-Zertifikat für diese äußere Relaxation erledigt sämtliche vollständigen F und Gitter unter dem Präfix. Bei einem Dezimalresultat ohne exakte Kontrolle bleibt das Präfix offen.

## 10. Prüfstatus

[pruefen.py](checks/pruefen.py) rechnet mit exakten Brüchen. Das [Protokoll](checks/PRUEFLAUF.txt) enthält die Ergebnisse für alle neun Varianten. Die Zeilen für zwei vorgegebene echte Stationen sind hypothetisch. Die günstigste hier verwendete allgemeine Gesamtzahl setzt eine mitgeführte Station voraus. Die Kontrollen prüfen weder die gesamte vorgelagerte Erzeugung noch die mathematische Herleitung. Die vier Millionen Ordnungen wurden nicht erzeugt.

Zum Projektziel von 10.000 CPU-Stunden gehören auch Vorarbeit und Fehlversuche. Bei einer Millisekunde je einheitlichem Prüfplatz wären dafür höchstens 36 Milliarden Prüfplätze verfügbar. Das Kostenmodell liefert dafür bisher keinen Nachweis.
