# Welche vollständigen Zeilen darf man vergessen?

## Satz

Für einen SRG(99,14,1,2) genügen **74 beliebige vollständige Zeilen** der Adjazenzmatrix, einschließlich ihrer Einträge in den 25 ausgelassenen Spalten. Alle übrigen Zeilen folgen bei fester Beschriftung. Schon 73 beliebige vollständige Zeilen genügen bis auf eine Umbenennung der ausgelassenen Punkte. Beides gilt rangfrei. Unter der Annahme der Existenz eines Graphen ist die erste Grenze scharf.

Es genügt ein lokaler Test an einer Zeile mit kleinstem Restgrad. Das Verfahren kann daher auch erfolglose Eingaben ohne Rekursionsbaum verwerfen. Ein induzierter Teilgraph ohne die Einträge zum fehlenden Teil ist eine andere Aufgabenstellung.

## Beweis

Schreibe M für die m ausgelassenen Punkte und E für den Rest. Der Innengrad jedes Punktes in M ist bekannt. Wähle einen Punkt p mit kleinstem Innengrad g. Für $g=0$ ist die innere Nachbarschaft leer. Alle folgenden Mehrdeutigkeitsprüfungen betreffen $g>0$. Aus der Positivität von $3I-A+J/9$ folgt $\sum_{i\in M}d_M(i)\le m(3+m/9)$ und $g\le\lfloor3+m/9\rfloor$.

Betrachte alle g-Teilmengen von $M\setminus\{p\}$ als Kandidaten für die inneren Nachbarn von p. Verlange die richtigen gemeinsamen Nachbarzahlen mit allen Punkten aus E. Verlange außerdem höchstens einen gemeinsamen Nachbarn in E mit jedem gewählten Punkt.

Unterstelle eine echte Lösung mit innerer Liste T und einen zweiten Kandidaten T'. Dieser braucht selbst keine Lösung zu sein. Sei $N=T\setminus T'$, $P=T'\setminus T$, $k=|N|=|P|\ge1,\ l=2k$. Schreibe e, z für die Kantenzahlen in N, P und c für die Kantenzahl zwischen ihnen, stets in der echten Lösung. Wegen der sieben Nachbarpaare gilt $2e\le k$. Jeder Punkt aus P trifft höchstens zwei echte Nachbarn von p, also $c\le2k$.

Setze $n_i=|N(i)\cap N|,\ w_i=|N(i)\cap P|$, wobei $N(i)$ hier die gesamte Nachbarschaft bezeichnet. In E ist $n_i=w_i=:s_i$. Für $\delta={\bf1}_P-{\bf1}_N$ gilt $(A\delta)_p=-k,\ (A^2\delta)_p=k$. Die Summe von $w_i-n_i$ auf N ist $c-2e$, auf den $g-k$ unveränderten inneren Nachbarn ist jeder Summand mindestens −1. Folglich $c\le g+2e$ und bei $g=k$ sogar $c=k+2e$.

Beide Mengen N und P haben dieselbe Innengradsumme B, mit

$$
 kg\le B\le \min(14k,\lfloor(m(3+m/9)-(m-l)g)/2\rfloor).
$$

Setze $s_0=\sum_E s_i=14k-B,\ u=\sum_E s_i^2$. Dann $u\ge s_0,\ u\equiv s_0\bmod2$. Aus den gemeinsamen Nachbarn folgt

$$
 \sum_M n_iw_i=2k^2-c-u\ge0,\quad
 \sum_M n_i^2=14k+2k(k-1)-2e-u.
$$

Insbesondere $B\ge k(14-l)+c$.

Bei $g=k$ ist $n_j\ge1$ für alle $j\in P$, denn der Kandidat fordert höchstens einen gemeinsamen Außennachbarn mit p, der wirkliche Nichtnachbar hat insgesamt zwei. Es gibt also $2k-c$ Einsen von n auf P. Außerdem kostet P im gemischten Moment mindestens $2z$, weil jeder Summand $n_iw_i$ auf P wenigstens $w_i$ beträgt.

Allgemein gibt es auf P mindestens $o=c\bmod2$ Einsen, weil $n_i\le2$ außerhalb p. Bei $g=k$ setze $o=2k-c$. Auf N gibt es genau $2e$ Einsen. Wegen $n_p=k,\ \sum_M n_i=B$ folgt

$$
 \sum_M n_i^2\le k^2+2(B-k)-2e-o,\qquad
 u\ge s_0+k^2-B+o.
$$

Die Schranke wird mit $s_0$ und der Parität kombiniert.

Als gleichzeitiger Rundungstest wird $t_i=n_i+w_i$ auf den vier Teilen $\{p\},N,P,M\setminus(\{p\}\cup N\cup P)$ verwendet. Mit $F(a,s)=\min\{\sum x_i^2:x\in\mathbb Z_{\ge0}^a,\ \sum x_i=s\}$ ist nötig

$$
\begin{split}
 k^2+F(k,c+2e)+F(k,c+2z)+F(m-l-1,2B-k-2c-2e-2z)\\
 \le 14l+2l(l-1)-2(e+c+z)-4u.
\end{split}
$$

Rechts steht die genaue Summe der Quadrate in M aus der SRG-Gleichung. Links genügt Ausgleichen auf zwei aufeinanderfolgende Werte. Der Prüfer [zeilen.py](checks/zeilen.py) durchläuft nur diese skalaren Intervalle und nimmt für u jeweils die kleinste untere Schranke einschließlich der Parität. Größere u verschärfen beide Obergrenzen.

Für $m\le25$ bleibt kein zweiter Kandidat. Für $m=26$ bleibt nur $k=1$. In diesem Fall haben die beiden vertauschten Punkte identische Spalten auf E. Ihre Transposition überführt jede echte Lösung in eine Lösung mit der alternativen Zeile. Damit kann bei 26 fehlenden Zeilen jeder bestandene Kandidat gewählt werden. Ab dann greift die eindeutige Fortsetzung. Bei keinem Kandidaten verwerfe man die Eingabe, am Ende prüfe man alle Gleichungen.

Bei zwei nichtbenachbarten Punkten i,j ist $\{i,j\}\cup(N(i)\triangle N(j))$ genau 26 Punkte groß. Vertauschen der beiden Punkte verändert die beschriftete Lösung, ohne eine Zeile außerhalb dieser Menge zu verändern. Hieraus folgt die bedingte Schärfe.

Der Preis der naiven Zeilenauswahl ist höchstens $\sum_{m=1}^{26}\binom{m-1}{\min(\lfloor(m-1)/2\rfloor,3+\lfloor m/9\rfloor)}$, also 224.064 Kandidaten, jeweils mit Vergleichen auf höchstens 99 Punkten. Bei ungültigen Randgraden wird vorab verworfen. Die Zahl der Eingaben ist hiervon unabhängig.
