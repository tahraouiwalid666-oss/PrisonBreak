import unittest
from jeu import Jeu
from recherche import astar, dijkstra


class Tests(unittest.TestCase):
    def test_detour(self):
        for algo in (astar, dijkstra):
            r = algo([".....", ".333.", "....."], (1, 0), (1, 4))
            self.assertEqual(r.distances[1, 4], 6)
            self.assertEqual(len(r.chemin((1, 4))), 7)

    def test_inaccessible(self):
        self.assertEqual(astar([".#."], (0, 0), (0, 2)).chemin((0, 2)), [])

    def test_mur(self):
        g = Jeu()
        g.jouer((-1, 0))
        self.assertEqual((g.p, g.temps), ((1, 1), 0))
        self.assertEqual(g.plan[1][17], "#")

    def test_capture(self):
        g = Jeu()
        g.a = (1, 2)
        g.jouer((0, 1))
        self.assertEqual(g.etat, "Capturé")

    def test_distances(self):
        g = Jeu()
        for v, d in g.bleu.distances.items():
            self.assertEqual(astar(g.plan, g.b, v).distances[v], d)

    def test_victoire(self):
        solution = "DDRRRRRRRRUURRLLRLLLRLLDDRRRDDRRDDRRDDDRRRRUDLLLLULLLLDDULDLUDUULLLLUULLUURRUURRRUURRRRRRRDDRRUURR"
        interceptions = 0
        g = Jeu()
        for lettre in solution:
            interceptions += int(g.cible != g.p)
            g.jouer({"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}[lettre])
        self.assertFalse(g.cles)
        self.assertEqual(g.etat, "Évasion réussie")
        self.assertGreater(interceptions, 0)
