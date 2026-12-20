from recherche import voisins, astar, dijkstra

PLAN = [
    "###################",
    "#P...#....K...#..E#",
    "#.##.#.##.###.#.#.#",
    "#....2....#.....#.#",
    "###.###.#.#.###.#.#",
    "#K....#.#...#...A.#",
    "#.##..#.333.#.###.#",
    "#...#...#.#...#...#",
    "#.#.###.#.###.#.#.#",
    "#.#.....#.....2.#K#",
    "#...#.#...#.#.....#",
    "#.B...#...#...#...#",
    "###################",
]


class Jeu:
    def __init__(self):
        lignes = PLAN
        self.plan = lignes.copy()
        points = {
            (i, j): c for i, ligne in enumerate(lignes) for j, c in enumerate(ligne)
        }
        self.p, self.a, self.b, self.sortie = [
            next(x for x in points if points[x] == c) for c in "PABE"
        ]
        self.cles = {x for x in points if points[x] == "K"}
        self.temps, self.prochain_a, self.prochain_b = 0, 2, 3
        self.etat = "En jeu"
        self.ouvrir(False)
        self.calculer()

    def ouvrir(self, libre):
        i, j = self.sortie
        ligne = self.plan[i]
        self.plan[i] = ligne[:j] + ("." if libre else "#") + ligne[j + 1 :]

    def calculer(self):
        self.rouge = astar(self.plan, self.a, self.p)
        self.bleu = dijkstra(self.plan, self.b)
        joueur = dijkstra(self.plan, self.p)
        # Hypothèse : le joueur vise la clé la plus proche, puis la sortie.
        objectif = min(
            self.cles or {self.sortie}, key=lambda x: (joueur.distances[x], x)
        )
        self.cible = self.p
        for v in joueur.chemin(objectif)[1:-1]:
            delai = max(0, self.prochain_b - self.temps)
            if (
                v != self.b
                and delai + 3 * self.bleu.distances[v] <= joueur.distances[v]
            ):
                self.cible = v
                break
        self.routes = [self.rouge.chemin(self.p), self.bleu.chemin(self.cible)]

    def jouer(self, direction):
        if self.etat != "En jeu":
            return
        destination = (self.p[0] + direction[0], self.p[1] + direction[1])
        cout = dict(voisins(self.plan, self.p)).get(destination)
        if not cout:
            return
        self.p = destination
        if self.p in (self.a, self.b):
            self.etat = "Capturé"
            self.calculer()
            return
        self.cles.discard(self.p)
        if not self.cles:
            self.ouvrir(True)
        if self.p == self.sortie:
            self.temps += cout
            self.etat = "Évasion réussie"
            self.calculer()
            return
        for _ in range(cout):
            self.temps += 1
            self.calculer()
            if self.temps >= self.prochain_a and len(self.routes[0]) > 1:
                self.a = self.routes[0][1]
                self.prochain_a = self.temps + 2 * int(cout_entree(self.plan, self.a))
            if self.temps >= self.prochain_b and len(self.routes[1]) > 1:
                self.b = self.routes[1][1]
                self.prochain_b = self.temps + 3 * int(cout_entree(self.plan, self.b))
            if self.p in (self.a, self.b):
                self.etat = "Capturé"
                break
        self.calculer()


def cout_entree(plan, position):
    i, j = position
    return plan[i][j] if plan[i][j] in "23" else 1
