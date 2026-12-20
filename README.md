# Prison Break | Recherche opérationnelle

Un prisonnier doit réunir trois clés et rejoindre la sortie. Le garde rouge utilise A* pour le poursuivre. Le garde bleu utilise Dijkstra pour tenter de lui couper la route.

![Cour centrale et parcours des gardes](Apercu.png)

## Installation
Ouvrir dans VS Code le dossier qui contient main.py. Dans le terminal Windows, avec Python 3.10 ou plus récent, lancer chaque commande séparément.

    py recherche.py
    py -m unittest -v
    py -m pip install -r requirements.txt
    py main.py

Si le lanceur py est absent, utiliser python pour les quatre commandes. Les deux premières fonctionnent sans Pygame.

## Première manipulation

1. Lire voisins dans recherche.py. Une position est un couple (ligne, colonne) numéroté à partir de zéro. Un mur # interdit le passage. Les déplacements sont horizontaux et verticaux. Chaque arc coûte le prix de la case d'arrivée.
2. Lancer recherche.py. Pour passer de (1,0) à (1,4), la traversée directe coûte 3 + 3 + 3 + 1 = 10. Le détour coûte 6. Remplacer .333. par ..... puis relancer pour observer le changement.
3. Dans recherche, la file de priorité joue le rôle de OPEN. On ignore les entrées déjà traitées. Le premier retrait valide ajoute la case à CLOSED. Si un meilleur chemin apparaît, on actualise sa distance et son parent. La reconstruction remonte les parents du but au départ.
4. Dijkstra utilise g seul. A* utilise f = g + h. La distance de Manhattan h ne surestime pas le coût restant car chaque mouvement rapproche du but d'au plus une unité et coûte au moins 1. On s'arrête quand le but sort de la file. Sans but, Dijkstra calcule toutes les distances accessibles.

## Partie

Le joueur jaune ramasse trois clés puis rejoint la grille de sortie. Utiliser les flèches ou ZQSD. R recommence la partie, Entrée permet de rejouer après la fin, Échap quitte. Le temps avance seulement avec un déplacement valide. Sur une case marquée 2 ou 3, plusieurs unités passent en une action. Le contact avec un garde termine la partie.

Dans jeu.py, le garde rouge suit le joueur avec A*. Le bleu utilise deux calculs de Dijkstra, depuis sa position et celle du joueur. Il suppose que le joueur vise la clé la plus proche ou la sortie ouverte. Il cherche sur cette route une case intermédiaire où il estime pouvoir arriver à temps. Sinon il poursuit le joueur. Cette anticipation est une règle du jeu et ne garantit pas la capture. Les gardes peuvent se croiser. Après un déplacement, le rouge attend deux fois le coût de la case et le bleu trois fois ce coût avant leur prochain pas.

## Démonstration en classe

Appuyer sur V pour voir les routes des deux gardes. Appuyer encore sur V pour examiner les cases fermées en violet et ouvertes en orange de A*. Survoler une case colorée pour afficher g, h et f. Le troisième appui masque les tracés.

La comparaison de droite relance Dijkstra depuis le garde rouge vers le joueur pour comparer les deux méthodes sur le même trajet. Cases désigne le nombre de sommets retirés et traités, but inclus. Les durées en millisecondes fluctuent. Au début de la partie, comparer les coûts et les nombres de cases. Deux chemins optimaux peuvent être différents.

Les tests vérifient les détours, les murs, un objectif inaccessible, la capture, les coûts optimaux et une évasion dans la cour centrale.
