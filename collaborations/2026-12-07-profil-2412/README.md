# Conway 99 · Le profil 2412

Ce dossier permet d’étudier un cas enraciné du problème d’existence d’un graphe fortement régulier de paramètres (99, 14, 1, 2). Tous les indices de profils commencent à zéro. [Télécharger le dossier autonome](./profil_2412.zip).

## Question proposée

Au sommet x, les quatorze voisins forment sept paires. Le profil 2412 fixe les couplages des lignes 0 et 1, qui correspondent à une même paire. Ils possèdent respectivement trois et six arêtes en commun avec le couplage de référence. L’hypothèse historique supplémentaire est que la ligne 0 réalise le minimum des quatorze nombres de coïncidences. On note q le nombre de prismes induits contenant x et g le nombre de grilles 3 × 3 induites contenant x.

La somme des quatorze lignes vaut q, donc q ≥ 3+6+12×3 = 45. La borne locale q ≤ 42+2g impose g ≥ 2. Dans la branche g=2, on a q=45 ou 46. Pour chacun des sept triangles T passant par x, écrivons f(T) pour le nombre de prismes dont T est une face, d(T) pour le nombre de grilles dont T est une ligne et p(xt), p(xu) pour les nombres de prismes dans lesquels les arêtes xt, xu sont des arêtes de liaison entre les deux faces triangulaires. Ici T={x,t,u}. Le déficit local est

```text
M(x,T) = 12 + 2d(T) − f(T) − p(xt) − p(xu) ≥ 0.
Somme sur les sept triangles : Σ M(x,T) = 2(42 + 2g − q).
```

La première relation se démontre en décomposant M en trois entiers positifs ou nuls (voir la preuve dans l’archive). La deuxième utilise que tout prisme contenant x a une face et une arête de liaison en x, tandis que toute grille en x a deux lignes en x. Pour q=45, au moins cinq termes M sont nuls. Pour q=46, tous les sept le sont.

**Question géométrique.** Les couplages imposés en 2412 peuvent-ils réaliser simultanément ces égalités sur les triangles d’une même racine, avec des adjacences compatibles entre les triangles ? Une obstruction valable pour toutes les réalisations de la branche g=2, ou un témoin explicite du sous-système le plus fort qui résiste, aiderait à décider de la suite. La branche g≥3 reste distincte.

**Question de couverture.** Pour toute réalisation enracinée du profil avec une ligne 0 minimale et g=2, expliciter l’étiquetage qui préserve les deux lignes, les 132 littéraux signés et les indicateurs en cause, puis l’extension aux variables auxiliaires. Vérifier en particulier l’identification géométrique des blocs de quatre bits aux grilles. Toute condition tirée de plusieurs triangles doit porter sur une seule matrice d’adjacence. La conclusion ne suppose aucune symétrie du graphe complété. La formule historique figée contient les seules 132 unités en plus du modèle C. Le fichier complémentaire ajoute explicitement la ligne minimale et la branche g=2. Un résultat sur cette branche laisserait ouverte la question générale d’existence.

## Données et vérification

Après extraction du ZIP, depuis le répertoire contenant ce fichier, avec Python 3.10 ou plus récent et sa bibliothèque standard :

- `profil_2412.json` contient les labels, les deux couplages, tous les littéraux signés, les quatorze lignes d’indicateurs, les 21 blocs de grille et un témoin explicite au niveau des couplages avec Q=45 et G=2. Les lettres majuscules désignent les comptes calculés sur les indicateurs.
- `python verifier.py` contrôle les empreintes des fichiers, relit les 2 573 profils, reconstruit le cas 2412 et vérifie le témoin et les clauses ajoutées. Pour le recensement seul, le résultat détaillé figure dans `filter_wurzel_semantik_20261206/djematene_profile.json`.
- `python branche_2412.py sortie` écrit la formule historique puis la formule de travail pour la branche g=2. Cette génération facultative utilise environ 133 Mo de disque pour les deux fichiers DIMACS. Le fichier `delta_2412.cnfpart` contient les seules clauses ajoutées, sans en-tête DIMACS. Il s’agit d’un encodage des conditions locales, sans les contraintes additionnelles que l’étude des sept triangles pourrait fournir.
- `sigma_prismen_gitterdefekt_20261207/BEFUND.md` donne la décomposition du déficit. `kantenlemma_geometriebruecke_20261206/BEFUND.md` justifie les correspondances géométriques. `lean_adressordnung_20261206/MODELL_C_HIN_UND_RUECKWEG.md` expose les deux sens du passage entre le graphe et les équations du modèle C. Ces notes techniques originales sont en allemand.
- La borne q(x)+7g(x)≤121 et la borne q(y)≤51 peuvent provenir de racines différentes. Aucune hypothèse de racine commune pour ces deux bornes n’entre dans les fichiers de travail.

Les fichiers Python d’origine et les deux tables d’orbites sont fournis avec leurs empreintes. Aucun solveur externe n’est nécessaire pour reproduire les contrôles.
