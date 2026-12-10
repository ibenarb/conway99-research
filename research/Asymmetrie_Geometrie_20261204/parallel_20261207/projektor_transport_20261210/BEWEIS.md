# Ein Transporttest mit höchstens 266 positiven Kantenproben

10. Dezember 2026. Es seien zwei vollständige Graphen mit den Parametern (99,14,1,2) gegeben, gegebenenfalls zwei Wurzelsichten desselben Graphen. Eine fest gewählte partnererhaltende Bijektion der ersten Wurzelsterne induziert über die eindeutigen Zweilabeladressen eine Bijektion f auf allen 99 Ecken. In der Quelle sei y ein Nichtnachbar der ersten Wurzel x. In der Anwendung im selben Graphen soll f(x)=y gelten. Das Bild f(y)=z darf x oder eine dritte Ecke sein.

**Satz.** Bei bereits übereinstimmenden Rahmen H und Außenanschlüssen C genügen höchstens 18 gezielt ausgewählte vollständige Blockzeilen. Ihre Gleichheit lässt sich mit insgesamt höchstens **144 positiven Blockkantenproben** bestätigen. Ist nur der geordnete Rahmen H als isomorph bekannt, genügen **252** positive Proben. Ausgehend von der ersten Partnerbijektion genügen **266**. Die Auswahl der positiven Kanten verwendet den Quellgraphen. Der Test zertifiziert eine bestimmte Abbildung zwischen vollständigen Graphen. Er erzwingt keine Abbildung und löst keine freie Suche durch Abfragen eines unbekannten Graphen.

## 1. Gleichungen und Restprojektor

Sei S=N[x]∪N[y], T=S ohne die beiden Wurzeln, O das Komplement. Die Größen sind 28, 26 und 71. A sei blockweise durch H,C,Cᵀ,D gegeben. Die SRG- und Gradgleichungen ergeben

    H² + CCᵀ + H = 12I + 2J,     HC + CD + C = 2J,
    CᵀC + D² + D = 12I + 2J,     D1 = 14·1 − Cᵀ1.

Die nichttrivialen Eigenwerte sind r=3, s=−4 mit Vielfachheiten 54,44. Auf U=span(1, im Cᵀ) ist die Wirkung von D durch die transponierte mittlere Gleichung und die Gradgleichung bestimmt. Inkonsistente lineare Relationen zwischen den Erzeugern widersprechen einer Ergänzung. Wegen der Symmetrie sind U und W=U⊥ invariant. Auf W hat D die Form 3I−7P mit einem orthogonalen Projektor P. Sein Rang ist (tr(D|U)+3 dim W)/7. Ist W leer oder ist der Rang 0 oder dim W, verschwindet die Wahlfreiheit auf W. Bei konsistenten Daten kontrolliert man außerdem die Gleichungen auf U, die obere Blockgleichung und alle Rahmengrade. Ein solcher Projektor, der einen hohlen, binären D ergibt, ist dann hinreichend. Man kann „binär“ durch „alle Einträge in [0,1]“ ersetzen. Aus der Diagonale von D²+D und der Gradsumme folgt für jede Zeile Σ Dᵢⱼ(1−Dᵢⱼ)=0. Im Intervall muss jeder Summand verschwinden.

Allgemein ist M = rI−A+(k−r)J/n das (r−s)-Fache des orthogonalen Projektors auf den s-Eigenraum. Das zweite positive Gegenstück ist A−sI−(k−s)J/n. Für 99 werden im Programm ihre ganzzahligen Vielfachen 27I+J−9A und 44I−2J+11A benutzt. Sei K=M[S,S], L=M[S,O]. Das Schur-Komplement M[O,O]−LᵀK⁺L ist die Gramsche Matrix der Vektoren nach orthogonaler Entfernung der Rahmenrichtungen. K⁺ kann durch Inversion eines maximal unabhängigen Hauptblocks ersetzt werden, wenn die Anschlussvektoren dessen Relationen erfüllen. Der Rest hat Rang 44−rang K. Seine Diagonale ist aus H,C bekannt. Die unbekannten Nebendiagonalen haben je zwei Kandidaten, die sich anhand der Zweierminoren prüfen lassen. Die Restspalten des Projektors sind, bis auf den festen Faktor, die Einschränkung auf O der s-Eigenvektoren, die auf S verschwinden. Denn ein s-Eigenvektor steht genau dann senkrecht zu den projizierten Einheitsvektoren des Rahmens, wenn er auf S verschwindet.

