"""Prison Break • lancer avec python main.py"""

import pygame as pg
from jeu import Jeu
from recherche import dijkstra, manhattan

pg.display.init()
pg.font.init()
ecran = pg.display.set_mode((1070, 666))
pg.display.set_caption("Prison Break  /  Laboratoire de graphes")
pg.key.set_repeat(260, 130)
polices = {n: pg.font.Font(None, n) for n in (18, 20, 22, 24, 28, 38, 46)}
fond, blanc, gris = "#10171e", "#edf4ed", "#a2b5c1"
or_, rouge, bleu, vert = "#ffcd69", "#ff7074", "#65bbff", "#68e5bc"
rect, rond, trait = pg.draw.rect, pg.draw.circle, pg.draw.line


def texte(s, x, y, n=22, c=blanc):
    ecran.blit(polices[n].render(str(s), True, c), (x, y))


def centre(pos):
    i, j = pos
    return 45 + j * 40, 104 + i * 40


def personnage(pos, c, agent):
    x, y = centre(pos)
    rond(ecran, "#0a1118", (x, y + 3), 16)
    rect(ecran, c, (x - 13, y - 12, 26, 26), border_radius=9)
    rect(ecran, fond, (x - 9, y - 5, 18, 9), border_radius=4)
    for dx in [-4, 4]:
        rond(ecran, blanc, (x + dx, y - 1), 2)
    if agent:
        rect(ecran, c, (x - 15, y - 14, 30, 6), border_radius=2)
        rect(ecran, blanc, (x - 3, y - 15, 6, 5))
    else:
        trait(ecran, fond, (x - 9, y + 8), (x + 9, y + 8), 3)


