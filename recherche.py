"""Les positions sont des couples (ligne, colonne)."""

from heapq import heappush, heappop
from math import inf
from time import perf_counter
from dataclasses import dataclass


def voisins(plan, case):
    i, j = case
    for x, y in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
        if 0 <= x < len(plan) and 0 <= y < len(plan[x]):
            symbole = plan[x][y]
            if symbole != "#":
                yield (x, y), int(symbole) if symbole in "23" else 1


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


@dataclass
class Resultat:
    distances: dict
    parents: dict
    visites: set
    ouverts: set
    ms: float

    def chemin(self, but):
        if but not in self.visites:
            return []
        route = [but]
        while route[-1] in self.parents:
            route.append(self.parents[route[-1]])
        return route[::-1]


def recherche(plan, depart, but=None, avec_h=False, trace=False):
    debut = perf_counter()

    def h(case):
        return manhattan(case, but) if avec_h else 0

    distances = {depart: 0}
    parents = {}
    fermes = set()
    # Priorité f puis h pour départager deux cases de même priorité.
    file = [(h(depart), h(depart), depart)]
    while file:
        f, estimation, u = heappop(file)
        if u in fermes:
            continue
        fermes.add(u)
        if trace:
            print(
                f"{str(u):10} {distances[u]:3} {estimation:3} {f:3}   {parents.get(u,'-')}"
            )
        if u == but:
            break
        for v, cout in voisins(plan, u):
            nouveau = distances[u] + cout
            if nouveau < distances.get(v, inf):
                distances[v] = nouveau
                parents[v] = u
                heappush(file, (nouveau + h(v), h(v), v))
    ouverts = set(distances) - fermes
    return Resultat(
        distances, parents, fermes, ouverts, (perf_counter() - debut) * 1000
    )


def dijkstra(plan, depart, but=None, trace=False):
    # Sans but précis on calcule toutes les distances accessibles.
    return recherche(plan, depart, but, False, trace)


def astar(plan, depart, but, trace=False):
    return recherche(plan, depart, but, True, trace)


if __name__ == "__main__":
    plan = [".....", ".333.", "....."]
    for algo in (dijkstra, astar):
        print(algo.__name__, "\nCase         g   h   f   Parent")
        r = algo(plan, (1, 0), (1, 4), trace=True)
        print("Chemin", r.chemin((1, 4)), "Coût", r.distances[(1, 4)])