## 2. Zwei unmögliche Komponenten im 28er-Rahmen

Im induzierten 26er-Graphen auf T hat jede Ecke höchstens Grad drei. Eine private Ecke sieht in ihrem eigenen Wurzelstern einen Partner und im anderen Stern insgesamt zwei Nachbarn. Eine gemeinsame Ecke hat höchstens zwei Nachbarn in T. Eine zusammenhängende kubische Komponente K₀ auf t Punkten enthält daher ausschließlich private Ecken. Jede davon hat einen Partner auf der eigenen und zwei Nachbarn auf der anderen Seite. Beide Seiten sind gleich groß und gerade. Also ist t ein Vielfaches von vier. Bei t=4 wäre der Teilgraph ein K₄, unvereinbar mit λ=1.

Für jede Ecke v in O sei hᵥ die Zahl ihrer Nachbarn in K₀. Jede Ecke von K₀ hat genau einen Wurzelnachbarn und drei Nachbarn in T. Es bleiben zehn Außenkanten pro Ecke. Ferner gilt für ihren Indikator e die Gleichung eᵀA²e=9t+2t². Innerhalb der Komponente beträgt der Beitrag zu ‖Ae‖² genau 9t. Die beiden Wurzeln tragen je (t/2)² bei, der übrige Rahmen null. Daher

    Σ hᵥ = 10t,           Σ hᵥ² = 3t²/2.

Für ganzzahliges h gilt (h−1)(h−2)≥0. Über 71 Ecken summiert müsste somit 3t²/2−30t+142≥0 gelten. Für **t=8 und t=12** ergibt sich jeweils −2. Anders ausgedrückt unterschreitet die Zahl der nötigen Außenplätze in beiden Fällen die 72 nicht. Diese Rahmen sind für jede Wahl von C unmöglich.

Jede kubische Komponente eines realisierbaren Rahmens hat somit mindestens 16 Ecken. T kann höchstens eine enthalten.

## 3. Weshalb genau 18 Gramrichtungen übrig bleiben

Auf T gilt M[T,T]=3I−H[T,T]+J/9. Die quadratische Form von 3I−H[T,T] ist

    Σ_{uv Kante in T} (aᵤ−aᵥ)² + Σ_{v in T}(3−deg_T(v))aᵥ².

Der Kern besteht aus Konstanten auf kubischen Komponenten, null auf den übrigen Komponenten. Bei höchstens einer kubischen Komponente beseitigt J/9 diesen Kern. Also sind die 26 Gramvektoren auf T unabhängig. Jede der beiden Wurzelrichtungen liegt bereits in ihrem Spann. Für den s-Projektor E gilt Σ_{v∼x} Eeᵥ=s Eeₓ, analog für y mit s≠0. Somit hat K **genau Rang 26**, und vom negativen Eigenraum bleiben 44−26=18 Dimensionen übrig.

Die 71 Außenpunkte zerfallen in zwei Gruppen zu zehn Punkten mit je einem der beiden gemeinsamen Labels und eine Gruppe zu 51 Punkten ohne gemeinsames Label. Die beiden gemeinsamen Labels sind nicht benachbart, da sie bereits x und y als gemeinsame Nachbarn haben. Jedes hat in S als Nachbarn x, y und zwei verschiedene Sternpartner. Damit hat es zehn Nachbarn in O. Die Zehnergruppen sind disjunkt, da die beiden gemeinsamen Labels keine weiteren gemeinsamen Nachbarn haben. Ein Punkt der 51er-Gruppe besitzt vier Rahmen- und zehn Blocknachbarn.