def dessiner(g, mode, comparaison):
    ecran.fill(fond)
    texte("PRISON BREAK", 26, 22, 46)
    texte("COUR CENTRALE", 330, 34, 22, gris)
    texte(f"CLÉS   {3-len(g.cles)} / 3", 662, 31, 24, or_)
    for i, ligne in enumerate(g.plan):
        for j, c in enumerate(ligne):
            p = (i, j)
            x, y = centre(p)
            case = (x - 19, y - 19, 38, 38)
            if p == g.sortie:
                couleur = vert if not g.cles else gris
                rect(ecran, couleur, (x - 13, y - 16, 26, 32), 3)
                if g.cles:
                    for dx in (-6, 0, 6):
                        trait(ecran, couleur, (x + dx, y - 15), (x + dx, y + 15), 2)
                else:
                    texte("GO", x - 11, y - 6, 18, vert)
            elif c == "#":
                rect(ecran, "#334452", case, border_radius=4)
                rect(ecran, "#485e6c", (x - 17, y - 17, 34, 4), border_radius=2)
                trait(ecran, "#283846", (x - 16, y + 13), (x + 16, y + 13), 2)
            else:
                couleur = "#18232c"
                if mode == 2:
                    if p in g.rouge.visites:
                        couleur = "#463556"
                    elif p in g.rouge.ouverts:
                        couleur = "#704727"
                rect(ecran, couleur, case, border_radius=3)
                if c in "23":
                    rect(ecran, "#725637" if c == "2" else "#854537", case, 2, 4)
                    texte(c, x - 5, y - 7, 22, or_)
                if p in g.cles:
                    rond(ecran, or_, (x - 6, y - 4), 7, 3)
                    trait(ecran, or_, (x - 2, y), (x + 9, y + 11), 4)
                    trait(ecran, or_, (x + 6, y + 8), (x + 11, y + 3), 3)
    if mode:
        for chemin, c in zip(g.routes, (rouge, bleu)):
            for a, b in zip(chemin, chemin[1:]):
                trait(ecran, c, centre(a), centre(b), 3)
                rond(ecran, c, centre(b), 4)
    personnage(g.p, or_, False)
    personnage(g.a, rouge, True)
    personnage(g.b, bleu, True)
    rect(ecran, "#1c2934", (807, 24, 240, 580), border_radius=14)
    texte("POSTE DE CONTRÔLE", 824, 46, 24, vert)
    texte(f"Temps de jeu    {g.temps}", 824, 84, 22)
    texte("Sortie ouverte" if not g.cles else "Réunis les 3 clés", 824, 110, 22, or_)
    for y, nom, info, c in [
        (161, "A*", "Poursuite", rouge),
        (232, "DIJKSTRA", "Interception" if g.cible != g.p else "Poursuite", bleu),
    ]:
        texte(nom, 824, y, 24, c)
        texte(info, 824, y + 26, 22)
    trait(ecran, "#485e6c", (824, 297), (1028, 297))
    texte("COMPARAISON", 824, 318, 22, vert)
    texte("Garde rouge vers joueur", 824, 343, 20, gris)
    for x, s in [(824, "Algo"), (897, "Coût"), (947, "Cases"), (1004, "ms")]:
        texte(s, x, 375, 18, gris)
    for y, nom, r, c in [
        (401, "A*", g.rouge, rouge),
        (427, "Dijkstra", comparaison, bleu),
    ]:
        for x, s in [
            (824, nom),
            (902, r.distances[g.p]),
            (955, len(r.visites)),
            (995, f"{r.ms:.2f}"),
        ]:
            texte(s, x, y, 20, c)
    if mode == 2:
        texte("A*   Violet = fermé", 824, 467, 20)
        texte("Orange = ouvert", 824, 489, 20)
        x, y = pg.mouse.get_pos()
        v = ((y - 84) // 40, (x - 25) // 40)
        if v in g.rouge.distances:
            d, h = g.rouge.distances[v], manhattan(v, g.p)
            texte(f"g = {d}   h = {h}   f = {d+h}", 824, 539, 22, or_)
        else:
            texte("Survole une case colorée", 824, 539, 18, gris)
    else:
        texte("Sol normal     1 unité", 824, 478, 20, gris)
        texte("Sol marqué   2 ou 3 unités", 824, 505, 20, gris)
        texte(
            "V   Voir les parcours" if not mode else "V   Explorer A*",
            824,
            552,
            22,
            or_,
        )
    texte(
        "Flèches / ZQSD    Déplacer       V    Vue       R    Rejouer       Échap    Quitter",
        26,
        628,
        22,
        gris,
    )
    if g.etat != "En jeu":
        rect(ecran, fond, (175, 281, 460, 120), border_radius=12)
        texte(g.etat, 210, 305, 38, rouge if g.etat == "Capturé" else vert)
        texte("R ou Entrée   Rejouer", 210, 352, 24)
    pg.display.flip()


def main():
    g, mode = Jeu(), 0
    comparaison = dijkstra(g.plan, g.a, g.p)
    clock = pg.time.Clock()
    directions = {
        pg.K_UP: (-1, 0),
        pg.K_DOWN: (1, 0),
        pg.K_LEFT: (0, -1),
        pg.K_RIGHT: (0, 1),
        pg.K_z: (-1, 0),
        pg.K_s: (1, 0),
        pg.K_q: (0, -1),
        pg.K_d: (0, 1),
    }
    while True:
        for e in pg.event.get():
            if e.type == pg.QUIT:
                return
            if e.type != pg.KEYDOWN:
                continue
            if e.key == pg.K_ESCAPE:
                return
            if e.key == pg.K_v:
                mode = (mode + 1) % 3
            elif e.key in directions:
                g.jouer(directions[e.key])
            elif e.key == pg.K_r or (e.key == pg.K_RETURN and g.etat != "En jeu"):
                g = Jeu()
            # Même départ et même objectif pour la comparaison.
            comparaison = dijkstra(g.plan, g.a, g.p)
        dessiner(g, mode, comparaison)
        clock.tick(30)


if __name__ == "__main__":
    main()
    pg.quit()