Die 51 Punkte reichen für **alle** 18 Gramrichtungen. Andernfalls wäre ein nichtverschwindender s-Eigenvektor nur auf den beiden Zehnergruppen getragen. Innerhalb der eigenen Zehnergruppe hat eine Ecke höchstens einen Nachbarn wegen λ=1 mit dem zugehörigen gemeinsamen Label. In der anderen Gruppe hat sie wegen μ=2 mit deren Label höchstens zwei. Die auf diese 20 Ecken induzierte Matrix hat maximale Zeilensumme drei und kann den Eigenwert −4 nicht besitzen. Das beweist die Behauptung, auch nach Projektion auf den noch unbestimmten Unterraum.

Wähle jetzt unter den 51 einen Punkt mit positiver verbleibender Gramnorm. Seine vollständige Zeile gibt die Kreuzprodukte mit sämtlichen anderen Punkten. Ein exakter Schur-Schritt reduziert den Rang um eins. Diese Entscheidung verwendet nur die bekannte Diagonale und bisher aufgedeckte Zeilen. Bei Rang null ist die gesamte Restmatrix null, und D eindeutig. Damit reichen 18 Zeilen; nach zusätzlichen binären Folgerungen kann man früher fertig sein.

## 4. Acht positive Kanten je gewählter Zeile

Eine ausgewählte Zeile u hat genau zehn Nachbarn in O. Deren zehn Adressen an der ersten Wurzel enthalten 20 Labelvorkommen auf 14 Labels. Mindestens zwei der Adressen haben ein Label ℓ gemeinsam. Der Quelldatensatz wählt ein solches Paar und nennt die acht übrigen Kanten. Für jedes Label a ist die Anzahl der O-Nachbarn von u mit Label a gleich

    2 − Aₐᵤ − |N(a) ∩ N(u) ∩ S|.

Diese Zahlen sind bekannt, sobald H,C übereinstimmen. Nach den acht bestätigten Kanten bleibt genau das Labelmultiset ℓ,ℓ,b,c übrig. Es gilt b≠c, weil verschiedene Außenpunkte verschiedene Adressen besitzen. Die beiden nicht genannten Nachbarn sind deshalb genau die eindeutigen Adressen {ℓ,b} und {ℓ,c}. Auch alle Nullbits der Zeile folgen aus ihrem Grad. Das ergibt 18·8=144 positive Proben. Anders als bei der früheren Schranke für beliebig ausgewählte Blockkanten wird hier gezielt ausgewählt.

## 5. Der Preis für die vorhergehenden Inzidenzen

**Der erste Wurzelstern sei identifiziert.** Alle Inzidenzen seiner 14 Labels mit allen Punkten sind dann durch die Adressen erhalten. Die zwölf äußeren Nachbarn von y in der ersten Wurzelsicht liefern 24 Labelvorkommen. Lasse wie in Abschnitt 4 zwei mit einem gemeinsamen Label aus. Die Quoten an y und zehn erfolgreich geprüfte Kanten legen die beiden letzten Nachbarn fest. In N(y) gibt es zwei gemeinsame Labels mit der ersten Wurzel. Die zugehörigen beiden Partnerkanten sind bereits erhalten. Die übrigen zehn Nachbarn müssen fünf disjunkte Partnerkanten bilden. Vier bestätigte Kanten legen die fünfte fest. Damit ist der ganze 28er-Rahmen mit höchstens 14 positiven Tests identifiziert.

**H sei identifiziert.** Die erste Außenadresse jedes Punkts ist fest. Die zweite muss mit ihr genau auf den beiden gemeinsamen Labels übereinstimmen. In jeder Zehnergruppe ist die zweite Adresse von einem gemeinsamen und einem privaten Label bestimmt. Neun private Inzidenzen bestätigen die gesamte Bijektion einer Gruppe.

Die 51 übrigen zweiten Adressen bilden 51 Kanten eines einfachen Graphen auf den zwölf privaten Labels der zweiten Wurzel. Jeder dieser zwölf Punkte hat dort Grad mindestens acht. Unter den elf anderen privaten Labels fehlen höchstens der native Partner und zwei bereits im Rahmen besetzte Adressen. Letztere sind Nachbarn der ersten Wurzel und des privaten Labels, das zur ersten Wurzel nicht benachbart ist. Die Adresse der ersten Wurzel selbst belegt nur die beiden gemeinsamen Labels. Also ist der 51-Kanten-Graph zusammenhängend. Wähle einen Spannbaum mit elf Kanten. Für die 40 Nichtbaumkanten bestätige beide Labels. Bei den Baumkanten bestätige jeweils das Blattlabel und entferne diese Kante. Nach zehn solchen Prüfungen bleibt die letzte Adresse durch Bijektivität übrig. Gesamtaufwand für C ist 2·9+2·40+10=108 positive Proben.

**Optimalität auf der reinen Adressstufe.** Hier sind alle Bijektionen innerhalb jeder der drei Gruppen zugelassen. Bei zwei gänzlich ungeprüften Adressen kann deren Zuordnung vertauscht werden. Ebenso dürfen zwei nur einfach geprüfte Adressen nicht dasselbe Prüf-Label nutzen. Bleibt in der 51er-Gruppe eine Adresse völlig frei, darf kein einfach geprüftes Paar an einem ihrer beiden Endlabels geprüft werden, sonst ist ein Tausch möglich. So spart man relativ zu 102 Einzelinzidenzen höchstens 2+10=12. Gibt es kein freies Paar, sind bei zwölf Einsparungen zwölf verschiedene Prüf-Labels erforderlich. Orientiere dann jede einfach geprüfte Kante vom Prüf-Label zum anderen Ende. Alle zwölf Labels haben Ausgangsgrad eins. Ein gerichteter Zyklus erlaubt eine zyklische Umzuordnung der Adressen. Also sind auch in diesem Fall höchstens zwölf Einsparungen möglich. Die beiden Zehnergruppen brauchen je mindestens neun Inzidenzen. Der Wert 108 ist für dieses eingeschränkte Prüfmodell scharf. Weitere SRG-Bedingungen dürfen in einem stärkeren Verfahren zusätzliche Tests ersparen.

Zusammen ergeben sich 144, 108+144=252 bzw. 14+108+144=266. Während der ganzen Prüfung bleibt f dieselbe Abbildung. Für zwei verschiedene Außenmengen verwendet jede Gleichung die einmal festgelegte Identifikation. Bei einer einzigen Außenmenge kann auch die Invarianz eines einzelnen D unter f genügen, selbst wenn andere Ergänzungen existieren.

## 6. Konsequenz für eine vollständige Suche bei festem H,C

Für jede der 51 gewöhnlichen Außenzeilen kann man aus H,C eine endliche Liste Rᵢ zulässiger Zeilen bilden. Jede echte Lösung muss darin enthalten sein. Eine leere notwendige Zeilendomäne schließt die Eingabe aus. An einem positiven Gram-Pivot verzweigt man über die verbleibenden ganzen Zeilen, verwirft widersprechende Kantenwerte und rekonstruiert bei Rang null den gesamten Außenblock. Danach werden sämtliche SRG-Bedingungen nachgezählt. Kommt an jedem Knoten höchstens B in Frage, hat der Baum höchstens B¹⁸ Enden (für B≥1, abgebrochene Enden mitgezählt). Bei B=2 sind es höchstens 262.144 Enden. Das ist eine hinreichende und überprüfbare Bedingung für eine kleine Suche je festem H,C. Der Aufbau der Zeilendomänen und die Prüfung eines Endes kosten zusätzlich. Eine gleichmäßige Schranke für die freien C oder ein erzwungenes Transportpaar in jedem 99er liegen nicht vor.
